---
title: "D058 — Surface Chemistry and Interfaces"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D058_surface_chemistry_interfaces.md
document_type: document
last_reviewed: 2026-11-24
---
# D058 — Surface Chemistry and Interfaces
- Domain ID: D058
- Department: XII — Solutions, Interfaces and Colloidal Systems
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 expansion: Wilhelmy plate tensiometry,
  sessile-drop spherical-cap geometry, Gibbs elasticity/foam-film
  stability, line-tension correction, heterogeneous nucleation
  f(θ), Washburn imbibition)
- Authoring agent: L
- Status: draft
- Cross-references: D005, D028, D029, D056, D057, D059, D060, D090

## 1. Definition and scope

Surface chemistry and interfacial science treats phenomena occurring at the
boundary between phases — gas/liquid, gas/solid, liquid/liquid,
liquid/solid, solid/solid — where atoms experience asymmetric bonding and
energetics differ from the bulk. It covers surface energy and tension,
wetting, adhesion and cohesion, thin films, electrochemistry at interfaces
(cross-ref D028), and the molecular structure of interfaces.

## 2. Historical development

- Newton, Laplace, Young, and Gauss formulated capillarity and surface
  tension concepts in the 18th–19th centuries.
- Gibbs (1878) developed the thermodynamics of interfaces — surface excess
  quantities and the Gibbs adsorption equation.
- Langmuir (1916–1932) pioneered monololecular films and the Langmuir
  isotherm; Nobel 1932.
- Cassie and Baxter described composite wetting (1944–1948); Wenzel (1936)
  described homogeneous roughness wetting.
- Frenkel–Halsey–Hill multilayer adsorption; BET (Brunauer–Emmett–Teller,
  1938) extended Langmuir to multilayers.
- Modern: AFM/STM single-molecule measurements, sum-frequency generation
  spectroscopy (interface-selective), molecular dynamics of interfaces.

## 3. Fundamental thermodynamics

### 3.1 Surface tension and surface energy
For a pure liquid, surface tension γ (J m⁻² = N m⁻¹) is the reversible work
to create unit area of surface:

    dG = γ dA   (at constant T, p, composition)

For a one-component liquid the surface energy σ and surface tension γ are
equal (σ = γ, neglecting elastic/stretching terms — the Shuttleworth
correction ∂σ/∂ε differs only for solid surfaces where surface stress ≠
surface energy).

### 3.2 Young's equation — wetting
A droplet on a solid in equilibrium with vapor satisfies

    γ_SV = γ_SL + γ_LV cos θ

where γ_SV, γ_SL, γ_LV are solid–vapor, solid–liquid, liquid–vapor surface
energies and θ the contact angle measured through the liquid.

- θ < 90°: hydrophilic (wetting); θ > 90°: hydrophobic; θ ≈ 0: complete
  wetting; θ = 180°: complete non-wetting.
- Work of adhesion (Dupré): W_a = γ_LV(1 + cos θ).
- Work of cohesion: W_c = 2γ_LV.
- Spreading coefficient S = γ_SV − (γ_SL + γ_LV) = γ_LV(cos θ − 1) ≤ 0 for
  equilibrium droplets; S ≥ 0 implies complete spreading.

Representative surface tensions of pure liquids at 20 °C (mN m⁻¹;
established standard values): water 72.8; mercury 485–486; ethanol 22.4;
benzene 28.9; n-hexane 18.4; glycerol 63.4; olive oil ~32 (approx.);
silicone oils ~20 (approx.). Temperature dependence near T_c follows
Eötvös rule: γ(MV)^(2/3) = k(T_c − T), and Guggenheim's γ ∝ (1−T/T_c)^1.26
(approximate scaling, established).

### 3.3 Gibbs adsorption equation
For a solution interface, surface excess concentration Γ_i relates to
surface tension derivative:

    dγ = −Σ_i Γ_i dμ_i = −RT Σ_i Γ_i d ln a_i

For a binary solvent (1)–solute (2) at fixed T:

    −dγ/d ln a₂ = RT Γ₂^(1)

Γ₂^(1) is the surface excess relative to the Gibbs dividing surface.
Positive adsorption lowers γ (surfactants); negative adsorption (salting-out
species, inorganic ions on water) raises it — consistent with the
Hofmeister series (D056).

### 3.4 Temperature and pressure dependence
- dγ/dT = −s^σ (surface entropy per area) — always negative for pure liquids.
- Surface tension decreases with temperature; vanishes at critical point.
- Pressure effect is small for liquids; significant near critical points.

## 4. Atomic and molecular structure of interfaces

- Liquid surfaces: density profile decays from bulk to vapor over ~0.3–0.5 nm
  (a few molecular diameters); capillary-wave roughness adds broadening.
  Molecules at the surface are under-coordinated → anisotropic orientation
  (e.g., water O–H bonds tilt outward; SFG spectroscopy shows distinct
  surface water species — established experimentally).
- Solid surfaces: ideal low-index planes have lowest γ_s; surface
  reconstruction (e.g., Si(111) 7×7) lowers energy; defects (steps, kinks,
  vacancies) dominate reactivity.
- Interface widths: liquid–liquid interfaces are diffuse (~1 nm); solid–liquid
  interfaces can be molecularly sharp or have adsorbed layers (see D059).

## 5. Contact angle and wetting on rough/heterogeneous surfaces

- Wenzel state (homogeneous roughness r): cos θ_W = r cos θ_Y.
- Cassie–Baxter state (composite, air trapped): cos θ_CB = f₁ cos θ_Y − f₂
  with f₁, f₂ area fractions of solid and air.
- Contact-angle hysteresis: advancing θ_a > receding θ_r; difference
  reflects pinning by defects/heterogeneity; Young's equation gives an
  idealized equilibrium angle.
- Superhydrophobic surfaces: θ > 150° with low hysteresis require both
  hydrophobic chemistry AND roughness (Cassie state) — biomimetic (lotus
  effect) applications.
- Electrowetting: γ_LV(V) = γ_LV(0) − ½ c V² (Lippmann equation), c =
  capacitance per area; used in displays and lab-on-chip (D097 cross-ref).

## 6. Adsorption at interfaces (bridge to D059)

The adsorption equation connects surface excess to chemical potential; the
Langmuir, BET, and GAB isotherms are detailed in D059. Key surface-chemistry
results:

- Surface excess Γ_max and equilibrium constant K_L from Langmuir fit give
  molecular footprint area a_m = 1/(N_A Γ_max) — used to estimate molecular
  size/orientation at the interface.
- Surface pressure Π_s = γ₀ − γ measures film pressure; 2D equations of
  state: Π_s = k_BT/A for ideal gas film; van der Waals–like 2D analogs for
  nonideal films.
- Traube's rule: homologous surfactants reduce surface tension more
  effectively per molecule with increasing chain length (effectiveness ∝
  chain length); efficiency order follows chain length and headgroup.
- Surface equation of state for insoluble monolayers (von Szyszkowski,
  Frumkin, van der Waals 2D): Π_s = −(RT/A_m) ln(1 − A_m/A) etc.

## 7. Thin films and interfacial forces

- Disjoining pressure Π(h) is the excess pressure in a film of thickness h
  relative to bulk: Π(h) = −∂G/∂h; its sign determines wetting/spreading.
- Derjaguin approximation relates film interactions to force between curved
  surfaces: F(D)/R = 2π W(D), where W(D) is interaction free energy per unit
  area between plates.
- van der Waals film forces: Π_vdW ∝ −A_H/(6π h³) for non-retarded films.
- Structural (solvation) forces: oscillatory Π(h) from molecular layering in
  confined liquids — measured by surface-force apparatus (SFA) and AFM;
  range ~ molecular diameter, amplitude decays over a few layers.
- Capillary condensation: vapor condenses in pores below saturation
  pressure given by the Kelvin equation (D059 detailed).

## 8. Electrochemistry of interfaces

- Electrical double layer: surface charge σ balanced by diffuse counterion
  cloud; Gouy–Chapman model gives diffuse-layer potential decay
  ψ(x) = ψ_d exp(−κx) with Debye length κ⁻¹ (D056 equations).
