# Spatial coverage: which phase baths are necessary?

The preceding [detuned theorem](detuned_reset.md) requires an inverse-length dephasing floor at every site, even if the rates are heterogeneous. For the clean path, it is possible to switch off half of the local phase environments without changing the complete reset order. But concentrating all the noise on a fixed number of sites cannot attain that order, even at arbitrarily large local dephasing strength.

## Model and results

Keep the unit nearest-neighbor hopping on the clean path of length $`N`$, the unit total boundary-port rate at site 1, and independent number-dephasing coefficients $`\gamma_j\ge0`$. The target remains the product state at the frequency-independent occupation $`0\le p\le1`$ of the [bidirectional port](bidirectional_reset.md). The vacuum is its zero-filling case. Charge time, the sum of the dephasing coefficients and the number of nonzero coefficients. The distance is half diamond distance to replacement.

**Sublattice theorem.** Set $`\gamma_j=b/N`$ for odd sites and zero for even sites, with fixed positive $`b`$. Then

```math
t_p(N,\epsilon)=\Theta_b\!\left(N\log\frac{N}{\epsilon}\right),
\qquad 0\lt\epsilon\le\frac14.
```

The constants are uniform over the bath filling and fixed positive compact intervals of the rate factor. This uses only the ceiling of half the sites as independent phase baths. The total strength is at most b. If the previous total strength b is to be exactly matched, use the rate b divided by the number of odd sites instead; this only changes the rate factor by a number between one and two.

**Coverage theorem.** Suppose that an interval of $`L\ge1`$ contiguous sites excludes the boundary port and has no dephasing. For *any* nonnegative dephasing rates at the other sites and all bath fillings, the reset time at error at most one quarter obeys

```math
t_p(N,\epsilon)\ge\frac{(L+1)^2}{32\pi^2}.
```

With m dephased sites, the longest unmonitored interval after adjoining site 1 has length at least $`N/(m+1)-1`$ whenever such a site remains. Consequently, at any fixed error at most one quarter, retaining the complete reset order requires

```math
m=\Omega\!\left(\sqrt{\frac{N}{\log N}}\right).
```

The lower bound is on the number of independently dephased sites for the fixed clean unit-hopping path. It is not a lower bound on all reset architectures. The sublattice construction and the count obstruction are not matching; whether sublinear coverage suffices at the optimal time order remains open.

## First-event control on the odd sublattice

On the one-particle space let h be the path adjacency matrix, $`P=|1\rangle\langle1|`$, and S the odd-site projection. Put $`\gamma=b/N`$ and $`Q=P+\gamma S`$. Write $`P_j=|j\rangle\langle j|`$. The killed semigroup for shifted occupations has generator

```math
\mathcal K(X)=-i[h,X]-\frac12\{Q,X\}
+\gamma\sum_{j\ \mathrm{odd}}P_jXP_j .
```

The no-event propagator is $`K_t=e^{(-ih-Q/2)t}`$. Between dephasing localization events, the probability that a particle has survived with no event is its squared remaining norm. The next localization rate no longer has a positive pointwise floor, since an even-site input has no initial dephasing hazard. Instead, free evolution supplies a finite-time bound for every coherent input.

Set $`T=2(N+1)`$ and $`U_t=e^{-iht}`$. In the odd/even sublattice basis, h is off-diagonal. Its singular-value decomposition therefore gives independent two-state oscillators with positive frequencies s, with a single unpaired odd-site zero mode if N is odd. The nonzero frequencies are the positive path eigenvalues; the smallest is at least $`2/(N+1)`$. In one two-state oscillator, the smallest integrated odd-site population over all normalized starting states is $`T/2-|\sin(sT)|/(2s)`$, obtained by diagonalizing the integral of the time-dependent rank-one projection. This is at least three eighths of T. The unpaired zero mode is entirely observed. Thus

```math
\int_0^T \Vert SU_t\psi\Vert^2\,dt
\ge\frac{3T}{8}\Vert\psi\Vert^2 .
```

The unit-strength sink must be retained in the actual propagator: adding damping can obstruct coherent motion. The next estimate handles this term without a factor growing with the time interval.

## Finite-time endpoint observation

The free path sine basis has angles, energies and endpoint weights

```math
\theta_k=\frac{\pi k}{N+1},\qquad
E_k=2\cos\theta_k,\qquad
w_k=\frac{2\sin^2\theta_k}{N+1}.
```

For an energy interval I of length ell, these weights obey

```math
\sum_{E_k\in I} w_k\le \ell+\frac{4}{N+1}.
```

