# Noise Assisted Fermionic Reset

**How much spatially distributed phase noise is needed to reset a quantum chain quickly?** A clean or periodically detuned fermion chain with one boundary loss port can retain coherent information for cubic time in its length. Adding independent, unobserved onsite dephasing makes complete reset take order $`N\log N`$ at fixed global accuracy. On the clean path this speed persists when every even-site phase bath is removed; concentrating noise on too few sites cannot work.

For $`N`$ modes, unit nearest-neighbor hopping, unit vacuum loss at one endpoint, and onsite dephasing rate $`\gamma=b/N`$ with fixed $`b>0`$, the reset time of this uniform device is

```math
\boxed{\displaystyle
t_{N,b}(\epsilon)=\Theta_b\!\left(N\log\frac{N}{\epsilon}\right),
\qquad N\ge1,\quad 0\lt \epsilon\le\frac12.}
```

Error is half the diamond distance from global vacuum replacement. The guarantee covers arbitrary many-body inputs and arbitrary external references. The constants are uniform when $`b`$ varies over a fixed positive compact interval.

| Result | Meaning | Proof |
|---|---|---|
| Weak-noise complete reset: $`\Theta_b(N\log(N/\epsilon))`$ | Static local dynamics erase the whole register and its reference correlations. | [Reset theorem](science/reset_theorem.md) |
| Identical coherent chain: $`\Omega(N^3\log(1/\epsilon))`$ | A band-edge mode makes the native noiseless device slow in the worst case. | [Native comparison](science/native_comparator.md) |
| Periodic detuning, bounded-total defects and uneven noise | The complete reset order persists, including when some sites have fixed-strength dephasing. | [Detuned reset theorem](science/detuned_reset.md) |
| Odd-site noise, even sites undamped | The same complete reset order uses only half the phase baths, uniformly in reservoir filling. | [Spatial coverage](science/spatial_coverage.md) |
| Unmonitored interval of length L | Complete reset requires at least a time proportional to the square of its length, regardless of the rates outside it. | [Coverage obstruction](science/spatial_coverage.md#coverage-obstruction-a-coherent-state-in-an-unmonitored-interval) |
| Any fixed rate window $`0\lt b_-\le b\le b_+\lt \infty`$ | Constant-factor rate error preserves the reset order. | [Uniform absorption](science/absorption.md) |

## Fast reset with a sublinear number of phase baths

On a clean path, [randomly placing O(√N log N) phase baths](science/extension.md) with total dephasing strength b gives the optimal reset order N log(N/ε) with high probability, uniformly in port filling. Placement is sampled once, before operation. The minimum number of sites remains open up to logarithmic factors.

[Worked exercise](learning/MILESTONES.md) · [Finite check](verification/check_extension.py)

## A cutoff for the long-range chain

[Dephased Spin Transport](https://github.com/GoGoKo699/Dephased-Spin-Transport) supplies the spectrum of an inverse-cube network with one absorbing end. The [critical reset theorem](science/critical_reset.md) shows how its rate and mode weight survive in the actual fermionic covariance. The [particle-count argument](science/extinction.md) converts this result to an error profile for every input and external reference.

In this separate device, fermions hop with real amplitude $`r^{-3/2}`$, every site dephases at unit rate and site 1 loses to vacuum at unit rate. With $`t_0=2N^2/\pi^2`$ and $`b_N=t_0/\log N`$, the limiting half-diamond error at fixed offset $`s`$ is

```math
d_N(t_0+s b_N)\to1-\exp(-A e^{-s}),\qquad A=1.2791649223\ldots .
```

The leading time is quadratic. The error there tends to 0.72173 and crosses one quarter about 1.49211 windows later. A fully occupied input asymptotically attains the profile. Long spin exchange has different signs across occupied spectators, so this conclusion concerns fermionic hopping.

## The nearest-neighbor results

The nearest-neighbor logarithmic lower bound is inherited from the Gaussian loss-action frontier in [Fermionic Reset Complexity](https://github.com/GoGoKo699/Fermionic-Reset-Complexity/tree/7cc91ccf5f1e7b503a95105b6d0b6885e1088349). The contribution here is attaining that order autonomously with a uniform nearest-neighbor chain, one continuously active sink, and bounded total phase-noise strength. [Relationship to earlier work](references/RELATED_WORK.md)

The detuned theorem applies whenever one energy interval supports uniformly bounded transfer matrices. It includes alternating onsite energies of fixed strength and bounded-total static defects. A defect-free staggered chain still has a cubic worst-input lower bound when dephasing is removed, with the same Hamiltonian and loss port.

The [bidirectional-port theorem](science/bidirectional_reset.md) extends complete reset to a reservoir that both injects and removes particles at the same endpoint. At fixed total contact strength, weak dephasing again gives a reset time of order N log(N/ε), uniformly in the bath occupation, including for a register initially entangled with a reference. The target is now the product state at the bath filling. In the matched clean or staggered device without dephasing, the slow coherent mode still requires cubic time.

## Why noise helps on the nearest-neighbor path

Some coherent hopping modes have very little amplitude at the loss port. Independent phase noise breaks their protection. An exact endpoint resolvent gives a size-independent probability that a localized particle is absorbed before its next dephasing event. A regenerative estimate turns that probability into an $`O_b(N)`$ absorption scale for every coherent one-particle input. The closed occupation equation and a vacuum-projection bound then control the full quantum channel.

At $`b=1`$, one explicit pair of finite-size bounds is

```math
-N\log\!\left[1-(1-\epsilon)^{1/N}\right]
\le t_{N,1}(\epsilon)
\le192N\left\lceil\log_2\frac{4N}{\epsilon^2}\right\rceil.
```

The constants are deliberately conservative. The nearest-neighbor theorem identifies the scaling, without claiming an optimal finite-size prefactor or a cutoff profile.

## How many sites need phase noise?

On the fixed clean path, weak dephasing only at odd-numbered sites retains the optimal reset order for every bath occupation. A finite-time free-evolution estimate shows that every initial state either visits the lossy boundary or encounters the observed sublattice. Accounting for the actual no-event dynamics gives a uniform probability of a physical event. The same endpoint-resolvent argument then controls the remaining absorption time.

Conversely, an unmonitored interval supports a slowly evolving band-edge wavepacket. For m dephased sites, at fixed global error at most one quarter, the longest such interval gives the necessary condition for retaining the fast order

```math
m=\Omega\!\left(\sqrt{\frac{N}{\log N}}\right).
```

The [spatial coverage theorem](science/spatial_coverage.md) uses no access to bath records and no restriction on the rate outside the unmonitored interval. Sublinear coverage suffices by the [sparse placement theorem](science/extension.md). Nonuniform engineered hopping is a different control model.

## Read the science

Start with the [scientific overview](science/README.md), the [spatial coverage theorem](science/spatial_coverage.md) and the [detuned reset theorem](science/detuned_reset.md). The [model](science/model.md), [uniform-chain absorption proof](science/absorption.md), and [complete reset theorem](science/reset_theorem.md) give the clean-chain proof and the common channel bounds. The [physical interpretation](science/interpretation.md) explains the resources, the role of independent noise, and the distinction between excitation transfer and erasing arbitrary quantum information. The [reference list](references/REFERENCES.md) identifies the primary precedents and pinned scientific accounts.

The [LLM reading guide](llms.txt) maps questions to authoritative files.

## Learn the argument

The [learning route](learning/README.md) uses [Landi, Poletti and Schaller’s review of boundary-driven systems](https://arxiv.org/abs/2104.14350v4). The [source bridge](learning/LANDI_BRIDGE.md) supplies a worked one-mode example and the project-specific steps from Lindblad dynamics to complete reset. [Thirty milestones](learning/MILESTONES.md) connect fourteen background targets to sixteen targets assembling the contribution.

## Reproduce the finite checks

```bash
python -m pip install -r verification/requirements.txt
python verification/check_model.py
python verification/verify_spatial_coverage.py verification/spatial_coverage_results.json
python verification/check_reset.py
```

The [verification guide](verification/README.md) describes the tested domains and [saved results](verification/results.json). Checks cover full Fock evolution, reference inputs, the resolvent, phase flips, uneven rates, onsite defects and the staggered coherent comparator. The bidirectional checks independently compare full Fock evolution with the fermionic dilation, including parity-odd matrix elements and both endpoint fillings. The spatial-coverage checks test both chain-length parities, the free endpoint observation, the competing-event probabilities, and the gap wavepacket witness at arbitrary filling.

## Scope

In the nearest-neighbor results, hopping strengths are uniform, the phase baths are independent and Markovian, and the loss bath is ideal vacuum. In the clean specialization the per-site noise rate is $`b/N`$, while the sum of dephasing coefficients is $`b`$. In the detuned theorem the sum of the local dephasing rates stays bounded and every site has an inverse-length lower bound. The spatial-coverage extension assumes clean uniform hopping and permits zero rates on alternate sites; its coverage converse permits arbitrary nonnegative static rates. All loss and dephasing evolution counts in the elapsed-time cost. There are no bath records, feedback, auxiliary register or active mode permutations.

The weak-noise nearest-neighbor vacuum result attains the loss-action order of the randomized quadratic class. The bidirectional result establishes the reset order for the stated single-port architecture and a frequency-independent reservoir occupation. Interacting controls have a different vacuum reset frontier. The native coherent comparison gives a cubic lower bound. Extensive nonperiodic disorder, thermalization to a Gibbs state of the hopping Hamiltonian and bath-generation costs require separate analysis.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