- Stern layer: compact layer of specifically adsorbed ions/hydrated ions
  in series with diffuse layer; total capacitance C = (1/C_Stern +
  1/C_diffuse)⁻¹ — Grahame equation relates σ to diffuse potential.
- PZC (point of zero charge) vs IEP (isoelectric point): PZC is pH of zero
  surface charge; IEP is pH of zero zeta potential — they differ when
  specific adsorption occurs (established distinction).
- Zeta potential and electrophoresis (see D057, D023/D028 cross-refs).
- Interfacial electron transfer kinetics: Marcus theory (D028) gives
  k_ET ∝ exp(−(ΔG‡)/k_BT), ΔG‡ = (λ + ΔG°)²/(4λ), λ reorganization energy;
  at electrodes, Butler–Volmer kinetics.

## 9. Surface reactions and catalysis

- Surface science techniques (UHV): LEED, AES, XPS, STM/AFM, TPD
  (temperature-programmed desorption gives adsorption enthalpies),
  IRAS (surface-sensitive IR).
- Langmuir–Hinshelwood vs Eley–Rideal mechanisms for catalytic reactions;
  adsorption enthalpies ΔH_ads typically −20 to −200 kJ mol⁻¹
  (physisorption ~−10 to −40; chemisorption ~−40 to −500).
- Structure sensitivity: catalytic activity depends on surface facet and
  defect density; single-atom catalysts maximize utilization (D029/D038).
- Surface reconstruction and adsorbate-induced restructuring observed
  in situ by STM/AFM.

## 10. Experimental methods

- Contact angle goniometry (sessile drop, captive bubble, Wilhelmy plate).
- Pendant drop / spinning drop tensiometry for γ_LV.
- Ellipsometry and X-ray reflectivity (XRR) for film thickness/density.
- AFM force spectroscopy: direct measurement of interaction potentials and
  adhesion forces; single-molecule force spectroscopy for ligand–receptor.
- SFG (sum-frequency generation): interface-specific vibrational spectra —
  only interfaces are SFG-active (centrosymmetry broken).
- QCM-D (quartz crystal microbalance with dissipation): adsorbed mass and
  viscoelastic properties of films in real time.
- Neutron/X-ray reflectivity: density profiles across buried interfaces.
- SFA (surface forces apparatus): forces vs separation down to 0.1 nm.

## 11. Quantitative chemistry

- Laplace pressure inside curved interface: ΔP = γ(1/R₁ + 1/R₂);
  for sphere ΔP = 2γ/R; for cylinder ΔP = γ/R.
- Kelvin equation: ln(p/p₀) = −2γV_m/(rRT) for concave meniscus
  (capillary condensation), or RT ln(p/p₀) = 2γV_m/(rρ_l) — sign conventions
  per geometry; see D059.
- Surface excess formalism: Γ_i = n_i^σ/A with Gibbs dividing surface;
  relative adsorption Γ_i^(1) = Γ_i − Γ_1 (x_i/x_1 ratios).
- Spreading coefficient S = γ_SV − γ_SL − γ_LV.
- Lippmann equation: dγ/dV = −c (per unit area) for electrowetting.
- Young–Dupré: W_a = γ_LV(1 + cos θ).
- Interface thermodynamics: dγ = −s^σ dT − Σ Γ_i dμ_i at constant p.

### 11.1 Worked example — Young's equation, adhesion and spreading

Water (γ_LV = 72.8 mN m⁻¹ at 20 °C) on two surfaces:

Clean glass, θ = 20°: cos θ = 0.940.

    γ_SV − γ_SL = γ_LV cos θ = 68.4 mN m⁻¹
    W_a = γ_LV(1 + cos θ) = 72.8 × 1.940 = 141 mJ m⁻²
    W_c = 2γ_LV = 146 mJ m⁻²

W_a ≈ W_c → water nearly completely wets glass (θ → 0 would be complete
wetting). On PTFE (θ ≈ 108°): cos θ = −0.309,

    W_a = 72.8 × 0.691 = 50.3 mJ m⁻² ≈ W_c/3

— adhesion is only about a third of cohesion, hence poor wetting and
high contact angle. The spreading coefficient for a liquid on its own
pure solid is always ≤ 0 at equilibrium; S > 0 is the signature of
complete wetting (e.g., water on clean mica, θ ≈ 0°).

### 11.2 Worked example — Wenzel vs Cassie–Baxter on a rough surface

Take a hydrophobic surface with Young angle θ_Y = 110° (cos θ_Y = −0.342).

Wenzel (homogeneous roughness, r = 1.5):

    cos θ_W = r cos θ_Y = 1.5 × (−0.342) = −0.513 → θ_W = 121°

Roughness amplifies hydrophobicity. But if air is trapped in the
roughness (Cassie–Baxter) with solid fraction f_s = 0.15, f_v = 0.85:

    cos θ_CB = f_s cos θ_Y + f_v cos θ_V = 0.15(−0.342) + 0.85(−1)
             = −0.901 → θ_CB = 154°

→ superhydrophobic (θ > 150°) with low hysteresis only if the Cassie
state is metastable. The breakthrough pressure for the air layer is set
by Laplace pressure across the composite interface, of order
2γ_LV/⟨r_pore⟩ — for µm-scale textures this is ~10²–10³ Pa (order of
magnitude; unverified for a specific texture), so rain impact can
collapse the state. This is the physics behind lotus-effect coatings.

### 11.3 Worked example — Gibbs adsorption gives a molecular footprint

For an anionic surfactant (SDS-type) at 25 °C in the dilute regime,
suppose γ falls linearly with ln a_surfactant: −dγ/d ln a = 12.0 mN m⁻¹
(= 0.012 J m⁻² per unit ln activity). Then

    Γ = (−dγ/d ln a)/(RT) = 0.012/(8.314 × 298.15) = 4.84×10⁻⁶ mol m⁻²

At saturation coverage, molecular footprint:

    a_m = 1/(N_A Γ) = 1/(6.022×10²³ × 4.84×10⁻⁶)
        = 3.43×10⁻¹⁹ m² = 0.343 nm²

i.e., an effective headgroup diameter √a_m ≈ 0.59 nm — the right order
for a sulfate headgroup plus hydration shell (close-packed area per
molecule ~0.4–0.5 nm²). This is exactly how Langmuir-film workers
convert surface-pressure isotherms into molecular areas and tilt angles
(§6). Traube's rule context: adding one CH₂ to the alkyl chain of a
homologous surfactant lowers the concentration needed for a given γ
depression by roughly a factor of 3 — effectiveness ∝ chain length.

### 11.4 Worked example — Laplace pressure and the Kelvin equation

Water at 20 °C: γ = 72.8 mN m⁻¹, V_m = 18.0 cm³ mol⁻¹.

Laplace pressure inside a spherical droplet of radius R:

    ΔP = 2γ/R

    R = 1 mm:  ΔP = 146 Pa (negligible vs 101 kPa atmosphere)
    R = 1 µm:  ΔP = 146 kPa > atmospheric pressure

The µm result explains why pure-water cloud droplets cannot exist:
the required Laplace pressure exceeds atmospheric pressure, so droplets
need dissolved solute to lower vapor pressure (Köhler theory). It also
explains capillary rise h = 2γ cos θ/(ρ g r) — for water in a 1 mm
capillary, h ≈ 15 mm (cos θ ≈ 1, ρ = 1000 kg m⁻³).

Kelvin equation for a concave meniscus of Kelvin radius r_k = 1 µm:

    ln(p/p₀) = 2γV_m/(r_k RT)
             = 2(0.0728)(18.0×10⁻⁶)/(10⁻⁶ × 8.314 × 298.15)
             = 2.62×10⁻⁶/2.48×10⁻³ = 1.06×10⁻³

→ p/p₀ = 1.0011: condensation begins 0.11% *below* saturation for a
1 µm meniscus. At r_k = 10 nm the same formula gives ln(p/p₀) = 0.106,
p/p₀ ≈ 0.90 — an order-of-magnitude stronger curvature effect, which is
the basis of capillary condensation in mesopores (see D059 §6.3).

### 11.5 Worked example — disjoining pressure order of magnitude

For a water film of thickness h = 5 nm on a hydrophilic surface with
Hamaker constant A_H ≈ 2×10⁻²⁰ J (order of magnitude for water films;
unverified):

    Π_vdW = −A_H/(6π h³) = −2e-20/(6π × 1.25e-25)
           ≈ −8.5×10³ Pa ≈ −0.085 atm

