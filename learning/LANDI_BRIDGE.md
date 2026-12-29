# From a boundary current to the last particle

A register contains a single particle with probability one. Its average density is $`1/N`$. A density measurement suggests that a long register is nearly empty, yet a count distinguishes it perfectly from the vacuum. To estimate reset time, we need to understand how particles reach the boundary and how the last few leave.

Use Gabriel T. Landi, Dario Poletti and Gernot Schaller, [*Non-equilibrium boundary-driven quantum systems: models, methods and properties*](https://arxiv.org/abs/2104.14350v4), **arXiv v4, 22 November 2022**. Section numbers refer to [this version](https://arxiv.org/pdf/2104.14350v4). The [milestones](MILESTONES.md) connect the review to two reset problems.

| Review section | Starting point | Step developed here |
|---|---|---|
| [II.B](https://arxiv.org/pdf/2104.14350v4#page=4) and [II.D](https://arxiv.org/pdf/2104.14350v4#page=11) | Local contacts and continuity | Remove one contact and integrate the remaining outward current over time. |
| [II.J](https://arxiv.org/pdf/2104.14350v4#page=23) and III.G | Dephasing and trajectories | Use two representations of the same unread bath for different bounds. |
| III.A and III.B | Generator modes and two-point equations | Control the weight and remainder of a slow mode, then count pairs and larger occupied sets. |
| [IV.A](https://arxiv.org/pdf/2104.14350v4#page=33) and [IV.E](https://arxiv.org/pdf/2104.14350v4#page=39) | Transport regimes and dephasing | Relate spatial propagation to the time for vacuum replacement, including correlations with an outside system. |

## Reading the local terms

Use the [model's convention](../science/model.md) for the dissipator, with a jump term of coefficient one and an anticommutator of coefficient minus one half. The port has total rate one and target filling $`p`$. The annihilation and creation coefficients are $`1-p`$ and $`p`$. Vacuum loss means $`p=0`$. Summing continuity over the chain cancels all internal flows. For mean count $`M`$, this leaves

```math
\dot M=p-C_{11}.
```

Here $`C_{11}`$ is the occupation at the port. An initially occupied far end can retain a particle for a long time while this derivative is tiny.

Compare Eqs. (112) and (113) of II.J. We take $`Z=I-2n`$ so the empty state has eigenvalue one. Reversing the sign of $`Z`$ leaves its dissipator unchanged. A coefficient $`\gamma`$ on the number projector means a coefficient $`\gamma/4`$ on the phase flip. A one-site coherence decays from dephasing at rate $`\gamma/2`$. Coherence between two distinct sites feels both baths and decays at rate $`\gamma`$.

## A one-mode example

For one mode there is no hopping. Put $`c=|0\rangle\langle1|`$, $`n=|1\rangle\langle1|`$ and use the generator $`\mathcal D[c]+\gamma\mathcal D[n]`$. Direct substitution gives

```math
\dot\rho_{11}=-\rho_{11},\qquad
\dot\rho_{01}=-\frac{1+\gamma}{2}\rho_{01}.
```

With $`q=e^{-t}`$ and $`\eta=e^{-(1+\gamma)t/2}`$, the exact channel is

```math
\Phi_t(\rho)=\begin{pmatrix}
\rho_{00}+(1-q)\rho_{11}&\eta\rho_{01}\\
\eta\rho_{10}&q\rho_{11}
\end{pmatrix}.
```

The excited input has residual particle probability $`q`$, independent of the dephasing rate. Adding phase noise cannot make a particle leave a single isolated lossy site faster. The chain advantage concerns coherent transport to that site.

Now retain a reference qubit and start with $`(|00\rangle+|11\rangle)/\sqrt2`$, with the system listed first. The output is

```math
\begin{aligned}
\omega_{SR}=\frac12\bigl[&
 |00\rangle\langle00|+(1-q)|01\rangle\langle01|\\
&+q|11\rangle\langle11|\\
&+\eta(|00\rangle\langle11|+|11\rangle\langle00|)\bigr].
\end{aligned}
```

The target is $`|0\rangle\langle0|\otimes I_R/2`$. Diagonalizing the $`|00\rangle,|11\rangle`$ block of their difference gives the exact half trace distance

```math
\begin{aligned}
&\frac12\Vert \omega_{SR}-|0\rangle\langle0|\otimes I_R/2\Vert _1\\
&\qquad=\frac{q+\sqrt{q^2+4\eta^2}}4.
\end{aligned}
```

The expected system particle number is only $`q/2`$. The error also contains the remaining joint coherence $`\eta`$. A channel bound therefore needs a separate estimate of the correlations that survive at small occupation.

## Occupation closure without Gaussian inputs

Following the two-point approach in III.B, choose the annihilator index first in the occupation matrix. The fermionic anticommutation relations encode the restriction that each mode has occupation zero or one. For the occupation matrix

```math
C_{k\ell}=\mathrm{Tr}(\rho c_\ell^\dagger c_k),
```

they imply $`0\preceq C\preceq I`$ and $`\mathrm{Tr}\,C\le N`$. These inequalities hold for every many-body state, including entangled and non-Gaussian states.

To see why the equation closes, use

```math
\begin{aligned}
{}[n_j,c_k]&=-\delta_{jk}c_k,\\
[n_j,c_\ell^\dagger]&=\delta_{j\ell}c_\ell^\dagger,\\
\mathcal D[n_j]^*(O)&=-\frac12[n_j,[n_j,O]].
\end{aligned}
```

Thus $`c_\ell^\dagger c_k`$ remains proportional to itself under each double commutator. Summing over sites leaves diagonal occupations unchanged and damps every off-diagonal entry at rate $`\gamma`$. Hopping and loss also map quadratic observables to quadratic observables. Writing $`P=|1\rangle\langle1|`$ for the endpoint projector gives

```math
\begin{aligned}
\dot C&=-i[h_N,C]-\tfrac12\{P,C\}\\
&\quad-\gamma(C-\mathrm{diag}\,C).
\end{aligned}
```

Closure is a statement about a set of observables. It does not say the full state remains Gaussian. This distinction allows the one-particle calculation to constrain every initial register state. See [the derivation](../science/model.md#one-body-equation-without-a-gaussian-input-assumption).

## Two representations of the same noise

Section III.G introduces the trajectory viewpoint. A Lindblad generator can have different exact stochastic representations. Their averages describe the same unobserved channel, while the individual trajectories serve different mathematical purposes here.

| Representation | Event and rate | Useful property |
|---|---|---|
| One-particle projector jumps | $`\sqrt\gamma P_j`$ with total event rate $`\gamma=b/N`$ while the particle survives | An event leaves a site state, which starts a new absorption segment |
| Full-register phase flips | $`Z_j=I-2n_j`$ at Poisson rate $`\gamma/4`$ per site and total rate $`b/4`$ | Every phase flip is a number-conserving Gaussian unitary |

Here the table uses the weak-noise path rate $`\gamma=b/N`$. The second representation follows by expanding the exact identity

```math
\gamma\mathcal D[n_j]\rho
=\frac\gamma4(Z_j\rho Z_j-\rho).
```

The two rates count different events. Projector trajectories help bound removal time from above. Phase flips preserve the Gaussian structure needed for a lower bound. Neither record is available to a controller.

## From a resolvent to repeated absorption

For the nearest-neighbor path set $`\gamma=b/N`$ with fixed $`b\gt0`$. Ignore dephasing temporarily and let

```math
K_t=e^{(-ih_N-P/2)t}.
```

For a particle starting at $`j`$, $`|(K_t)_{1j}|^2dt`$ is the unnormalized probability of absorption in a short time interval. Competing dephasing occurs at rate $`\gamma`$, so the probability of reaching the sink before the next localization is

```math
p_j=\int_0^\infty e^{-\gamma t}|(K_t)_{1j}|^2dt.
```

The Fourier transform of the exponentially damped propagator gives a Green function. Parseval’s identity yields

```math
p_j=\frac1{2\pi}\int_{\mathbb R}|G_{1j}(E+i\gamma/2)|^2\,dE.
```

Here the endpoint resolvent is

```math
G(z)=(zI-h_N+iP/2)^{-1}.
```

A tridiagonal path determinant obeys a two-term recurrence, so Chebyshev polynomials give the endpoint inverse entry explicitly. The [absorption proof](../science/absorption.md) integrates a central frequency band. On that band the imaginary part of the propagation phase is of order $`\gamma`$. Because $`N\gamma=b`$ stays bounded, propagation over the whole chain introduces a bounded attenuation factor. Averaging the oscillating numerator over this band then gives $`p_j\ge a_b>0`$ uniformly in the starting site and chain length.

Each segment ends either at absorption or at a localization event. Its mean duration is at most $`1/\gamma=N/b`$. After the first localization, every new segment has success probability at least $`a_b`$, regardless of the previous site history. Conditional iteration gives a geometric tail, even though the site labels need not be independent. Therefore

```math
\sup_\rho\mathbb E_\rho\tau_{\rm abs}
\le\frac Nb(1+a_b^{-1})=C_bN.
```

The first segment can start in an arbitrary coherent state. Markov's inequality gives survival at most $`1/2`$ after $`2C_bN`$. Repeating the same bound at successive block boundaries gives survival at most $`2^{-k}`$ after $`k`$ blocks. This works because the same bound applies to the normalized surviving state at every block boundary.

## From vacuum probability to reference reset

There are at most $`N`$ initial particles. By occupation closure and the uniform one-particle bound,

```math
\mathbb E\widehat N(t)\le N2^{-k},\qquad t=2C_bNk.
```

The operator inequality $`I-|\Omega_N\rangle\langle\Omega_N|\preceq\widehat N`$ then bounds the nonvacuum probability by $`\delta=N2^{-k}`$. This remains true for the system marginal of any reference-entangled input.

The missing reference step is gentle vacuum projection. For an output $`\omega_{SR}`$, let $`P_0=|\Omega_N\rangle\langle\Omega_N|\otimes I_R`$. A nonvacuum probability at most $`\delta`$ implies

```math
\Vert \omega-P_0\omega P_0\Vert _1\le2\sqrt\delta.
```

To see the square root, purify $`\omega`$. The removed component of the purification has vector norm at most $`\sqrt\delta`$. The trace norm between its original rank-one operator and the unnormalized projected rank-one operator is at most twice that value. Taking a partial trace preserves the bound.

The projected state has the form $`|\Omega_N\rangle\langle\Omega_N|\otimes\omega_R^0`$. Its missing reference marginal is positive with trace at most $`\delta`$. Since a system channel leaves $`\rho_R`$ unchanged, the triangle inequality gives

```math
\begin{aligned}
&\frac12\Vert \omega_{SR}-|\Omega_N\rangle\langle\Omega_N|\otimes\rho_R\Vert _1\\
&\qquad\le\sqrt\delta+\frac\delta2.
\end{aligned}
```

This is uniform over all inputs and references, and hence bounds half the diamond norm. Taking $`\delta\le\epsilon^2/4`$ needs $`k=O[\log(N/\epsilon)]`$ blocks. The complete upper bound is therefore $`O_b[N\log(N/\epsilon)]`$.

## Why the determinant forces a logarithm

For the lower bound, use the phase-flip representation and start with all modes occupied. Conditional on a phase-flip record, the channel is Gaussian vacuum attenuation with one-particle matrix $`K_\omega`$. Unit-rate loss acts for elapsed time $`t`$ on every record, while phase kicks have determinant modulus one. Hence

```math
\det(K_\omega^\dagger K_\omega)=e^{-t}.
```

If $`s_i`$ are the squared singular values of $`K_\omega`$, their product is fixed. The conditional vacuum probability is $`\prod_i(1-s_i)`$. Concavity of $`x\mapsto\log(1-e^x)`$ shows this product is largest when the remaining attenuation is evenly shared.

```math
P_{\rm vac}(t\mid\omega)
\le(1-e^{-t/N})^N.
```

The bound survives averaging. Even in the most favorable equalized case, $`N`$ residual occupation factors compound into a global failure probability. Keeping that failure bounded requires $`e^{-t/N}`$ of order $`1/N`$, or $`t`$ of order $`N\log N`$. Keeping the error explicit gives $`\Omega[N\log(N/\epsilon)]`$.

This converse specializes the established Gaussian loss-action obstruction in [Fermionic Reset Complexity](../references/RELATED_WORK.md). The [reset proof](../science/reset_theorem.md#lower-bound-the-single-port-determinant-barrier) gives the exact finite-time witness and the scope of the number-conserving argument.

## How the weakly dephased path compares with its coherent limit

Section III.A discusses the decay modes of a generator. On the coherent path, the [native comparison](../science/native_comparator.md) constructs an eigenmode whose probability-decay rate is order $`N^{-3}`$. That is an allowed initial state, so it directly forces a cubic reset lower bound when dephasing is absent. A spectral gap by itself is not used to infer a whole-channel upper bound.

Uniform absorption after localization, renewal and gentle projection give the upper bound. The determinant mechanism matches the required logarithm. For $`\gamma=b/N`$ and fixed positive $`b`$, the result for $`N\ge1`$ and $`0\lt\epsilon\le1/2`$ is

```math
t_{N,b}(\epsilon)=\Theta_b\!\left(N\log\frac N\epsilon\right).
```

The statement is uniform on fixed positive compact intervals of $`b`$. It counts the added independent phase baths and elapsed time. The [interpretation](../science/interpretation.md) connects these limits to initialization, including the mixed-state target of the bidirectional port.

## From the clean example to a detuned chain

The same Lindblad formalism applies when the onsite energies and the coefficients of the number jumps differ by site. For example, set three onsite energies to $`(v,-v+\delta,v)`$ with a small fixed defect $`\delta`$ in the middle. The rate of the next localization in this three-site system is the expectation of the diagonal matrix of the three dephasing rates in the normalized surviving state. Its least diagonal entry bounds the rate from below. The same reasoning scales to a long chain when every rate stays above an inverse-length floor.

For a longer staggered chain, one transfer step per site reproduces the finite determinant recurrence. Two alternating steps form a period matrix. In an interval inside a hopping band the period matrix has two distinct unit-modulus eigenvalues, so its successive powers stay bounded. A bounded sum of onsite defects changes this bound by a constant. In the complex resolvent the sink and rate profile add a second bounded sum of increments. Thus even a dephasing hotspot is allowed if the other sites retain their rate floor.

The new step is to exclude loss of the integrated cofactor weight. Write the last two real suffix determinants as a planar vector. Its norm stays between fixed positive bounds and its polar angle runs at a rate proportional to the suffix length. That forces a positive average square for its first determinant component over the band. The complex diagonal damping can only increase the absolute suffix determinant. These two facts supply the same site-uniform before-jump absorption chance as in the clean chain.

Use the [detuned proof](../science/detuned_reset.md#uniform-before-jump-absorption) to trace the recurrence, the rotating angle and the exact renewal constants. Then compare the [staggered coherent device](../science/detuned_reset.md#matched-coherent-comparator-for-a-defect-free-period-two-chain) with the same Hamiltonian and sink but no dephasing. The coherent result uses the defect-free periodic chain and both length parities. The noisy upper bound also accommodates bounded-total defects.

## From the vacuum to a port with gain and loss

Return to the local contact in II.B and allow it to inject particles. In our units the excitation and decay rates sum to one. With no hopping, populations relax toward the bath occupation p at rate one, while a coherence decays at rate one-half before adding dephasing. The difference between the occupation and p has exactly the decay law of the vacuum model. This shifted occupation still closes on a chain, but its decay alone leaves the status of system–reference correlations unresolved.

For this step, introduce a fresh bath mode in a unitary dilation. The [full-algebra construction](../science/bidirectional_reset.md#phase-trajectories-on-the-full-matrix-algebra) shows how the total-system parity operator appears in the system-first fermionic ordering. Conjugating the whole channel by a parity-dependent phase puts it in the corresponding dilation convention. This point matters for odd matrix elements of the system when an external reference is retained.

After fixing a phase record, choose the orbital bases that diagonalize attenuation. Each system orbital couples to one bath orbital. The actual rotation is close to a full swap when the corresponding attenuation is small. A product bath makes the squared contributions from different pairs add, yielding the [reference-sensitive upper bound](../science/bidirectional_reset.md#dilation-bound-for-every-reference). For the converse, compare total particle or hole counts for an extremal input and the equilibrium product state. The [counting proof](../science/bidirectional_reset.md#occupation-fluctuations-give-the-converse) shows how the variance of that product state sets the scale of the excess that can be detected.

## From a rate at every site to spatial coverage

In a uniformly dephased chain the time to localization has an exponential bound because the hazard has a uniform floor. If only odd sites are dephased, an input localized at an even site has initial dephasing rate zero. On a two-site chain with hopping strength one, an even-site input alternates between even and odd sites. Its integrated odd occupation becomes substantial after a finite time. On a long clean chain the odd/even singular-mode decomposition gives an analogous guarantee over a time proportional to chain length, including the odd-chain zero mode that lies on the monitored sublattice.

The sink affects those coherent oscillations and cannot be ignored. The [sublattice proof](../science/spatial_coverage.md#a-uniform-probability-of-a-physical-event) compares the actual damped no-event evolution with the free one. The endpoint observation bound controls the sink term in that comparison. Thus every coherent input has a positive chance of either absorption or localization on each linear-length block. The original absorption-and-renewal argument now works with every other phase bath turned off.

The converse uses a different test state. Within a long unmonitored interval, a smooth band-edge envelope is very close to an eigenvector of the free hopping matrix. Its support avoids every damping site. The [coverage obstruction](../science/spatial_coverage.md#coverage-obstruction-a-coherent-state-in-an-unmonitored-interval) bounds its change under the actual contractive no-event evolution by time times the small eigenvector residual. At an interior filling, adding or removing occupation of this same mode gives a distinguishable shifted covariance. The occupation measurement turns the slowly changing mode into a bound on the physical channel error.

A clean path can therefore dispense with the even-site baths. Yet an interval of length $`L`$ free of the port and all phase baths forces a delay of at least $`(L+1)^2/(32\pi^2)`$ at error one quarter. Retaining the fast fixed-error order requires at least order $`\sqrt{N/\log N}`$ phase baths. The [sparse construction](../science/extension.md) uses O(√N log N) sites. Only logarithmic factors separate these site counts.

## The two logarithms

Now change two ingredients together. Put real hopping $`r^{-3/2}`$ across every distance $`r`$ in the open interval and set every dephasing coefficient to one. The summed rate is now $`N`$. Keep a single vacuum sink at site 1. Unlike the tridiagonal path, this Hamiltonian hops over occupied sites. For example, from occupation 110 to 011 the amplitude is $`-2^{-3/2}`$. Exchanging the two outer spins would give the opposite sign.

The [interval calculation in Dephased Spin Transport](https://github.com/GoGoKo699/Dephased-Spin-Transport/blob/main/science/critical-interval.md) supplies an energy for a trial density. Squaring the hop and counting both orientations gives a bare rate $`2/r^3`$. A smooth density changes by order $`r/N`$ over that distance. Multiplication leaves a sum proportional to

```math
\frac{1}{N^2}\sum_{r=1}^{N-1}\frac1r .
```

This explains a logarithm in the relaxation rate. The sink pins the left end of the limiting mode. Its slope vanishes at the free right end. The first normalized sine is $`\phi(x)=\sqrt2\sin(\pi x/2)`$. The limiting coefficient in the mean density of an initially full register is the squared integral of this mode, $`8/\pi^2`$.

The bare calculation leaves out the damping of coherences involving the port and the mixing of other coherences by the Hamiltonian. Even a network that divides all port-edge rates by $`3/2`$ includes only the first correction. At $`N=64`$, for instance, [finite calculations](../verification/critical_results.json) give three different values.

| Quantity | Bare | With contact damping | Actual covariance |
|---|---:|---:|---:|
| Decay rate times $`N^2`$ | 14.3232 | 13.6420 | 11.4322 |
| Slow weight in $`M/N`$ | 0.90694 | 0.91444 | 0.92428 |

The [covariance proof](../science/critical_reset.md) eliminates the off-diagonal blocks while retaining the frequency dependence of the inverse. For a smooth sine, translating both ends of a hop changes their difference only slightly. The unmatched strips near the boundary occupy few rows or columns for a short translation. The combined estimate preserves even the constant term in the predicted decay rate. A separate contour estimate controls the remaining modes of the nonnormal generator.

Write $`\nu=\pi^2/2`$ and $`c_*=-2.25138354\ldots`$. All three calculations give

```math
N^2\lambda=\nu\log N+c_*+o(1).
```

The second logarithm comes from counting particles. The slow mode begins with a contribution proportional to $`N`$, so reducing it to order one takes about $`\log N`$ decay times. These two logarithms cancel in the leading reset time $`t_0=N^2/\nu`$. The constant survives in the mean. For fixed $`s`$ and $`b_N=t_0/\log N`$,

```math
\begin{aligned}
M(t_0+s b_N)&\longrightarrow A e^{-s},\\
A&=\frac8{\pi^2}e^{-c_*/\nu}.
\end{aligned}
```

Thus dropping the constant would change the predicted number left at the very time we want to test.

## How many particles are left?

Start fully occupied and let $`K`$ be the measured count. The number of occupied pairs is $`K(K-1)/2`$. Its mean equals the trace of the two-particle matrix $`F_2`$. If the averaged state were a gauge-invariant Gaussian, this matrix would equal the exterior square of $`C`$. In the [five-site check](../verification/README.md) at time 12.5, the vacuum probability is about 0.1773 while the Gaussian formula gives about 0.2314.

There is still a useful direction to the discrepancy. In the [pair comparison](../science/extinction.md#why-the-correction-has-a-sign), each commutator $`-i[P_j,C]`$ has rank at most two. When nonzero, its two nonzero eigenvalues have equal magnitude and opposite signs. Their product is negative. This sign bounds $`F_2`$ from above by the exterior square, so

```math
\mathrm{Var}(K)\le M-\mathrm{Tr}(C^2)\le M .
```

Cauchy–Schwarz on $`K`$ times the indicator of a nonempty register gives $`\Pr(K\gt0)\ge M/(1+M)`$. At $`t_0`$ the limiting mean is about 1.2792. The lower bound alone already puts the limiting error above 0.56.

For the actual profile we need all orders. Expanding $`\mathbb E(1+z)^K`$ counts subsets of every size. The [survival estimate for pairs](../science/extinction.md#bounding-coincident-survivors) bounds the summed error in replacing this expansion by $`\det(I+zC)`$. In the window the error vanishes and $`\mathrm{Tr}(C^2)`$ tends to zero. The generating function tends to $`\exp(z A e^{-s})`$, the Poisson formula. Substitution of $`z=-1`$ isolates the vacuum probability.

## When counting gives the channel error

Return to the Bell pair at the start. Why does the remaining coherence, which mattered for one mode, now make a vanishing contribution?

The sum of independent local dephasers contains a common dephasing term $`\mathcal D[\widehat K]/N`$ with $`\widehat K=\sum_j n_j`$. A matrix element between sectors differing by $`q`$ particles acquires the factor $`e^{-t q^2/(2N)}`$. At quadratic times the sum over all nonzero differences is exponentially small. This bound holds with an arbitrary reference attached.

Once the output has been made block diagonal in total number, its distance from vacuum replacement equals the nonempty probability. The nonvacuum blocks are positive. The missing reference state in the vacuum block has precisely their total trace. Finally, the [positive equations for holes](../science/extinction.md#which-input-maximizes-survival) show that starting with no holes minimizes the probability that all sites are empty at the end.

Combining the counting law and the reference bound yields

```math
d_N(t_0+s b_N)\longrightarrow 1-\exp(-A e^{-s}).
```

At the leading time the limiting error is about 0.7217. Setting it to one quarter requires the mean to reach $`\log(4/3)`$. Solving for the displacement gives about 1.4921 window widths later. Because $`b_N/t_0`$ tends to zero, both thresholds have the same leading quadratic time.

[Thirty milestones](MILESTONES.md) · [Scientific proofs](../science/README.md) · [Reproduce the checks](../verification/README.md)
