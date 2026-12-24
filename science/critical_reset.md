# A cutoff for long-range fermionic reset

A register can have vanishing density and still be easy to distinguish from vacuum. The last few particles set the time to reset. The logarithm in the decay rate cancels the logarithm in the number of decay times needed to empty the register.

## Device and theorem

On the open interval from 1 through $`N`$, set $`h_{ii}=0`$ and $`h_{ij}=|i-j|^{-3/2}`$ for distinct sites. Use the [full matrix algebra, dissipator and half-diamond convention](model.md). With $`H=\sum_{ij}h_{ij}c_i^\dagger c_j`$ and $`n_j=c_j^\dagger c_j`$, run

```math
\mathcal L\rho=-i[H,\rho]+\mathcal D[c_1]\rho+\sum_j\mathcal D[n_j]\rho.
```

Elapsed time $`t`$ costs sink action $`t`$ and total dephasing exposure $`Nt`$. There are no controls, auxiliary modes, feedback or bath records. The [nearest-neighbor theorem](reset_theorem.md) uses a different Hamiltonian and noise budget.

Let $`d_N(t)`$ be half the diamond distance from vacuum replacement, allowing arbitrary inputs and references. With natural logarithms define

```math
\nu=\pi^2/2,\qquad t_0=N^2/\nu,\qquad b_N=t_0/\log N.
```

**Theorem.** For each fixed real $`s`$, at $`t=t_0+s b_N`$ the particle count from the fully occupied input converges in law to a Poisson variable of mean $`A e^{-s}`$. In the same window,

```math
d_N(t_0+s b_N)\longrightarrow1-\exp(-A e^{-s}),
```

```math
A=\frac8{\pi^2}e^{-c_*/\nu}=1.2791649223\ldots .
```

The constant $`c_*`$ is given below. Thus the limiting error at $`t_0`$ is **0.72173042** to eight decimals. For fixed $`0\lt \epsilon\lt 1`$, let $`t_\epsilon`$ be the first time the error reaches $`\epsilon`$. Contractivity and the stationary vacuum make the error nonincreasing. Inverting the continuous strictly decreasing profile gives

```math
t_\epsilon=t_0+b_N\left(\log\frac{A}{-\log(1-\epsilon)}+o(1)\right).
```

The quarter-error time is $`t_0+(1.49210678\ldots+o(1))b_N`$. The window is smaller than the leading time by a logarithm. At fixed positive multiples of $`t_0`$ below and above one the errors therefore tend to one and zero, respectively.

## The actual covariance

