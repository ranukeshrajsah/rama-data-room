"""Projectile motion with quadratic drag — numerical integration fixture.

Solves  m dv/dt = -m g j - k |v| v  with semi-implicit Euler.
Fixture parameters match datasets/series/PHYS-DS-SERIES-PROJ-001.json:
v0 = 50 m/s, theta = 45 deg, k = 0.001, launch height 1.0 m.

Run:  python3 code/projectile_sim.py
"""
import math


def simulate(v0: float, theta_deg: float, k: float,
             g: float = 9.81, h0: float = 1.0,
             dt: float = 0.005, t_max: float = 20.0):
    """Return (t_list, x_list, y_list) until impact or t_max."""
    th = math.radians(theta_deg)
    x, y = 0.0, h0
    vx, vy = v0 * math.cos(th), v0 * math.sin(th)
    ts, xs, ys = [], [], []
    t = 0.0
    while t <= t_max and y >= 0.0:
        ts.append(t)
        xs.append(x)
        ys.append(y)
        sp = math.hypot(vx, vy)
        vx += -k * sp * vx * dt
        vy += (-g - k * sp * vy) * dt
        x += vx * dt
        y += vy * dt
        t += dt
    return ts, xs, ys


def range_vacuum(v0: float, theta_deg: float, h0: float = 1.0, g: float = 9.81) -> float:
    """Analytic range for flat ground with launch height h0 (vacuum)."""
    th = math.radians(theta_deg)
    # solve  h0 + v0 sin(t) t - 0.5 g t^2 = 0 for positive root t, then x = v0 cos(t) t
    a = -0.5 * g
    b = v0 * math.sin(th)
    c = h0
    t_flight = (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)
    return v0 * math.cos(th) * t_flight


if __name__ == "__main__":
    ts, xs, ys = simulate(50.0, 45.0, k=0.001)
    print(f"drag sim:    range={xs[-1]:8.2f} m   flight={ts[-1]:6.2f} s   apex={max(ys):6.2f} m")
    print(f"vacuum ref:  range={range_vacuum(50.0, 45.0):8.2f} m")
