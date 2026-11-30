"""1-D heat equation solver — explicit FTCS fixture.

Solves  du/dt = alpha d2u/dx2  on x in [0, L] with Dirichlet BCs.
Stability requires  alpha*dt/dx^2 <= 0.5.

Run:  python3 code/heat_equation_1d.py   (requires numpy)
"""
import numpy as np

ALPHA = 1.0    # thermal diffusivity
L = 10.0
NX = 200
T_END = 5.0
SAFETY = 0.4   # keep below 0.5 stability limit


def main():
    dx = L / (NX - 1)
    dt = SAFETY * dx * dx / ALPHA
    u = np.zeros(NX)
    u_prev = np.zeros(NX)
    x = np.linspace(0, L, NX)
    # initial hot spot in the middle
    u[:] = np.exp(-((x - L / 2) ** 2) / 0.8)
    u_prev[:] = u.copy()

    steps = int(T_END / dt)
    print(f"grid: {NX} pts, dx={dx:.4f}, dt={dt:.6f}, steps={steps}, "
          f"Fourier number={ALPHA*dt/dx**2:.3f}")
    for n in range(steps):
        u_next = u + (ALPHA * dt / dx**2) * (np.roll(u, -1) - 2 * u + np.roll(u, 1))
        u_next[0] = u_next[-1] = 0.0  # fixed-temperature boundaries
        u_prev, u = u, u_next
        if n % int(steps / 6) == 0:
            print(f"t={n*dt:5.2f}  max u={np.max(u):.4f}  (should decay)")
    print(f"final max u = {np.max(u):.4f}  (diffusion spreads and cools the peak)")


if __name__ == "__main__":
    main()
