# Fast reset with a sublinear number of phase baths

## Static design and guarantee

Take the [clean-chain model](spatial_coverage.md) with unit nearest-neighbor hopping h on N sites, a unit total rate at the boundary port 1, and product target filling p in [0,1]. For fixed b > 0 draw M = ceil(A √N ln(2N)) independent uniform sites. Assign strength b/M per draw, adding repeated draws at the same site. Use independent number dephasing at the resulting sites. The sampled map remains fixed. The design requires neither feedback nor access to noise records.

For a sufficiently large absolute A, with probability at least 1−O(N⁻²) over placement, **simultaneously for all fillings and 0 < ε ≤ 1/4**, the time to half-diamond distance ε from replacement satisfies

    t_p(N,ε) = Θ_b(N log(N/ε)).

Thus sublinear coverage suffices, even with a fixed sum of coefficients. This gives an existence result as well as a sampling algorithm. The [empty-interval obstruction](spatial_coverage.md#coverage-obstruction-a-coherent-state-in-an-unmonitored-interval) requires Ω(√(N/log N)) sites at fixed error. There is still a logarithmic gap. Arbitrary placement of the stated number of sites can fail, for example if they cluster near the port.

## 1. Free observation at many scales

Write U(t) = exp(−iht), P_j for the site projection, Γ for the diagonal matrix of dephasing coefficients, P = P₁, and Q = Γ+P. For a positive matrix W let

    G_W(L) = ∫₀ᴸ U(t)† W U(t) dt.

Translating an integration interval unitarily conjugates its Gramian. We will use the following estimates, with constants independent of L and N.

1. For 1 ≤ L ≤ N, the norm of every G_{P_j}(L) is O(√L), while G_P(L) has norm O(1).
2. With the stated placement probability, G_Γ(N) ≥ (b/2)I and ‖G_Γ(L)‖ ≤ C b √(L/N) at all lengths L = N/2ᵏ ≥ 1.
3. For L < 1, the deterministic bounds bL for Γ and L for P suffice.

For the first claim the eigenenergies are E_k = 2 cos(πk/(N+1)), with eigenvector amplitudes u_k(j) of modulus at most √(2/(N+1)). The preimage of an energy window of width w ≤ 1 in the angle interval [0,π] has length O(√w). Indeed the smallest energy drop on an interval of angular length r is 2(1−cos r). Thus the sum of |u_k(j)|² in any energy window of width 1/L is O(1/√L+1/N). The endpoint instead has mass O(1/L+1/N), as shown by the sine weights in the [endpoint estimate](spatial_coverage.md#finite-time-endpoint-observation).

Majorize the integration window by e^(1/4) exp(−(t−L/2)²/L²) on the real line. In the energy basis the dominating Gramian has entries bounded in modulus by

    C L |u_k(j)u_l(j)| exp(−L²(E_k−E_l)²/4).

Apply the Schur test with weights |u_k(j)|, omitting zero rows. Partition energy into intervals of length 1/L outward from E_k. The Gaussian factors are summable in the interval index. This gives the first claim, including the endpoint improvement.

For the second claim, each independent positive summand (b/M)G_{P_j}(L) has norm ≤ R = C b √L/M and expectation bL I/(MN). The total mean is μI = bL I/N. The [matrix Chernoff inequalities](https://arxiv.org/abs/1004.4389) of Tropp give an upper-tail bound N(eμ/u)^(u/R) at any u ≥ μ. Take u = e² b √(L/N). Then eμ/u ≤ 1/e and u/R ≥ c M/√N. At L = N the lower-tail probability at μ/2 is ≤ N exp(−μ/(8R)). Taking A large and summing over the logarithmically many scales proves the claim. Only the largest scale needs a relative lower estimate.

## 2. Control the damped path

A large integral along the free orbit alone need not imply a physical jump. Absorption changes that orbit. For a unit vector ψ set

    x(t) = U(t)ψ,     y(t) = exp((−ih−Q/2)t)ψ.
    q = ∫₀ᴺ ‖Q^(1/2)y(t)‖² dt = 1−‖y(N)‖².

Here q is the probability of a phase localization or absorption before time N in the one-particle representation. Duhamel gives Γ^(1/2)(x−y) = K[Q^(1/2)y]/2 where, on vector-valued L²[0,N],

    (Kf)(t) = ∫₀ᵗ Γ^(1/2) U(t−s) Q^(1/2) f(s) ds.

We show ‖K‖ ≤ C_b. Subdivide [0,N] into dyadic intervals. For each interval pair its left half I with its right half J, with split time a and common half-length L. Every pair s < t belongs to exactly one such rectangle up to null sets, by the first subdivision separating s and t. The operator for that rectangle factors as

    f ↦ ∫_I U(a−s) Q^(1/2) f(s) ds = v,
    v ↦ [t ↦ Γ^(1/2) U(t−a) v] on J.

The squared norms of the two factors are ‖G_Q(L)‖ and ‖G_Γ(L)‖. The first uses the negative time interval [−L,0], which is a translate of [0,L]. The product of norms is O_b((L/N)^(1/4)) for L ≥ 1 and O_b(L) below one. At a given length the input intervals are pairwise disjoint, as are the output intervals, so the bound applies to the whole scale without a factor counting rectangles. Both geometric series converge uniformly. For finite N the omitted diagonal strip also tends to zero in Hilbert–Schmidt norm, identifying the sum with K.

The free lower bound now gives

    √(b/2) ≤ ‖Γ^(1/2)x‖_L² ≤ (1 + ‖K‖/2) √q.

Thus q is bounded below by a positive constant depending only on b for **every** input. Reapplying the estimate after each event-free interval of length N bounds the conditional mean waiting time by C_b N.

## 3. Absorption, then global reset

Every phase localization leaves a site state. The [uniform absorption proof](spatial_coverage.md#uniform-absorption-after-localization) uses only the clean transfer matrices, Q ≥ P diagonal and Tr Q ≤ 1+b. To recall the key uniformity, in the energy band [−1,1] the full determinant of EI−h+iQ/2 has modulus at most 3 exp(3(1+b)/2) by expanding in the diagonal increments. The cofactor from any site to the endpoint has modulus at least that of the corresponding real trailing determinant by positivity of the added imaginary part. Integrating its squared Chebyshev expression over the band gives a positive lower bound independent of the site. Parseval therefore gives a probability a_b > 0 of absorption before the next localization. No positive dephasing floor enters this step.

Each waiting period has mean ≤ C_b N and after the first the probability of needing another period is at most 1−a_b conditionally. The mean time to absorption is at most C_b N(1+1/a_b). Markov's inequality over twice that time and iteration on the normalized surviving state yield an exponential survival bound on the N scale.

The [bidirectional dilation and counting converse](bidirectional_reset.md) then give the claimed half-diamond bounds. The dilation lifts uniform one-particle survival to all input-reference states with a polynomial register-size prefactor, accounting for the logarithm. The converse uses the phase-record determinant and occupation fluctuations with port rate one, unchanged by setting some phase rates to zero. The design probability concerns the static coefficients, separate from the physical channel average.

The [precedents](../references/REFERENCES.md) include transport criteria that concern specific excitations or currents. Here the crucial estimate concerns every input, and the output guarantee is for the entire register. Run `python verification/check_extension.py` with NumPy and SciPy for a finite Gramian and no-event comparison. The small example does not estimate the universal sampling constant.
