#!/usr/bin/env python3
"""Deterministic generator for the Rama physics test corpus.

Produces:
  datasets/series/*.json        numeric series for chart rendering
  datasets/*.tsv / *.jsonl      tabular fixtures (constants, materials, etc.)
  assets/plots/*.png            raster plots (Pillow)
  assets/diagrams/*.svg         vector diagrams (hand-authored markup below)

Run from the physics/ corpus root:  python3 scripts/build_corpus_assets.py
All outputs are deterministic (fixed seeds / closed-form series).
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES = ROOT / "datasets" / "series"
PLOTS = ROOT / "assets" / "plots"
DIAGRAMS = ROOT / "assets" / "diagrams"

for d in (SERIES, PLOTS, DIAGRAMS):
    d.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Numeric series (JSON: {"record_id","series_name","x_label","y_label","unit",
# "points":[{"x":..,"y":..}],"metadata":{...}})
# ---------------------------------------------------------------------------

def write_series(record_id, name, x_label, y_label, unit, points, metadata=None):
    doc = {
        "record_id": record_id,
        "record_type": "physics.chart_series",
        "series_name": name,
        "x_label": x_label,
        "y_label": y_label,
        "unit": unit,
        "point_count": len(points),
        "points": points,
        "metadata": metadata or {},
    }
    out = SERIES / f"{record_id}.json"
    out.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    return out


def linspace(a, b, n):
    return [a + (b - a) * i / (n - 1) for i in range(n)]


# 1. Damped harmonic oscillator: x(t) = A e^{-gamma t} cos(omega t + phi)
A, gamma, omega, phi = 1.0, 0.35, 4.0, 0.0
ts = linspace(0.0, 12.0, 241)
osc_points = [{"x": round(t, 4), "y": round(A * math.exp(-gamma * t) * math.cos(omega * t + phi), 6)} for t in ts]
write_series(
    "PHYS-DS-SERIES-DHO-001", "damped_harmonic_oscillator_displacement",
    "time t", "displacement x", "m",
    osc_points,
    {"model": "x(t)=A*exp(-gamma*t)*cos(omega*t+phi)",
     "params": {"A": A, "gamma": gamma, "omega": omega, "phi": phi},
     "notes": "Under-damped regime gamma<omega; tests exponential-decay line charts."},
)

# 2. Projectile with quadratic drag (numerical, RK4-free simple semi-implicit Euler)
def projectile_drag(v0, theta_deg, k, g=9.81, dt=0.005, t_max=20.0):
    th = math.radians(theta_deg)
    x, y = 0.0, 1.0  # launch height 1 m
    vx, vy = v0 * math.cos(th), v0 * math.sin(th)
    pts = []
    t = 0.0
    while t <= t_max and y >= 0.0:
        pts.append({"x": round(t, 3), "y": round(x, 5), "z": round(y, 5)})
        sp = math.hypot(vx, vy)
        ax = -k * sp * vx
        ay = -g - k * sp * vy
        vx += ax * dt
        vy += ay * dt
        x += vx * dt
        y += vy * dt
        t += dt
    return pts

write_series(
    "PHYS-DS-SERIES-PROJ-001", "projectile_trajectory_quadratic_drag",
    "time t", "range x (z = height)", "m",
    projectile_drag(50.0, 45.0, k=0.001),
    {"model": "m dv/dt = -m g j - k |v| v", "params": {"v0": 50.0, "theta_deg": 45.0, "k": 0.001, "launch_height": 1.0},
     "notes": "Scatter/parametric plot; y column of 'points' is range x, 'z' is height — tests 3-key point schema."},
)

# 3. Blackbody spectrum (Planck) for T = 3000 K, 4000 K, 6000 K
h, c, kb = 6.62607015e-34, 2.99792458e8, 1.380649e-23

def planck(nu, T):
    return (2 * h * nu**3 / c**2) / (math.exp(h * nu / (kb * T)) - 1.0)

bb_points = []
for T in (3000.0, 4000.0, 6000.0):
    for f_thz in linspace(50, 1500, 60):
        nu = f_thz * 1e12
        bb_points.append({"x": round(f_thz, 3), "y": round(planck(nu, T) * 1e10, 6), "series": f"T={int(T)}K"})
write_series(
    "PHYS-DS-SERIES-BB-001", "blackbody_spectral_radiance",
    "frequency nu", "spectral radiance B_nu", "1e10 W m^-2 Hz^-1 sr^-1",
    bb_points,
    {"model": "B_nu = 2 h nu^3 / c^2 / (exp(h nu / k_B T) - 1)",
     "notes": "Multi-series line chart; 'series' key enables grouping."},
)

# 4. Series RC step response: Vc(t) = V0 (1 - exp(-t/RC))
R, C, V0 = 1000.0, 47e-6, 5.0
tau = R * C
rc_points = [{"x": round(t, 5), "y": round(V0 * (1 - math.exp(-t / tau)), 6)} for t in linspace(0, 5 * tau, 200)]
write_series(
    "PHYS-DS-SERIES-RC-001", "rc_step_response_capacitor_voltage",
    "time t", "capacitor voltage V_C", "V",
    rc_points,
    {"model": "V_C(t)=V0*(1-exp(-t/(RC)))", "params": {"R_ohm": R, "C_F": C, "V0": V0, "tau_s": tau},
     "notes": "tau = 47 ms; pairs with circuit_measurements.tsv."},
)

# 5. Quantum harmonic oscillator energy levels E_n = hbar omega (n + 1/2)
hbar, omega_q = 1.054571817e-34, 3.0e14
qho_points = [{"x": n, "y": round(hbar * omega_q * (n + 0.5) / 1.602176634e-19, 5)} for n in range(0, 11)]
write_series(
    "PHYS-DS-SERIES-QHO-001", "quantum_harmonic_oscillator_levels",
    "quantum number n", "energy E_n", "eV",
    qho_points,
    {"model": "E_n = hbar omega (n + 1/2)", "params": {"omega_rad_s": omega_q},
     "notes": "Discrete spectrum; tests categorical x-axis / bar rendering."},
)

# ---------------------------------------------------------------------------
# TSV / JSONL fixtures
# ---------------------------------------------------------------------------

# physical_constants.jsonl — CODATA-style with full record metadata
constants = [
    ("PHYS-DS-CONST-001", "speed_of_light", "c", "299792458", "m s^-1", "exact", 1e-10, "SI exact; defines metre"),
    ("PHYS-DS-CONST-002", "planck_constant", "h", "6.62607015e-34", "J s", "exact", 0.0, "SI exact since 2019"),
    ("PHYS-DS-CONST-003", "reduced_planck_constant", "hbar", "1.054571817e-34", "J s", "exact", 2e-10, "hbar = h/2pi"),
    ("PHYS-DS-CONST-004", "elementary_charge", "e", "1.602176634e-19", "C", "exact", 0.0, "SI exact"),
    ("PHYS-DS-CONST-005", "electron_mass", "m_e", "9.1093837015e-31", "kg", "measured", 3e-10, "CODATA 2022"),
    ("PHYS-DS-CONST-006", "fine_structure_constant", "alpha", "7.2973525693e-3", "dimensionless", "measured", 1.5e-10, "QED benchmark"),
    ("PHYS-DS-CONST-007", "boltzmann_constant", "k_B", "1.380649e-23", "J K^-1", "exact", 0.0, "SI exact"),
    ("PHYS-DS-CONST-008", "vacuum_permittivity", "eps_0", "8.8541878128e-12", "F m^-1", "measured", 1.3e-10, "CODATA 2022"),
    ("PHYS-DS-CONST-009", "gravitational_constant", "G", "6.67430e-11", "m^3 kg^-1 s^-2", "measured", 1.5e-5, "least precisely known constant"),
    ("PHYS-DS-CONST-010", "avogadro_constant", "N_A", "6.02214076e23", "mol^-1", "exact", 0.0, "SI exact"),
]
with (ROOT / "datasets" / "physical_constants.jsonl").open("w", encoding="utf-8") as f:
    for rid, name, sym, val, unit, kind, rel_unc, note in constants:
        rec = {
            "record_id": rid,
            "record_type": "physics.physical_constant",
            "quantity": name,
            "symbol": sym,
            "value": float(val),
            "unit": unit,
            "value_text": val,
            "certainty_class": kind,
            "relative_uncertainty": rel_unc,
            "topic": "physical_constants",
            "subtopic": "si_fundamental",
            "tags": ["constant", "CODATA-2022", "SI"],
            "confidence": 0.99 if kind == "exact" else 0.95,
            "source_ref": "CODATA 2022 / SI Brochure 9th ed.",
            "notes": note,
        }
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

# physical_constants.tsv — flat mirror for sorting/filtering/export tests
with (ROOT / "datasets" / "physical_constants.tsv").open("w", encoding="utf-8") as f:
    f.write("record_id\trecord_type\ttopic\tsubtopic\ttags\tconfidence\tsource_ref\tquantity\tsymbol\tvalue\tunit\tcertainty_class\n")
    for rid, name, sym, val, unit, kind, rel_unc, note in constants:
        f.write(f"{rid}\tphysics.physical_constant\tphysical_constants\tsi_fundamental\tconstant;CODATA-2022;SI\t0.99\tCODATA 2022\t{name}\t{sym}\t{val}\t{unit}\t{kind}\n")

# material_properties.tsv — engineering reference table
materials = [
    ("PHYS-DS-MAT-001", "copper", "metal", 8960, 385, 401, 2.0, 0.385, "annealed"),
    ("PHYS-DS-MAT-002", "aluminium_6061", "metal", 2700, 896, 167, 9.0, 0.33, "T6 temper"),
    ("PHYS-DS-MAT-003", "steel_1018", "metal", 7870, 486, 205, 12.0, 0.29, "mild steel"),
    ("PHYS-DS-MAT-004", "soda_lime_glass", "insulator", 2500, 840, 72, 9.0, 0.23, "window glass"),
    ("PHYS-DS-MAT-005", "nylon_6_6", "polymer", 1140, 1700, 0.25, 80.0, 0.39, "dry"),
    ("PHYS-DS-MAT-006", "fused_silica", "insulator", 2203, 740, 0.014, 0.55, 0.17, "UV grade"),
    ("PHYS-DS-MAT-007", "concrete", "composite", 2400, 880, 1.7, 12.0, 0.2, "normal weight"),
    ("PHYS-DS-MAT-008", "diamond", "insulator", 3515, 502, 2200, 0.1, 0.07, "natural, type Ia"),
]
with (ROOT / "datasets" / "material_properties.tsv").open("w", encoding="utf-8") as f:
    f.write("record_id\trecord_type\ttopic\tsubtopic\ttags\tconfidence\tsource_ref\tmaterial\tclass\tdensity_kg_m3\tspecific_heat_J_kgK\tthermal_conductivity_W_mK\telectrical_resistivity_ohm_m\tpoisson_ratio\tnote\n")
    for rid, mat, cls, rho, cp, kt, rho_e, nu, note in materials:
        f.write(f"{rid}\tphysics.material_property\tmaterials\tbasic_properties\tmaterial;reference\t0.9\tstandard handbooks\t{mat}\t{cls}\t{rho}\t{cp}\t{kt}\t{rho_e}\t{nu}\t{note}\n")

# projectile_trajectories.jsonl — benchmark kinematics rows (computed, not hardcoded)
def _vacuum_range(v0, ang, h0=1.0, g=9.81):
    th = math.radians(ang)
    a, b, c = -0.5 * g, v0 * math.sin(th), h0
    t_flight = (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)
    t_apex = v0 * math.sin(th) / g
    y_apex = h0 + v0 * math.sin(th) * t_apex - 0.5 * g * t_apex**2
    return v0 * math.cos(th) * t_flight, t_flight, y_apex

def _drag_range(v0, ang, k, h0=1.0, g=9.81, dt=0.005, t_max=20.0):
    pts = projectile_drag(v0, ang, k, g=g, dt=dt, t_max=t_max)
    # recompute apex from stored z (height) column
    apex = max(p["z"] for p in pts)
    return pts[-1]["y"], pts[-1]["x"], apex

projs = []
for rid, regime, v0, ang, h0, g, k in [
    ("PHYS-DS-PROJ-001", "vacuum", 30.0, 30.0, 1.0, 9.81, 0.0),
    ("PHYS-DS-PROJ-002", "vacuum", 50.0, 45.0, 1.0, 9.81, 0.0),
    ("PHYS-DS-PROJ-003", "vacuum", 20.0, 60.0, 2.0, 9.81, 0.0),
    ("PHYS-DS-PROJ-004", "low_drag_sphere", 50.0, 45.0, 1.0, 9.81, 0.001),
    ("PHYS-DS-PROJ-005", "high_drag_sphere", 50.0, 45.0, 1.0, 9.81, 0.01),
]:
    if k == 0.0:
        rng_, t_fl, apex = _vacuum_range(v0, ang, h0, g)
    else:
        rng_, t_fl, apex = _drag_range(v0, ang, k, h0, g)
    projs.append((rid, regime, v0, ang, h0, g, rng_, t_fl, apex))
with (ROOT / "datasets" / "projectile_trajectories.jsonl").open("w", encoding="utf-8") as f:
    for rid, regime, v0, ang, h0, g, rng, t_flight, apex in projs:
        rec = {
            "record_id": rid, "record_type": "physics.kinematics_benchmark",
            "regime": regime, "initial_speed_m_s": v0, "launch_angle_deg": ang,
            "launch_height_m": h0, "gravity_m_s2": g,
            "range_m": rng, "flight_time_s": t_flight, "max_height_m": apex,
            "topic": "kinematics", "subtopic": "projectile_motion",
            "tags": ["benchmark", regime], "confidence": 0.98,
            "source_ref": "analytic (vacuum) / numerical drag model (regimes)",
        }
        f.write(json.dumps(rec) + "\n")

# harmonic_oscillator.tsv — oscillator parameter sweep
with (ROOT / "datasets" / "harmonic_oscillator.tsv").open("w", encoding="utf-8") as f:
    f.write("record_id\trecord_type\ttopic\tsubtopic\ttags\tconfidence\tsource_ref\tcase\tmass_kg\tspring_k_N_m\tdamping_c_Ns_m\tnatural_freq_Hz\tdamping_ratio\tperiod_s\n")
    cases = [
        ("PHYS-DS-HO-001", "undamped", 1.0, 40.0, 0.0, 1.0066, 0.0, 0.9934),
        ("PHYS-DS-HO-002", "underdamped", 1.0, 40.0, 2.0, 1.0066, 0.158, 0.9934),
        ("PHYS-DS-HO-003", "critical", 1.0, 40.0, 12.649, 1.0066, 1.0, None),
        ("PHYS-DS-HO-004", "overdamped", 1.0, 40.0, 30.0, 1.0066, 2.37, None),
    ]
    for rid, case, m, k, c, fn, zeta, period in cases:
        f.write(f"{rid}\tphysics.oscillator_params\tmechanics\tharmonic_oscillator\toscillator;{case}\t0.97\tderived\t{case}\t{m}\t{k}\t{c}\t{fn}\t{zeta}\t{period if period else 'NA'}\n")

# circuit_measurements.tsv — RC/RL/LR bench data with noise
import random
rng = random.Random(42)
with (ROOT / "datasets" / "circuit_measurements.tsv").open("w", encoding="utf-8") as f:
    f.write("record_id\trecord_type\ttopic\tsubtopic\ttags\tconfidence\tsource_ref\tcircuit\ttime_s\tvoltage_V\tcurrent_mA\tphase_deg\tnote\n")
    for i in range(0, 200):
        t = i * 0.005
        v = 5.0 * (1 - math.exp(-t / 0.047)) + rng.gauss(0, 0.012)
        cur = (v / 1000.0) * 1000 + rng.gauss(0, 0.4)
        f.write(f"PHYS-DS-CIRC-ROW-{i:03d}\tphysics.circuit_measurement\telectromagnetism\trc_circuit\tmeasurement;bench\t0.9\tsynthetic_bench_log\tRC_series\t{t:.3f}\t{v:.4f}\t{cur:.3f}\t-90.0\t\n")

# energy_level_transitions.json — node/edge graph for state diagrams
graph = {
    "record_id": "PHYS-DS-GRAPH-LEVELS-001",
    "record_type": "physics.state_transition_graph",
    "topic": "atomic_physics",
    "subtopic": "energy_level_diagram",
    "tags": ["graph", "energy_levels", "transitions"],
    "confidence": 0.95,
    "source_ref": "synthetic hydrogen-like fixture",
    "nodes": [
        {"id": "n1", "label": "1s", "energy_eV": -13.6},
        {"id": "n2", "label": "2s", "energy_eV": -3.40},
        {"id": "n2p", "label": "2p", "energy_eV": -3.40},
        {"id": "n3", "label": "3d", "energy_eV": -1.51},
        {"id": "cont", "label": "continuum", "energy_eV": 0.0},
    ],
    "edges": [
        {"from": "n1", "to": "n2", "type": "absorption", "wavelength_nm": 121.6, "label": "Lyman-alpha"},
        {"from": "n1", "to": "n2p", "type": "absorption", "wavelength_nm": 121.6, "label": "Lyman-alpha (degenerate)"},
        {"from": "n2", "to": "n3", "type": "emission", "wavelength_nm": 656.3, "label": "Balmer-alpha H-alpha"},
        {"from": "n1", "to": "cont", "type": "ionization", "threshold_eV": 13.6, "label": "photoionization"},
    ],
}
(ROOT / "datasets" / "energy_level_transitions.json").write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")

# force_freebody_graph.json — nodes=forces/bodies, edges=interactions
graph2 = {
    "record_id": "PHYS-DS-GRAPH-FBD-001",
    "record_type": "physics.force_graph",
    "topic": "mechanics",
    "subtopic": "free_body_diagram",
    "tags": ["graph", "free_body", "forces"],
    "confidence": 0.97,
    "source_ref": "synthetic incline fixture",
    "nodes": [
        {"id": "block", "label": "Block (m=2.0 kg)", "type": "body"},
        {"id": "earth", "label": "Earth", "type": "field"},
        {"id": "plane", "label": "Incline 30 deg", "type": "surface"},
        {"id": "applied", "label": "Applied force 15 N up-plane", "type": "force"},
    ],
    "edges": [
        {"from": "earth", "to": "block", "type": "weight", "value": "19.62 N", "direction": "down"},
        {"from": "plane", "to": "block", "type": "normal_force", "value": "17.0 N", "direction": "perp-out"},
        {"from": "plane", "to": "block", "type": "friction", "value": "mu_k*N", "direction": "down-plane"},
        {"from": "applied", "to": "block", "type": "applied_force", "value": "15 N", "direction": "up-plane"},
    ],
}
(ROOT / "datasets" / "force_freebody_graph.json").write_text(json.dumps(graph2, indent=2) + "\n", encoding="utf-8")

# ---------------------------------------------------------------------------
# PNG plots via Pillow
# ---------------------------------------------------------------------------
from PIL import Image, ImageDraw, ImageFont

W, H = 800, 480
BG = (255, 255, 255)
AXIS = (30, 30, 30)
GRID = (225, 225, 225)
SERIES_COLORS = [(31, 119, 180), (214, 39, 40), (44, 160, 44), (148, 103, 189)]


def try_font(size):
    for p in ("/System/Library/Fonts/Helvetica.ttc",
              "/System/Library/Fonts/SFNS.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()

F_TITLE = try_font(20)
F_LAB = try_font(13)
F_TICK = try_font(11)


def draw_axes(img, xmin, xmax, ymin, ymax, title, xlabel, ylabel):
    d = ImageDraw.Draw(img)
    m = {"l": 70, "r": 30, "t": 50, "b": 60}
    pw, ph = W - m["l"] - m["r"], H - m["t"] - m["b"]

    def px(x):
        return m["l"] + (x - xmin) / (xmax - xmin) * pw

    def py(y):
        return m["t"] + ph - (y - ymin) / (ymax - ymin) * ph

    # grid + ticks
    for i in range(6):
        gx = m["l"] + pw * i / 5
        gy = m["t"] + ph * i / 5
        d.line([(gx, m["t"]), (gx, m["t"] + ph)], fill=GRID)
        d.line([(m["l"], gy), (m["l"] + pw, gy)], fill=GRID)
    for i in range(6):
        x = xmin + (xmax - xmin) * i / 5
        y = ymin + (ymax - ymin) * i / 5
        d.text((px(x) - 12, m["t"] + ph + 8), f"{x:.2g}", font=F_TICK, fill=AXIS)
        d.text((m["l"] - 48, py(y) - 6), f"{y:.2g}", font=F_TICK, fill=AXIS)
    d.rectangle([m["l"], m["t"], m["l"] + pw, m["t"] + ph], outline=AXIS, width=2)
    d.text((W / 2 - 150, 12), title, font=F_TITLE, fill=AXIS)
    d.text((W / 2 - 80, H - 22), xlabel, font=F_LAB, fill=AXIS)
    d.text((14, H / 2), ylabel, font=F_LAB, fill=AXIS)
    return d, px, py


def save_line_plot(fname, title, xlabel, ylabel, series_list, xmin, xmax, ymin, ymax):
    """series_list: [(label, [(x,y),...]), ...]"""
    img = Image.new("RGB", (W, H), BG)
    d, px, py = draw_axes(img, xmin, xmax, ymin, ymax, title, xlabel, ylabel)
    for si, (label, pts) in enumerate(series_list):
        col = SERIES_COLORS[si % len(SERIES_COLORS)]
        xy = [(px(x), py(y)) for x, y in pts]
        d.line(xy, fill=col, width=2)
        # legend
        lx = W - 190
        ly = 60 + si * 20
        d.line([(lx, ly + 6), (lx + 24, ly + 6)], fill=col, width=3)
        d.text((lx + 30, ly), label, font=F_TICK, fill=AXIS)
    img.save(PLOTS / fname)
    return img


# plot 1: damped oscillator displacement vs time
osc = [(p["x"], p["y"]) for p in osc_points]
save_line_plot("damped_oscillator.png", "Damped Harmonic Oscillator x(t)",
               "t (s)", "x (m)", [("gamma=0.35, omega=4", osc)], 0, 12, -1.1, 1.1)

# plot 2: projectile trajectory (x vs height)
proj_pts = projectile_drag(50.0, 45.0, 0.001)
proj_xy = [(p["z"], p["x"]) for p in proj_pts]  # (height, range)
img = Image.new("RGB", (W, H), BG)
d, px, py = draw_axes(img, 0, max(p["x"] for p in proj_pts), 0, 45, "Projectile Trajectory (quadratic drag)", "height z (m)", "range x (m)")
xy = [(px(z), py(x)) for z, x in proj_xy]
d.line(xy, fill=SERIES_COLORS[0], width=2)
img.save(PLOTS / "projectile_drag.png")

# plot 3: blackbody multi-T
bb_series = {}
for p in bb_points:
    bb_series.setdefault(p["series"], []).append((p["x"], p["y"]))
bb_list = [(k, sorted(v)) for k, v in sorted(bb_series.items())]
maxy = max(y for _, pts in bb_list for _, y in pts)
save_line_plot("blackbody_spectrum.png", "Blackbody Spectral Radiance",
               "frequency (THz)", "B_nu (1e10 W m^-2 Hz^-1 sr^-1)",
               bb_list, 0, 1500, 0, maxy * 1.05)

# plot 4: RC step response
rc_pts = [(p["x"], p["y"]) for p in rc_points]
save_line_plot("rc_step_response.png", "Series RC Step Response",
               "t (s)", "V_C (V)", [("R=1k, C=47uF, V0=5V", rc_pts)], 0, 5 * tau, 0, 5.5)

# plot 5: quantum harmonic oscillator levels (bar chart)
qho = [(p["x"], p["y"]) for p in qho_points]
img = Image.new("RGB", (W, H), BG)
d, px, py = draw_axes(img, -0.6, 10.6, 0, max(y for _, y in qho) * 1.15,
                      "QHO Energy Levels", "n", "E_n (eV)")
bw = (W - 100) / len(qho) * 0.6
for x, y in qho:
    bx = px(x) - bw / 2
    d.rectangle([bx, py(y), bx + bw, m_b := H - 60], fill=SERIES_COLORS[2])
img.save(PLOTS / "qho_levels.png")

# plot 6: synthetic lab readout — noisy oscilloscope-style trace (PIL raster)
img = Image.new("RGB", (W, H), (12, 16, 20))
d = ImageDraw.Draw(img)
d.rectangle([40, 40, W - 40, H - 80], outline=(60, 220, 120), width=1)
pts = []
for i in range(700):
    t = i / 700 * 10
    v = 2.5 * math.sin(2 * math.pi * 0.8 * t) * math.exp(-0.05 * t) + rng.gauss(0, 0.03)
    pts.append((60 + i * (W - 120) / 699, H - 90 - (v + 3) / 6 * (H - 140)))
d.line(pts, fill=(80, 255, 140), width=2)
d.text((50, 12), "CH1 500mV/div  200us/div   Vpp=4.97V  freq=0.80kHz (synthetic readout)",
       font=F_TICK, fill=(160, 255, 180))
img.save(PLOTS / "lab_readout_scope.png")

# plot 7: free-body style force arrows diagram (raster for variety)
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
# block on incline
cx, cy = 300, 330
d.polygon([(cx - 120, cy + 60), (cx + 120, cy + 60), (cx + 60, cy - 10), (cx - 60, cy - 10)], outline=AXIS, fill=(235, 240, 250))
d.text((cx - 40, cy + 20), "m=2kg", font=F_LAB, fill=AXIS)
# weight down
ax_, ay_ = cx, cy - 10
d.line([(ax_, ay_), (ax_, ay_ + 110)], fill=(200, 30, 30), width=3)
d.polygon([(ax_, ay_ + 110), (ax_ - 8, ay_ + 95), (ax_ + 8, ay_ + 95)], fill=(200, 30, 30))
d.text((ax_ + 8, ay_ + 100), "mg=19.6N", font=F_TICK, fill=(200, 30, 30))
# normal perpendicular to incline (approx up-right)
nx, ny = cx + 70, cy - 75
d.line([(ax_, ay_), (nx, ny)], fill=(30, 90, 200), width=3)
d.polygon([(nx, ny), (nx - 14, ny + 18), (nx - 2, ny + 24)], fill=(30, 90, 200))
d.text((nx + 6, ny - 16), "N=17N", font=F_TICK, fill=(30, 90, 200))
# applied up-plane
fx, fy = cx - 30, cy - 60
d.line([(ax_, ay_), (fx, fy)], fill=(20, 140, 60), width=3)
d.polygon([(fx, fy), (fx + 20, fy + 6), (fx + 16, fy + 22)], fill=(20, 140, 60))
d.text((fx - 30, fy - 6), "F=15N", font=F_TICK, fill=(20, 140, 60))
img.save(PLOTS / "free_body_diagram.png")

# ---------------------------------------------------------------------------
# SVG diagrams (hand-authored strings)
# ---------------------------------------------------------------------------

SVG_RC = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="240" viewBox="0 0 640 240">
  <rect width="640" height="240" fill="white"/>
  <text x="20" y="28" font-family="Helvetica" font-size="16" fill="#222">Series RC circuit — step response fixture</text>
  <!-- wires -->
  <line x1="60" y1="60" x2="560" y2="60" stroke="#222" stroke-width="2"/>
  <line x1="560" y1="60" x2="560" y2="180" stroke="#222" stroke-width="2"/>
  <line x1="560" y1="180" x2="60" y2="180" stroke="#222" stroke-width="2"/>
  <line x1="60" y1="180" x2="60" y2="60" stroke="#222" stroke-width="2"/>
  <!-- source -->
  <circle cx="110" cy="60" r="22" fill="none" stroke="#222" stroke-width="2"/>
  <text x="96" y="66" font-family="Helvetica" font-size="14" fill="#222">Vs</text>
  <text x="140" y="66" font-family="Helvetica" font-size="13" fill="#555">5 V step</text>
  <!-- resistor -->
  <rect x="240" y="48" width="80" height="24" fill="#eef" stroke="#222" stroke-width="2"/>
  <text x="252" y="65" font-family="Helvetica" font-size="13" fill="#222">R 1k</text>
  <!-- capacitor -->
  <line x1="480" y1="40" x2="480" y2="80" stroke="#222" stroke-width="2"/>
  <line x1="500" y1="40" x2="500" y2="80" stroke="#222" stroke-width="2"/>
  <text x="452" y="110" font-family="Helvetica" font-size="13" fill="#222">C 47uF</text>
  <!-- labels -->
  <text x="300" y="140" font-family="Helvetica" font-size="12" fill="#555">Vc(t) = V0(1 - e^{-t/RC}), tau = 47 ms</text>
  <text x="300" y="160" font-family="Helvetica" font-size="12" fill="#555">record: PHYS-DS-SERIES-RC-001 / PHYS-DS-CIRC-*</text>
</svg>
"""
(DIAGRAMS / "rc_circuit.svg").write_text(SVG_RC, encoding="utf-8")

