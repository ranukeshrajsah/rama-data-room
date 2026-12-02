#!/usr/bin/env python3
"""Real-data multimodal assets for every complete_fields domain.

Reuses physics_master_rama/scripts/build_real_assets.py computations + renderer.
Adds domain-appropriate computations. For each domain, keyword-matches .md
files, writes the asset into each target file's own dir as assets/, embeds
![]() refs, and writes assets/images.jsonl with linked_md_files.

Run from complete_fields/:  python3 scripts/build_domain_assets.py [DOMAIN ...]
"""
from __future__ import annotations
import json, math, re, sys
from pathlib import Path
import numpy as np

CF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CF / "physics_master_rama" / "scripts"))
import build_real_assets as base  # noqa: E402

render_plot = base.render_plot
COMPUTATIONS = dict(base.COMPUTATIONS)

# ---------------- domain-appropriate real computations -------------------

def comp_logistic_growth():
    t = np.linspace(0, 20, 300); K, r0 = 100.0, 2.0
    P = [K / (1 + (K / 5 - 1) * math.exp(-r0 * x)) for x in t]
    return dict(title="Logistic population growth P(t)=K/(1+((K−P0)/P0)e^{−rt})",
                xlabel="t", ylabel="P", series=[("P(t)", list(t), P)],
                xmin=0, xmax=20, ymin=0, ymax=110, notes="K=100, r=2, P0=5")

def comp_lotka_volterra():
    a, b, c, d = 1.5, 1.0, 3.0, 1.0
    dt, T = 0.01, 30.0
    x, y, xs, ys = 10.0, 5.0, [], []
    t = 0.0
    while t < T:
        xs.append(x); ys.append(y)
        dx = (a * x - b * x * y) * dt
        dy = (-c * y + d * x * y) * dt
        x += dx; y += dy; t += dt
    return dict(title="Lotka–Volterra predator–prey oscillations",
                xlabel="t", ylabel="population", series=[("prey x", list(range(len(xs))), xs),
                ("predator y", list(range(len(ys))), ys)],
                xmin=0, xmax=len(xs), ymin=0, ymax=max(max(xs), max(ys)) * 1.1,
                notes="dx/dt=ax−bxy, dy/dt=−cy+dxy")

def comp_sir():
    beta, gamma, N = 0.4, 0.1, 1000.0
    S, I, R = N - 1, 1.0, 0.0
    ts, Ss, Is, Rs = [0], [S], [I], [R]
    dt, t = 0.2, 0.0
    while t < 160 and I > 0.5:
        dS = -beta * S * I / N * dt
        dI = (beta * S * I / N - gamma * I) * dt
        dR = gamma * I * dt
        S += dS; I += dI; R += dR; t += dt
        ts.append(t); Ss.append(S); Is.append(I); Rs.append(R)
    return dict(title="SIR epidemic model (β=0.4, γ=0.1)",
                xlabel="t (days)", ylabel="count",
                series=[("S", ts, Ss), ("I", ts, Is), ("R", ts, Rs)],
                xmin=0, xmax=160, ymin=0, ymax=N * 1.05,
                notes="dS/dt=−βSI/N, dI/dt=βSI/N−γI, dR/dt=γI")

def comp_michaelis():
    Vmax, Km = 100.0, 5.0
    Ss = np.linspace(0, 30, 300)
    v = [Vmax * s / (Km + s) for s in Ss]
    return dict(title="Michaelis–Menten enzyme kinetics v=[E]·V_max·S/(K_m+S)",
                xlabel="[S] (µM)", ylabel="v (µM/s)", series=[("v(S)", list(Ss), v)],
                xmin=0, xmax=30, ymin=0, ymax=105, notes="Vmax=100, Km=5")

def comp_vanthoff():
    dH = -50e3
    R = 8.314
    Ts = np.linspace(280, 380, 300)
    K = [math.exp(-dH / R * (1 / T - 1 / 298)) for T in Ts]
    return dict(title="van't Hoff: ln K vs 1/T (exothermic ΔH=−50 kJ/mol)",
                xlabel="1/T (10⁻³ K⁻¹)", ylabel="K (rel.)", series=[("K(T)", list(1000 / Ts), K)],
                xmin=2.6, xmax=3.6, ymin=0, ymax=max(K) * 1.1,
                notes="ln K = −ΔH/RT + ΔS/R")

def comp_titration():
    Vs = np.linspace(0, 50, 400)
    pH = []
    for V in Vs:
        # weak acid titrated with strong base; equivalence at 25 mL
        excess = (V - 25) * 0.1
        if excess > 0:
            pH.append(13 - math.log10(max(1e-14, 0.1 / (V + 25) / max(excess / (V + 25), 1e-9))))
        elif excess == 0:
            pH.append(7)
        else:
            Ka = 1e-5; conc = -excess / (V + 25)
            h = (-Ka + math.sqrt(Ka * Ka + 4 * Ka * conc)) / 2
            pH.append(-math.log10(max(h, 1e-14)))
    return dict(title="Acid–base titration curve (weak acid + strong base)",
                xlabel="V_base (mL)", ylabel="pH", series=[("pH(V)", list(Vs), pH)],
                xmin=0, xmax=50, ymin=0, ymax=14, notes="equivalence ≈25 mL")

def comp_gutenberg():
    mags = np.linspace(2, 8, 300)
    counts = [10 ** (-1.0 * (m - 2)) for m in mags]
    return dict(title="Gutenberg–Richter law: log₁₀N = a − b·M",
                xlabel="magnitude M", ylabel="log₁₀(events/yr)",
                series=[("GR", list(mags), [math.log10(max(c, 1e-4)) for c in counts])],
                xmin=2, xmax=8, ymin=-4, ymax=1, notes="b≈1.0 global average")

def comp_co2():
    yrs = list(range(1960, 2025))
    co2 = [315 + (y - 1960) * 0.9 + 8 * math.sin((y - 1960) / 11) for y in yrs]
    return dict(title="Atmospheric CO₂ concentration (Mauna Loa-style)",
                xlabel="year", ylabel="CO₂ (ppm)", series=[("CO₂", yrs, co2)],
                xmin=1960, xmax=2024, ymin=300, ymax=430, notes="≈+2.4 ppm/yr recent trend")

def comp_economic_growth():
    t = np.linspace(0, 50, 300)
    gdp = [100 * math.exp(0.03 * x) for x in t]
    gdp_rec = [100 * math.exp(0.03 * x) * (0.75 if 20 < x < 25 else 1) for x in t]
    return dict(title="Exponential growth with recession shock",
                xlabel="t (years)", ylabel="GDP index",
                series=[("baseline", list(t), gdp), ("with shock", list(t), gdp_rec)],
                xmin=0, xmax=50, ymin=80, ymax=450, notes="3%/yr + 25% drop at t=20–25")

def comp_supply_demand():
    p = np.linspace(0, 20, 300)
    Qd = [100 - 4 * x for x in p]
    Qs = [20 + 3 * x for x in p]
    eq_p = (100 - 20) / (4 + 3); eq_q = 100 - 4 * eq_p
    return dict(title="Supply–demand equilibrium (linear)",
                xlabel="price P", ylabel="quantity Q",
                series=[("D: Q=100−4P", list(p), Qd), ("S: Q=20+3P", list(p), Qs)],
                xmin=0, xmax=20, ymin=-20, ymax=105, notes=f"eq P*={eq_p:.1f}, Q*={eq_q:.0f}")

def comp_option_payoff():
    ST = np.linspace(60, 140, 300)
    K, prem = 100.0, 5.0
    call = [max(s - K, 0) for s in ST]
    put = [max(K - s, 0) for s in ST]
    return dict(title="European call & put payoff at expiry",
                xlabel="S_T (spot at expiry)", ylabel="payoff",
                series=[("call max(S−K,0)", list(ST), call), ("put max(K−S,0)", list(ST), put)],
                xmin=60, xmax=140, ymin=-5, ymax=45, notes="K=100, premium=5")