A modest but non-negligible suction. Structural solvation forces in the
same film oscillate with amplitude of order 10⁶–10⁷ Pa per molecular
layer (typical SFA-measured values; order of magnitude only) and decay
over ~1 nm — they dominate wetting of atomically smooth surfaces but
average out on rough ones.

### 11.6 Worked example — electrowetting contact-angle change

The Lippmann equation gives the voltage-dependent surface tension of
the liquid–vapor interface in an electrowetting cell (dielectric layer
of capacitance per area c):

    γ_LV(V) = γ_LV(0) − ½ c V²

Consider a 1 µm-thick dielectric with ε_r = 4: c = ε₀ε_r/d =
3.54×10⁻¹¹/10⁻⁶ = 3.5×10⁻⁵ F m⁻². At V = 50 V:

    Δγ = ½(3.5×10⁻⁵)(2500) = 0.044 J m⁻² = 44 mN m⁻¹

— a 60% reduction of water's surface tension (this is a simplified
single-capacitor estimate; real electrowetting cells have series
capacitances of dielectric and double layer, so effective c is lower —
flag as order-of-magnitude). For a surface with γ_SV − γ_SL = +36 mN m⁻¹
and γ_LV = 72.8 mN m⁻¹ (θ₀ = 60°, cos θ₀ = 0.5): at V = 50 V the
numerator of Young's equation drops to 36 − 44 = −8 mN m⁻¹ while
γ_LV also decreases to ~29 mN m⁻¹ → cos θ ≈ −0.28 → θ ≈ 106°: the drop
switches from wetting to non-wetting. Voltage therefore tunes contact
angle by tens of degrees — the operating principle of electrowetting
displays and digital microfluidics (D097 cross-ref). Saturation occurs
when the dielectric or electrochemical stability limit is reached,
typically ~50–150 V for ~100 nm–1 µm dielectrics (order of magnitude).

### 11.7 Worked example — Szyszkowski surface equation of state

For an insoluble or weakly soluble surfactant monolayer obeying
Langmuir adsorption, the 2D equation of state is the Szyszkowski
equation:

    γ₀ − γ = RTΓ_∞ ln(1 + c/a)

with Γ_∞ = saturation surface excess and a the half-saturation
constant. For Γ_∞ = 3.0×10⁻⁶ mol m⁻²: RTΓ_∞ = 2478 × 3e-6 = 7.4 mN m⁻¹.
At c/a = 10:

    Δγ = 7.4 × ln(11) = 7.4 × 2.40 = 17.8 mN m⁻¹ → γ = 72.8 − 17.8 = 55.0

Surface pressure Π_s = γ₀ − γ = 17.8 mN m⁻¹; converting to a 2D
molecular area via Π_s = k_BT/A gives A ≈ k_BT/Π_s =
4.11×10⁻²¹/0.0178 = 2.3×10⁻¹⁹ m² = 0.23 nm² — smaller than a close-
packed headgroup area (~0.4 nm²), consistent with the Langmuir coverage
θ = c/(a+c) = 10/11 ≈ 0.91 (sub-saturation). The two routes (Γ from
Gibbs adsorption vs Π_s = k_BT/A) agree only in the ideal-gas limit;
at high coverage the van der Waals–like 2D correction
(Π_s + α/A²)(A − A₀) = k_BT is needed (§6).

### 11.8 Worked example — capillary length: where gravity beats surface tension

The Bond number Bo = Δρ g L²/γ compares gravitational to capillary
forces. The capillary length ℓ_c = √(γ/Δρg) for water at 20 °C
(Δρ ≈ 1000 kg m⁻³, γ = 0.0728 N m⁻¹):

    ℓ_c = √(0.0728/(1000 × 9.81)) = √(7.4×10⁻⁶) ≈ 2.7 mm

Below ~1 mm, surface tension dominates fluid shape (drops stay
spherical, capillary rise works); above ~1 cm, gravity flattens drops
and Laplace pressure is negligible. This single number explains why
insects can walk on water (leg spacing ≪ ℓ_c) and why industrial spray
nozzles must be sized against surface-tension-driven droplet formation
(D036 cross-ref).

### 11.9 Worked example — temperature coefficient of surface tension

Since dγ/dT = −s^σ (surface entropy), γ decreases linearly to first
order. For water, dγ/dT ≈ −0.154 mN m⁻¹ K⁻¹ (established value near
20–25 °C):

    γ(30 °C) ≈ 72.8 − 0.154 × 10 = 71.3 mN m⁻¹

Near the critical point the linear law fails; the Guggenheim scaling
γ ∝ (1 − T/T_c)^{1.26} with T_c = 647 K for water gives γ → 0 at
T_c, as required by the divergence of the correlation length. The
Eötvös rule γ(MV)^{2/3} = k(T_c − T) gives a rough molecular estimate
of T_c from γ(T) data alone — historically important for discovering
critical phenomena (van der Waals, Andrews).

### 11.10 Worked example — emulsion interfacial free energy

Creating an emulsion of oil in water at volume fraction φ with droplet
radius a stores interfacial free energy

    ΔG = γ_OW · A = γ_OW · 3φV/a

For φ = 0.3, V = 1 L of emulsion, a = 1 µm, γ_OW = 30 mN m⁻¹:

    A = 3(0.3)(1×10⁻³ m³)/(1×10⁻⁶ m) = 900 m²
    ΔG = 0.030 × 900 = 27 J

— a modest absolute energy, but concentrated at creation; surfactants
reduce γ_OW to ~5 mN m⁻¹ and electrostatic/steric repulsion prevents
the droplets from coalescing back. This is why emulsions are
thermodynamically unstable but kinetically persistent (D057 §4), and
why homogenization energy input (~10⁵–10⁶ J m⁻³ for fine emulsions —
order of magnitude) vastly exceeds the stored interfacial energy:
much of the input is dissipated viscously (D060).

### 11.11 Worked example — Zisman critical surface tension

For a homologous series of test liquids on one solid, cos θ decreases
roughly linearly with γ_LV. Plot cos θ vs γ_LV and extrapolate to
cos θ = 1: the intercept γ_c is the critical surface tension — the
surface energy the solid must exceed to be wetted by that liquid
family. Example (illustrative data for a fluoropolymer-like surface):

    γ_LV (mN m⁻¹): 20    30    40    50
    cos θ:          0.90 0.70  0.40  0.10

Linear fit: slope = (0.10 − 0.90)/(50 − 20) = −0.0267 per mN m⁻¹;
cos θ = 1 at γ_LV = 20 − (1 − 0.90)/0.0267 ≈ 16 mN m⁻¹ → γ_c ≈ 16
mN m⁻¹ — the right order for PTFE (literature γ_s ≈ 18–20 mN m⁻¹;
unverified for this synthetic series). Zisman plots are empirical: they
give γ_c, not γ_s directly, because Young's equation involves
γ_SV − γ_SL, not γ_S alone; γ_c ≈ γ_s − γ_SL + γ_LV(cosθ−1)-type
corrections apply. They remain the standard engineering screen for
"will paint/coating X wet substrate Y" (D036/D058 applications).

### 11.12 Worked example — solid surface energy from contact angles

For a smooth, low-energy solid, the Owens–Wendt–Rabel–Kaelble (OWRK)
method splits γ_s into dispersive (d) and polar (p) components using
contact angles of two probe liquids. Simplest version with water
(γ_LV = 72.8, γ_LV^d = 21.8, γ_LV^p = 51.0 mN m⁻¹ — established
literature partition) and diiodomethane (γ_LV = 50.8, γ_LV^d = 48.5,
γ_LV^p = 2.3 mN m⁻¹; values approximate):

requires solving the OWRK pair

    γ_LV(1 + cos θ) = 2(√(γ_S^d γ_LV^d) + √(γ_S^p γ_LV^p))

for the two unknowns γ_S^d and γ_S^p (one equation per probe liquid).
For measured θ_water = 95° and θ_DIM = 70° on a polypropylene-like
surface:

    water: 72.8(1 + cos95°)/2 = 33.3 = √(γ_S^d·21.8) + √(γ_S^p·51.0)
    DIM:   50.8(1 + cos70°)/2 = 34.1 = √(γ_S^d·48.5) + √(γ_S^p·2.3)

