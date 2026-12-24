# Relationship to earlier work

[Repository](../README.md) · [References](REFERENCES.md)

## The contribution after the known ingredients are credited

The hopping Hamiltonian, onsite number dephasing, boundary loss, closed equations for two-point functions, and noise-assisted transport mechanism all have established precedents. This project uses those ingredients to prove a complete reset guarantee for one fixed, spatially local architecture.

Set the nearest-neighbor hopping and single boundary-loss strengths to one and the onsite dephasing rate to $`\gamma=b/N`$, for any fixed $`b>0`$. The resulting time-independent channel resets every input, including inputs entangled with an arbitrary reference, in time of order $`N\log(N/\varepsilon)`$ for $`0\lt \varepsilon\le1/2`$. The constants are uniform on fixed positive compact intervals of $`b`$. A trajectory-wise determinant bound supplies the matching order. With dephasing removed and the same native Hamiltonian and sink retained, a slow one-particle state gives a cubic lower bound at fixed error. A matching cubic upper bound for that native channel is not part of the result.

The specific upper-bound step developed here is a uniform lower bound on the probability of absorption **before the next dephasing localization**, starting at any site. A finite-path resolvent estimate proves that bound at a dephasing rate that decreases with system size. A regenerative argument then controls the survival of every initial one-particle state. Two-point closure and a vacuum-projection estimate lift that control to the full replacement channel. The argument does not turn an asymptotic spectral gap into a mixing-time assertion.

## The closest dephasing-chain accounts

