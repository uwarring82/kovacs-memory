"""Run from the repository root. CSV files sample the attempt-resolved calculation."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from kovacs import TC, traces
from qubit import switch, steady, population

out = Path('results')
out.mkdir(exist_ok=True)
fig, axes = plt.subplots(1, 3, figsize=(13, 4), layout='constrained')
blue, orange = '#11647d', '#b94d25'
summary = []
for r, color in zip([.4, .45, .5, .55], ['#284055', '#20897b', orange, '#967ab3']):
    n, f, d = traces(r * TC)
    peak = np.argmax(abs(d[:, 1]))
    summary.append([r, n, f, d[0, 3], d[peak, 0], d[peak, 1]])
    axes[0].plot(d[:1601, 0], 1000*d[:1601, 1], label=f'{r:g}', color=color)
    if r == .5:
        sample = np.unique(np.r_[0:161:4, 160:16001:160])
        np.savetxt(out/'kawasaki.csv', d[sample], delimiter=',', fmt='%.10g',
                   header='sweeps,delta_e,delta_e_squared_moment,tv_matched,tv_hot,tv_warm', comments='')
        for i, label, c in [(4,'Start at 10',blue), (5,'Start at 2.4',orange)]:
            axes[1].plot(d[:, 0], d[:, i], label=label, color=c)
np.savetxt(out/'scan.csv', summary, delimiter=',', fmt='%.10g',
           header='Twait_over_Tc,n_attempts,prob_extra_attempt,tv_at_switch,peak_sweeps,peak_delta_e', comments='')
wait, q = switch()
t = np.linspace(0, 8, 201)
reference = steady(1)
dephase = np.array([0, 1])
a = population(t, q)
b = population(t, dephase*q) - population(t, dephase*reference)
np.savetxt(out/'qubit.csv', np.c_[t, a, b], delimiter=',', fmt='%.10g',
           header='Gamma_t,delta_excited_population,paired_dephased_difference', comments='')
axes[2].plot(t, a, color=blue, label='Prepared − stationary')
axes[2].plot(t, b, '--', color=orange, label='Both dephased')
for ax, title, xlabel, ylabel in zip(axes,
        ['Matched energy', 'Direct quenches', 'Driven qubit'],
        ['Sweeps after switch', 'Sweeps after quench', 'Time × decay rate'],
        ['Energy excess per spin (10⁻³ J)', 'Total variation distance', 'Population difference']):
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
    ax.spines[['right','top']].set_visible(False)
    ax.grid(axis='y', alpha=.2)
    ax.legend(frameon=False, fontsize=9, title='Waiting T / Tc' if ax is axes[0] else None)
fig.savefig(out/'comparison.png', dpi=155)
print(wait, q, t[a.argmin()], a.min(), abs(b).max())
