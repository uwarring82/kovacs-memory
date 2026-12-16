"""Generate the figure and numerical tables, or verify them without writing."""
import argparse
from pathlib import Path

import numpy as np

from kovacs import TC, equilibrium, evolve, match
from qubit import population, switch
from spectral import FinalModes

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
RATIOS = (0.4, 0.45, 0.5, 0.55)
HEADERS = {
    "scan.csv": ("Twait_over_Tc,n_attempts,prob_extra_attempt,tv_at_switch,"
                 "peak_delta_e,peak_over_eq_step,slow_tau_sweeps,slow_amplitude,"
                 "fast_tau_sweeps,fast_amplitude"),
    "kawasaki.csv": "sweeps,delta_e,delta_e_squared_moment,tv_matched,tv_hot,tv_warm",
    "qubit.csv": "Gamma_t,delta_excited_population,delta_reversed,phase_half_difference",
}


def calculate():
    modes = FinalModes()
    scan, curves = [], []
    # The log plot samples only physical, integer attempt counts.
    grid = np.unique(np.geomspace(1, 160000, 550).round().astype(int))
    for ratio in RATIOS:
        cold = ratio * TC
        n, f, q = match(cold)
        data = evolve(q)
        peak = np.max(data[:, 1])
        eq_step = (modes.pi - equilibrium(cold)) @ modes.energy
        coeff = modes.coefficients(q)
        i, j = np.argsort(-abs(coeff))[:2]
        slow, fast = sorted((i, j), key=lambda k: -modes.tau[k])
        scan.append([ratio, n, f, data[0, 3], peak, peak / eq_step,
                     modes.tau[slow], coeff[slow], modes.tau[fast], coeff[fast]])
        curves.append(modes.excess(coeff, grid))
        if ratio == 0.5:
            central = data

    sample = np.unique(np.r_[0:161:4, 160:16001:160])
    _, q = switch()
    t = np.linspace(0, 8, 201)
    forward, reverse = (population(t, q, drive) for drive in (1, -1))
    tables = {"scan.csv": np.array(scan), "kawasaki.csv": central[sample],
              "qubit.csv": np.c_[t, forward, reverse, (forward - reverse) / 2]}
    return tables, (grid / 16, curves, central)


def readme_rows(scan):
    for ratio, n, f, _, peak, fraction, *_ in scan:
        yield f"| {ratio:.2f} | {(n+f)/16:.2f} | {peak:.6f} | {100*fraction:.2f}% |"


def verify(tables, directory=RESULTS):
    """Reject missing files, changed schemas, nonfinite values and numerical drift."""
    for name, values in tables.items():
        path = directory / name
        with path.open(encoding="utf-8") as file:
            if file.readline().strip() != HEADERS[name]:
                raise ValueError(f"{name} column mismatch")
            saved = np.loadtxt(file, delimiter=",", ndmin=2)
        if saved.shape != values.shape or not np.isfinite(saved).all():
            raise ValueError(f"{name} invalid shape or nonfinite data")
        np.testing.assert_allclose(saved, values, rtol=1e-7, atol=1e-12,
                                   equal_nan=False, err_msg=name)
    lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
    header, = [i for i, line in enumerate(lines) if line.startswith("| Waiting T / Tc |")]
    stop = lines.index("", header)
    expected = list(readme_rows(tables["scan.csv"]))
    if lines[header+2:stop] != expected:
        raise ValueError("README.md scan table differs from regenerated rows:\n" + "\n".join(expected))


def plot(path, qubit, sweeps, curves, direct):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    blue, orange = "#13617b", "#bb4b22"
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.65), layout="constrained")
    colors = ["#253962", "#008577", orange, "#8969a6"]
    for r, curve, color in zip(RATIOS, curves, colors):
        axes[0].semilogx(sweeps, 1000 * curve, color=color, label=f"{r:.2f} $T_c$")
    axes[0].set_xlim(1/16, 1e4)
    for i, label, c in [(4, "10", blue), (5, "2.4", orange)]:
        axes[1].plot(direct[:, 0], direct[:, i], label=f"$T_i = {label} J/k_B$", color=c)
    axes[1].set_xlim(0, 1000)
    axes[2].axhline(0, color="0.5", lw=0.8)
    for i, label, c in [(1, "Forward (+1)", blue), (2, "Reversed (−1)", orange)]:
        axes[2].plot(qubit[:, 0], 100 * qubit[:, i], label=label, color=c)
    axes[2].set_xlim(0, 8)
    titles = ["Matched energy", "Direct quenches", "Final drive phase"]
    xlabels = ["Sweeps after switch (log scale)", "Sweeps after quench", "Time × decay rate"]
    ylabels = ["Energy excess per spin (10⁻³ J)", "Total variation distance",
               "Excited population change (pp)"]
    for ax, title, xlabel, ylabel in zip(axes, titles, xlabels, ylabels):
        ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
        ax.spines[["right", "top"]].set_visible(False)
        ax.grid(axis="y", alpha=0.2)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2,
                  frameon=False, fontsize=9, title="Waiting temperature" if ax is axes[0] else None)
    fig.savefig(path, dpi=155)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare CSVs and README without writes")
    args = parser.parse_args()
    tables, plot_args = calculate()
    if args.check:
        verify(tables)
        print("Verified three CSVs and README scan rows.")
        return
    RESULTS.mkdir(exist_ok=True)
    for name, values in tables.items():
        formats = ["%.10g"] * values.shape[1]
        if name == "scan.csv":
            formats[2] = "%.8g"
        np.savetxt(RESULTS / name, values, delimiter=",", fmt=formats,
                   header=HEADERS[name], comments="")
    plot(RESULTS / "comparison.png", tables["qubit.csv"], *plot_args)
    print(*readme_rows(tables["scan.csv"]), sep="\n")


if __name__ == "__main__":
    main()