SVG_LEVELS = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="420" viewBox="0 0 640 420">
  <rect width="640" height="420" fill="white"/>
  <text x="20" y="28" font-family="Helvetica" font-size="16" fill="#222">Hydrogen-like energy level diagram (fixture)</text>
  <!-- levels -->
  <g font-family="Helvetica" font-size="13" fill="#222">
    <line x1="120" y1="360" x2="520" y2="360" stroke="#888" stroke-width="2"/>
    <text x="90" y="365">n=1  1s  -13.6 eV</text>
    <line x1="120" y1="260" x2="520" y2="260" stroke="#888" stroke-width="2"/>
    <text x="90" y="265">n=2  2s/2p  -3.40 eV</text>
    <line x1="120" y1="170" x2="520" y2="170" stroke="#888" stroke-width="2"/>
    <text x="90" y="175">n=3  3d  -1.51 eV</text>
    <line x1="120" y1="90" x2="520" y2="90" stroke="#c33" stroke-width="2" stroke-dasharray="6 4"/>
    <text x="90" y="95">continuum  0 eV</text>
  </g>
  <!-- transitions -->
  <line x1="200" y1="360" x2="200" y2="260" stroke="#1a7f37" stroke-width="2" marker-end="url(#arr)"/>
  <text x="210" y="320" font-family="Helvetica" font-size="12" fill="#1a7f37">Lyman-alpha 121.6 nm (abs)</text>
  <line x1="330" y1="360" x2="330" y2="170" stroke="#1a7f37" stroke-width="2"/>
  <text x="340" y="280" font-family="Helvetica" font-size="12" fill="#1a7f37">Balmer series (abs)</text>
  <line x1="430" y1="260" x2="430" y2="170" stroke="#9a6700" stroke-width="2" marker-end="url(#arr)"/>
  <text x="380" y="220" font-family="Helvetica" font-size="12" fill="#9a6700">H-alpha 656.3 nm (em)</text>
  <defs><marker id="arr" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#1a7f37"/></marker></defs>
