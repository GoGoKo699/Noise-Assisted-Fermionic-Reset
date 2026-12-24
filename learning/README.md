# How long until the last particle leaves?

A boundary sink empties an isolated occupied site at a known rate. How quickly can it erase the state of a whole chain, including correlations with a reference? Two hopping laws lead to different answers. Both problems allow arbitrary inputs and keep all bath records inaccessible.

Start with the [one-mode calculation](LANDI_BRIDGE.md#a-one-mode-example). The remaining particle count and the error in replacing the register by vacuum can differ even for a single site. The [source bridge](LANDI_BRIDGE.md) connects this example to Landi, Poletti and Schaller, [*Non-equilibrium boundary-driven quantum systems: models, methods and properties*, arXiv v4](https://arxiv.org/abs/2104.14350v4).

## Choose a route

| Question | Starting point | Proof |
|---|---|---|
| How does a local bath affect a reference-entangled register? | [M01–M14](MILESTONES.md#m01-register-and-vacuum) | [Model and error](../science/model.md) |
| Why can weak dephasing speed up nearest-neighbor reset? | [M15–M20](MILESTONES.md#m15-native-cubic-obstruction) | [Absorption](../science/absorption.md) and [channel bounds](../science/reset_theorem.md) |
| What survives detuning, bath injection or switching off the even-site baths? | [M17](MILESTONES.md#m17-detuning-and-uneven-noise) and [M21–M22](MILESTONES.md#m21-gain-as-well-as-loss) | [Detuning](../science/detuned_reset.md), [injection](../science/bidirectional_reset.md) and [coverage](../science/spatial_coverage.md) |
| Why is the long-range time quadratic despite a logarithmic enhancement of the rate? | [M23–M26](MILESTONES.md#m23-the-critical-interval) | [Critical covariance](../science/critical_reset.md) |
| How does a Poisson count determine the half-diamond cutoff profile? | [M27–M30](MILESTONES.md#m27-a-variance-bound-without-wick-factorization) | [Extinction and references](../science/extinction.md) |

The [thirty milestones](MILESTONES.md) devote fourteen targets to the common background and sixteen to the two arguments. On the nearest-neighbor path the summed phase rate can stay bounded. For the critical long-range result every site receives unit dephasing. Comparing the two laws changes the noise budget as well as the Hamiltonian.

The [finite checks](../verification/README.md) show how far the actual covariance and a squared-hopping estimate can differ on small systems. For the connection with spin transport, see the [mixed-boundary interval](https://github.com/GoGoKo699/Dephased-Spin-Transport/blob/main/science/critical-interval.md). A long fermion hop carries a parity string across intervening sites.

[Scientific overview](../science/README.md) · [Repository](../README.md)
