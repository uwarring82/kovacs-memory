"""Resonant drive about X, zero-temperature amplitude damping, Gamma_1 = 1."""
import numpy as np


def steady(omega):
    return np.array([2 * omega, -1.]) / (1 + 2 * omega**2)


def switch():
    # Start at Omega=2 steady state, turn off drive until z matches Omega=1.
    y, z = steady(2)
    wait = np.log((z + 1) / (steady(1)[1] + 1))
    return wait, np.array([y * np.exp(-wait / 2), -1 + (z + 1) * np.exp(-wait)])


def population(t, state):
    """Excited population relative to the final steady state, Omega=1."""
    y, z = state - steady(1)
    w = np.sqrt(15) / 4
    return .5 * np.exp(-.75*t) * (z*np.cos(w*t) + (y-.25*z)*np.sin(w*t)/w)
