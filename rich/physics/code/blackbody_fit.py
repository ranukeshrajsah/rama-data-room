"""Blackbody spectrum fit — nonlinear least squares fixture.

Fits Planck's law  B_nu = 2 h nu^3 / c^2 / (exp(h nu / k_B T) - 1)
to synthetic data with Gaussian noise; recovers T within uncertainty.

Run:  python3 code/blackbody_fit.py   (requires numpy)
"""
import numpy as np

H = 6.62607015e-34
C = 2.99792458e8
KB = 1.380649e-23


def planck(nu, T):
    return (2 * H * nu**3 / C**2) / (np.expm1(H * nu / (KB * T)))


def make_data(T_true=5800.0, noise=0.02, seed=1):
    rng = np.random.default_rng(seed)
    nu = np.linspace(2e14, 1.2e15, 200)  # optical/IR range
    y = planck(nu, T_true)
    y_obs = y * (1 + rng.normal(0, noise, size=nu.shape))
    return nu, y_obs


def fit_temperature(nu, y_obs, T_grid=None):
    """Grid-search chi^2 fit (robust, no scipy needed)."""
    if T_grid is None:
        T_grid = np.linspace(3000, 9000, 601)
    chi2 = np.array([np.sum((y_obs - planck(nu, T)) ** 2) for T in T_grid])
    i = int(np.argmin(chi2))
    T_best = T_grid[i]
    # 1-sigma interval via delta-chi2 = 1
    mask = chi2 <= chi2[i] + 1.0
    return T_best, T_grid[mask].min(), T_grid[mask].max()


if __name__ == "__main__":
    nu, y = make_data(T_true=5800.0)
    T, lo, hi = fit_temperature(nu, y)
    print(f"true T = 5800 K; fitted T = {T:.0f} K  (1-sigma: {lo:.0f}–{hi:.0f} K)")