</svg>
"""
(DIAGRAMS / "energy_levels.svg").write_text(SVG_LEVELS, encoding="utf-8")

SVG_WAVE = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="300" viewBox="0 0 640 300">
  <rect width="640" height="300" fill="white"/>
  <text x="20" y="28" font-family="Helvetica" font-size="16" fill="#222">Superposition y1 + y2 — standing-wave fixture</text>
  <g stroke="#bbb" stroke-width="1">
    <line x1="40" y1="150" x2="600" y2="150"/>
    <line x1="40" y1="80" x2="40" y2="220"/>
    <line x1="600" y1="80" x2="600" y2="220"/>
  </g>
  <path d="M40,150 C120,60 200,240 280,150 S440,60 520,150 S600,120 600,150" fill="none" stroke="#31 77 191" stroke-width="2"/>
  <path d="M40,150 C120,240 200,60 280,150 S440,240 520,150 S600,180 600,150" fill="none" stroke="#d62728" stroke-width="2" stroke-dasharray="6 4"/>
  <path d="M40,150 C120,150 200,150 280,150 S440,150 520,150 S600,150 600,150" fill="none" stroke="#2ca02c" stroke-width="3"/>
  <text x="500" y="100" font-family="Helvetica" font-size="12" fill="#1f4e79">y1 = sin(kx-wt)</text>
  <text x="500" y="270" font-family="Helvetica" font-size="12" fill="#a02020">y2 = sin(kx+wt) dashed</text>
  <text x="500" y="290" font-family="Helvetica" font-size="12" fill="#2d7a2d">sum (green)</text>
</svg>
"""
# fix accidental space in color
SVG_WAVE = SVG_WAVE.replace("#31 77 191", "#1f4e79")
(DIAGRAMS / "wave_superposition.svg").write_text(SVG_WAVE, encoding="utf-8")

