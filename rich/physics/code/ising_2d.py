"""2-D Ising model — Metropolis Monte Carlo fixture.

Hamiltonian:  H = -J sum_<ij> s_i s_j - h sum_i s_i,  s_i = ±1
Critical temperature (exact): k_B T_c / J = 2/ln(1+sqrt(2)) ≈ 2.269

Run:  python3 code/ising_2d.py   (requires numpy)
"""
import numpy as np

L = 32          # lattice size L x L
J = 1.0
T_CRIT = 2.0 / np.log(1 + np.sqrt(2))  # ~2.269 in units k_B=1
SWEEPS = 400
THERMALIZE = 100


def magnetization(spins):
    return float(np.mean(spins))


def run(T, n_sweeps=SWEEPS, seed=42):
    rng = np.random.default_rng(seed)
    spins = rng.choice([-1.0, 1.0], size=(L, L))
    # thermalize
    for _ in range(THERMALIZE):
        for _ in range(L * L):
            i, j = rng.integers(0, L, 2)
            dE = 2 * J * spins[i, j] * (spins[(i + 1) % L, j] + spins[(i - 1) % L, j]
                                        + spins[i, (j + 1) % L] + spins[i, (j - 1) % L])
            if dE <= 0 or rng.random() < np.exp(-dE / T):
                spins[i, j] *= -1
    # measure
    ms = []
    for _ in range(n_sweeps):
        for _ in range(L * L):
            i, j = rng.integers(0, L, 2)
            dE = 2 * J * spins[i, j] * (spins[(i + 1) % L, j] + spins[(i - 1) % L, j]
                                        + spins[i, (j + 1) % L] + spins[i, (j - 1) % L])
            if dE <= 0 or rng.random() < np.exp(-dE / T):
                spins[i, j] *= -1
        ms.append(abs(magnetization(spins)))
    return float(np.mean(ms)), float(np.std(ms))


if __name__ == "__main__":
    print(f"L={L}, exact T_c = {T_CRIT:.4f} (k_B=1 units)")
    print(f"{'T':>6} {'<|m|>':>8} {'sigma':>8}")
    for T in (1.5, 2.0, 2.2, 2.4, 3.0, 4.0):
        m, s = run(T)
        print(f"{T:6.2f} {m:8.4f} {s:8.4f}")