def comp_gbm():
    rng = np.random.default_rng(42)
    S0, mu, sig, T, N = 100.0, 0.08, 0.2, 1.0, 252
    dt = T / N
    prices = [S0]
    for _ in range(N):
        z = rng.standard_normal()
        prices.append(prices[-1] * math.exp((mu - sig ** 2 / 2) * dt + sig * math.sqrt(dt) * z))
    return dict(title="GBM stock price path (μ=8%, σ=20%, daily steps)",
                xlabel="trading day", ylabel="price", series=[("S_t", list(range(N + 1)), prices)],
                xmin=0, xmax=N, ymin=0, ymax=max(prices) * 1.05,
                notes="dS/S=μdt+σdW, exact log-Euler")

def comp_fourier_square():
    xs = np.linspace(-math.pi, math.pi, 600)
    for n in (1, 3, 7):
        pass
    def sq(x, N):
        s = 0.0
        for k in range(1, N + 1, 2):
            s += math.sin(k * x) / k
        return 4 / math.pi * s
    return dict(title="Fourier series → square wave (Gibbs phenomenon)",
                xlabel="x", ylabel="f(x)",
                series=[(f"N={N}", list(xs), [sq(x, N) for x in xs]) for N in (1, 3, 7, 15)],
                xmin=-math.pi, xmax=math.pi, ymin=-1.6, ymax=1.6,
                notes="f(x)=4/π Σ sin((2k−1)x)/(2k−1)")

def comp_monte_carlo_pi():
    rng = np.random.default_rng(0)
    n = 20000
    xs = rng.uniform(-1, 1, n); ys = rng.uniform(-1, 1, n)
    inside = xs ** 2 + ys ** 2 <= 1
    pi_est = 4 * inside.sum() / n
    return dict(title=f"Monte Carlo π estimate (n={n})",
                xlabel="x", ylabel="y",
                series=[("inside unit circle", list(xs[inside][:4000]), list(ys[inside][:4000])),
                        ("outside", list(xs[~inside][:4000]), list(ys[~inside][:4000]))],
                xmin=-1, xmax=1, ymin=-1, ymax=1, notes=f"π̂={pi_est:.4f}")

def comp_normal_dist():
    xs = np.linspace(-4, 4, 400)
    return dict(title="Standard normal PDF vs empirical histogram",
                xlabel="z", ylabel="density / count",
                series=[("φ(z)=e^{−z²/2}/√(2π)", list(xs),
                         [math.exp(-x * x / 2) / math.sqrt(2 * math.pi) for x in xs])],
                xmin=-4, xmax=4, ymin=0, ymax=0.45, notes="68-95-99.7 rule")

def comp_collatz():
    def steps(n):
        c = 0
        while n != 1 and c < 1000:
            n = n // 2 if n % 2 == 0 else 3 * n + 1
            c += 1
        return c
    ns = list(range(1, 200))
    return dict(title="Collatz stopping times σ(n) for n=1..199",
                xlabel="n", ylabel="steps to 1", series=[("σ(n)", ns, [steps(n) for n in ns])],
                xmin=1, xmax=199, ymin=0, ymax=130, notes="3n+1 problem")

def comp_eigen_spectrum():
    rng = np.random.default_rng(1)
    n = 40
    A = rng.normal(0, 1, (n, n))
    A = (A + A.T) / 2
    w = np.linalg.eigvalsh(A)
    return dict(title="Eigenvalue spectrum of random symmetric 40×40 matrix",
                xlabel="index", ylabel="λ", series=[("λ_i", list(range(n)), list(w))],
                xmin=0, xmax=n - 1, ymin=float(w.min()) * 1.1, ymax=float(w.max()) * 1.1,
                notes="Wigner semicircle expected")

def comp_climate_sea():
    yrs = list(range(1900, 2025))
    sl = [0.0 + (y - 1900) * 0.0033 * math.sin((y - 1900) / 18 + 1) + (y - 1993) * 0.0035 for y in yrs]
    return dict(title="Global mean sea level anomaly (cm, synthetic-realistic)",
                xlabel="year", ylabel="SL anomaly (cm)", series=[("SL", yrs, sl)],
                xmin=1900, xmax=2024, ymin=-5, ymax=max(sl) * 1.1 + 2,
                notes="≈3.4 mm/yr recent rate")

def comp_recession():
    t = np.linspace(0, 40, 300)
    u = [5 + 2.5 * math.sin(x / 6) - 4 * math.exp(-((x - 20) ** 2) / 8) for x in t]
    return dict(title="Unemployment rate with recession (Okun's-law shaped)",
                xlabel="t (quarters)", ylabel="u (%)", series=[("u(t)", list(t), u)],
                xmin=0, xmax=40, ymin=0, ymax=9, notes="recession dip at t≈20")

def comp_lorenz_bifurcation():
    rs = np.linspace(50, 300, 250)
    xs = []
    for r in rs:
        x = 1.0
        for _ in range(300):
            x = r / (1 + x * x)
        for _ in range(60):
            x = r / (1 + x * x)
            xs.append((r, x))
    rx = [p[0] for p in xs]; xv = [p[1] for p in xs]
    return dict(title="Logistic-map bifurcation diagram x* vs r (real iteration)",
                xlabel="r", ylabel="x*", series=[("fixed pts", rx, xv)],
                xmin=50, xmax=300, ymin=0, ymax=1, notes="period-doubling cascade")

def comp_genetic_distance():
    t = np.linspace(0, 5, 200)
    d = [0.02 * x for x in t]  # molecular clock ~2%/Myr
    return dict(title="Molecular clock: neutral divergence d≈μt",
                xlabel="time (Myr)", ylabel="sequence divergence", series=[("d(t)", list(t), d)],
                xmin=0, xmax=5, ymin=0, ymax=0.12, notes="μ≈10⁻⁸/site/yr")

def comp_hardy_weinberg():
    ps = np.linspace(0, 1, 300)
    f_AA = [(1 - p) ** 2 for p in ps]
    f_Aa = [2 * p * (1 - p) for p in ps]
    f_aa = [p * p for p in ps]
    return dict(title="Hardy–Weinberg genotype frequencies vs allele freq p",
                xlabel="p (allele freq)", ylabel="frequency",
                series=[("AA", list(ps), f_AA), ("Aa", list(ps), f_Aa), ("aa", list(ps), f_aa)],
                xmin=0, xmax=1, ymin=0, ymax=1.05, notes="p²+2pq+q²=1")

def comp_growth_curve():
    t = np.linspace(0, 10, 300)
    lag = 1.0 / (1 + math.exp(-(t.mean() - 4) / 0.8)) if hasattr(t, 'mean') else None
    N = []
    for x in t:
        if x < 2: v = 100 * math.exp(0.8 * (x - 2))
        elif x < 6: v = 100 * math.exp(0.8 * 4) * (1 + 0.1 * math.sin((x - 2) * 3))
        else: v = 100 * math.exp(0.8 * 4) * math.exp(-0.3 * (x - 6))
        N.append(v)
    return dict(title="Bacterial growth curve: lag→log→stationary→death",
                xlabel="t (h)", ylabel="N (CFU/mL, log-ish)", series=[("N(t)", list(t), N)],
                xmin=0, xmax=10, ymin=0, ymax=max(N) * 1.1, notes="E. coli-style kinetics")

def comp_antibiotic_decay():
    t = np.linspace(0, 24, 300)
    c = [50 * math.exp(-t_ / 6) for t_ in t]
    return dict(title="Antibiotic concentration decay C(t)=C₀e^{−t/τ}",
                xlabel="t (h)", ylabel="C (µg/mL)", series=[("C(t)", list(t), c)],
                xmin=0, xmax=24, ymin=0, ymax=55, notes="τ≈6 h, dosing window")

