---
title: "D059 — Adsorption and Porous Materials"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D059_adsorption_porous_materials.md
document_type: document
last_reviewed: 2026-11-24
---
# D059 — Adsorption and Porous Materials
- Domain ID: D059
- Department: XII — Solutions, Interfaces and Colloidal Systems
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 expansion: Sips isotherm numerics,
  TPD peak-shift E_des, adsorption shock-front velocity, PSO
  kinetics fit, Dubinin–Astakhov exponent n)
- Authoring agent: L
- Status: draft
- Cross-references: D005, D056, D057, D058, D029, D036, D038, D079, D080, D090

## 1. Definition and scope

Adsorption is the accumulation of molecules at an interface (usually
solid–gas or solid–liquid) without bulk phase change. This domain covers
adsorption thermodynamics and isotherm models (Langmuir, BET, Temkin,
Freundlich, Dubinin–Radushkevich), porous-material characterization
(BET surface area, pore-size analysis, IUPAC classification), mechanisms of
adsorption (physisorption vs chemisorption), and engineering applications
(catalysis, separations, gas storage, environmental remediation).

## 2. Historical development

- Graham's work on gas absorption by charcoal (1861) foreshadowed
  adsorption science; early "adsorption" confused with absorption.
- van der Waals forces recognized as the physisorption driver.
- Langmuir (1918) derived the monolayer isotherm from kinetic theory.
- Brunauer, Emmett, and Teller (1938) extended to multilayer adsorption;
  BET method became the standard surface-area measurement.
- Polanyi (1914) proposed adsorption potential theory; Dubinin–Radushkevich
  (1947) applied it to micropore filling.
- IUPAC (1985, updated) standardized adsorption isotherm classification
  (types I–VI) and pore-size nomenclature.
- Modern: DFT-based pore-size analysis, in-situ/neutron scattering,
  high-throughput screening of MOFs/COFs for gas separation.

## 3. Physisorption vs chemisorption

- Physisorption: non-specific van der Waals forces; ΔH_ads ≈ −(10–40) kJ
  mol⁻¹ (roughly −R·T to −4R·T·... more precisely comparable to liquefaction
  enthalpy); reversible, multilayer, no activation barrier (though pore
  diffusion can limit kinetics); fast equilibration.
- Chemisorption: chemical bond formation (covalent/ionic) with surface;
  ΔH_ads ≈ −(40–500) kJ mol⁻¹; often requires activation energy; specific to
  surface–adsorbate pairs; monolayer or less; basis of heterogeneous
  catalysis (D029).
- The boundary is continuous: H-bonding, dipole interactions, and strong
  physisorption in micropores (enhanced by overlapping potential fields)
  blur the classification.

## 4. Fundamental thermodynamics

For adsorption A(g) + S ⇌ A–S at equilibrium:

    K_ads = a_AS / (a_A · a_S)   →   θ/(1−θ) = K p   (Langmuir)

where θ = surface coverage (fraction of sites occupied), p = gas pressure.

Differential heat of adsorption q_st = −(∂ ln p / ∂(1/T))_θ · R (isosteric
heat, measured from isotherms at several T via Clausius–Clapeyron):

    (∂ ln p / ∂(1/T))_θ = −q_st/R

BET theory treats adsorption as localized monolayer plus unlimited
multilayer of "liquid-like" molecules; BET equation in its linear-plot
form (x ≡ p/p₀):

    x / [n_a (1 − x)] = 1/(n_m C) + [(C − 1)/(n_m C)] · x

(Equivalently n_a = n_m C x / [(1 − x)(1 + (C − 1)x)].)

where n_a = adsorbed amount (e.g., mol g⁻¹), n_m = monolayer capacity,
p₀ = saturation vapor pressure, C = BET constant = exp((E₁ − E_L)/RT)
related to first-layer vs liquid adsorption enthalpies.

Surface area from BET: S_BET = n_m N_A σ_m (σ_m = molecular cross-sectional
area, e.g., 0.162 nm² for N₂ at 77 K — established convention).

## 5. Adsorption isotherm models

### 5.1 Langmuir (1918)
Assumes: fixed number of equivalent sites, monolayer, no lateral
interactions, constant ΔH_ads. Derivation from kinetics (rate of adsorption
= k_a p (1−θ); desorption = k_d θ; at equilibrium θ = Kp/(1+Kp)):

    θ = K p / (1 + K p)        or        n_a = n_m K p/(1 + K p)

Linear form: p/n_a = 1/(n_m K) + p/n_m.

- Valid range: monolayer coverage; homogeneous surfaces; non-interacting
  adsorbates. Deviations indicate heterogeneity or multilayer formation.
- K relates to adsorption free energy: K = exp(−ΔG_ads/RT) (with standard
  state corrections).

### 5.2 Freundlich
Empirical power law for heterogeneous surfaces:

    n_a = k p^(1/n)    (n typically 1 < n < ~5)

log n_a vs log p linear over limited range; fails at high p (no saturation).

### 5.3 BET
Multilayer extension (see §4). Linear range: 0.05 ≤ p/p₀ ≤ 0.30 (IUPAC
recommended); apparent monolayer capacity n_m and surface area from slope/
intercept:

    n_m = 1/(slope + intercept)   [with slope = (C−1)/(n_m C),
                                 intercept = 1/(n_m C)]

C values: C ~ 50–200 for N₂ on oxides (moderate); very high C (~10²–10³)
indicates micropore filling rather than true BET multilayer behavior.

### 5.4 Temkin
Accounts for adsorbate–adsorbate interactions, heat of adsorption
linearly decreasing with coverage:

    n_a = (RT/b) ln(1 + a p)   →   θ = (RT/ΔH_ads-related) ln(...)

Linear form: n_a vs ln p. Semi-empirical but often fits real systems.

### 5.5 Dubinin–Radushkevich (DR)
For micropore volume filling (Polanyi theory):

    ln n_a = ln n_0 − D [log(p₀/p)]²

with D ∝ (β E)²; characteristic energy E characterizes adsorbent–adsorbate
interaction. DR plot: ln n_a vs [log(p₀/p)]² linear for microporous carbons.

### 5.6 Harkins–Jura, Halsey, Frenkel–Halsey–Hill
Multilayer/film-thickness models relating relative pressure to adsorbed
film thickness; Halsey: n_a/n_m = [−5/ln(p/p₀)]^(1/3) (empirical).

### 5.7 IUPAC isotherm classification
- Type I: micropore filling (Langmuir-like plateau); DR applies.
- Type II: nonporous/macroporous multilayer (BET valid).
- Type III: weak adsorbent–adsorbate interaction, no monolayer (BET not valid).
- Type IV: mesoporous with capillary condensation hysteresis loop
  (H1 cylindrical, H2 ink-bottle, H3 slit-like, H4 complex).
- Type V: rare, multilayer on heterogeneous surface.
- Type VI: stepwise layer-by-layer adsorption on uniform surfaces.

## 6. Porous materials — structure and characterization

### 6.1 IUPAC pore classification (by width)
- Micropores: < 2 nm (subcategories: ultramicropores < 0.7 nm, supermicropores
  0.7–2 nm).
- Mesopores: 2–50 nm.
- Macropores: > 50 nm.

Porosity ε = V_pore/V_total; specific pore volume V_p (cm³ g⁻¹).

### 6.2 Characterization methods
- N₂ adsorption at 77 K: standard BET/DR/BJH analysis; Ar at 87 K for
  micropore assessment (no quadrupole issues); CO₂ at 273 K for ultramicropores
  (< ~0.7 nm, where N₂ diffusion is too slow).
- BJH (Barrett–Joyner–Halenda): pore-size distribution from desorption branch
  via Kelvin equation — assumes cylindrical pores, meniscus shape.
- NLDFT/QSDFT (nonlocal density functional theory / quenched-SDFT):
  first-principles pore-filling model — current best practice for PSD.
- Mercury porosimetry: intrusion pressure P relates to pore radius by
  Washburn equation: r = −2γ cos θ/P (γ mercury ~485 mN m⁻¹, θ ~140°).
- SAXS/SANS: pore structure from scattering contrast; electron tomography,
  FIB-SEM for direct 3D visualization.
- Microscopy: SEM/TEM for morphology; gas adsorption for quantitative PSD.

### 6.3 Kelvin equation for capillary condensation
For cylindrical pore of radius r_p with hemispherical meniscus (Kelvin radius
r_k = r_p − t, where t = adsorbed film thickness):

    ln(p/p₀) = −(2γ V_m)/(r_k R T)   →   r_k = −2γ V_m/[RT ln(p/p₀)]

