# Does chocolate remember?

**What the surface reveals about the past, and what only a time trace can tell us**

[Deutsch](de.md) · [Facilitator guide](README.md) · Upper secondary and open days · 15 minutes

## 1. Which piece took the detour?

Both pieces come from the same melt and are now equally warm. One cooled directly. The other was cooled, gently reheated and cooled again. Chocolatiers use this detour to influence how cocoa butter crystallizes.

Look at the reflected white stripe. Where is the edge sharper? Which piece took the detour? Vote **left**, **right** or **unsure** before learning the answer. Swap the pieces. Does your clue move with them?

| Pair | Sharper edge | My prediction | Actual detour |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |

**A week later.** Compare an older, directly cooled piece with its first photograph, if available. Has a pale coating called bloom appeared? What has stayed the same? A change of appearance shows no rise and return on its own.

## 2. What decides when to warm up?

![Two schematic paths. Chocolate cools from a melt, warms to working temperature and then sets. The simulation cools, waits, then switches to a constant intermediate temperature.](paths-en.svg)

Both paths go from hot to cooler and back up partway. In tempering we follow a recipe. We never check whether the shine already equals some final value.

In the simulation, neighbours on a grid of 16 tiny magnets can swap places. We cool many copies of this grid. **We wait until their average energy equals the equilibrium energy at the target temperature.** Only then do we switch to that temperature and hold it steady.

Sketch the difference from the target energy. It starts at zero. **Will it stay there, rise or fall?**

<details>
<summary>Open the simulated energy curve after voting</summary>

![Simulated energy starts at its target, rises quickly to a broad maximum and slowly returns.](energy-en.svg)

The mean energy moves away while the distribution of magnetic arrangements gets closer to equilibrium. The energy then returns. This is the **Kovacs hump**.

Two large contributions nearly cancel at the switch. One fades in about **1.4 sweeps**, uncovering the other, which fades in about **476 sweeps**. Each time is how long that contribution takes to shrink to about 37% of its initial size. A sweep is 16 attempted swaps. J is the energy scale for a pair of neighbours. Each labelled tick marks ten times the preceding time. The zero-time match lies outside this log scale.

[Inspect the simulated samples](../../results/kawasaki.csv) · [How the model works](../../METHODS.md)

</details>

## 3. What did the chocolate show?

Explain it in your own words. What would you have to measure next to test for a hump in chocolate?

[Read the story behind the activity](https://uwarring82.github.io/kovacs-memory/essay.html)
