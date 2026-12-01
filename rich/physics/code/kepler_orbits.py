"""Kepler orbit solver — Newton-Raphson on the Kepler equation.

Solves  E - e sinE = M  for eccentric anomaly E, then converts to
Cartesian position. Fixture matches PHYS-DS-SERIES-KEPLER-001.json
(a = 1 AU, e = 0.6).

Run:  python3 code/kepler_orbits.py
"""
import math


def solve_kepler(M: float, e: float, tol: float = 1e-12) -> float:
    """Newton-Raphson solution of Kepler's equation for E."""
    E = M  # good initial guess for small e
    for _ in range(50):
        f = E - e * math.sin(E) - M
        fp = 1 - e * math.cos(E)
        dE = f / fp
        E -= dE
        if abs(dE) < tol:
            break
    return E


def orbit_point(M: float, a: float = 1.0, e: float = 0.6):
    """Return (x, y) in orbital plane, focus at origin."""
    E = solve_kepler(M, e)
    x = a * (math.cos(E) - e)
    y = a * math.sqrt(1 - e * e) * math.sin(E)
    return x, y


def orbital_period_days(a_au: float, m_star_msun: float = 1.0) -> float:
    """Kepler's third law: T^2 = a^3 / M  (years when a in AU)."""
    return 365.25 * math.sqrt(a_au ** 3 / m_star_msun)


if __name__ == "__main__":
    # perihelion and aphelion checks for e=0.6, a=1
    xp, yp = orbit_point(0.0)      # M=0 -> perihelion
    xa, ya = orbit_point(math.pi)  # M=pi -> aphelion
    print(f"perihelion: r={math.hypot(xp, yp):.4f} AU at ({xp:.4f}, {yp:.4f})")
    print(f"aphelion:   r={math.hypot(xa, ya):.4f} AU at ({xa:.4f}, {ya:.4f})")
    print(f"expected perihelion r = a(1-e) = {1 - 0.6:.4f}, aphelion r = a(1+e) = {1 + 0.6:.4f}")
    print(f"period for a=1 AU, M=1 Msun: {orbital_period_days(1.0):.2f} days")