To prove this bound, use the interval of angles giving energies in I. The integral of squared sine over it is at most the integral of sine, which is at most half the energy-interval length. A Riemann sum on the mesh $`d=\pi/(N+1)`$ can extend the angle interval by at most d in total. Since squared sine has Lipschitz constant at most one, the combined quadrature error in the cells centered at the included points is at most $`Nd^2/4`$. Multiplication by $`2/\pi`$ gives the stated bound.

For energy-basis amplitudes a, bound the time-integrated endpoint observation on the positive interval by a Gaussian-weight integral over the real line, using $`e\exp(-t^2/T^2)\ge1`$ for time in that interval. The resulting Gram matrix M satisfies

```math
\int_0^T |\langle1|U_t\psi\rangle|^2\,dt
\le e\sqrt{\pi}\,T\,a^\dagger Ma,
\qquad
M_{kl}=\sqrt{w_kw_l}\,e^{-T^2(E_k-E_l)^2/4}.
```

The symmetric nonnegative matrix M has operator norm bounded by the weighted Schur row sum with weights $`\sqrt{w_k}`$. Group energy differences into shells of width $`1/T`$ on each side of the center. Each side carries total weight at most $`9/T`$. The sum of the Gaussian factors is at most $`1+\sqrt{\pi}`$, so the endpoint observation obeys

```math
\int_0^T |\langle1|U_t\psi\rangle|^2\,dt
\le C_{\rm end}\Vert\psi\Vert^2,
\qquad C_{\rm end}=300.
```

The constant is conservative. The same bound holds for reverse free evolution, and over any translated interval of duration at most T. Time translation only changes the initial vector unitarily.

## A uniform probability of a physical event

For a normalized initial vector, write $`x(t)=U_t\psi`$, $`y(t)=K_t\psi`$, and define the probability of at least one event by T as

```math
q=1-\Vert y(T)\Vert^2
=\int_0^T\bigl(\gamma\Vert Sy(t)\Vert^2+|y_1(t)|^2\bigr)dt.
```

Duhamel's identity gives

```math
x(t)-y(t)=\frac12\int_0^t U_{t-s}(\gamma S+P)y(s)\,ds.
```

Cauchy–Schwarz bounds the sublattice contribution to this norm by $`\sqrt{\gamma Tq}/2`$. To bound the contribution from the sink, test it against an arbitrary unit vector and apply the *reverse* free-time endpoint bound. This bounds the norm by $`\sqrt{C_{\rm end}q}/2`$. Therefore, throughout the time interval,

```math
\Vert x(t)-y(t)\Vert\le
\frac{\sqrt{\gamma T}+\sqrt{C_{\rm end}}}{2}\sqrt q .
```

By the triangle inequality in the time-integrated norm on the odd sublattice,

```math
\sqrt{3\gamma T/8}\le
\left[1+\frac{\sqrt{\gamma T}}2
 (\sqrt{\gamma T}+\sqrt{C_{\rm end}})\right]\sqrt q .
```

Because $`2b\le\gamma T\le4b`$, the event probability is at least the positive constant

```math
c_b=\frac{3b/4}
{\bigl[1+\sqrt{4b}(\sqrt{4b}+\sqrt{C_{\rm end}})/2\bigr]^2}.
```

This estimate holds for every normalized initial state, including mixed states by linearity. Applying the estimate to the normalized no-event state at each block boundary gives a geometric waiting-time tail with mean at most $`T/c_b`$. It does not assume that events occur at a state-independent rate.

## Uniform absorption after localization

After a dephasing event the one-particle state is localized. The competing probability of sink absorption before the next localization, starting at site j, is

```math
p_j=\frac1{2\pi}\int_{\mathbb R}
\left|\bigl[EI-h+iQ/2\bigr]^{-1}_{1j}\right|^2dE.
```

To justify Parseval without the positive noise floor, observe that a purely imaginary eigenvalue of the no-event generator would require its eigenvector to have zero Q expectation, and hence zero amplitude at site 1. It would then be an eigenvector of h. The nearest-neighbor recurrence from site 1 forces all its coordinates to vanish. Thus the finite-length generator is strictly stable.

