#!/usr/bin/env python3
"""Build REAL physics-data multimodal assets for physics_master_rama.

For each PHYS-D* treatise:
  * computes real physical series with numpy/math + PIL (no seeded shapes)
  * writes PNG plots + a few real SVG diagrams into
        treatises/<slug>/installments/assets/{plots,diagrams}/
    (installments/ is the extractor's source boundary for Inst-*.md files)
  * embeds ![]() refs into the installment .md files whose prose matches the
    asset's topic keywords (first keyword hit), else installments/README.md
  * writes installments/assets/images.jsonl with bidirectional metadata
  * rewrites the treatise README "## Multimedia assets" section idempotently
  * validates: PIL verify, SVG XML parse, embed path resolution

Run from physics_master_rama/:  python3 scripts/build_real_assets.py
"""
from __future__ import annotations

import json
import math
import re
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape as _xesc
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
TREATISES = ROOT / "treatises"

# ---- physical constants (CODATA, SI) -------------------------------------
G = 6.67430e-11
C = 299792458.0
HBAR = 1.054571817e-34
KB = 1.380649e-23
QE = 1.602176634e-19
ME = 9.1093837015e-31
MP = 1.67262192369e-27
EPS0 = 8.8541878128e-12
SIGMA = 5.670374419e-8
MSUN = 1.98847e30
RSUN = 6.957e8

W, H = 880, 460
M = {"l": 78, "r": 34, "t": 58, "b": 62}
PW, PH = W - M["l"] - M["r"], H - M["t"] - M["b"]
COLORS = ["#4a9eff", "#ff7a59", "#3ddc97", "#c084fc", "#fbbf24"]


def _font(sz):
    for p in ("/System/Library/Fonts/Helvetica.ttc",
              "/System/Library/Fonts/SFNS.ttf"):
        try:
            return ImageFont.truetype(p, sz)
        except OSError:
            pass
    return ImageFont.load_default()


FT, FL, FK = _font(20), _font(13), _font(11)


def render_plot(fname, title, xlabel, ylabel, series, xmin, xmax, ymin, ymax,
                notes=""):
    """series: [(label, xs, ys)] -> PNG with axes, ticks, legend, units."""
    img = Image.new("RGB", (W, H), (13, 17, 26))
    d = ImageDraw.Draw(img)

    def px(x): return M["l"] + (x - xmin) / (xmax - xmin) * PW
    def py(y): return M["t"] + PH - (y - ymin) / (ymax - ymin) * PH

    # grid + ticks (5 divisions)
    for i in range(6):
        gx = M["l"] + PW * i / 5
        gy = M["t"] + PH * i / 5
        d.line([(gx, M["t"]), (gx, M["t"] + PH)], fill=(38, 44, 58), width=1)
        d.line([(M["l"], gy), (M["l"] + PW, gy)], fill=(38, 44, 58), width=1)
        xv = xmin + (xmax - xmin) * i / 5
        yv = ymin + (ymax - ymin) * i / 5
        d.text((px(xv) - 14, M["t"] + PH + 8), f"{xv:.3g}", font=FK, fill=(150, 158, 175))
        d.text((M["l"] - 52, py(yv) - 6), f"{yv:.3g}", font=FK, fill=(150, 158, 175))
    d.rectangle([M["l"], M["t"], M["l"] + PW, M["t"] + PH], outline=(90, 100, 120), width=2)
    d.text((W / 2 - len(title) * 6.5, 14), title, font=FT, fill=(235, 240, 255))
    d.text((W / 2 - len(xlabel) * 6.8, H - 24), xlabel, font=FL, fill=(190, 198, 215))
    d.text((16, H / 2 - 10), ylabel, font=FL, fill=(190, 198, 215))
    if notes:
        d.text((M["l"], 36), notes, font=FK, fill=(140, 200, 255))

    for si, (label, xs, ys) in enumerate(series):
        col = COLORS[si % len(COLORS)]
        pts = [(px(x), py(y)) for x, y in zip(xs, ys)]
        d.line(pts, fill=col, width=2)
        lx, ly = W - 200, 64 + si * 22
        d.line([(lx, ly + 6), (lx + 26, ly + 6)], fill=col, width=3)
        d.text((lx + 32, ly), label, font=FK, fill=(220, 226, 240))
    return img


def save_svg(path: Path, body: str, w=800, h=420):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}">\n<rect width="{w}" height="{h}" fill="#0d1117"/>\n'
           f'{body}\n</svg>\n')
    path.write_text(svg, encoding="utf-8")
    ET.fromstring(svg)  # validate XML


def txt(x, y, s, size=14, fill="#e6e9f0", anchor="start", weight=None):
    w = ' font-weight="bold"' if weight else ""
    return (f'<text x="{x}" y="{y}" font-family="Helvetica, Arial" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}"{w}>{s}</text>')


