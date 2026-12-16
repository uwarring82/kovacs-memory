"""Special geometry of the periodic 4×4 benchmark."""
from itertools import permutations
import unittest

import numpy as np

from kovacs import configurations, equilibrium, lattice, match, FINAL, HOT


class GeometryTests(unittest.TestCase):
    def test_cube_edges_and_orbits(self):
        gray = np.array([0, 1, 3, 2])
        code = (4 * gray[:, None] + gray).ravel()
        grid = np.arange(16).reshape(4, 4)
        edges = [(i, j) for axis in (0, 1) for i, j in
                 zip(grid.ravel(), np.roll(grid, 1, axis).ravel())]
        cube = np.isin(code[:, None] ^ code, [1, 2, 4, 8])
        self.assertEqual(cube.sum(), 64)
        self.assertTrue(all(cube[i, j] for i, j in edges))
        energy, reps, *_ = lattice()
        _, spins = configurations()
        np.testing.assert_array_equal(energy, -((spins @ cube) * spins).sum(1) // 2)

        # Merge the existing orbit representatives under all cube symmetries.
        key = np.full(len(reps), 65535)
        occupied = spins[reps] > 0
        for perm in permutations(range(4)):
            image = ((code[:, None] >> perm) & 1) @ (1 << np.arange(4))
            for mask in range(16):
                label = occupied @ (1 << (image ^ mask))
                key = np.minimum(key, np.minimum(label, 65535 - label))
        self.assertEqual(len(np.unique(key)), 58)

    def test_structure_factors(self):
        _, spins = configurations()
        _, _, group, counts, _ = lattice()
        power = abs(np.fft.fft2(spins.reshape(-1, 4, 4)))**2 / 16
        # Average over every microstate. One representative per orbit can bias S(k).
        for q, expected in [(equilibrium(FINAL), [3.642178, .157591, .105079, .065423]),
                            (match()[2], [3.641546, .157918, .105994, .062330]),
                            (equilibrium(HOT), [1.349499, 1.059957, .874430, .744543])]:
            sk = np.tensordot((q / counts)[group], power, axes=1)
            self.assertAlmostEqual(sk.sum(), 16, places=9)
            self.assertAlmostEqual(sk[2, 0], sk[1, 1], places=11)
            shells = sk[[1, 2, 2, 2], [0, 0, 1, 2]]
            np.testing.assert_allclose(shells, expected, rtol=0, atol=5e-7)
