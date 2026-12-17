# Complete reset under periodic detuning and nonuniform phase noise

Keep unit nearest-neighbor hopping and unit vacuum loss at site 1. Add real onsite energies and let each onsite number-dephasing rate be independently specified. In physical units the onsite energies are compared with the hopping angular frequency. In the dimensionless time used below the generator is

```math
 H=\sum_{j=1}^{N-1}(c_j^\dagger c_{j+1}+c_{j+1}^\dagger c_j)
   +\sum_{j=1}^N v_j n_j,\qquad
 \mathcal L(\rho)=-i[H,\rho]+\mathcal D[c_1](\rho)
   +\sum_{j=1}^N\gamma_j\mathcal D[n_j](\rho).
```

Suppose the real one-particle chain has the bounded-transfer interval specified below for every length. Let the dephasing rates satisfy

```math
 \gamma_j\ge b_-/N,\qquad \sum_{j=1}^N \gamma_j\le b_+,
 \qquad 0\lt b_-\le b_+\lt\infty.
```

**Theorem.** The time for the channel to reach half-diamond error at most $`\epsilon`$ from global vacuum replacement is

```math
 t_{\rm reset}(N,\epsilon)=\Theta\!\left(N\log\frac{N}{\epsilon}\right),
 \qquad N\ge1,\quad 0\lt\epsilon\le\frac12.
```

The constants are uniform in the chain length, the rates and detuning profiles satisfying fixed bounds, and the target error. The class includes a fixed-period onsite detuning with arbitrary bounded-total static defects. A concrete implementation alternates the onsite energies and maintains an inverse-size dephasing floor at every site. The remaining dephasing budget can be distributed arbitrarily, including at a fixed number of sites with order-one rates.

Use the input register as supplied, leave every coupling and the sink on for the theorem's elapsed time, and keep the dephasing baths unread. The output is the register in the vacuum replacement channel up to the prescribed error. The proof uses only the fixed native interactions and incoherent loss, with no feedback, reset oracle, auxiliary register or final measurement. The exponent concerns elapsed time, while the number of controlled onsite specifications and independent noise channels grows linearly with the length.

## Uniform before-jump absorption

Set $`h_N`$ to the real tridiagonal Jacobi matrix with hopping one and onsite values $`v_j`$. Put $`P=|1\rangle\langle1|`$ and $`\Gamma=\mathrm{diag}(\gamma_j)`$. In the one-particle Lindblad sector the sink removes the particle with jump intensity $`\langle P\rangle`$. The other jumps are the site projectors $`\sqrt{\gamma_j}|j\rangle\langle j|`$ and leave the particle at the measured site. The rates differ across sites, so the no-jump propagator is
```math
 K_t=e^{[-ih_N-(P+\Gamma)/2]t}.
```
For any normalized input the derivative of $`\Vert K_t\psi\Vert^2`$ is at most $`-(b_-/N)\Vert K_t\psi\Vert^2`$. This gives a conditional mean interval duration at most $`N/b_-`$ up to either kind of event. The phase-flip unraveling for the many-body lower bound is used separately.

Assume there exists a real energy interval $`I`$ of length at least $`L\gt 0`$ such that for every $`E\in I`$, all real transfer subproducts built from
```math
 T_\ell(E)=\begin{pmatrix}E-v_\ell&-1\\1&0\end{pmatrix}
```
have operator norm at most $`B\ge1`$ independent of $`N`$. The interval may depend on the family member if $`L`$ and $`B`$ are uniform. Each product has determinant one, hence inverse norm at most $`B`$.

A fixed real periodic baseline satisfies this condition on any closed subinterval strictly inside a Bloch band in which the period transfer trace lies strictly between $`-2`$ and $`2`$. The period powers are uniformly bounded by the Cayley–Hamilton identity or elliptic diagonalization. A finite number of start phases and partial periods only affects the bound by a constant. For $`v_\ell=(-1)^{\ell-1}v`$ choose $`I=[\sqrt{v^2+1},\sqrt{v^2+3}]`$, where the period trace $`E^2-v^2-2`$ lies in $`[-1,1]`$. These interval widths and matrix bounds are uniform over a fixed compact range of $`v`$. For total real defects $`\sum_\ell |v_\ell-v_\ell^{\rm baseline}|\le V`$, expand each real perturbed subproduct over the positions at which it takes a rank-one increment instead of a baseline matrix. A term with k increments has k+1 intervening baseline blocks. Each block has norm at most $`B_0`$. Therefore the perturbed products have norm at most $`B_0\exp(B_0 V)`$.

