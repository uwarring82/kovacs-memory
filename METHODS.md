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

Translations, square symmetries and spin reversal partition the states into
107 orbits. Each equilibrium orbit has weight proportional to its multiplicity
times exp(−H/T). All preparations and updates preserve uniformity within each
orbit, so half the L1 distance between orbit probabilities equals the full
total variation distance. Tests compare destination multiplicities across
every member of every orbit. This reduction would discard some asymmetric
preparations and modes. The calculation propagates probabilities directly.

At the first bracket of the target energy, mix the distributions after n and
n+1 attempts with weights 1−f and f. For the central case n = 27,673 and
f ≈ 0.615384. This is a randomized waiting time across the ensemble. No
trajectory is stopped based on its individual energy. The Hamiltonian stays
fixed. Only the acceptance temperature changes. We locate the largest absolute
excursion across attempts 0 through 16,000. All four sampled peaks occur at
attempt 144. The first panel shows only the first 100 sweeps. The central
case has residual total variation below 10⁻⁹ after 10,000 sweeps.

In kawasaki.csv the second-moment column is Δ⟨e²⟩. At matching it equals the
variance difference. Energy and nearest-neighbour wall count are affine
functions of one another here, so matching both adds no independent constraint.

## Open qubit

[Implementation](qubit.py) uses a resonant X drive with Hamiltonian ℏΩX/2,
zero-temperature amplitude damping, ground state z = −1, and decay rate 1.
For x = 0, dy/dt = −y/2 − Ωz and dz/dt = Ωy − z − 1.
The steady pair is (2Ω, −1)/(1+2Ω²). Start at Ω = 2 steady state, set Ω = 0
for ln(4/3) lifetimes, then set Ω = 1. The switch leaves z = −1/3 and
y = 2/(3√3), compared with stationary y = 2/3. The final eigenvalues are
−3/4 ± i√15/4. The blue curve on the right is Δz/2. Tests compare the
analytic expression with independent Runge–Kutta evolution.

The dashed curve subtracts two trajectories after applying the same Z-basis
dephasing to each. Both then start at (0, −1/3). Dephasing the stationary
reference alone would perturb it. This driven steady-state analogue of Kovacs
is a minimal example of a hidden variable, with no assertion about a specific ion.

## Next experiments

1. Resolve the energy hump into signed contributions of the final kernel.
   Group degenerate eigenspaces. Compare the direct quenches on those same
   projections and check the origin of the common sampled peak time.
2. Match energy and a low-wavevector structure factor simultaneously, then
   predict an independent observable. Validate on withheld waiting temperatures
   before extending to large lattices with independent Monte Carlo ensembles.
3. For an ion implementation, reverse the phase of the final drive and measure
   the initial slope with paired references. Include preparation errors, finite
   switching time and counting statistics before inferring a coherence signal.
