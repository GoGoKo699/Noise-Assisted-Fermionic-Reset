# From the last particles to the diamond error

If the mean number of survivors is one, a register could contain one particle every time or all its particles on a rare occasion. These possibilities give very different vacuum probabilities. In the [critical long-range chain](critical_reset.md), the survivors from a full register have a Poisson limit. We prove this by bounding the correlations left by number dephasing. We also show why an external reference cannot change the limiting error.

Use the [full matrix algebra and vacuum replacement convention](model.md). Here the one-particle Hamiltonian has zero diagonal and real hopping $`h_{ij}=|i-j|^{-3/2}`$ for distinct sites. The vacuum sink at site 1 has unit rate. Each site undergoes independent number dephasing at unit rate. Write $`d_N(t)`$ for the half-diamond error. No bath record is available.

Start fully occupied. Let $`K`$ be the outcome of measuring $`\widehat K=\sum_j n_j`$ at time $`t`$. Write $`p_{\mathrm{full}}=\Pr(K\gt 0)`$ and set

```math
C_{ij}=\langle c_j^\dagger c_i\rangle,\qquad
M=\mathrm{Tr}\,C=\mathbb E K.
```

## The count variance at finite size

For increasing lists $`I,J`$ of length $`k`$, form the matrix

```math
(F_k)_{I,J}=
\langle c_{j_1}^\dagger\cdots c_{j_k}^\dagger
c_{i_k}\cdots c_{i_1}\rangle .
```

This matrix is positive by the quadratic form test. Its diagonal counts occupied subsets once each, so

```math
F_0=1,\quad F_1=C,\quad
\mathrm{Tr}\,F_k=\mathbb E\binom Kk .
```

Work in the normalized occupation basis of the antisymmetric space. Write $`\bigwedge^k X`$ for the restriction of the tensor power of $`X`$ and $`X^{[k]}`$ for the sum of its actions on individual slots. Put $`P_j=|j\rangle\langle j|`$ and $`P=P_1`$. Directly applying the generator to the monomials gives $`\dot F_k=\mathcal G_k(F_k)`$, where

```math
\begin{aligned}
\mathcal G_k(X)
&=-i[h^{[k]},X]-\tfrac12\{P^{[k]},X\}\\
&\quad-\tfrac12\sum_j[P_j^{[k]},[P_j^{[k]},X]] .
\end{aligned}
```

The Hamiltonian acts on each index. Loss damps by one half per occurrence of site 1 in the two lists, and dephasing by one half per site in their symmetric difference. These statements follow from the canonical anticommutation relations for any input. Alternating unitary evolution, absorption and phase averaging gives a completely positive, trace-nonincreasing semigroup. For the full input $`F_k(0)=I`$ and $`C(t)=e^{t\mathcal G_1}I`$. In particular $`0\preceq C(t)\preceq I`$ since $`\mathcal G_1(I)=-P`$.

### Why the correction has a sign

Put $`B_j=-i[P_j,C]`$ and let $`[z^2]`$ extract a quadratic coefficient. In the double commutator on a tensor power the terms hitting distinct slots occur in both orders. This cancels the factor one half. The terms hitting one slot are already in the ordinary derivative. Consequently

```math
\begin{aligned}
S_k&=(\partial_t-\mathcal G_k)\bigwedge^k C\\
&=-\sum_j[z^2]\bigwedge^k(C+z B_j).
\end{aligned}
```

Each $`B_j`$ is traceless Hermitian of rank at most two. Its only possible nonzero eigenvalues are a pair $`\eta_j,-\eta_j`$. Thus $`\bigwedge^2 B_j\preceq0`$. A vector antisymmetric in all slots is antisymmetric in the two chosen slots. Tensoring this negative pair with positive copies of $`C`$ on the other slots and compressing preserves the sign. This proves $`S_k\succeq0`$. The initial difference vanishes, so

```math
\begin{aligned}
D_k(t)&=\bigwedge^k C(t)-F_k(t)\\
&=\int_0^t e^{(t-u)\mathcal G_k}S_k(u)\,du
\succeq0 .
\end{aligned}
```

At order two this gives

```math
\begin{aligned}
\mathrm{Var}(K)&=M+2\mathrm{Tr}\,F_2-M^2\\
&\le M-\mathrm{Tr}(C^2)\le M .
\end{aligned}
```

