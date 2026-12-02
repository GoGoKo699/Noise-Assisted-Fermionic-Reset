#!/usr/bin/env python3
"""Deterministic finite diagnostics for noise-assisted fermionic reset.

These checks compare independently formulated representations of the model.
They are floating-point diagnostics, not interval certificates or proofs of
arbitrary-size scaling.  Run: python verification/check_model.py
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.linalg import eigvals, expm, solve_continuous_lyapunov
from scipy.sparse import csr_matrix, diags, eye, kron
from scipy.sparse.linalg import expm_multiply


def fock_operators(n: int) -> list[np.ndarray]:
    """Jordan-Wigner annihilators; |0> is empty and site 0 is leftmost."""
    lower = np.array([[0.0, 1.0], [0.0, 0.0]], complex)
    z = np.diag([1.0, -1.0])
    ident = np.eye(2)
    out = []
    for j in range(n):
        value = np.ones((1, 1), complex)
        for k in range(n):
            value = np.kron(value, z if k < j else lower if k == j else ident)
        out.append(value)
    return out


def gksl(hamiltonian: np.ndarray, jumps: list[np.ndarray]) -> csr_matrix:
    """Full Fock GKSL generator, using column-major vectorization."""
    d = len(hamiltonian)
    ident = eye(d, format="csr", dtype=complex)
    h = csr_matrix(hamiltonian)
    result = -1j * (kron(ident, h) - kron(h.T, ident))
    for jump in jumps:
        op = csr_matrix(jump)
        rate = op.conj().T @ op
        result += kron(op.conj(), op) - 0.5 * (
            kron(ident, rate) + kron(rate.T, ident)
        )
    return result.tocsr()


def evolve(generator: csr_matrix, rho: np.ndarray, duration: float) -> np.ndarray:
    vector = expm_multiply(
        generator * duration,
        rho.reshape(-1, order="F"),
        traceA=duration * generator.diagonal().sum(),
    )
    return vector.reshape(rho.shape, order="F")


def one_particle(n: int, gamma: float | np.ndarray, kappa: float = 1.0,
                 onsite: np.ndarray | None = None):
    if onsite is None:
        onsite = np.zeros(n)
    h = diags([np.ones(n - 1), onsite, np.ones(n - 1)], [-1, 0, 1], format="csr")
    ident = eye(n, format="csr", dtype=complex)
    port = diags([1.0] + [0.0] * (n - 1), format="csr")
    rates = np.broadcast_to(gamma, (n,))
    damping = (rates[:, None] + rates[None, :]) / 2
    np.fill_diagonal(damping, 0)
    generator = (
        -1j * (kron(ident, h) - kron(h.T, ident))
        - (kappa / 2) * (kron(ident, port) + kron(port, ident))
        - diags(damping.reshape(-1, order="F"))
    ).tocsr()
    return h.toarray(), port.toarray(), generator


def onebody(rho: np.ndarray, annihilators: list[np.ndarray]) -> np.ndarray:
    return np.array([
        [np.trace(rho @ (ck.conj().T @ cj)) for ck in annihilators]
        for cj in annihilators
    ])


def half_trace_norm(hermitian: np.ndarray) -> float:
    return float(np.abs(np.linalg.eigvalsh((hermitian + hermitian.conj().T) / 2)).sum() / 2)


def check_fock_and_reference(detuned: bool = False):
    rows = []
    for n in (2, 3, 4):
        annihilators = fock_operators(n)
        d = 2**n
        ident = np.eye(d)
        occupations = [c.conj().T @ c for c in annihilators]
        h = sum(
            annihilators[j].conj().T @ annihilators[j + 1]
            + annihilators[j + 1].conj().T @ annihilators[j]
            for j in range(n - 1)
        )
        onsite = 0.7 * (-1.0)**np.arange(n) if detuned else np.zeros(n)
        rates = np.linspace(0.5, 1.5, n) / n if detuned else np.full(n, 1 / n)
        if detuned:
            onsite[-1] += 0.4
            rates[n // 2] += 0.9
        h += sum(v * op for v, op in zip(onsite, occupations))
        jumps = [annihilators[0]] + [math.sqrt(rate) * op for rate, op in zip(rates, occupations)]
        generator = gksl(h, jumps)
        car_error = max(
            float(np.max(np.abs(
                annihilators[j] @ annihilators[k].conj().T
                + annihilators[k].conj().T @ annihilators[j]
                - (ident if j == k else 0)
            )))
            for j in range(n) for k in range(n)
        )
        # Both system branches have even parity.  The system's reduced input
        # violates Wick factorization and is not assumed Gaussian.
        pattern = d - 1 if n % 2 == 0 else 2 ** (n - 1) + 2 ** (n - 2)
        psi = np.zeros(2 * d, complex)
        psi[0] = psi[2 * pattern + 1] = 1 / math.sqrt(2)
        rho_sr = np.outer(psi, psi.conj())
        rho_s = np.trace(rho_sr.reshape(d, 2, d, 2), axis1=1, axis2=3)
        rho_r = np.trace(rho_sr.reshape(d, 2, d, 2), axis1=0, axis2=2)
        g0 = onebody(rho_s, annihilators)
        wick_defect = float(abs(
            np.trace(rho_s @ occupations[0] @ occupations[1])
            - g0[0, 0] * g0[1, 1] + g0[0, 1] * g0[1, 0]
            - abs(np.trace(rho_s @ annihilators[0] @ annihilators[1]))**2
        ))
        ref_generator = gksl(
            np.kron(h, np.eye(2)), [np.kron(op, np.eye(2)) for op in jumps]
        )
        _, _, small_generator = one_particle(n, rates, onsite=onsite)
        vacuum = np.zeros((d, d), complex)
        vacuum[0, 0] = 1
        for duration in (0.37 * n, 2.0 * n):
            output = evolve(ref_generator, rho_sr, duration)
            reduced = np.trace(output.reshape(d, 2, d, 2), axis1=1, axis2=3)
            output_ref = np.trace(output.reshape(d, 2, d, 2), axis1=0, axis2=2)
            exact_g = onebody(reduced, annihilators)
            predicted_g = evolve(small_generator, g0, duration)
            closure_error = float(np.max(np.abs(exact_g - predicted_g)))
            reference_error = float(np.max(np.abs(output_ref - rho_r)))
            nonvacuum = max(0.0, float(1 - reduced[0, 0].real))
            mean_number = max(0.0, float(np.trace(exact_g).real))
            distance = half_trace_norm(output - np.kron(vacuum, rho_r))
            gentle_bound = math.sqrt(nonvacuum) + nonvacuum / 2
            assert closure_error < 2e-11
            assert reference_error < 2e-11
            assert nonvacuum <= mean_number + 2e-11
            assert distance <= gentle_bound + 2e-11
            assert car_error < 1e-13 and wick_defect > 0.2
            rows.append({
                "n": n, "time": duration, "input_reference_ebits": 1,
                "initial_wick_defect": wick_defect, "jw_car_error": car_error,
                "onebody_closure_max_error": closure_error,
                "reference_marginal_max_error": reference_error,
                "nonvacuum_probability": nonvacuum,
                "mean_particle_number": mean_number,
                "half_trace_distance_to_vacuum_replacement": distance,
                "gentle_projection_bound_using_actual_nonvacuum": gentle_bound,
                "trace_error": float(abs(np.trace(output) - 1)),
            })
        # Projector dephasing is EXACTLY a random Gaussian parity-kick generator.
        alternate = gksl(h, [annihilators[0]])
        super_ident = eye(d * d, format="csr", dtype=complex)
        for rate, number in zip(rates, occupations):
            parity = csr_matrix(ident - 2 * number)
            alternate += (rate / 4) * (kron(parity.conj(), parity) - super_ident)
        difference = generator - alternate
        parity_error = float(np.max(np.abs(difference.data))) if difference.nnz else 0.0
        assert parity_error < 1e-13
        rows.append({"n": n, "exact_parity_kick_generator_max_error": parity_error})
    return rows


def chebyshev_resolvent(n: int, j: int, z: complex, kappa: float = 1.0) -> complex:
    theta = np.arccos(complex(z) / 2)
    return np.sin((n - j) * theta) / (
        np.sin((n + 1) * theta) + 1j * kappa / 2 * np.sin(n * theta)
    )


def lower_absorption_constant(b: float, kappa: float = 1.0) -> float:
    return (
        kappa * math.sqrt(3) * (math.pi / 6 - 1 / 4)
        / (2 * math.pi * math.exp(2 * b / math.sqrt(3)) * (1 + kappa / 2)**2)
    )


def check_absorption_and_resolvent():
    rows = []
    for n in (2, 4, 8, 16, 32, 64):
        for b in (0.5, 1.0, 2.0):
            gamma = b / n
            h, port, _ = one_particle(n, gamma)
            killed = -1j * h - port / 2 - gamma * np.eye(n) / 2
            absorption = solve_continuous_lyapunov(killed.conj().T, -port)
            segment_time = solve_continuous_lyapunov(killed.conj().T, -np.eye(n))
            probabilities = np.diag(absorption).real
            conservation = float(np.max(np.abs(absorption + gamma * segment_time - np.eye(n))))
            formula_error = 0.0
            for energy in (-2.7, -1.3, 0.27, 1.1, 2.6):
                z = energy + 1j * gamma / 2
                inverse = np.linalg.inv(z * np.eye(n) - h + 1j * port / 2)
                for j in (0, n // 2, n - 1):
                    formula_error = max(formula_error, abs(
                        inverse[0, j] - chebyshev_resolvent(n, j, z)
                    ))
            analytic_lower = lower_absorption_constant(b)
            assert float(probabilities.min()) >= analytic_lower - 1e-10
            assert conservation < 2e-10
            assert formula_error < 2e-10
            row = {
                "n": n, "b": b, "gamma": gamma,
                "minimum_site_absorption_before_dephasing": float(probabilities.min()),
                "maximum_site_absorption_before_dephasing": float(probabilities.max()),
                "analytic_uniform_lower_bound": analytic_lower,
                "absorption_plus_dephasing_conservation_error": conservation,
                "chebyshev_vs_dense_resolvent_max_error": float(formula_error),
                "maximum_mean_segment_duration": float(np.diag(segment_time).real.max()),
                "mean_segment_upper_bound": 1 / gamma,
            }
            if n == 8 and b == 1:
                comparisons = []
                for j in (0, n // 2, n - 1):
                    integral, quadrature_error = quad(
                        lambda energy: abs(chebyshev_resolvent(
                            n, j, energy + 1j * gamma / 2
                        ))**2 / (2 * math.pi),
                        -np.inf, np.inf, epsabs=2e-10, epsrel=2e-10, limit=250,
                    )
                    error = abs(integral - probabilities[j])
                    assert error < 2e-8
                    comparisons.append({
                        "site_1_based": j + 1, "resolvent_integral": integral,
                        "lyapunov_value": float(probabilities[j]),
                        "absolute_difference": float(error),
                        "quadrature_reported_error": quadrature_error,
                    })
                row["plancherel_integral_comparison"] = comparisons
            rows.append(row)
    return rows


def check_survival_window():
    rows = []
    for n in (8, 16, 32, 64):
        for b in (0.5, 1.0, 2.0):
            _, _, generator = one_particle(n, b / n)
            duration = 4 * n
            # The largest eigenvalue of the adjoint survival effect equals the
            # maximum survival probability over ALL coherent input states.
            effect = evolve(generator.conj().T.tocsr(), np.eye(n), duration)
            effect = (effect + effect.conj().T) / 2
            values = np.linalg.eigvalsh(effect)
            q = float(values.max())
            assert values.min() > -2e-10 and q < 1 + 2e-10
            assert q < 0.5  # Only the stated finite sample and t=4N are checked.
            rows.append({
                "n": n, "b": b, "time": duration,
                "all_input_survival_norm": q,
                "minimum_survival_effect_eigenvalue": float(values.min()),
                "mean_survival_effect_eigenvalue": float(values.mean()),
            })
    return rows


def check_gaussian_phase_kick_bound():
    rows = []
    for n in (2, 3, 4):
        annihilators = fock_operators(n)
        d = 2**n
        h = sum(
            annihilators[j].conj().T @ annihilators[j + 1]
            + annihilators[j + 1].conj().T @ annihilators[j]
            for j in range(n - 1)
        )
        h1, port, _ = one_particle(n, 0)
        killed = -1j * h1 - port / 2
        generator = gksl(h, [annihilators[0]])
        duration = 1.7 * n
        for branch in (0, 1):
            rho = np.eye(d, dtype=complex) / d
            rho_full = np.zeros((d, d), complex)
            rho_full[-1, -1] = 1
            transfer = np.eye(n, dtype=complex)
            last = 0.0
            for event, fraction in enumerate((0.13, 0.37, 0.61, 0.83, 1.0)):
                interval = duration * (fraction - last)
                rho = evolve(generator, rho, interval)
                rho_full = evolve(generator, rho_full, interval)
                transfer = expm(killed * interval) @ transfer
                if fraction < 1:
                    j = (2 * event + branch) % n
                    number = annihilators[j].conj().T @ annihilators[j]
                    phase_fock = np.eye(d) - 2 * number
                    rho = phase_fock @ rho @ phase_fock
                    rho_full = phase_fock @ rho_full @ phase_fock
                    phase_one = np.eye(n)
                    phase_one[j, j] = -1
                    transfer = phase_one @ transfer
                last = fraction
            survival = transfer @ transfer.conj().T
            predicted_vacuum = float(np.linalg.det(np.eye(n) - survival / 2).real)
            actual_vacuum = float(rho[0, 0].real)
            frontier = (1 - 0.5 * math.exp(-duration / n))**n
            predicted_full = float(np.linalg.det(np.eye(n) - survival).real)
            actual_full = float(rho_full[0, 0].real)
            frontier_full = (1 - math.exp(-duration / n))**n
            determinant_error = float(abs(np.linalg.det(survival) - math.exp(-duration)))
            assert abs(predicted_vacuum - actual_vacuum) < 2e-11
            assert actual_vacuum <= frontier + 2e-11
            assert abs(predicted_full - actual_full) < 2e-11
            assert actual_full <= frontier_full + 2e-11
            assert determinant_error < 2e-11
            rows.append({
                "n": n, "deterministic_phase_kick_branch": branch,
                "time_and_damping_action": duration,
                "full_fock_vacuum_probability": actual_vacuum,
                "passive_gaussian_determinant_probability": predicted_vacuum,
                "inherited_gaussian_frontier": frontier,
                "fully_occupied_fock_vacuum_probability": actual_full,
                "fully_occupied_determinant_probability": predicted_full,
                "fully_occupied_frontier": frontier_full,
                "fixed_action_survival_determinant_error": determinant_error,
            })
    return rows


def check_native_cubic_mode():
    rows = []
    predicted_limit = 2 * math.pi**2 / (1 + 1 / 4)
    for n in (16, 32, 64, 128):
        h, port, _ = one_particle(n, 0)
        frequencies = eigvals(h - 1j * port / 2)
        population_rate = float(np.min(-2 * frequencies.imag))
        scaled = population_rate * n**3
        rows.append({
            "n": n, "slowest_one_particle_population_decay_rate": population_rate,
            "rate_times_n_cubed": scaled,
            "predicted_asymptotic_constant": predicted_limit,
            "relative_difference_from_limit": abs(scaled / predicted_limit - 1),
        })
    assert rows[-1]["relative_difference_from_limit"] < 0.05
    return rows


def check_detuned_absorption():
    rows = []
    rng = np.random.default_rng(306)
    stagger = 0.9
    for n in (23, 24, 71, 72):
        onsite = stagger * (-1.0)**np.arange(n)
        onsite[n // 3] += 0.6
        onsite[-1] -= 0.8
        rates = rng.uniform(0.3, 2.1, n) / n
        rates[n // 2] += 0.9
        h, port, _ = one_particle(n, rates, onsite=onsite)
        broadening = np.diag(rates)
        killed = -1j * h - (port + broadening) / 2
        absorption = solve_continuous_lyapunov(killed.conj().T, -port)
        localization = solve_continuous_lyapunov(killed.conj().T, -broadening)
        mean_duration = solve_continuous_lyapunov(killed.conj().T, -np.eye(n))
        conservation = float(np.max(np.abs(absorption + localization - np.eye(n))))
        max_duration = float(np.linalg.eigvalsh(mean_duration).max())
        probability = float(np.diag(absorption).real.min())
        assert conservation < 2e-10
        assert max_duration <= 1 / rates.min() + 2e-10
        assert 0 < probability <= float(np.diag(absorption).real.max()) < 1

        def endpoint_resolvent(energy, j):
            matrix = energy * np.eye(n) - h + 1j * (port + broadening) / 2
            suffix = matrix[j + 1:, j + 1:]
            return matrix, suffix, np.linalg.det(suffix) / np.linalg.det(matrix)

        max_cofactor_error = 0.0
        max_wronskian_error = 0.0
        for energy in np.linspace(math.sqrt(stagger**2 + 1), math.sqrt(stagger**2 + 3), 11):
            for j in np.unique(np.linspace(0, n - 1, 8, dtype=int)):
                matrix, suffix, cofactor = endpoint_resolvent(energy, j)
                max_cofactor_error = max(max_cofactor_error, abs(cofactor - np.linalg.inv(matrix)[0, j]))
                assert abs(np.linalg.det(suffix)) + 2e-10 >= abs(np.linalg.det(suffix.real))
                q, previous, dq, previous_dq = 1.0, 0.0, 0.0, 0.0
                squares = 0.0
                for detuning in onsite[j + 1:]:
                    squares += q**2
                    difference = energy - detuning
                    q, previous, dq, previous_dq = (
                        difference * q - previous, q,
                        q + difference * dq - previous_dq, dq,
                    )
                max_wronskian_error = max(max_wronskian_error, abs(dq * previous - q * previous_dq - squares))
                assert abs(q - np.linalg.det(suffix.real)) < 2e-9
        assert max_cofactor_error < 2e-9
        assert max_wronskian_error < 2e-9
        quadrature_error = None
        if n == 23:
            j = n - 1
            integral, _ = quad(
                lambda energy: abs(endpoint_resolvent(energy, j)[2])**2 / (2 * math.pi),
                -np.inf, np.inf, epsabs=2e-10, epsrel=2e-10, limit=250,
            )
            quadrature_error = abs(integral - absorption[j, j].real)
            assert quadrature_error < 2e-8
        rows.append({
            "n": n, "stagger": stagger, "total_defect_strength": 1.4,
            "excess_hotspot_rate": 0.9, "minimum_background_rate": float(rates.min()),
            "total_rate": float(rates.sum()),
            "minimum_site_absorption": probability,
            "absorption_plus_localization_conservation_error": conservation,
            "maximum_mean_segment_duration": max_duration,
            "cofactor_max_error": float(max_cofactor_error),
            "wronskian_max_error": float(max_wronskian_error),
            "plancherel_absolute_difference": quadrature_error,
        })
    return rows


def check_staggered_native_modes():
    rows = []
    for stagger in (0.0, 0.7, 2.5):
        edge = math.sqrt(stagger**2 + 4)
        for m in (8, 16, 32, 64):
            for parity in (0, 1):
                n = 2 * m + parity
                onsite = stagger * (-1.0)**np.arange(n)
                h, port, _ = one_particle(n, 0, onsite=onsite)
                modes = eigvals(h - 1j * port / 2)
                mode = modes[modes.real.argmax()]
                if parity == 0:
                    derivative = -math.pi / (2 + 1j * (edge + stagger) / 2)
                else:
                    derivative = -math.pi * (edge - stagger + 0.5j) / (edge - stagger + 1j)
                predicted = 2 * math.pi * derivative.imag / edge
                observed = float(-2 * mode.imag * m**3)
                relative_error = abs(observed / predicted - 1)
                assert observed > 0
                if m == 64:
                    assert relative_error < 0.05
                rows.append({
                    "n": n, "stagger": stagger,
                    "population_rate_times_m_cubed": observed,
                    "predicted_asymptotic_constant": predicted,
                    "relative_difference_from_limit": relative_error,
                })
    return rows


def second_quantized_passive(unitary: np.ndarray) -> np.ndarray:
    """Implement a passive unitary by its exterior powers in occupation order."""
    size = len(unitary)
    patterns = [
        tuple(j for j, bit in enumerate(bits) if bit)
        for bits in itertools.product((0, 1), repeat=size)
    ]
    result = np.zeros((2**size, 2**size), complex)
    for row, output_modes in enumerate(patterns):
        for col, input_modes in enumerate(patterns):
            if len(output_modes) == len(input_modes):
                result[row, col] = np.linalg.det(unitary[np.ix_(output_modes, input_modes)])
    return result


def passive_dilation(transfer: np.ndarray) -> np.ndarray:
    left, amplitudes, right_adjoint = np.linalg.svd(transfer)
    retained = np.diag(amplitudes)
    exchanged = np.diag(np.sqrt(np.maximum(0, 1 - amplitudes**2)))
    identity = np.eye(len(transfer))
    zero = np.zeros_like(identity)
    unitary = (
        np.block([[left, zero], [zero, identity]])
        @ np.block([[retained, exchanged], [-exchanged, retained]])
        @ np.block([[right_adjoint, zero], [zero, identity]])
    )
    return second_quantized_passive(unitary)


def trace_dilation(unitary: np.ndarray, bath: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    dimension = len(matrix)
    output = unitary @ np.kron(matrix, bath) @ unitary.conj().T
    return output.reshape((dimension,) * 4).trace(axis1=1, axis2=3)


def bernoulli_sum(probabilities: np.ndarray) -> np.ndarray:
    distribution = np.array([1.0])
    for probability in probabilities:
        distribution = np.convolve(distribution, [1 - probability, probability])
    return distribution


def check_bidirectional_port():
    rows = []
    for n in (1, 2, 3, 4):
        operators = fock_operators(n)
        number = [c.conj().T @ c for c in operators]
        dimension = 2**n
        identity = np.eye(dimension)
        parity = np.diag([(-1)**state.bit_count() for state in range(dimension)])
        dressing = (identity + 1j * parity) / math.sqrt(2)
        onsite = 0.7 * (-1.0)**np.arange(n)
        onsite[-1] += 0.4
        rates = np.linspace(0.5, 1.5, n) / n
        rates[n // 2] += 0.9
        small_h, port, killed = one_particle(n, rates, onsite=onsite)
        hamiltonian = sum(
            small_h[j, k] * operators[j].conj().T @ operators[k]
            for j in range(n) for k in range(n)
        )
        # The joint input has even total parity and a parity-odd off-diagonal
        # system block relative to the two reference basis states.
        psi = np.zeros(2 * dimension, complex)
        psi[0] = psi[2 * 2**(n - 1) + 1] = 1 / math.sqrt(2)
        rho = np.outer(psi, psi.conj())
        rotate = np.kron(dressing, np.eye(2))
        rho_dressed = (rotate @ rho @ rotate.conj().T).reshape(dimension, 2, dimension, 2)

        for duration in (0.75, 8.0 * n):
            sequence = ((0.3 * duration, n - 1), (0.2 * duration, 0), (0.5 * duration, None))
            transfer = np.eye(n, dtype=complex)
            for interval, site in sequence:
                transfer = expm(interval * (-1j * small_h - port / 2)) @ transfer
                if site is not None:
                    transfer[site] *= -1
            unitary = passive_dilation(transfer)
            full_swap = passive_dilation(np.zeros_like(transfer))
            survival = np.linalg.svd(transfer, compute_uv=False)**2
            _, log_det = np.linalg.slogdet(transfer)
            determinant_error = abs(2 * log_det + duration)
            assert determinant_error < 2e-10
            for p in (0.0, 0.17, 0.5, 0.83, 1.0):
                bath = np.ones((1, 1))
                for _ in range(n):
                    bath = np.kron(bath, np.diag([1 - p, p]))
                jumps = [math.sqrt(1 - p) * operators[0], math.sqrt(p) * operators[0].conj().T]
                direct_generator = gksl(hamiltonian, jumps)
                ref_generator = gksl(
                    np.kron(hamiltonian, np.eye(2)),
                    [np.kron(jump, np.eye(2)) for jump in jumps],
                )
                extremal_index = dimension - 1 if p <= 0.5 else 0
                extremal = np.zeros((dimension, dimension), complex)
                extremal[extremal_index, extremal_index] = 1
                direct, counts_state = rho.copy(), extremal.copy()
                for interval, site in sequence:
                    direct = evolve(ref_generator, direct, interval)
                    counts_state = evolve(direct_generator, counts_state, interval)
                    if site is not None:
                        phase = identity - 2 * number[site]
                        phase_ref = np.kron(phase, np.eye(2))
                        direct = phase_ref @ direct @ phase_ref
                        counts_state = phase @ counts_state @ phase

                received = np.empty_like(rho_dressed)
                swapped = np.empty_like(rho_dressed)
                for a, b in itertools.product(range(2), repeat=2):
                    block = rho_dressed[:, a, :, b]
                    received[:, a, :, b] = trace_dilation(unitary, bath, block)
                    swapped[:, a, :, b] = trace_dilation(full_swap, bath, block)
                dilation_output = rotate.conj().T @ received.reshape(rho.shape) @ rotate
                target = np.kron(bath, np.eye(2) / 2)
                reference_error = float(np.max(np.abs(direct - dilation_output)))
                swap_error = float(np.max(np.abs(swapped.reshape(rho.shape) - target)))
                distance = half_trace_norm(direct - target)
                bound = (math.pi / 2) * math.sqrt(survival.sum())
                assert reference_error < 2e-10 and swap_error < 2e-10
                assert distance <= bound + 2e-10

                q = min(p, 1 - p)
                occupation_probabilities = np.zeros(n + 1)
                for state, population in enumerate(np.diag(counts_state).real):
                    particles = state.bit_count()
                    count = particles if p <= 0.5 else n - particles
                    occupation_probabilities[count] += population
                count_error = float(np.max(np.abs(
                    occupation_probabilities - bernoulli_sum(q + (1 - q) * survival)
                )))
                assert count_error < 2e-10

                ensemble = gksl(
                    hamiltonian,
                    jumps + [math.sqrt(rate) * op for rate, op in zip(rates, number)],
                )
                initial_shift = ((1.0 if p <= 0.5 else 0.0) - p) * np.eye(n)
                actual_shift = onebody(evolve(ensemble, extremal, duration), operators) - p * np.eye(n)
                shifted_covariance_error = float(np.max(np.abs(
                    actual_shift - evolve(killed, initial_shift, duration)
                )))
                assert shifted_covariance_error < 2e-10
                rows.append({
                    "n": n, "p": p, "time": duration,
                    "fock_vs_dilation_with_reference": reference_error,
                    "full_swap_vs_product_replacement": swap_error,
                    "reference_distance": distance, "branch_dilation_bound": bound,
                    "branch_count_distribution_error": count_error,
                    "shifted_covariance_error": shifted_covariance_error,
                    "branch_log_determinant_error": determinant_error,
                })
    return rows


def check_filling_sensitive_count():
    rows = []
    n = 64
    counts = np.arange(n + 1)
    rates = np.linspace(0.65, 1.35, n) / n
    for q, scaled_time in itertools.product((0.0, 1 / n, 0.17, 0.5), (0.07, 0.7, 1.7, 4.2)):
        survival = np.exp(-rates * n * scaled_time)
        target = bernoulli_sum(np.full(n, q))
        branch = bernoulli_sum(q + (1 - q) * survival)
        delta = (1 - q) * n * math.exp(-scaled_time)
        above = counts >= n * q + delta / 2
        threshold_bias = float(branch[above].sum() - target[above].sum())
        threshold_bound = 1 - 8 * n * q * (1 - q) / delta**2 - 4 / delta
        mean_bias = float((branch - target) @ counts) / n
        assert threshold_bias >= threshold_bound - 1e-12
        assert mean_bias >= delta / n - 1e-12
        rows.append({
            "n": n, "minority_filling": q, "time_over_n": scaled_time,
            "threshold_bias": threshold_bias, "threshold_lower_bound": threshold_bound,
            "normalized_mean_bias": mean_bias, "normalized_mean_lower_bound": delta / n,
        })
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("results.json"))
    args = parser.parse_args()
    started = time.perf_counter()
    result = {
        "passed": True,
        "scope": (
            "Deterministic floating-point finite diagnostics. No interval certificate, "
            "arbitrary-size proof, priority certificate, or physical implementation validation. "
            "The t=4N finite survival values are not the conservative analytical block constant."
        ),
        "conventions": {
            "J": 1, "kappa": 1, "gamma": "b/N",
            "gksl": "D[L](rho)=L rho L^dagger-{L^dagger L,rho}/2",
            "jumps": "L0=c1; Lj=sqrt(gamma) n_j",
            "onebody": "G_jk=Tr(rho c_k^dagger c_j)",
            "error": "half trace/diamond distance; the script checks selected trace distances",
            "phase_kick_identity": "gamma D[n_j]=(gamma/4)(P_j rho P_j-rho), P_j=I-2n_j",
        },
        "runtime": {
            "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
        },
    }
    result["full_fock_reference_checks"] = check_fock_and_reference()
    result["detuned_full_fock_reference_checks"] = check_fock_and_reference(detuned=True)
    result["resolvent_absorption_checks"] = check_absorption_and_resolvent()
    result["finite_rate_window_survival"] = check_survival_window()
    result["gaussian_phase_kick_branches"] = check_gaussian_phase_kick_bound()
    result["native_band_edge_mode"] = check_native_cubic_mode()
    result["detuned_absorption_checks"] = check_detuned_absorption()
    result["staggered_native_modes"] = check_staggered_native_modes()
    result["bidirectional_boundary_port"] = check_bidirectional_port()
    result["filling_sensitive_count"] = check_filling_sensitive_count()
    result["runtime"]["elapsed_seconds"] = time.perf_counter() - started
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "passed": result["passed"], "output": str(args.output),
        "elapsed_seconds": result["runtime"]["elapsed_seconds"],
        "minimum_analytical_absorption_constant_at_b1": lower_absorption_constant(1),
        "largest_finite_survival_norm": max(x["all_input_survival_norm"] for x in result["finite_rate_window_survival"]),
        "largest_onebody_closure_error": max(x.get("onebody_closure_max_error", 0) for x in result["full_fock_reference_checks"]),
    }, indent=2))


if __name__ == "__main__":
    main()