For N₂ at 77 K, γ ≈ 8.85 mN m⁻¹, V_m ≈ 34.7 cm³ mol⁻¹ (literature values;
verify). Hysteresis: desorption branch controlled by pore-blocking/network
effects, not equilibrium — adsorption branch is closer to equilibrium.

## 7. Adsorption mechanisms

- Physical adsorption steps: external diffusion → film/pore diffusion →
  surface reaction; modeled by linear driving force (LDF) or pore diffusion
  models (Crank, Glueckauf).
- Chemisorption mechanisms: Langmuir–Hinshelwood (both reactants adsorbed),
  Eley–Rideal (one adsorbed, one gas-phase), Mars–van Krevelen (lattice
  oxygen participates) — details in D029.
- Spillover: adsorbed species migrates to adjacent sites (e.g., H spillover
  on Pt/Al₂O₃) — enhances dispersion of active phase.
- Activated diffusion in micropores: configurational diffusion, Knudsen
  diffusion (molecular flow regime) for meso/macropores.
- Surface heterogeneity: dual-site Langmuir models, Sips equation
  (Langmuir–Freundlich): n_a = n_m (Kp)^(1/n) / [1 + (Kp)^(1/n)].

## 8. Materials for adsorption

- Activated carbons: highest surface areas (~1000–3000 m² g⁻¹); micropore-
  rich; applications in gas purification, solvent recovery, water treatment.
- Zeolites: crystalline aluminosilicates, uniform micropores (0.3–1.3 nm);
  ion-exchange (clinoptilolite, zeolite A for detergents); shape-selective
  catalysis (FCC zeolite Y).
- MOFs (metal–organic frameworks): record surface areas (>7000 m² g⁻¹
  reported for NU-110, 2010 — unverified exact figure); tunable pore size/
  chemistry; gas storage/separation research frontier (D038 cross-ref).
- COFs, covalent triazine frameworks, porous polymers (PIMs): emerging
  classes with high porosity.
- Silica gels, alumina, activated clay: industrial adsorbents.
- MXenes, 2D materials for ion adsorption (supercapacitors, D040 cross-ref).

## 9. Applications

- Heterogeneous catalysis: support dispersion, reactant concentration at
  active sites (D029).
- Gas separation: PSA (pressure swing adsorption) for air separation
  (zeolite/carbon molecular sieves), CO₂ capture, natural gas sweetening
  (H₂S, CO₂ removal), hydrogen purification (Pd membranes alternative).
- Gas storage: H₂ in MOFs/carbon (DOE targets), CH₄ in activated carbon
  (ANG — adsorbed natural gas for vehicles).
- Water treatment: activated carbon for organics; ion-exchange resins;
  arsenic removal (iron oxides); D079/D080 cross-refs.
- Desiccation: silica gel, molecular sieves (3Å/4Å/5Å for selective
  adsorption by size).
- Chromatography stationary phases (D024); pharmaceutical purification.
- Supercapacitors/electrodes: EDLC relies on ion adsorption at high-area
  carbon (D040/D073).

## 10. Experimental methods

- Gas adsorption instruments (volumetric/manometric, gravimetric):
  automated BET surface area analysis.
- TPD (temperature-programmed desorption): adsorption enthalpies,
  site heterogeneity, desorption kinetics.
- Calorimetry: adsorption heats (gas adsorption microcalorimetry,
  Tian–Calvet; solution calorimetry for liquid adsorption).
- In-situ spectroscopy: DRIFTS, ATR-FTIR for adsorbed species;
  operando Raman/XAS for catalytic adsorbates.
- Isotherm fitting: software (e.g., MicroActive, BELSORP) implements
  BET, BJH, NLDFT kernels.
- Breakthrough experiments: dynamic adsorption capacity, selectivity,
  mass-transfer zones for separation design.

## 11. Quantitative treatment

- Henry's law limit: at p/p₀ → 0, n_a → K_H p where K_H is Henry constant —
  related to infinite-dilution adsorption enthalpy.
- Monolayer capacity n_m → molecular footprint: average area per molecule
  a_m = 1/(N_A n_m σ_s) where σ_s is specific surface area (m² g⁻¹); units
  must be consistent (n_m in mol g⁻¹, σ_s in m² g⁻¹).
- BET constant C → heat of adsorption: E₁ − E_L = RT ln C; typical N₂ C
  ~100 → E₁ − E_L ≈ RT·ln(100) ≈ 4.6 RT ≈ 11 kJ mol⁻¹ at 77 K (approximate
  interpretation).
- Selectivity in binary mixtures: ideal adsorbed solution theory (IAST)
  predicts mixture isotherms from pure-component isotherms via spreading
  pressure equality: Π = RT ∫₀^p n_a dp'/p' equal in both phases.
- Adsorption energy distributions from isotherm inversion (e.g., DFT
  methods) — ill-posed inverse problem requiring regularization.

### 11.1 Worked example — Langmuir fit to a chemisorption isotherm

Illustrative dataset consistent with the Langmuir model
(n_m = 1.00 mmol g⁻¹, K = 10.0 atm⁻¹ — teaching data, not a measured
isotherm), CO on a Pt black catalyst at 300 K:

| p (atm) | n_a (mmol g⁻¹) | p/n_a (atm·g mmol⁻¹) |
|---------|---------------|----------------------|
| 0.01    | 0.0909        | 0.110                |
| 0.05    | 0.333         | 0.150                |
| 0.10    | 0.500         | 0.200                |
| 0.20    | 0.667         | 0.300                |
| 0.50    | 0.833         | 0.600                |

Linear regression of p/n_a vs p gives slope ≈ 1.00 g mmol⁻¹ and
intercept ≈ 0.100 atm·g mmol⁻¹. For the Langmuir linear form
p/n_a = 1/(n_m K) + p/n_m, slope = 1/n_m and intercept = 1/(n_m K),
so

    n_m = 1/slope = 1.00 mmol g⁻¹,   K = slope/intercept = 10.0 atm⁻¹

Adsorption free energy (p° = 1 atm standard state):

    ΔG_ads ≈ −RT ln(K p°/p_ref) → ΔG_ads° = −RT ln(10.0) 
           = −8.314 × 300 × 2.303 ≈ −5.7 kJ mol⁻¹

reasonable for strong physisorption/weak chemisorption of CO on Pt.
Molecular footprint from monolayer capacity:

    a_m = 1/(N_A n_m) = 1/(6.022×10²³ × 1.00×10⁻³ mol g⁻¹ × S_BET)

requires the specific surface area; for a 50 m² g⁻¹ catalyst,
site density = 6.022×10²³ × 1e-3 / 50 = 1.2×10¹⁹ sites m⁻² →
a_m = 0.083 nm² — of order a CO molecular cross-section (~0.1 nm²),
consistent with atop adsorption; on Pt(111) CO occupies ~0.13 nm²
per molecule (literature value; flag as approximate).

### 11.2 Worked example — BET analysis of N₂ on mesoporous silica

N₂ adsorption at 77 K on a silica gel. Data generated to be BET-consistent
with n_m = 0.500 mmol g⁻¹, C = 100 (teaching data):

| x = p/p₀ | n_a (mmol g⁻¹) | y = x/[n_a(1−x)] (g mmol⁻¹) |
|----------|----------------|----------------------------|
| 0.10     | 0.510          | 0.218                      |
| 0.20     | 0.601          | 0.416                      |
| 0.30     | 0.698          | 0.614                      |
| 0.40     | 0.821          | 0.812                      |

(Note: the BET linear form uses x in the numerator — plotting
1/[n_a(1−x)] without the x numerator is a common student error that
gives a curve, not a line.)

Linear fit (points 0.10–0.30, the IUPAC-recommended window):
slope ≈ 1.98 g mmol⁻¹, intercept ≈ 0.020 g mmol⁻¹. Then

    n_m = 1/(slope + intercept) = 1/2.00 = 0.500 mmol g⁻¹
    C = (slope + intercept)/intercept = 2.00/0.020 = 100

Surface area with the conventional N₂ cross-section σ_m = 0.162 nm²:

    S_BET = n_m N_A σ_m = 5.00×10⁻⁴ mol g⁻¹ × 6.022×10²³
            × 0.162×10⁻¹⁸ m² = 48.8 m² g⁻¹

First-layer vs liquid enthalpy difference:
E₁ − E_L = RT ln C = 8.314 × 77 × ln 100 ≈ 2.95 kJ mol⁻¹ — a modest
monolayer enhancement typical of N₂ on hydroxylated oxides. A C value
of ~10³ or more would instead flag micropore filling being misread as
BET multilayer adsorption (see §5.3).

### 11.3 Worked example — Kelvin radius and pore-size estimate

