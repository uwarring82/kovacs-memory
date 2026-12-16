# Kovacs memory and hidden relaxation modes

**[Open the interactive activity](https://uwarring82.github.io/kovacs-memory/) ·
[Auf Deutsch](https://uwarring82.github.io/kovacs-memory/?lang=de)**

Try the 15-minute chocolate pilot, then predict the energy trace before
revealing it. Choose the [English card](outreach/chocolate/en.md) or
[deutsche Mitmachkarte](outreach/chocolate/de.md). Facilitator guides include
blank records in [English](outreach/chocolate/README.md) and
[German](outreach/chocolate/leitfaden.md).

For the story behind the activity, read the essay *What the present leaves out*
([English](https://uwarring82.github.io/kovacs-memory/essay.html) ·
[Deutsch](https://uwarring82.github.io/kovacs-memory/essay.html?lang=de)).

**When does a correct measurement conceal an incomplete preparation?** Two small
calculations compare what a single observable says with what the rest of the
state predicts. These are exploratory model results. No experimental data or
claims of priority are implied.

![Kawasaki energy rises then returns, the hotter direct quench stays farther from equilibrium, and reversing the qubit drive deepens the population dip](results/comparison.png)

## A finite Kawasaki benchmark

On a periodic 4×4 square at zero magnetization, cool from **10 J/k_B (4.41 Tc)**
to **0.50 Tc**. Wait until the ensemble mean energy matches equilibrium at
**0.60 Tc**, then switch to that bath. The mean energy per spin starts at
−0.87609681 J while the distribution is still **0.017737** away from equilibrium
in total variation. This distance cannot increase under the final Markov kernel.
Yet the energy rises by **0.00350745 J per spin** before returning.

Two contributions dominate. The negative one (−0.002998 J per spin) decays
in **1.39 sweeps**, exposing a positive one (+0.003607 J per spin) that decays
in **475.70 sweeps**. The broad maximum near nine sweeps reflects their
competition with several smaller contributions. The log plot starts after
one attempt and follows the return through 10,000 sweeps.

| Waiting T / Tc | Mean wait (sweeps) | Peak per spin / J | Peak / equilibrium energy step |
|---:|---:|---:|---:|
| 0.40 | 3586.33 | 0.005995 | 5.14% |
| 0.45 | 2317.93 | 0.004898 | 4.69% |
| 0.50 | 1729.60 | 0.003507 | 4.29% |
| 0.55 | 1529.04 | 0.001857 | 3.97% |

The last column divides by the equilibrium energy increase from the waiting
bath to the final bath. The four curves nearly coincide after peak normalization.

## Direct quenches and the Mpemba comparison

The middle panel revisits the [upstream 4×4 spectral benchmark](https://github.com/uwarring82/kawasaki-2d-timescales/blob/a408ecce8e15ad36e634ef2491d6332238ffdacf/results/m5_spectral_v1/spectral_report.json).
Here we add the energy-matched preparation on that same kernel. Direct starts
at **10 and 2.4 J/k_B** (4.41 and 1.06 Tc) have slow-mode overlap magnitudes
1.85143 and 1.46789. The hotter start stays farther from equilibrium in total
variation through 1,000 sweeps. A [spectral bound](METHODS.md#direct-quenches)
supports the same ordering thereafter for this pair.

These results apply to the symmetric ensembles studied here. This small torus
also has the symmetries of a four-dimensional cube. Broken symmetries, other
observables and larger lattices can change which modes matter.

## What changes when the drive phase flips?

A driven, damped qubit reaches the target excited population of 1/3 during
a drive-off interval. Turn the drive back on with either phase, starting from
the same prepared state. Both populations initially **fall**, opposite to the
Kawasaki rise: the stronger preparation drive leaves too little coherence to
balance decay, and for the reversed drive it has the wrong sign. The first
deficits are **5.68** and **21.19 percentage points**, respectively, at
0.942 lifetimes. Reversing the drive increases the depth by a factor of 2 + √3.

The Kawasaki rise requires cancellation among real modes. In the qubit a
single damped oscillation converts transverse coherence into population.
The half-difference of the two phase traces isolates the initial transverse
component in this model, even with a common population error. This connects
to the branch-conditioned readout in [From Hahn to Twirling](https://github.com/uwarring82/from-hahn-to-twirling-in-60-seconds/tree/80ad399fcbcb635cd6c1c0fcd80455345f647fb3).
The dip alone cannot establish nonclassicality or environmental memory.

## Reproduce

From the repository root with Python 3.12 or 3.13, run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
python -m unittest -v
python reproduce.py --check
```

The check compares new calculations with all three committed CSVs and the
scan table above without writing files. To regenerate the CSVs and figure,
run `python reproduce.py`. CI checks the saved values before regeneration.

[Methods and research questions](METHODS.md) · [Waiting scan](results/scan.csv) ·
[Classical traces](results/kawasaki.csv) · [Qubit traces](results/qubit.csv)

## Maintain the interactive activity

Pages serves `docs/` from main. Run `python site_data.py` after regenerating
the numerical tables and `python outreach/chocolate/figures.py` to redraw the
cards. Both accept `--check`. The site samples the full spectral sum at
integer attempts, in units of 10⁻³ J per spin, and converts both qubit CSV
traces to percentage points. Predictions remain in the browser.

## Citation and reuse

Cite Ulrich Warring, *Kovacs memory and hidden relaxation modes*, University of
Freiburg, with the [repository URL](https://github.com/uwarring82/kovacs-memory)
and commit used. See [CITATION.cff](CITATION.cff). Code and technical
documentation use [MIT](LICENSE). Original data, figures and outreach
materials use [CC BY 4.0](LICENSE-DATA).
