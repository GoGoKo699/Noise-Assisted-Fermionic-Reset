# Finite diagnostics

Run the deterministic checks from the repository root:

```bash
python -m pip install -r verification/requirements.txt
python verification/check_model.py
python verification/verify_spatial_coverage.py verification/spatial_coverage_results.json
```

The script writes [results.json](results.json). The saved run used Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. It takes a few seconds in the recorded environment. These are floating-point consistency checks. See the [vacuum](../science/reset_theorem.md), [detuned](../science/detuned_reset.md) and [bidirectional](../science/bidirectional_reset.md) proofs for arbitrary lengths.

## What is checked

| Comparison | Tested scope | Consequential failure it can expose |
|---|---|---|
| Full Fock GKSL evolution versus the closed one-particle equation | Two to four modes, exact Jordan-Wigner operators, two times each | Fermionic signs, rate factors, covariance convention, or an unintended Gaussian-input restriction |
| Reference-entangled input versus vacuum replacement | One reference qubit; even-parity system branches; the system input has Wick defect 1/4 | Loss of the reference marginal, incorrect half-distance convention, or misuse of occupation as a channel bound |
| Chebyshev resolvent versus direct matrix inversion | Two to 64 sites; three rate factors; five energies and selected source sites | Port sign, cofactor indices, complex branch or normalization errors |
| Lyapunov absorption versus the resolvent integral | All source sites in the finite sizes; direct quadrature at eight sites | A missing competing-dephasing hazard or Fourier/Plancherel factor |
| Absorption plus dephasing probabilities | Two to 64 sites; rate factor 1/2, 1 and 2 | Segment probability conservation or the segment-duration bound |
| Adjoint survival effect | Eight to 64 sites; the same rate window; time 4N | A claim based only on localized inputs rather than the worst coherent one-particle input |
| Exact parity-kick generator identity | Two to four Fock modes | Incorrect transfer of the Gaussian converse to the non-Gaussian averaged channel |
| Deterministic Gaussian phase-kick branches | Two to four modes; two prescribed kick records; maximally mixed and fully occupied inputs | The loss-action determinant identity, Gaussian vacuum formula, or either finite-time witness bound |
| Detuned full Fock evolution and reference tests | Two to four modes with staggered energies, a local energy defect and a strong rate at one site | Failure of the heterogeneous covariance or phase-kick normalization |
| Detuned cofactor and competing events | Lengths 23, 24, 71 and 72, two onsite defects and a fixed-strength dephasing hotspot | Incorrect determinant domination, rotation identity or state-dependent localization hazard |
| Staggered coherent slow mode | Both length parities through 129 sites and three stagger amplitudes | Wrong band-edge root or population-decay coefficient |
| Native slow coherent mode | 16 to 128 sites without dephasing | A missing factor of two between amplitude damping and one-particle population survival |
| Bidirectional Fock evolution versus Gaussian dilation | One to four sites, five reservoir fillings and two elapsed times with prescribed phase kicks | Incorrect parity dressing, a reference-dependent swap error, a gain/loss normalization error or a wrong count distribution |
| Filling-sensitive count witness | 64 attenuated orbitals with four bath fillings and four elapsed times | The direction of the occupation shift or a misapplied variance or contact-action bound |

The reference test uses a state of the form (vacuum with reference 0 + an even occupied pattern with reference 1)/sqrt(2). Its system marginal violates Gaussian Wick factorization by 1/4. The closure check therefore tests an allowed non-Gaussian system input. The trace distance is checked for this explicit input; the script does not compute or optimize the full diamond norm.

## Recorded observations

The largest one-particle closure error in the saved Fock checks is below 2e-16. The largest direct-resolvent discrepancy is below 3e-14, and the largest segment conservation discrepancy is below 7e-14.

At 64 sites and time 4N, the maximum survival over all coherent one-particle inputs is:

| Dephasing rate | Survival norm |
|---|---:|
| (1/2)/N | 0.390087 |
| 1/N | 0.222770 |
| 2/N | 0.155659 |

For rate 1/N, the analytic absorption lower constant is approximately 0.0105641. The directly evaluated minimum site absorption probability at 64 sites is approximately 0.324131. The proof deliberately uses a conservative bound.

The native slowest population-decay rate multiplied by N^3 rises from 13.5592 at 16 sites to 15.4975 at 128 sites, consistent with the derived limiting value 8 pi^2/5, approximately 15.7914. This finite sequence supports the rate convention; it does not prove an asymptotic law.

## Detuning and rate variation

The nonuniform test compares the full resolvent with its tail cofactor. It evaluates the real tail's differentiated recurrence and checks that adding the positive imaginary diagonal cannot decrease its absolute determinant. The two competing effects, sink absorption and localization, are solved by independent Lyapunov equations and sum to the identity. A third equation checks the worst-input mean interval bound. Direct quadrature verifies the endpoint absorption convention in one case.

A fixed onsite stagger of 0.9, total static defect strength 1.4 and an additional rate of 0.9 at one site were used for lengths 23, 24, 71 and 72. The smallest site absorption probabilities ranged from 0.03168 to 0.04408. For lengths 128 and 129, the coherent band-edge rates were within 5% of the predicted leading constants for both parities at all three stagger amplitudes. The [saved results](results.json) include the numerical residuals.

## Two different noise descriptions

The upper proof uses projective one-particle dephasing events because they localize a surviving particle. The lower proof uses the exact identity

```math
\gamma\mathcal D[n_j](\rho)
=\frac\gamma4(Z_j\rho Z_j-\rho),
\qquad Z_j=I-2n_j=e^{i\pi n_j}.
```