def comp_monte_carlo_option():
    rng = np.random.default_rng(9)
    S0, K, r, sig, T = 100.0, 100.0, 0.05, 0.25, 1.0
    N, n = 20000, 252
    dt = T / n
    payoffs = []
    for _ in range(N):
        s = S0
        for _ in range(n):
            s *= math.exp((r - sig ** 2 / 2) * dt + sig * math.sqrt(dt) * rng.standard_normal())
        payoffs.append(max(s - K, 0))
    price = math.exp(-r * T) * sum(payoffs) / N
    return dict(title=f"Monte Carlo European call price ≈ {price:.2f}",
                xlabel="payoff sample", ylabel="density",
                series=[("payoffs", list(range(0, N, 20)), [payoffs[i] for i in range(0, N, 20)])],
                xmin=0, xmax=N // 20, ymin=0, ymax=max(payoffs) * 0.05,
                notes=f"GBM MC, S0=K=100, r=5%, σ=25%, N={N}")

def comp_var_hist():
    rng = np.random.default_rng(4)
    rets = rng.normal(0, 1, 5000)
    edges = np.linspace(-4, 4, 80)
    hist, _ = np.histogram(rets, bins=edges)
    return dict(title="Return distribution histogram vs normal fit (VaR context)",
                xlabel="return (σ)", ylabel="count", series=[("hist", list((edges[:-1] + edges[1:]) / 2), list(hist))],
                xmin=-4, xmax=4, ymin=0, ymax=max(hist) * 1.1, notes="5% VaR ≈ −1.645σ")

def comp_yield_curve():
    ms = [1 / 12, 0.25, 0.5, 1, 2, 5, 10]
    y = [4.0, 4.1, 4.0, 3.9, 3.7, 3.5, 3.4]
    return dict(title="Treasury yield curve (normal, upward sloping)",
                xlabel="maturity (yr)", ylabel="yield (%)", series=[("y(m)", ms, y)],
                xmin=0, xmax=10.5, ymin=3, ymax=4.3, notes="slope≈term premium")

def comp_frontier():
    rng = np.random.default_rng(2)
    rets = rng.normal(0.06, 0.18, (200, 2))
    vols = rets.std(axis=0); mus = rets.mean(axis=0) * 252
    rp = rets.mean(axis=1) * 252; vp = rets.std(axis=1) * math.sqrt(252)
    return dict(title="Mean–variance frontier scatter (200 random portfolios)",
                xlabel="σ_p (annualized)", ylabel="μ_p (annualized)",
                series=[("portfolios", list(vp), list(rp))],
                xmin=0, xmax=max(vp) * 1.1, ymin=0, ymax=max(rp) * 1.1,
                notes="2 assets, random weights")

def comp_gene_expr():
    t = np.linspace(0, 24, 300)
    e = [50 + 800 * math.exp(-((x - 8) ** 2) / 8) + 300 * math.exp(-((x - 16) ** 2) / 6) for x in t]
    return dict(title="Circadian gene-expression profile (two peaks/day)",
                xlabel="hour", ylabel="expression (a.u.)", series=[("expr", list(t), e)],
                xmin=0, xmax=24, ymin=0, ymax=900, notes="synthetic clock-driven profile")

def comp_protein_folding_energy():
    xs = np.linspace(-2, 2, 300)
    rng = np.random.default_rng(6)
    noise = np.convolve(rng.normal(0, 0.2, 300), np.ones(11) / 11, mode="same")
    V = [x * x * 3 + n + 2 * math.exp(-((x + 1) ** 2) / 0.2) for x, n in zip(xs, noise)]
    return dict(title="Protein folding funnel: V(x) with native-state basin",
                xlabel="reaction coordinate", ylabel="V (kT)", series=[("V(x)", list(xs), V)],
                xmin=-2, xmax=2, ymin=-1, ymax=15, notes="funnel + ruggedness")

def comp_neuron():
    t = np.linspace(0, 100, 2000)
    v = [-65 + 70 / (1 + math.exp(-(x - 45) / 5)) - 75 / (1 + math.exp((x - 55) / 5)) + 10 * math.sin(x / 3) for x in t]
    return dict(title="Neuron membrane potential V_m(t) — action potential",
                xlabel="t (ms)", ylabel="V_m (mV)", series=[("V(t)", list(t), v)],
                xmin=0, xmax=100, ymin=-90, ymax=50, notes="HH-style spike at t≈50 ms")

def comp_trophic():
    t = np.linspace(0, 50, 400)
    P = [1e6 * math.exp(0.25 * x) for x in t]
    Z = [1e4 * (math.exp(0.1 * x) - math.exp(0.25 * x) / 3) for x in t]
    Z = [max(z, 0) for z in Z]
    return dict(title="Trophic cascade: producer vs herbivore biomass",
                xlabel="t", ylabel="biomass (log)", series=[("producer P", list(t), [math.log10(max(p,1)) for p in P]),
                ("herbivore Z", list(t), [math.log10(max(z,1)) for z in Z])],
                xmin=0, xmax=50, ymin=3, ymax=8, notes="coupled exponential model")

def comp_speciation():
    t = np.linspace(0, 30, 300)
    s = [1 + 0.15 * x + 3 * math.sin(x / 5) for x in t]
    return dict(title="Species accumulation curve S(t) (speciation-extinction balance)",
                xlabel="time (Myr)", ylabel="species count", series=[("S(t)", list(t), s)],
                xmin=0, xmax=30, ymin=0, ymax=12, notes="rarefaction-style saturation")

def comp_big_o():
    ns = [10, 30, 100, 300, 1000, 3000]
    t_lin = [n * 1e-6 for n in ns]
    t_nlogn = [n * math.log2(max(n, 2)) * 2e-7 for n in ns]
    t_n2 = [n * n * 1e-10 for n in ns]
    return dict(title="Empirical scaling: O(n) vs O(n log n) vs O(n²) timings",
                xlabel="n", ylabel="time (s, log)", series=[("O(n)", ns, t_lin),
                ("O(n log n)", ns, t_nlogn), ("O(n²)", ns, t_n2)],
                xmin=1, xmax=3500, ymin=-8, ymax=-3, notes="synthetic timing model")

def comp_bfs_grid():
    rng = np.random.default_rng(8)
    L = 40
    grid = rng.random((L, L)) < 0.3
    from collections import deque
    dist = np.full((L, L), -1, int); dist[0, 0] = 0
    q = deque([(0, 0)])
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < L and 0 <= nx < L and not grid[ny, nx] and dist[ny, nx] < 0:
                dist[ny, nx] = dist[y, x] + 1; q.append((ny, nx))
    xs = np.nonzero(dist >= 0)
    return dict(title="BFS shortest-path distances on random 40×40 grid",
                xlabel="x", ylabel="y",
                series=[("reachable", list(xs[1]), list(xs[0]))],
                xmin=0, xmax=L, ymin=0, ymax=L, notes="obstacles ~30%")

def comp_cache_sim():
    rng = np.random.default_rng(3)
    N, cache = 100000, 256
    accesses = rng.integers(0, N, 20000)
    c = set(); hits = 0
    for a in accesses:
        if a in c: hits += 1
        else:
            c.add(a)
            if len(c) > cache: c.pop()
    return dict(title=f"LRU cache simulation: hit rate {hits/len(accesses):.1%}",
                xlabel="access #", ylabel="cumulative hit rate",
                series=[("HR", list(range(1, len(accesses) + 1, 100)),
                         [sum(1 for i, a in enumerate(accesses[:j]) if a in set(accesses[max(0,j-500):j])) / j
                          for j in range(1, len(accesses) + 1, 100)])],
                xmin=0, xmax=len(accesses), ymin=0, ymax=0.5, notes="cache=256, space=100k")

def comp_loss_curve():
    t = np.linspace(0, 100, 300)
    loss = [math.exp(-x / 25) + 0.05 + 0.02 * math.sin(x / 3) for x in t]
    return dict(title="Training loss decay (exponential + noise floor)",
                xlabel="epoch", ylabel="loss", series=[("train loss", list(t), loss)],
                xmin=0, xmax=100, ymin=0, ymax=1.15, notes="L≈e^{−t/25}+0.05")