SVG_FLOW = """<svg xmlns="http://www.w3.org/2000/svg" width="680" height="300" viewBox="0 0 680 300">
  <rect width="680" height="300" fill="white"/>
  <text x="20" y="28" font-family="Helvetica" font-size="16" fill="#222">Experimental apparatus signal flow (fixture)</text>
  <g font-family="Helvetica" font-size="12" fill="#222">
    <rect x="40" y="110" width="120" height="60" rx="8" fill="#eef4ff" stroke="#3355aa"/>
    <text x="70" y="135">Function gen</text>
    <text x="62" y="152">1 kHz sine</text>
    <rect x="220" y="110" width="120" height="60" rx="8" fill="#eef4ff" stroke="#3355aa"/>
    <text x="238" y="135">RC circuit</text>
    <text x="246" y="152">tau=47ms</text>
    <rect x="400" y="60" width="130" height="55" rx="8" fill="#fff7e6" stroke="#aa7733"/>
    <text x="418" y="82">Oscilloscope</text>
    <text x="420" y="98">CH1/CH2</text>
    <rect x="400" y="190" width="130" height="55" rx="8" fill="#fff7e6" stroke="#aa7733"/>
    <text x="418" y="212">DAQ / logger</text>
    <text x="424" y="228">1 kS/s</text>
    <line x1="160" y1="140" x2="220" y2="140" stroke="#333" stroke-width="2" marker-end="url(#ar2)"/>
    <line x1="340" y1="130" x2="400" y2="88" stroke="#333" stroke-width="2" marker-end="url(#ar2)"/>
    <line x1="340" y1="150" x2="400" y2="218" stroke="#333" stroke-width="2" marker-end="url(#ar2)"/>
    <line x1="530" y1="115" x2="530" y2="190" stroke="#333" stroke-width="2" marker-end="url(#ar2)"/>
    <text x="540" y="160" font-family="Helvetica" font-size="11" fill="#555">trigger</text>
  </g>
  <defs><marker id="ar2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#333"/></marker></defs>
</svg>
"""
(DIAGRAMS / "apparatus_flow.svg").write_text(SVG_FLOW, encoding="utf-8")

