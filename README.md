# Kovacs memory and hidden relaxation modes

**Outreach pilot · [Does chocolate remember?](outreach/chocolate/README.md)**
Try a 15-minute blind comparison, then predict the energy trace below.
Visitor cards are available in [English](outreach/chocolate/en.md) and
[Deutsch](outreach/chocolate/de.md).

**When does a correct measurement conceal an incomplete preparation?** Two small
calculations compare what a single observable says with what the rest of the
state predicts. These are exploratory model results. No experimental data or
claims of priority are implied.

![Energy after matching, total variation after direct cooling, and a driven qubit with a dephased control](results/comparison.png)

## A finite Kawasaki benchmark

We revisit the model and direct-quench pair from
[kawasaki-2d-timescales v1.0.1](https://github.com/uwarring82/kawasaki-2d-timescales/tree/a408ecce8e15ad36e634ef2491d6332238ffdacf).
That project reported no supported inversion for its main coarsening comparison.
Here we ask whether the same local update rule can nevertheless reveal memory.

On a periodic 4×4 square at zero magnetization, cool from 10 to 0.5 Tc,
wait until the ensemble energy matches equilibrium at 0.6 Tc, then switch to
0.6 Tc. The mean energy per spin starts at −0.87609681 J within rounding.
The total variation distance from equilibrium is still **0.017737**. After
**9 sweeps** the energy overshoots by **0.00350745 J per spin**, even as that
distance decreases. The energy second moment was already displaced at the switch.

| Waiting temperature / Tc | Mean waiting time (sweeps) | Peak excess per spin / J |
|---:|---:|---:|
| 0.40 | 3586.33 | 0.005995 |
| 0.45 | 2317.93 | 0.004898 |
| 0.50 | 1729.60 | 0.003507 |
| 0.55 | 1529.04 | 0.001857 |

For direct quenches from 10 and 2.4 to that same final bath, the hotter start
remains farther away in total variation at every attempted update through
1,000 sweeps. This finite window and metric do not exclude crossings in other
observables or establish thermodynamic-limit behaviour.

## A coherence control

A driven, damped qubit reaches the target excited population of 1/3 during
a drive-off interval. Restoring the final drive reveals a **5.68 percentage
point** population deficit near one lifetime. Dephasing both the prepared
and reference states before this last stage removes their difference.
This identifies the contribution of the transverse component in this model.
It does not certify nonclassicality or environmental memory.

The comparison draws on [From Hahn to Twirling](https://github.com/uwarring82/from-hahn-to-twirling-in-60-seconds/tree/80ad399fcbcb635cd6c1c0fcd80455345f647fb3).
That work compares pooled and branch-conditioned signals. Here the missing
information is in a Bloch component. The drive converts it into population.
The two protocols have distinct mechanisms.

## Reproduce

From the repository root with Python 3.12, run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
python -m unittest -v
python reproduce.py
```

[Methods and research questions](METHODS.md) · [Waiting scan](results/scan.csv) ·
[Classical traces](results/kawasaki.csv) · [Qubit traces](results/qubit.csv)

The calculation is deterministic. Compare floating-point results with tolerance.
The CSV time series are subsampled for readability. Tests use the full time grid.
