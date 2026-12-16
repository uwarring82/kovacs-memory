# From a matched observable to a testable prediction

In Kovacs's polymer protocol the volume after reheating could agree with the
equilibrium volume and subsequently increase. The preparation constrained one
moment. Different internal contributions could cancel at the switch and then
relax at different rates. [Bertin et al.](https://arxiv.org/abs/cond-mat/0306089)
reproduce the historic traces in Fig. 1. [Prados and Brey](https://arxiv.org/abs/0911.4015)
derive a master-equation treatment. [Cugliandolo et al.](https://arxiv.org/abs/cond-mat/0403706)
explored quantum glass models already in 2004.

With row distributions, final kernel P, stationary distribution π and
observable e, matching means (q − π)e = 0. Future responses are (q − π)Pⁿe.
A strong Mpemba preparation instead suppresses overlap with a slow eigenspace.
These conditions are distinct. A time-independent Markov kernel is enough
for the first experiment below.

## Discrete Kawasaki dynamics

[Implementation](kovacs.py) independently enumerates all 12,870 half-filled
configurations. H = −J Σ sᵢsⱼ over the 32 bonds, J = k_B = 1, e = H/16.
Tc = 2/ln(1+√2) sets a scale from the infinite lattice. Each attempt selects
one bond uniformly. Equal spins give a self-loop. Otherwise exchange with
probability min(1, exp(−ΔH/T)). One sweep is 16 attempts including rejections.

### Symmetry and scope

Translations, square symmetries and spin reversal partition the states into
107 orbits. Equilibrium orbit weights are proportional to multiplicity times
exp(−H/T). All preparations here preserve uniformity within each orbit, so
half the L1 distance between orbit probabilities equals the full total
variation (TV) distance. Stochastic evolution contracts this norm weakly.
Tests check the destination counts of every member of every orbit.

All TV values, including the matched central case below 10⁻⁹ after 10,000
sweeps, refer to these symmetric ensembles. The [full-sector calculation](https://github.com/uwarring82/kawasaki-2d-timescales/blob/a408ecce8e15ad36e634ef2491d6332238ffdacf/logbook/2026-06-24-spectral-probe.md)
finds modes on a roughly 2,400-sweep scale. Preparing a state with overlap on
those modes can expose slower relaxation than this reduction captures.

A special feature of this lattice is that the periodic square C₄ × C₄ is the
hypercube Q₄. Label each coordinate in cyclic order 00, 01, 11, 10. Every
bond flips one bit of the combined four-bit label. Bit permutations and
bit flips give 384 site symmetries. Including global spin reversal would
reduce the fully invariant problem to 58 orbits. We retain the 107-orbit
kernel and check this extra symmetry in [test_geometry.py](test_geometry.py).

For the cube-invariant thermal protocols, the structure factor
S(k) = ⟨|Σⱼ sⱼ exp(i k·rⱼ)|²⟩/16 has four nonzero shells. For example,
S(π,0) = S(π/2,π/2). This equality need not hold for arbitrary weights on the
107 orbits. The sum rule Σₖ S(k) = 16 and the energy constraint leave two
independent combinations. At the 0.50 Tc match, S(π,π) changes by −4.73%
relative to final equilibrium and S(π/2,0) by only −0.017%. These are
relative changes, with different baseline intensities.

### Waiting and signed modes

Start at 10 J/k_B and choose a waiting bath below the final 0.60 Tc.
At the first bracket of the target energy, mix the distributions after n and
n+1 attempts with weights 1−f and f. For the central case n = 27,673 and
f ≈ 0.615384. Randomize the wait across the ensemble independently of each
trajectory's energy. Only the acceptance temperature changes at the switch.

[FinalModes](spectral.py) diagonalizes the real symmetric matrix
D P D⁻¹, where D = diag(√π). For orthonormal eigenvectors vᵢ with eigenvalues
λᵢ, define aᵢ = (q−π)D⁻¹vᵢ and cᵢ = aᵢ(vᵢᵀDe). The excess after m attempts is
Σᵢ cᵢ λᵢᵐ over nonstationary modes. Integer powers keep the sign of a small
negative eigenvalue. The decay time in sweeps is −1/(16 ln |λᵢ|).
This reduced spectrum is simple. Degenerate eigenvectors in a different
problem would require reporting their joint projection.

The match makes the signed coefficients sum to zero within numerical error.
[scan.csv](results/scan.csv) lists the two largest by magnitude, ordered by
decay time. Smaller terms matter near the broad maximum. In the central
case, the energy changes by less than 10⁻⁸ J per spin on either side of
attempt 144. About 83% of the maximum remains after 100 sweeps and 13%
after 1,000. The largest spread among peak-normalized traces is below 0.004
over the first 16,000 attempts. Their shapes are similar but distinguishable.

The first panel samples the full spectral sum through 160,000 attempts.
Direct propagation checks the central reconstruction over all 16,001 time
points through 1,000 sweeps. The scan reports the largest positive excursion
on that direct grid. The last column of the README uses
Δe_peak / [e_eq(T_final) − e_eq(T_wait)]. In [kawasaki.csv](results/kawasaki.csv),
the second-moment column is Δ⟨e²⟩. At matching it equals the variance
difference. Wall count is affine in energy and adds no independent constraint.

### Direct quenches

The [upstream spectral report](https://github.com/uwarring82/kawasaki-2d-timescales/blob/a408ecce8e15ad36e634ef2491d6332238ffdacf/results/m5_spectral_v1/spectral_report.json)
uses all 12,870 states. Our reduced calculation recovers its mode 8 at 0.60 Tc,
λ = 0.99986862236 per attempt, and absolute overlaps 1.85143043 and
1.46789437 for the 10 and 2.4 J/k_B starts. These overlaps describe
preparation alone. Energy coefficients also contain the observable projection.

The direct TV gap stays positive at each attempt through m = 16,000. For
later times, let λ be the slowest nonstationary eigenvalue in the reduced
kernel, v its normalized symmetric eigenvector and r the largest remaining
nonstationary eigenvalue magnitude divided by λ. Factor λᵐ out of both
distances. The triangle inequality and ‖xᵀD‖₁ ≤ ‖x‖₂ give

```math
\frac{\mathrm{TV}_{\rm hot}(m)-\mathrm{TV}_{\rm warm}(m)}{\lambda^m}
\ge C-B r^m.
```

Here C = (|a_hot|−|a_warm|) ‖vᵀD‖₁/2 for the slow mode, and B is half the
sum of the two Euclidean norms of the remaining nonstationary overlaps.
Numerically C ≈ 0.161882, r ≈ 0.997877 and B r¹⁶⁰⁰⁰ ≈ 6.29 × 10⁻¹³.
The bound stays positive as m grows. This is floating-point evidence for
this pair and observable. It gives no general ordering for unsampled initial
temperatures.

## Open qubit

[Implementation](qubit.py) uses a resonant X drive with Hamiltonian ℏΩX/2,
zero-temperature amplitude damping, ground state z = −1, and decay rate 1.
For x = 0, dy/dt = −y/2 − Ωz and dz/dt = Ωy − z − 1. The steady pair is
(2Ω, −1)/(1+2Ω²). Start at Ω = 2 steady state, turn off for ln(4/3)
lifetimes, then choose s = Ω = +1 or −1. Both targets have z = −1/3.
The switch leaves y₀ = 2/(3√3), z₀ = −1/3. Each phase has its own stationary
y = 2s/3. In the y,z plane the eigenvalues are −3/4 ± iω with ω = √15/4.

For the matched state the excited population relative to 1/3 is

```math
\Delta p_s(t)=\frac{s y_0-2/3}{2\omega} e^{-3t/4}\sin(\omega t).
```

The initial slopes are −0.14088 and −0.52578 per lifetime. Both fall because
s y₀ < 2/3. Holding z = −1/3 under drive s requires s y = 2/3 to balance
decay. The stationary y = 2Ω/(1+2Ω²) is not monotonic in Ω (4/9 at Ω = 2,
2/3 in magnitude at |Ω| = 1), so the more strongly driven preparation carries a smaller
coherence magnitude than either target, and it loses more while the drive is
off. The first minima occur at arctan(4ω/3)/ω ≈ 0.94164 lifetimes,
between samples of the 0.04 grid. The magnitude ratio is 2 + √3. This dip
has the opposite sign to the Kawasaki rise. A drive is a different control
parameter from temperature. [Prados and Trizac](https://arxiv.org/abs/1404.6162)
give another example of a reversed response in a driven steady state, with
a different microscopic mechanism.

The last column of [qubit.csv](results/qubit.csv) is half the forward minus
reversed population difference. It equals y₀ exp(−3t/4) sin(ωt)/(2ω) even
for a common z mismatch, since that term is phase-even. Tests also integrate
the affine equations with Runge–Kutta. The earlier paired dephasing step
made both initial states identical, forcing a zero difference by construction.

## Reproducibility and next experiments

The check compares headers, shapes and finite CSV values with fresh results
using relative tolerance 10⁻⁷ and absolute tolerance 10⁻¹². It checks the
README scan at displayed precision. CI also renders the PNG. Font and backend
differences can change its bytes. Relative to the original tables,
`scan.csv` replaces `peak_sweeps` with the normalized peak and mode columns.
`qubit.csv` replaces `paired_dephased_difference` with reversed-drive and
phase-difference columns.

1. Vary preparation direction with a second thermal step or an independently
   chosen initial ensemble. Match energy and S(π,π), then predict the remaining
   free combination, e.g. S(π,π/2). Compare absolute contrast with measurement
   noise before choosing a readout. Nearby waiting temperatures alone provide
   a weak test of shape prediction.
2. The next even square, 6×6, has 9,075,135,300 half-filled states. Use
   independent Monte Carlo ensembles or a validated sparse reduction and
   revisit the symmetry assumptions.
3. For an ion implementation, vary the off time and test the phase difference
   with finite pulse switching, preparation errors and counting noise.