# ---------------------------------------------------------------------------
# EXPANSION PACK — additional series
# ---------------------------------------------------------------------------

kb_J = 1.380649e-23
m_prot = 1.67262192369e-27

# 6. Maxwell-Boltzmann speed distribution f(v) for H2 at 300K, 1000K
mb_points = []
for T in (300.0, 1000.0):
    for v in linspace(100, 6000, 120):
        f = 4 * math.pi * (m_prot / (2 * math.pi * kb_J * T)) ** 1.5 * v * v * math.exp(-m_prot * v * v / (2 * kb_J * T))
        mb_points.append({"x": round(v, 2), "y": round(f, 8), "series": f"T={int(T)}K"})
write_series(
    "PHYS-DS-SERIES-MB-001", "maxwell_boltzmann_speed_distribution",
    "speed v", "probability density f(v)", "s/m",
    mb_points,
    {"model": "f(v)=4*pi*(m/2pi kT)^{3/2} v^2 exp(-m v^2 / 2 kT)",
     "params": {"gas": "H2", "molecule_mass_kg": 2 * m_prot},
     "notes": "Multi-series; peak shifts with sqrt(T)."},
)

# 7. Kepler orbit (elliptical, e=0.6) — parametric x,y
kepler_pts = []
e_kep, a_kep = 0.6, 1.0
for i in range(361):
    M = 2 * math.pi * i / 360
    # solve Kepler E - e sinE = M by Newton iteration
    E = M
    for _ in range(20):
        E = E - (E - e_kep * math.sin(E) - M) / (1 - e_kep * math.cos(E))
    xp = a_kep * (math.cos(E) - e_kep)
    yp = a_kep * math.sqrt(1 - e_kep**2) * math.sin(E)
    kepler_pts.append({"x": round(xp, 6), "y": round(yp, 6)})
write_series(
    "PHYS-DS-SERIES-KEPLER-001", "kepler_orbit_eccentric",
    "x (AU)", "y (AU)", "AU",
    kepler_pts,
    {"model": "Kepler equation E - e sinE = M; r = a(1 - e cosE)",
     "params": {"a_AU": a_kep, "eccentricity": e_kep},
     "notes": "Closed orbit; tests parametric/scatter rendering and focus offset."},
)

# 8. HR-diagram-like scatter: Teff (K) vs log luminosity for synthetic stars
hr_pts = []
spectral = [("O", 40000, -4.5), ("B", 15000, -1.5), ("A", 9000, 0.6),
            ("F", 7000, 0.9), ("G", 5800, 0.0), ("K", 4500, -0.5), ("M", 3200, -1.5)]