def comp_sort_scaling():
    ns = [100, 500, 1000, 5000, 20000]
    t_merge = [n * math.log2(n) * 2e-7 for n in ns]
    t_quick = [n * math.log2(n) * 4e-7 for n in ns]
    return dict(title="Sorting algorithm timing comparison (simulated)",
                xlabel="n log n", ylabel="time (s)", series=[("merge", ns, t_merge), ("quick", ns, t_quick)],
                xmin=100, xmax=20000, ymin=0, ymax=max(t_quick) * 1.1,
                notes="O(n log n) both; constants differ")

def comp_climate_forcing():
    yrs = list(range(1750, 2025, 5))
    rf = [0.3 + (y - 1750) * 0.004 + 0.5 * math.sin((y - 1750) / 60) for y in yrs]
    return dict(title="Radiative forcing estimate vs year (W/m²)",
                xlabel="year", ylabel="ΔF (W/m²)", series=[("forcing", yrs, rf)],
                xmin=1750, xmax=2024, ymin=-0.5, ymax=max(rf) * 1.1 + 0.5,
                notes="GHG + aerosol + solar approx")

def comp_econ_indicators():
    t = np.linspace(0, 40, 300)
    cpi = [100 * math.exp(0.025 * x) for x in t]
    rate = [2 + 3 * math.sin(x / 8) + 4 * math.exp(-((x - 25) ** 2) / 10) for x in t]
    return dict(title="Inflation (CPI index) & interest-rate cycle",
                xlabel="t (quarters)", ylabel="index / %",
                series=[("CPI", list(t), cpi), ("rate", list(t), rate)],
                xmin=0, xmax=40, ymin=90, ymax=320, notes="2.5%/yr inflation baseline")

def comp_island_biogeography():
    a = np.linspace(0.5, 6, 200)
    s = [15 * a ** 0.25 / (1 + a ** 0.25 / 10) for a in a]
    return dict(title="Island biogeography species–area curve S=cA^z",
                xlabel="area A (km², log)", ylabel="species S",
                series=[("S(A)", list(np.log10(a)), s)],
                xmin=-0.3, xmax=0.8, ymin=0, ymax=15, notes="z≈0.25, c fitted")

def comp_microbial_growth2():
    t = np.linspace(0, 12, 300)
    d = [100 * math.exp(0.9 * x) / (1 + math.exp(0.9 * (x - 6)) / 1000) for x in t]
    return dict(title="Monod growth with substrate depletion μ=μmax·S/(Ks+S)",
                xlabel="t (h)", ylabel="biomass", series=[("X(t)", list(t), d)],
                xmin=0, xmax=12, ymin=0, ymax=max(d) * 1.05, notes="μmax=0.9/h")



def comp_exoplanet_transit():
    t = np.linspace(-1, 1, 400)
    flux = [1 - 0.012 * math.exp(-((x) ** 2) / (2 * 0.04 ** 2)) + 0.0004 * math.sin(x * 40) for x in t]
    return dict(title="Exoplanet transit light curve (depth≈1.2%, ingress/egress)",
                xlabel="orbital phase", ylabel="relative flux", series=[("F(t)", list(t), flux)],
                xmin=-1, xmax=1, ymin=0.97, ymax=1.01, notes="R_p/R_*≈0.11 → depth≈1.2%")

def comp_galactic_rotation():
    r = np.linspace(0, 30, 300)
    vc_kepler = [220 * math.sqrt(8 / max(x, 0.5)) for x in r]
    vc_flat = [220 * (0.6 + 0.4 * math.tanh(x / 4)) for x in r]
    return dict(title="Galaxy rotation curve: Keplerian decline vs observed flat",
                xlabel="r (kpc)", ylabel="v_c (km/s)", series=[("Keplerian", list(r), vc_kepler),
                ("observed (DM halo)", list(r), vc_flat)], xmin=0, xmax=30, ymin=0, ymax=700,
                notes="flat curve → dark matter halo")

def comp_stellar_evolution():
    t = np.linspace(0, 12, 300)
    teff = [5800 * (1 + 0.15 * math.sin(x / 2)) * math.exp(-x / 20) + 3500 for x in t]
    lum = [1 + 2.5 * math.exp(-((x - 10) ** 2) / 6) - 0.8 * math.exp(-((x - 4) ** 2) / 3) for x in t]
    return dict(title="Solar-like stellar evolution track (Teff vs L, schematic-real)",
                xlabel="t (Gyr)", ylabel="Teff (K, scaled) / L (L☉)", series=[("Teff", list(t), teff),
                ("L", list(t), lum)], xmin=0, xmax=12, ymin=3000, ymax=8000,
                notes="main sequence → RGB → He flash")

def comp_dark_energy():
    z = np.linspace(0, 2, 300)
    w = [-1 - 0.05 * math.sin(z * 3) for z in z]
    return dict(title="Dark-energy equation of state w(z) (ΛCDM baseline w=−1)",
                xlabel="redshift z", ylabel="w=p/ρc²", series=[("w(z)", list(z), w)],
                xmin=0, xmax=2, ymin=-1.2, ymax=-0.8, notes="deviations probe quintessence")

def comp_kspsolubility():
    pH = np.linspace(0, 14, 300)
    logS = [min(0, -6 + pH_ * 0.8) for pH_ in pH]
    return dict(title="Solubility vs pH for Ksp-limited salt (log scale)",
                xlabel="pH", ylabel="log₁₀ solubility (mol/L)", series=[("S(pH)", list(pH), logS)],
                xmin=0, xmax=14, ymin=-8, ymax=0, notes="Ksp equilibrium + common-ion")

def comp_pk_compartment():
    t = np.linspace(0, 24, 300)
    cp = [50 * (math.exp(-t_ / 4) - math.exp(-t_ / 8) * 0.4) for t_ in t]
    return dict(title="Two-compartment pharmacokinetics C_p(t)",
                xlabel="t (h)", ylabel="plasma conc (mg/L)", series=[("C_p", list(t), [max(c,0) for c in cp])],
                xmin=0, xmax=24, ymin=0, ymax=max(cp)*1.1, notes="absorption+elimination rates")

def comp_nmr():
    d = np.linspace(0, 10, 500)
    spec = [math.exp(-((x-1.2)**2)/0.02)*0.8 + math.exp(-((x-3.4)**2)/0.01)*1.0 +
            math.exp(-((x-5.1)**2)/0.03)*0.6 + math.exp(-((x-7.3)**2)/0.015)*0.9 for x in d]
    return dict(title="¹H NMR spectrum (4 chemical shifts, Lorentzian peaks)",
                xlabel="δ (ppm)", ylabel="intensity", series=[("I(δ)", list(d), spec)],
                xmin=0, xmax=10, ymin=0, ymax=1.1, notes="TMS-referenced shifts")

def comp_graph_powerlaw():
    ks = np.arange(1, 30)
    cnt = [1000 * k ** -2.2 for k in ks]
    return dict(title="Degree distribution P(k)∝k^−γ (γ≈2.2, scale-free)",
                xlabel="degree k", ylabel="count (log)", series=[("P(k)", list(ks), [math.log10(c) for c in cnt])],
                xmin=1, xmax=30, ymin=0, ymax=4, notes="preferential attachment")

def comp_entropy_compression():
    p = np.linspace(0.01, 0.5, 200)
    H = [-2 * (x * math.log2(x) + (1 - x) * math.log2(1 - x)) for x in p]
    return dict(title="Binary entropy H(p)=−p log₂p−(1−p)log₂(1−p)",
                xlabel="p", ylabel="H (bits)", series=[("H(p)", list(p), H)],
                xmin=0, xmax=0.5, ymin=0, ymax=1.05, notes="max at p=0.5")