Use the cofactor method of the [detuned theorem](detuned_reset.md#uniform-before-jump-absorption). On the real energy band from minus one to one, every real transfer subproduct of the clean path has norm at most $`B=3`$, by the Chebyshev formula. The complex increment at site k has norm $`Q_{kk}/2`$, whose sum is at most $`(1+b)/2`$. Expanding the transfer product over all increment positions bounds the absolute full determinant by

```math
D=B\exp\bigl(B(1+b)/2\bigr).
```

For the trailing cofactor, write $`A_0=EI-h_{\rm tail}`$ and $`W=Q_{\rm tail}/2\succeq0`$. If W is positive definite, diagonalize $`W^{-1/2}A_0W^{-1/2}`$ to obtain the inequality

```math
|\det(A_0+iW)|\ge |\det A_0|.
```

It extends to semidefinite W by replacing it with W plus a positive multiple of the identity and taking that multiple to zero. This is where the possible vanishing dephasing coefficients matter.

The real trailing determinant is the second-kind Chebyshev polynomial of degree N-j. On the integration band use the parameterization $`E=2\cos\theta`$, with theta between pi/3 and 2pi/3. The squared-sine integral in the numerator is at least pi/6 minus one quarter for all positive integer frequencies, while the absolute Jacobian is at least the square root of three. As in the uniform absorption proof, this yields

```math
p_j\ge a_b,\qquad
a_b=\frac{\sqrt3(\pi/6-1/4)}{2\pi D^2}>0 .
```

A localization starts a new interval at a site. Each such interval ends at the sink with conditional probability at least $`a_b`$, independent of the history. Each interval, including the initial one, has conditional mean length at most $`T/c_b`$. Conditional geometric iteration bounds the mean absorption time from every normalized input by $`(T/c_b)(1+a_b^{-1})=O_b(N)`$. The Markov inequality and iteration of the surviving state then give the same exponentially declining one-particle survival bound on a linear-length time scale as before.

The [vacuum projection](reset_theorem.md#upper-bound-from-one-particle-survival-to-every-reference) and [bidirectional full-algebra dilation](bidirectional_reset.md#dilation-bound-for-every-reference) lift this to half-diamond replacement for arbitrary inputs and references. Those arguments do not require a positive dephasing floor: zero-rate phase flips are simply absent. The determinant and [filling-sensitive count lower bounds](bidirectional_reset.md#occupation-fluctuations-give-the-converse) still apply on every phase-flip record and after averaging. Together they give the sublattice theorem, including the logarithm in register size and target error.

## Coverage obstruction: a coherent state in an unmonitored interval

Let the unmonitored interval have local coordinates j from 1 to L, and choose the normalized one-particle vector psi with amplitudes proportional to

```math
f_j=\sin^2\!\left(\frac{\pi j}{L+1}\right)
```

inside the interval and zero elsewhere. Then $`Q\psi=0`$ even at arbitrarily strong rates outside it. This is a smooth band-edge envelope, not an assumption of Anderson localization. The sum of the squared amplitudes before normalization is at least $`3(L+1)/8`$. The discrete second difference of f is at most $`2\pi^2/(L+1)^2`$ in absolute value, including the two possible residual entries outside the interval. After normalization,

```math
\Vert(h-2I)\psi\Vert\le\frac{4\pi^2}{(L+1)^2}.
```

The no-event propagator is contractive. Duhamel's identity comparing it with the scalar band-edge phase gives

```math
\Vert K_t\psi-e^{-2it}\psi\Vert
\le t\Vert(h-2I)\psi\Vert.
```

Until time $`(L+1)^2/(32\pi^2)`$ the difference is at most one eighth. The no-event branch is a positive contribution to the surviving one-body semigroup, so, with $`P_\psi=|\psi\rangle\langle\psi|`$,

```math
\mathrm{Tr}\bigl[P_\psi T_t(P_\psi)\bigr]
\ge |\langle\psi|K_t|\psi\rangle|^2\ge\frac{49}{64}.
```

This overlap has an operational interpretation for the full register at any bath filling. For occupation p at most one half, prepare the valid Gaussian covariance $`C(0)=pI+(1-p)P_\psi`$; above one half use $`C(0)=pI-pP_\psi`$. The shifted covariance evolves under T_t. Measurement of the occupation of mode psi at the final time has bias from the target at least

```math
\max(p,1-p)\frac{49}{64}\ge\frac{49}{128}\gt\frac14.
```

The effect is part of a legitimate channel-distance witness, requiring neither a retained reference nor the dephasing record. Therefore half-diamond reset error remains above one quarter for the claimed time. The excluded positions (site 1 and the m dephased sites) partition the remaining locations into at most m+1 intervals, completing the count obstruction. If all sites are covered the count requirement is already satisfied.

The slow wavepacket's lifetime depends on an interval of *zero* dephasing and the quadratic band-edge dispersion. The lower bound does not assume a particular shape or strength of the noise elsewhere, but does depend on the fixed uniform hopping. The [resource interpretation](interpretation.md#spatial-coverage-and-the-noise-budget) and [closest-work comparison](../references/RELATED_WORK.md#spatially-intermittent-dephasing) explain this boundary.

[Scientific route](README.md) · [Finite checks](../verification/README.md#spatial-coverage).