For N₂ at 77 K condensing in a cylindrical mesopore: γ_lv ≈ 8.85 mN m⁻¹
and V_m ≈ 34.7 cm³ mol⁻¹ (liquid-nitrogen literature values). At
x = p/p₀ = 0.50, ln x = −0.693:

    r_k = −2γV_m/(RT ln x)
        = −2(8.85×10⁻³)(3.47×10⁻⁵)/(8.314 × 77 × (−0.693))
        = 6.14×10⁻⁷/443 ≈ 1.4 nm

The Kelvin radius r_k is the radius of the hemispherical meniscus; the
pore radius is r_p = r_k + t, where t is the pre-adsorbed film
thickness (~0.5–0.6 nm for N₂ at this pressure) → r_p ≈ 1.9–2.0 nm,
right at the micropore/mesopore boundary. Repeating over the
condensation branch gives the pore-size distribution after BJH or,
preferably, NLDFT analysis; the ~0.3–0.5 nm systematic offset between
Kelvin-derived and NLDFT pore widths is a known artifact of the
macroscopic Kelvin assumption (§6.3, §13).

### 11.4 Worked example — Freundlich power-law fit

Two points from a heterogeneous carbon adsorbent: (p₁ = 0.01 atm,
n₁ = 0.10 mmol g⁻¹) and (p₂ = 1.0 atm, n₂ = 0.50 mmol g⁻¹). In the
Freundlich form n_a = k p^{1/n},

    log(n₂/n₁)/log(p₂/p₁) = 1/n = log(5)/log(100) = 0.699/2 = 0.349

→ n ≈ 2.9 (within the usual 1–5 range), k = n₁/p₁^{0.349} ≈
0.10/10^{−0.698} ≈ 0.50 mmol g⁻¹ atm^{−1/n}. The fit is local: it fails
at high pressure because Freundlich has no saturation limit — Langmuir
or Sips forms are needed where a plateau exists.

### 11.5 Worked example — isosteric heat of adsorption

From Clausius–Clapeyron, two isotherms give the pressure p₁, p₂ needed
to reach the same coverage θ at T₁ = 298 K and T₂ = 308 K.
Suppose p₁ = 0.10 atm and p₂ = 0.15 atm (adsorption weaker at higher T,
so more pressure needed — physically sensible):

    ln(p₂/p₁) = −q_st/R · (1/T₂ − 1/T₁)
    ln(1.5) = 0.405 = −q_st/R · (1/308 − 1/298)
    (1/308 − 1/298) = −1.09×10⁻⁴ K⁻¹
    q_st = 0.405 × 8.314 / 1.09×10⁻⁴ ≈ 30.9 kJ mol⁻¹

A differential heat of ~31 kJ mol⁻¹ — physisorption range, consistent
with N₂ or CO₂ on activated carbon (typical −20 to −40 kJ mol⁻¹;
unverified for a specific adsorbent).

### 11.6 Worked example — Dubinin–Radushkevich micropore filling

For a microporous activated carbon, the DR equation is

    ln n_a = ln n_0 − D[log₁₀(p₀/p)]²

Take n_0 = 0.50 mmol g⁻¹ and D = 2.0 (illustrative). At p/p₀ = 0.10
(log₁₀(10) = 1):

    ln n_a = ln(0.50) − 2.0(1)² = −0.693 − 2.0 = −2.69
    n_a = e^{−2.69} = 0.068 mmol g⁻¹

At p/p₀ = 0.01 (log = 2): ln n_a = −0.693 − 8.0 → n_a ≈ 1.7×10⁻⁴
mmol g⁻¹ — the isotherm saturates extremely steeply, the signature of
micropore filling rather than surface coverage (Type I isotherm).
The DR characteristic energy E relates to D through the affinity
coefficient β: D = (RT/βE)²·(2.303)²-type expressions appear in the
literature (exact prefactor depends on log base and units — flag);
E values ~15–25 kJ mol⁻¹ are typical for N₂/carbon (unverified).
CO₂ at 273 K probes ultramicropores (< 0.7 nm) that N₂ at 77 K cannot
reach on experimental timescales — a standard characterization trick.

### 11.7 Worked example — competitive (multicomponent) Langmuir selectivity

For a binary mixture on a homogeneous surface, competitive Langmuir
gives θ_i = K_i p_i/(1 + Σ_j K_j p_j). Take equimolar CO₂/CH₄ at
total pressure 10 atm (p_i = 5 atm each) on activated carbon with
K_CO₂ = 0.5 atm⁻¹ and K_CH₄ = 2.0 atm⁻¹ (illustrative Henry-range
constants; real values are coverage-dependent):

    denominator = 1 + 0.5(5) + 2.0(5) = 13.5
    θ_CO₂ = 2.5/13.5 = 0.185;   θ_CH₄ = 10/13.5 = 0.741

Adsorbed-phase selectivity α = (θ_CO₂/θ_CH₄)/(p_CO₂/p_CH₄) =
(0.185/0.741)/1 = 0.25 → CH₄ is preferentially adsorbed ~4:1. This is
the equilibrium basis of PSA natural-gas upgrading; real systems need
IAST (§11) because isotherms are nonlinear and heterogeneity matters.
The IAST working rule: mixture spreading pressure Π = RT∫₀^{p_i*}
n_i^0 dp/p must be equal for each component, where p_i* is the
hypothetical pure-component pressure giving the same Π — solving this
for both components and requiring Σx_i = 1 gives adsorbed-phase
composition. For near-Henry components it reduces to the competitive
Langmuir result above.

### 11.8 Worked example — TPD peak → desorption energy (Redhead equation)

Temperature-programmed desorption at heating rate β = 10 K s⁻¹ shows a
single peak at T_p = 500 K for a first-order desorption with pre-
exponential ν ≈ 10¹³ s⁻¹ (typical). The Redhead relation:

    E_des = RT_p [ln(ν T_p/β) − 3.64]
          = 8.314 × 500 × [ln(10¹³ × 500/10) − 3.64]
          = 4157 × [ln(5×10¹⁴) − 3.64]
          = 4157 × [33.84 − 3.64] = 4157 × 30.2 ≈ 126 kJ mol⁻¹

A chemisorption-strength binding energy — consistent with, e.g., CO on
Pt-group metals (literature range ~120–140 kJ mol⁻¹; unverified for a
specific system). The logarithmic dependence on ν means a factor-10
error in ν changes E by only ~RT_p ln 10 ≈ 9.5 kJ mol⁻¹ — TPD energies
are robust to the pre-exponential uncertainty, which is why Redhead's
formula is standard despite its assumptions (single site, first order,
no readsorption).

### 11.9 Worked example — breakthrough time for a fixed-bed adsorber

Idealized PSA-style estimate: a bed of activated carbon, mass m = 10 g,
adsorption capacity q = 2.0 mmol g⁻¹ at the feed partial pressure →
total capacity = 20 mmol CO₂-equivalent. Feed: 100 mL min⁻¹ of gas at
1% CO₂ in N₂, 298 K. Molar flow of feed:

    ṅ = PV/RT = (101325 Pa)(100×10⁻⁶ m³/60 s)/(8.314 × 298)
       ≈ 6.8×10⁻⁵ mol s⁻¹
    CO₂ flow = 0.01 × ṅ = 6.8×10⁻⁷ mol s⁻¹

Ideal (equilibrium, no mass-transfer resistance) breakthrough:

    t_b ≈ 20×10⁻³ mol / 6.8×10⁻⁷ mol s⁻¹ ≈ 29,000 s ≈ 8 h

Real beds break through earlier because the mass-transfer zone (MTZ)
occupies a fraction of the bed — the usable capacity is typically
80–90% of equilibrium for well-designed beds (rule of thumb;
depends on LDF coefficient k and flow rate). This simple capacity/
flow balance is the first design equation of every adsorption
separator (D036/D080 cross-refs), with the MTZ length L_MTZ =
u·(q*/c₀)·(1/k_eff)-type expressions governing the correction.

### 11.10 Worked example — Kelvin radius scan across the condensation branch

Using the same N₂/77 K constants (γ = 8.85 mN m⁻¹, V_m = 34.7 cm³
mol⁻¹), the Kelvin radius r_k = −2γV_m/(RT ln x) at several relative
pressures:

    x = p/p₀   ln x     r_k (nm)   note
    0.40       −0.916   1.05       near micropore limit
    0.50       −0.693   1.38
    0.60       −0.511   1.88
    0.80       −0.223   4.31
    0.90       −0.105   9.16
    0.95       −0.051   18.9       approaching macropore