Starting at site $`j`$, the probability of a sink event before any dephasing event is
```math
 p_j=\int_0^\infty |(K_t)_{1j}|^2\,dt
 =\frac1{2\pi}\int_\mathbb R
 \left|\big[EI-h_N+i(P+\Gamma)/2\big]^{-1}_{1j}\right|^2\,dE.
```
The equality is Parseval for the causal solution with exponential square integrability from the positive minimum dephasing. The endpoint inverse entry is a cofactor ratio with unit off-diagonal product, with the trailing determinant on sites $`j+1,\ldots,N`$ in the numerator and the full determinant in the denominator. The full complex determinant absolute value is bounded uniformly by $`D=B\exp[B(1+b_+)/2]`$ on $`I`$. Indeed, each complex transfer increments its real counterpart by rank one of norm $`(\gamma_j+\mathbf1_{j=1})/2`$, the increments sum to at most $`(1+b_+)/2`$, and the same expansion by perturbation positions applies.

On the tail, write $`A=EI-h_{\rm tail}`$ and $`W=\Gamma_{\rm tail}/2`$. For nonempty tails, the matrix $`W`$ is strictly positive and
```math
 \begin{aligned}
 |\det(A+iW)|&=\det W\prod_\nu\sqrt{\lambda_\nu^2+1}\\
 &\ge\det W\prod_\nu|\lambda_\nu|=|\det A|,
 \end{aligned}
```
where $`\lambda_\nu`$ are the real eigenvalues of $`W^{-1/2}AW^{-1/2}`$. Thus cancellations in the complex numerator cannot spoil a lower bound from the real determinant.

For the tail of length $`m=N-j`$, let $`q_k`$ be the determinant of the first $`k`$ sites of that tail, with $`q_{-1}=0,q_0=1`$. The recurrence $`q_k=(E-v_{j+k})q_{k-1}-q_{k-2}`$ implies $`B^{-1}\le\Vert(q_k,q_{k-1})\Vert\le B`$. Differentiating it gives the identity
```math
 q_m' q_{m-1}-q_m q_{m-1}'=\sum_{k=0}^{m-1}q_k^2.
```
For $`m\ge1`$, use a continuously unwrapped angle $`\theta(E)=\mathrm{atan2}(q_m,q_{m-1})`$, which exists because the transfer pair never vanishes. Its derivative lies between $`m/(2B^4)`$ and $`mB^4`$. The lower bound uses $`\sum_{k=0}^{m-1}q_k^2\ge\frac12\sum_{k=0}^{m-1}(q_k^2+q_{k-1}^2)\ge m/(2B^2)`$. Hence
```math
 \int_I q_m(E)^2\,dE\ \ge\
 \frac{1}{mB^6}\int_{\theta(I)}\sin^2\theta\,d\theta\
 \ge\frac{L c_0}{2B^{10}},
```
where $`c_0=\frac12[1-\sup_{d\ge L/(2B^4)}|\sin d|/d]\gt 0`$. Indeed the average of the squared sine over any interval of length $`d`$ is at least $`(1-|\sin d|/d)/2`$. The empty tail has determinant one. Integrating over $`I`$ gives

```math
 p_j\ge a=\min\!\left\{\frac12,\frac{Lc_0}{4\pi B^{10}D^2}\right\}\gt 0
```

for every site.

## Whole-register reset

From an arbitrary one-particle state, the first no-jump interval has conditional mean at most $`N/b_-`$. After each localization event the next interval starts at a site. The conditional probability of ending an interval at the sink is at least $`a`$, so the expected number of remaining intervals is at most $`1/a`$ even with correlated site labels. Thus the mean absorption time from every one-particle state is bounded by $`C_{\rm abs}N`$ for $`C_{\rm abs}=(1+a^{-1})/b_-`$. Apply Markov's inequality at each block boundary to the normalized surviving state. The survival probability is bounded by $`2^{-\lfloor t/(2C_{\rm abs}N)\rfloor}`$.

