"""Simple pendulum simulation — RK4 integrator fixture.

Equation of motion (nonlinear):  theta'' = -(g/L) sin(theta)
Small-angle limit reduces to SHM with omega0 = sqrt(g/L).

Run:  python3 code/pendulum_sim.py
"""
import math

G = 9.81
L = 1.0          # m
THETA0 = math.radians(30.0)  # large-ish amplitude to show anharmonicity
T_END = 20.0
DT = 0.001


def deriv(state):
    theta, omega = state
    return (omega, -(G / L) * math.sin(theta))


def rk4_step(state, dt):
    k1 = deriv(state)
    s2 = (state[0] + 0.5 * dt * k1[0], state[1] + 0.5 * dt * k1[1])
    k2 = deriv(s2)
    s3 = (state[0] + 0.5 * dt * k2[0], state[1] + 0.5 * dt * k2[1])
    k3 = deriv(s3)
    s4 = (state[0] + dt * k3[0], state[1] + dt * k3[1])
    k4 = deriv(s4)
    return (state[0] + dt * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6,
            state[1] + dt * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6)


def main():
    state = (THETA0, 0.0)
    t = 0.0
    period_small_angle = 2 * math.pi * math.sqrt(L / G)
    print(f"small-angle period T0 = {period_small_angle:.4f} s")
    print(f"{'t':>7} {'theta_deg':>10} {'omega':>10}")
    while t <= T_END:
        if abs(t % 5.0) < DT / 2:
            print(f"{t:7.2f} {math.degrees(state[0]):10.3f} {state[1]:10.4f}")
        state = rk4_step(state, DT)
        t += DT


if __name__ == "__main__":
    main()