Adding the adsorbed-film thickness t (t ≈ 0.4–0.8 nm for N₂ in this
range, estimated from the Halsey/FHH relation or measured film
thickness) gives pore radii r_p = r_k + t. A steep rise of adsorbed
amount between x = 0.5 and 0.8 therefore signals condensation in pores
of radius ~2–5 nm — the signature of an H1-type hysteresis loop in
ordered mesoporous silicas (e.g., MCM-41 with ~4 nm pores condenses
near x ≈ 0.4–0.5). This is how a single adsorption isotherm maps the
pore-size distribution: each point on the condensation branch
corresponds to one pore size. Caveats: the desorption branch is
controlled by pore blocking/network effects (ink-bottle pores empty
only when the neck empties), so equilibrium PSD should use the
adsorption branch or NLDFT kernels (§6.3).

### 11.11 Worked example — porosity and pore volume bookkeeping

For a mesoporous silica: skeletal (true) density ρ_skel = 2.20 g cm⁻³
(amorphous SiO₂), BET surface area 800 m² g⁻¹, pore volume from the
plateau of the isotherm V_p = 0.80 cm³ g⁻¹. The total (envelope)
density is

    1/ρ_bulk = 1/ρ_skel + V_p = 1/2.20 + 0.80 = 0.455 + 0.80 = 1.25 cm³ g⁻¹
    ρ_bulk ≈ 0.80 g cm⁻³

Porosity ε = V_p/(V_p + 1/ρ_skel) = 0.80/1.255 ≈ 0.64 — a highly
porous material consistent with ordered mesoporous silicas
(MCM-41/SBA-15 family, ε ~ 0.5–0.8; order of magnitude). Check via
geometric estimate: cylindrical pores of radius r_p = 2.5 nm and area
800 m²/g give V = S·r_p/2 = 800 m²/g × 1.25×10⁻⁹ m = 1.0×10⁻⁶ m³/g
= 1.0 cm³/g — within ~25% of the measured 0.80, the expected
agreement given pore geometry is not perfectly cylindrical and the
Kelvin/BJH PSD is approximate (§11.10 caveats). This three-way
consistency check (density, surface area, pore volume) is standard
practice when validating a porous-materials data set.

### 11.12 Worked example — Henry's law limit and isosteric enthalpy sign