**Alba [Alba25](REFERENCES.md#alba25) studies essentially the same correlation dynamics.** The paper treats uniform hopping, onsite number dephasing, and loss at the two ends; it also identifies the unequal-boundary-rate variation. Its Bethe ansatz constructs the spectrum and eigenvectors of the two-point generator and describes the diffusive band and late density evolution. The shared model and its exact correlation analysis are credited here.

The displayed large-size gap expansion and density asymptotics keep the noise parameters fixed and use their stated asymptotic assumptions. They do not by themselves give a size-uniform survival estimate after substituting $`\gamma=b/N`$, nor a matching complete-register reset law. The present proof addresses that joint weak-noise/large-size regime directly. Changing two sinks to one is an architectural choice, not the sole basis of the contribution.

**Turkeshi and Schiró [TS21](REFERENCES.md#ts21) supply particularly close tools.** They study uniform spinless hopping with bulk dephasing, particle injection at one end, and extraction at the other. Their stationary task concerns current, density profiles, and Green functions. Section III.1 gives two-point closure despite the non-Gaussian averaged state. Section III.2, Eqs. (30)–(34), gives finite-path tridiagonal resolvents with imaginary broadening and boundary terms; Section III.4 discusses the quadratic noisy-Hamiltonian unraveling. Those methods are credited here. The added conclusion is the uniform absorption estimate and its complete-reset consequence, rather than a new solvability method or stationary transport formula.

More generally, Hermitian quadratic jumps need not preserve Gaussian states even when the equations for correlation functions close. This distinction is part of the established quadratic-Lindblad framework [BZ22](REFERENCES.md#bz22). Exact dephasing-chain spectral methods also precede these boundary analyses [MEP16](REFERENCES.md#mep16). The upper proof therefore applies the closed particle-number equation to arbitrary states; it does not assume that the many-body channel is Gaussian.

## Weak noise and fast mixing are established ideas

Žnidarič [Z15](REFERENCES.md#z15), Sec. III.A, analyzes the XX chain with bulk dephasing and identifies an inverse-length crossover scale between weak-noise and diffusive spectral behavior. The same paper studies cubic gap scaling in boundary-dissipated integrable chains. Thus an inverse-length useful dephasing scale, and the presence of slow coherent boundary modes, are inherited physical insights. The bulk-only model conserves particle number and does not reset to vacuum; its spectral conclusions are not the uniform survival estimate used here. Rate conventions differ, so numerical coefficients are not transferred between generators without conversion.

Fedichkin, Solenov, and Tamon [FST06](REFERENCES.md#fst06) derive low- and high-decoherence mixing behavior for continuously monitored quantum walks on cycles. Richter [R07](REFERENCES.md#r07) establishes fast mixing of decoherent walks on periodic lattices and explains robustness under different measurement-time distributions. These works already show that suitable decoherence can improve quantum-walk mixing. Their output is a position distribution approaching uniformity, rather than complete many-fermion replacement through a persistent vacuum sink. The present result does not claim the first noise-assisted relaxation mechanism or the first useful inverse-length noise rate.

## Excitation transfer and complete reset ask different questions

Plenio and Huelga [PH08](REFERENCES.md#ph08) establish dephasing-assisted excitation transfer in quantum networks. Their uniform-chain discussion considers an excitation initially localized at one end and measures the population delivered to a sink. In that task they found no dephasing benefit in the stated finite-chain searches and gave short-chain analytical checks. This does not conflict with the reset result: a worst-input replacement-channel task also includes slowly absorbed coherent mode states and extensively occupied inputs. No claim is made that dephasing improves every localized excitation-transfer experiment.

Zhang, Celardo, Borgonovi, and Kaplan [ZCBK17](REFERENCES.md#zcbk17) further analyze ballistic transfer in disordered chains and already find inverse-length or inverse-square-root-length optimal dephasing scales in different regimes. Their result concerns a different transfer objective and does not supply the whole-register reset bound.

Riberi [R26](REFERENCES.md#r26) solves a coherent half-line walk with a Lindblad boundary sink, including its exact propagator, absorption statistics, and boundary-localized mode. It provides a close analytic account of the lossy endpoint. The present finite-chain bound includes repeated bulk localization and controls all initial states; it is not an assertion about the half-line walk's total absorption probability.

## The reset lower bound is inherited

The public scientific account **Fermionic Reset Complexity** [FRC](REFERENCES.md#frc) proves that Gaussian reset through a single vacuum-loss port needs damping action of order $N\log N$ at fixed global error, allowing arbitrary prescribed quadratic control and input-independent classical randomization. Its construction attains that order by equal mode exposure, with coherent synthesis and locality unpriced.

The logarithmic bottleneck is therefore not a new discovery of this project. Here, the same determinant mechanism is specialized to number-conserving stochastic phase trajectories. A fully occupied input gives an explicit lower bound with the dependence $N\log(N/\varepsilon)$. Averaging the trajectories preserves the population bound even though the resulting state can be non-Gaussian.

The additional capability is attaining that reset order with fixed nearest-neighbor hopping, one continuously active sink, and unobserved onsite dephasing, without active mode permutations or access to noise records. This is a local autonomous realization of the known resource order. It is not a separation from all noiseless control protocols.

**Boundary Memory Erasure** [BME](REFERENCES.md#bme) is another related public account, but its carrier is a constrained qutrit chain: vacancies and two spin labels, with the ordered spin word preserved by hopping. Its final erasure target is completely mixed, and its drain/refill and filling-threshold results depend on that spin-order memory. The present spinless fermion model instead targets the vacuum and supplies bulk dephasing. Neither theorem is transferred to the other's model.

## Detuning and nonuniform dephasing

The [detuned reset theorem](../science/detuned_reset.md) uses the standard periodic Jacobi transfer matrices and Prüfer variables covered in [Teschl](REFERENCES.md#t00), Chapters 4 and 7. The new absorption estimate bounds the full complex denominator, compares the complex suffix determinant with the real one, and integrates the real determinant using its rotating phase. This gives a length-independent absorption opportunity uniformly over all localized inputs, even with varying rates.

[Zhang et al.](REFERENCES.md#zcbk17) study mean transfer time of a single excitation in a similar hopping and sink geometry with static disorder. Their inverse-size dephasing scale is a precedent. The deterministic bounded-transfer setting here supports a worst-input guarantee and the subsequent complete reset result, including arbitrary external references. [Moix, Khasin, and Cao](REFERENCES.md#mkc13) explain how the diffusion constant depends on the localization length for a genuinely disordered one-dimensional model. A fixed Bloch-band estimate requires conditions that may fail in that transport regime.

The [staggered coherent comparison](../science/detuned_reset.md#matched-coherent-comparator-for-a-defect-free-period-two-chain) uses a periodically detuned Hamiltonian with the same sink and no dephasing. Its slow mode is proved for both length parities. The inherited Gaussian loss-action bound applies to both clean and detuned noisy devices.

## Scope of the comparison

This comparison uses the primary versions and pinned public accounts identified in the [reference list](REFERENCES.md). It supports the stated relationship to those sources, rather than an exhaustive priority claim. The result assigns a reset time in an ideal Markovian model. It does not establish a heat or work advantage, an efficient method for generating the noise, or superiority over arbitrary classical or interacting reset architectures.

## Bidirectional boundary reset

[Coppola, Landi, and Karevski](REFERENCES.md#clk23) derive closed two-point dynamics for local gain, loss, and dephasing. Their model includes the shifted occupation equation used here. Their hydrodynamic analysis treats density and transport observables. [Vernier](REFERENCES.md#v20) studies mixing of the whole system state under different quadratic gain/loss models, using trace distance without an external reference. The present single-port chain has additional quadratic dephasing jumps and asks for diamond-norm replacement at a prescribed bath occupation.

The fermionic Gaussian normal form and composition have earlier treatments in [Greplová and Giedke](REFERENCES.md#gg18) and [Swingle and Wang](REFERENCES.md#sw19). [Barthel and Zhang](REFERENCES.md#bz22) analyze both operator parity sectors for quasi-free generators and treat the distinct closure properties of generators with quadratic jumps. The [bidirectional proof](../science/bidirectional_reset.md) uses a parity conjugation to apply a bath dilation to every system matrix and any reference. A comparison with full swaps bounds the branch error in terms of attenuation. The same one-particle survival estimate then gives the upper bound even though the averaged channel need not be Gaussian.

The determinant obstruction is inherited from the vacuum loss-action comparison. At an interior filling, total occupation of the target itself fluctuates. A single total-count test applied to every unobserved branch turns the determinant into a lower bound that depends on filling and requires no phase record. Together these bounds give the complete reset scaling for the fixed bidirectional port. The exact leading coefficient and a possible cutoff profile remain open.

## Spatially intermittent dephasing

[Taylor and Scardicchio](REFERENCES.md#tsc21) study randomly positioned local dephasing in a boundary-driven Anderson insulator. Their resistance-scaling analysis identifies rare coherent insulating regions without a local phase bath. Spatially heterogeneous dephasing and slow transport through unmonitored regions are therefore established mechanisms. The present coverage result assumes **no onsite disorder**, measures full replacement rather than stationary conduction, and uses a worst coherent band-edge wavepacket. Its squared-length obstruction is independent of the rate outside the unmonitored interval and gives a necessary count of noisy sites. It does not transfer their disorder-induced subdiffusion law to the clean chain.

[Žnidarič](REFERENCES.md#z15), Sec. IV.C, Eqs. (20)–(22), treats boundary dephasing and finds a cubic time scale in the one-particle sector of the boundary-dephased XXZ system. This is an earlier distinction between where dissipation acts and how it relaxes the chain. The [coverage obstruction](../science/spatial_coverage.md#coverage-obstruction-a-coherent-state-in-an-unmonitored-interval) instead handles arbitrary static positions and nonnegative strengths in the fixed unit-hopping, one-port replacement task, at any of the stated flat occupations. It requires no spectral-gap-to-mixing-time conversion.

The positive [odd-sublattice theorem](../science/spatial_coverage.md) supplies the complementary all-input mechanism: free sublattice observation and a size-independent bound on free endpoint observation control the first event in the killed dynamics. The tridiagonal Green-function method from Turkeshi–Schiró, the positive-transfer integration and the full-channel lift remain inherited. The semidefinite tail comparison removes the former positive-floor condition. This does not demonstrate an optimal dephaser count or a broad robustness statement for detuned chains.

An essential internal contrast is [Quantum Single-Sink Reset](REFERENCES.md#qssr), which engineers nonuniform static nearest-neighbor couplings through inverse spectral design. Such a device can reset rapidly without dephasing. Likewise the arbitrary Gaussian control model of [Fermionic Reset Complexity](REFERENCES.md#frc) permits global mode exposure and twirling. The new spatial-count constraint applies only to the specified fixed uniform hopping, not to either wider control class. The action lower bound remains inherited.

## Critical long-range hopping and extinction

The [interval theorem](https://github.com/GoGoKo699/Dephased-Spin-Transport/blob/d8f0e3ae55583f3af1f0cfa80eedf3b78f044ed9/science/critical-interval.md) supplies the mixed-boundary spectrum, the sine estimate for the static coherence correction and the additive constant in the rate. Here the [dynamical proof](../science/critical_reset.md) controls the frequency dependence, projection and remaining modes. The [count proof](../science/extinction.md) obtains the vacuum profile despite the failure of exact Gaussian factorization. This concerns unit dephasing per site, a different budget from the weak-noise path.

[Catalano et al.](https://arxiv.org/abs/2212.07744), supplementary Eq. (S30), exhibit the critical Fourier singularity in a strong-dephasing description. [Sarkar, Agarwalla and Bhakuni](https://arxiv.org/abs/2310.01323) and [Sarkar et al.](https://arxiv.org/abs/2510.04062) study long-range stationary transport and finite-size effects. [Alba](https://arxiv.org/abs/2309.12978) analyzes the two-point spectrum with short-range hopping and boundary loss. The present calculation requires a transient estimate at one vacuum port and the slow-mode overlap in the full-input count.

[Barthel and Zhang](https://arxiv.org/abs/2112.08344) treat hierarchies of correlation functions for quadratic Hermitian jumps. [Vernier](https://arxiv.org/abs/2004.11788) studies cutoff in two quadratic fermionic models. [Salez](https://arxiv.org/abs/2201.03463) uses negative dependence to analyze reversible classical exclusion with reservoirs. The exterior-power inequality here acts on the quantum factorial matrices, and the total-charge noise estimate includes an arbitrary quantum reference. The [review by Landi, Poletti and Schaller](https://arxiv.org/abs/2104.14350v4) provides the common background in local dissipators, dephasing and covariance equations.