Its Poisson phase-flip trajectories are Gaussian. Projective-jump trajectories need not be Gaussian. The checks compare the two unconditional generators exactly in finite Fock space and test the Gaussian attenuation formulas on prescribed phase-flip records. They do not treat a sampled trajectory average as proof of the identity.

## Bidirectional boundary port

For each case the Fock calculation uses the original boundary creation and annihilation operators. The separate dilation calculation constructs the passive unitary from the singular values of the one-body transfer and acts on Fock space through its exterior powers. The joint input contains coherence between even and odd system parity correlated with a reference qubit. The test also replaces all rotations by full swaps and compares the resulting channel output with the product target and the original reference marginal.

Across 40 cases the maximum entry error between the Fock and dilation outputs was below 2e-15. The full-swap error was below 2e-16. The count distributions for the reference-free extremal input agreed with sums of independent Bernoulli variables below 9e-16, and shifted covariances in the full, unconditioned channel agreed with the one-particle equation below 3e-15. The 64-orbital checks verify the common-threshold and normalized mean bounds on specified attenuation spectra. They isolate the counting argument from the dynamics of the spatial chain.

## Spatial coverage

The [spatial-coverage verifier](verify_spatial_coverage.py) evaluates the time-integrated free Gramians from the path sine eigenbasis, the smallest probability of an event from the exact damped no-event matrix, and the sink-before-localization probabilities from an independent integrated-observable Lyapunov equation. It also constructs smooth compactly supported gap wavepackets, checks the band-edge residual and compares the no-event survival witness with the exact positive one-body killed semigroup. The shifted-covariance occupation test applies at five bath fillings, including both vacuum and full occupancy.

The [saved results](spatial_coverage_results.json) cover 39 odd-sublattice cases with rates b = 0.25, 1, 4 through 129 sites and both parities, plus seven unmonitored-gap cases through gap length 64. In this run the smallest free odd observation fraction was 0.4580235 (the proof uses 0.375), the largest free endpoint Gramian was 4.169335 (the proof bound is 300), the smallest first-event probability was 0.2223438, and the smallest localized absorption probability was 0.1388406. The smallest filling-uniform gap witness was greater than 0.49848, above the analytic bound 49/128.

These finite checks test the proof conventions and its most consequential steps. They neither optimize the dephaser locations nor establish scaling by fitting numerical data. See the [analytic theorem](../science/spatial_coverage.md) for all lengths and arbitrary-reference lift.

## Critical long-range hopping

Run the following command from the root for the [saved run](critical_results.json). Omitting the size list stops at 128.

```sh
python verification/check_reset.py --sizes 8 16 32 64 128 256
```

The [script](check_reset.py) evolves the full Fock Lindbladian at 2 through 5 sites and three times per size. It checks the one-body equation, every particle and hole comparison, the count inequalities and the minimum eigenvalue of the vacuum effect. At five sites and time 12.5, the actual variance is 0.669151 against a bound of 0.902227. Gaussian factorization overestimates the vacuum probability by 0.054055. Replacing fermion hops by spin exchanges changes the mean from 1.247531 to 1.274966.

The table reports rate times N squared and the slow coefficient in the mean divided by N. Both static networks have unit killing. The contact version includes the 3/2 damping on incident edges. For the actual generator a matrix-free solve uses the identity as starting vector and a transpose pairing for the weight. A separate dense left/right calculation checks this pairing at eight sites.

| Modes | Actual rate | Bare | Contact | Actual weight | Bare | Contact |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 3.58562 | 4.78476 | 4.30768 | 0.95708 | 0.96130 | 0.95684 |
| 16 | 5.41138 | 7.32963 | 6.69278 | 0.94643 | 0.94613 | 0.94850 |
| 32 | 8.01240 | 10.56822 | 9.85604 | 0.93674 | 0.92743 | 0.93380 |
| 64 | 11.43220 | 14.32324 | 13.64204 | 0.92428 | 0.90694 | 0.91444 |
| 128 | 15.52582 | 18.34706 | 17.77624 | 0.90833 | 0.88740 | 0.89402 |
| 256 | 20.00029 | 22.42740 | 21.99640 | 0.89065 | 0.87086 | 0.87581 |

All reported eigenpair residuals were below 2e−13. The finite calculations check signs, rates, normalization and the distinction between the three models. The [spectral proof](../science/critical_reset.md) gives the uniform remainder. The [count proof](../science/extinction.md) establishes the limit in half-diamond norm.

## Hosted mathematics

The [read-only capture workflow](../.github/workflows/hosted-math.yml) opens the exact proposed GitHub revision at desktop and narrower widths. It compares each accessible MathML structure with MathJax compiled from that same source, checks expression text and display geometry, and retains HTML, screenshots and reports as a CI artifact. The [capture helpers](hosted_math/capture_hosted_math.cjs) and [text checker](hosted_math/check_rendered_math.py) can also run locally with Playwright, Chromium and MathJax. The workflow uses pinned actions, grants only content read access, and does not execute on external-fork pull requests.

This checks rendering and source correspondence. It does not establish the scientific claims, and screenshot review remains necessary to assess readability. Artifacts have a fourteen-day retention period; the mathematical source and reproduction scripts remain in the repository.

## Limits

The floating-point results sample the stated models. The proofs supply the uniform constants and the arbitrary-reference bounds. For the bidirectional port the target uses a flat reservoir occupation, so a Gibbs target for the hopping Hamiltonian lies outside this test. The analytical absorption proof uses its stated block constant. The finite 4N survival calculation records separate observations.

## Fast reset with a sublinear number of phase baths

From the repository root run `python3 verification/check_extension.py`. The [script](check_extension.py) checks finite instances of the [argument](../science/extension.md). Its assertions do not certify the general theorem.