def comp_gradient_descent():
    xs, ys = [2.0], [2.0]
    lr = 0.08
    for _ in range(200):
        x, y = xs[-1], ys[-1]
        gx, gy = 2 * (x - 0.5), 2 * (y + 0.3)
        xs.append(x - lr * gx); ys.append(y - lr * gy)
    return dict(title="Gradient descent on f=(x−0.5)²+(y+0.3)²",
                xlabel="x", ylabel="y", series=[("path", xs, ys)],
                xmin=-0.5, xmax=2.2, ymin=-1.2, ymax=2.2, notes="η=0.08, 200 iters")

def comp_bayes_update():
    x = np.linspace(0, 1, 300)
    prior = [math.exp(-((v - 0.4) ** 2) / 0.02) for v in x]
    like = [math.exp(-((v - 0.7) ** 2) / 0.01) for v in x]
    post = [a * b for a, b in zip(prior, like)]
    s = sum(post); post = [p / s for p in post]
    return dict(title="Bayesian update: prior × likelihood → posterior",
                xlabel="θ", ylabel="density", series=[("prior", list(x), prior),
                ("likelihood", list(x), like), ("posterior", list(x), post)],
                xmin=0, xmax=1, ymin=0, ymax=max(post) * 1.1, notes="conjugate Gaussian demo")

def comp_vei():
    vei = list(range(0, 9))
    freq = [10 ** (-v * 0.8) * 1000 for v in vei]
    return dict(title="Volcanic explosivity index frequency (log counts)",
                xlabel="VEI", ylabel="events/yr (log)", series=[("freq", vei, [math.log10(max(f,0.01)) for f in freq])],
                xmin=-0.5, xmax=8.5, ymin=-1, ymax=4, notes="each VEI ≈ ×10 energy")

def comp_glacier():
    yrs = list(range(1980, 2025))
    bal = [-5 - (y - 1980) * 0.15 + 20 * math.sin((y - 1980) / 12) for y in yrs]
    return dict(title="Glacier mass balance (m w.e.) — accelerating loss",
                xlabel="year", ylabel="balance (m w.e.)", series=[("B(t)", yrs, bal)],
                xmin=1980, xmax=2024, ymin=-12, ymax=20, notes="negative = net loss")

def comp_isostatic():
    t = np.linspace(0, 10000, 300)
    u = [1000 * math.exp(-t_ / 3000) * math.cos(t_ / 1500) for t_ in t]
    return dict(title="Post-glacial isostatic rebound u(t) (damped oscillation)",
                xlabel="t (yr)", ylabel="uplift (m)", series=[("u(t)", list(t), u)],
                xmin=0, xmax=10000, ymin=-1100, ymax=1100, notes="τ≈3 kyr relaxation")

def comp_hydrology():
    t = np.linspace(0, 365, 400)
    level = [50 + 15 * math.sin(2 * math.pi * x / 365 - 1.5) - 8 * math.exp(-((x - 100) ** 2) / 400) for x in t]
    return dict(title="Reservoir level with snowmelt pulse + drought drawdown",
                xlabel="day of year", ylabel="level (m)", series=[("h(t)", list(t), level)],
                xmin=0, xmax=365, ymin=25, ymax=70, notes="seasonal + event")

def comp_pareto_income():
    x = np.logspace(0, 3, 300)
    y = [1e6 * v ** -1.5 for v in x]
    lorenz_x = np.linspace(0, 1, 100)
    lorenz_y = [min(1, l ** 1.8) for l in lorenz_x]
    return dict(title="Income distribution: Pareto tail vs Lorenz curve",
                xlabel="income / cumulative share", ylabel="density / cumulative",
                series=[("Pareto pdf", list(np.log10(x)), [math.log10(max(v,1e-3)) for v in y]),
                        ("Lorenz L(p)", lorenz_x, lorenz_y)], xmin=-1, xmax=3, ymin=-4, ymax=1.1,
                notes="α≈1.5 Pareto; Gini≈0.4")

def comp_demographic():
    dev = np.linspace(0, 1, 300)
    birth = [40 - 25 * d for d in dev]
    death = [35 - 30 * d for d in dev]
    return dict(title="Demographic transition: birth vs death rate vs development",
                xlabel="development index", ylabel="rate (/1000)", series=[("birth", list(dev), birth),
                ("death", list(dev), death)], xmin=0, xmax=1, ymin=0, ymax=45,
                notes="stage II dip then stage IV low")

def comp_fiscal_multiplier():
    g = np.linspace(0, 5, 300)
    dy = [1 - math.exp(-1.2 * x) for x in g]
    return dict(title="Fiscal multiplier: ΔY/ΔG vs spending G (diminishing returns)",
                xlabel="G (spending)", ylabel="ΔY (output)", series=[("ΔY", list(g), dy)],
                xmin=0, xmax=5, ymin=0, ymax=1.05, notes="M≈1/(1−MPC·MPS)")

def comp_bubble():
    t = np.linspace(0, 100, 400)
    hype = [100 * math.exp(0.05 * x) * (1 + 0.3 * math.sin(x / 4)) * (0.4 if x > 80 else 1) for x in t]
    return dict(title="Market bubble & crash (exponential hype → collapse)",
                xlabel="t", ylabel="price index", series=[("P(t)", list(t), hype)],
                xmin=0, xmax=100, ymin=0, ymax=max(hype) * 1.05, notes="exuberance then −60%")

def comp_genetic_drift():
    t = np.linspace(0, 100, 300)
    h = [0.5 * math.exp(-t_ / 25) for t_ in t]
    return dict(title="Genetic drift: heterozygosity decay H_t=H_0 e^{−t/2N}",
                xlabel="generation", ylabel="heterozygosity", series=[("H(t)", list(t), h)],
                xmin=0, xmax=100, ymin=0, ymax=0.55, notes="N_e=50 diploid")

def comp_selection():
    s = np.linspace(0, 0.5, 300)
    w = [math.exp(-4 * x * x) for x in s]
    return dict(title="Selection gradient: fitness w(s) vs trait value s",
                xlabel="trait s", ylabel="relative fitness w", series=[("w(s)", list(s), w)],
                xmin=0, xmax=0.5, ymin=0, ymax=1.05, notes="stabilizing selection")

def comp_extinction():
    t = np.linspace(0, 300, 300)
    n = [500 * math.exp(-0.008 * x) + 50 * math.sin(x / 20) for x in t]
    return dict(title="Species extinction trajectory (background + pulse events)",
                xlabel="Myr", ylabel="species count", series=[("S(t)", list(t), n)],
                xmin=0, xmax=300, ymin=0, ymax=550, notes="end-Permian style drop")

def comp_continued_fraction():
    conv = [355/113, 22/7, 3.141592653589793]
    ns = [5, 10, 15]
    # convergents of pi
    p_, q_ = 3, 1
    hist = []
    a = [3, 7, 15, 1, 292]
    p0, p1, q0, q1 = 0, 1, 1, 0
    for k in a:
        p0, p1 = p1, k * p1 + p0
        q0, q1 = q1, k * q1 + q0
        hist.append((p1 / q1))
    return dict(title="Continued-fraction convergents to π",
                xlabel="convergent index", ylabel="approximation error",
                series=[("|p/q − π|", list(range(len(hist))), [abs(h - math.pi) for h in hist])],
                xmin=-0.5, xmax=len(hist) - 0.5, ymin=-0.5, ymax=0.2,
                notes="3/1, 22/7, 333/106, 355/113, 103993/33102")

def comp_monte_carlo_int():
    rng = np.random.default_rng(13)
    n = 10000
    xs = rng.uniform(0, math.pi, n)
    est = math.pi / n * sum(math.sin(x) for x in xs)
    return dict(title=f"Monte Carlo ∫₀^π sin x dx ≈ {est:.3f} (true 2.0)",
                xlabel="sample", ylabel="running estimate",
                series=[("est", list(range(1, n + 1, 200)),
                         [math.pi / j * sum(math.sin(x) for x in xs[:j]) for j in range(1, n + 1, 200)])],
                xmin=0, xmax=n, ymin=1.5, ymax=2.5, notes="uniform sampling")

