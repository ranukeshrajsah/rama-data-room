---
title: "D023 — Electroanalytical Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D023_electroanalytical.md
document_type: document
last_reviewed: 2026-11-24
---
# D023 — Electroanalytical Chemistry
- Domain ID: D023
- Department: V — Analytical and Measurement Chemistry
- Version: 0.2
- Created: 2026-11-24
- Revision: 0.2 — deepening pass: worked pH/ISE, potentiometric
  titration, Cottrell/Randles–Ševčík/coulometry/conductivity
  calculations, method-family comparison table (agent E)
- Authoring agent: E (specialist agent E, Department V)
- Status: draft
- Cross-references: D021, D022, D024, D025, D028, D035, D040, D073, D075

## 1. Definition and scope

Electroanalytical chemistry measures chemical information through
electrical quantities: electrode potential (potentiometry), current
(voltammetry, amperometry, coulometry), or conductivity
(conductometry). It exploits the fact that many chemical equilibria —
acid–base, redox, complexation, precipitation — can be converted into
an electrical signal via an electrode–electrolyte interface. The
treatise assumes the thermodynamics and kinetics of electrode
processes developed in D028 (electrochemistry and interfaces); this
file treats the *analytical* realization: electrodes, cells,
measurements, figures of merit, and applications.

The four classical families:

| Family | Measured quantity | Typical cell output |
|---|---|---|
| Potentiometry | potential E (V) at ~zero current | E = f(log aᵢ) |
| Voltammetry | current i (A) vs. applied E | i = f(E, scan) |
| Coulometry | total charge Q (C) | Q = nF·n(analyte) |
| Conductometry | conductivity κ (S/m) | κ = Σ λᵢ cᵢ |

## 2. Historical development

- **1800** — Volta's pile; first electrochemical cell.
- **1839** — Daniell cell; the Zn–Cu galvanic couple.
- **1889** — Nernst equation published (thermodynamic foundation).
- **1920s–30s** — glass pH electrode developed (Haber & Cremer 1909
  demonstrated the concept; glass membrane electrodes matured
  mid-century); Beckman commercialized pH meters.
- **1940s–50s** — polarography (Heyrovský, Nobel Prize 1959): dropping
  mercury electrode, diffusion current ∝ concentration.
- **1960s–70s** — hanging mercury drop electrode, rotating disk
  electrode, pulse voltammetry (differential, square wave);
  ion-selective electrodes proliferate.
- **1970s–present** — microelectrodes, ultramicroelectrodes, screen-
  printed electrodes, wearable/implantable sensors, SECM, spectro-
  electrochemistry.

## 3. Potentiometry

### 3.1 Principle

A potentiometric measurement determines the potential difference
across an electrochemical cell under conditions of negligible current
(~pA), so electrode reactions are not perturbed by measurement.
The cell comprises an **indicator electrode** (responds to the
analyte) and a **reference electrode** (fixed, reproducible potential).

Nernst equation for the indicator electrode (reduction convention):

E_ind = E° − (RT/nF)·ln(Q),  Q = a(Red)/a(Ox) for Ox + ne⁻ ⇌ Red.

At 298.15 K: E_ind = E° − (0.05916/n)·log₁₀(a_ox/a_red)  (V)

For an ion-selective electrode (ISE) responding to ion i:

E = K + (RT/zᵢF)·ln aᵢ  =  K + (0.05916/zᵢ)·log₁₀ aᵢ  (V at 298.15 K)

where K is a constant for the electrode assembly (standard potential +
reference offset), zᵢ the ion charge (signed), and aᵢ the ion activity
in mol/dm³ relative to 1 mol/dm³ standard state. This is the basis of
direct potentiometry.

### 3.2 Reference electrodes

A good reference electrode has stable, reproducible potential, low
temperature coefficient, and robust junction. Common types:

- **Saturated calomel electrode (SCE)**: Hg/Hg₂Cl₂ in saturated KCl;
  E ≈ +0.241 V vs. SHE at 25 °C (approximate; temperature- and
  filling-dependent — verify against the electrode's certificate).
- **Silver/silver chloride (Ag/AgCl)**: Ag in KCl solution;
  E ≈ +0.197 V vs. SHE in saturated KCl (approximate; varies with
  KCl concentration).
- **Standard hydrogen electrode (SHE)**: primary reference,
  E° = 0 by definition at all temperatures; impractical for routine
  use; potentials are reported vs. SHE or converted via tabulated
  offsets.

Liquid-junction potentials at the reference-electrode salt bridge
contribute residual error (~mV level) and must be controlled with
suitable bridge electrolytes (e.g., saturated KCl for general use;
avoid junctions where analyte ions can contaminate the bridge).

### 3.3 Ion-selective electrodes

ISEs are membrane electrodes whose potential is set by ion activity
at the membrane surface. Membrane types:

- **Glass** (pH, Na⁺): aluminosilicate glass with ion-exchange sites;
  the pH electrode responds to a(H⁺) with Nernstian slope 59.16 mV/pH
  at 25 °C (z=1).
- **Crystalline** (F⁻ LaF₃, Ag⁺/S²⁻ Ag₂S, halides): inorganic salt
  membranes.
- **Liquid/polymer** (K⁺ valinomycin, Ca²⁺, NO₃⁻, ClO₄⁻): ionophore
  dissolved in PVC/plasticizer membrane.
- **Solid-state with internal reference**: e.g., combination electrodes.

Key performance parameters:

- **Nernstian slope** S = 59.16/zᵢ mV per decade of activity at
  25 °C — a linearity/quality check.
- **Selectivity coefficient** Kᵢⱼᵖᵒᵗ (potentiometric selectivity
  coefficient): for primary ion i and interferent j,
  E = const + (0.05916/zᵢ)·log[aᵢ + Kᵢⱼᵖᵒᵗ·aⱼ^(zᵢ/zⱼ)]. Lower Kᵢⱼᵖᵒᵗ
  means better selectivity. The Nikolsky–Eisenman equation is the
  formal basis; values are determined by the matched-potential or
  separate-solution methods (IUPAC recommendations — see bibliography).
- **Detection limit**: where response departs from Nernstian, typically
  where interferent or membrane impurities dominate; ~µmol/dm³ to
  mmol/dm³ range depending on ion and membrane (method-dependent).
- **Response time**: seconds to minutes depending on membrane and
  stirring; specify equilibration criteria in methods.

pH measurement deserves special note: the glass electrode is a
primary method when calibrated against standard buffers traceable to
primary pH standards (Harned cell measurements); practical pH meters
use two-point bracketing calibration (typically pH 4.00 and 10.00 or
7.00/10.00 buffers at the measurement temperature). Activity, not
concentration, is measured — conversion to concentration requires
activity-coefficient models (D021 §5).

### Worked example — two-point pH calibration

A glass pH electrode (combination with Ag/AgCl reference) at 25 °C is
calibrated in two NIST-traceable buffers: E_cell = +205.3 mV in
pH 4.00 buffer and +28.1 mV in pH 7.00 buffer (E decreases as pH
rises, since E = K − 0.05916·pH for z = 1).

Measured slope: (205.3 − 28.1)/(7.00 − 4.00) = 177.2/3 =
**59.07 mV/pH** — within ~0.15 % of the theoretical 59.16 mV/pH,
acceptance criterion for a Nernstian electrode.

An unknown sample reads E = +95.4 mV; interpolating between the
buffers:

pH = 4.00 + (205.3 − 95.4)/59.07 = 4.00 + 1.86 = **pH 5.86**.

Two practical points: (i) the theoretical slope scales with absolute
temperature (59.16 mV at 25 °C → ~58.17 mV at 20 °C), so buffers and
electrode must be at the stated temperature; (ii) the result is an
*activity* — pH = −log a(H⁺) — and converting to hydrogen-ion
concentration requires the activity coefficient (D021 §5).

### Worked example — ISE selectivity (Nikolsky–Eisenman)

For a fluoride ISE (monovalent primary ion F⁻, z = 1) in water at
25 °C, suppose the interferent is OH⁻ (also z = 1) with selectivity
coefficient K_F,OH = 0.1 (order-of-magnitude illustrative value —
check the electrode datasheet/IUPAC tables; real LaF₃ electrodes show
strong OH⁻ interference above pH ~8).

E = K + 0.05916·log(a_F + K_F,OH·a_OH)

At pH 7: a_OH ≈ 10⁻⁷, interferent term = 0.1×10⁻⁷ = 10⁻⁸. For
a_F = 10⁻⁵ mol/dm³ (10 µmol/dm³ F⁻), the interferent contributes
0.1 % — negligible. At pH 10: a_OH ≈ 10⁻⁴, term = 10⁻⁵, equal to the
analyte — the electrode reads twice the true fluoride activity
(a +0.30 log-unit error). This is why fluoride ISE measurements
specify and control pH (typically total ionic strength adjustment
buffer, TISAB, which also fixes ionic strength).

### 3.4 Potentiometric titrations

During an acid–base, complexometric, precipitation, or redox titration,
the indicator electrode tracks the analyte activity while a reference
electrode completes the cell. Plotting E vs. titrant volume gives a
sigmoidal (or asymmetric) curve with a steep inflection near the
equivalence point. Endpoint location methods: first/second derivative
(dE/dV = 0 or its extremum), Gran plots, and fixed-potential
titration to a preset endpoint potential. Potentiometric endpoints
eliminate indicator error and are required where no suitable indicator
exists (weak–weak titrations, turbid suspensions, coloured solutions).

**Worked example — strong acid–strong base curve.** 25.00 cm³ of
0.1000 mol/dm³ HCl titrated with 0.1000 mol/dm³ NaOH using a glass
pH electrode vs. Ag/AgCl. Before the endpoint the excess strong acid
governs pH; after it, excess OH⁻ does:

| V(NaOH)/cm³ | excess | pH |
|---|---|---|
| 24.90 | H⁺ 2.00×10⁻⁴ mol/dm³ | 3.70 |
| 24.99 | H⁺ 2.00×10⁻⁵ mol/dm³ | 4.70 |
| 25.00 | equivalence | 7.00 |
| 25.01 | OH⁻ 2.00×10⁻⁵ mol/dm³ | 9.30 |
| 25.10 | OH⁻ 2.00×10⁻⁴ mol/dm³ | 10.30 |

The potential jumps ~270 mV (≈4.6 pH units × 59.16 mV/pH) within
±0.04 % of the equivalence volume. The first-derivative maximum
(dE/dV = 0 at the inflection) or the second-derivative zero crossing
locates V_eq; a Gran plot of V vs. 10^(±E·n/0.05916) linearizes the
same data and is preferred for noisy curves. Potentiometric titration
is the reference endpoint for weak–weak pairs where no indicator
exists.

### 3.5 Direct potentiometry applications

Blood pH and blood gases, urine pH, soil pH, fluoride in water,
water hardness via Ca²⁺ ISE, nitrate in soil, ammonium via NH₄⁺ ISE,
and selective monitoring of toxic ions (CN⁻, S²⁻ with appropriate
safety controls). Combination ISEs (pH + reference in one body) are
the everyday form.

## 4. Voltammetry

### 4.1 Principle

Voltammetry measures current produced by electrochemical reaction at
an electrode whose potential is controlled (potentiostat) relative to
a reference. The analyte diffuses to the electrode, reacts, and the
resulting current is recorded as a function of applied potential.

Three-electrode configuration: **working electrode** (where the
reaction occurs), **counter electrode** (completes the circuit,
usually Pt or graphite — large surface area to keep its polarization
small), and **reference electrode** (potential sensing only, ~no
current). Two-electrode cells (e.g., some ISE setups, simple
electrolysis) exist but lack the reference stability of three-
electrode potentiostatic control.

Two practical electrochemical errors deserve emphasis. **IR drop**:
current flowing through the solution resistance between working and
reference electrodes adds an ohmic error i·R_u to the applied
potential; at microelectrodes currents are nA–µA so the error is
negligible, but at macroelectrodes with mA currents and ~100 Ω
uncompensated resistance the error reaches tens of mV and distorts
peak positions and shapes — remedies are Luggin-capillary placement,
post-run iR compensation, and lower currents. **Kinetic vs.
thermodynamic control**: the Nernst equation assumes reversible
(equilibrated) electron transfer; when electron-transfer kinetics are
slow (Butler–Volmer kinetics, see D028), peak potentials shift and
ΔE_p exceeds the reversible value — diagnostic of quasi-reversibility
rather than a failure of the Nernst equation itself.

Current components: **faradaic** (electron transfer at the electrode —
the analytical signal) and **non-faradaic/capacitive** (charging of
the double layer, ∝ scan rate and electrode area). Capacitive current
is subtracted or minimized by pulse techniques.

### 4.2 Diffusion and the diffusion current

For a planar electrode in quiescent solution, the diffusion-limited
current follows the Cottrell equation for chronoamperometry:

i(t) = n·F·A·c·√(D/πt)  (A)

i in amperes, n electrons transferred, F = 96485.33212 C/mol,
A electrode area (cm²), c bulk concentration (mol/cm³ or consistent
units), D diffusion coefficient (cm²/s), t time (s). The current
decays as t^(−1/2) — classic diffusion behaviour.

The **diffusion layer** δ grows as δ ≈ √(πDt) under semi-infinite
diffusion; stirring or forced convection (rotating disk, flow cells)
thins δ and increases current. The **Levich equation** for a rotating
disk electrode (RDE):

i_L = 0.620·n·F·A·D^(2/3)·ω^(1/2)·ν^(−1/6)·c

with ω rotation rate (rad/s), ν kinematic viscosity (cm²/s), c in
mol/cm³, giving i_L in A (verify prefactor/units against primary
source before reuse — commonly cited form; units must be consistent).

**Worked example — Cottrell decay.** Chronoamperometry at a planar
electrode: n = 1, A = 0.0314 cm² (2 mm diameter disk), c = 1.0×10⁻⁶
mol/cm³ (= 1.0 mmol/dm³), D = 7.0×10⁻⁶ cm²/s (typical small-molecule
value in water; verify per analyte). At t = 5.0 s:

i = n·F·A·c·√(D/πt) = 96485 × 0.0314 × 1.0×10⁻⁶ ×
√(7.0×10⁻⁶/(π·5.0))

√(4.456×10⁻⁷) = 6.675×10⁻⁴ cm/s^½·(units consistent);
i = 96485 × 0.0314 × 1.0×10⁻⁶ × 6.675×10⁻⁴ ≈ **2.0×10⁻⁶ A = 2.0 µA**.

The current falls as t^(−1/2): at t = 20 s it is half the t = 5 s
value. Deviations upward indicate convection (stirring, vibration);
deviations downward indicate electrode fouling or adsorption. Because
i ∝ c, chronoamperometry is a simple concentration probe; the
absolute current depends on A, D, and the diffusion geometry, so
calibration is required unless D and geometry are independently
known.

### 4.3 Electrode geometries

- **Planar macroelectrodes** (mm-scale Pt, GC, Au): area ~mm²–cm²;
  currents µA–mA.
- **Microelectrodes** (µm–nm radius): hemispherical diffusion gives
  steady-state current i = 4nFDcr for a microdisk (c in mol/cm³,
  r in cm, D in cm²/s → i in A); small currents reduce IR drop and
  capacitive fraction; used for in vivo, single-entity, and SECM.
  **Worked example**: r = 25 µm = 2.5×10⁻³ cm, n = 1, D = 6.0×10⁻⁶
  cm²/s, c = 1.0×10⁻⁶ mol/cm³ gives
  i = 4 × 96485 × 6.0×10⁻⁶ × 1.0×10⁻⁶ × 2.5×10⁻³ ≈ **5.8 nA**,
  time-independent once the microsecond-scale transient dies out —
  the steady-state that makes microelectrodes immune to convection
  and to the t^(−1/2) decay of planar electrodes.
- **Mercury electrodes**: dropping mercury electrode (DME) renews
  surface continuously (clean surface, high overpotential for H₂);
  static mercury drop electrode (SMDE); hanging mercury drop
  electrode (HMDE); mercury film electrode. Historical polarography
  and stripping voltammetry rely on them; modern alternatives are
  glassy carbon, screen-printed, and boron-doped diamond.
- **Screen-printed electrodes (SPE)**: disposable, mass-produced
  three-electrode strips for field/point-of-care sensing.
- **Rotating disk/ring**: controlled convection for steady-state
  currents and collection efficiency (RRDE) for mechanistic studies.

### 4.4 Voltammetric techniques

- **Linear sweep voltammetry (LSV)**: E ramped linearly; current
  rises near the formal potential E°′ and plateaus at diffusion-
  limited i_d.
- **Cyclic voltammetry (CV)**: triangular E scan; gives peak currents
  i_p (anodic and cathodic) whose separation ΔE_p diagnoses reversibility.
  For a reversible couple at 25 °C: ΔE_p ≈ 59/n mV (ideal, 1:1
  surface-confined-free case; ~57–63 mV commonly observed). The
  Randles–Ševčík equation gives the peak current for a reversible
  solution-phase couple:

  i_p = 0.4463·n·F·A·c·√(n·F·D·v/(R·T))

  i.e., i_p ∝ √v (v = scan rate in V/s); n electrons, F = 96485.33
  C/mol, A cm², c mol/cm³, D cm²/s, R = 8.314 J/mol/K, T in K → i_p
  in A. Reversible peak separation ~59/n mV; irreversible couples show
  larger ΔE_p and scan-rate-dependent shifts.

**Worked example.** Reversible one-electron couple at 25 °C:
A = 0.0707 cm² (3 mm disk), c = 1.0×10⁻⁶ mol/cm³,
D = 6.0×10⁻⁶ cm²/s, v = 0.10 V/s:

i_p = 0.4463 × 96485 × 0.0707 × 1.0×10⁻⁶ ×
√(96485 × 6.0×10⁻⁶ × 0.10 / (8.314 × 298.15))

The square-root factor evaluates to √(2.336×10⁻⁵) = 4.834×10⁻³, giving
i_p ≈ **14.7 µA**. Because i_p ∝ √v, quadrupling the scan rate to
0.40 V/s doubles i_p to ~29 µA — but also doubles capacitive current
(∝ v) and peak separation diagnostics degrade for quasi-reversible
systems; 0.05–0.2 V/s is the usual analytical compromise. The common
compact form i_p(µA) ≈ 2.69×10⁵·n^(3/2)·A·D^(1/2)·c·v^(1/2) (c in
mol/cm³, 25 °C) reproduces the same number — verify the prefactor
against a primary source before reuse.

- **Differential pulse voltammetry (DPV)**: pulse amplitude applied on
  a staircase; sampled difference current suppresses capacitive
  background → ~10× better sensitivity than LSV; peak-shaped response
  vs. E; analytical workhorse for trace metal ions.
- **Square-wave voltammetry (SWV)**: symmetrical square wave; even
  faster and more sensitive than DPV; large signal, low noise.
- **Normal pulse voltammetry (NPV)**: step + sampling; measures
  diffusion current at each step.
- **Chronoamperometry / chronocoulometry**: current/charge vs. time at
  fixed E; Cottrell decay for chronoamperometry; Anson equation for
  chronocoulometry (Q vs. √t linear, slope ∝ n^(3/2)AD^(1/2)c).
- **Stripping voltammetry**: preconcentrate analyte onto the electrode
  (deposition at reducing potential for metals, or adsorptive
  accumulation), then strip off with a scan; detection limits down to
  ng/dm³ for metals (Cd, Pb, Cu, Zn, Hg) — widely used in water
  analysis.
- **Amperometric detection**: constant-potential current measurement;
  the universal HPLC/CE detector (see D024).

**Worked example — anodic stripping voltammetry (ASV) for Pb.** A
mercury-film or bismuth-film electrode is held at −1.0 V vs. Ag/AgCl
for t_dep = 120 s: Pb²⁺ + 2e⁻ → Pb(Hg) plates onto the electrode — a
preconcentration factor of roughly t_dep/t_scan ≈ 100–1000× over a
direct measurement. The potential is then scanned anodically; Pb
strips as a sharp peak whose area is proportional to the deposited
amount. Because the analyte accumulates for two minutes while noise
averages as √t, ASV reaches ng/dm³–µg/dm³ Pb, Cd, Cu, Zn, and Hg in
water — the standard low-cost screening tool for heavy metals. Two
caveats: oxygen must be removed (N₂ purge) because it is reduced in
the same window, and organic surfactants adsorb on mercury and
suppress stripping — matrix matching or standard additions are
required for dirty samples.

**Worked example — amperometric HPLC detection.** A thin-layer
electrochemical flow cell (channel ~50 µm deep) at fixed potential
gives current i = n·F·D·A·c/δ for a fully developed concentration
profile, where δ is the diffusion-layer thickness (~ tens of µm at
analytical flow rates). For catecholamine n = 2, D ≈ 6×10⁻⁶ cm²/s,
A ≈ 0.03 cm², c = 1 µmol/dm³ = 1×10⁻⁹ mol/cm³, δ ≈ 3×10⁻³ cm:
i ≈ 2 × 96485 × 6×10⁻⁶ × 0.03 × 1×10⁻⁹/3×10⁻³ ≈ 1.2×10⁻⁸ A ≈
**12 nA** — easily measured, and because only electroactive species
respond, the detector is far more selective than UV for catecholamines,
ascorbate, and many drug metabolites. The thin-layer geometry is what
makes the diffusion profile develop fully within the cell; larger
cells approach amperometric (flowing) rather than thin-layer
behaviour and give lower, flow-rate-dependent sensitivity.

**CV diagnosis worked example.** A ferricyanide/ferrocyanide couple
in 0.1 mol/dm³ KCl at 25 °C, scanned at 0.10 V/s over ±0.4 V vs.
Ag/AgCl: the cathodic peak at ~+0.14 V and anodic peak at ~+0.20 V
give ΔE_p ≈ 60 mV ≈ 59/n mV for n = 1 → reversible, and i_pa/i_pc ≈
1 confirms equal diffusion coefficients of the two forms. The same
experiment in 90 % acetonitrile/water shows ΔE_p ≈ 110 mV and
ΔE_p growing with scan rate → quasi-reversible: slow solvent
reorganization and lower D shift the peaks apart. CV thus reports
both concentration (via Randles–Ševčík i_p) and mechanism (via ΔE_p
and peak shapes) in one experiment — no other voltammetric mode gives
both so cheaply.

### 4.5 Figures of merit (voltammetry)

Sensitivity (peak current per concentration, A·dm³/mol or nA/µM),
LOD from 3σ blank criterion, linear range, selectivity from peak
potential separation ΔE_p (a separation of ~120–200 mV between two
peaks often permits baseline resolution — practical rule, verify per
system), and reproducibility of electrode preparation (especially for
SPEs and modified electrodes).

## 5. Coulometry

### 5.1 Principle

Coulometry measures total charge Q consumed (or produced) by a
quantitative electrochemical reaction, then applies Faraday's laws:

Q = n·F·N  →  m = M·Q/(n·F)

where m is mass (g), M molar mass (g/mol), N moles reacted, Q charge
(C), n electrons per molecule, F = 96485.33212 C/mol. A current of
1 mA for 1 s = 1 mC; for n=1, M=18 g/mol (water), 1 mC corresponds
to ~1.87×10⁻⁷ g — showing the extreme sensitivity of coulometric
methods.

### 5.2 Controlled-potential coulometry

Electrolyze at a fixed potential where the analyte is quantitatively
converted; measure ∫i dt. Requires >99.9% completion: potential must
lie beyond the mass-transport-limited region; residual current and
side reactions (solvent electrolysis) must be corrected with blanks.
Classical application: assay of organic compounds by electrolytic
oxidation/reduction, and Karl Fischer water determination (iodine
generated coulometrically — see D021 §6.3).

### 5.3 Controlled-current coulometry

Pass a known constant current until the endpoint signal (bipotentiometric
two-electrode or potentiometric three-electrode indicator) signals
completion. Efficiency must be 100%; used for reagent generation
(electrogenerated titrants: Br₂, Ce⁴⁺, Mn³⁺, Ag⁺) — coulometric
titrimetry combines electrochemical generation with classical
titrimetric endpoints.

**Worked example.** Electrogravimetric/coulometric deposition of Pb
from Pb(NO₃)₂ solution: Pb²⁺ + 2e⁻ → Pb, n = 2, M = 207.2 g/mol.
Integrating the current gives Q = 482.4 C.

m(Pb) = M·Q/(n·F) = 207.2 × 482.4 / (2 × 96485.33)
= 99,957 / 192,971 ≈ **0.518 g**.

Equivalently, 1 mA for 100 s delivers 0.100 C → m = 1.07×10⁻⁴ g =
107 µg of Pb — illustrating coulometry's absolute, calibration-free
sensitivity. The accuracy limit is current efficiency: any side
reaction (H₂ evolution, co-deposition) or incomplete electrolysis
biases the result, which is why completion is verified by a post-
electrolysis current-decay test or a second titration.

### 5.4 Electrogravimetry

Electrodeposit a metal (Cu, Ni, Co, Zn, Ag) onto a pre-weighed platinum
electrode at controlled potential; weigh the deposit. A classical
absolute method still used as a reference for assay; requires
deposit purity (no co-deposition) and quantitative current efficiency.

## 6. Conductometry

Measures solution conductivity κ (S/m = A/m), related to ionic
composition by:

κ = Σ λᵢ·cᵢ   (λᵢ molar ionic conductivity, S·m²/mol; cᵢ mol/m³)

or in common lab units κ in µS/cm, with Λ_m = κ/c in S·cm²/mol.

Applications:

- **Conductometric titrations**: endpoint by break/maximum in
  κ vs. titrant volume. For acid–base: strong acid + strong base gives
  a V-shaped minimum near the equivalence point (κ decreases as H⁺/OH⁻
  (very high λ) are replaced by slower Na⁺/Cl⁻, then rises). Dilute
  solutions give sharp minima; concentrated solutions give flatter
  curves.
- **Total dissolved solids (TDS)**: κ converted to TDS by an empirical
  factor (mg/L per µS/cm — factor varies with ionic composition,
  ~0.5–0.9; verify for the water type).
- **Water purity**: ultrapure water κ < 0.055 µS/cm (18.2 MΩ·cm) —
  the resistivity ρ = 1/κ is commonly quoted (18.2 MΩ·cm ≈ 0.055 µS/cm
  at 25 °C — note the reciprocal relationship).
- **Kinetic/endpoint detection in CE and IC**: suppressed-conductivity
detection in ion chromatography (D024).

**Worked example.** Conductivity of 0.0100 mol/dm³ KCl at 25 °C:
molar ionic conductivities λ_K ≈ 73.5 and λ_Cl ≈ 76.3 S·cm²/mol
(verify against standard tables); Λ_m = Σλᵢ ≈ 149.8 S·cm²/mol, so

κ = Λ_m·c = 149.8 × 0.0100 = **1.50 mS/cm** (= 1500 µS/cm).

The same concentration of NaCl (Λ_m ≈ 126.4 S·cm²/mol) gives only
1.26 mS/cm — conductivity responds to ionic *mobility*, not just
amount, which is why the µS/cm→mg/L TDS conversion needs a
composition-dependent factor (typically ~0.5–0.9, unverified range;
determine empirically for the water type). A conductometric titration
of 25.00 cm³ 0.1000 mol/dm³ HCl with 0.1000 mol/dm³ NaOH shows a V-
shaped minimum: H⁺ (λ ≈ 349.6 S·cm²/mol) and OH⁻ (λ ≈ 199 S·cm²/mol)
have exceptionally high mobilities, so κ falls steeply as they are
replaced by Na⁺ (50.1) and Cl⁻ (76.3); the minimum sits near but not
exactly at the stoichiometric point — a small systematic offset
recognized in conductometric endpoint theory.

## 7. Electrochemical sensors (applied potentiometry/amperometry)

- **pH and blood-gas analyzers**: clinical pH, pCO₂, pO₂ via
  Severinghaus and Clark electrodes (see D035).
- **Clark oxygen electrode**: O₂ reduced at cathode; current ∝ pO₂;
  membrane-covered, temperature-compensated.
- **Glucose biosensors**: glucose oxidase immobilized on electrode;
  H₂O₂ detected amperometrically or mediated electron transfer;
  the largest-volume electrochemical sensor market (see D035).
- **Ion-selective field-effect transistors (ISFET)**: pH and ion
  sensing in microfabricated form; integrated into lab-on-chip.
- **Stripping-based sensors**: anodic stripping voltammetry (ASV)
  for heavy metals in water; mercury-free bismuth-film electrodes.

## 8. Figures of merit (electroanalytical)

- **Selectivity**: ΔE_p between analyte and interferent; ISE selectivity
  coefficients Kᵢⱼᵖᵒᵗ.
- **Sensitivity**: Nernstian slope (mV/decade for potentiometry;
  nA/µM for voltammetry/amperometry).
- **LOD**: 3σ criterion on blank or lowest calibration standard;
  stripping voltammetry and DPV/SWV achieve ng/dm³–µg/dm³ ranges
  (method- and matrix-dependent).
- **Precision**: electrode-to-electrode and day-to-day RSD; SPEs and
  ISEs show larger variability than bench potentiostats.
- **Stability**: drift in E or i over hours; temperature coefficients.

### 8.1 Comparison of the four families

| Family | Cell output | Sensitivity form | Selectivity basis | Typical LOD* | Principal strengths | Principal weaknesses |
|---|---|---|---|---|---|---|
| Potentiometry / ISE | E vs. reference (V) | 59.16/z mV per decade | ISE selectivity coefficients; ΔE in titrations | ~µmol/dm³–mmol/dm³ | reagent-free, fast, field-deployable | measures activity not concentration; junction potentials; drift |
| Voltammetry | i vs. applied E (A) | nA/µM–µA/mM | peak-potential separation ~59/n mV; stripping preconcentration | ng/dm³–µg/dm³ | trace metals, mechanistic information | electrode fouling, IR drop, preparation variability |
| Coulometry | Q = ∫i dt (C) | absolute via Faraday's laws | controlled potential window | absolute method — no calibration curve | highest intrinsic accuracy | slow exhaustive electrolysis; side-reaction correction needed |
| Conductometry | κ (S/m) | µS/cm resolution | none — responds to all ions | ~µmol/dm³ ionic strength | robust, cheap, universal | no speciation; strong temperature dependence |

*Order-of-magnitude ranges, matrix- and electrode-dependent — not
specifications. The families complement each other: potentiometry
gives thermodynamic (activity) information with minimal perturbation,
voltammetry adds kinetic and speciation resolution at trace levels,
coulometry provides absolute assay, and conductometry offers a cheap
universal endpoint/monitoring signal.

## 9. Applications

- **Water analysis**: pH, conductivity, ISEs for F⁻/NO₃⁻/NH₄⁺/Ca²⁺,
  ASV/DPV for Pb/Cd/Cu/Zn/Hg, DO via Clark electrode.
- **Clinical**: blood pH/gases, glucose, electrolytes by ISE.
- **Pharmaceutical**: Karl Fischer water, assay by coulometry,
  electrochemical detection in HPLC.
- **Corrosion and batteries**: see D075, D040, D073 — potentiostat is
  the fundamental tool.
- **Neuroscience/neurochemistry**: fast-scan cyclic voltammetry for
  dopamine, serotonin in vivo; carbon-fiber microelectrodes.
- **Environmental**: nitrate ISEs in soil, cyanide ISEs (with strict
  safety controls), phenols by amperometric detection.

## 10. Safety

Mercury is toxic: mercury electrodes must be handled with spill
protocols, and mercury-containing waste is regulated — prefer
mercury-free alternatives where validated. Potentiostats use
electrical potentials that are generally safe but electrodes in
flammable solvent vapour (e.g., acetonitrile electrolysis) are a
fire/explosion hazard; refer to D093 and institutional electrical
safety rules. Perchlorate and other supporting electrolytes can be
shock-sensitive when concentrated; use dilute solutions. No operational
detail for hazardous configurations is provided.

## 11. Frontier research

- **Single-entity electrochemistry**: single nanoparticle collision
  detection at micro/nanoelectrodes.
- **In vivo and wearable electrochemistry**: flexible electrodes for
  continuous glucose/lactate monitoring; brain implants (see D050).
- **Spectroelectrochemistry**: simultaneous optical + electrochemical
  measurement (UV-Vis-SEC, SERS-SEC) to follow reaction intermediates.
- **3D-printed and nanostructured electrodes**: graphene, MXene,
  molecularly imprinted sensors.
- **Self-powered and wireless sensors**: enzymatic biofuel cells,
  NFC-readout patches.

## 12. Cross-disciplinary connections

- D028: electrode kinetics, mass transport, double-layer theory —
  the physical foundation.
- D021: potentiometric and coulometric titrations; error theory.
- D024: amperometric and conductivity detectors in separations.
- D025: calibration and uncertainty for electrochemical methods.
- D035: clinical sensors; D075: corrosion; D040/D073: batteries and
  fuel cells (the same potentiostat/galvanostat tools).

## 13. Key equations summary

| Equation | Form | Units | Notes |
|---|---|---|---|
| Nernst (298.15 K) | E = E° − (0.05916/n) log₁₀ Q | V | Q dimensionless |
| ISE response | E = K + (0.05916/zᵢ) log₁₀ aᵢ | V | aᵢ relative to 1 mol/dm³ |
| Nikolsky–Eisenman | E = const + S log[aᵢ + Kᵢⱼᵖᵒᵗ aⱼ^(zᵢ/zⱼ)] | V | mixed-ion response |
| Cottrell | i = nF A c √(D/πt) | A | chronoamperometry, planar |
| Randles–Ševčík | i_p = 0.4463 nF A c √(nFDv/RT) | A | reversible CV, 25 °C |
| Levich (RDE) | i_L = 0.620 nF A D^(2/3) ω^(1/2) ν^(−1/6) c | A | verify units vs. primary source |
| Faraday (coulometry) | m = M·Q/(nF) | g | Q in C, F = 96485.33212 C/mol |
| Conductivity | κ = Σ λᵢ cᵢ | S/m | λᵢ S·m²/mol, cᵢ mol/m³ |
| Microdisk steady-state | i = 4 nF D c r | A | hemispherical diffusion |

## 14. Glossary

- **Reference electrode**: fixed-potential half-cell completing the
  measurement cell.
- **Indicator electrode**: potential/current-responsive electrode.
- **Working electrode**: electrode where the analytical reaction
  occurs in voltammetry.
- **Diffusion layer**: solution region near the electrode depleted
  by reaction.
- **Formal potential** E°′: apparent standard potential at given
  conditions (includes activity coefficients).
- **Nernstian slope**: mV per decade; 59.16/zᵢ at 25 °C.
- **Selectivity coefficient** Kᵢⱼᵖᵒᵗ: relative response of ISE to
  interferent j vs. primary ion i.
- **Stripping voltammetry**: preconcentration + anodic/cathodic scan.
- **Reversibility diagnostic**: in CV, ΔE_p ≈ 59/n mV → reversible;
  60–200 mV → quasi-reversible; >200 mV or scan-rate-dependent →
  irreversible (with coupled chemistry).
- **Supporting electrolyte**: inert salt (e.g., KNO₃, KCl ~0.1 mol/dm³)
  added to carry current without reacting.
- **IR drop**: potential error from solution resistance between
  working and reference electrodes.

## 15. Bibliography (core sources; verify editions before citing)

- Bard, A. J.; Faulkner, L. R. *Electrochemical Methods:
  Fundamentals and Applications*, 2nd ed., Wiley, 2001.
- Wang, J. *Analytical Electrochemistry*, 3rd ed., Wiley-VCH, 2006.
- Bond, A. M.; Modern Polarography (series); see also
  *Electroanalysis* journal for current methods.
- IUPAC recommendations on ion-selective electrodes
  (Pungor & Tóth; Umezawa et al., *Pure Appl. Chem.* — verify exact
  citations before use).
- Metrohm, Thermo Fisher, PalmSens application notes — commercial
  method documentation (vendor sources; verify).
- ASTM/ISO standards for water conductivity and pH measurement —
  cite specific standard numbers in regulated work.