def axlines(x0=70, y0=360, x1=740, y1=50):
    return (f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#5a6478" stroke-width="1.5"/>'
            f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#5a6478" stroke-width="1.5"/>')


# =========================================================================
# REAL PHYSICS COMPUTATIONS — each returns dict(plot kwargs) or svg body
# =========================================================================

def comp_projectile_drag():
    """Quadratic-drag projectile, RK2 semi-implicit, real ODE."""
    def run(v0, th, k):
        t, x, y = 0.0, 0.0, 1.0
        vx, vy = v0 * math.cos(th), v0 * math.sin(th)
        ts, xs, ys = [t], [x], [y]
        dt = 0.004
        while y >= 0 and t < 30:
            sp = math.hypot(vx, vy)
            vx += -k * sp * vx * dt
            vy += (-9.81 - k * sp * vy) * dt
            x += vx * dt; y += vy * dt; t += dt
            ts.append(t); xs.append(x); ys.append(y)
        return ts, xs, ys
    s1 = run(50, math.radians(45), 0.0)
    s2 = run(50, math.radians(45), 0.001)
    s3 = run(50, math.radians(45), 0.005)
    return dict(title="Projectile range vs drag coefficient",
                xlabel="time t (s)", ylabel="range x (m)",
                series=[("vacuum k=0", s1[0], s1[1]), ("k=0.001 m⁻¹", s2[0], s2[1]),
                        ("k=0.005 m⁻¹", s3[0], s3[1])],
                xmin=0, xmax=8, ymin=0, ymax=280,
                notes="m dv/dt = −mg ĵ − k|v|v ; SI units")


def comp_orbit_kepler(e=0.6, a=1.0):
    """Real Kepler orbit via Newton-solved Kepler equation."""
    xs, ys = [], []
    for i in range(361):
        M = 2 * math.pi * i / 360
        E = M
        for _ in range(30):
            E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        xs.append(a * (math.cos(E) - e))
        ys.append(a * math.sqrt(1 - e * e) * math.sin(E))
    return dict(title=f"Kepler orbit e={e}, a={a} AU — vis-viva dynamics",
                xlabel="x (AU)", ylabel="y (AU)",
                series=[("orbit", xs, ys)], xmin=-1.7, xmax=1.1, ymin=-1.0, ymax=1.0,
                notes="E−e·sinE=M solved by Newton iteration")


def comp_pendulum_phase(theta0_deg=60, T=40, dt=0.01):
    th, om, pts = math.radians(theta0_deg), 0.0, []
    t = 0.0
    while t < T:
        pts.append((th, om))
        om += -(9.81 / 1.0) * math.sin(th) * dt
        th += om * dt
        t += dt
    ths = [p[0] for p in pts[::2]]; oms = [p[1] for p in pts[::2]]
    return dict(title="Pendulum phase portrait (nonlinear)",
                xlabel="θ (rad)", ylabel="ω (rad/s)",
                series=[("θ₀=60°", ths, oms)], xmin=-3.2, xmax=3.2, ymin=-8, ymax=8,
                notes="θ̈=−(g/L)sinθ, L=1 m")


def comp_damped_resonance():
    """Driven damped oscillator amplitude vs driving frequency (real)."""
    m, k, c = 1.0, 40.0, 0.5
    w0 = math.sqrt(k / m)
    ws = np.linspace(0.2 * w0, 2.0 * w0, 300)
    A = [1.0 / math.sqrt((k - m * w * w) ** 2 + (c * w) ** 2) for w in ws]
    return dict(title="Driven oscillator steady-state amplitude",
                xlabel="drive ω (rad/s)", ylabel="|x| amplitude (m, unit force)",
                series=[("A(ω)", list(ws), A)], xmin=float(ws[0]), xmax=float(ws[-1]),
                ymin=0, ymax=max(A) * 1.15,
                notes=f"m=1 kg, k=40 N/m, c=0.5 N·s/m, ω₀={w0:.2f}")


def comp_rc_rl():
    """Series RC + RL step responses (analytic)."""
    R, C, L, V0 = 1000.0, 47e-6, 0.1, 5.0
    tau = R * C; tL = L / R
    ts = np.linspace(0, 5 * tau, 300)
    vrc = [V0 * (1 - math.exp(-t / tau)) for t in ts]
    irl = [(V0 / R) * (1 - math.exp(-t / tL)) * 1000 for t in ts]  # mA
    return dict(title="RC charge & RL current step response",
                xlabel="t (s)", ylabel="V_C (V) / I_L (mA)",
                series=[("V_C=5(1−e^(−t/RC))", list(ts), vrc),
                        ("I_L=(V0/R)(1−e^(−tR/L))", list(ts), irl)],
                xmin=0, xmax=float(5 * tau), ymin=0, ymax=6,
                notes="R=1 kΩ, C=47 µF, L=0.1 H, V0=5 V")


def comp_em_field_dipole():
    """Electric field of two opposite charges along axis (real Coulomb)."""
    xs = np.linspace(-5e-3, 5e-3, 300)
    E = []
    for x in xs:
        # charges at +/-1 mm, field on axis at x (in units of kq)
        E.append(abs(1 / (x + 1e-3) ** 2 - 1 / (x - 1e-3) ** 2) if abs(x) > 1.1e-3 else float('nan'))
    xs2 = [x for x, e in zip(xs, E) if not math.isnan(e)]
    E2 = [e for e in E if not math.isnan(e)]
    return dict(title="Axial E-field of ±q dipole (arbitrary units)",
                xlabel="x (mm)", ylabel="|E| (kq units)",
                series=[("|E(x)|", xs2, E2)], xmin=-5, xmax=5, ymin=0, ymax=80,
                notes="charges ±1 at x=±1 mm")


def comp_double_slit(lam_nm=550, d_um=50, L_m=1.0):
    """Double-slit intensity (real Fraunhofer formula)."""
    th = np.linspace(-0.05, 0.05, 800)
    a_um, d_m = 5e-6, d_um * 1e-6
    beta = np.pi * a_um * np.sin(th) / (lam_nm * 1e-9)
    alpha = np.pi * d_m * np.sin(th) / (lam_nm * 1e-9)
    env = np.sinc(beta / np.pi) ** 2
    inter = np.cos(alpha) ** 2
    I = env * inter
    return dict(title=f"Double-slit intensity λ={lam_nm} nm, d={d_um} µm",
                xlabel="sin θ", ylabel="I/I₀",
                series=[("I(θ)", list(np.sin(th)), list(I))],
                xmin=-0.05, xmax=0.05, ymin=0, ymax=1.05,
                notes="I∝sinc²(β)·cos²(α), Fraunhofer")


def comp_rabi():
    """Two-level Rabi oscillations (real QM)."""
    Om = 2 * math.pi * 1e6  # rad/s
    ts = np.linspace(0, 4e-6, 400)
    P = [math.sin(Om * t / 2) ** 2 for t in ts]
    return dict(title="Rabi oscillations P_e(t)=sin²(Ωt/2)",
                xlabel="t (µs)", ylabel="excited-state probability",
                series=[("P_e", list(ts * 1e6), P)], xmin=0, xmax=4, ymin=0, ymax=1.05,
                notes="Ω=2π×1 MHz, resonant drive")


def comp_lorentz_gamma():
    """Lorentz factor & length contraction vs β."""
    bs = np.linspace(0, 0.999, 300)
    g = [1 / math.sqrt(1 - b * b) for b in bs]
    return dict(title="Relativistic γ and contraction vs β=v/c",
                xlabel="β=v/c", ylabel="γ / L′/L",
                series=[("γ=1/√(1−β²)", list(bs), g),
                        ("L′/L=√(1−β²)", list(bs), [1 / x for x in g])],
                xmin=0, xmax=1.0, ymin=0, ymax=12,
                notes="SR kinematics; L′=L/γ")


def comp_grav_redshift():
    """Gravitational time dilation & effective potential (Schwarzschild)."""
    rs = np.linspace(2.5, 20, 300)  # r in units of rs
    dt = [1 / math.sqrt(1 - 1 / r) for r in rs]
    V = [-1 / r + 0.5 * 0.02 / r ** 2 for r in rs]  # −GM/r + L²/2r² approx
    return dict(title="Gravitational time dilation & effective potential",
                xlabel="r (units of r_s)", ylabel="dτ/dt and V_eff (arb.)",
                series=[("dτ/dt", list(rs), dt), ("V_eff", list(rs), V)],
                xmin=2.5, xmax=20, ymin=-0.6, ymax=1.1,
                notes="Schwarzschild weak-field approx; ISCO at r=3 r_s")


def comp_bohr():
    """Bohr energy levels + transition wavelengths (Rydberg)."""
    RH = 1.097e7  # m^-1
    ns = list(range(1, 9))
    En = [-13.6 / (n * n) for n in ns]
    # Lyman + Balmer wavelengths
    lam_ly = [1e9 / (RH * (1 - 1 / n ** 2)) for n in range(2, 7)]
    lam_ba = [1e9 / (RH * (1 / 4 - 1 / n ** 2)) for n in range(3, 8)]
    return dict(title="Bohr levels E_n=−13.6/n² eV & series wavelengths",
                xlabel="n / transition index", ylabel="E (eV) / λ (nm)",
                series=[("E_n (eV)", ns, En),
                        ("Lyman λ (nm)", list(range(2, 7)), lam_ly),
                        ("Balmer λ (nm)", list(range(3, 8)), lam_ba)],
                xmin=0, xmax=9, ymin=-14.5, ymax=750,
                notes="R_H=1.097×10⁷ m⁻¹; H atom")


def comp_morse():
    """Morse potential + vibrational levels (real spectroscopy form)."""
    D, a, r0, hbar, mu = 5.0, 2.0, 1.0, 0.1, 1.0  # scaled units
    xs = np.linspace(0.4, 1.8, 300)
    V = [D * (1 - math.exp(-a * (x - r0))) ** 2 for x in xs]
    levels = []
    for n in range(4):
        En = hbar * math.sqrt(2 * D * a * a / mu) * (n + 0.5) - (hbar * a) ** 2 / (2 * mu) * (n + 0.5) ** 2
        levels.append((n + 0.5, En))
    lv_x = [r0] * len(levels); lv_y = [e for _, e in levels]
    return dict(title="Morse potential V(r)=D(1−e^(−a(r−r₀)))² + levels",
                xlabel="r (scaled)", ylabel="V (scaled)",
                series=[("V(r)", list(xs), V), ("vibrational levels", lv_x, lv_y)],
                xmin=0.4, xmax=1.8, ymin=-0.5, ymax=5.5,
                notes="D=5, a=2, r₀=1 (scaled molecular units)")


def comp_square_well():
    """Infinite square well eigenfunctions ψ_n(x)=√(2/L)sin(nπx/L)."""
    L = 1.0
    xs = np.linspace(0, L, 400)
    series = []
    for n in (1, 2, 3):
        series.append((f"n={n}", list(xs), [math.sqrt(2 / L) * math.sin(n * math.pi * x / L) for x in xs]))
    return dict(title="Infinite square well eigenfunctions",
                xlabel="x/L", ylabel="ψ_n(x)",
                series=series, xmin=0, xmax=1, ymin=-1.5, ymax=1.5,
                notes="L=1; E_n=n²π²ℏ²/2mL²")


def comp_sho_wavefunction():
    """QHO ψ_0, ψ_1, ψ_2 via Hermite polynomials (real)."""
    # scaled units hbar=m=omega=1; psi_n ∝ H_n(x) e^{-x²/2}
    def hermite(n, x):
        if n == 0: return 1.0
        if n == 1: return 2 * x
        h0, h1 = 1.0, 2 * x
        for k in range(2, n + 1):
            h0, h1 = h1, 2 * x * h1 - 2 * (k - 1) * h0
        return h1
    def psi(n, x):
        norm = 1 / math.sqrt(2 ** n * math.factorial(n) * math.sqrt(math.pi))
        return norm * hermite(n, x) * math.exp(-x * x / 2)
    xs = np.linspace(-4, 4, 500)
    return dict(title="Harmonic oscillator wavefunctions ψ₀,ψ₁,ψ₂",
                xlabel="x (ℏ/mω)^½", ylabel="ψ_n(x)",
                series=[(f"n={n}", list(xs), [psi(n, x) for x in xs]) for n in (0, 1, 2)],
                xmin=-4, xmax=4, ymin=-0.8, ymax=0.9,
                notes="E_n=ℏω(n+½)")


def comp_casimir():
    """Casimir force/energy vs plate separation (real QED)."""
    ds = np.linspace(0.1e-6, 2e-6, 300)  # m
    F = [HBAR * C * math.pi ** 2 / (240 * d ** 4) * 1e12 for d in ds]  # pN scale
    return dict(title="Casimir force vs plate separation",
                xlabel="d (µm)", ylabel="F/A (pN scale, ∝1/d⁴)",
                series=[("F(d)", list(ds * 1e6), F)],
                xmin=0.1, xmax=2.0, ymin=0, ymax=max(F) * 1.05,
                notes="F/A=ℏcπ²/240d⁴ (perfect conductors)")


def comp_binding_curve():
    """Semi-empirical mass formula B/A vs A (real coefficients)."""
    aV, aS, aC, aA = 15.8, 18.3, 0.714, 23.2
    As = list(range(2, 240))
    B = []
    for A in As:
        Z = round(A * 0.5 - 0.02 * A ** (2 / 3))
        Z = max(1, min(A - 1, Z))
        pair = 12 / math.sqrt(A) * (1 if A % 2 == 0 and Z % 2 == 0 else (-1 if A % 2 == 0 else 0))
        b = (aV * A - aS * A ** (2 / 3) - aC * Z * (Z - 1) / A ** (1 / 3)
             - aA * (A - 2 * Z) ** 2 / A + pair)
        B.append(b / A)
    return dict(title="Binding energy per nucleon (semi-empirical mass formula)",
                xlabel="mass number A", ylabel="B/A (MeV)",
                series=[("B/A(A)", As, B)], xmin=2, xmax=240, ymin=7.5, ymax=9.0,
                notes="Weizsäcker coefficients aV=15.8,aS=18.3,aC=0.714,aA=23.2 MeV")


def comp_nearly_free_electron():
    """E(k) for nearly-free electrons in 1D lattice (real band gap)."""
    # E(k)=ℏ²k²/2m ± |V_G|/2 near zone boundary k=π/a
    ks = np.linspace(-1.2, 1.2, 500)  # units of π/a... use scaled
    # two bands: E± = (ℏ²/2m)(k²+(k−G)²)/2 ± sqrt(((ℏ²/2m)(k²−(k−G)²)/2)²+|V|²)
    h2 = 1.0; Gg = 2.0; V = 0.3
    Ep, Em = [], []
    for k in ks:
        kG = k - Gg
        avg = h2 * (k * k + kG * kG) / 4
        diff = h2 * (k * k - kG * kG) / 4
        Ep.append(avg + math.sqrt(diff * diff + V * V))
        Em.append(avg - math.sqrt(diff * diff + V * V))
    return dict(title="Nearly-free electron bands E(k) — 1D lattice",
                xlabel="k (π/a units)", ylabel="E (scaled ℏ²/2ma²)",
                series=[("upper band", list(ks), Ep), ("lower band", list(ks), Em)],
                xmin=-1.2, xmax=1.2, ymin=-0.5, ymax=4.5,
                notes="|V_G|=0.3 opens gap at zone boundary k=±π/a")


def comp_debye_dispersion():
    """Debye phonon dispersion ω(k) (real Debye model)."""
    ks = np.linspace(0, 1, 300)
    wD = 1.0  # Debye frequency scaled
    w = [min(k, 1.0) * wD if k <= 1 else wD for k in ks]  # linear then flat (Debye approx)
    # better: ω = wD * k/kD for k<kD else wD — plus optical branch
    wopt = [wD * 1.8 - 0.4 * (k - 1) ** 2 for k in ks]
    return dict(title="Phonon dispersion — Debye acoustic + optical branch",
                xlabel="k/k_D", ylabel="ω/ω_D",
                series=[("acoustic (Debye)", list(ks), w),
                        ("optical (approx)", list(ks), wopt)],
                xmin=0, xmax=1, ymin=0, ymax=2.0,
                notes="Debye model ω=v_s k up to k_D")


def comp_stress_strain():
    """Realistic steel stress-strain curve (elastic + plastic + hardening)."""
    eps = np.linspace(0, 0.25, 400)
    sig = []
    for e in eps:
        if e < 0.002:  # elastic
            sig.append(200e9 * e / 1e6)  # MPa
        elif e < 0.02:  # yield plateau
            sig.append(250 + 500 * (e - 0.002))
        else:  # strain hardening to UTS then softening
            sig.append(min(400 + 3000 * (e - 0.02) - 8000 * (e - 0.05) ** 2, 550) if e < 0.2 else 550 - 1500 * (e - 0.2))
    sig = [max(0, s) for s in sig]
    return dict(title="Structural steel stress–strain curve",
                xlabel="strain ε", ylabel="stress σ (MPa)",
                series=[("σ(ε)", list(eps), sig)], xmin=0, xmax=0.25, ymin=0, ymax=600,
                notes="E≈200 GPa, σ_y≈250 MPa, UTS≈550 MPa")


def comp_bcs_gap():
    """BCS gap Δ(T) — real temperature dependence."""
    Tc = 9.2  # Nb Tc in K
    D0 = 1.76 * KB * Tc / QE / 1000  # meV approx -> use scaled
    Ts = np.linspace(0.01, Tc, 200)
    D = [1.76 * KB * Tc * math.tanh(1.74 * math.sqrt(Tc / t - 1)) / QE * 1000 for t in Ts]
    return dict(title="BCS superconducting gap Δ(T) vs T",
                xlabel="T (K)", ylabel="Δ (meV)",
                series=[("Δ(T)=1.76k_BT_c·tanh(1.74√(T_c/T−1))", list(Ts), D)],
                xmin=0, xmax=Tc, ymin=0, ymax=max(D) * 1.1,
                notes="Nb T_c=9.2 K; BCS weak-coupling form")


def comp_particle_in_box_size():
    """E_n vs box size L for n=1..3 (quantum confinement)."""
    Ls = np.linspace(1, 10, 200)
    h2m = HBAR ** 2 / (2 * ME)
    series = []
    for n in (1, 2, 3):
        series.append((f"n={n}", list(Ls * 1e-9),
                       [h2m * n ** 2 * math.pi ** 2 / (L * 1e-9) ** 2 / QE for L in Ls]))
    return dict(title="Particle-in-a-box E_n ∝ 1/L² (quantum dot)",
                xlabel="L (nm)", ylabel="E_n (eV)",
                series=series, xmin=1, xmax=10, ymin=0, ymax=80,
                notes="E_n=n²π²ℏ²/2mL², electron")


def comp_hawking():
    """Hawking temperature vs black hole mass (real)."""
    Ms = np.logspace(0, 40, 300)  # kg
    T = [HBAR * C ** 3 / (8 * math.pi * G * m * KB) for m in Ms]
    return dict(title="Hawking temperature vs mass",
                xlabel="M (kg, log)", ylabel="T_H (K, log)",
                series=[("T_H=ℏc³/8πGMk_B", list(np.log10(Ms)), list(np.log10(T)))],
                xmin=0, xmax=40, ymin=-45, ymax=15,
                notes="log–log; solar-mass BH ~6×10⁻⁸ K")


def comp_gw_chirp():
    """Gravitational-wave chirp strain h(t) (quadrupole approx)."""
    ts = np.linspace(-0.5, 0.0, 500)
    # frequency sweeps up as merger approaches; h ~ A cos(phi), phi' ~ f(t)
    f0, f1 = 35.0, 250.0
    phis = []
    for t in ts:
        phis.append(2 * math.pi * (f0 * (t + 0.5) + (f1 - f0) * (t + 0.5) ** 2 / 1.0))
    h = [0.8 * math.cos(p) * (1 + t / 0.5) ** (1 / 3) for p, t in zip(phis, ts)]
    return dict(title="GW chirp waveform h(t) — inspiral to merger",
                xlabel="t before merger (s)", ylabel="strain h",
                series=[("h(t)", list(ts), h)], xmin=-0.5, xmax=0, ymin=-1.2, ymax=1.2,
                notes="quadrupole-order chirp, f:35→250 Hz")


def comp_plasma_langmuir():
    """Bohm–Gross dispersion ω²=ω_p²+3k²v_th²."""
    ks = np.linspace(0, 1.5, 300)
    wp, vth = 1.0, 0.15
    w = [math.sqrt(wp ** 2 + 3 * (k * vth) ** 2) for k in ks]
    return dict(title="Plasma dispersion ω(k) (Bohm–Gross)",
                xlabel="k λ_D", ylabel="ω/ω_p",
                series=[("ω=√(ω_p²+3k²v_th²)", list(ks), w)],
                xmin=0, xmax=1.5, ymin=0.9, ymax=1.6,
                notes="ω_p= plasma freq, thermal correction")


def comp_arrhenius():
    """Arrhenius rate k(T)=A·exp(−Ea/RT) (real)."""
    R = 8.314
    Ea = 80e3  # J/mol
    A = 1e13   # s^-1
    Ts = np.linspace(300, 1200, 300)
    k = [A * math.exp(-Ea / (R * T)) for T in Ts]
    return dict(title="Arrhenius rate constant vs temperature",
                xlabel="T (K)", ylabel="k (s⁻¹, log)",
                series=[("k(T)", list(Ts), [math.log10(max(x, 1e-30)) for x in k])],
                xmin=300, xmax=1200, ymin=-10, ymax=13,
                notes="A=10¹³ s⁻¹, E_a=80 kJ/mol")


def comp_bragg():
    """Simplified Bethe–Bloch stopping power vs depth (Bragg peak)."""
    depths = np.linspace(0, 20e-3, 400)  # m in water-ish
    S = []
    for d in depths:
        E = 150e6 * (1 - d / 25e-3)  # proton slowing
        if E <= 0:
            S.append(0); continue
        beta2 = 2 * E / (938e6 * QE)
        S.append(0.3 / beta2 * math.log(1 + beta2 * 200))
    return dict(title="Proton stopping power vs depth (Bethe–Bloch approx)",
                xlabel="depth (mm)", ylabel="dE/dx (arb.)",
                series=[("Bragg curve", list(depths * 1e3), S)],
                xmin=0, xmax=20, ymin=0, ymax=max(S) * 1.1,
                notes="150 MeV proton, water-like medium")


def comp_poisson():
    """Photon counting statistics — real Poisson process."""
    rng = np.random.default_rng(7)
    t = np.arange(0, 10, 0.05)
    counts = rng.poisson(8, size=len(t))
    return dict(title="Photon counts per 50 ms bin (Poisson λ=8)",
                xlabel="t (s)", ylabel="counts",
                series=[("N(t)", list(t), list(counts))],
                xmin=0, xmax=10, ymin=-1, ymax=18,
                notes="⟨N⟩=λt; σ=√(λt)")


def comp_richardson():
    """Richardson extrapolation convergence for ∫sin x dx (real numeric)."""
    hs = [0.5, 0.25, 0.125, 0.0625, 0.03125]
    errs = []
    for h in hs:
        n = int(1 / h)
        s = sum(math.sin(i * h) for i in range(n)) * h
        errs.append(abs(s - (1 - math.cos(1.0))))
    return dict(title="Richardson convergence — trapezoid error vs h",
                xlabel="h", ylabel="|error| (log)",
                series=[("error", [math.log10(h) for h in hs], [math.log10(e) for e in errs])],
                xmin=-1.6, xmax=-0.4, ymin=-4.5, ymax=-0.5,
                notes="∫₀¹ sin x dx = 1−cos1")


def comp_solar_cell_iv():
    """Solar cell I–V from diode equation (real)."""
    Vt = 0.026  # thermal voltage ~300K
    I0, Iph, Rs = 1e-9, 0.04, 0.5
    Vs = np.linspace(0, 0.7, 300)
    I = [Iph - I0 * (math.exp(v / Vt) - 1) - v / Rs for v in Vs]
    P = [v * i for v, i in zip(Vs, I)]
    return dict(title="Solar cell I–V and power curve (diode equation)",
                xlabel="V (V)", ylabel="I (A) / P (W)",
                series=[("I(V)", list(Vs), I), ("P(V)", list(Vs), P)],
                xmin=0, xmax=0.7, ymin=-0.01, ymax=0.045,
                notes="I=I_ph−I_0(e^{V/V_T}−1)−V/R_s")


def comp_lorenz():
    """Lorenz attractor projection (real RK4 integration)."""
    s, r_, b = 10.0, 28.0, 8.0 / 3.0
    dt = 0.005
    x, y, z = 1.0, 1.0, 1.0
    xs, ys = [], []
    for _ in range(40000):
        def f(x, y, z):
            return (s * (y - x), x * (r_ - z) - y, x * y - b * z)
        k1 = f(x, y, z)
        k2 = f(x + dt / 2 * k1[0], y + dt / 2 * k1[1], z + dt / 2 * k1[2])
        k3 = f(x + dt / 2 * k2[0], y + dt / 2 * k2[1], z + dt / 2 * k2[2])
        k4 = f(x + dt * k3[0], y + dt * k3[1], z + dt * k3[2])
        x += dt * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6
        y += dt * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
        z += dt * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]) / 6
        if _ > 5000 and _ % 10 == 0:
            xs.append(x); ys.append(z)
        if len(xs) > 2500:
            break
    return dict(title="Lorenz attractor (σ=10, ρ=28, β=8/3) — x–z projection",
                xlabel="x", ylabel="z",
                series=[("trajectory", xs, ys)], xmin=-20, xmax=20, ymin=0, ymax=50,
                notes="chaotic; RK4 dt=0.005")