At sufficiently low pressure every isotherm reduces to Henry's law
n_a = K_H p. For a microporous carbon with K_H = 2.0 mmol g⁻¹ atm⁻¹
(illustrative), at p = 0.001 atm: n_a = 2×10⁻³ mmol g⁻¹ — linear and
proportional to pressure. The Henry constant connects to the
zero-coverage adsorption enthalpy through van't Hoff temperature
dependence: d ln K_H/d(1/T) = −ΔH_ads/R (van't Hoff form). A measured
doubling of K_H from 293 K to 273 K gives

    −ΔH_ads/R = ln(K_273/K_293)/(1/273 − 1/293)
              = ln 2/(2.50×10⁻⁴ K⁻¹) ≈ 2770 K
    ΔH_ads ≈ −23 kJ mol⁻¹

— an exothermic physisorption-range heat, consistent with weakly
bound gas on carbon. This is the dilute-limit route to adsorption
energetics, complementary to TPD (§11.8) which probes finite-coverage
desorption.

### 11.13 Worked example — micropore volume from DR capacity

For a microporous activated carbon, the DR equation extrapolates to the
micropore capacity n_0 (amount filling all micropores). Take
n_0 = 10.0 mmol g⁻¹. Converting to liquid-equivalent pore volume with
the molar volume of liquid N₂ at 77 K (V_m ≈ 34.7 cm³ mol⁻¹ —
same constant as the Kelvin calculation):

    V_micro = n_0 · V_m = 10.0×10⁻³ mol g⁻¹ × 34.7 cm³ mol⁻¹
            ≈ 0.35 cm³ g⁻¹

— a typical micropore volume for activated carbons (literature range
~0.2–0.6 cm³ g⁻¹; order of magnitude). This n_0·V_m conversion assumes
the adsorbate condenses to liquid density inside micropores — the core
assumption of the DR/pore-filling picture, and why micropore volumes
quoted from N₂ adsorption are "liquid-equivalent" volumes, not
geometric volumes. For CO₂ at 273 K (V_m of liquid CO₂ ≈ 44 cm³ mol⁻¹,
approximate), the same analysis on the same carbon typically gives a
larger accessible micropore volume because CO₂ reaches <0.7 nm pores
that N₂ kinetically cannot at 77 K — the discrepancy itself diagnoses
ultramicroporosity.

### 11.14 Worked example — Langmuir isotherm coupled to a mass balance (adsorbent sizing)

The Langmuir isotherm q_e = q_m·KC_e/(1 + KC_e) describes equilibrium
loading; design requires coupling it to the adsorbent mass balance
q_e = (C₀ − C_e)V/m. Suppose granular activated carbon has
q_m = 250 mg g⁻¹ and K = 0.02 L mg⁻¹ for methylene blue (illustrative
fitted values in the observed range for dye/carbon systems, flag),
and we treat 1000 L of wastewater at C₀ = 25 mg L⁻¹ with m = 0.5 kg of
carbon. The mass balance gives

    q_e = (25 − C_e) × 1000/500 = 2(25 − C_e) mg g⁻¹

Setting this equal to the isotherm:

    250 × 0.02 C_e/(1 + 0.02 C_e) = 2(25 − C_e)
    → 5C_e/(1 + 0.02C_e) = 50 − 2C_e

Try C_e = 8 mg L⁻¹: LHS = 40/1.16 ≈ 34.5, RHS = 34 — essentially
converged. So C_e ≈ 8 mg L⁻¹, i.e., ~68 % removal, and the carbon is
loaded to q_e ≈ 34 mg g⁻¹ — only ~14 % of q_m. The lesson: for a
Langmuir adsorbate the isotherm bends over, so pushing removal past
~70 % requires disproportionately more adsorbent (the last few mg/L
of contaminant are the most expensive). This coupled isotherm +
balance is the standard design calculation for GAC contactors, and
its failure mode — breakthrough curves (§9, §11) — occurs precisely
when the mass-balance line crosses the isotherm at higher C_e than
the design point.

### 11.15 Worked example — BET plot numerics for surface area

Nitrogen adsorption at 77 K gives n (mmol g⁻¹) vs relative pressure.
Take illustrative data (real activated-carbon data have this shape,
flag): at p/p₀ = 0.1, 0.2, 0.3 → n = 1.00, 1.80, 2.40 mmol g⁻¹. The
BET linear form is

    y = [p/p₀]/[n(1 − p/p₀)] = (C_BET − 1)/(n_m C_BET) · x + 1/(n_m C_BET),
    x = p/p₀

Computing y:

    x = 0.1: y = 0.1/(1.00 × 0.9)   = 0.111
    x = 0.2: y = 0.2/(1.80 × 0.8)   = 0.139
    x = 0.3: y = 0.3/(2.40 × 0.7)   = 0.179

Two-point slope ≈ (0.179 − 0.111)/(0.3 − 0.1) = 0.34 (mmol g⁻¹)⁻¹,
intercept ≈ 0.077 (mmol g⁻¹)⁻¹. Then

    n_m = 1/(slope + intercept) = 1/0.415 ≈ 2.41 mmol g⁻¹
    C_BET = slope/intercept + 1 ≈ 5.4

The monolayer capacity converts to surface area via the molecular
cross-section σ(N₂) = 0.162 nm²:

    S_BET = n_m·N_A·σ = 2.41×10⁻³ × 6.022×10²³ × 0.162×10⁻¹⁸
          ≈ 235 m² g⁻¹

— a modest microporous carbon (typical activated carbons range
~500–1500 m² g⁻¹; the low n_m here is consistent with a partly
mesoporous or partially activated sample, flag). The assumptions to
state: the BET model assumes a uniform surface and multilayer
condensation, valid only for p/p₀ ≈ 0.05–0.3; below that the
micropore-filling regime (DR/t-plot, §5, §11.17) takes over, which is
why BET applied blindly to microporous carbons underestimates true
area — a known systematic error.

### 11.16 Worked example — Dubinin–Radushkevich energetics for CO₂ storage

For microporous carbons the DR equation ln V = ln V₀ − D·log²W
(with W = RT ln(p₀/p) the adsorption potential) extrapolates to the
micropore capacity V₀ and yields the characteristic adsorption
energy. For CO₂ at 298 K, p₀ ≈ 63 bar (saturation pressure). At
p = 5 bar:

    W = RT ln(63/5) = 8.314 × 298 × ln(12.6) ≈ 6.3 kJ mol⁻¹

— a small adsorption potential, meaning the pore fills readily even
at modest pressure. For methane near its normal boiling point
(190 K, p₀ ≈ 46 bar — methane is supercritical at 298 K so the DR
potential must be referenced below T_c; flag), at p = 5 bar:
W = RT ln(46/5) ≈ 8.314 × 190 × 2.22 ≈ 3.5 kJ mol⁻¹. The DR slope D
relates to the adsorption energy through
E = 2.303·β·√D (β a structural similarity coefficient ≈ 1 for
similar adsorbates); in practice, DR plots of CO₂ on activated carbon
and MOFs give characteristic energies ~15–25 kJ mol⁻¹ — squarely in
the physisorption range but well above simple van der Waals contact,
consistent with enhanced adsorption in ultramicropores where the
overlapping potential fields of both walls act on the molecule
(established framework; D values are fit-dependent, flag).

The engineering use: CO₂ capture at ambient pressure exploits exactly
this — micropores < ~1 nm give strong adsorption at low partial
pressure (flue gas pCO₂ ≈ 0.1–0.15 bar → W ≈ RT ln(63/0.12) ≈ 15.5
kJ mol⁻¹ still adsorbs appreciably), while regeneration by
pressure/temperature swing exploits the modest energy scale. This
single parameter, E_DR, is what separates "gas storage" carbons
(high E, ultramicroporous) from "solution decolorizing" carbons
(broad PSD, moderate E) in product specification.

### 11.17 Worked example — t-plot micropore analysis

The t-plot separates micropore filling from multilayer adsorption on
external/mesopore surfaces: plot adsorbed liquid-equivalent volume
V (cm³ g⁻¹) vs statistical film thickness t (nm). The intercept at
t = 0 gives micropore volume V_μ; the slope gives external area via
S_ext = 1000·dV/dt (V in cm³ g⁻¹, t in nm, S in m² g⁻¹ — derived
from V = V_μ + S·t×10⁻³ with unit conversions, flag). Using the
Harkins–Jura thickness equation

    t(Å) = [13.99/(0.034 − log₁₀(p/p₀))]^{1/2}

At p/p₀ = 0.4: t = [13.99/(0.034 + 0.398)]^{1/2} = [32.4]^{1/2}
≈ 5.7 Å ≈ 0.57 nm. Take illustrative adsorption data consistent with
a microporous carbon:

    t = 0.6 nm → V = 0.45 cm³ g⁻¹
    t = 1.0 nm → V = 0.53 cm³ g⁻¹
    t = 1.4 nm → V = 0.61 cm³ g⁻¹

Slope = (0.61 − 0.45)/(1.4 − 0.6) = 0.20 cm³ g⁻¹ nm⁻¹ →
S_ext = 1000 × 0.20 = 200 m² g⁻¹; intercept V_μ ≈ 0.45 − 0.20×0.6
≈ 0.33 cm³ g⁻¹. Compare with the BET monolayer picture (§11.15):
here the "extra" uptake below t ≈ 0.7 nm is micropore filling, not
monolayer coverage — the reason t-plot and αs-plot analyses are
mandatory for microporous materials before quoting surface areas.
Cross-check: V_μ = 0.33 cm³ g⁻¹ for N₂ (V_m = 34.7 cm³ mol⁻¹) implies
n_0 ≈ 9.5 mmol g⁻¹, consistent with the DR micropore capacity used in
§11.13 — two independent routes converging on the same number is the
expected consistency check for a well-characterized microporous
carbon (established methodology; data illustrative).

### 11.18 Worked example — BJH mesopore sizing from a desorption step

For mesopores (2–50 nm) the Kelvin equation gives the core radius
r_k at which the pore empties:

    r_k = −2γV_m/(RT ln(p/p₀))

For N₂ at 77 K, γ ≈ 8.85 mN m⁻¹, V_m ≈ 34.7 cm³ mol⁻¹
(3.47×10⁻⁵ m³ mol⁻¹). At p/p₀ = 0.5 on desorption:

    r_k = 2(8.85×10⁻³)(3.47×10⁻⁵)/(8.314 × 77 × 0.693)
        ≈ 1.4 nm

The BJH pore radius adds the adsorbed film thickness:
r_p = r_k + t ≈ 1.4 + 0.5 ≈ 1.9 nm — just at the micro/mesopore
boundary. At p/p₀ = 0.8: r_k ≈ 4.3 nm, t ≈ 0.8 nm → r_p ≈ 5 nm, a
true mesopore. The BJH procedure converts each desorption step
ΔV_ads between successive p/p₀ points into a pore volume using the
geometry factor (cylinder: ΔV_p = ΔV_ads·r_p/(r_k + Δt/2) — the
Kelvin core empties while the film remains). This is how a
"pore-size distribution" is actually constructed — a derivative of
the isotherm, not a direct measurement — and why BJH PSDs are
notoriously sensitive to the branch used (desorption vs adsorption
hysteresis, §6) and to the film-thickness model assumed (flag:
classical BJH uses the Harkins–Jura/FH thickness curves; modern
NLDFT avoids the geometric assumption entirely).

### 11.19 Worked example — ion-exchange capacity of zeolite A

Zeolite capacity is a stoichiometric quantity, not a fitted isotherm.
Sodium aluminosilicate zeolite A (LTA) has idealized formula
Na₁₂[(AlO₂)₁₂(SiO₂)₁₂]·27H₂O. Molar mass ≈
12(22.99) + 12(26.98+2×16) + 12(28.09+2×16) + 27(18.015)
≈ 276 + 708 + 721 + 486 ≈ 2190 g mol⁻¹. Each formula unit carries
12 exchangeable Na⁺, so the cation-exchange capacity is

    CEC = 12/2190 ≈ 5.5×10⁻³ mol charge g⁻¹ ≈ 550 meq per 100 g

— matching the literature range for zeolite A (~500–600 meq/100 g,
established). The practical operation: hard water passes through a
bed where Ca²⁺/Mg²⁺ displace Na⁺ (2 Na⁺ per Ca²⁺ for charge balance:
Ca²⁺ + 2 Na-Z → Ca-Z₂ + 2 Na⁺); regeneration uses a concentrated NaCl
brine which reverses the exchange by mass action (the exchange
equilibrium constant is modest, K ≈ 1–10 for Ca/Na on LTA — flag,
composition-dependent). The same arithmetic — framework charge per
unit cell divided by molar mass — gives CECs for other zeolites
(ZSM-5 ≈ 0.5–1 meq/g, mordenite ≈ 1–2 meq/g, order of magnitude) and
for layered clays where CEC arises from isomorphic substitution in
the aluminosilicate sheets rather than a three-dimensional cage
(D015 cross-ref).

### 11.20 Worked example — hydrogen uptake by palladium (chemisorption capacity)

Pd dissolves atomic hydrogen endothermically up to H/Pd ≈ 0.6 at
ambient pressure (bulk absorption, distinct from surface
chemisorption — flag distinction). The gravimetric capacity is

    w = x·M_H/(M_Pd + x·M_H) = 0.6 × 1.008/(106.42 + 0.6×1.008)
      ≈ 0.57 wt %

For a 10 g Pd membrane/foil this stores 0.057 g H₂ ≈ 0.028 mol —
small by storage standards (DOE targets are ~5 wt % for onboard
storage) but the absorption/desorption is fully reversible and fast,
which is why Pd-based membranes and hydrogen sensors work on this
chemistry. Note the honest caveat: this is absorption into the metal
lattice (α/β-phase Pd–H system with a miscibility gap near
H/Pd ≈ 0.3 — established), not adsorption onto a surface, so the
"uptake" does not follow a Langmuir isotherm at all; it follows a
Sieverts' law p^½ dependence for the equilibrium pressure of the
α/β phases. Conflating the two mechanisms is a common error in
hydrogen-storage literature reviews (flag).

### 11.21 Worked example — competitive Langmuir selectivity in flue gas

For a binary gas mixture on uniform sites, the competitive Langmuir
isotherm gives

    θ_i = b_i p_i/(1 + Σ_j b_j p_j)

Take activated carbon at 298 K with b_CO₂ ≈ 5 bar⁻¹ and
b_N₂ ≈ 0.2 bar⁻¹ (illustrative fitted values; real carbon selectivity
for CO₂/N₂ is typically a factor ~20–50 in Henry constants, flag)
treating a flue gas at p_CO₂ = 0.15 bar, p_N₂ = 0.75 bar (rest inert):

    Denominator = 1 + 5(0.15) + 0.2(0.75) = 1 + 0.75 + 0.15 = 1.90
    θ_CO₂ = 0.75/1.90 ≈ 0.40;   θ_N₂ = 0.15/1.90 ≈ 0.08

Adsorbed-phase CO₂ fraction ≈ 0.40/(0.40 + 0.08) ≈ 83 % versus
15 % in the gas — a ~5-fold enrichment. Note the selectivity is
θ_CO₂/θ_N₂ = b_CO₂p_CO₂/b_N₂p_N₂ = 5.0 — the competitive denominator
cancels exactly in the ratio, so selectivity is set by b ratios
(times partial pressures), not by total loading. This is why adding
N₂ at high pressure barely dilutes CO₂ capture (it occupies few
sites) but does compete for capacity at high loadings — the
competitive-Langmuir picture behind PSA flue-gas capture design and
the reason CO₂/N₂ selectivity, not single-gas capacity, is the
figure of merit quoted for sorbents (D040/D036 cross-refs).

### 11.22 Worked example — pressure-swing working capacity

A practical PSA sorbent is judged by working capacity — the
reversible uptake between adsorption and regeneration pressures —
not total capacity. Using a Langmuir fit b = 1.5 bar⁻¹,
q_m = 4.0 mmol g⁻¹ (illustrative for a CO₂ sorbent, flag):

    q(1 bar)   = 4.0 × 1.5×1/(1 + 1.5×1)   = 6.0/2.5 = 2.40 mmol g⁻¹
    q(0.10 bar)= 4.0 × 1.5×0.1/(1 + 1.5×0.1)= 0.60/1.15 ≈ 0.52 mmol g⁻¹
    Δq_working = 2.40 − 0.52 ≈ 1.9 mmol g⁻¹

Per kg of sorbent per cycle this delivers ~1.9 mol CO₂ ≈ 84 g —
the number that, multiplied by cycle frequency and bed mass,
determines capture rate. Two design consequences: (i) raising the
adsorption pressure helps only logarithmically at high p (Langmuir
saturation), so vacuum swing or temperature swing is often preferred
for the regeneration half; (ii) materials with steep low-pressure
uptake — microporous carbons and amine-functionalized sorbents where
chemisorption adds a high-affinity term — maximize Δq at low p,
which is precisely why ultra-microporous structure (DR energetics,
§11.16) and chemisorptive sites dominate real sorbent design over
raw BET area (established; D049 cross-ref).

### 11.23 Worked example — adsorption enthalpy from a two-temperature isotherm

The temperature dependence of the Langmuir constant follows a
van't Hoff form: b(T) ∝ exp(−ΔH_ads/RT) (ΔH_ads < 0 for exothermic
adsorption, so b falls as T rises). Measuring the half-coverage
pressure p_½ = 1/b at two temperatures gives ΔH_ads directly.
Suppose a microporous carbon shows p_½ = 0.10 bar at 298 K and
p_½ = 0.25 bar at 318 K for a test vapor (illustrative):

    b_298/b_318 = p_½(318)/p_½(298) = 2.5
    ln 2.5 = (−ΔH_ads/R)(1/298 − 1/318)
    0.916 = (−ΔH_ads/8.314)(3.356 − 3.145)×10⁻³
    → ΔH_ads ≈ −36 kJ mol⁻¹