Solving gives γ_S^d ≈ 15 and γ_S^p ≈ 4.5 mN m⁻¹ → γ_S ≈ 20 mN m⁻¹ —
order-of-magnitude consistent with polyolefins (literature γ_s ~
29–35 mN m⁻¹ depending on method; the spread between contact-angle
methods is itself ~±10 mN m⁻¹ — flag as approximate). The point: two
contact angles suffice to estimate solid surface energy and its
polar/dispersive character, which predicts adhesion to polar
(water-based) vs nonpolar (hydrocarbon) coatings.

### 11.13 Worked example — hysteresis and roll-off angle

On a real (not ideal) surface, advancing θ_a > receding θ_r. For a
PDMS-coated surface: θ_a = 115°, θ_r = 95° → hysteresis Δθ = 20°,
indicating moderate pinning. On a well-designed superhydrophobic
surface: θ_a = 155°, θ_r = 145° → Δθ = 10° and roll-off angle < 5° —
low hysteresis is what makes droplets actually roll off (the "self-
cleaning" property), not the static angle alone. The Cassie–Baxter
state collapses to Wenzel when the pressure perturbation exceeds the
breakthrough pressure (~2γ_LV cosθ_Y/r_pore for the composite
interface); on a surface with r_pore = 5 µm and θ_Y = 110° this is of
order 10⁴ Pa — roughly the dynamic pressure of gentle raindrops,
explaining why Cassie-state durability under rain is a real engineering
concern (lotus-leaf-inspired coatings are tested by impingement, not
just goniometry).

### 11.14 Worked example — negative adsorption of ions (salting out)

The Gibbs adsorption equation predicts that species which *raise*
surface tension are negatively adsorbed (Γ < 0). Inorganic ions on
water generally show negative adsorption: adding 1 mol L⁻¹ NaCl raises
the surface tension of water by ~1.5–2 mN m⁻¹ (established order of
magnitude). Then

    Γ = −(1/R T)·dγ/d ln a ≈ −(0.0015–0.002)/(8.314 × 298)·(da-normalization)

For a 1 M NaCl solution the activity change is modest; taking
dγ/d ln c ≈ +2 mN m⁻¹ per ln unit gives Γ ≈ −8×10⁻⁷ mol m⁻² —
a depletion layer of order 1 nm thickness at ~1 M bulk concentration
consistency check: Γ/c_bulk ≈ 8e-7 mol/m² / 1000 mol/m³ = 8e-10 m =
0.8 nm — physically sensible for a diffuse depletion layer. This is
the interfacial signature of the Hofmeister series: strongly hydrated
ions (SO₄²⁻, F⁻) are more strongly repelled from the surface and
therefore raise γ more than chaotropic ions (I⁻, ClO₄⁻), which is why
the same ordering appears in surface tension, protein precipitation,
and bubble coalescence inhibition (D056/D044 cross-refs).

### 11.15 Worked example — JKR pull-off force from surface energy

For two elastic spheres in adhesive contact, the JKR theory gives the
pull-off force F_ad = (3/2)π R W_a, where W_a is the work of adhesion
and R the reduced radius. For two identical polystyrene lenses,
γ ≈ 40 mN m⁻¹, the work of adhesion between identical surfaces is
W_a = 2γ − γ₁₂ ≈ 2γ (since γ₁₂ ≈ 0 for identical phases — order of
magnitude). For R = 1.0 cm contact:

    F_ad = 1.5π(0.01)(0.080) ≈ 3.8 mN

— a force measurable with a sensitive balance, and the basis of
AFM pull-off force measurements of surface energy and of pressure-
senstive adhesive (PSA) performance: tack is essentially JKR physics
at high contact area. The DMT limit (rigid spheres) gives
F = 2πRW_a instead — the JKR/DMT crossover at the Tabor parameter
μ ≈ (R W_a²/(E*² z₀³))^{1/3} ~ 1 distinguishes soft/large contacts
(JKR) from hard/small ones (DMT); real surfaces lie between, which is
why measured "work of adhesion" from pull-off depends on probe radius
and modulus, not just chemistry.

### 11.16 Worked example — Laplace pressure and capillary rise

The Young–Laplace equation for a spherical interface gives an excess
pressure Δp = 2γ/R for a single surface (droplet) and Δp = 4γ/R for a
soap bubble (two surfaces). For a 1 mm-radius water droplet in air
(γ = 72 mN m⁻¹):

    Δp = 2 × 0.072/1×10⁻³ = 144 Pa

— small in absolute terms, but it scales as 1/R: at R = 1 µm the same
droplet carries Δp ≈ 144 kPa, which is why nanoscale droplets have
huge internal pressures (relevant to nucleation, D056/D030
cross-refs) and why microfluidic droplets resist evaporation through
the Kelvin effect (§5, Kelvin equation).

Capillary rise in a cylindrical tube of radius r follows from
balancing surface tension against the hydrostatic head:

    h = 2γ cosθ/(ρ g r)

For water in clean glass (θ ≈ 20°, γ = 0.072 N m⁻¹, ρ = 1000 kg m⁻³)
in a tube r = 0.5 mm:

    h = 2(0.072)(0.940)/(1000 × 9.81 × 5×10⁻⁴)
      ≈ 0.135/4.91 ≈ 0.028 m ≈ 2.8 cm

— and h ∝ 1/r: halving the tube radius doubles the rise. This is the
same force balance that sets the capillary length λ_c = √(γ/ρg) ≈ 2.7
mm for water, below which surface tension dominates gravity (§5), and
it underlies wicking in porous media, paper towels, soil moisture
movement (D044), and microfluidic capillary pumps.

### 11.17 Worked example — spreading coefficient and work of adhesion

For a liquid L on a solid S in vapor V, define
γ_SV = γ_SL + γ_LV cosθ (Young's equation). The spreading coefficient
S = γ_SV − γ_SL − γ_LV = γ_LV(cosθ − 1) is always ≤ 0 for a partial
(non-zero) contact angle — complete spreading requires S ≥ 0, i.e.,
θ = 0. For water on PTFE (θ ≈ 108°, γ_LV = 0.072 N m⁻¹):

    W_adhesion = γ_LV(1 + cosθ) = 0.072 × (1 − 0.309)
               ≈ 0.050 J m⁻²
    W_cohesion  = 2γ_LV ≈ 0.144 J m⁻²

Since W_cohesion > W_adhesion the liquid prefers to bead rather than
wet — the molecular origin of hydrophobicity. The same two numbers
predict contact-angle hysteresis cost and the energy needed to remove
a drop, and they connect to the OWRK surface-energy decomposition in
§11 (γ_SL is not directly measurable; it is inferred from θ — the
fundamental limitation of contact-angle goniometry, flag).

### 11.18 Worked example — capillary bridge force between particles

Two equal spheres of radius R bridged by a small liquid meniscus
experience an attractive force. In the small-bridge limit the
capillary force is approximately

    F ≈ 2πRγ_L cosθ

(order-of-magnitude form; exact solutions depend on bridge volume and
separation — flag). For two 1 mm-radius glass beads (R = 10⁻³ m) in
water (γ = 0.072 N m⁻¹, θ ≈ 0):

    F ≈ 2π × 10⁻³ × 0.072 ≈ 4.5×10⁻⁴ N ≈ 0.45 mN

Compare the bead's weight: (4/3)πR³ρg = 4.19×10⁻⁹ × 1000 × 9.81 ≈
4.1×10⁻⁵ N — the bridge force exceeds the weight tenfold, so a tiny
amount of moisture makes granular materials strongly cohesive (the
basis of soil aggregation, D044, and of capillary-induced clustering
in wet powders, D057). Conversely, drying eliminates the bridge and
the cohesion disappears — a sharp, hysteretic transition that
complicates powder handling and explains why "just add a little water"
is a standard agglomeration/granulation strategy in pharma and food
processing (D034/D077).

### 11.19 Worked example — Marangoni stress scaling

Surface-tension gradients generate tangential stresses
τ = dγ/dx that drive flow from low-γ to high-γ regions (Marangoni
convection). The stress scale is Δγ/L over a lateral distance L, and
the resulting velocity scale in a layer of depth δ is
u ~ τδ/η ~ (Δγ/L)(δ/η). For a surfactant-driven gradient of
Δγ = 5 mN m⁻¹ over L = 1 cm in water (η = 10⁻³ Pa s) acting through a
δ = 20 µm surface layer:

    u ~ (5×10⁻³/10⁻²)(2×10⁻⁵/10⁻³)
      = 0.5 × 0.02 ≈ 10⁻² m s⁻¹

— a centimeter-per-second surface flow driven purely by chemistry,
with no applied pressure gradient. This is the mechanism of "tears of
wine" (ethanol evaporation raises γ at the meniscus top, pulling wine
upward — Marangoni stress ≈ the capillary supply), of spreading
dynamics on surfaces (the fast "Marangoni regime" of surfactant
spreading, where the front velocity is set by γ-gradient rather than
viscosity), and of emulsification in rotor–stator devices. The
dimensionless group is the Marangoni number Ma = (dγ/dT)ΔT·L/(ηκ);
for most aqueous surfactant systems Ma >> 1, meaning surface-tension
gradients dominate thermal diffusion in setting interfacial flows
(established framework; order-of-magnitude numbers here, flag).

### 11.20 Worked example — Gibbs adsorption isotherm applied to SDS

The Gibbs adsorption equation for a 1:1 ionic surfactant below the CMC
is Γ = −(1/RT)(dγ/d ln c) (with an activity coefficient and, for
ionics, a factor accounting for dissociation — use the operational
form and flag). Suppose pendant-drop tensiometry on SDS solutions
gives γ = 72.0 mN m⁻¹ at c = 0.1 mM and γ = 60.0 mN m⁻¹ at
c = 1.0 mM (illustrative numbers chosen to be consistent with real
SDS isotherms; flag). Then

    dγ/d ln c ≈ Δγ/Δln c = (60 − 72)/ln(10) ≈ −5.2 mN m⁻¹
    Γ = 5.2×10⁻³/(8.314 × 298) ≈ 2.1×10⁻⁶ mol m⁻²

and the mean area per molecule at the interface is

    A = 1/(ΓN_A) = 1/(2.1×10⁻⁶ × 6.022×10²³)
      ≈ 7.9×10⁻¹⁹ m² ≈ 0.79 nm²

— a plausible SDS footprint (cross-sectional area ~0.4–0.6 nm² at
saturation; the sub-saturation value here is correspondingly larger,
consistent with Γ rising toward Γ∞ ≈ 3–4×10⁻⁶ mol m⁻² near the CMC,
order of magnitude). This single-number-per-decade slope is the
standard experimental route to surface excess and adsorption
isotherms at fluid interfaces, complementing the solid–liquid
adsorption treated in D059 and the DLS/zeta measurements of D057.

### 11.21 Worked example — dynamic contact angle and contact-line dissipation

A spreading drop's dynamic contact angle θ_d exceeds its equilibrium
value θ_e by a viscous bending of the interface near the contact
line. The Cox–Voinov form (established for small Ca = ηu/γ):

    θ_d³ ≈ θ_e³ + 9Ca·ln(x_max/x_min)

with x_min a microscopic cutoff (~nm, molecular) and x_max the drop
scale (~mm) — the logarithm spanning ~6 decades is why even tiny Ca
produces measurable angle changes. For water (γ = 72 mN m⁻¹,
η = 10⁻³ Pa s) advancing at u = 1 mm s⁻¹: Ca = 10⁻⁵, and with
ln(x_max/x_min) ≈ 14,

    θ_d³ − θ_e³ ≈ 9 × 10⁻⁵ × 14 ≈ 1.3×10⁻³

For θ_e = 0.52 rad (~30°): θ_d³ ≈ 0.141 + 0.0013 ≈ 0.142 →
θ_d ≈ 0.522 rad — only a ~0.1° increase. The contact angle is remarkably insensitive to
velocity at mm/s speeds; measurable hysteresis requires either much
larger Ca (viscous oils, u ~ cm/s) or surface heterogeneity (pinning
dominates on real, rough surfaces — the reason practical advancing
angles differ from advancing-on-ideal predictions by degrees, flag).
This framework is the basis of dynamic-wetting models in coating,
printing, and enhanced oil recovery (D036).

### 11.22 Worked example — surface pressure of an insoluble monolayer

For an insoluble amphiphile spread on water, the surface pressure is
π = γ₀ − γ, and the 2D equation of state for a non-interacting
monolayer is πA = kT (A = area per molecule). At T = 298 K and a
mean molecular area A = 1.0 nm² = 1×10⁻¹⁸ m²:

    π = kT/A = 4.11×10⁻²¹/1×10⁻¹⁸ ≈ 4.1×10⁻³ N m⁻¹ ≈ 4 mN m⁻¹

— at molecular-scale areas the surface pressure is already a few
mN m⁻¹, comparable to the γ-changes measured in §11.20. As A shrinks
toward the close-packed area A₀ (~0.2–0.5 nm² for fatty acids),
repulsive interactions dominate and π rises steeply — the steep part
of a π–A isotherm marks the transition from a "gas-like" expanded
film to a condensed monolayer, and the plateau pressure is set by
the film's collapse or phase transition. Measuring π vs A on a
Langmuir trough (barrier moving on a known water surface) is the
classical way to get molecular areas and detect phase transitions
in monolayers — direct experimental access to the same interfacial
thermodynamics that Gibbs adsorption gives for soluble surfactants
(established; D057 bridge).

### 11.23 Worked example — electrocapillary curve and the Lippmann equation

For a polarizable interface, the interfacial tension depends on
applied potential through the Lippmann equation
(∂γ/∂E) = −σ(E), with σ(E) = C_dl(E − E_pzc) for a constant double-
layer capacitance C_dl. Integrating gives

    γ(E) = γ_pzc − ½C_dl(E − E_pzc)²

— a parabola with maximum at the potential of zero charge. Take a
mercury–electrolyte interface with C_dl ≈ 0.2 F m⁻² (typical for
1:1 electrolytes, order of magnitude): at ΔE = ±0.5 V from E_pzc,

    Δγ = −½(0.2)(0.5)² = −0.025 N m⁻¹ = −25 mN m⁻¹

— the interface is ~25 mN m⁻¹ less costly 0.5 V away from pzc on
either side, which is exactly why mercury drops spread on applying
potential (electrowetting, §8) and why electrocapillary curves have
a maximum at pzc. The same quadratic form underlies the voltage
dependence of contact angle in EWOD devices
(cosθ(V) = cosθ₀ + (C_dl/2γ)(V − V₀)²-type relations, established),
with practical limits set by dielectric breakdown and electrolysis
rather than the ideal parabola (flag: real C_dl varies with E).

### 11.24 Worked example — homogeneous bubble nucleation barrier

The classical nucleation barrier for a vapor bubble in a
superheated liquid is

    ΔG* = 16πγ³/(3Δp²)

with Δp the pressure difference across the curved interface. For
water at γ = 0.072 N m⁻¹ under a modest supersaturation
Δp = 10⁵ Pa (1 atm equivalent — aggressive for water, which typically
needs much larger supersaturation or crevices):

    ΔG* = 16π(0.072)³/(3 × 10¹⁰)
        = 16π × 3.73×10⁻⁴ / 3×10¹⁰
        ≈ 6.2×10⁻¹³ J ≈ 1.5×10⁸ kT

— absurdly large: homogeneous nucleation essentially never happens
for water at these conditions, which is why boiling requires either
large supersaturation (flashing, cavitation) or pre-existing gas
pockets in surface crevices and scratches (heterogeneous
nucleation, lower barrier). Reducing γ helps only as γ³: a
surfactant lowering γ to 30 mN m⁻¹ cuts ΔG* by a factor of ~14 —
meaningful but still enormous at Δp = 1 atm; real boiling liquids
operate at Δp ~ MPa where ΔG* falls to ~10²–10³ kT and thermal
fluctuations suffice. This is why antifoam agents and surface
treatments that eliminate crevices are effective: they attack the
nucleation site, not just the surface tension (established;
D030/D036 cross-refs).

### 11.25 Worked example — Szyszkowski equation for a soluble surfactant

For a surfactant obeying a Langmuir adsorption isotherm at the
interface, the surface tension follows the Szyszkowski equation

    γ = γ₀ − RTΓ∞ ln(1 + c/a)

with Γ∞ the saturation adsorption and a the half-saturation
concentration. For SDS (Γ∞ ≈ 3.5×10⁻⁶ mol m⁻² →
RTΓ∞ ≈ 8.7 mN m⁻¹; a ≈ 0.3 mM — illustrative fitted values, flag):
at c = 1 mM,

    γ = 72 − 8.7·ln(1 + 1/0.3) = 72 − 8.7·ln(4.33)
      ≈ 72 − 8.7 × 1.47 ≈ 59 mN m⁻¹

at c = 8 mM (near the CMC ≈ 8.2 mM):

    γ = 72 − 8.7·ln(1 + 26.7) ≈ 72 − 8.7 × 3.32 ≈ 43 mN m⁻¹

— bracketing the real SDS surface-tension minimum (~40–45 mN m⁻¹ at
the CMC; established order of magnitude). Above the CMC γ stays
constant because added surfactant goes into micelles, not the
interface — the plateau in γ(c) is the experimental signature of
micellization, and the Szyszkowski parameters (Γ∞, a) are extracted
by fitting γ(c) data below the CMC. This is the surface-tension
counterpart of the Langmuir isotherm in D059 — same adsorption
thermodynamics, different observable — and the reason tensiometry is
the first-line characterization tool for surfactant formulations
(D036/D057 cross-refs).

### 11.26 Worked example — Bond number and drop-shape distortion in goniometry

The Bond number Bo = ΔρgR²/γ compares gravity to surface tension
for a sessile drop of radius R. For a typical 10 µL water drop,
R ≈ 1.3 mm:

    Bo = (1000)(9.81)(1.3×10⁻³)²/0.072 ≈ 0.23

— gravity flattens the drop by roughly this order, so the measured
"contact angle" from a macroscopic drop image is systematically
distorted from the true Young angle by a Bo-dependent correction
(tens of degrees for Bo > ~0.1 on low-surface-tension liquids —
order of magnitude, flag). This is why precision goniometry uses
small drops, captive-bubble geometry, or profile-fitting that
accounts for the full Laplace–Young shape rather than a simple
tangent method, and why contact angles reported without drop-size
or Bond-number information should be treated skeptically — a real
source of the "contact angle reproducibility" problem in the
literature (established; §5, §10 methods). For comparison, the same
water at R = 100 µm (a fog droplet or microfluidic drop) has
Bo ~ 10⁻³ — surface tension dominates utterly, which is the regime
where the simple Young/Wenzel/Cassie models of §5 are quantitatively
reliable.

### 11.27 Worked example — Dupré work of adhesion between dissimilar solids

The thermodynamic work to separate two different solids 1 and 2
from contact is the Dupré equation

    W_12 = γ_1 + γ_2 − γ_12

For identical surfaces γ_12 = 0 (no interface remains after
separation), giving W_11 = 2γ_1 — the factor of two that appears
in the JKR pull-off calculation (§11.15). For two dissimilar
materials γ_12 > 0 reduces the adhesion; the Girifalco–Good
approximation estimates γ_12 ≈ γ_1 + γ_2 − 2√(γ_1γ_2)
(geometric mean of dispersive interactions — flag, assumes only
dispersion forces), which would give W_12 ≈ 2√(γ_1γ_2). For a
polymer (γ ≈ 40 mN m⁻¹) on glass (γ ≈ 500 mN m⁻¹, order of
magnitude for clean silica):

    W_12 ≈ 2√(0.040 × 0.500) ≈ 0.28 J m⁻²

— substantial adhesion, explaining why polymers wet and stick to
glass but release poorly without surface treatment (release
coatings work by lowering γ_12 via low-surface-energy
fluorinated layers). This is the same W_a that enters JKR/DMT
pull-off, PSA tack, and fracture mechanics of bonded joints —
one interfacial energy parameter connecting molecular wetting to
macroscopic adhesion (established framework; D059/D060
cross-refs).

### 11.28 Worked example — work of immersion and the three works of adhesion

Interfacial thermodynamics distinguishes three works: adhesion
W_a = γ_1 + γ_2 − γ_12 (separating the interface), cohesion
W_c = 2γ (separating like phases), and immersion
W_i = γ_1 − γ_12 (submerging solid 1 in liquid 2). For water on
PTFE (§11.17): W_a ≈ 0.050 J m⁻², W_c = 0.144 J m⁻², and the
immersion work for the solid into water is W_i = γ_S − γ_SL ≈
γ_LV cosθ ≈ 0.072 × cos(108°) ≈ −0.022 J m⁻² — negative, meaning
immersion is unfavorable: PTFE resists wetting even though the
work of adhesion is positive. This sign structure explains the
apparent paradox of hydrophobic surfaces: adhesion (solid–liquid
contact) can be favorable while immersion (replacing solid–vapor
with solid–liquid contacts) is not, because the cohesive energy of
the water that would have to be disrupted exceeds what the new
interface gains. The same three quantities organize flotation
(mineral–bubble adhesion work must exceed particle–water cohesion
for collection, D036/D044 cross-refs) and the design of
anti-wetting vs adhesive coatings — two goals that are governed by
the same W_a, W_c, W_i triangle viewed from opposite sides.

### 11.29 Worked example — Wilhelmy plate force → surface tension

The Wilhelmy method measures the force on a partially immersed
vertical plate of known perimeter L. At equilibrium (neglecting
buoyancy, corrected separately),

    γ_LV = F/(L cos θ)

A clean platinum plate 20 mm × 10 mm has perimeter L = 60 mm =
0.060 m. For pure water at 20 °C the measured downward force after
tare correction is F ≈ 4.33 mN; platinum is perfectly wetted by
water (θ ≈ 0, cos θ = 1), giving

    γ = 4.33×10⁻³/0.060 = 0.0722 N m⁻¹ = 72.2 mN m⁻¹

— the accepted value for water at 20 °C (~72.8 at 25 °C, §11.9).
For a non-zero contact angle the same force gives γ cos θ, not γ —
Wilhelmy is therefore a *wetting* measurement: on a hydrophobic
coating (θ ≈ 100°) the same 4.33 mN force would correspond to
γ = 72.2/cos(−80°)? no — γ = F/(L cosθ) = 72.2/cos100° = 72.2/(−0.17)
→ negative, which is the tell-tale that the plate is dewetted and
the simple equation fails (meniscus recedes; buoyancy must be
integrated). Practical corrections: buoyancy ∝ immersion depth
(subtracted by tare at each depth or by the slope method), and plate
roughness/edge defects pin the contact line (hence polished Pt and
slow immersion ~1 mm min⁻¹). The method's strength is that it measures
*dynamic* surface tension continuously during adsorption — the
standard instrument behind tensiometry of surfactant and protein
solutions (established; D010/D022 cross-refs).

### 11.30 Worked example — sessile-drop geometry: volume and height → contact angle

For a small sessile drop approximated as a spherical cap, the volume
and apex height h determine the contact radius a and sphere radius
R through

    V = (πh/6)(3a² + h²),      R = (a² + h²)/(2h)

and the contact angle follows from cos θ = (R − h)/R for θ < 90°
(for θ > 90° the centre of curvature lies below the substrate and
the same formula with |R − h| applies after sign care — flag).
Take a water drop of V = 10 µL = 10 mm³ with measured h = 1.2 mm:

    6V/(πh) = 60/(π·1.2) = 15.9 mm²
    a² = (15.9 − h²)/3 = (15.9 − 1.44)/3 = 4.82 mm² → a = 2.20 mm
    R = (4.82 + 1.44)/(2×1.2) = 2.61 mm
    cos θ = (2.61 − 1.20)/2.61 = 0.540 → θ ≈ 57°

— a moderately wetting surface, consistent with clean glass or a
slightly hydrophilic polymer. The construction shows why goniometry
is three measurements deep: V (from a calibrated syringe or
software), h (from the side image), and θ (derived). Errors amplify:
a ±0.05 mm error in h moves θ by several degrees on small drops,
which is why Bond-number checks (§11.26) and large-drop or
needle-injection methods are used when precision matters. For drops
where gravity flattens the cap (Bo ≳ 0.1), the spherical-cap
assumption fails and numerical drop-shape fitting (Young–Laplace
equation) is required — the same equation that gives the
capillary-length scale of §11.8.

### 11.31 Worked example — Gibbs elasticity of an insoluble monolayer and foam-film stability

An insoluble monolayer has a surface equation of state π(A) or
γ(A). Its Gibbs (dilatational) elasticity is

    E = −dγ/d ln A = A·(−dγ/dA) = dπ/d ln A

For a Langmuir monolayer compressed from π = 5 to 15 mN m⁻¹ while
the area per molecule shrinks by Δ ln A ≈ 0.6 (A: 0.50 → 0.27 nm²):

    E ≈ Δπ/Δ ln A = 10 mN m⁻¹/0.6 ≈ 17 mN m⁻¹

A pure water film has E ≈ 0 — its surface tension does not depend on
area — so any thinning fluctuation grows unstoppably: that is the
microscopic reason pure water does not foam. A surfactant film
converts the fluctuation into a restoring Marangoni flow because
expansion dilutes the adsorbed layer (γ rises, pulling liquid back)
and compression raises π (pushing it out); the restoring pressure
scale is Δp ~ 4E/r_film for a film bounding a bubble of radius r.
For E = 50 mN m⁻¹ and a foam bubble r = 0.5 mm:

    Δp_Marangoni ≈ 4 × 0.050/5×10⁻⁴ = 400 Pa

versus the bare Laplace pressure 4γ/r ≈ 580 Pa for γ = 0.072 — the
elastic contribution is the same order, which is why marginally
stable foams (E ~ 10–30 mN m⁻¹, e.g., protein or weak-surfactant
films) collapse while E ≳ 50 mN m⁻¹ films persist for hours
(established framework; foam-film drainage and marginal-stability
analysis, D057 cross-refs). The same elasticity protects emulsions:
a film whose γ *increases* when stretched resists the interfacial
deformation that droplet collisions impose, and the Gibbs–Marangoni
stress τ ~ E·(∇ ln A) is what immobilizes the interface against
coalescence.

### 11.32 Worked example — line tension correction to Young's equation

The Borůvka–Neumann modification of Young's equation adds the
line tension τ acting along the three-phase contact line:

    cos θ = cos θ_Y − τ/(γ_LV·r)

with r the contact-line radius — positive τ shrinks the contact line
and raises the apparent angle on small drops (sign convention varies
in the literature; flag). Taking γ_LV = 72 mN m⁻¹ and a
literature-range line tension |τ| ~ 10⁻¹¹–10⁻¹⁰ N (still debated,
flag). The dimensionless correction is
Δcos θ = τ/(γ_LV·r), and γ_LV·r is the quantity to compare against:

    r = 100 µm: γ_LV·r = 7.2×10⁻⁶ J m⁻¹ → Δcos θ ~ 10⁻⁵
    r = 1 µm:   γ_LV·r = 7.2×10⁻⁸ J m⁻¹ → Δcos θ ~ 1.4×10⁻⁴
    r = 100 nm: γ_LV·r = 7.2×10⁻⁹ J m⁻¹ → Δcos θ ~ 1.4×10⁻³

So even for τ = 10⁻¹⁰ N the correction to cos θ is at most ~10⁻³ at
r = 100 nm — line tension becomes comparable to γ_LV·r only for
r ~ |τ|/γ_LV ~ 10⁻⁹ m, i.e., molecular dimensions where the
continuum theory itself breaks down. The honest conclusion of the
calculation: line-tension corrections to measured contact angles are
*small* at all experimentally accessible drop sizes (> ~1 µm);
claims of anomalously large line tensions from nanodroplet
experiments reflect breakdowns of the spherical-cap geometry and
adsorption-desorption kinetics rather than a large τ (established
skepticism in the literature; flag the debate). It remains the
conceptually correct term — a drop's surface free energy contains a
line contribution ~τ·2πr — but it is a nanometre-scale correction,
not a macroscopic one.

### 11.33 Worked example — heterogeneous nucleation factor f(θ)

For a vapor embryo forming on a flat, partially wetting substrate
(contact angle θ through the liquid), the classical result reduces
the homogeneous barrier of §11.24 by a purely geometric factor

    ΔG*_het = ΔG*_hom · f(θ),
    f(θ) = (2 + cos θ)(1 − cos θ)²/4

Check the limits: θ → 180° (nonwetting) gives f = (2−1)(4)/4 = 1 —
no help; θ = 90° gives f = 3/4 = 0.75; θ = 30° gives
f = (2.87)(0.134)²/4 ≈ 0.013; θ → 0 gives f → 0 — a perfectly wet
defect nucleates with no barrier. For water at Δp = 10⁷ Pa (100 atm
supersaturation — the flashing regime), §11.24 scaled to give
ΔG*_hom ≈ 1.5×10⁴ kT; on a moderately wetting crevice with
θ ≈ 20° (cos θ = 0.94): f = (2.94)(0.06)²/4 ≈ 0.0026 →
ΔG*_het ≈ 40 kT — a barrier that thermal fluctuations cross on
laboratory timescales, versus ~10⁴ kT homogeneous. This is the
quantitative content of "boiling starts in crevices": surface
topography plus modest wettability converts an impossible barrier
into an accessible one, which is why hydrophobic (high-θ)
 coatings suppress boiling and why degassed, smooth surfaces
delay it (established; D030/D056 cross-refs). Note also the
geometric assumption: real crevices are re-entrant (concave)
features whose effective f(θ) is even smaller than the flat-substrate
formula — the "sawtooth" or re-entrant cavity effect exploited in
boiling-enhancement surfaces.

### 11.34 Worked example — Washburn capillary imbibition

Washburn's law describes spontaneous penetration of a wetting
liquid into a porous medium or capillary bundle under the
Lucas–Washburn approximation (neglecting inertia and the advancing
meniscus dynamics):

    L² = (γ_LV r_eff cos θ / 2η) · t

For water (γ = 0.072 N m⁻¹, cos θ ≈ 1, η = 8.9×10⁻⁴ Pa·s) in a
medium of effective pore radius r_eff = 1 µm:

    L²/t = 0.072 × 10⁻⁶/(2 × 8.9×10⁻⁴) = 4.0×10⁻⁵ m² s⁻¹
    L(1 s) ≈ 6.4 mm;   L(60 s) ≈ 49 mm

The L ∝ √t signature — penetration length grows as the square root
of time — is the experimental fingerprint used to extract r_eff·cosθ
from imbibition kinetics in papers, membranes, and catalyst pellets
(D037/D059 cross-refs). Two consequences worth noting: (i) imbibition
is slow — a 1 µm pore takes ~a minute to fill 5 cm — which is why
paper towels feel instant only because their fibre lumens are
~10–50 µm (r_eff 10× larger → 10× faster); (ii) for θ > 90° the
cos θ term reverses sign and the liquid is *repelled* — the same
equation quantifies why hydrophobic membranes resist water entry,
the operating principle of membrane distillation and waterproof
fabrics (D080 cross-ref). In a real porous medium r_eff is an
effective radius weighted by the pore-size distribution and tortuosity
τ_p (r_eff → r_eff/τ_p), so Washburn slopes give a transport-weighted
pore size, not the BET area — consistent with the multi-technique
characterization philosophy of D059 (cross-ref).

### 11.35 Worked example — Laplace pressure inside an emulsion droplet and the Ostwald-ripening driving force

For a spherical oil droplet of radius r in water with interfacial
tension γ, the Laplace pressure is Δp = 2γ/r. For a fine emulsion
with γ = 5 mN m⁻¹ and r = 1 µm:

    Δp = 2×0.005/10⁻⁶ = 1.0×10⁴ Pa ≈ 0.1 atm

— small in absolute terms but chemically decisive, because it raises
the chemical potential of the droplet's contents by

    Δμ = γ V_m/r = 0.005 × 18×10⁻⁶/10⁻⁶ ≈ 0.09 J mol⁻¹

(≈ 3.6×10⁻⁵ RT for water — tiny per molecule, but enough to drive
slow diffusion). This Δμ gradient is the engine of Ostwald ripening:
molecules leave small droplets (high μ) and condense into large ones
(low μ), so the droplet-size distribution coarsens and the emulsion
creams or breaks. The scaling explains the standard stabilizers:
adding a second, poorly soluble component to the oil (e.g., a long-
chain triglyceride in MCT oil) builds osmotic pressure inside the
droplet that offsets Δμ — the "solubility switch" mechanism — while
polymer-grafted surfactants block the molecular diffusion path
directly. The same 2γ/r pressure is why microemulsions
(r ~ 10 nm) have Δp ~ 10⁶ Pa yet remain stable: their γ is
ultra-low (~10⁻³ mN m⁻¹), so 2γ/r is only ~10² Pa — an instructive
comparison showing that nanoemulsion stability comes from kinetic
trapping and low γ, not from small Laplace pressure alone
(established; D057 §12.7 cross-ref for the ripening kinetics).

### 11.36 Worked example — disjoining pressure of a thin electrolyte film (DLVO)

Between two charged surfaces in electrolyte, the double layers
overlap and the interaction free energy per unit area gives the
disjoining pressure. For weakly charged surfaces (|eψ_d| ≪ kT) the
linear-superposition result is

    Π_el(h) = 64 n kT tanh²(eψ_d/4kT) · e^(−κh)

with n the total ion number density (both species). For 0.01 M 1:1
electrolyte at 25 °C: ion number density n ≈ 2 × 10 mol m⁻³ ×
N_A ≈ 1.2×10²⁵ m⁻³; kT = 4.11×10⁻²¹ J; κ⁻¹ ≈ 3.0 nm. With
ψ_d = 50 mV, eψ_d/4kT = 0.050/(4×0.0257) = 0.486 → tanh² ≈ 0.20:

    Π_el(h = 3 nm) ≈ 64 × 1.2×10²⁵ × 4.11×10⁻²¹ × 0.20 × e^(−1)
                  ≈ 6.3×10⁵ × 0.37 ≈ 2×10⁵ Pa ≈ 2 bar

So overlapping double layers at ~3 nm separation generate ~bar-
scale repulsion — the reason colloidal crystals and lamellar
surfactant phases persist at separations of a few Debye lengths,
and the quantitative origin of the electrostatic term in DLVO
stability (§11.5 of this treatise; D057 §12.16 cross-ref). The
e^(−κh) decay means the pressure falls by ~10× per additional
6.9 nm of separation at this ionic strength — short-range forces
(van der Waals attraction, hydration repulsion) take over beyond
~2κ⁻¹, which is exactly where the DLVO barrier of §12.16 sits and
where contact-angle hysteresis and jump-to-contact instabilities
originate in AFM force curves.

## 12. Applications

- Paints, coatings, printing (inkjet surface tension control).
- Detergents, emulsifiers, wetting agents.
- Anti-fog/anti-ice coatings, self-cleaning surfaces (lotus effect).
- Microfluidics/lab-on-chip (electrowetting, capillary pumping).
- Enhanced oil recovery, mineral flotation (selective wetting).
- Catalysis (see §9), corrosion protection (passivation films).
- Biomedical: biocompatibility, protein adsorption on implants (D031/D032).
- Membranes and separations (surface functionalization, D024/D079).

## 13. Safety

- Mercury surface tension measurements historically used Hg — neurotoxic;
  modern alternatives preferred; mercury spills require specialized cleanup
  (do not attempt). Strong surfactants and fluorinated compounds have
  environmental persistence concerns (PFAS — D079/D094 cross-refs).
- High-pressure gas/liquid interface equipment needs pressure-rated
  containment; cryogenic fluids for low-T tensiometry carry cold-burn hazards.

## 14. Frontier research

- Operando surface spectroscopy: tracking single catalytic sites under
  reaction conditions (ambient-pressure XPS, high-pressure STM).
- 2D materials: interfaces of graphene/MoS₂ with electrolytes; twistronics
  at interfaces (D038/D046 cross-refs).
- Biointerfaces: supported lipid bilayers, cell-membrane mimics, antimicrobial
  surfaces.
- Machine-learning interatomic potentials enabling large-scale interface MD.
- Electrified interfaces for energy (electrocatalysis, D028/D040).

## 15. Cross-disciplinary links

- D028 electrochemistry; D029 catalysis; D056 solution thermodynamics;
  D057 colloids; D059 adsorption/porous materials; D060 rheology;
  D090 surface analysis techniques; D037 polymers; D031/D032 biochemistry.

## 16. Glossary

- Surface tension γ: surface free energy per unit area (N m⁻¹ = J m⁻²).
- Surface excess Γ_i: concentration of species i at interface relative to
  bulk per unit area (mol m⁻²).
- Contact angle θ: angle of liquid drop through liquid at three-phase line.
- Young's equation: γ_SV = γ_SL + γ_LV cos θ.
- Work of adhesion/cohesion: energy to separate interface / same phase.
- Wenzel/Cassie–Baxter: homogeneous vs composite wetting on rough surfaces.
- Contact-angle hysteresis: difference between advancing and receding θ.
- Gibbs adsorption equation: dγ = −Σ Γ_i dμ_i.
- Disjoining pressure Π(h): excess pressure in thin film.
- Stern layer: compact adsorbed-ion layer at charged interface.
- Point of zero charge (PZC): pH where surface charge = 0.
- Isoelectric point (IEP): pH where zeta potential = 0.
- Lippmann equation: electrowetting γ(V) relation.
- Derjaguin approximation: F/R = 2πW for curved surfaces.
- Kelvin equation: curvature correction to vapor pressure/solubility.
- SFG spectroscopy: interface-selective vibrational spectroscopy.
- Langmuir film: insoluble monolayer at air–water interface.
- Traube's rule: chain-length effectiveness of surfactants.
- Hamaker constant A_H: vdW force parameter (see D057).
- Spreading coefficient S: thermodynamic driving force for wetting.

## 17. Major equations summary

| Quantity | Equation |
|----------|----------|
| Surface work | dG = γ dA |
| Young | γ_SV = γ_SL + γ_LV cos θ |
| Dupré adhesion | W_a = γ_LV(1 + cos θ) |
| Spreading coefficient | S = γ_SV − γ_SL − γ_LV |
| Gibbs adsorption | dγ = −Σ Γ_i dμ_i = −RT Σ Γ_i d ln a_i |
| Laplace pressure | ΔP = γ(1/R₁ + 1/R₂) |
| Kelvin equation | RT ln(p/p₀) = 2γV_m/r (sign per geometry) |
| Disjoining pressure | Π(h) = −∂G/∂h |
| Derjaguin | F(D)/R = 2πW(D) |
| vdW film | Π_vdW = −A_H/(6πh³) |
| Lippmann | dγ/dV = −C/A (electrowetting) |
| Wenzel | cos θ_W = r cos θ_Y |
| Cassie–Baxter | cos θ_CB = f_s cos θ_Y + f_v cos θ_V |
| Eötvös rule | γ(MV)^{2/3} = k(T_c − T) |
| Smoluchowski ζ | u_E = ε_rε₀ζ/η |
| Grahame | σ ∝ sinh(zeψ_d/2k_BT)·sqrt(c) |
| Stokes–Einstein | D = k_BT/(6πηa) |
| Surface entropy | dγ/dT = −s^σ |

## 18. Bibliography (canonical sources)

- Gibbs, J. W. (1878), Trans. Conn. Acad. Arts Sci. 3, 108 — surface
  thermodynamics.
- Langmuir, I. (1917), J. Am. Chem. Soc. 39, 1848 — adsorption equation.
- Adamson, A. W. & Gast, A. P. (1997), Physical Chemistry of Surfaces, 6th ed.
- Butt, H.-J., Graf, K. & Kappl, M. (2006), Physics and Chemistry of
  Interfaces.
- Israelachvili, J. N. (2011), Intermolecular and Surface Forces.
- Young, T. (1805), Philos. Trans. R. Soc. — contact angle.
- Wenzel, R. N. (1936), Ind. Eng. Chem. 28, 988 — roughness wetting.
- Cassie, A. B. D. & Baxter, S. (1944), Trans. Faraday Soc. 40, 546.
- Lippmann, G. (1875) — electrowetting (original Lippmann studies).
- Moulder, J. F. et al. — XPS surface analysis (cross-ref D090).
