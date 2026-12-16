"""Finite 4x4 Kawasaki protocol. Row distributions, one attempted bond per step."""
from itertools import combinations
from functools import lru_cache

import numpy as np

TC = 2 / np.log1p(np.sqrt(2))
FINAL = 0.6 * TC
HOT = 10.0
WARM = 2.4
COLD = 0.5 * TC


@lru_cache(None)
def configurations():
    """Half-filled bit labels and their spin configurations in the same order."""
    bits = 1 << np.arange(16)
    labels = bits[np.array(list(combinations(range(16), 8)))].sum(axis=1)
    spins = 2 * ((labels[:, None] & bits) > 0).astype(int) - 1
    return labels, spins


@lru_cache(None)
def lattice():
    bits = 1 << np.arange(16)
    labels, spins = configurations()
    grid = np.arange(16).reshape(4, 4)
    # Minimum bit label under translations, square symmetries and global reversal.
    key = labels.copy()
    for base in (grid, grid.T):
        for k in range(4):
            for i, j in np.ndindex(4, 4):
                order = np.roll(np.rot90(base, k), (i, j), (0, 1)).ravel()
                code = (spins[:, order] > 0) @ bits
                key = np.minimum(key, np.minimum(code, 65535 - code))
    _, reps, group, counts = np.unique(key, return_index=True, return_inverse=True,
                                       return_counts=True)
    bonds = [(a, b) for axis in (0, 1) for a, b in
             zip(grid.ravel(), np.roll(grid, -1, axis).ravel())]
    energy = -sum(spins[:, a] * spins[:, b] for a, b in bonds)
    # Mean energy change cannot in general be inferred from energy alone.
    lookup = np.full(65536, -1)
    lookup[labels] = group
    dest = np.array([lookup[labels ^ ((bits[a] | bits[b]) *
                        (spins[:, a] != spins[:, b]))] for a, b in bonds]).T
    assert dest.min() >= 0
    return energy, reps, group, counts, dest


def equilibrium(temp):
    energy, reps, _, counts, _ = lattice()
    weights = counts * np.exp(-(energy[reps] - energy.min()) / temp)
    return weights / weights.sum()


def step(temp):
    energy, reps, _, _, dest = lattice()
    e = energy[reps]
    target = dest[reps]
    accept = np.exp(-np.maximum(e[target] - e[:, None], 0) / temp)
    p = np.zeros((len(e), len(e)))
    np.add.at(p, (np.arange(len(e))[:, None], target), accept / 32)
    p[np.diag_indices(len(e))] += 1 - accept.mean(axis=1)
    return p


def match(cold=COLD, hot=HOT, final=FINAL):
    """Randomize between adjacent attempt counts at the first energy crossing."""
    if not 0 < cold < final < hot:
        raise ValueError("Require 0 < cold < final < hot")
    energy, reps, *_ = lattice()
    e = energy[reps]
    target = equilibrium(final) @ e
    q, p = equilibrium(hot), step(cold)
    for n in range(1_000_000):
        r = q @ p
        if r @ e <= target:
            fraction = (q @ e - target) / ((q - r) @ e)
            return n, fraction, q + fraction * (r - q)
        q = r
    raise RuntimeError("No crossing within the waiting budget")


def traces(cold=COLD, attempts=16000):
    n, fraction, q = match(cold)
    return n, fraction, evolve(q, attempts)


def evolve(q, attempts=16000):
    """Propagate the matched distribution and both direct-quench references."""
    energy, reps, *_ = lattice()
    e = energy[reps] / 16
    pi, p = equilibrium(FINAL), step(FINAL)
    delta = np.stack([q, equilibrium(HOT), equilibrium(WARM)]) - pi
    out = np.empty((attempts + 1, 6))
    for k in range(attempts + 1):
        out[k] = [k / 16, delta[0] @ e, delta[0] @ (e**2),
                  *(.5 * np.abs(delta).sum(axis=1))]
        delta = delta @ p
    return out


if __name__ == "__main__":
    for ratio in (.4, .45, .5, .55):
        n, f, data = traces(ratio * TC)
        peak = np.argmax(abs(data[:, 1]))
        print(ratio, n, f, data[0], data[peak], data[-1],
              np.min(data[:, 4]-data[:, 5]))