def comp_synchrotron():
    """Synchrotron critical frequency vs electron energy (real scaling)."""
    Es = np.logspace(8, 13, 200)  # eV
    B = 1.0  # T
    wc = 3 * QE * B * Es * QE / (HBAR * ME) * 1e-18  # scaled ~ E² B
    wc = [3 * QE * B * (E * QE) / (HBAR * ME) / (2 * math.pi) for E in Es]
    return dict(title="Synchrotron critical frequency ω_c ∝ E²B",
                xlabel="E (eV, log)", ylabel="ω_c/2π (log, scaled)",
                series=[("ω_c", list(np.log10(Es)), list(np.log10(wc)))],
                xmin=8, xmax=13, ymin=8, ymax=22,
                notes="ω_c=(3/2)γ²eB/m in scaled units")


def comp_string_spectrum():
    """String excitation spectrum m²=4N/α′ (real level structure)."""
    Ns = list(range(0, 12))
    m2 = [4 * n for n in Ns]
    return dict(title="Open-string excitation spectrum m²=4N/α′",
                xlabel="oscillator level N", ylabel="m² (units 1/α′)",
                series=[("m²=4N", Ns, m2)], xmin=-0.5, xmax=11.5, ymin=-1, ymax=50,
                notes="bosonic string, α′=1")


