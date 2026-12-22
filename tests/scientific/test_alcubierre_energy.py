"""Checks the capacity benchmark kernel, so its throughput describes a correct calculation."""

import numpy as np
import pytest
import sympy as sp
from scipy.integrate import quad

from acprl.acceptance.capacity import RADIAL_POINTS, alcubierre_energy

GRID = np.linspace(0, 1, RADIAL_POINTS)


def reference_energy(velocity, radius, sigma):
    """Same integral from the symbolic derivative of f and adaptive quadrature."""
    r = sp.symbols("r", positive=True)
    wall = (sp.tanh(sigma * (r + radius)) - sp.tanh(sigma * (r - radius))) / (
        2 * sp.tanh(sigma * radius)
    )
    integrand = sp.lambdify(r, sp.diff(wall, r) ** 2 * r**2, "numpy")
    half_width = 15 / sigma
    lower = max(radius - half_width, 0)
    value, _ = quad(integrand, lower, radius + half_width, points=[radius], epsrel=1e-12, limit=200)
    return -(velocity**2) / 12 * value


@pytest.mark.parametrize(
    ("velocity", "radius", "sigma"), [(1.0, 5.0, 0.5), (0.5, 20.0, 2.0), (2.0, 50.0, 8.0)]
)
def test_energy_matches_adaptive_quadrature(velocity, radius, sigma):
    result = alcubierre_energy(
        np, np.array([velocity]), np.array([radius]), np.array([sigma]), GRID
    )[0]
    assert result < 0
    assert result == pytest.approx(reference_energy(velocity, radius, sigma), rel=1e-9)
