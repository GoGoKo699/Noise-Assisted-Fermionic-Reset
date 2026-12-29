# Thirty milestones for one-port fermionic reset

[Learning route](README.md) · [Source bridge](LANDI_BRIDGE.md) · [Scientific route](../science/README.md)

The first **14 background milestones** build the common language of local baths, fermionic occupations, references and particle counting. The **16 narrative milestones** need room for two proofs. The weakly dephased path uses repeated absorption opportunities. Long-range hopping at unit dephasing requires a precise decay rate and the probability that the last particle has left.

Section numbers refer to Landi, Poletti and Schaller, [*Non-equilibrium boundary-driven quantum systems: models, methods and properties*, arXiv v4](https://arxiv.org/pdf/2104.14350v4). They identify physical and mathematical background. The linked project pages supply the reset arguments, including the channel norm and exterior-power estimates.

## Background and preliminaries

### M01 Register and vacuum

**Question** What does it mean to empty the whole register?

**Target** Identify the occupation basis of $`N`$ fermionic modes, the $`2^N`$-dimensional state space and the unique zero-particle vector. Explain why a single remaining particle defeats vacuum reset even when its density tends to zero.

**Connection** This starting point turns a local occupation variable into a global target.

**Sources** II.B · [Register and generator](../science/model.md#register-and-fixed-generator)

### M02 Replacement with a reference

**Question** Which information must disappear if the register starts correlated with an external system?

**Target** Specify the output of replacement as the prescribed register state tensored with the input reference marginal. Work this out for one half of a Bell pair.

**Connection** M01 sets the system target. The reference distinguishes erasure of all correlations from a correct local population.

**Sources** [One-mode example](LANDI_BRIDGE.md#a-one-mode-example) · [Error and elapsed time](../science/model.md#error-and-elapsed-time)

### M03 Global accuracy

**Question** How does a state test become a uniform guarantee for a channel?

**Target** Distinguish half trace distance, half diamond distance and a number expectation. Explain the different roles of one witness input for a lower bound and the supremum over joint inputs for an upper bound.

**Connection** M02 fixes the joint state to compare against. Contractivity and stationarity make the resulting error nonincreasing in time.

**Sources** [Channel criterion](../science/model.md#error-and-elapsed-time) · [Physical meaning](../science/interpretation.md#what-the-complete-channel-criterion-adds)

### M04 Exclusion and occupation

**Question** What can an occupation matrix tell us about a correlated state?

**Target** Use the canonical anticommutation relations to bound the occupation of each normalized orbital by one. Deduce $`0\preceq C\preceq I`$ and identify $`\mathrm{Tr}\,C`$ with the expected total count.

**Connection** M01 and M03 give a global goal. A matrix with only $`N^2`$ entries can already bound how far the system is from that goal.

**Sources** III.B · [One-body equation](../science/model.md#one-body-equation-without-a-gaussian-input-assumption)

### M05 The sign of a long hop

**Question** When can a spin exchange stand in for fermionic hopping?

**Target** Compare moving a fermion from site 1 to site 3 past a filled site 2 with exchanging the two outer spins. Explain why the Jordan–Wigner string disappears on a nearest-neighbor bond and changes this longer hop.

**Connection** M04 fixes the operator ordering. It determines which transport calculations apply beyond the one-particle sector.

**Sources** [Short bonds](../science/model.md#register-and-fixed-generator) · [Long hops](../science/critical_reset.md) · [Finite checks](../verification/README.md)

### M06 Markov dynamics

**Question** What physical evolution does the master equation specify?

**Target** Read the Hamiltonian and positive-rate Lindblad terms as a time-independent generator. Explain why the full channel preserves trace and composes over consecutive time intervals.

**Connection** M02 and M05 put the hopping and the untouched reference into a single evolution. This is the channel whose error M03 measures.

**Sources** II.B and III.A · [Fixed generator](../science/model.md#register-and-fixed-generator)

### M07 The boundary port

**Question** How quickly can the port change the total occupation?

**Target** Derive the continuity equation for the total count. At unit loss its derivative is minus the occupation at site 1. With injection fraction $`p`$ the derivative becomes $`p-C_{11}`$.

**Connection** M04 and M06 distinguish the local rate from the rate at which hopping delivers particles to that site.

**Sources** II.B and II.D · [One mode](LANDI_BRIDGE.md#a-one-mode-example) · [Reservoir filling](../science/bidirectional_reset.md#model-and-reset-order)

### M08 Number dephasing

**Question** How can phase noise help remove particles if it conserves their number?

**Target** Compare the damping rates of a vacuum–occupied coherence and a coherence joining two different sites. Explain why damping the latter can change transport to the sink and why particle conservation leaves energy exchange possible.

**Connection** M06 and M07 identify two independent resources, the phase baths and the port.

**Sources** II.J · [Rate convention](LANDI_BRIDGE.md#reading-the-local-terms) · [Resources](../science/interpretation.md#counted-physical-resources)

### M09 Two representations of one bath

**Question** How can jumps that localize a particle and random unitary phase flips describe the same noise?

**Target** Recover a localization rate $`\gamma`$ for one surviving particle and a phase-flip rate $`\gamma/4`$ per site. Keep the mathematical trajectories separate from the data available to the device.

**Connection** M08 supplies the generator identity. The two representations will support different directions of the reset bound.

**Sources** II.J and III.G · [Two representations](../science/model.md#two-exact-representations-of-dephasing)

### M10 Closure and Gaussianity

**Question** How much information survives averaging over the noise?

**Target** Apply the adjoint generator to a quadratic observable. Explain why the equation for $`C`$ closes for every input and why higher moments may still differ from Wick factorization after averaging.

**Connection** M04, M08 and M09 explain how individual phase records can preserve Gaussian structure while the ensemble retains extra correlations.

**Sources** III.B and III.G · [Closure](LANDI_BRIDGE.md#occupation-closure-without-gaussian-inputs) · [Factorial matrices](../science/extinction.md)

### M11 Survival and trace loss

**Question** Why can the trace of the reduced evolution decrease?

**Target** Interpret the trace of the surviving one-particle state as a probability. Relate the dual map on the identity to the worst survival probability over normalized inputs.

**Connection** M06, M07 and M10 separate loss from the one-particle sector from conservation of total probability on the full register.

**Sources** III.A and III.B · [Survival proposition](../science/absorption.md#proposition)

### M12 Decay rates and resolvents

**Question** What information can be extracted from a damped propagator?

**Target** Connect its time integral with a frequency-domain inverse. Distinguish a pole, the weight of that pole in a specified observable and a bound on all remaining contributions.

**Connection** M11 supplies a positive survival quantity. A slow mode with tiny weight and one with extensive weight have very different consequences for reset.

**Sources** III.A · [Green function](../science/absorption.md#endpoint-green-function) · [Covariance decay](../science/critical_reset.md)

### M13 Counting survivors

**Question** What information determines the probability that the register is empty?

**Target** For a measured count $`K`$, relate the mean to $`C`$, the variance to the expected number of occupied pairs and the vacuum probability to the generating function evaluated at zero.

**Connection** M03 and M10 show why controlling the mean can suffice far from a transition while the last few particles require a finer calculation.

**Sources** [Counting and extinction](../science/extinction.md) · [The last particles](LANDI_BRIDGE.md#how-many-particles-are-left)

### M14 Background synthesis

**Question** Which model features must be fixed before comparing reset times?

**Target** State the bath filling, hopping law, independent site rates, access to records, allowed inputs and global error criterion. Compare a steady current between two contacts with the time needed to erase a register through one port.

**Connection** M01–M13 join the physical evolution to the measurement task. They identify which tools for transport can be reused and where a channel argument is needed.

**Sources** II.D, IV.A and IV.E · [Model](../science/model.md) · [Two reset regimes](README.md) · [Scientific overview](../science/README.md)

## Narrative and innovation

### M15 Native cubic obstruction

**Question** Which allowed input survives for cubic time without noise?

**Target** Follow a root near the hopping band edge to a genuine right eigenvector of the lossy chain. Explain why its small endpoint weight proves a worst-input lower bound. Compare the separate even and odd characteristic equations for a defect-free staggered path.

**Connection** M05, M11 and M12 turn a slow mode into an operational obstruction without assuming an orthogonal eigenbasis.

**Sources** III.A · [Native comparator](../science/native_comparator.md) · [Staggered comparator](../science/detuned_reset.md#matched-coherent-comparator-for-a-defect-free-period-two-chain)

### M16 A chance to reach the sink

**Question** From a localized site, what is the chance of absorption before the next phase jump?

**Target** Derive the weighted time integral for that event. Use the tridiagonal recurrence to recognize the endpoint cofactor as a Chebyshev polynomial. Explain why averaging its squared sine ratio over a fixed central band gives a uniform positive lower bound when $`\gamma=b/N`$.

**Connection** M09, M12 and M15 turn a randomly chosen site into a useful starting point even when the original coherent state was hard to absorb.

**Sources** [Absorption and resolvent](../science/absorption.md) · [Worked route](LANDI_BRIDGE.md#from-a-resolvent-to-repeated-absorption)

### M17 Detuning and uneven noise

**Question** What protects the absorption estimate when the clean sine formula is lost?

**Target** Track the bounded transfer products inside a band, the angle of the last two suffix determinants and the effect of positive imaginary damping. Distinguish the role of the rate floor from that of the total rate cap.

**Connection** M16 depends on positive integrated cofactor weight. The determinant argument retains it for periodic backgrounds with bounded-total defects, allowing fixed-strength hotspots.

**Sources** [Transfer proof](../science/detuned_reset.md#uniform-before-jump-absorption) · [Detuned example](LANDI_BRIDGE.md#from-the-clean-example-to-a-detuned-chain)

### M18 Repeated absorption opportunities

**Question** How do localized-state estimates control an arbitrary coherent initial particle?

**Target** Bound the mean duration of the first interval. After localization, iterate a conditional success probability without assuming independent site labels. Use Markov's inequality and semigroup composition to obtain a geometric tail in blocks of length proportional to $`N`$.

**Connection** M09, M11 and M16–M17 convert the local event into a uniform survival estimate.

**Sources** III.G · [Renewal](../science/absorption.md#renewal-from-arbitrary-initial-states) · [Heterogeneous rates](../science/detuned_reset.md#whole-register-reset)

### M19 From one particle to every reference

**Question** How does the survival estimate remove quantum information from the whole register?

**Target** Bound the remaining mean by the register size times the survival bound. Apply gentle vacuum projection and account for the missing reference marginal. Explain why reducing the mean below $`\epsilon^2/4`$ suffices.

**Connection** M02–M04, M10 and M18 yield the complete upper order $`O_b(N\log(N/\epsilon))`$.

**Sources** [Projection proof](../science/reset_theorem.md#upper-bound-from-one-particle-survival-to-every-reference) · [Reference example](LANDI_BRIDGE.md#from-vacuum-probability-to-reference-reset)

### M20 The logarithmic lower bound

**Question** What limits how evenly one sink can empty many occupied modes?

**Target** On each phase record show that the product of squared singular values of the attenuation is $`e^{-t}`$. Starting fully occupied, maximize the branch vacuum probability at fixed product by concavity and average the bound.

**Connection** M09 and M19 pair the inherited determinant obstruction with its autonomous realization. The conclusion concerns the stated quadratic device and its positive rate window.

**Sources** [Single-port barrier](../science/reset_theorem.md#lower-bound-the-single-port-determinant-barrier) · [Earlier work](../references/RELATED_WORK.md)

### M21 Gain as well as loss

**Question** How does a mixed product target change both directions of the proof?

**Target** Follow the parity correction needed for a full-algebra fermionic dilation. Compare its mode rotations with complete swaps. For the converse, choose particle or hole counts and a common threshold that accounts for equilibrium fluctuations.

**Connection** M07 and M19–M20 identify which arguments require a pure target and how the same time order survives at every frequency-independent filling.

**Sources** II.B · [Bidirectional proof](../science/bidirectional_reset.md) · [Gain and loss example](LANDI_BRIDGE.md#from-the-vacuum-to-a-port-with-gain-and-loss)

### M22 Spatial coverage

**Question** How many independent phase baths are needed on the clean path?

**Target** Use the odd-sublattice oscillations and endpoint estimate to obtain an event in the actual damped dynamics. In the opposite direction, construct a long-lived wave packet inside an interval free of phase noise and the sink.

**Connection** M15, M18 and M21 distinguish sufficient odd-site coverage from the necessary count $`\Omega(\sqrt{N/\log N})`$. The sparse construction reduces the gap to logarithmic factors.

**Sources** [Coverage theorem](../science/spatial_coverage.md) · [Odd sites and empty intervals](LANDI_BRIDGE.md#from-a-rate-at-every-site-to-spatial-coverage)

### M23 The critical interval

**Question** Why does a hopping amplitude proportional to $`r^{-3/2}`$ suggest a logarithm in the decay rate?

**Target** Square the hop, count both orientations and insert a smooth density gradient. Recover the harmonic sum. Distinguish unit number dephasing at every site from the weak rates of M16.

**Connection** M05, M08 and M14 transfer an interval energy from [Dephased Spin Transport](https://github.com/GoGoKo699/Dephased-Spin-Transport) while keeping the long spin exchange and the fermionic Hamiltonian distinct.

**Sources** IV.A and IV.E · [Interval energy](../science/critical_reset.md) · [Long-range example](LANDI_BRIDGE.md#the-two-logarithms)

### M24 The mixed boundary mode

**Question** Which spatial profile survives the longest in the squared-hopping approximation?

**Target** Explain how the sink pins one endpoint and why the other endpoint has zero limiting slope. Use reflection, Fourier control and the first mixed-boundary sine to identify the leading rate and the overlap $`8/\pi^2`$ with uniform occupation.

**Connection** M12 and M23 connect a spatial form to an observable amplitude. This is the prediction the true covariance must meet.

**Sources** [Static spectrum](../science/critical_reset.md) · [Source bridge](LANDI_BRIDGE.md#the-two-logarithms)

### M25 What the bare network misses

**Question** Why can different finite-size decay rates have the same two-term expansion?

**Target** Eliminate the real and imaginary off-diagonal blocks. Identify contact damping and the coherent correction separately. Explain why translated smooth differences cancel in the bulk and why the unmatched boundary strips are small enough to preserve the constant term.

**Connection** M10 and M24 go beyond a comparison up to constant factors. The additive constant in $`N^2\lambda`$ affects the error throughout the transition.

**Sources** [Schur complement and shift estimate](../science/critical_reset.md) · [Comparison data](../verification/critical_results.json)

### M26 The dynamical pole

**Question** Why is the slow pole enough at times comparable to $`N^2`$?

**Target** Compare the frequency-dependent Schur complement with its zero-frequency value. Locate the isolated pole, use the left and right eigenvectors to measure its weight, and explain the need for a uniform contour bound on the remainder.

**Connection** M12 and M25 account for a nonnormal generator. The extensive slow weight and the enhanced rate determine when the mean reaches order one.

**Sources** III.A · [Covariance theorem](../science/critical_reset.md) · [Numerical checks](../verification/check_reset.py)

### M27 A variance bound without Wick factorization

**Question** Can rare, highly occupied outcomes carry almost all the mean?

**Target** Start fully occupied. Use the opposite signs of the two possible nonzero commutator eigenvalues to compare the two-particle matrix with the exterior square of $`C`$. Deduce $`\mathrm{Var}(K)\le M-\mathrm{Tr}(C^2)`$ and the nonempty-probability bound $`M/(1+M)`$.

**Connection** M10 and M13 turn a bound on pairs into a channel witness. It gives a sharp zero–one test when the mean diverges or vanishes, leaving the transition profile to be determined.

**Sources** [Exterior-power comparison](../science/extinction.md) · [Finite counterexample to factorization](LANDI_BRIDGE.md#how-many-particles-are-left)

### M28 Full occupation and the reference

**Question** Why is a particle count sufficient to recover the limiting channel error?

**Target** Use the positive hierarchy for holes to minimize vacuum probability at full occupation. After projection onto total-number blocks, compare the vacuum block with the untouched reference marginal. Bound the discarded blocks using the common phase component of the independent dephasers.

**Connection** M02, M08 and M27 turn a particular input test into matching half-diamond bounds up to an exponentially small term at quadratic times.

**Sources** [Holes and number sectors](../science/extinction.md) · [Reference argument](LANDI_BRIDGE.md#when-counting-gives-the-channel-error)

### M29 The last few particles

**Question** What gives the probability of complete extinction inside the window?

**Target** Use the adjoint survival estimate and dissipated off-diagonal norm to control the factorial-moment deficits. Explain why the generating function approaches that of a Poisson variable when the mean stays bounded in the window.

**Connection** M13 and M26–M28 turn the mean $`Ae^{-s}`$ into a vacuum probability $`\exp(-Ae^{-s})`$. The determinant is an asymptotic approximation with a controlled error.

**Sources** [Generating function](../science/extinction.md) · [Cutoff profile](../science/critical_reset.md)

### M30 Contribution synthesis

**Question** What can the two devices guarantee about complete reset?

**Target** Compare the weak-noise path, its native coherent obstruction, detuned and bidirectional variants, and coverage limits with the unit-dephasing long-range interval. Explain why the latter has a cutoff at $`2N^2/\pi^2`$ even though its error there exceeds one quarter. Recover the fixed-error displacement from the profile.

**Connection** M14–M29 separate the physical budgets, the proof of the time order and the sharper prediction of the window. The shared interval calculation concerns transport geometry. The channel conclusion also needs the fermionic counting and reference arguments.

**Sources** [Scientific synthesis](../science/README.md) · [Path theorem](../science/reset_theorem.md) · [Critical theorem](../science/critical_reset.md) · [Limits and attribution](../references/RELATED_WORK.md)

## Apply the final milestone

**Test a regular layout.** Suppose ℓ divides N+1 and only multiples of ℓ dephase. Which free mode escapes all phase sites? The normalized mode with amplitudes proportional to sin(πj/ℓ) vanishes there, and its time-N integrated endpoint population is 2N sin²(π/ℓ)/(N+1). Explain why a count alone cannot yield uniform observation.

[Full derivation](../science/extension.md) · [Overview](../README.md)