import random as _rnd
_r = _rnd.Random(7)
for si, (sp, teff, logL) in enumerate(spectral):
    for j in range(9):
        hr_pts.append({
            "x": round(teff * (1 + _r.uniform(-0.06, 0.06)), 0),
            "y": round(logL + _r.uniform(-0.4, 0.4), 3),
            "series": sp,
        })
# add red giants / white dwarfs for HR-diagram realism
for j in range(10):
    hr_pts.append({"x": round(4500 * (1 + _r.uniform(-0.1, 0.1)), 0),
                   "y": round(1.8 + _r.uniform(-0.3, 0.3), 3), "series": "RGB"})
for j in range(8):
    hr_pts.append({"x": round(15000 * (1 + _r.uniform(-0.1, 0.1)), 0),
                   "y": round(-1.5 + _r.uniform(-0.5, 0.3), 3), "series": "WD"})
write_series(
    "PHYS-DS-SERIES-HR-001", "stellar_hr_scatter",
    "effective temperature Teff", "log10 luminosity (Lsun)", "dex",
    hr_pts,
    {"model": "synthetic HR diagram fixture", "notes": "Scatter by spectral class; x-axis reversed convention (hot left)."},
)

# 9. Ising-like magnetization curve M(T) — synthetic mean-field-ish shape
ising_pts = [{"x": round(t, 3),
              "y": round((1 - t) ** 0.18 if t < 1 else 0.0, 5)} for t in linspace(0.05, 1.6, 160)]
write_series(
    "PHYS-DS-SERIES-ISING-001", "ising_magnetization_vs_temperature",
    "T/Tc", "magnetization M", "dimensionless",
    ising_pts,
    {"model": "synthetic M(T) curve; critical point at T/Tc=1", "notes": "Tests phase-transition curve rendering."},
)

# 10. Noise PSD: white + 1/f floor
noise_pts = [{"x": round(f, 4), "y": round(1e-9 + 2e-7 / f + 5e-10 * f, 12)}
             for f in [10 ** (i / 20) for i in range(0, 161)]]  # 1 Hz .. 1e8 Hz log
write_series(
    "PHYS-DS-SERIES-NOISE-001", "instrument_noise_psd",
    "frequency f", "power spectral density", "V^2/Hz",
    noise_pts,
    {"model": "S(f) = white + 1/f flicker floor", "notes": "Log-log axes; corner frequencies visible."},
)

# ---------------------------------------------------------------------------
# EXPANSION PACK — PNG plots
# ---------------------------------------------------------------------------

# maxwell-boltzmann speed distribution
mb_series = {}
for p in mb_points:
    mb_series.setdefault(p["series"], []).append((p["x"], p["y"] * 1e6))  # scale for display
mb_list = [(k, sorted(v)) for k, v in sorted(mb_series.items())]
save_line_plot("maxwell_speed.png", "Maxwell-Boltzmann Speed Distribution (H2)",
               "speed v (m/s)", "f(v) (1e-6 s/m)", mb_list, 0, 6000, 0, max(y for _, pts in mb_list for _, y in pts) * 1.05)

# kepler orbit (parametric x-y)
img = Image.new("RGB", (W, H), BG)
d, px, py = draw_axes(img, -1.7, 1.1, -0.9, 0.9, "Kepler Orbit e=0.6", "x (AU)", "y (AU)")
d.line([(px(p["x"]), py(p["y"])) for p in kepler_pts], fill=SERIES_COLORS[0], width=2)
# sun at focus
d.ellipse([px(-0.6) - 7, py(0.0) - 7, px(-0.6) + 7, py(0.0) + 7], fill=(255, 180, 60))
img.save(PLOTS / "kepler_orbit.png")

# HR diagram scatter
img = Image.new("RGB", (W, H), BG)
d, px, py = draw_axes(img, 2800, 42000, -5.5, 2.5, "HR Diagram (synthetic)", "Teff (K) — reversed", "log10 L/Lsun")
sp_colors = {"O": SERIES_COLORS[3], "B": SERIES_COLORS[2], "A": SERIES_COLORS[0],
             "F": SERIES_COLORS[1], "G": (255, 200, 60), "K": (220, 120, 40), "M": (200, 40, 40),
             "RGB": (60, 160, 60), "WD": (120, 120, 200)}
for p in hr_pts:
    col = sp_colors.get(p["series"], AXIS)
    d.ellipse([px(p["x"]) - 4, py(p["y"]) - 4, px(p["x"]) + 4, py(p["y"]) + 4], fill=col)
img.save(PLOTS / "hr_diagram.png")

# ising magnetization
ising_xy = [(p["x"], p["y"]) for p in ising_pts]
save_line_plot("ising_transition.png", "Magnetization vs T/Tc (Ising-like)",
               "T/Tc", "M", [("M(T)", ising_xy)], 0, 1.6, -0.05, 1.1)

# noise PSD log-log-ish (linear axes, wide range clipped)
img = Image.new("RGB", (W, H), BG)
d, px, py = draw_axes(img, 0, 100, 0, 3e-6, "Instrument Noise PSD (log-spaced f)", "f index", "S(f) (V^2/Hz)")
pts = [(i, p["y"]) for i, p in enumerate(noise_pts)]
d.line([(px(x), py(y)) for x, y in pts], fill=SERIES_COLORS[3], width=2)
img.save(PLOTS / "noise_psd.png")

# pendulum phase portrait (theta, omega) — integrate quickly
def _pendulum_traj(theta0_deg, T=30.0, dt=0.01):
    th, om = math.radians(theta0_deg), 0.0
    out = []
    t = 0.0
    while t < T:
        out.append((th, om))
        # leapfrog
        om += -(9.81 / 1.0) * math.sin(th) * dt
        th += om * dt
        t += dt
    return out

img = Image.new("RGB", (W, H), BG)
d, px, py = draw_axes(img, -3.5, 3.5, -8, 8, "Pendulum Phase Portrait", "theta (rad)", "omega (rad/s)")
for th0 in (15, 60, 120):
    traj = _pendulum_traj(th0)
    col = SERIES_COLORS[(15, 60, 120).index(th0) % len(SERIES_COLORS)]
    d.line([(px(t), py(o)) for t, o in traj[::3]], fill=col, width=1)
img.save(PLOTS / "pendulum_phase.png")

# ---------------------------------------------------------------------------
# EXPANSION PACK — SVG diagrams
# ---------------------------------------------------------------------------

SVG_BAND = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="380" viewBox="0 0 640 380">
  <rect width="640" height="380" fill="white"/>
  <text x="20" y="28" font-family="Helvetica" font-size="16" fill="#222">Silicon band structure (schematic fixture)</text>
  <g font-family="Helvetica" font-size="12" fill="#222">
    <!-- axes -->
    <line x1="60" y1="320" x2="600" y2="320" stroke="#333" stroke-width="1.5"/>
    <line x1="60" y1="320" x2="60" y2="60" stroke="#333" stroke-width="1.5"/>
    <text x="580" y="345" font-size="12">k</text>
    <text x="20" y="70" font-size="12">E</text>
    <!-- conduction band -->
    <path d="M60,140 C160,140 200,110 320,110 C440,110 480,140 600,140" fill="none" stroke="#1a7f37" stroke-width="2.5"/>
    <text x="470" y="100" fill="#1a7f37">conduction band</text>
    <!-- valence band -->
    <path d="M60,250 C160,250 200,280 320,280 C440,280 480,250 600,250" fill="none" stroke="#1f4e79" stroke-width="2.5"/>
    <text x="470" y="300" fill="#1f4e79">valence band</text>
    <!-- gap -->
    <line x1="300" y1="130" x2="300" y2="260" stroke="#c33" stroke-width="1.5" stroke-dasharray="5 4"/>
    <text x="312" y="200" fill="#c33">Eg ~ 1.12 eV</text>
    <!-- electron/hole -->
    <circle cx="330" cy="112" r="6" fill="#1a7f37"/>
    <circle cx="310" cy="278" r="6" fill="#fff" stroke="#1f4e79" stroke-width="2"/>
    <text x="340" y="116" fill="#1a7f37">e-</text>
    <text x="322" y="300" fill="#1f4e79">h+</text>
  </g>
