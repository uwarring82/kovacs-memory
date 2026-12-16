import unittest
import numpy as np
from kovacs import lattice, equilibrium, step, match, traces, COLD, FINAL, HOT, TC, WARM
from qubit import FIRST_MINIMUM, W, steady, population, switch
from spectral import FinalModes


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
        self.assertAlmostEqual(d[0, 3], 0.01773698468, places=9)
        self.assertAlmostEqual(d[:, 1].max(), .00350745259, places=9)
        self.assertLess(np.ptp(d[143:146, 1]), 2e-8)
        self.assertTrue((np.diff(d[:, 3:], axis=0) <= 1e-13).all())
        self.assertTrue((d[:, 4] > d[:, 5]).all())
        residual = (match()[2]-equilibrium(FINAL)) @ np.linalg.matrix_power(step(FINAL), 160000)
        self.assertLess(abs(residual).sum(), 1e-9)

    def test_peak_fractions_and_shape_spread(self):
        # METHODS, "Waiting and signed modes": four waits, first 16,000 attempts.
        shapes = []
        for ratio in (0.4, 0.45, 0.5, 0.55):
            excess = traces(ratio * TC)[2][:, 1]
            shapes.append(excess / excess.max())
        central = shapes[2]  # 0.50 Tc; 16 attempts per sweep
        np.testing.assert_allclose(central[[100 * 16, 1000 * 16]],
                                   [0.83344911, 0.12566502], rtol=0, atol=5e-8)
        spread = np.ptp(shapes, axis=0)
        self.assertEqual(spread.argmax(), 11)
        self.assertAlmostEqual(spread[11], 0.00393777, delta=5e-9)

    def test_mode_reconstruction(self):
        modes = FinalModes()
        coeff = modes.coefficients(match()[2])
        dominant = np.argsort(-abs(coeff))[:2]
        np.testing.assert_allclose(modes.tau[dominant], [475.6965855, 1.39427768])
        np.testing.assert_allclose(coeff[dominant], [.00360721096, -.00299820880])
        self.assertAlmostEqual(modes.pi @ modes.energy, -.87609681, places=8)
        self.assertAlmostEqual(coeff.sum(), 0, places=10)
        _, _, data = traces()
        np.testing.assert_allclose(modes.excess(coeff, np.arange(len(data))),
                                   data[:, 1], rtol=1e-8, atol=1e-11)
        with self.assertRaises(ValueError):
            modes.excess(coeff, 1.5)

    def test_upstream_and_tail(self):
        # Independent 12,870-state reference pinned in METHODS.md.
        modes = FinalModes()
        slow = np.argmax(abs(modes.values))
        self.assertAlmostEqual(modes.values[slow], .9998686223608435, places=11)
        q = np.stack([equilibrium(HOT), equilibrium(WARM)])
        np.testing.assert_allclose(abs(modes.overlaps(q)[:, slow]),
                                   [1.85143043, 1.46789437], rtol=1e-7)
        lead, remainder, ratio = modes.direct_tail(16000)
        self.assertAlmostEqual(lead, .16188209, places=7)
        self.assertTrue(0 < remainder < 1e-12 < lead)
        # B r^16000 as quoted in METHODS, "Direct quenches".
        np.testing.assert_allclose(remainder, 6.28619e-13, rtol=1e-5)
        self.assertTrue(0 < ratio < 1)


class QubitTests(unittest.TestCase):
    def test_matched_extrema(self):
        wait, q = switch()
        self.assertAlmostEqual(wait, np.log(4/3))
        np.testing.assert_allclose(q, [2/(3*np.sqrt(3)), -1/3])
        self.assertLess(np.linalg.norm(q), 1)
        self.assertAlmostEqual(FIRST_MINIMUM, .94163926)
        minima = []
        for sign in (1, -1):
            self.assertAlmostEqual(population(0, q, sign), 0)
            minima.append(population(FIRST_MINIMUM, q, sign))
        np.testing.assert_allclose(minima, [-.056767813, -.211860362])
        self.assertAlmostEqual(minima[1] / minima[0], 2 + np.sqrt(3))
        with self.assertRaises(ValueError):
            population(1, q, 0)

    def test_initial_slopes(self):
        # Per lifetime, forward then reversed; second-order one-sided difference.
        _, q = switch()
        h = 1e-5
        slopes = [(4 * population(h, q, sign) - population(2 * h, q, sign)
                   - 3 * population(0, q, sign)) / (2 * h) for sign in (1, -1)]
        np.testing.assert_allclose(slopes, [-0.14088324, -0.52578342], rtol=0, atol=2e-8)

    def test_phase_difference(self):
        t = np.linspace(0, 8, 201)
        for q in (switch()[1], np.array([.35, -.29]), np.array([0, .1])):
            odd = (population(t, q, 1) - population(t, q, -1)) / 2
            expected = q[0] * np.exp(-.75*t) * np.sin(W*t) / (2*W)
            np.testing.assert_allclose(odd, expected, atol=1e-14)

    def test_bloch_integration(self):
        # Independent RK4 integration, including a common z mismatch.
        for sign in (1, -1):
            def rhs(v):
                y, z = v
                return np.array([-.5*y-sign*z, sign*y-z-1])

            for q in (switch()[1], np.array([.35, -.29])):
                v = q.copy()
                for _ in range(100):
                    k = rhs(v)
                    l = rhs(v+.005*k)
                    m = rhs(v+.005*l)
                    v += (k+2*l+2*m+rhs(v+.01*m)) / 600
                self.assertAlmostEqual((v[1]-steady(sign)[1])/2, population(1, q, sign), places=9)