Cauchy–Schwarz applied to $`K\mathbf 1_{K\gt0}`$ proves, for positive mean,

```math
d_N(t)\ge p_{\mathrm{full}}
\ge\frac{M^2}{M^2+M-\mathrm{Tr}(C^2)}
\ge\frac M{1+M}.
```

The first inequality uses the nonempty event as a test against vacuum. The proof allows strict inequality in the comparison of factorial matrices. Treating the averaged state as Gaussian would set every $`D_k`$ to zero.

## Which input maximizes survival?

Define $`H_k`$ by the same construction for holes $`b_j=c_j^\dagger`$. Then $`H_1=I-C^T`$, and the hole Hamiltonian is $`-h^T`$ up to a scalar in Fock space. Denote the corresponding change in $`\mathcal G_k`$ by $`\mathcal G_k^{\mathrm h}`$. Loss becomes hole creation and gives

```math
\begin{aligned}
\dot H_k&=\mathcal G_k^{\mathrm h}(H_k)+J_kH_{k-1}J_k^\dagger,\\
J_k v&=e_1\wedge v,\qquad H_0=1.
\end{aligned}
```

Indeed the jump $`b_1^\dagger`$ adds a lower-order entry precisely when both lists contain site 1. Removing the first index from each gives positive sign and coefficient one. The damping in $`\mathcal G_k^{\mathrm h}`$ is unchanged.

All initial hole matrices of positive order are positive semidefinite and vanish for a full register. Induction in the integral equation therefore minimizes every $`H_k(t)`$ at that input. At order $`N`$ this scalar is the vacuum probability. Thus full occupation maximizes the nonempty probability, even when the register is the marginal of an entangled state.

For this input we also have $`H_k\preceq\bigwedge^k H_1`$. Indeed the derivative of the exterior power has the same gain term with $`\bigwedge^{k-1}H_1`$ in place of $`H_{k-1}`$, by expansion of minors along site 1. Its remaining source is positive by the pair argument above. Induction from order one proves the claim. Taking order $`N`$ and using the eigenvalues of $`C`$ gives

```math
1-e^{-M}\le 1-\det(I-C)
\le p_{\mathrm{full}}\le\min(1,M).
```

## An arbitrary reference and coherences between counts

The dissipators split exactly as

```math
\sum_j\mathcal D[n_j]
=\frac1N\mathcal D[\widehat K]
+\sum_j\mathcal D[n_j-\widehat K/N].
```

After extracting the first term, the remaining Lindblad generator commutes with rotations by total number. The sink jump only acquires a phase. Group matrix elements by the particle count of their row minus that of their column. Each subspace of fixed difference $`q`$ is invariant, and the extracted semigroup multiplies it by $`e^{-tq^2/(2N)}`$. The projection onto this subspace has diamond norm at most one because it is a Fourier average of unitary channels with weights of modulus one.

Pinch the joint output of any register and reference state by the register's total number. Its trace distance from vacuum replacement now equals its nonempty probability. The positive nonvacuum blocks have a reference marginal equal to the negative of the difference in the vacuum block, since the whole reference marginal is unchanged.

The half-diamond distance optimizes over such joint states. Restoring the discarded terms costs at most half the sum of their trace norms. Combining opposite signs of $`q`$ cancels this half and gives

```math
0\le d_N(t)-p_{\mathrm{full}}(t)
\le\sum_{q=1}^N e^{-tq^2/(2N)} .
```

At times of order $`N^2`$ the right side is exponentially small in $`N`$. Pinching is a comparison in the proof. The physical channel runs without measurements.

## Bounding coincident survivors

Write $`T(v)=e^{v\mathcal G_1^*}I`$, use the Hilbert–Schmidt norm $`\|\cdot\|_2`$, and let $`\mathrm{off}`$ delete the diagonal. Define

```math
L(t)=\int_0^t\|T(t-u)\|_{\mathrm{op}}^2
\|\mathrm{off}\, C(u)\|_2^2\,du .
```

For every $`k\ge2`$ we claim

```math
\mathrm{Tr}\,D_k(t)
\le\frac{M(t)^{k-2}}{(k-2)!}L(t).
```