</svg>
"""
(DIAGRAMS / "band_structure.svg").write_text(SVG_BAND, encoding="utf-8")

SVG_LENS = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="340" viewBox="0 0 640 340">
  <rect width="640" height="340" fill="white"/>
  <text x="20" y="28" font-family="Helvetica" font-size="16" fill="#222">Thin convex lens ray diagram (fixture)</text>
  <!-- principal axis -->
  <line x1="40" y1="180" x2="600" y2="180" stroke="#888" stroke-width="1"/>
  <!-- lens -->
  <path d="M320,80 C360,140 360,220 320,280 C280,220 280,140 320,80 Z" fill="#dbeafe" stroke="#3355aa" stroke-width="2"/>
  <text x="330" y="310" font-family="Helvetica" font-size="12" fill="#3355aa">f = 20 cm</text>
  <!-- object arrow -->
  <line x1="120" y1="180" x2="120" y2="90" stroke="#222" stroke-width="3" marker-end="url(#arr3)"/>
  <text x="105" y="200" font-family="Helvetica" font-size="12" fill="#222">object</text>
  <!-- ray 1: parallel then through focal -->
  <line x1="120" y1="90" x2="320" y2="90" stroke="#c33" stroke-width="1.5"/>
  <line x1="320" y1="90" x2="560" y2="270" stroke="#c33" stroke-width="1.5"/>
  <!-- ray 2: through center -->
  <line x1="120" y1="90" x2="480" y2="270" stroke="#2d7a2d" stroke-width="1.5"/>
  <!-- image arrow -->
  <line x1="480" y1="270" x2="480" y2="180" stroke="#222" stroke-width="3" marker-end="url(#arr3)"/>
  <text x="470" y="290" font-family="Helvetica" font-size="12" fill="#222">image (inverted)</text>
  <defs><marker id="arr3" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#222"/></marker></defs>
</svg>
"""
(DIAGRAMS / "lens_system.svg").write_text(SVG_LENS, encoding="utf-8")

SVG_ORBIT = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="420" viewBox="0 0 640 420">
  <rect width="640" height="420" fill="#05070f"/>
  <text x="20" y="28" font-family="Helvetica" font-size="16" fill="#cfe3ff">Planetary orbit diagram (fixture)</text>
  <!-- star field -->
  <g fill="#8899bb">
    <circle cx="80" cy="80" r="1.2"/><circle cx="200" cy="50" r="1"/><circle cx="540" cy="90" r="1.4"/>
    <circle cx="600" cy="200" r="1"/><circle cx="120" cy="330" r="1.2"/><circle cx="500" cy="360" r="1"/>
    <circle cx="350" cy="60" r="1.1"/><circle cx="60" cy="250" r="1"/><circle cx="580" cy="300" r="1.3"/>
  </g>
  <!-- sun -->
  <circle cx="320" cy="210" r="16" fill="#ffb347"/>
  <circle cx="320" cy="210" r="24" fill="none" stroke="#ffb347" stroke-width="1" opacity="0.5"/>
  <!-- orbit ellipse e=0.5 -->
  <ellipse cx="320" cy="210" rx="220" ry="140" fill="none" stroke="#4a7fd4" stroke-width="1.5" stroke-dasharray="5 4"/>
  <!-- perihelion/aphelion labels -->
  <text x="330" y="195" font-family="Helvetica" font-size="12" fill="#8899bb">star at focus</text>
  <text x="505" y="205" font-family="Helvetica" font-size="12" fill="#8899bb">aphelion</text>
  <text x="130" y="205" font-family="Helvetica" font-size="12" fill="#8899bb">perihelion</text>
  <!-- planet -->
  <circle cx="140" cy="210" r="7" fill="#6fb3ff"/>
  <text x="152" y="232" font-family="Helvetica" font-size="12" fill="#6fb3ff">planet</text>
