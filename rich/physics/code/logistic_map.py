"""Logistic map — chaos fixture.

x_{n+1} = r x_n (1 - x_n),  x in [0,1]
r < 3: stable fixed point; r ~ 3.57+: chaos; r = 4: fully chaotic.

Run:  python3 code/logistic_map.py
"""
import math


def iterate(r, x0=0.2, n=200):
    x = x0
    for _ in range(n):
        x = r * x * (1 - x)
    return x


def orbit(r, x0=0.2, n_transient=200, n_keep=100):
    x = x0
    for _ in range(n_transient):
        x = r * x * (1 - x)
    out = []
    for _ in range(n_keep):
        x = r * x * (1 - x)
        out.append(x)
    return out


if __name__ == "__main__":
    # fixed points: solve x = r x (1-x) -> x* = 1 - 1/r (stable for r<3)
    for r in (2.0, 2.9, 3.2, 3.5, 3.57, 3.83, 4.0):
        tail = orbit(r)[-20:]
        xs = sorted(set(round(v, 4) for v in tail))
        print(f"r={r:5.2f}  attractor size ~{len(xs):3d}  sample={xs[:4]}")
    # bifurcation scan
    print("\nbifurcation diagram (r vs x, coarse):")
    for r10 in range(25, 401, 5):
        r = r10 / 100
        pts = orbit(r, n_transient=300, n_keep=60)[::3]
        line = "".join("#" if (p * 60) % 1 < 0.02 else " " for p in [])
        # simple ascii: mark bins
        bins = [0] * 60
        for p in pts:
            bins[min(59, int(p * 60))] += 1
        print(f"r={r:4.2f} |" + "".join("*" if b else " " for b in bins))
