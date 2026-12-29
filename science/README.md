# Noise-assisted complete reset with one boundary port

A single boundary loss port can empty a clean or periodically detuned fermion chain very slowly. Coherent states concentrated near the edge of the hopping band have little amplitude at the lossy endpoint and survive for cubic time in the chain length. Independent phase noise destroys that long-lived mode information while leaving the vacuum unchanged.

The result concerns the complete quantum channel: after the stated time, every initial state is close to the vacuum and its correlations with any external reference have been removed. It therefore addresses initialization of the whole register, rather than the transfer efficiency of one selected excitation.

For $`N`$ modes, unit nearest-neighbor hopping and unit boundary loss, set the onsite number-dephasing rate to $`\gamma=b/N`$, with any fixed $`b>0`$. If $`t_{\rm reset}(N,\epsilon;b)`$ is the first time the half-diamond distance to vacuum replacement is at most $`\epsilon`$, then

```math
t_{\rm reset}(N,\epsilon;b)
=\Theta_b\!\left(N\log\frac{N}{\epsilon}\right),
\qquad N\ge1,\quad 0\lt \epsilon\le\frac12.
```

The constants can be chosen uniformly when $`b`$ lies in any fixed positive compact interval. The rate need not be tuned to one exact coefficient. The same uniform coherent chain with $`\gamma=0`$ has a worst-input lower bound of order $`N^3\log(1/\epsilon)`$.

The [detuned theorem](detuned_reset.md) gives the same complete reset order for periodic onsite profiles with bounded-total static defects, independent heterogeneous phase noise above an inverse-size floor and bounded total dephasing strength. A defect-free staggered chain retains the cubic lower bound with the same sink when dephasing is turned off.

The [bidirectional-port theorem](bidirectional_reset.md) keeps the same total boundary rate but lets the reservoir add particles as well as remove them. Weak independent dephasing again achieves the same complete reset order for the product state at the reservoir filling. A dilation comparison replaces the vacuum projection in the upper proof. In the converse, two number measurements control the effect of the equilibrium filling fluctuations.

The [spatial coverage theorem](spatial_coverage.md) shows that dephasing restricted to odd sites still gives the complete reset order on the clean path, at any bath filling. In contrast an interval with no phase bath and no sink forces a waiting time at least proportional to the square of the interval length. This gives a necessary dephaser count of order at least the square root of N/log N for the fast fixed-error reset law. It is not yet a matching count characterization.

## Critical long-range hopping

A separate unit-rate problem has real inverse-three-halves hopping and a single vacuum sink. The [critical spectral calculation](critical_reset.md) gives a quadratic cutoff time with leading coefficient 2/π² and a window smaller by a factor of log N. The [count and reference proof](extinction.md) identifies the entire error curve. Its factorial-moment comparison works after averaging over the noise. Both the Hamiltonian and the total dephasing budget differ from the path above.

## Follow the argument

| Scientific question | Authoritative account |
|---|---|
| Which channel, rate convention, error and resources are fixed? | [Model and statements](model.md) |
| How can one noisy particle reach a single boundary quickly from every state? | [Resolvent and absorption](absorption.md) |
| Which static detunings and nonuniform dephasing rates retain the reset order? | [Detuned reset](detuned_reset.md) |
| Why does particle survival control an arbitrary reference-entangled register, and why is the logarithm necessary? | [Complete reset theorem](reset_theorem.md) |
| What changes when the port injects particles as well as removing them? | [Bidirectional boundary reset](bidirectional_reset.md) |
| Can the number of local phase baths be reduced, and what spatial coverage is necessary? | [Sublattice construction and gap obstruction](spatial_coverage.md) |
| Which exact coherent state forces a cubic native waiting time? | [Native coherent comparison](native_comparator.md) |
| What does the result mean for initialization and resource accounting? | [Physical interpretation](interpretation.md) |
| Which ingredients are inherited and what operational statement is added? | [Related work](../references/RELATED_WORK.md) |
| Which finite identities and examples can be reproduced? | [Verification](../verification/README.md) |

## Nearest-neighbor proof in one paragraph

In a one-particle representation, an unobserved dephasing jump localizes the surviving particle to a site. The endpoint Green function has an exact tridiagonal formula. Integrating a fixed central frequency band proves that, from every site, absorption at the sink occurs before the next localization with a probability bounded below independently of $`N`$. A regenerative estimate gives an $`O_b(N)`$ absorption time for every coherent one-particle input. Iteration reduces the expected remaining particle count below $`\epsilon^2`$ in $`O_b(N\log(N/\epsilon))`$ time. Gentle vacuum projection then gives the full reference-sensitive channel bound. A separate, equivalent phase-flip representation transfers the established Gaussian determinant barrier and proves the matching lower order.

For the odd-site construction, the first event is not uniformly frequent at each instant: free sublattice observability and endpoint admissibility give an integrated event probability even in the killed evolution. The gap obstruction uses an approximate band-edge eigenvector as a worst-input witness, independent of how much dephasing is supplied elsewhere.

The two representations are mathematical descriptions of the same unobserved noise. No localization outcomes or phase-flip records are supplied to a controller.

## Scope of optimality

The lower bound compares protocols built from quadratic coherent dynamics, classical randomization over such dynamics, and the same single vacuum-loss port. The static clean and detuned devices attain that order. The earlier [Fermionic Reset Complexity](https://github.com/GoGoKo699/Fermionic-Reset-Complexity/tree/7cc91ccf5f1e7b503a95105b6d0b6885e1088349) result already permits interacting control to remove the logarithmic loss-action overhead. Here the scientific addition is a local autonomous realization of the noninteracting optimum.

The [physical resource account](interpretation.md#counted-physical-resources) specifies the tolerated detuning and rate budgets. General extensive disorder, energy-resolving thermal reservoirs and the thermodynamic cost of creating the baths require separate analysis.

## Fast reset with a sublinear number of phase baths

On a clean path, [randomly placing O(√N log N) phase baths](extension.md) with total dephasing strength b gives the optimal reset order N log(N/ε) with high probability, uniformly in port filling. Placement is sampled once, before operation. The minimum number of sites remains open up to logarithmic factors.