</svg>
"""
(DIAGRAMS / "orbit_diagram.svg").write_text(SVG_ORBIT, encoding="utf-8")

# ---------------------------------------------------------------------------
# EXPANSION PACK 2 — additional series
# ---------------------------------------------------------------------------

# 11. CMB blackbody at 2.725 K vs Galactic foreground (synthetic)
cmb_points = []
for f_ghz in linspace(30, 3000, 140):
    nu = f_ghz * 1e9
    cmb = planck(nu, 2.725) * 1e20  # scale for display
    fg = 0.5 * (30.0 / f_ghz) ** 2.7  # dust/synchrotron-ish foreground dominating low f
    cmb_points.append({"x": round(f_ghz, 2), "y": round(cmb + fg, 6), "series": "CMB+dust"})
    cmb_points.append({"x": round(f_ghz, 2), "y": round(cmb, 6), "series": "CMB only"})
write_series(
    "PHYS-DS-SERIES-CMB-001", "cmb_blackbody_spectrum",
    "frequency", "spectral radiance (scaled)", "arb.",
    cmb_points,
    {"model": "Planck(T=2.725K) + power-law foreground", "notes": "Peak ~160 GHz; tests log-axis spectrum rendering."},
)

# 12. Fraunhofer-style absorption line spectrum (solar)
line_pts = []
base_lambda = linspace(380, 700, 400)  # nm
# precompute gaussian dips at known line wavelengths
line_wls = [393.4, 396.8, 430.8, 486.1, 517.3, 589.0, 656.3, 687.0]
for lam in base_lambda:
    depth = sum(math.exp(-((lam - w) ** 2) / (2 * 0.15 ** 2)) * 0.6 for w in line_wls)
    continuum = 1.0 - 0.15 * (lam - 380) / 320  # gentle slope
    line_pts.append({"x": round(lam, 2), "y": round(max(0.0, continuum - depth), 5),
                     "line": next((f"{w}nm" for w in line_wls if abs(lam - w) < 0.3), "")})
write_series(
    "PHYS-DS-SERIES-SPEC-001", "solar_absorption_line_spectrum",
    "wavelength", "relative intensity", "normalized",
    line_pts,
    {"model": "continuum minus Gaussian absorption dips", "notes": "Emission_lines.jsonl records mark positions; 'line' key labels dips."},
)

# 13. Logistic growth curve
log_pts = [{"x": round(t, 3), "y": round(1.0 / (1.0 + math.exp(-1.2 * (t - 10.0))), 6)}
           for t in linspace(0, 20, 200)]
write_series(
    "PHYS-DS-SERIES-GROWTH-001", "logistic_growth_curve",
    "time", "population fraction", "normalized",
    log_pts,
    {"model": "P(t)=K/(1+exp(-r(t-t0)))", "params": {"K": 1.0, "r": 1.2, "t0": 10.0},
     "notes": "Sigmoid; carrying-capacity asymptote."},
)

# 14. Orbital decay (satellite altitude vs time, exponential-ish drag)
decay_pts = []
alt0, tau_decay = 400.0, 45.0  # km, days-ish scale
for t in linspace(0, 120, 241):
    alt = 180.0 + (alt0 - 180.0) * math.exp(-t / tau_decay) + 0.02 * t  # slow reboost trend
    decay_pts.append({"x": round(t, 3), "y": round(alt, 4)})
write_series(
    "PHYS-DS-SERIES-DECAY-001", "satellite_altitude_decay",
    "time (days)", "altitude", "km",
    decay_pts,
    {"model": "alt(t) = h_min + (h0-h_min) e^{-t/tau} + reboost drift", "notes": "Monotonic decay to operational floor."},
)

# ---------------------------------------------------------------------------
# EXPANSION PACK 2 — PNG plots
# ---------------------------------------------------------------------------

# CMB spectrum
cmb_series = {}
for p in cmb_points:
    cmb_series.setdefault(p["series"], []).append((p["x"], p["y"]))
cmb_list = [(k, sorted(v)) for k, v in sorted(cmb_series.items())]
save_line_plot("cmb_spectrum.png", "CMB Blackbody + Foreground (synthetic)",
               "frequency (GHz)", "spectral radiance (scaled)", cmb_list, 0, 3000, 0, max(y for _, pts in cmb_list for _, y in pts) * 1.05)

# absorption line spectrum
save_line_plot("absorption_lines.png", "Solar Absorption Line Spectrum (synthetic)",
               "wavelength (nm)", "relative intensity", [("continuum-lines", [(p["x"], p["y"]) for p in line_pts])],
               380, 700, 0, 1.1)

# logistic growth
save_line_plot("logistic_growth.png", "Logistic Growth P(t)",
               "time", "population fraction", [("P(t)", [(p["x"], p["y"]) for p in log_pts])], 0, 20, 0, 1.1)

# orbital decay
save_line_plot("orbital_decay.png", "Satellite Altitude Decay",
               "time (days)", "altitude (km)", [("alt(t)", [(p["x"], p["y"]) for p in decay_pts])], 0, 120, 150, 420)

# ---------------------------------------------------------------------------
# EXPANSION PACK 2 — SVG diagrams
# ---------------------------------------------------------------------------

SVG_BINDING = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360">
  <rect width="640" height="360" fill="white"/>
  <text x="20" y="28" font-family="Helvetica" font-size="16" fill="#222">Nuclear binding energy per nucleon (semi-empirical)</text>
  <g font-family="Helvetica" font-size="11" fill="#222">
    <line x1="60" y1="300" x2="600" y2="300" stroke="#333" stroke-width="1.5"/>
    <line x1="60" y1="300" x2="60" y2="50" stroke="#333" stroke-width="1.5"/>
    <text x="580" y="322" font-size="12">A</text>
    <text x="25" y="60" font-size="12">B/A (MeV)</text>
    <!-- curve: rises to Fe-56 peak ~8.8 then declines -->
    <path d="M60,290 C140,250 200,180 260,140 C320,110 380,105 420,108 C480,112 560,160 600,190"
          fill="none" stroke="#1a7f37" stroke-width="2.5"/>
    <circle cx="420" cy="108" r="6" fill="#c33"/>
    <text x="430" y="105" fill="#c33">Fe-56 peak 8.8 MeV</text>
    <text x="80" y="310" fill="#555">U-238 ~7.6 MeV</text>
    <text x="500" y="310" fill="#555">fusion left / fission right</text>
  </g>
</svg>
"""
(DIAGRAMS / "binding_energy_curve.svg").write_text(SVG_BINDING, encoding="utf-8")

SVG_SOLAR = """<svg xmlns="http://www.w3.org/2000/svg" width="680" height="400" viewBox="0 0 680 400">
  <rect width="680" height="400" fill="#05070f"/>
  <text x="20" y="28" font-family="Helvetica" font-size="16" fill="#cfe3ff">Solar system orbits (schematic, not to scale)</text>
  <circle cx="340" cy="210" r="14" fill="#ffb347"/>
  <g fill="none" stroke-width="1">
    <ellipse cx="340" cy="210" rx="60" ry="60" stroke="#4a7fd4"/>
    <ellipse cx="340" cy="210" rx="100" ry="100" stroke="#4a7fd4"/>
    <ellipse cx="340" cy="210" rx="145" ry="145" stroke="#4a7fd4"/>
    <ellipse cx="340" cy="210" rx="195" ry="195" stroke="#4a7fd4"/>
    <ellipse cx="340" cy="210" rx="245" ry="245" stroke="#4a7fd4"/>
    <ellipse cx="340" cy="210" rx="290" ry="290" stroke="#4a7fd4"/>
    <ellipse cx="340" cy="210" rx="320" ry="320" stroke="#4a7fd4" stroke-dasharray="4 4"/>
    <ellipse cx="340" cy="210" rx="350" ry="350" stroke="#4a7fd4" stroke-dasharray="4 4"/>
  </g>
  <g font-family="Helvetica" font-size="11" fill="#8899bb">
    <circle cx="400" cy="210" r="4" fill="#6fb3ff"/><text x="410" y="214">Mercury</text>
    <circle cx="340" cy="110" r="5" fill="#e8b06f"/><text x="350" y="114">Venus</text>
    <circle cx="185" cy="210" r="6" fill="#3fa7d6"/><text x="195" y="214">Earth</text>
    <circle cx="340" cy="460" r="5" fill="#d66"/><text x="350" y="464">Mars</text>
    <circle cx="630" cy="210" r="9" fill="#d8a24a"/><text x="640" y="214">Jupiter</text>
    <circle cx="340" cy="-140" r="8" fill="#e3c87a"/><text x="350" y="-136">Saturn</text>
  </g>
</svg>
"""
(DIAGRAMS / "solar_system.svg").write_text(SVG_SOLAR, encoding="utf-8")

SVG_WAVEGUIDE = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="340" viewBox="0 0 640 340">
  <rect width="640" height="340" fill="white"/>
  <text x="20" y="28" font-family="Helvetica" font-size="16" fill="#222">Dielectric slab waveguide modes (schematic)</text>
  <g font-family="Helvetica" font-size="12" fill="#222">
    <!-- slab -->
    <rect x="120" y="120" width="400" height="100" fill="#eaf2ff" stroke="#3355aa" stroke-width="2"/>
    <text x="500" y="175" font-size="12" fill="#3355aa">core n1</text>
    <text x="20" y="60" font-size="12" fill="#555">cladding n2 &lt; n1</text>
    <!-- TE0 mode -->
    <path d="M130,170 C200,150 280,150 350,170 C420,190 480,190 530,170" fill="none" stroke="#c33" stroke-width="2"/>
    <text x="540" y="140" fill="#c33">TE0</text>
    <!-- TE1 mode -->
    <path d="M130,170 C180,120 240,120 290,170 C340,220 400,220 450,170 C480,140 510,140 530,170" fill="none" stroke="#2d7a2d" stroke-width="2"/>
    <text x="540" y="120" fill="#2d7a2d">TE1</text>
    <!-- evanescent tails -->
    <path d="M130,170 C130,90 200,90 290,170" fill="none" stroke="#999" stroke-width="1" stroke-dasharray="4 3"/>
    <path d="M530,170 C530,250 460,250 370,170" fill="none" stroke="#999" stroke-width="1" stroke-dasharray="4 3"/>
    <text x="140" y="100" fill="#777">evanescent decay in cladding</text>
  </g>
</svg>
"""
(DIAGRAMS / "waveguide_modes.svg").write_text(SVG_WAVEGUIDE, encoding="utf-8")

print("Generated series, TSV/JSONL fixtures, PNG plots, and SVG diagrams under", ROOT)