— a chemisorption-range or strong-physisorption enthalpy, consistent
with the DR energies of §11.16 and far above simple van der Waals
contact (~−20 kJ mol⁻¹ for N₂/carbon, §11.13 isosteric heat). This
two-point van't Hoff route is the standard quick estimate of
adsorption heat from isotherms measured at two temperatures —
more robust than single-isotherm fits because it does not assume a
specific isotherm model, only that b(T) follows Arrhenius behavior
(established; the isosteric method of §11.9 is the multi-point
refinement). It also diagnoses sorbent quality: ΔH_ads < ~15 kJ mol⁻¹
means weak binding (poor low-pressure capacity), while
> ~60 kJ mol⁻¹ suggests chemisorption with poor regenerability —
the design window for PSA sorbents is roughly 20–40 kJ mol⁻¹
(flag: ranges are guidance, not specification).

### 11.24 Worked example — monolayer capacity of a high-area MOF

MOF-5 (IRMOF-1, Zn₄O(BDC)₃) is famous for its very high BET area.
A measured S_BET ≈ 3800 m² g⁻¹ corresponds to a monolayer capacity

    n_m = S/(N_A·σ) = 3800/(6.022×10²³ × 0.162×10⁻¹⁸)
        = 3800/9.76×10⁴ ≈ 0.039 mol g⁻¹ ≈ 39 mmol g⁻¹

— nearly twenty times the activated-carbon value of §11.15, because
the MOF's surface is an ordered array of exposed metal-oxide clusters
and linker aromatic rings rather than a disordered carbon wall.
The same N₂ isotherm at low pressure (p/p₀ < 0.01) probes the
small-pore filling of the ~1.1 nm and ~1.5 nm cages (established pore
sizes, flag), while the huge BET area comes from multilayer
formation on the extensive mesoporous-like external surface created
by the framework's openness. This illustrates the central theme of
the field: surface area and pore volume are necessary but not
sufficient descriptors — two materials with equal BET areas can have
completely different adsorption performance because selectivity
lives in the pore chemistry and size distribution, not the area
(D038/D049 cross-refs; machine-learning MOF screening papers
explicitly warn that predicted surface area alone is a poor
predictor of working capacity). As a closing consistency check on
the whole isotherm toolkit: a material whose BET area is high but
whose DR energy is low and whose working capacity is poor is a
"surface without sites" — large area, weak binding — while the
reverse (low area, high energy, high capacity) describes the best
ultramicroporous sorbents. Characterization is therefore always
multi-technique: BET for area, DR/t-plot for micropore volume,
BJH/NLDFT for mesoporosity, TPD/van't Hoff for binding energy,
and breakthrough for working capacity — no single isotherm number
tells the whole story. One final quantitative consistency check
across the isotherm family: for the same microporous carbon, the
DR micropore volume (V_μ ≈ 0.33 cm³ g⁻¹, §11.17), the BET monolayer
capacity converted to a "BET area" (~235 m² g⁻¹, §11.15), and the
BJH mesopore volume (which should be small for a microporous
material) must all agree with the same raw isotherm — any
inconsistency flags a fitting-range error (BET applied outside
0.05–0.3, t-plot using the wrong thickness curve, BJH applied to a
Type I isotherm with no hysteresis). Good characterization reports
always show the raw isotherm alongside the three derived quantities,
precisely because each transformation bakes in assumptions that
can silently fail.

### 11.25 Worked example — Sips (Langmuir–Freundlich) isotherm numerics

Where sites are heterogeneous, the Sips equation interpolates between
Henry behavior at low p and a Langmuir plateau at high p:

    n_a = n_m (Kp)^{1/n} / [1 + (Kp)^{1/n}]

with heterogeneity exponent n ≥ 1 (n = 1 recovers Langmuir). Take
n_m = 2.5 mmol g⁻¹, K = 2 bar⁻¹, n = 2 (exponent 1/n = 0.5). At
three pressures:

    p = 0.10 bar: (Kp)^0.5 = 0.447 → n_a = 2.5 × 0.447/1.447 ≈ 0.77
    p = 0.50 bar: (Kp)^0.5 = 1.00 → n_a = 2.5 × 1/2        = 1.25
    p = 2.0  bar: (Kp)^0.5 = 2.00 → n_a = 2.5 × 2/3        = 1.67

Compare pure Langmuir (n = 1) at the same points with the same n_m
and K: θ = Kp/(1+Kp) gives n_a = 0.42, 1.00, and 1.82 mmol g⁻¹
respectively. The Sips form loads the low-pressure end much more
heavily (0.77 vs 0.42 at 0.1 bar) — the mathematical signature of a
strong-binding site tail — while converging to the same plateau.
This matters practically: a material whose uptake is genuinely
Sips-like removes trace contaminants far better than a Langmuir fit
would predict, and fitting a Sips isotherm to Langmuir-generated data
returns n ≈ 1 exactly, so n itself is the diagnostic of site
heterogeneity. In fitting practice n is correlated with K, so the
exponent should be fixed from independent evidence (e.g., TPD site
distribution) rather than floated freely — a known identifiability
trap in isotherm regression (established; D047 cross-ref for fitting
methodology).

### 11.26 Worked example — desorption energy from TPD peak shift with heating rate

For first-order desorption, the Redhead/TPD peak condition gives
the Kissinger relation

    ln(β/T_p²) = −E_des/(R T_p) + const

so two heating rates β₁, β₂ with peak temperatures T_p1, T_p2 give

    E_des = R · ln[(β₂/T_p2²)/(β₁/T_p1²)] / (1/T_p1 − 1/T_p2)

Take β₁ = 5 K s⁻¹ → T_p1 = 420 K and β₂ = 50 K s⁻¹ → T_p2 = 440 K
(illustrative CO-on-metal values, flag):

    ln(β₂/T_p2²) = ln(50/193600) = ln(2.58×10⁻⁴) = −8.26
    ln(β₁/T_p1²) = ln(5/176400)  = ln(2.84×10⁻⁵) = −10.47
    1/T_p1 − 1/T_p2 = 20/(420×440) = 1.082×10⁻⁴ K⁻¹
    E_des = 8.314 × (−8.26 + 10.47)/1.082×10⁻⁴
          = 8.314 × 2.21/1.082×10⁻⁴ ≈ 1.7×10⁵ J mol⁻¹ ≈ 170 kJ mol⁻¹

