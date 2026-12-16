# Does chocolate remember?

[Deutsch](de.md) · [Facilitator guide](README.md)

## 1. Which piece took the detour?

Both pieces come from the same chocolate and are now at the same temperature. One cooled directly. The other was cooled, gently reheated and cooled again. Chocolatiers use this detour to control how cocoa butter crystallizes.

Look at the reflection of the white stripe. Where is its edge sharper? Which piece do you think took the detour? You can vote **left**, **right** or **unsure**.

| Pair | Sharper edge | My prediction | Actual preparation after the reveal |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |

If the pieces swap places, does your clue move with them?

## 2. Can a correct reading fool us?

Now imagine a grid of 16 tiny magnets. Neighbours can swap places. We cool many copies of this grid below the final temperature. We wait until the **average energy across the copies** matches the equilibrium value at the final temperature. We switch to that temperature and hold it steady.

Sketch the energy difference from its expected value. It starts at zero. **Will it stay there, rise or fall?**

<details>
<summary>Reveal the simulation after you predict</summary>

| Time in sweeps | Energy difference per magnet in units of J | Distance from equilibrium |
| ---: | ---: | ---: |
| 0 | ≈ 0 | 0.01774 |
| 9 | +0.003507 | 0.00664 |
| 1,000 | +0.000441 | 0.00083 |

One sweep means 16 attempted swaps. J is the interaction energy scale for two neighbours. The last column compares the probabilities of all arrangements with their equilibrium probabilities. Zero means they agree.

The average energy moves **away** from its target while the distribution gets **closer**. The energy then heads back. Physicists call this excursion a **Kovacs hump**.

[Inspect the simulation data](../../results/kawasaki.csv) · [See the curves](../../results/comparison.png)

</details>

## 3. What would convince you?

A difference in shine is a clue about the past. What would you need to watch **over time** before you could claim a similar hump in chocolate?