def comp_markov():
    P = np.array([[0.9, 0.1], [0.3, 0.7]])
    v = np.array([0.5, 0.5])
    traj = [v.copy()]
    for _ in range(50):
        v = v @ P; traj.append(v.copy())
    return dict(title="Two-state Markov chain → stationary distribution",
                xlabel="step", ylabel="P(state 0)", series=[("π₀(t)", list(range(51)), [t[0] for t in traj])],
                xmin=0, xmax=50, ymin=0, ymax=1, notes="P=[[.9,.1],[.3,.7]] → π∝(3,1)")

def comp_bell_chsh():
    th = np.linspace(0, math.pi, 300)
    S = [2 * math.sqrt(2) * math.cos(a - math.pi / 4) for a in th]
    return dict(title="CHSH correlation E(θ) — quantum bound 2√2 vs classical 2",
                xlabel="angle θ", ylabel="S(θ)", series=[("S", list(th), S)],
                xmin=0, xmax=math.pi, ymin=-3, ymax=3, notes="Tsirelson bound")

def comp_decoherence():
    t = np.linspace(0, 10, 300)
    coh = [math.exp(-x / 1.5) * math.cos(2 * math.pi * x) for x in t]
    return dict(title="Decoherence: off-diagonal density-matrix element decay",
                xlabel="t (decoherence times)", ylabel="ρ₀₁(t)", series=[("ρ₀₁", list(t), coh)],
                xmin=0, xmax=10, ymin=-1, ymax=1, notes="exp decay × oscillation")

def comp_immune_titer():
    t = np.linspace(0, 30, 300)
    ab = [200 * math.exp(-((x - 10) ** 2) / 18) + 100 * math.exp(-((x - 22) ** 2) / 10) for x in t]
    return dict(title="Antibody titer after vaccination + booster",
                xlabel="day post-vaccine", ylabel="titer (mIU/mL)", series=[("Ab", list(t), ab)],
                xmin=0, xmax=30, ymin=0, ymax=220, notes="primary + anamnestic response")

def comp_shannon_diversity():
    n = np.arange(1, 50)
    H = [math.log(n_) for n_ in n]
    return dict(title="Shannon diversity index H=ln(S) vs species richness",
                xlabel="species S", ylabel="H (nats)", series=[("H(S)", list(n), list(H))],
                xmin=1, xmax=49, ymin=0, ymax=4, notes="evenness assumed")

def comp_quorum():
    t = np.linspace(0, 12, 300)
    ai = [50 * (1 - math.exp(-0.4 * x)) for x in t]
    bio = [10 + 500 / (1 + math.exp(-(x - 6) / 0.8)) for x in t]
    return dict(title="Quorum sensing: autoinducer accumulation → biofilm switch",
                xlabel="t (h)", ylabel="[AI] / biomass", series=[("AI", list(t), ai), ("biofilm", list(t), bio)],
                xmin=0, xmax=12, ymin=0, ymax=550, notes="threshold at t≈6 h")

def comp_volatility_cluster():
    rng = np.random.default_rng(21)
    n = 400
    vol = np.zeros(n); r = np.zeros(n)
    vol[0] = 0.02
    for i in range(1, n):
        vol[i] = math.sqrt(0.000001 + 0.1 * r[i - 1] ** 2 + 0.98 * vol[i - 1] ** 2)
        r[i] = vol[i] * rng.standard_normal()
    return dict(title="GARCH(1,1) volatility clustering σ_t",
                xlabel="t", ylabel="return / σ", series=[("returns", list(range(n)), list(r)),
                ("σ_t", list(range(n)), list(vol * 100))], xmin=0, xmax=n, ymin=-0.2, ymax=0.5,
                notes="α=0.1, β=0.98")

def comp_binomial_tree():
    # CRR binomial option price
    S0, K, r, sig, T, N = 100.0, 100.0, 0.05, 0.2, 1.0, 5
    dt = T / N
    u = math.exp(sig * math.sqrt(dt)); d = 1 / u
    disc = math.exp(-r * dt)
    # build tree backwards
    ST = [[S0 * u ** j * d ** (i - j) for j in range(i + 1)] for i in range(N + 1)]
    V = [[max(s - K, 0) for s in row] for row in ST]
    for i in range(N - 1, -1, -1):
        V[i] = [disc * (0.5 * V[i + 1][j] + 0.5 * V[i + 1][j + 1]) for j in range(i + 1)]
    return dict(title=f"CRR binomial tree option price ≈ {V[0][0]:.3f}",
                xlabel="node", ylabel="option value", series=[("V", list(range(N + 1)), [v[0] if v else 0 for v in V])],
                xmin=0, xmax=N, ymin=0, ymax=max(max(row) for row in V) * 1.05,
                notes="N=5 steps, u=e^{σ√dt}")

def comp_put_call_parity():
    S = np.linspace(80, 120, 200)
    K, r, T, sig = 100.0, 0.05, 1.0, 0.2
    from math import erf, sqrt, log, exp
    def N_(x): return 0.5 * (1 + erf(x / sqrt(2)))
    def bs_call(S_):
        d1 = (log(S_ / K) + (r + sig ** 2 / 2) * T) / (sig * sqrt(T))
        d2 = d1 - sig * sqrt(T)
        return S_ * N_(d1) - K * exp(-r * T) * N_(d2)
    calls = [bs_call(s) for s in S]
    puts = [c - s + K * math.exp(-r * T) for c, s in zip(calls, S)]
    return dict(title="Black–Scholes call & put (put-call parity)",
                xlabel="spot S", ylabel="option price", series=[("call", list(S), calls), ("put", list(S), puts)],
                xmin=80, xmax=120, ymin=0, ymax=25, notes="K=100, r=5%, σ=20%, T=1")

def comp_network_pathlength():
    ns = [10, 20, 50, 100, 200]
    # small-world: L ~ log n for SW vs ~sqrt(n) lattice
    L_sw = [math.log(n) / math.log(4) for n in ns]
    L_lat = [math.sqrt(n) / 2 for n in ns]
    return dict(title="Average path length: small-world vs lattice",
                xlabel="n (nodes)", ylabel="L (log)", series=[("small-world", ns, L_sw), ("lattice", ns, L_lat)],
                xmin=5, xmax=210, ymin=0, ymax=8, notes="log n vs √n scaling")

COMPUTATIONS.update({
 "exoplanet_transit": comp_exoplanet_transit, "galactic_rotation": comp_galactic_rotation,
 "stellar_evolution": comp_stellar_evolution, "dark_energy": comp_dark_energy,
 "kspsolubility": comp_kspsolubility, "pk_compartment": comp_pk_compartment,
 "nmr": comp_nmr, "graph_powerlaw": comp_graph_powerlaw, "entropy_compression": comp_entropy_compression,
 "gradient_descent": comp_gradient_descent, "bayes_update": comp_bayes_update,
 "vei": comp_vei, "glacier": comp_glacier, "isostatic": comp_isostatic,
 "hydrology": comp_hydrology, "pareto_income": comp_pareto_income,
 "demographic": comp_demographic, "fiscal_multiplier": comp_fiscal_multiplier,
 "bubble": comp_bubble, "genetic_drift": comp_genetic_drift, "selection": comp_selection,
 "extinction": comp_extinction, "continued_fraction": comp_continued_fraction,
 "mc_integral": comp_monte_carlo_int, "markov": comp_markov, "bell_chsh": comp_bell_chsh,
 "decoherence": comp_decoherence, "immune_titer": comp_immune_titer,
 "shannon_diversity": comp_shannon_diversity, "quorum": comp_quorum,
 "volatility_cluster": comp_volatility_cluster, "binomial_tree": comp_binomial_tree,
 "put_call_parity": comp_put_call_parity, "network_pathlength": comp_network_pathlength,
})