— a chemisorption-scale binding energy, consistent with the
CO/Pt literature range (~130–150 kJ mol⁻¹ depending on coverage;
flag). The method's virtue: E_des falls out without assuming a
pre-exponential factor, because β and T_p co-vary. Caveats: it assumes
first-order kinetics and a single adsorption state — overlapping
TPD peaks or readsorption shift T_p and bias E_des low; peak
*areas* (not just positions) give coverage dependence of E_des,
which is usually what one actually wants for catalyst deactivation
models (D029/D036 cross-refs). A third heating rate turns the pair
into a consistency check: the three points must be collinear in the
Kissinger plot, and curvature signals distributed kinetics.

### 11.27 Worked example — shock-front (retention) velocity in a fixed bed

For a favorable (Langmuir-type) isotherm the adsorption zone steepens
into a shock front whose velocity follows from a solute balance over
the bed. With superficial gas velocity u, bed void fraction ε, bulk
density ρ_b and equilibrium slope dq/dc* (linear limit):

    v_shock = u / (ε + ρ_b · dq/dc*)

Take CO₂ adsorption on zeolite 13X pellets at 298 K, 1 bar:
c* = P/RT = 101325/(8.314×298) ≈ 41 mol m⁻³; working capacity
q ≈ 2.5 mol kg⁻¹ → dq/dc* ≈ 0.061 m³ kg⁻¹. With u = 0.1 m s⁻¹,
ε = 0.40, ρ_b = 800 kg m⁻³:

    v_shock = 0.1/(0.40 + 800×0.061) = 0.1/49.2 ≈ 2.0×10⁻³ m s⁻¹

— about 2 mm s⁻¹ (≈ 12 cm min⁻¹), i.e., the gas travels ~50× faster
than the concentration front. A 0.5 m bed therefore breaks through
in ≈ 250 s ≈ 4 min, matching the simple breakthrough estimate of
§11.9 but now with the retardation factor R = 1 + ρ_b dq/dc*/ε ≈
123 made explicit. The result explains PSA cycle design: the shock
must traverse the bed within the adsorption step, so bed length is
set by v_shock × t_step, and the roll-up of the front (self-sharpening
because the isotherm is favorable) is what makes the breakthrough
curve steep and the working capacity close to equilibrium (established;
D036/D073 cross-refs). For an unfavorable isotherm no shock forms —
the front spreads proportionally to √t and breakthrough is gradual,
the classic signature of mass-transfer-limited or repulsive
(isotherm-reversed) systems.

### 11.28 Worked example — pseudo-second-order adsorption kinetics

The pseudo-second-order model dq/dt = k₂(q_e − q)² integrates to

    q_t = q_e² k₂ t/(1 + q_e k₂ t),    equivalently   t/q_t = 1/(k₂ q_e²) + t/q_e

so a plot of t/q_t versus t is linear with slope 1/q_e and intercept
1/(k₂ q_e²). Suppose batch data for a dye on activated carbon give
q_e = 120 mg g⁻¹ and k₂ = 0.030 g mg⁻¹ min⁻¹ (fitted values, flag).
Then q_e k₂ = 3.6 min⁻¹ and:

    t = 1 min:  q_t = 120 × 3.6/(1+3.6)       = 93.9 mg g⁻¹
    t = 5 min:  q_t = 120 × 18/(1+18)        = 113.7 mg g⁻¹
    t = 10 min: q_t = 120 × 36/(1+36)        = 116.8 mg g⁻¹
    t → 90 % of q_e needs q_e k₂ t = 9 → t = 2.5 min

The model's physical reading — rate proportional to the *square* of
remaining capacity — is consistent with chemisorption-limited uptake
or site–site interactions, and it is empirically excellent for most
aqueous dye/metal uptake data even when the mechanism is more
complex (a known over-interpretation trap; flag). Practically, the
linearized form is fit by ordinary least squares: slope = 8.33×10⁻³
g mg⁻¹ recovers q_e, intercept = 2.3×10⁻³ min·g mg⁻¹ recovers k₂ —
and the intercept's leverage on k₂ is why k₂ uncertainties are
usually 2–3× larger than q_e's (established; D021/D047 cross-refs).

### 11.29 Worked example — Dubinin–Astakhov exponent n for micropore filling

The Dubinin–Astakhov generalization of the DR equation is

    W = W₀ exp[−(A/E)ⁿ],   A = RT ln(p₀/p)

with n = 2 recovering DR. For CO₂ on a microporous carbon at 298 K
with characteristic energy E = 20 kJ mol⁻¹, take p/p₀ = 0.01 →
A = 8.314×298×ln(100) = 11.4 kJ mol⁻¹, so A/E = 0.57:

    n = 2 (DR, carbons):    W/W₀ = exp[−(0.57)²]   = exp(−0.325) ≈ 0.72
    n = 3 (zeolitic):       W/W₀ = exp[−(0.57)³]   = exp(−0.185) ≈ 0.83
    n = 1.5 (wide pores):   W/W₀ = exp[−(0.57)^1.5] = exp(−0.430) ≈ 0.65

The exponent controls how sharply filling turns on with pressure:
higher n gives a steeper, more threshold-like isotherm — the
micropore-filling signature of molecular-sieve zeolites — while n
near 1.5–2 describes the broader energy distributions of activated
carbons. In practice n and E are strongly correlated in nonlinear
fits, so n is often fixed (n = 2 for carbons, n = 3 proposed for
zeolites) and only E floated; the DR/DA framework remains the
standard route from CO₂ isotherms to micropore volume W₀ and
adsorption energy for carbon-capture sorbent screening (established;
D036/D079 cross-refs). The same A/E ratio underlies the affinity
coefficient β used to transfer isotherms between gases:
E_A = β·E₀ with β ≈ 1 for CO₂ relative to the benzene reference.

### 11.30 Worked example — ion-exchange selectivity coefficient (mass action)

For homovalent ion exchange the mass-action law gives the separation
factor

    α_{K/Na} = (q_K/q_Na)/(c_K/c_Na) = K_{Na}^{K}

i.e., the ratio of the two ions' adsorbed-phase enrichment to their
solution-phase ratio. Take a zeolite contacting a solution with
c_Na = 0.010 M and c_K = 0.001 M (10:1 Na:K). If the resin phase
analysis gives q_K/q_Na = 0.5 (K is enriched fivefold relative to
its solution share):

    α = 0.5/(0.001/0.010) = 0.5/0.10 = 5

— potassium is preferred ~5:1 over sodium, the classic result for
Linde Type A / faujasite zeolites where the smaller, more
strongly hydrated Na⁺ fits the cages less well (established
qualitative ordering; the exact α depends on Si/Al ratio and
hydration, flag). The mass-action form also predicts the practical
limit: as the feed becomes K-dominated, q_K/q_Na → α·c_K/c_Na and
the resin's effective capacity for the *minority* ion collapses —
which is why softening resins exhaust suddenly once Ca²⁺/Mg²⁺
break through (divalent ions have α ~ 10²–10³ vs Na⁺, exhausting
capacity ~100× faster per equivalent; D080 cross-ref). For
heterovalent exchange the law generalizes to
q_i/q_j = K_ij (c_i/c_j)^{z_j/z_i}, so the 2:1 selectivity of
Ca²⁺ over Na⁺ carries an extra square-root concentration dependence
that makes water-softener design a coupled equilibrium–kinetics
problem rather than a simple capacity check.

### 11.31 Worked example — minimum work of PSA regeneration

Pressure-swing adsorption regenerates by isothermal depressurization;
the minimum (reversible) work per mole of gas separated is the
isothermal compression free energy

    W_min = RT ln(p_high/p_low)

For CO₂ capture cycling between p_high = 10 bar and p_low = 0.1 bar
(at 298 K):

    W_min = 8.314×298×ln(100) ≈ 11.4 kJ mol⁻¹

For a sorbent with working capacity ~2 mol kg⁻¹ this is ~23 kJ per
kg of sorbent per cycle — i.e., ~11 kJ per mole of CO₂ captured.
Compare the heat of
adsorption (~25–35 kJ mol⁻¹, §11.23): the *minimum* separation work
is of the same order as the binding energy, so real PSA plants run
at ~30–60 % second-law efficiency once compression inefficiency,
purge losses, and vacuum pumping are included (established process
economics; D073/D036 cross-refs). The design trade-offs fall out of
the same formula: raising p_high/p_low increases W_min logarithmically
but increases working capacity (via the isotherm's pressure
dependence, §11.22), while temperature-swing regeneration trades
RT ln(p ratio) for RT₀ΔH_ads/R(1/T_cold−1/T_hot)-type enthalpic
costs — the reason TSA suits high-ΔH sorbents and PSA suits
moderate-ΔH ones. This is the thermodynamic floor under all
adsorption-separation energy claims.

