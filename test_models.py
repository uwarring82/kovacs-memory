import unittest
import numpy as np
from kovacs import lattice, equilibrium, step, match, traces, COLD, FINAL, HOT, WARM
from qubit import steady, population, switch


class Tests(unittest.TestCase):
    def test_partition(self):
        energy, reps, group, counts, dest = lattice()
        self.assertEqual((len(energy), len(reps)), (12870, 107))
        self.assertEqual((energy.min(), energy.max()), (-16, 32))
        np.testing.assert_array_equal(energy, energy[reps][group])
        # Every microstate in each orbit has the same counts to every orbit.
        rows = np.zeros((len(group), len(counts)), dtype=int)
        np.add.at(rows, (np.arange(len(group))[:, None], dest), 1)
        np.testing.assert_array_equal(rows, rows[reps][group])

    def test_balance(self):
        for temp in (COLD, FINAL, WARM, HOT):
            pi, p = equilibrium(temp), step(temp)
            self.assertGreaterEqual(p.min(), 0)
            np.testing.assert_allclose(p.sum(axis=1), 1)
            flux = pi[:, None] * p
            np.testing.assert_allclose(flux, flux.T, atol=1e-16)
            np.testing.assert_allclose(pi @ p, pi)

    def test_match(self):
        n, f, q = match()
        e, reps, *_ = lattice()
        self.assertEqual(n, 27673)
        self.assertTrue(0 < f < 1)
        self.assertAlmostEqual(q.sum(), 1, places=10)
        self.assertAlmostEqual((q-equilibrium(FINAL)) @ e[reps], 0, places=10)
        self.assertGreater(abs((q-equilibrium(FINAL)) @ e[reps]**2), .1)
        with self.assertRaises(ValueError):
            match(FINAL)

    def test_relaxation(self):
        _, _, d = traces()
        self.assertEqual(np.argmax(d[:, 1]), 144)
        self.assertAlmostEqual(d[144, 1], .00350745259, places=9)
        self.assertTrue((np.diff(d[:, 3:], axis=0) <= 1e-13).all())
        self.assertTrue((d[:, 4] > d[:, 5]).all())
        residual = (match()[2]-equilibrium(FINAL)) @ np.linalg.matrix_power(step(FINAL), 160000)
        self.assertLess(abs(residual).sum(), 1e-9)

    def test_qubit(self):
        _, q = switch()
        self.assertLess(np.linalg.norm(q), 1)
        self.assertAlmostEqual(q[1], steady(1)[1])
        self.assertAlmostEqual(population(0, q), 0)
        self.assertLess(population(1, q), -.05)
        # Independent RK4 integration of the affine Bloch equations.
        def rhs(v):
            y, z = v
            return np.array([-.5*y-z, y-z-1])
        v = q.copy()
        for _ in range(100):
            k = rhs(v)
            l = rhs(v+.005*k)
            m = rhs(v+.005*l)
            v += (k+2*l+2*m+rhs(v+.01*m)) / 600
        self.assertAlmostEqual((v[1]-steady(1)[1])/2, population(1, q), places=9)
        mask = np.array([0, 1])
        np.testing.assert_allclose(q*mask, steady(1)*mask)
