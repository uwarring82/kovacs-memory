# Kovacs Memory handoff · 16 December 2026

**Next checkpoint**

Run the 15-minute chocolate activity with a second facilitator and check whether visitors can explain which system showed a Kovacs hump. No physical pilot or cocoa-butter measurements have been reported. The [English](https://uwarring82.github.io/kovacs-memory/) and [German](https://uwarring82.github.io/kovacs-memory/?lang=de) activities are live.

## What is on main

The baseline before this note is [31428af](https://github.com/uwarring82/kovacs-memory/commit/31428af6c886eb8d7b81e9cd3e9f34e8658fbc77), tree `450809efc611bbece97de557ff41b17ac4998cd4`. Check current main and open discussions before editing.

- [PR #8](https://github.com/uwarring82/kovacs-memory/pull/8) addressed issues #1–#6. The [post-merge review](https://github.com/uwarring82/kovacs-memory/pull/8#issuecomment-7762515185) confirmed the fixes.
- [PR #7](https://github.com/uwarring82/kovacs-memory/pull/7) incorporated the [pilot review](https://github.com/uwarring82/kovacs-memory/pull/7#issuecomment-7762335927). [PR #9](https://github.com/uwarring82/kovacs-memory/pull/9) added the interactive site. [Numerical CI](https://github.com/uwarring82/kovacs-memory/actions/runs/49742579237) and [Pages deployment](https://github.com/uwarring82/kovacs-memory/actions/runs/49742704118) passed at the baseline.
- [Issue #10](https://github.com/uwarring82/kovacs-memory/issues/10) is the open follow-up list. No PR was open at handoff.

## Run the pilot

| Language | Show visitors | Prepare and record |
| --- | --- | --- |
| English | [Visitor card](outreach/chocolate/en.md) | [Guide and blank log](outreach/chocolate/README.md) |
| Deutsch | [Mitmachkarte](outreach/chocolate/de.md) | [Leitfaden und Protokoll](outreach/chocolate/leitfaden.md) |

1. Prepare three coded pairs from one melt. If showing ageing, start a week earlier and photograph the same piece twice under fixed conditions. Note mould-release marks and any absence of visible change.
2. Collect left, right and unsure votes. Trace both temperature paths, then ask for an energy prediction before revealing the spin curve. The browser does not save votes. For younger groups, use only the chocolate comparison and exit question.
3. **Before explaining**, ask “What did the chocolate do? What can we tell from that?” Record the first answers anonymously in a copy of the log. Note whether anyone attributes the hump to chocolate and what needed prompting.

Use that record to revise the cards. Revisit a separate chocolate repository if a teaching kit, sensor workflow or simulator needs independent maintenance. Keep the numerical reference here.

## Preserve the distinction

Chocolate may reveal preparation history at equal temperature. Only the simulated spin energy starts matched to equilibrium, departs and returns in this activity. A separate cocoa-butter experiment would need a stable reference, a predeclared initial match, repeatable excursions and returns, scans of waiting time and temperature, and controls for melting and recrystallization, thermal lag, heat release and drift.

In the symmetric 4×4 calculation, 1.39 and 475.70 sweeps describe two dominant energy contributions. Neither has a unique spatial scale. Nine sweeps locates a broad maximum. The direct-quench ordering is supported for the tested pair. The driven qubit starts at matched population and dips as coherence converts into population. It does not establish environmental memory. See [METHODS.md](METHODS.md).

## First development task

Start with regression tests for [#10](https://github.com/uwarring82/kovacs-memory/issues/10). Recalculation at the baseline gave these targets. Use numerical tolerances.

| Quantity | Expected value |
| --- | ---: |
| Fraction of peak remaining at 100 and 1,000 sweeps, waiting at 0.50 Tc | 0.83344911 and 0.12566502 |
| Maximum spread of the four peak-normalized traces | 0.00393777 at attempt 11 |
| Forward and reversed initial excited-population slopes per lifetime | −0.14088324 and −0.52578342 |
| Direct-quench tail remainder at 16,000 attempts | 6.28619 × 10⁻¹³ |

Then clarify the opposite qubit response in both languages and align the guide wording and German labels. Keep the optional all-temperature argument separate. A sampled sign check alone cannot prove it. Use `Refs #10` in a partial PR and leave the issue open for independent review.

## Verify before regenerating

From the repository root with Python 3.12 or 3.13 and Node available, run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1
python -m unittest -v
python reproduce.py --check
python outreach/chocolate/figures.py --check
python site_data.py --check
node --check docs/explore.js
```

The baseline has 11 tests. For intentional model changes, regenerate the three Python outputs in the order above without `--check`, inspect the diff and rerun checks. Pages serves [docs/](docs/) from main. After deployment, test both languages on narrow and wide screens, including reveal, all four waiting temperatures, both qubit phases and reset. CI does not exercise those interactions.
