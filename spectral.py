"""Detailed-balance decomposition for the fixed 4×4 final bath."""
import numpy as np

from kovacs import FINAL, HOT, WARM, equilibrium, lattice, step


class FinalModes:
    """One row per preparation, one column per nonstationary mode."""

    def __init__(self):
        self.pi = equilibrium(FINAL)
        root = np.sqrt(self.pi)
        symmetric = root[:, None] * step(FINAL) / root
        values, vectors = np.linalg.eigh((symmetric + symmetric.T) / 2)
        # Sorted by algebraic eigenvalue. In this sector the spectrum is simple.
        # Degenerate modes would need to be reported as a combined projection.
        if np.min(np.diff(values)) < 1e-10 or abs(values[-1] - 1) > 1e-12:
            raise ValueError("Expected a simple spectrum and one stationary mode")
        self.values = values[:-1]
        self.right = vectors[:, :-1] / root[:, None]
        self.left = vectors[:, :-1].T * root
        self.tau = -1 / (16 * np.log(abs(self.values)))
        energy, reps, *_ = lattice()
        self.energy = energy[reps] / 16

    def overlaps(self, q):
        return (q - self.pi) @ self.right

    def coefficients(self, q):
        """Energy per spin. Signs are invariant under eigenvector sign flips."""
        return self.overlaps(q) * (self.left @ self.energy)

    def excess(self, coefficients, attempts):
        """Integer powers preserve the sign of the small negative eigenvalue."""
        n = np.asarray(attempts)
        if not np.issubdtype(n.dtype, np.integer) or (n < 0).any():
            raise ValueError("Use nonnegative integer attempt counts")
        return (self.values ** n[..., None]) @ coefficients

    def direct_tail(self, n):
        """Return C, B*r**n, r for the lower bound (TV_hot - TV_warm)/lambda**n.

        Compare C with B*r**n. See METHODS.md for the norm inequality.
        """
        a = self.overlaps(np.stack([equilibrium(HOT), equilibrium(WARM)]))
        order = np.argsort(-abs(self.values))
        slow, rest = order[0], order[1:]
        gap = abs(a[0, slow]) - abs(a[1, slow])
        lead = gap * np.linalg.norm(self.left[slow], 1) / 2
        bound = np.linalg.norm(a[:, rest], axis=1).sum() / 2
        ratio = max(abs(self.values[rest])) / abs(self.values[slow])
        return lead, bound * ratio**n, ratio