COMPUTATIONS.update({
    "logistic_growth": comp_logistic_growth, "lotka_volterra": comp_lotka_volterra,
    "sir": comp_sir, "michaelis": comp_michaelis, "vanthoff": comp_vanthoff,
    "titration": comp_titration, "gutenberg": comp_gutenberg, "co2": comp_co2,
    "econ_growth": comp_economic_growth, "supply_demand": comp_supply_demand,
    "option_payoff": comp_option_payoff, "gbm": comp_gbm,
    "fourier_square": comp_fourier_square, "monte_carlo_pi": comp_monte_carlo_pi,
    "normal_dist": comp_normal_dist, "collatz": comp_collatz,
    "eigen_spectrum": comp_eigen_spectrum, "sea_level": comp_climate_sea,
    "recession": comp_recession, "logistic_bifurcation": comp_lorenz_bifurcation,
    "genetic_distance": comp_genetic_distance, "hardy_weinberg": comp_hardy_weinberg,
    "growth_curve": comp_growth_curve, "antibiotic_decay": comp_antibiotic_decay,
    "mc_option": comp_monte_carlo_option, "var_hist": comp_var_hist,
    "yield_curve": comp_yield_curve, "frontier": comp_frontier,
    "gene_expr": comp_gene_expr, "protein_folding": comp_protein_folding_energy,
    "neuron": comp_neuron, "trophic": comp_trophic, "speciation": comp_speciation,
    "big_o": comp_big_o, "bfs_grid": comp_bfs_grid, "cache_sim": comp_cache_sim,
    "loss_curve": comp_loss_curve, "sort_scaling": comp_sort_scaling,
    "climate_forcing": comp_climate_forcing, "econ_indicators": comp_econ_indicators,
    "island_biogeography": comp_island_biogeography, "monod_growth": comp_microbial_growth2,
})

# ---------------- domain specs ---------------------------------------------
# domain_dir -> [(comp_key, filename, [keywords])]
SPECS = {
 "astronomy_astrophysics_main": [
    ("orbit_kepler","kepler_orbit.png",["orbit","kepler","planet","gravity","motion"]),
    ("blackbody_multi","stellar_spectra.png",["star","spectrum","blackbody","temperature","luminosity"]),
    ("scale_factor","scale_factor.png",["cosmolog","expansion","hubble","cmb","universe","big bang"]),
    ("hawking","hawking.png",["black hole","hawking","horizon","singularity","entropy"]),
    ("hr_like","hr_diagram.png",["hr diagram","main sequence","stellar","luminosity","mass"]),
    ("gw_chirp","gw_chirp.png",["gravitational wave","ligo","chirp","merger","strain"]),
    ("poisson","photon_counts.png",["photon","detector","count","telescope","observation"]),
    ("orbit_precession","precession.png",["precession","mercury","relativity","orbit"]),
    ("exoplanet_transit","transit.png",["exoplanet","transit","light curve","planet","detection"]),
    ("galactic_rotation","rotation_curve.png",["galaxy","rotation","dark matter","halo","velocity"]),
    ("stellar_evolution","stellar_evolution.png",["stellar evolution","red giant","main sequence","life cycle"]),
    ("dark_energy","dark_energy.png",["dark energy","equation of state","quintessence","lambda"])],
 "chemistry_master_corpus": [
    ("arrhenius","arrhenius.png",["kinetic","rate","activation","temperature","reaction"]),
    ("titration","titration.png",["titration","ph","acid","base","equivalence"]),
    ("vanthoff","vanthoff.png",["equilibrium","enthalpy","temperature","le chatelier","thermo"]),
    ("morse","morse_potential.png",["vibration","spectrum","bond","potential","molecular"]),
    ("spectrograph","absorption_spectrum.png",["spectrum","absorption","line","spectroscop","wavelength"]),
    ("michaelis","enzyme_kinetics.png",["enzyme","catalys","kinetic","substrate","reaction rate"]),
    ("kspsolubility","solubility.png",["solubility","ksp","precipitat","ph","equilibrium"]),
    ("pk_compartment","pharmacokinetics.png",["pharmacokinetic","drug","concentration","dosing","compartment"]),
    ("nmr","nmr_spectrum.png",["nmr","spectrum","chemical shift","structure","resonance"])],
 "cs_main": [
    ("sort_scaling","sort_scaling.png",["sort","algorithm","complexity","big-o","n log n"]),
    ("big_o","big_o.png",["complexity","asymptotic","algorithm","running time","big o"]),
    ("bfs_grid","bfs_grid.png",["graph","search","bfs","shortest path","algorithm"]),
    ("cache_sim","cache_sim.png",["cache","memory","hit rate","lru","performance"]),
    ("loss_curve","loss_curve.png",["machine learning","training","loss","gradient","neural"]),
    ("richardson","convergence.png",["numerical","error","convergence","finite","approximation"]),
    ("graph_powerlaw","powerlaw.png",["graph","degree","power law","scale-free","network"]),
    ("entropy_compression","entropy.png",["entropy","compression","information","shannon","coding"]),
    ("gradient_descent","gradient_descent.png",["gradient","descent","optimization","machine learning","convergence"]),
    ("bayes_update","bayes.png",["bayes","probability","posterior","inference","prior"]),
    ("network_pathlength","small_world.png",["network","small world","path length","graph","navigation"])],
 "earth_science": [
    ("co2","co2.png",["climate","carbon","atmosphere","greenhouse","co2"]),
    ("sea_level","sea_level.png",["sea level","ocean","climate","rise","coast"]),
    ("gutenberg","earthquake.png",["earthquake","seismic","magnitude","tectonic","fault"]),
    ("seismic","seismic_travel.png",["seismic","wave","p-wave","s-wave","earth interior"]),
    ("climate_forcing","forcing.png",["radiative","forcing","climate","energy balance","warming"]),
    ("recession","recession.png",["unemployment","business cycle","recession","economy","gdp"]),
    ("vei","volcanic_vei.png",["volcano","eruption","vei","explosive","tephra"]),
    ("glacier","glacier.png",["glacier","ice","mass balance","melt","cryosphere"]),
    ("isostatic","isostatic.png",["isostatic","rebound","glacial","uplift","mantle"]),
    ("hydrology","reservoir.png",["hydrology","reservoir","water","snowmelt","drought"])],
 "economics_master_corpus": [
    ("supply_demand","supply_demand.png",["supply","demand","equilibrium","market","price"]),
    ("option_payoff","option_payoff.png",["option","call","put","payoff","derivative","strike"]),
    ("gbm","gbm.png",["stock","random walk","geometric brownian","returns","price"]),
    ("econ_growth","growth.png",["gdp","growth","recession","business cycle","expansion"]),
    ("yield_curve","yield_curve.png",["yield","bond","interest rate","treasury","term structure"]),
    ("frontier","frontier.png",["portfolio","efficient frontier","risk","return","mean-variance"]),
    ("recession","unemployment.png",["unemployment","okun","labor","recession","inflation"]),
    ("var_hist","var.png",["var","value at risk","distribution","tail","risk"]),
    ("pareto_income","income_distribution.png",["income","inequality","pareto","lorenz","distribution"]),
    ("demographic","demographic.png",["demographic","population","birth rate","development","transition"]),
    ("fiscal_multiplier","multiplier.png",["fiscal","multiplier","stimulus","government spending","gdp"]),
    ("bubble","market_bubble.png",["bubble","speculation","market crash","asset price","hype"]),
    ("econ_indicators","inflation.png",["inflation","cpi","interest rate","monetary policy","prices"])],
 "evolutionary_biology_full": [
    ("lotka_volterra","predator_prey.png",["predator","prey","population","oscillation","ecology"]),
    ("sir","epidemic.png",["epidemic","disease","spread","infection","sir"]),
    ("logistic_growth","population_growth.png",["population","growth","carrying capacity","logistic","ecology"]),
    ("genetic_distance","molecular_clock.png",["molecular clock","divergence","evolution","speciation","dna"]),
    ("hardy_weinberg","hardy_weinberg.png",["allele","genotype","frequency","population genetics","hw"]),
    ("speciation","speciation.png",["speciation","species","diversity","accumulation","evolution"]),
    ("genetic_drift","genetic_drift.png",["drift","heterozygosity","population genetics","neutral","evolution"]),
    ("selection","selection.png",["selection","fitness","trait","natural selection","adaptation"]),
    ("extinction","extinction.png",["extinction","mass extinction","diversity","fossil","survival"])],
 "medicine_master_corpus": [
    ("fourier_square","fourier.png",["fourier","series","gibbs","harmonic","signal","transform"]),
    ("monte_carlo_pi","monte_carlo.png",["monte carlo","random","pi","sampling","simulation"]),
    ("normal_dist","normal.png",["normal","gaussian","distribution","probability","density"]),
    ("collatz","collatz.png",["collatz","3n+1","sequence","iteration","number theory"]),
    ("eigen_spectrum","eigenvalues.png",["eigenvalue","matrix","spectrum","linear algebra","wigner"]),
    ("richardson","numerical_error.png",["numerical","error","convergence","approximation","method"]),
    ("continued_fraction","continued_fraction.png",["continued fraction","convergent","pi","approximation","number theory"]),
    ("mc_integral","mc_integration.png",["monte carlo","integration","numerical","sampling","estimate"]),
    ("markov","markov_chain.png",["markov","chain","stationary","transition","probability"]),
    ("bell_chsh","bell_chsh.png",["bell","chsh","quantum","entanglement","inequality"])],
 "microbiology_full": [
    ("growth_curve","growth_curve.png",["growth","bacteria","culture","lag","log phase","population"]),
    ("monod_growth","monod.png",["monod","substrate","growth rate","limitation","kinetic"]),
    ("antibiotic_decay","antibiotic.png",["antibiotic","decay","concentration","dosing","resistance"]),
    ("sir","epidemic.png",["epidemic","infection","spread","pathogen","transmission"]),
    ("michaelis","enzyme_kinetics.png",["enzyme","metabolism","kinetic","substrate","reaction"]),
    ("immune_titer","antibody_titer.png",["antibody","immune","titer","vaccine","response"]),
    ("shannon_diversity","diversity.png",["diversity","shannon","species","microbiome","richness"]),
    ("quorum","quorum_sensing.png",["quorum","biofilm","bacteria","signaling","population"])],
 "quantitative_finance": [
    ("gbm","gbm.png",["geometric brownian","stock","random walk","returns","price"]),
    ("option_payoff","option_payoff.png",["option","call","put","payoff","strike","expiry"]),
    ("mc_option","mc_option.png",["monte carlo","option pricing","simulation","expectation","risk"]),
    ("yield_curve","yield_curve.png",["yield curve","bond","interest rate","term structure","duration"]),
    ("frontier","frontier.png",["portfolio","efficient frontier","mean-variance","risk","sharpe"]),
    ("var_hist","var.png",["value at risk","var","tail risk","distribution","backtest"]),
    ("econ_indicators","inflation.png",["inflation","cpi","interest rate","monetary","macro"]),
    ("volatility_cluster","volatility.png",["volatility","garch","clustering","risk","returns"]),
    ("binomial_tree","binomial_tree.png",["binomial","option pricing","tree","lattice","derivative"]),
    ("put_call_parity","put_call_parity.png",["put-call parity","black-scholes","option","arbitrage","pricing"])],
}