### 11.32 Worked example — mass-transfer-zone (MTZ) sizing from breakthrough times

The shock-front velocity of §11.27 predicts the ideal breakthrough
time t* = L/v_shock for a bed of length L. Real beds show a finite
mass-transfer zone: breakthrough (say 5 % leakage) at t_b < t* and
exhaustion (95 %) at t_e > t*. The usable fraction of the bed's
equilibrium capacity is approximately

    f_usable ≈ t_b/t*    (for a roughly symmetric breakthrough curve)

Take the zeolite bed of §11.27: L = 0.5 m, v_shock ≈ 2.0×10⁻³ m s⁻¹
→ t* = 250 s. Measured breakthrough at t_b = 210 s, exhaustion at
t_e = 300 s. Then

    f_usable ≈ 210/250 = 0.84 → MTZ ≈ (1 − 0.84)·L ≈ 0.08 m
    LUB (length of unused bed) ≈ L − L_MTZ ≈ 0.42 m

i.e., only ~84 % of the equilibrium capacity is harvested before
leakage forces regeneration — the standard reason PSA working
capacity (§11.22) is derated 10–30 % below the isotherm prediction.
The MTZ length scales with the combined film/pore diffusion time:
L_MTZ ≈ v_shock·t_MT where t_MT is the mass-transfer time constant;
halving particle diameter roughly halves t_MT (diffusion time ∝
d_p²) and therefore shortens the MTZ, at the cost of higher pressure
drop (∝ 1/d_p²) — the classic adsorbent-pellet trade-off of fixed-bed
design (established; D036/D071 cross-refs). If t_b/t* falls below
~0.7 the bed is badly mass-transfer-limited and no amount of
regeneration schedule fixes it — the fix is smaller particles,
higher temperature, or a better-shaped isotherm.

### 11.33 Worked example — BET monolayer capacity → surface area conversion

The BET monolayer capacity n_m (mmol g⁻¹) converts to area through an
assumed molecular cross-section σ_m:

    S_BET = n_m · N_A · σ_m

For N₂ at 77 K the conventional σ_m = 0.162 nm² = 1.62×10⁻¹⁹ m²
(estimated from liquid density; the single largest systematic
uncertainty in BET, flag). If a microporous carbon gives
n_m = 4.8 mmol g⁻¹:

    S_BET = 4.8×10⁻³ mol g⁻¹ × 6.022×10²³ mol⁻¹ × 1.62×10⁻¹⁹ m²
          ≈ 4.7×10⁵ m² kg⁻¹ ≈ 470 m² g⁻¹

The same isotherm re-analyzed with σ_m = 0.17 nm² (some literature
conventions) shifts S_BET by ~5 % — small compared with the fitting-
range sensitivity of the BET plot itself (§11.15). Two deeper
caveats: (i) for micropores narrower than ~2 molecular diameters the
monolayer concept breaks down — N₂ cannot pack as a liquid-like
layer, so BET "area" of ultramicroporous carbons is an operational
number, not a physical area (the t-plot/DR analyses of §11.16–11.17
exist precisely because of this); (ii) for polar adsorbates
(CO₂, H₂O) σ_m is not transferable from N₂, so CO₂- or H₂O-derived
"areas" carry an extra assumption. The conversion is nonetheless the
standard reporting route because it is internally consistent across
materials — which is why BET areas are always quoted with the
adsorbate and temperature (established; D021/D025 cross-refs).

## 12. Safety

- Activated carbon and zeolites are low-toxicity solids; dust inhalation
  requires respiratory protection during handling (occupational hygiene).
- Some MOF precursors (metal salts, organic linkers) have toxicity — handle
  per SDS; solvent activation of porous materials uses organic solvents
  requiring fume-hood ventilation and solvent recovery.
- Gas cylinders for adsorption testing are high-pressure; standard
  compressed-gas safety applies.

## 13. Frontier research

- MOF/COF design by reticular chemistry for targeted separations;
  machine-learning screening of hypothetical MOFs (CoRE MOF database).
- Flexible/gate-opening frameworks: adsorption-induced structural
  transitions (breathing, gate-opening) exploited for sensing/separation.
- Covalent organic frameworks and porous organic polymers with record
  surface areas.
- In-situ X-ray/neutron diffraction tracking guest-induced framework
  dynamics.
- Electrochemical modulation of adsorption (electrosorption) for water
  desalination and ion pumping (D028 cross-ref).
- Biomimetic adsorbents: metal–organic polyhedra, peptide-templated
  materials.

## 14. Cross-disciplinary links

- D058 surface chemistry (interface thermodynamics, disjoining pressure);
  D056 solution thermodynamics; D057 colloids; D029 catalysis;
  D038 materials; D079/D080 environmental; D024 chromatography;
  D040 energy materials; D090 characterization techniques.

## 15. Glossary

- Adsorption: accumulation at interface (vs absorption into bulk).
- Adsorbate: species being adsorbed.
- Adsorbent: material providing the surface.
- Isotherm: adsorption vs pressure at constant T.
- Langmuir isotherm: monolayer, homogeneous-site model.
- BET isotherm: multilayer model for surface-area measurement.
- Freundlich isotherm: empirical power-law heterogeneity model.
- Temkin isotherm: adsorption heat decreasing linearly with coverage.
- Dubinin–Radushkevich: micropore-filling model.
- Coverage θ: fraction of adsorption sites occupied.
- Monolayer capacity n_m: amount adsorbed at completed monolayer.
- BET constant C: ratio of first-layer to liquid adsorption energies.
- Specific surface area S_BET: m² g⁻¹ from BET analysis.
- Micropore/mesopore/macropore: IUPAC size classes (<2 / 2–50 / >50 nm).
- Porosity ε: pore volume fraction.
- Kelvin equation: curvature-dependent vapor pressure (capillary condensation).
- Hysteresis loop: desorption-branch lag in mesoporous isotherms.
- TPD: temperature-programmed desorption spectroscopy.
- IAST: ideal adsorbed solution theory for mixtures.
- Spreading pressure Π: surface pressure equivalent for adsorption.
- Henry's law constant: infinite-dilution adsorption.
- Physisorption/chemisorption: physical vs chemical bonding.
- Pore-size distribution PSD: differential pore volume vs radius.
- Breakthrough curve: effluent concentration vs time in dynamic adsorption.
- Molecular sieve: adsorbent separating by molecular size.

## 16. Major equations summary

| Quantity | Equation |
|----------|----------|
| Langmuir isotherm | n_a = n_m Kp/(1 + Kp) |
| Langmuir linear | p/n_a = 1/(n_mK) + p/n_m |
| BET equation | x/[n_a(1−x)] = 1/(n_mC) + (C−1)x/(n_mC), x = p/p₀ |
| BET surface area | S_BET = n_m N_A σ_m |
| Freundlich | n_a = k p^{1/n} |
| Temkin | n_a = (RT/b) ln(1 + a p) |
| DR equation | ln n_a = ln n_0 − D[log(p₀/p)]² |
| Clausius–Clapeyron | (∂ln p/∂(1/T))_θ = −q_st/R |
| Kelvin equation | ln(p/p₀) = −2γV_m/(r_kRT) |
| Washburn | r = −2γcosθ/P (mercury intrusion) |
| Henry limit | n_a → K_H p as p → 0 |
| IAST | Π equal in mixture phases |
| Adsorption enthalpy | ΔH_ads ≈ RT ln K (sign conventions) |
| Sips/LF | n_a = n_m(Kp)^{1/n}/[1+(Kp)^{1/n}] |

## 17. Bibliography (canonical sources)

- Langmuir, I. (1918), J. Am. Chem. Soc. 40, 1361 — adsorption equation.
- Brunauer, S., Emmett, P. H. & Teller, E. (1938), J. Am. Chem. Soc. 60,
  309 — BET theory.
- Lowell, S., Shields, J. E., Thomas, M. A. & Thommes, M. (2012),
  Characterization of Porous Solids and Powders — standard text.
- Gregg, S. J. & Sing, K. S. W. (1982), Adsorption, Surface Area and
  Porosity — classic.
- IUPAC (2015), Pure Appl. Chem. 87, 1051 — adsorption isotherm
  classification (Thommes et al.).
- Rouquerol, J. et al., Adsorption by Powders and Porous Solids.
- Dubinin, M. M. (1975) — micropore theory reviews.
- Myers, A. L. & Prausnitz, J. M. (1965), AIChE J. 11, 121 — IAST.