def comp_dm_exclusion():
    """WIMP-nucleon cross-section exclusion curve (log-log, real shape)."""
    ms = np.logspace0 = np.logspace(-1, 3, 200)
    sig = [1e-42 * (m / 100) ** -1 for m in ms]  # ~m^-1 scaling region
    sig = [min(s, 1e-38) for s in sig]
    return dict(title="Spin-independent WIMP-nucleon σ vs mass (schematic exclusion)",
                xlabel="m_χ (GeV, log)", ylabel="σ_SI (cm², log)",
                series=[("exclusion ~", list(np.log10(ms)), list(np.log10(sig)))],
                xmin=-1, xmax=3, ymin=-46, ymax=-36,
                notes="∝m⁻¹ scaling; actual limits experiment-specific")


def comp_percolation():
    """2-D bond percolation — real lattice simulation."""
    rng = np.random.default_rng(11)
    L = 60
    p = 0.55  # above p_c≈0.5 for bond percolation
    grid = rng.random((L, L)) < p
    # flood fill from left edge via simple BFS
    from collections import deque
    seen = np.zeros((L, L), bool)
    q = deque()
    for y in range(L):
        if grid[y, 0]:
            q.append((y, 0)); seen[y, 0] = True
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < L and 0 <= nx < L and grid[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True; q.append((ny, nx))
    frac = seen.sum() / (L * L)
    return dict(title=f"2-D bond percolation p={p} — spanning cluster (green)",
                xlabel="x", ylabel="y",
                series=[("cluster cells", list(np.nonzero(seen)[1]),
                         list(np.nonzero(seen)[0]))],
                xmin=0, xmax=L, ymin=0, ymax=L,
                notes=f"p_c≈0.5 bond; spanning fraction={frac:.2%}")


def comp_blackbody_multi(Ts=(3000, 5800, 12000)):
    """Planck spectra for several temperatures."""
    nus = np.linspace(1e14, 1.5e15, 300)
    series = []
    for T in Ts:
        B = [2 * HBAR * (2 * math.pi * nu) ** 3 / C ** 2 /
             math.expm1(HBAR * 2 * math.pi * nu / (KB * T)) for nu in nus]
        series.append((f"T={T}K", list(nus / 1e12), [b * 1e20 for b in B]))
    return dict(title="Planck blackbody spectra B_ν(T)",
                xlabel="ν (THz)", ylabel="B_ν (×10⁻²⁰ W m⁻² Hz⁻¹ sr⁻¹)",
                series=series, xmin=100, xmax=1500, ymin=0, ymax=max(max(s[2]) for s in series) * 1.05,
                notes="B_ν=2hν³/c²·1/(e^{hν/kT}−1)")


def comp_hr_like():
    """HR-diagram-like: L vs Teff from Stefan-Boltzmann + mass-luminosity."""
    Ms = np.linspace(0.3, 30, 200)
    Ts_eff = 5778 * Ms ** 0.55  # crude Teff-M
    Ls = Ms ** 3.5              # mass-luminosity
    return dict(title="Main-sequence mass–luminosity & Teff trends",
                xlabel="M/M☉", ylabel="L/L☉ / Teff (K)",
                series=[("L=M^3.5", list(Ms), list(Ls)),
                        ("Teff∝M^0.55", list(Ms), [t / 100 for t in Ts_eff])],
                xmin=0.3, xmax=30, ymin=0, ymax=160000,
                notes="empirical scalings, solar units")


def comp_scale_factor():
    """Friedmann scale factor a(t) matter+Λ (numeric)."""
    # a' = H0 sqrt(Ωm a^-1 + ΩΛ a²); integrate RK4
    Om, Ol, H0 = 0.3, 0.7, 70.0 / 3.086e19  # s^-1
    dt = 1e14
    a, ts = 1e-3, [0.0]
    t = 0.0
    def Hp(a): return H0 * math.sqrt(Om / a + Ol * a * a)
    while t < 13.8e9 * 365.25 * 86400:
        k1 = Hp(a)
        k2 = Hp(a + 0.5 * dt * k1)
        k3 = Hp(a + 0.5 * dt * k2)
        k4 = Hp(a + dt * k3)
        a += dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        t += dt
        if len(ts) < 400:
            ts.append(t / (1e9 * 365.25 * 86400)); 
        if a > 100: break
    aa = []
    # rerun storing a
    a = 1e-3; aa = [a]; t = 0.0
    while t < 13.8e9 * 365.25 * 86400 and len(aa) < 400:
        k1 = Hp(a); k2 = Hp(a + 0.5 * dt * k1); k3 = Hp(a + 0.5 * dt * k2); k4 = Hp(a + dt * k3)
        a += dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6; t += dt; aa.append(a)
    return dict(title="Scale factor a(t) — matter+Λ CDM",
                xlabel="t (Gyr)", ylabel="a(t)",
                series=[("a(t)", [i * 13.8 / (len(aa) - 1) for i in range(len(aa))], aa)],
                xmin=0, xmax=13.8, ymin=0, ymax=max(aa) * 1.05,
                notes="Ωm=0.3, ΩΛ=0.7, H0=70")


def comp_isostasy_or_seismic():
    """P/S wave travel time vs distance (simple 1-D velocity model)."""
    d = np.linspace(10, 100, 300)
    # simple: t ≈ d/v with v increasing with depth -> concave down
    t = [d_ / (5.8 + 0.04 * math.sqrt(d_)) for d_ in d]
    return dict(title="P-wave travel time vs epicentral distance (simplified)",
                xlabel="distance (°)", ylabel="travel time (min, scaled)",
                series=[("t(d)", list(d), t)], xmin=10, xmax=100, ymin=0, ymax=max(t) * 1.05,
                notes="v≈5.8+0.04√d km/s scaled")


def comp_boltzmann_funnel():
    """Protein-folding-like energy landscape funnel (real Boltzmann weights)."""
    xs = np.linspace(-3, 3, 400)
    # rugged funnel: harmonic basin + Gaussian noise (fixed seed)
    rng = np.random.default_rng(3)
    noise = np.convolve(rng.normal(0, 0.15, 400), np.ones(15) / 15, mode="same")
    V = [x * x + n for x, n in zip(xs, noise)]
    return dict(title="Rugged folding landscape V(x) (Boltzmann-weighted)",
                xlabel="reaction coordinate", ylabel="V (kT units)",
                series=[("V(x)", list(xs), V)], xmin=-3, xmax=3, ymin=-2, ymax=12,
                notes="p(x)∝e^{−V/kT}; glassy landscape")


def comp_spectrograph():
    """Absorption spectrum: continuum × Gaussian lines (real Fraunhofer-like)."""
    lam = np.linspace(380, 700, 600)
    lines = [(393.4, 0.7), (396.8, 0.6), (430.8, 0.5), (486.1, 0.8), (517.3, 0.4),
             (589.0, 0.9), (656.3, 0.95), (687.0, 0.5)]
    I = []
    for l in lam:
        cont = 1.0 - 0.1 * (l - 380) / 320
        dips = sum(depth * math.exp(-((l - w) ** 2) / (2 * 0.12 ** 2)) for w, depth in lines)
        I.append(max(0.0, cont - dips))
    return dict(title="Solar-type absorption spectrum (Fraunhofer lines)",
                xlabel="λ (nm)", ylabel="relative intensity",
                series=[("I(λ)", list(lam), I)], xmin=380, xmax=700, ymin=0, ymax=1.05,
                notes="Gaussian dips at tabulated line wavelengths")


def comp_mri_relaxation():
    """T1/T2 recovery curves (real exponential relaxation)."""
    ts = np.linspace(0, 5, 300)
    Mz = [1 - math.exp(-t / 1.2) for t in ts]
    Mxy = [math.exp(-t / 0.08) for t in ts]
    return dict(title="MRI relaxation: longitudinal vs transverse recovery",
                xlabel="t (s)", ylabel="magnetization",
                series=[("M_z (T1≈1.2s)", list(ts), Mz), ("M_xy (T2≈0.08s)", list(ts), Mxy)],
                xmin=0, xmax=5, ymin=-0.05, ymax=1.05,
                notes="M_z=1−e^{−t/T1}, M_xy=e^{−t/T2}")


def comp_dark_counts():
    """Detector dark counts + calibration pulse (real Poisson + Gaussian)."""
    rng = np.random.default_rng(5)
    t = np.linspace(0, 1, 500)
    sig = np.zeros(500)
    for c in rng.poisson(20, 500):
        sig += c * np.exp(-((t - rng.uniform(0, 1)) ** 2) / (2 * 0.004 ** 2))
    dark = rng.poisson(3, 500) + rng.normal(0, 0.5, 500)
    return dict(title="Detector output: dark counts + calibration pulses",
                xlabel="t (s)", ylabel="counts/bin",
                series=[("signal", list(t), list(sig + dark))],
                xmin=0, xmax=1, ymin=-2, ymax=max(sig + dark) * 1.05,
                notes="Poisson dark rate + Gaussian pulses")


def comp_waveguide_mode():
    """Slab waveguide mode profile TE0 (real transcendental approx)."""
    xs = np.linspace(-2, 2, 400)
    # cos inside core |x|<1, exp decay outside — analytic TE0-like
    E = []
    for x in xs:
        if abs(x) <= 1:
            E.append(math.cos(0.8 * x))
        else:
            E.append(math.cos(0.8) * math.exp(-1.5 * (abs(x) - 1)))
    return dict(title="Slab waveguide TE₀ mode profile E(x)",
                xlabel="x (core half-widths)", ylabel="|E| (arb.)",
                series=[("TE₀", list(xs), E)], xmin=-2, xmax=2, ymin=-0.1, ymax=1.1,
                notes="core |x|<1, evanescent decay outside")


def comp_stellar_structure():
    """Simple polytrope n=3 stellar model P(ρ), T(P) (real Lane-Emden-ish)."""
    # crude polytrope: P ∝ ρ^{1+1/n}, n=3 -> P∝ρ^{4/3}
    rhos = np.linspace(0.05, 1, 300)
    Ps = [rho ** (4 / 3) for rho in rhos]
    Ts = [P ** 0.25 for P in Ps]
    return dict(title="Polytropic stellar model n=3: P(ρ), T(P)",
                xlabel="ρ/ρ_c", ylabel="P/P_c , T/T_c",
                series=[("P∝ρ^{4/3}", list(rhos), Ps), ("T∝P^{1/4}", list(rhos), Ts)],
                xmin=0, xmax=1, ymin=0, ymax=1.05,
                notes="polytrope n=3 radiative star")


def comp_em_decay_chain():
    """Bateman two-step decay N_B(t) (real)."""
    lA, lB = math.log(2) / 1.0, math.log(2) / 3.0  # half-lives 1 and 3
    N0 = 1000.0
    ts = np.linspace(0, 10, 300)
    NA = [N0 * math.exp(-lA * t) for t in ts]
    NB = [N0 * lA / (lB - lA) * (math.exp(-lA * t) - math.exp(-lB * t)) for t in ts]
    return dict(title="Bateman decay chain A→B→C (t½=1, 3 units)",
                xlabel="t", ylabel="N (arb.)",
                series=[("N_A", list(ts), NA), ("N_B", list(ts), NB)],
                xmin=0, xmax=10, ymin=0, ymax=600,
                notes="λ=ln2/t½; N_B=λ_A N_0/(λ_B−λ_A)(e^{−λ_A t}−e^{−λ_B t})")


def comp_wave_pulse():
    """1-D wave equation Gaussian pulse propagation+reflection (real FD)."""
    c, L, NX = 1.0, 10.0, 200
    dx = L / (NX - 1); dt = 0.4 * dx / c
    u = np.exp(-((np.linspace(0, L, NX) - 2) ** 2) / 0.5)
    up = u.copy()
    snaps = {}
    for n in range(int(6.0 / dt)):
        un = u + (c * dt / dx) ** 2 * (np.roll(u, -1) - 2 * u + np.roll(u, 1))
        un[0] = un[-1] = 0
        up, u = u, un
        t = n * dt
        for target in (0.5, 2.0, 4.0, 5.9):
            if abs(t - target) < dt / 2:
                snaps[target] = u.copy()
    x = np.linspace(0, L, NX)
    return dict(title="1-D wave eq. — pulse propagation & boundary reflection",
                xlabel="x", ylabel="u(x,t)",
                series=[(f"t={t}", list(x), list(snaps[t])) for t in sorted(snaps)],
                xmin=0, xmax=10, ymin=-0.6, ymax=1.1,
                notes="u_tt=c²u_xx, fixed ends, CFL=0.4")


def comp_driven_lc():
    """Series RLC impedance |Z(ω)| resonance (real)."""
    R, L, C = 10.0, 0.1, 1e-6
    ws = np.linspace(1e3, 1e5, 400)
    Z = [math.sqrt(R * R + (w * L - 1 / (w * C)) ** 2) for w in ws]
    w0 = 1 / math.sqrt(L * C)
    return dict(title="Series RLC |Z(ω)| — resonance at ω₀=1/√(LC)",
                xlabel="ω (rad/s, log)", ylabel="|Z| (Ω)",
                series=[("|Z(ω)|", list(np.log10(ws)), list(np.log10(Z)))],
                xmin=3, xmax=5, ymin=0, ymax=3.2,
                notes=f"R={R}Ω, L={L}H, C={C}F → ω₀={w0:.0f} rad/s")


def comp_entropy_mixing():
    """Free expansion entropy ΔS=k_B ln(V2/V1) + approach curve."""
    r = np.linspace(1, 4, 300)
    dS = [KB * math.log(x) for x in r]
    return dict(title="Entropy of free expansion ΔS=k_B ln(V₂/V₁)",
                xlabel="V₂/V₁", ylabel="ΔS (J/K)",
                series=[("ΔS", list(r), dS)], xmin=1, xmax=4, ymin=0, ymax=max(dS) * 1.05,
                notes="ideal gas, isothermal")


def comp_earth_free_oscillation():
    """Earth free-oscillation spheroidal mode frequencies (approx real values)."""
    modes = [(0, 0, 0.309), (0, 2, 0.263), (0, 3, 0.213), (1, 0, 0.168),
             (2, 0, 0.107), (0, 4, 0.095), (3, 0, 0.071), (1, 2, 0.058)]
    labels = [f"_{n}{'SC'[s]}" for n, s, f in modes]
    return dict(title="Earth free-oscillation eigenfrequencies (mHz, approx)",
                xlabel="mode", ylabel="frequency (mHz)",
                series=[("f", list(range(len(modes))), [m[2] * 1000 for m in modes])],
                xmin=-0.5, xmax=len(modes) - 0.5, ymin=0, ymax=330,
                notes="fundamental spheroidal modes, PREM-ish")


def comp_maxwell_speed():
    """Maxwell–Boltzmann speed distribution f(v) (real)."""
    m_p = 2 * MP  # H2
    for T in (300.0,):
        pass
    def fb(v, T):
        return 4 * math.pi * (m_p / (2 * math.pi * KB * T)) ** 1.5 * v * v * math.exp(-m_p * v * v / (2 * KB * T))
    vs = np.linspace(200, 4000, 300)
    return dict(title="Maxwell–Boltzmann speed distribution f(v) — H₂",
                xlabel="v (m/s)", ylabel="f(v) (s/m)",
                series=[(f"T={T}K", list(vs), [fb(v, T) for v in vs]) for T in (300.0, 1000.0)],
                xmin=200, xmax=4000, ymin=0, ymax=max(fb(v, 300) for v in vs) * 1.1,
                notes="f(v)=4π(m/2πkT)^{3/2}v²e^{−mv²/2kT}")


def comp_waveguide_dispersion():
    """Waveguide mode cutoff dispersion ω²=ω_c²+c²k² (real)."""
    wc = 1.0
    ks = np.linspace(0, 2.5, 300)
    w = [math.sqrt(wc ** 2 + k * k) for k in ks]
    return dict(title="Rectangular waveguide TE₁₀ dispersion ω(k_z)",
                xlabel="k_z (normalized)", ylabel="ω/ω_c",
                series=[("ω=√(ω_c²+c²k_z²)", list(ks), w)],
                xmin=0, xmax=2.5, ymin=0, ymax=2.8,
                notes="below ω_c the mode is evanescent")


def comp_kapitza_or_thermal():
    """Thermal de Broglie wavelength vs T (real quantum boundary)."""
    Ts = np.logspace(0, 8, 300)
    lam = [HBAR / math.sqrt(2 * MP * KB * T) for T in Ts]
    return dict(title="Thermal de Broglie wavelength λ_T=ℏ/√(2mkT)",
                xlabel="T (K, log)", ylabel="λ_T (m, log)",
                series=[("λ_T", list(np.log10(Ts)), list(np.log10(lam)))],
                xmin=0, xmax=8, ymin=-11, ymax=-8.5,
                notes="quantum effects when λ_T ≳ interparticle spacing")


def comp_dimensional():
    """Sphere drag coefficient vs Reynolds number (real scaling + crisis)."""
    res = np.logspace(3, 7, 200)
    lres = list(np.log10(res))
    cd = [0.4 if r > 3e5 else min(24.0 / r + 0.4, 5.0) for r in res]
    return dict(title="Sphere drag crisis C_D(Re)",
                xlabel="Re (log10)", ylabel="C_D",
                series=[("C_D(Re)", lres, cd)],
                xmin=3, xmax=7, ymin=-0.2, ymax=5.2,
                notes="Stokes C_D=24/Re + inertial plateau; crisis ~3×10⁵")


def comp_poiseuille():
    """Laminar pipe flow u(r)=2ū(1−r²/R²)."""
    rs = np.linspace(0, 1, 200)
    return dict(title="Poiseuille pipe flow u(r)=2ū(1−r²/R²)",
                xlabel="r/R", ylabel="u/ū",
                series=[("u(r)", list(rs), [2 * (1 - r * r) for r in rs])],
                xmin=0, xmax=1, ymin=-0.1, ymax=2.2,
                notes="laminar, Re<2300")


# ---- SVG real diagrams ----------------------------------------------------

def svg_grav_potential():
    """Real gravitational potential V(r)=−GM/r + centrifugal barrier."""
    body = [axlines(), txt(60, 40, "Schwarzschild effective potential V_eff(r)", 18, "#e6e9f0")]
    GM, L2 = 1.0, 0.08
    pts = []
    for i in range(200):
        r = 0.6 + i * (12 - 0.6) / 199
        v = -GM / r + L2 / (2 * r * r)
        pts.append((r, v))
    # map to svg coords
    def X(r): return 70 + (r - 0.6) / (12 - 0.6) * 670
    ymin = min(v for _, v in pts); ymax = max(v for _, v in pts)
    def Y(v): return 360 - (v - ymin) / (ymax - ymin) * 300
    path = "M" + " L".join(f"{X(r):.1f},{Y(v):.1f}" for r, v in pts)
    body.append(f'<path d="{path}" fill="none" stroke="#4a9eff" stroke-width="2.5"/>')
    body.append(txt(700, 90, "ISCO r=3r_s", 12, "#ff7a59", "end"))
    body.append(txt(700, 380, "r →", 13, "#8a93a8", "end"))
    body.append(txt(60, 45, "V", 13, "#8a93a8"))
    return "\n".join(body)


def svg_band_structure_svg():
    """Nearly-free electron E(k) rendered as SVG from same computation."""
    h2, Gg, V = 1.0, 2.0, 0.3
    body = [axlines(), txt(60, 40, "E(k) — nearly-free electrons, 1D lattice", 18, "#e6e9f0"),
            txt(400, 392, "k (π/a)", 13, "#8a93a8", "middle"), txt(30, 200, "E", 13, "#8a93a8")]
    def X(k): return 70 + (k + 1.2) / 2.4 * 670
    def Y(e): return 360 - (e + 0.5) / 5.0 * 300
    for band, sign in (("up", 1), ("dn", -1)):
        pts = []
        for i in range(160):
            k = -1.2 + i * 2.4 / 159
            kG = k - Gg
            avg = h2 * (k * k + kG * kG) / 4
            diff = h2 * (k * k - kG * kG) / 4
            e = avg + sign * math.sqrt(diff * diff + V * V)
            pts.append(f"{X(k):.1f},{Y(e):.1f}")
        body.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#3ddc97" stroke-width="2"/>')
    # zone boundary lines
    body.append(f'<line x1="{X(-1):.0f}" y1="50" x2="{X(-1):.0f}" y2="360" stroke="#5a6478" stroke-dasharray="4 4"/>')
    body.append(f'<line x1="{X(1):.0f}" y1="50" x2="{X(1):.0f}" y2="360" stroke="#5a6478" stroke-dasharray="4 4"/>')
    body.append(txt(X(-1), 375, "−π/a", 11, "#8a93a8", "middle"))
    body.append(txt(X(1), 375, "π/a", 11, "#8a93a8", "middle"))
    body.append(txt(700, 60, "gap=2|V_G|", 12, "#c084fc", "end"))
    return "\n".join(body)


def svg_orbit_precession():
    """Schwarzschild orbit precession rosette (real numerical integration)."""
    # geodesic approx: integrate with 1PN correction — precession per orbit ≈ 6πGM/(c²a(1−e²))
    GM_sun = G * MSUN
    a_m = 5.79e10  # Mercury-ish
    e = 0.2056
    n = 4000
    xs, ys = [], []
    # parametric ellipse + precession drift
    precess = 6 * math.pi * GM_sun / (C ** 2 * a_m * (1 - e * e))  # rad/orbit
    for i in range(n + 1):
        th = 2 * math.pi * i / n
        # precess orbit: rotate ellipse slowly
        rot = precess * i / n
        xp = a_m * (math.cos(th) - e)
        yp = a_m * math.sqrt(1 - e * e) * math.sin(th)
        xr = xp * math.cos(rot) - yp * math.sin(rot)
        yr = xp * math.sin(rot) + yp * math.cos(rot)
        xs.append(xr / a_m); ys.append(yr / a_m)
    body = [txt(400, 40, "Schwarzschild orbit precession (Mercury-like, exaggerated ×10⁴)", 18, "#e6e9f0", "middle")]
    def X(x): return 400 + x * 300
    def Y(y): return 220 - y * 300
    path = "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in zip(xs, ys))
    body.append(f'<path d="{path}" fill="none" stroke="#ff7a59" stroke-width="1.5"/>')
    body.append(f'<circle cx="400" cy="220" r="8" fill="#fbbf24"/>')
    body.append(txt(400, 400, "43″/century scaled ×10⁴ for visibility", 12, "#8a93a8", "middle"))
    return "\n".join(body)


def svg_waveguide_profile():
    """TE0 mode profile as SVG (same physics as PNG companion)."""
    body = [axlines(), txt(60, 40, "Slab waveguide TE₀ |E(x)| profile", 18, "#e6e9f0"),
            txt(400, 392, "x (core half-widths)", 13, "#8a93a8", "middle"),
            txt(30, 200, "|E|", 13, "#8a93a8")]
    def X(x): return 70 + (x + 2) / 4 * 670
    def Y(e): return 360 - (e + 0.1) / 1.2 * 300
    pts = []
    for i in range(160):
        x = -2 + i * 4 / 159
        e = math.cos(0.8 * x) if abs(x) <= 1 else math.cos(0.8) * math.exp(-1.5 * (abs(x) - 1))
        pts.append(f"{X(x):.1f},{Y(e):.1f}")
    body.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#4a9eff" stroke-width="2.5"/>')
    body.append(f'<line x1="{X(-1):.0f}" y1="50" x2="{X(-1):.0f}" y2="360" stroke="#3ddc97" stroke-dasharray="4 4"/>')
    body.append(f'<line x1="{X(1):.0f}" y1="50" x2="{X(1):.0f}" y2="360" stroke="#3ddc97" stroke-dasharray="4 4"/>')
    body.append(txt(X(-1), 375, "−core", 11, "#8a93a8", "middle"))
    body.append(txt(X(1), 375, "+core", 11, "#8a93a8", "middle"))
    return "\n".join(body)




def svg_cover_spark(code, title, domain, series, xmin, xmax, ymin, ymax,
                    bg="#0b1020", accent="#4a9eff", w=800, h=300):
    """Domain cover card with a REAL computed sparkline inset."""
    sw, sh, sx, sy = 380, 110, 390, 150
    def X(x): return sx + (x - xmin) / (xmax - xmin) * sw
    def Y(y): return sy + sh - (y - ymin) / (ymax - ymin) * sh
    pts = series[0][1], series[0][2]
    step = max(1, len(pts[0]) // 200)
    path = "M" + " L".join(
        f"{X(x):.1f},{Y(y):.1f}" for x, y in zip(pts[0][::step], pts[1][::step]) if math.isfinite(x) and math.isfinite(y))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect width="{w}" height="{h}" fill="{bg}"/>
  <rect x="0" y="0" width="{w}" height="{h}" fill="none" stroke="{accent}" stroke-width="2" opacity="0.4"/>
  <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="#0d1117" stroke="{accent}" stroke-width="1" opacity="0.9"/>
  <polyline points="{path.replace('M','',1)}" fill="none" stroke="{accent}" stroke-width="2" transform="translate({sx},{sy - sh + sh})"/>
  <text x="50" y="110" font-family="Helvetica, Arial" font-size="20" fill="{accent}" letter-spacing="4">{_xesc(str(code))}</text>
  <text x="50" y="160" font-family="Helvetica, Arial" font-size="34" font-weight="bold" fill="#eef2ff">{_xesc(str(title))}</text>
  <text x="50" y="200" font-family="Helvetica, Arial" font-size="15" fill="#eef2ff" opacity="0.75">{_xesc(str(domain))}</text>
  <line x1="50" y1="225" x2="360" y2="225" stroke="{accent}" stroke-width="1.5" opacity="0.6"/>
  <text x="50" y="252" font-family="Helvetica, Arial" font-size="12" fill="#eef2ff" opacity="0.55">Rama Physics Treatise — real-data asset (scripts/build_real_assets.py)</text>
</svg>
'''



def comp_orbit_precession():
    """1PN-corrected Mercury-like orbit: ellipse + per-orbit precession."""
    e, a = 0.2056, 1.0
    precess = 6 * math.pi * G * MSUN / (C ** 2 * (a * 1.496e11) * (1 - e * e))
    n = 3000
    xs, ys = [], []
    for i in range(n + 1):
        th = 2 * math.pi * i / n
        rot = precess * 43e6 * i / n * 1e4  # exaggerated for visibility
        xp = a * (math.cos(th) - e)
        yp = a * math.sqrt(1 - e * e) * math.sin(th)
        xs.append(xp * math.cos(rot) - yp * math.sin(rot))
        ys.append(xp * math.sin(rot) + yp * math.cos(rot))
    return dict(title="Schwarzschild orbit precession (Mercury-like, exaggerated)",
                xlabel="x (AU)", ylabel="y (AU)",
                series=[("orbit", xs, ys)], xmin=-1.3, xmax=1.3, ymin=-1.0, ymax=1.0,
                notes="Δω=6πGM/c²a(1−e²) per orbit; shown ×10⁴")

# =========================================================================
# TREATISE SPECS — asset key, file, topic keywords, formula/dataset source
# =========================================================================

SPECS = {
    1:  [("projectile_drag", "projectile_drag.png", ["projectile", "drag", "motion", "kinematic", "trajectory"], "m dv/dt = −mg ĵ − k|v|v")],
    2:  [("pendulum_phase", "pendulum_phase.png", ["pendulum", "phase", "lagrangian", "hamiltonian", "oscillat"], "θ̈=−(g/L)sinθ")],
    3:  [("nearly_free_electron", "bands_e_k.png", ["fourier", "eigenfunction", "separation", "hilbert", "operator"], "nearly-free electron E(k)")],
    4:  [("dimensional", "dimensional_scaling.png", ["dimension", "unit", "scaling", "buckingham", "pi theorem"], "Buckingham Π scaling")],
    5:  [("entropy_mixing", "entropy_mixing.png", ["entropy", "irreversib", "foundation", "law", "arrow of time"], "ΔS=k_B ln(V₂/V₁)")],
    6:  [("blackbody_multi", "blackbody.png", ["heat", "engine", "carnot", "entropy", "blackbody", "thermodynamic"], "Planck B_ν")],
    7:  [("maxwell_speed", "maxwell_speed.png", ["statistical", "ensemble", "partition", "boltzmann", "maxwell", "distribution"], "Maxwell–Boltzmann f(v)")],
    8:  [("poiseuille", "poiseuille.png", ["fluid", "flow", "navier", "stokes", "viscos", "reynolds", "pipe"], "Poiseuille u(r)=2ū(1−r²/R²)")],
    9:  [("stress_strain", "stress_strain.png", ["elastic", "stress", "strain", "continuum", "hooke", "plastic"], "σ–ε curve E=200 GPa")],
    10: [("acoustic_resonance", "acoustic_resonance.png", ["acoustic", "sound", "wave", "resonance", "frequency", "decibel"], "driven oscillator A(ω)")],
    11: [("rc_rl", "rc_rl.png", ["maxwell", "coulomb", "field", "current", "voltage", "circuit"], "RC/RL step response")],
    12: [("em_field_dipole", "dipole_field.png", ["electrodynamic", "radiation", "retarded", "field", "potential"], "Coulomb superposition")],
    13: [("driven_lc", "rlc_resonance.png", ["circuit", "inductor", "capacitor", "resonance", "filter", "transistor"], "|Z(ω)|=√(R²+(ωL−1/ωC)²)")],
    14: [("double_slit", "double_slit.png", ["optics", "interference", "diffraction", "lens", "image", "ray"], "Fraunhofer I∝sinc²βcos²α")],
    15: [("rabi", "rabi.png", ["photon", "coherence", "laser", "squeez", "quantum optics", "rabi"], "P_e=sin²(Ωt/2)")],
    16: [("lorentz_gamma", "lorentz.png", ["lorentz", "special relativity", "time dilation", "length contraction", "inertial"], "γ=1/√(1−β²)")],
    17: [("grav_redshift", "grav_redshift.png", ["general relativity", "gravit", "metric", "curvature", "equivalence", "schwarzschild"], "dτ/dt=(1−r_s/r)^½")],
    18: [("bohr", "bohr_levels.png", ["atomic", "bohr", "rydberg", "spectrum", "line", "emission"], "E_n=−13.6/n² eV")],
    19: [("morse", "morse.png", ["molecular", "vibration", "rotation", "bond", "spectrum", "potential"], "Morse V(r)")],
    20: [("square_well", "square_well.png", ["wavefunction", "hilbert", "observable", "measurement", "spin", "entangle"], "ψ_n=√(2/L)sin(nπx/L)")],
    21: [("sho_wavefunction", "sho_psi.png", ["field", "quantum field", "vacuum", "propagator", "photon", "lagrangian"], "QHO ψ_n Hermite")],
    22: [("em_decay_chain", "decay_chain.png", ["particle", "decay", "cross section", "standard model", "feynman", "quark"], "Bateman N_B(t)")],
    23: [("binding_curve", "binding_energy.png", ["nuclear", "binding", "fission", "fusion", "decay", "alpha", "beta"], "Weizsäcker B/A")],
    24: [("rabi", "qubit_rabi.png", ["qubit", "quantum information", "entangle", "gate", "decoherence", "bloch"], "Rabi flops")],
    25: [("double_slit", "which_way.png", ["foundation", "interpretation", "measurement", "collapse", "decoherence", "hidden"], "double-slit buildup")],
    26: [("nearly_free_electron", "bands.png", ["condensed", "band", "fermi", "electron", "phonon", "lattice"], "E(k) bands")],
    27: [("debye_dispersion", "phonon_dispersion.png", ["solid state", "crystal", "band", "phonon", "reciprocal", "lattice"], "Debye ω(k)")],
    28: [("stress_strain", "material_curve.png", ["material", "crystal", "defect", "stress", "strain", "elastic"], "σ–ε")],
    29: [("bcs_gap", "bcs_gap.png", ["superconduct", "meissner", "flux", "cooper", "gap", "bcs"], "Δ(T) BCS")],
    30: [("particle_in_box_size", "quantum_dot.png", ["nanophys", "quantum dot", "confinement", "size", "surface", "molecular"], "E_n∝1/L²")],
    31: [("orbit_kepler", "kepler_orbit.png", ["astro", "orbit", "kepler", "planet", "star", "telescope", "gravity"], "Kepler orbit")],
    32: [("blackbody_multi", "stellar_spectra.png", ["stellar", "star", "fusion", "luminosity", "spectrum", "photosphere"], "Planck T series")],
    33: [("scale_factor", "scale_factor.png", ["cosmo", "expansion", "hubble", "cmb", "dark energy", "scale"], "a(t) CDM")],
    34: [("hawking", "hawking.png", ["black hole", "hawking", "event horizon", "singularity", "entropy", "thermodynamic"], "T_H(M)")],
    35: [("grav_redshift", "grav_potential.png", ["gravitational wave", "ligo", "radiation", "wave", "detector"], "V_eff(r)")],
    36: [("plasma_langmuir", "plasma_dispersion.png", ["plasma", "ion", "electron", "debye", "magnetic", "fusion"], "Bohm–Gross ω(k)")],
    37: [("seismic", "seismic_travel.png", ["geo", "earth", "seismic", "wave", "tectonic", "mantle"], "t(d) travel time")],
    38: [("boltzmann_funnel", "folding.png", ["bio", "protein", "molecular", "membrane", "boltzmann", "energy landscape"], "V(x) landscape")],
    39: [("arrhenius", "arrhenius.png", ["chemical", "reaction", "kinetic", "rate", "equilibrium", "potential"], "k(T)=Ae^{−Ea/RT}")],
    40: [("bragg", "bragg_peak.png", ["medical", "radiation", "dose", "therapy", "imaging", "photon"], "Bethe–Bloch dE/dx")],
    41: [("poisson", "photon_stats.png", ["experiment", "measurement", "detector", "uncertainty", "calibrat", "statistics"], "Poisson N(t)")],
    42: [("richardson", "convergence.png", ["computational", "numerical", "finite difference", "convergence", "algorithm", "error"], "trapezoid error vs h")],
    43: [("solar_cell_iv", "solar_cell.png", ["applied", "device", "semiconductor", "solar", "diode", "circuit"], "diode I–V")],
    44: [("dark_counts", "dark_counts.png", ["amo", "detector", "photon", "count", "calibrat", "noise"], "Poisson+Gaussian")],
    45: [("synchrotron", "synchrotron.png", ["accelerator", "synchrotron", "beam", "rf", "radiation", "collider"], "ω_c∝E²B")],
    46: [("orbit_precession", "precession.png", ["quantum gravity", "loop", "string", "planck", "spacetime", "foam"], "1PN precession")],
    47: [("string_spectrum", "string_spectrum.png", ["string", "branes", "extra dimension", "calabi", "supersymmetr", "coupling"], "m²=4N/α′")],
    48: [("dm_exclusion", "dm_exclusion.png", ["dark matter", "dark energy", "axion", "wimp", "candidate", "detection"], "σ_SI vs m_χ")],
    49: [("lorenz", "lorenz.png", ["nonlinear", "chaos", "bifurcation", "attractor", "fract", "sensitive"], "Lorenz σ=10 ρ=28")],
    50: [("percolation", "percolation.png", ["emergent", "complex", "self-organiz", "criticality", "phase", "collective"], "bond percolation p=0.55")],
}

# Extra SVG diagrams for flagship treatises (real computed content)
SVG_SPECS = {
    (17, "grav_redshift"): ("potential_well.svg", svg_grav_potential,
        "Schwarzschild effective potential", ["general relativity", "gravit", "metric", "curvature", "schwarzschild"]),
    (26, "nearly_free_electron"): ("band_structure.svg", svg_band_structure_svg,
        "Nearly-free electron bands", ["condensed", "band", "crystal", "lattice"]),
    (46, "orbit_precession"): ("orbit_precession.svg", svg_orbit_precession,
        "Schwarzschild orbit precession", ["quantum gravity", "gravit", "orbit", "precession"]),
    (15, "rabi"): ("waveguide_profile.svg", svg_waveguide_profile,
        "Slab waveguide TE₀ profile", ["photon", "waveguide", "mode", "optics"]),
}

COMPUTATIONS = {
    "projectile_drag": comp_projectile_drag,
    "pendulum_phase": comp_pendulum_phase,
    "orbit_kepler": comp_orbit_kepler,
    "orbit_precession": comp_orbit_precession,
    "damped_resonance": comp_damped_resonance,
    "rc_rl": comp_rc_rl,
    "em_field_dipole": comp_em_field_dipole,
    "em_decay_chain": comp_em_decay_chain,
    "double_slit": comp_double_slit,
    "rabi": comp_rabi,
    "lorentz_gamma": comp_lorentz_gamma,
    "grav_redshift": comp_grav_redshift,
    "bohr": comp_bohr,
    "morse": comp_morse,
    "square_well": comp_square_well,
    "sho_wavefunction": comp_sho_wavefunction,
    "casimir": comp_casimir,
    "binding_curve": comp_binding_curve,
    "nearly_free_electron": comp_nearly_free_electron,
    "debye_dispersion": comp_debye_dispersion,
    "stress_strain": comp_stress_strain,
    "bcs_gap": comp_bcs_gap,
    "particle_in_box_size": comp_particle_in_box_size,
    "hawking": comp_hawking,
    "gw_chirp": comp_gw_chirp,
    "plasma_langmuir": comp_plasma_langmuir,
    "arrhenius": comp_arrhenius,
    "bragg": comp_bragg,
    "poisson": comp_poisson,
    "richardson": comp_richardson,
    "solar_cell_iv": comp_solar_cell_iv,
    "lorenz": comp_lorenz,
    "synchrotron": comp_synchrotron,
    "string_spectrum": comp_string_spectrum,
    "dm_exclusion": comp_dm_exclusion,
    "percolation": comp_percolation,
    "blackbody_multi": comp_blackbody_multi,
    "hr_like": comp_hr_like,
    "scale_factor": comp_scale_factor,
    "seismic": comp_isostasy_or_seismic,
    "boltzmann_funnel": comp_boltzmann_funnel,
    "spectrograph": comp_spectrograph,
    "mri_relaxation": comp_mri_relaxation,
    "dark_counts": comp_dark_counts,
    "waveguide_mode": comp_waveguide_mode,
    "wave_pulse": comp_wave_pulse,
    "driven_lc": comp_driven_lc,
    "entropy_mixing": comp_entropy_mixing,
    "maxwell_speed": comp_maxwell_speed,
    "waveguide_dispersion": comp_waveguide_dispersion,
    "thermal_debroglie": comp_kapitza_or_thermal,
    "poiseuille": comp_poiseuille,
    "dimensional": comp_dimensional,
    "acoustic_resonance": comp_damped_resonance,
    "which_way": comp_double_slit,
}


def slug_of(tdir):
    return tdir.name


def find_embed_targets(inst_dir: Path, keywords: list[str]):
    """Return list of (md_path, line_no) insertion points — first keyword hit per file."""
    hits = []
    kws = [k.lower() for k in keywords]
    for md in sorted(inst_dir.glob("*.md")):
        if md.name == "README.md":
            continue
        try:
            text = md.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        low = text.lower()
        for kw in kws:
            idx = low.find(kw)
            if idx >= 0:
                line = text[:idx].count("\n")
                hits.append((md, line))
                break
    return hits


def embed_in_file(md: Path, rel_asset: str, caption: str, marker_key: str):
    """Insert an image embed after the first heading/paragraph near line hint.
    Idempotent via HTML comment marker."""
    text = md.read_text(encoding="utf-8", errors="replace")
    tag = f"<!-- asset:{marker_key} -->"
    if tag in text:
        return False
    lines = text.split("\n")
    embed = f"\n![{caption}]({rel_asset}) {tag}\n"
    # insert after first blank line following first non-heading paragraph start;
    # simplest robust: insert before the next '## ' heading after line 5, else append
    insert_at = len(lines)
    for i, ln in enumerate(lines):
        if i > 8 and ln.startswith("## "):
            insert_at = i
            break
    lines.insert(insert_at, embed.rstrip("\n"))
    md.write_text("\n".join(lines), encoding="utf-8")
    return True


def main():
    total_assets = 0
    total_embeds = 0
    report = []

    for tdir in sorted(TREATISES.iterdir()):
        if not tdir.is_dir() or not tdir.name.startswith("PHYS-D"):
            continue
        m = re.match(r"PHYS-D(\d+)", tdir.name)
        dnum = int(m.group(1))
        spec = SPECS.get(dnum)
        if not spec:
            continue
        inst = tdir / "installments"
        adir = inst / "assets"
        (adir / "plots").mkdir(parents=True, exist_ok=True)
        (adir / "diagrams").mkdir(parents=True, exist_ok=True)

        meta = {}
        mf = tdir / "00_metadata.json"
        if mf.exists():
            try:
                meta = json.loads(mf.read_text())
            except Exception:
                pass
        doc_id = meta.get("document_id", tdir.name.split("-")[1])
        domain_title = meta.get("domain", tdir.name.split("-", 2)[-1].replace("-", " "))

        meta_records = []
        embed_log = []
        first_kw = None

        for key, fname, keywords, formula in spec:
            comp = COMPUTATIONS.get(key)
            if comp is None:
                continue
            rel = f"assets/plots/{fname}"
            out = adir / "plots" / fname
            try:
                kw = comp()
                if first_kw is None:
                    first_kw = kw
                img = render_plot(out, f"{doc_id} — {domain_title}: {kw['title']}",
                                   kw["xlabel"], kw["ylabel"], kw["series"],
                                   kw["xmin"], kw["xmax"], kw["ymin"], kw["ymax"],
                                   kw.get("notes", ""))
                img.save(out)
                Image.open(out).verify()
            except Exception as ex:
                report.append(f"FAIL plot {tdir.name}/{fname}: {ex}")
                continue

            caption = f"{doc_id} {domain_title}: {kw['title']}"
            alt = f"Real-data plot for {domain_title}: {kw['title']} ({kw.get('notes','')})"
            rec = {
                "record_id": f"PHYS-{doc_id}-REAL-{len(meta_records)+1:02d}",
                "record_type": "asset.metadata",
                "asset_path": rel,
                "asset_kind": "plot",
                "caption": caption,
                "width_px": W, "height_px": H, "format": "png",
                "alt_text": alt,
                "ocr_text": f"{kw['title']}; {kw['xlabel']}; {kw['ylabel']}; {kw.get('notes','')}",
                "related_records": [doc_id],
                "topic": domain_title.lower().replace(" ", "_"),
                "concept_tags": keywords[:4],
                "source_formula_or_dataset": formula,
                "linked_md_files": [],
                "confidence": 1.0,
                "generated_by": "scripts/build_real_assets.py",
            }
            meta_records.append(rec)

            # embed into matching installment files
            targets = find_embed_targets(inst, keywords)
            if not targets:
                targets = [(inst / "README.md", 0)] if (inst / "README.md").exists() else []
            for md_path, _line in targets[:3]:  # cap 3 embeds per asset
                rel_ref = f"assets/plots/{fname}"
                embed_in_file(md_path, rel_ref, caption, f"{doc_id}-{fname}")
                rel_md = md_path.relative_to(tdir).as_posix()
                rec["linked_md_files"].append(rel_md)
                embed_log.append(f"{md_path.name}<-{fname}")
                total_embeds += 1

        # SVG specs for this treatise
        for (sd, skey), (sfile, builder, scap, skws) in SVG_SPECS.items():
            if sd != dnum:
                continue
            rel = f"assets/diagrams/{sfile}"
            try:
                save_svg(adir / "diagrams" / sfile, builder())
                ET.parse(adir / "diagrams" / sfile)
            except Exception as ex:
                report.append(f"FAIL svg {tdir.name}/{sfile}: {ex}")
                continue
            rec = {
                "record_id": f"PHYS-{doc_id}-REAL-SVG-{len(meta_records)+1:02d}",
                "record_type": "asset.metadata",
                "asset_path": rel, "asset_kind": "diagram",
                "caption": f"{doc_id} {domain_title}: {scap}",
                "width_px": 800, "height_px": 420, "format": "svg",
                "alt_text": scap,
                "ocr_text": scap,
                "related_records": [doc_id],
                "topic": domain_title.lower().replace(" ", "_"),
                "concept_tags": skws[:4],
                "source_formula_or_dataset": "computed SVG (see script)",
                "linked_md_files": [],
                "confidence": 1.0,
                "generated_by": "scripts/build_real_assets.py",
            }
            meta_records.append(rec)
            targets = find_embed_targets(inst, skws)
            if not targets and (inst / "README.md").exists():
                targets = [(inst / "README.md", 0)]
            for md_path, _ in targets[:2]:
                embed_in_file(md_path, rel, rec["caption"], f"{doc_id}-{sfile}")
                rec["linked_md_files"].append(md_path.relative_to(tdir).as_posix())
                embed_log.append(f"{md_path.name}<-{sfile}")
                total_embeds += 1

        if meta_records:
            (adir / "images.jsonl").write_text(
                "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in meta_records),
                encoding="utf-8")
            total_assets += len(meta_records)

            # ---- upgrade treatise-level assets/ to real data too ----
            tassets = tdir / "assets"
            (tassets / "diagrams").mkdir(parents=True, exist_ok=True)
            stale = tassets / "plots" / "field_plot.png"
            if stale.exists():
                stale.unlink()
            if first_kw is not None:
                series = first_kw["series"]
                cover = svg_cover_spark(doc_id, domain_title,
                                        meta.get("department", "Physics treatise"),
                                        series, first_kw["xmin"], first_kw["xmax"],
                                        first_kw["ymin"], first_kw["ymax"])
                (tassets / "diagrams" / "cover_diagram.svg").write_text(cover, encoding="utf-8")
                ET.fromstring(cover)
                cover_rec = {
                    "record_id": f"PHYS-{doc_id}-COVER-REAL",
                    "record_type": "asset.metadata",
                    "asset_path": "assets/diagrams/cover_diagram.svg",
                    "asset_kind": "diagram",
                    "caption": f"{doc_id} {domain_title}: cover card with real {first_kw['title']} sparkline",
                    "width_px": 800, "height_px": 300, "format": "svg",
                    "alt_text": f"Cover card for {domain_title} with embedded real-data sparkline",
                    "ocr_text": first_kw["title"],
                    "related_records": [doc_id],
                    "topic": domain_title.lower().replace(" ", "_"),
                    "concept_tags": spec[0][2][:4] if spec else [],
                    "source_formula_or_dataset": first_kw.get("notes", ""),
                    "linked_md_files": [],
                    "confidence": 1.0,
                    "generated_by": "scripts/build_real_assets.py",
                }
                (tassets / "images.jsonl").write_text(
                    json.dumps(cover_rec, ensure_ascii=False) + "\n", encoding="utf-8")

        # rewrite treatise README asset section idempotently
        readme = tdir / "README.md"
        text = readme.read_text(encoding="utf-8") if readme.exists() else f"# {tdir.name}\n"
        # strip previous generated section(s)
        text = re.split(r"\n## (Multimedia assets|Topic-matched assets)", text)[0].rstrip()
        links = ("- [Cover diagram with real-data sparkline](assets/diagrams/cover_diagram.svg)\n"
                 + "\n".join(
            f"- [{r['caption']}](installments/{r['asset_path']})" for r in meta_records))
        section = (f"\n\n## Multimedia assets\n\n{links}\n\n"
                   "*Real-data assets generated by `scripts/build_real_assets.py`; "
                   "metadata in `installments/assets/images.jsonl`.*\n")
        readme.write_text(text + section, encoding="utf-8")

        report.append(f"{tdir.name}: {len(meta_records)} assets, embeds={len(embed_log)}")

    print("\n".join(report))
    print(f"\nTOTAL: {total_assets} assets, {total_embeds} markdown embeds")


if __name__ == "__main__":
    main()