The adjoint calculation in the [one-body equation](model.md#one-body-equation-without-a-gaussian-input-assumption) works term by term. The new onsite terms are part of the commutator with the one-particle Hamiltonian. Each off-diagonal entry of the occupation matrix has a dephasing contribution $`-(\gamma_i+\gamma_j)C_{ij}/2`$, while diagonal entries have none. These are exactly the additional terms in the one-particle evolution, so the occupation matrix still evolves under the killed one-particle semigroup. The CAR bound $`0\preceq C(0)\preceq I`$ makes the total occupation at most

```math
 q(t)=N2^{-\lfloor t/(2C_{\rm abs}N)\rfloor}.
```

The [vacuum-projection bound](reset_theorem.md#upper-bound-from-one-particle-survival-to-every-reference) gives half-diamond error at most $`\sqrt{q(t)}+q(t)/2`$ when $`q(t)\le1`$, for arbitrary inputs and external references. This implies the explicit reset upper bound

```math
 t_{\rm reset}(N,\epsilon)
 \le 2C_{\rm abs}N\left\lceil\log_2\frac{4N}{\epsilon^2}\right\rceil.
```

For the lower bound, use the [single-port determinant argument](reset_theorem.md#lower-bound-the-single-port-determinant-barrier). Realize each number dephasing separately as Poisson phase flips at rate $`\gamma_j/4`$. Conditional on the flips, the system has number-conserving Gaussian evolution and identical sink action $`t`$. The squared single-particle singular values obey $`\prod_\ell s_\ell=e^{-t}`$ by Liouville's formula, since every phase flip is unitary and the trace of the sink is one. The inherited fully occupied test input has branchwise vacuum probability $`\prod_\ell(1-s_\ell)\le(1-e^{-t/N})^N`$. Averaging yields the same lower bound on error as existing work, $`1-(1-e^{-t/N})^N`$, for any real static detuning and all allowed rates. This proves the uniform reset order on the bounded-transfer class.

## Matched coherent comparator for a defect-free period-two chain

Set every $`\gamma_j=0`$ and preserve the Hamiltonian and sink. Use the upper band edge $`z_0=\sqrt{v^2+4}`$, $`x=(z^2-v^2-2)/2=\cos\theta`$, and $`z(\theta)=\sqrt{v^2+2+2\cos\theta}`$ near $`\theta=0`$. The positive root branch is analytic. Write $`U_k`$ for Chebyshev polynomials of the second kind.

For $`N=2m`$, the real-chain determinant is $`U_m(x)+U_{m-1}(x)`$ and its tail determinant with first site $`-v`$ is $`(z+v)U_{m-1}(x)`$. Adding the sink gives the characteristic polynomial
```math
 U_m(x)+(1+i(z+v)/2)U_{m-1}(x).
```
With $`\theta=u w`$, $`u=1/m`$, the characteristic equation is
```math
 \sin((1+u)w)+(1+i(z(uw)+v)/2)\sin w=0.
```
At $`(w,u)=(\pi,0)`$ the $`w`$ derivative is $`-(2+i(z_0+v)/2)`$. The implicit function has $`w'(0)=-\pi/[2+i(z_0+v)/2]`$, which has strictly positive imaginary part.

For $`N=2m+1`$, the determinants of the real chain and tail are $`(z-v)U_m(x)`$ and $`U_m(x)+U_{m-1}(x)`$. The characteristic polynomial including the sink is $`(z-v+i/2)U_m(x)+(i/2)U_{m-1}(x)`$. The same substitution gives
```math
 (z(uw)-v+i/2)\sin((1+u)w)+(i/2)\sin w=0.
```
Here $`w'(0)=-\pi(z_0-v+i/2)/(z_0-v+i)`$, with strictly positive imaginary part since $`z_0-v\gt 0`$.

For either parity, the expansion $`z(\theta)=z_0-\theta^2/(2z_0)+O(\theta^4)`$ yields decay rate
```math
 -2\mathrm{Im} z(uw(u))=\frac{2\pi\mathrm{Im}w'(0)}{z_0m^3}+O(m^{-4}).
```
The implicit roots are eigenvalues of $`h_N-iP/2`$ for all sufficiently large lengths. A normalized right eigenvector is a valid one-particle input, with exponentially decaying survival according to that rate. Thus the worst-case reset time is $`\Omega(N^3\log(1/\epsilon))`$ for the matched defect-free comparator. The dephasing-assisted theorem above also covers static defects of bounded total strength.

[Scientific reading route](README.md) · [Resource accounting](interpretation.md#counted-physical-resources) · [Finite verification](../verification/README.md#detuning-and-rate-variation)