Write $`P=|1\rangle\langle1|`$. For full occupation $`C_{ij}=\langle c_j^\dagger c_i\rangle`$ satisfies $`C(0)=I`$ with mean $`M(t)=\mathrm{Tr}\,C(t)`$. Write $`\mathcal G_1`$ for the [one-body generator](model.md#one-body-equation-without-a-gaussian-input-assumption) at these rates. Let $`\mathcal A=-\mathcal G_1`$ so that $`C(t)=e^{-t\mathcal A}I`$. The covariance equation is

```math
\mathcal A X=i[h,X]+\mathrm{off} X+\tfrac12\{P,X\}.
```

Here the off-diagonal projection deletes the diagonal. Split Hermitian matrices, with the real Hilbert–Schmidt product, into diagonals, real symmetric off-diagonals and imaginary skew-symmetric matrices. Complexify this space for the resolvent. The map $`i[h,\cdot]`$ is skew-adjoint and switches the real and imaginary parts. Thus

```math
\mathcal A=
\begin{pmatrix} V&0&-B^*\\0&W&-D^*\\B&D&W\end{pmatrix}
=\begin{pmatrix} V&-U^*\\ U&F\end{pmatrix},\qquad
U=\binom0B,\qquad V=P .
```

Here $`Bv=i[h,\mathrm{diag} v]`$, $`D`$ is the same commutator on real off-diagonals, and $`W_{ij}=1+(\delta_{i1}+\delta_{j1})/2`$ acts entrywise for $`i\ne j`$. All block norms are bounded uniformly since $`\|h\|_{\mathrm{op}}\le2\sum_{r\ge1} r^{-3/2}`$. In particular $`\Re F\ge I`$.

## What the squared-hopping prediction omits

The diagonal Schur complement of $`\mathcal A-z`$ is $`K-z+E(z)`$, where

```math
K=V+U^*F^{-1}U=V+B^*G^{-1}B,\qquad G=W+DW^{-1}D^*,
```

```math
E(z)=U^*((F-z)^{-1}-F^{-1})U .
```

The bare prediction $`K_{\rm b}`$ sets $`G=I`$. Keeping just $`G=W`$ gives $`K_{\rm c}`$ with contact damping. Each includes the killing term at 1. Their common reference form is

```math
\langle v,K_{\rm b}v\rangle=|v_1|^2+\|Bv\|_2^2
=|v_1|^2+2\sum_{i\lt j}\frac{|v_i-v_j|^2}{(j-i)^3}.
```

All three forms are comparable by $`I\le G\le cI`$. Since $`U^*U\le cK`$, the resolvent identity gives

```math
\|K^{-1/2}E(z)K^{-1/2}\|\le c'|z|\qquad (|z|\le 1/2).
```

The static comparison alone would leave the cutoff coefficient undetermined.

## Static spectral input

The [mixed boundary spectrum](https://github.com/GoGoKo699/Dephased-Spin-Transport/blob/d8f0e3ae55583f3af1f0cfa80eedf3b78f044ed9/science/critical-interval.md#mixed-boundary-spectrum) in **Dephased Spin Transport** applies to exactly these three choices of $`G`$. Its folded-cycle bound gives compactness, including the left boundary value. Testing smooth mixed sines against the energy controls the boundary residual. Truncated shifts bound the coherent feedback on these sines even at unit dephasing. With $`\sigma=(\log N)/N^2`$, the two lowest eigenvalues of each static operator obey

```math
N^2\mu_1=\nu\log N+c_*+O(1/\log N),\quad
\mu_2/\sigma\to9\nu.
```

Here $`\gamma_{\mathrm E}`$ is Euler's constant and

```math
\begin{aligned}
a(y)&=4(1-y)\sin^2(\pi y/4)/y^2,\quad a(0)=\nu/2,\\
c_*&=\nu\gamma_{\mathrm E}+2\int_0^1\frac{a(y)-a(0)}y\,dy\\
&=-2.2513835418\ldots .
\end{aligned}
```

Put $`Q(v)=\langle v,Kv\rangle/\sigma`$. For a unit vector with $`Q(v)\to\nu`$, the rescaled components $`\sqrt N v_i`$ approach $`\phi_0(x_i)=\sqrt2\sin(\pi x_i/2)`$ uniformly after choice of phase, where $`x_i=(i-1)/N`$. Thus the normalized slow weight for either network approaches $`8/\pi^2`$.

The stationary spin theorem alone does not yield a vacuum reset law. Its two contacts have strictly interior occupations. A fermion hopping over occupied sites also carries a Jordan–Wigner parity sign that ordinary spin exchange lacks. The common input is the interval energy estimate.

## From the static spectrum to the time evolution

The static ground eigenvalue approximates a genuine rate. A uniform bound on the rest of the semigroup is essential, since eigenvalue locations alone leave transient amplification uncontrolled. Use $`\sigma=(\log N)/N^2`$ and fix $`a=3\nu`$.

### One pole near the origin

For $`z=x+iy`$, consider $`0\le x\le a\sigma+\kappa|y|`$, $`|y|\le\delta`$, where $`0\lt \kappa\le1`$. Exclude the open disk $`|z-\nu\sigma|\lt \nu\sigma/3`$. For every eigenvalue $`\mu`$ of $`K`$, the gap in the static theorem gives $`|\mu-z|\ge c(\mu+|z|)`$ uniformly for large $`N`$. For $`|y|\ge\sigma`$ use $`|z|\le(a+2)|y|`$ and separate $`\mu\gt 2|z|`$. For $`|y|\le\sigma`$ use the disk and $`\mu_2/\sigma\to9\nu`$.

Conjugating $`K-z`$ on both sides by $`(K+|z|I)^{-1/2}`$ therefore gives a bounded inverse. In this metric $`E(z)`$ has norm $`O(|z|)`$ by the Schur estimate. Choose $`\delta`$ sufficiently small. Neumann inversion and block elimination give

```math
\|(\mathcal A-z)^{-1}\|_{2\to2}\le c/(\sigma+|y|).
```

The estimate also holds with $`E`$ multiplied by any number in $`[0,1]`$. Since $`\det(\mathcal A-z)=\det(F-z)\det(K-z+E(z))`$, the argument principle on the disk counts exactly one simple root $`\lambda`$. Reality of the matrix in the Hermitian basis makes it real. For real $`z`$ near zero the static kernel becomes $`V+B^*(W-z+D(W-z)^{-1}D^*)^{-1}B`$. The relative form estimate and min–max put all but the first level above the disk. For the first level they give $`\lambda=\mu_1(1+O(\sigma))`$.

### Closing the contour

For a unit approximate eigenvector $`(v,u)`$ with residual norm $`\epsilon`$, accretivity gives $`\|u\|^2\le x+\epsilon`$. The diagonal block is real self-adjoint, so $`|y|\le\epsilon+c\|u\|`$. For $`|y|\ge\delta`$, choosing $`\kappa`$ sufficiently small bounds the resolvent uniformly throughout $`0\le x\le a\sigma+\kappa\delta`$ for large $`N`$. Accretivity excludes the left half-plane.

Integrate around the remaining spectrum using left edge $`x=a\sigma+\kappa\min(|y|,\delta)`$, closing at $`y=\pm R`$ and $`x=R`$ with $`R\gt 2\sup_N\|\mathcal A\|+2`$. For $`t\ge1/\sigma`$ the low segment costs at most $`c e^{-a\sigma t}\int_0^\delta e^{-\kappa yt}(\sigma+y)^{-1}\,dy=O(e^{-a\sigma t})`$. For larger imaginary parts use the uniform bound just obtained, and on the closing edges use a large-radius Neumann series. Since the contour lies to the right of twice the first decay rate for large sizes, this bounds the remainder as claimed below. For smaller times use contraction and the bounded projection below.

## The surviving weight

In the real Hermitian basis, a unit right eigenvector $`X=(v,u)`$ has $`\|u\|=O(\sqrt\sigma)`$, $`Q(v)\to\nu`$ by the Schur equation and $`\sqrt N v_i\to\phi_0(x_i)`$ uniformly up to sign. The off-diagonal operator norm is at most its Hilbert–Schmidt norm. Thus $`\|X\|_{\mathrm{op}}=O(N^{-1/2})`$. Transposition $`J`$ gives $`\mathcal A^*=J\mathcal A J`$, so the spectral projection $`\Pi`$ uses left vector $`JX`$ with $`\langle JX,X\rangle=1-O(\sigma)`$. Consequently

```math
\|e^{-t\mathcal A}-e^{-\lambda t}\Pi\|_{2\to2}\le c e^{-2\lambda t}.
```

The normalized projection weight satisfies

```math
\frac{\langle I,\Pi I\rangle}N=\frac{(\mathrm{Tr}\,X)^2}{N\langle JX,X\rangle}\ \longrightarrow
\left(\int_0^1\phi_0\right)^2=\frac8{\pi^2}.
```

The higher modes therefore leave a uniformly controlled remainder, with

```math
M(t)=e^{-\lambda t}\langle I,\Pi I\rangle+O(N e^{-2\lambda t}).
```

At $`t=t_0+s b_N`$, $`\lambda t=\log N+c_*/\nu+s+o(1)`$. Thus $`M(t)\to A e^{-s}`$. The rate and normalized weight are asymptotically the same for both network predictions, even though their finite values differ from the covariance calculation.

At $`t_0`$ the variance test alone gives a limiting lower bound of $`A/(1+A)=0.5612428\ldots`$. The [particle-count and reference argument](extinction.md) proves the Poisson limit, shows full occupation maximizes the nonempty probability and bounds coherences across different counts. This proves the stated half-diamond profile.

[Finite checks](../verification/README.md#critical-long-range-hopping) · [Scientific overview](README.md) · [Related work](../references/RELATED_WORK.md) · [Repository](../README.md)