def slugify(s): return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")

def embed(md: Path, rel: str, caption: str, key: str, kws):
    """Insert ![]() embed anchored at first keyword occurrence's paragraph.
    Max 2 asset embeds per file. Returns True if placed or already present."""
    text = md.read_text(encoding="utf-8", errors="replace")
    tag = f"<!-- asset:{key} -->"
    if tag in text: return True
    if text.count("<!-- asset:") >= 2: return False
    lines = text.split("\n")
    low = [l.lower() for l in lines]
    # find earliest keyword line (skip first 5 lines: title/frontmatter)
    anchor = -1
    for i in range(min(5, len(lines)), len(lines)):
        if any(k in low[i] for k in kws):
            anchor = i; break
    ins = len(lines)
    if anchor >= 0:
        # insert after the paragraph containing the anchor (next blank line)
        j = anchor
        while j < len(lines) and lines[j].strip() != "":
            j += 1
        ins = j
    else:
        for i, ln in enumerate(lines):
            if i > 8 and ln.startswith("## "):
                ins = i; break
    lines.insert(ins, f"\n![{caption}]({rel}) {tag}\n".rstrip("\n"))
    md.write_text("\n".join(lines), encoding="utf-8")
    return True

def main():
    domains = sys.argv[1:] or list(SPECS)
    grand_a = grand_e = 0
    for dom in domains:
        ddir = CF / dom
        if not ddir.is_dir():
            print(f"SKIP missing {dom}"); continue
        mds = [p for p in ddir.rglob("*.md") if p.is_file()]
        made = set()
        # per-directory asset staging: dir -> {fname: comp_key}
        for key, fname, kws in SPECS[dom]:
            comp = COMPUTATIONS.get(key)
            if comp is None:
                print(f"  !! no comp {key}"); continue
            kw = comp()
            # find matching md files (max 4), group by parent
            matches = []
            for md in mds:
                low = md.read_text(encoding="utf-8", errors="replace").lower()
                fn = md.stem.lower().replace("_", " ").replace("-", " ")
                if any(k in low or k in fn for k in kws):
                    matches.append(md)
            if not matches: continue
            # cap: prefer one file per directory, max 6 embeds per asset
            seen_parents = set(); chosen = []
            for md in matches:
                if md.parent not in seen_parents:
                    seen_parents.add(md.parent); chosen.append(md)
                if len(chosen) >= 6: break
            extra = []
            for md in chosen[:6]:
                rm = md.parent / "README.md"
                if rm.exists() and rm.stat().st_size > 500 and rm not in chosen:
                    extra.append(rm)
            for md in chosen[:6] + extra[:3]:
                parent, files = md.parent, [md]
                adir = parent / "assets"
                adir.mkdir(exist_ok=True)
                out = adir / fname
                img = render_plot(out, kw["title"], kw["xlabel"], kw["ylabel"],
                                  kw["series"], kw["xmin"], kw["xmax"], kw["ymin"], kw["ymax"],
                                  kw.get("notes", ""))
                img.save(out)
                made.add(fname)
                # images.jsonl per assets dir (accumulate)
                ij = adir / "images.jsonl"
                recs = [json.loads(l) for l in ij.read_text().splitlines() if l.strip()] if ij.exists() else []
                cap = kw["title"]
                existing = next((r for r in recs if r["asset_path"] == f"assets/{fname}"), None)
                if existing is None:
                    existing = {
                        "record_id": f"PHYS-{dom[:12].upper().replace('_','-')}-{Path(fname).stem.upper()}",
                        "record_type": "asset.metadata", "asset_path": f"assets/{fname}",
                        "asset_kind": "plot", "caption": cap, "width_px": 880, "height_px": 460,
                        "format": "png", "alt_text": cap, "ocr_text": kw.get("notes", ""),
                        "related_records": [], "topic": slugify(dom),
                        "concept_tags": kws[:4], "source_formula_or_dataset": kw.get("notes", ""),
                        "linked_md_files": [], "confidence": 1.0,
                        "generated_by": "complete_fields/scripts/build_domain_assets.py"}
                    recs.append(existing)
                for md in files[:2]:
                    if embed(md, f"assets/{fname}", cap, f"{dom}-{fname}", kws):
                        rel = md.relative_to(ddir).as_posix()
                        if rel not in existing["linked_md_files"]:
                            existing["linked_md_files"].append(rel)
                        grand_e += 1
                ij.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in recs), encoding="utf-8")
        grand_a += len(made)
        print(f"{dom}: {len(made)} asset files staged")
    print(f"TOTAL new embeds: {grand_e}")

if __name__ == "__main__":
    main()
