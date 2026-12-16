"""Resonant drive about X, zero-temperature amplitude damping, Gamma_1 = 1."""
import numpy as np

W = np.sqrt(15) / 4
FIRST_MINIMUM = np.arctan(4 * W / 3) / W  # matched protocol, both drive phases


def steady(omega):
    return np.array([2 * omega, -1.]) / (1 + 2 * omega**2)


def switch():
    # Start at Omega=2 steady state, turn off until z matches both final targets.
    y, z = steady(2)
    wait = np.log((z + 1) / (steady(1)[1] + 1))
    return wait, np.array([y * np.exp(-wait / 2), -1 + (z + 1) * np.exp(-wait)])


def population(t, state, drive=1):
    """Excited population relative to the stationary state of the chosen drive."""
    if drive not in (-1, 1):
        raise ValueError("Final drive must be +1 or -1")
    dy, dz = state - steady(drive)
    return 0.5 * np.exp(-0.75 * t) * (
        dz * np.cos(W * t) + (drive * dy - 0.25 * dz) * np.sin(W * t) / W
    )