The adjoint reverses the Hamiltonian sign, so the same comparison starting at identity gives $`e^{v\mathcal G_k^*}I\preceq\bigwedge^k T(v)`$. In the integral for $`\mathrm{Tr}\,D_k`$ we can therefore pair the positive source with this upper bound. Set $`Y=\sqrt{T(t-u)}`$, $`C'=YC(u)Y`$ and $`B'=YB_j(u)Y`$. Multiplicativity of exterior powers makes the contribution of site $`j`$ to the upper bound

```math
-[z^2]\,\mathrm{Tr}\bigwedge^k(C'+zB').
```

In an eigenbasis of $`B'`$ this vanishes for rank below two. Otherwise it is $`-\beta_+\beta_-`$ times the sum of principal minors of order $`k-2`$ of $`C'`$ on the remaining coordinates, where $`\beta_+\gt0\gt\beta_-`$ are the two eigenvalues of opposite sign. The sum is bounded by $`(\mathrm{Tr}\,C')^{k-2}/(k-2)!`$ by positivity. The semigroup law gives $`\mathrm{Tr}\,C'=M(t)`$. Taking the norm of the second exterior power gives

```math
\begin{aligned}
-\beta_+\beta_-&\le\|T(t-u)\|_{\mathrm{op}}^2 \eta_j^2,\\
\eta_j^2&=\sum_{\ell\ne j}|C_{\ell j}(u)|^2 .
\end{aligned}
```

Summing proves the claim. The quadratic coefficient already includes every choice of the pair.

## The Poisson limit

Here we use the [critical covariance estimates](critical_reset.md). The simple decay rate is $`\lambda`$. The right and left slow matrices have unit Hilbert–Schmidt norm, operator norm $`O(N^{-1/2})`$ and overlap bounded away from zero. The remaining propagator has induced Hilbert–Schmidt norm $`O(e^{-2\lambda v})`$. Applying the propagator and its adjoint to the identity, of norm $`\sqrt N`$, gives for uniform constants

```math
\begin{aligned}
\|C(u)\|_2&\le c_1\sqrt N e^{-\lambda u},\\
\|T(v)\|_{\mathrm{op}}&\le c_1(e^{-\lambda v}+\sqrt N e^{-2\lambda v}).
\end{aligned}
```

Also $`0\preceq T(v)\preceq I`$ by the adjoint equation. Using $`\min(1,x)\le\sqrt x`$ on the fast term gives $`\|T(v)\|_{\mathrm{op}}\le c_2 N^{1/4}e^{-\lambda v}`$. The covariance equation yields

```math
\frac{d}{du}\|C\|_2^2
=-2\|\mathrm{off}\, C\|_2^2-2\mathrm{Tr}(PC^2).
```

Discard the last nonpositive term and integrate by parts against $`e^{2\lambda u}`$. The initial squared norm is $`N`$, and the weighted squared norm stays bounded by $`c_1^2 N`$. Thus

```math
L(t)\le c_3 N^{3/2}(1+\lambda t)e^{-2\lambda t}.
```

In the window $`\lambda t=\log N+O(1)`$ this is $`O(\log N/\sqrt N)`$, and $`\mathrm{Tr}(C^2)=O(1/N)`$. Expanding the generating function and the determinant in exterior powers now gives

```math
\left|\mathbb E(1+z)^K-\det(I+zC)\right|
\le |z|^2 e^{|z|M}L(t).
```

Whenever $`M\to m`$ in this window, the determinant tends to $`e^{zm}`$ for fixed complex $`z`$. Indeed the largest eigenvalue tends to zero and the total quadratic error in the logarithm is $`O_z(\mathrm{Tr}(C^2))`$. Taking $`z=e^{i\theta}-1`$ proves convergence in distribution to a Poisson count of mean $`m`$. Taking $`z=-1`$ gives the vacuum probability directly.

The [long-range spectral theorem](critical_reset.md) gives $`M\to A e^{-s}`$ at $`t=t_0+s b_N`$ for fixed real $`s`$. The reference bound therefore yields

```math
d_N(t_0+s b_N)\longrightarrow 1-\exp(-A e^{-s}).
```

Return to the [reset results](../README.md) for the other rate and geometry regimes.
