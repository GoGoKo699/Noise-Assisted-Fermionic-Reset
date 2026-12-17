# Physical meaning and resource accounting

## Why adding noise helps this reset task

The hopping Hamiltonian transports many wave packets ballistically. Universal initialization must also handle specially chosen coherent states. Near a band edge, a native eigenmode has very small endpoint amplitude. One boundary sink then sees that mode only on a time scale proportional to the cube of the chain length. An initially localized excitation is a mixture of many band components and is a different benchmark.

Onsite number dephasing leaves the total particle number unchanged. It can nevertheless destroy the coherent mode structure that shields a particle from the sink. In the one-particle projector-jump description, each dephasing event selects a site; the time to the next such event is of order the chain length when $`\gamma=b/N`$. The resolvent estimate proves a positive chance of absorption during every resulting segment. It is this uniform regenerative probability, rather than a spectral gap alone, that supplies the complete reset guarantee.

## What the complete channel criterion adds

Let $`\mathcal R_0`$ replace the system by its global vacuum. Half-diamond error at most $`\epsilon`$ means that for every joint initial state $`\rho_{SR}`$,

```math
\frac12\left\Vert 
(\mathcal E_t\otimes\mathrm{id}_R)(\rho_{SR})
-|\mathrm{vac}\rangle\langle\mathrm{vac}|\otimes\rho_R
\right\Vert _1\le\epsilon.
```

The criterion controls the entire register and arbitrary correlations with an external reference. A small occupation at one selected site or a small density per site would allow a substantial probability that some unwanted particle remains. The expected-particle bound must therefore decrease by a factor proportional to $`N`$. That requirement produces the logarithm, and the inherited determinant converse shows that it cannot be removed within the stated randomized quadratic class.

No Gaussian input promise is used in the upper bound. The occupation matrix closes under the full Lindblad evolution even when the many-body state is nonGaussian. Its closed equation is sufficient because the vacuum is a pure target and nonvacuum probability is bounded by the total expected particle number.

At finite reservoir occupation the replacement state is mixed. Small deviations in the mean number alone cannot show that an arbitrary reference has decoupled. The [bidirectional proof](bidirectional_reset.md#dilation-bound-for-every-reference) compares the true channel with a full swap into the incoming bath state, conditional on each phase record. It then averages the distances, with the bath records inaccessible.

## Independent noise and two unravelings

The upper bound uses the one-particle localization representation. The lower uses an equivalent phase-flip representation. For $`n_j^2=n_j`$, define $`Z_j=I-2n_j=e^{i\pi n_j}`$. Then

```math
\gamma\mathcal D[n_j]
=\frac\gamma4\mathcal D[Z_j],
\qquad
\mathcal D[L](\rho)=L\rho L^\dagger-\frac12\{L^\dagger L,\rho\}.
```

The right side is a Poisson process of Gaussian onsite phase flips. Each trajectory has exactly the same boundary loss action. The ensemble state need not be Gaussian, but the inherited Gaussian determinant barrier applies on every phase-flip trajectory and survives averaging. Projective localization trajectories themselves are not used for that lower-bound argument.

Independent onsite noise is material. A single globally correlated jump proportional to total particle number would act as a scalar in the one-particle sector and would not provide the localization mechanism.

## Counted physical resources

| Resource | Supplied architecture |
|---|---|
| Quantum register | $`N`$ fermionic modes on a path |
| Coherent couplings | $`N-1`$ identical nearest-neighbor hopping terms of unit strength |
| Onsite energies | Static periodic profile, with an allowed size-independent bound on total defect strength |
| Particle-removing interface | One unit-rate vacuum-loss port at one endpoint |
| Phase noise in the uniform specialization | $`N`$ independent onsite number-dephasing terms, each at rate $`b/N`$ |
| Sum of dephasing coefficients in the uniform specialization | $`b`$, independent of the chain length |
| Dynamics | Static, time-independent Lindblad generator |
| Performance cost | Elapsed physical time, with all losses and phase-noise evolution included |

The inverse-size per-site rate can be miscalibrated by a fixed factor while remaining in a fixed interval $`b\in[b_-,b_+]`$ with $`0\lt b_-\le b_+\lt \infty`$. The reset order is uniform on such an interval. The [detuned theorem](detuned_reset.md) also allows heterogeneous rates and local hotspots with a positive inverse-size rate floor at each site and a fixed cap on the sum. Its transfer-band hypothesis covers static periodic detuning and bounded-total defects.

With hopping angular frequency $`J`$ and matched loss rate $`\kappa=J`$, rescaling time gives $`\gamma=bJ/N`$ and physical reset time $`\Theta_b(J^{-1}N\log(N/\epsilon))`$. The local hopping strength is bounded, while the total Hamiltonian strength grows with the number of bonds. The onsite energies and rate bounds scale with the same hopping frequency. The total phase exposure is the elapsed time times the sum of the rates, while the loss exposure is the elapsed time times the single port rate. The Hamiltonian budget is a local bound.

In the bidirectional version the same port has injection and loss fractions p and 1−p of its fixed total rate. Both contribute to contact exposure and neither provides a record. Its target is the product distribution at filling p. The added assumption is a frequency-independent reservoir occupation over the hopping band.

## Spatial coverage and the noise budget

A phase bath is an independent onsite number-dephasing term, not a global phase fluctuation. Its coefficient and its presence at a particular site are distinct resources. On the clean path the [odd-sublattice architecture](spatial_coverage.md) uses only the ceiling of N/2 independent local phase baths while retaining the same elapsed reset order, with the total dephasing strength bounded. It therefore removes half the individual noise interfaces without introducing active mode control.

An unmonitored interval has a different failure mode from the extended coherent slow eigenmode: a smooth band-edge packet confined to the gap changes by an order-one amount only on the squared-length time scale. Increasing dephasing strength outside the interval does not remove that obstruction. To preserve the fast reset order the number of sites carrying dephasing must grow at least as the square root of N/log N at fixed error. This is a necessary count within the clean **fixed uniform hopping** model, not a matching count frontier. The positive rate floor in the detuned theorem remains a separate sufficient condition. An engineered nonuniform exchange chain can spread loss rapidly without any phase bath.

## How to read the comparison

The clean and detuned noisy chains have a matching reset law. For both the clean and the defect-free staggered chain with dephasing removed, an explicit long-lived eigenmode gives a cubic lower bound. This establishes the autonomous speedup without assuming that an inverse spectral gap automatically equals a complete mixing time. The [native comparison](native_comparator.md) states precisely which upper and lower conclusions are proved.

The resource-class optimum comes from the established loss-action converse in [Fermionic Reset Complexity](https://github.com/GoGoKo699/Fermionic-Reset-Complexity/blob/7cc91ccf5f1e7b503a95105b6d0b6885e1088349/science/gaussian_bound.md). Active mode reshuffling or specially engineered couplings are different implementations of coherent transport. Interacting entropy compression can attain linear action and lies outside the noninteracting comparison class here.

Number dephasing conserves particles and can exchange hopping energy because $`[H,n_j]\ne0`$. The result counts bath coefficients and elapsed time. Heat, work and the cost of engineering the phase baths are separate resources.

[Return to the scientific route](README.md).
