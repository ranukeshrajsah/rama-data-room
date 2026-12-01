"""1-D wave equation solver — finite-difference fixture.

Solves  d2u/dt2 = c^2 d2u/dx^2  on x in [0, L] with fixed ends.
Initial condition: Gaussian pulse; shows dispersion-free propagation
and reflection at boundaries.

Run:  python3 code/wave_equation_1d.py   (requires numpy)
"""
import numpy as np

C = 1.0        # wave speed
L = 10.0       # domain length
NX = 400       # spatial grid points
T_END = 4.0
CFL = 0.5      # Courant number (< 1 for stability)


def main():
    dx = L / (NX - 1)
    dt = CFL * dx / C
    u = np.zeros(NX)
    u_prev = np.zeros(NX)
    # Gaussian initial displacement, zero initial velocity -> u_prev = u
    x = np.linspace(0, L, NX)
    u[:] = np.exp(-((x - 2.0) ** 2) / 0.5)
    u_prev[:] = u.copy()

    steps = int(T_END / dt)
    print(f"grid: {NX} pts, dx={dx:.4f}, dt={dt:.5f}, steps={steps}")
    for n in range(steps):
        u_next = (2 * u - u_prev
                  + (C * dt / dx) ** 2 * (np.roll(u, -1) - 2 * u + np.roll(u, 1)))
        # fixed boundary conditions
        u_next[0] = u_next[-1] = 0.0
        u_prev, u = u, u_next
        if n % int(steps / 8) == 0:
            peak = np.max(np.abs(u))
            print(f"t={n*dt:5.2f}  max|u|={peak:.4f}  (energy proxy)")

    # final profile summary
    print(f"final max displacement: {np.max(np.abs(u)):.4f}")
    print(f"final argmax x: {x[np.argmax(np.abs(u))]:.3f} m")


if __name__ == "__main__":
    main()
