---
title: "D024 — Separation Science and Chromatography"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D024_separation_chromatography.md
document_type: document
last_reviewed: 2026-11-24
---
# D024 — Separation Science and Chromatography
- Domain ID: D024
- Department: V — Analytical and Measurement Chemistry
- Version: 0.2
- Created: 2026-11-24
- Revision: 0.2 — deepening pass: worked van Deemter/resolution/plate-
  count/CE examples, mode comparison table, gradient notes (agent E)
- Authoring agent: E (specialist agent E, Department V)
- Status: draft
- Cross-references: D021, D022, D023, D025, D028, D086, D097, D099

## 1. Definition and scope

Separation science is the branch of analytical chemistry that resolves
mixtures into their components — or at least enriches a target —
before detection. Chromatography and electrophoresis are its two
principal families. Chromatography separates analytes by differential
migration between a stationary phase and a mobile phase driven by a
thermodynamic distribution equilibrium plus, in some modes, kinetic
retardation. Electrophoresis separates by differential migration
under an electric field through a medium.

This treatise covers the theory both families share (retention,
efficiency, resolution, plate theory, van Deemter-type equations), the
main chromatographic modes, electrophoresis, detection, and
applications. Instrument details belong to D022/D086; validation and
quantitation rules to D025.

## 2. Historical development

- **1903–1906** — Tswett: column chromatography of plant pigments on
  CaCO₃ (adsorption chromatography), the founding observation.
- **1941** — Martin & Synge: partition chromatography theory and the
  plate concept; Nobel Prize 1952.
- **1952** — James & Martin: gas chromatography (GC); Golay's open-
  tubular (capillary) columns ~1957–58 revolutionized efficiency.
- **1960s–70s** — HPLC with high-pressure pumps and small-particle
  columns (Kirkland, Horvath); reversed-phase C18 becomes dominant.
- **1970s–80s** — ion chromatography (Small ion-exchange resins),
  SEC/GPC for polymers, SFC, CE (Hjertén, Mikkers 1960s–70s;
  Jorgenson & Lukacs capillary electrophoresis 1981).
- **1990s–2000s** — UHPLC sub-2-µm particles, monolithic columns,
  multidimensional LC (LC×LC), comprehensive 2D GC (GC×GC), CE–MS.
- **2010s–present** — ion mobility–MS hyphenation, thin-layer/
  paper-based chromatography for point-of-care, supercritical fluid
  chromatography resurgence, and microfluidic separations — see
  D097/D099.

## 3. Chromatographic fundamentals

### 3.1 The separation process

An analyte partitions between the stationary phase (sorbent in a
column or on a plate) and the mobile phase (gas, liquid, or
supercritical fluid). At equilibrium, the thermodynamic distribution
constant (dimensionless activity ratio):

K_D = a_stationary / a_mobile = c_s/c_m   (for a single retained form)

In practice the **distribution ratio** D = c_s(total)/c_m(total) is
used because the analyte may exist in multiple forms in each phase
(protonation states, ion pairs, complexes) — all forms in each phase
count toward the phase concentration. D governs retention; K_D is
what theory models.

Separation modes by interaction type:

- **Partition**: liquid stationary phase (or chemically bonded phase)
  vs. mobile phase; polarity differences drive retention. Normal-phase
  (polar stationary, nonpolar mobile) vs. reversed-phase (nonpolar
  stationary e.g. C18, polar mobile — water/acetonitrile or
  water/methanol). Reversed-phase dominates modern LC.
- **Adsorption**: surface interactions (silica, alumina, graphitized
  carbon, porous polymers); dominant in GC on packed columns and
  planar chromatography.
- **Ion exchange**: electrostatic retention of ions on charged
  stationary phase; retention controlled by mobile-phase ionic
  strength and pH; anion/cation exchangers.
- **Size exclusion (SEC/GPC)**: separation by hydrodynamic volume;
  no adsorption — large molecules elute first; used for polymers and
  biomolecules; gives molecular-weight distributions.
- **Affinity**: biomolecular recognition (antibody–antigen,
  enzyme–substrate, His-tag–Ni-NTA); extremely selective.
- **Chiral**: enantiomeric separations on chiral stationary phases or
  chiral selectors in mobile phase; required for regulatory chiral
  purity (see D019, D033).
- **Hydrophilic interaction (HILIC)**: polar analytes retained on
  polar phase in high-organic mobile phase — complementary to RP.

### 3.2 Retention factor and selectivity

Retention time t_R (or retention volume V_R) is the time for an
analyte to traverse the column:

V_R = V_m + K·V_s   →   t_R = t_0(1 + k')

where V_m is the void (interstitial) volume, V_s the stationary-phase
accessible volume, k' = (t_R − t_0)/t_0 the **retention factor**
(dimensionless), and t_0 the time for an unretained marker (dead
time). k' = 0 means no retention; typical analytical range k' ≈
1–10. k' is controlled by mobile-phase composition (organic fraction,
pH, ionic strength, temperature) and is the primary method-development
lever.

**Selectivity factor** (relative retention) between peaks 2 and 1:

α = k'₂/k'₁ = t_R2/t_R1 (for t_R measured from same t_0; more precisely
α = (t_R2 − t_0)/(t_R1 − t_0))

α = 1 means co-elution; α > 1 is required for separation. Improving
α (changing chemistry) is far more effective than improving efficiency
(changing column length) — the standard method-development rule.

### 3.3 Plate theory

Chromatography is often modeled as N theoretical plates, each at local
equilibrium. For a Gaussian peak with retention time t_R and baseline
width w (or σ = w/4 for baseline width):

N = 16·(t_R/w)² = (t_R/σ)²  (dimensionless plate count)

For tailing/leading peaks use N = 5.54·(t_R/W_1/2)² where W_1/2 is the
peak width at half-height. Larger N = narrower peaks relative to
retention = better resolution. Van Deemter/HETP theory (§4) explains
how N depends on velocity and column geometry.

**Height equivalent to a theoretical plate** H = L/N (L column
length); smaller H = more efficient column. Reduced plate height
h = H/d_p (d_p particle diameter) is used to compare columns; well-
packed columns achieve h ≈ 2–3 (practical range ~2–5; highly optimized
UHPLC ~1.5–2). This is the **van Deemter/Knox** figure of merit.

### 3.4 Resolution

The fundamental figure of merit — the baseline separation of two
peaks — is the **resolution**:

R_s = (t_R2 − t_R1) / [½(w_1 + w_2)] = 2(t_R2 − t_R1)/(w_1 + w_2)

For approximately equal peak widths, R_s ≈ Δt_R/(4σ). Convention:
R_s ≥ 1.5 is generally accepted as baseline resolution for
guantitative work (corresponds to ~0.3% peak overlap); R_s = 1.0 gives
~2% overlap (approximate; depends on peak shape). Pharmacopoeial
methods typically require specific resolution values between critical
peak pairs — always use the method's stated criterion.

Resolution decomposes exactly into efficiency, selectivity, and
retention contributions:

R_s = (√N/4)·[(α − 1)/α]·[k'₂/(1 + k'₂)]

This is the most important equation in chromatography. Interpretation:

- √N/4: efficiency term — plate count of the column.
- (α−1)/α: selectivity term — chemistry; dominates when α ≈ 1.
- k'/(1+k'): retention term — peaks near t_0 (k'→0) and peaks too
  strongly retained (k'→∞) both lose resolution; optimum k' ≈ 2–5
  for many separations.

Practical corollary: when α ≈ 1.02–1.05 (difficult separation),
increasing N has diminishing returns and changing selectivity
(organic modifier, pH, temperature, different stationary phase) is
the only practical route.

**Worked example — resolution budget.** Two peaks with
baseline widths w₁ = w₂ = 0.20 min at t_R1 = 5.00 min, t_R2 = 5.30 min,
t_0 = 1.00 min:

R_s = 2(t_R2 − t_R1)/(w₁ + w₂) = 2(0.30)/(0.40) = **1.50** — just
baseline-resolved.

Decomposing: k′₁ = (5.00−1.00)/1.00 = 4.0; k′₂ = 4.3;
α = 4.3/4.0 = 1.075; retention term k′₂/(1+k′₂) = 0.811.
R_s = (√N/4)(0.075/1.075)(0.811) = 0.01415·√N →
√N = 1.50/0.01415 = 106 → **N ≈ 11,250** — matching the ~11,600
plates of the §4.1 example column (L ≈ 15 cm at H ≈ 13 µm).

Leverage check: improving α to 1.10 at unchanged N gives
R_s = (√11250/4)(0.0909)(0.811) = 1.98 — the same resolution with a
much shorter/faster column. Conversely, lengthening the column fourfold
(N ≈ 45,000) raises R_s only to ~3.0 — the classic demonstration that
selectivity, not plate count, wins difficult separations.

**Plate count from a chromatogram.** For a peak at t_R = 5.00 min with
width at half height W_½ = 0.18 min: N = 5.54·(t_R/W_½)² =
5.54·(27.8)² ≈ **4,280** — much poorer than the idealized example
above; H = L/N = 15 cm/4280 = 35 µm, h ≈ 7, indicating extra-column
band broadening, poor packing, or an overloaded/active column.

### 3.5 Retention models (qualitative)

For reversed-phase LC, the dominant model is the **solvophobic /
social-interaction** picture: retention is driven mainly by the free
energy of cavity formation and dispersion interactions; retention
factor correlates with hydrophobicity (log P/log D of the analyte).
Linear free-energy relationships (LFER) such as the Snyder solvent-
strength triangle (ε° values for solvents) guide mobile-phase
selection. For ion exchange, retention follows Donnan/electrostatic
theory and depends on counterion selectivity. For SEC, separation is
steric exclusion from pores; calibration with standards of known
molecular weight gives MWD. For adsorption (GC), retention follows
Raoult-like partitioning into the stationary phase with activity-
coefficient corrections (e.g., Rohrschneider/McReynolds phase
classification for GC columns).

### 3.6 Peak shape and band broadening

Outside the column, extra-column band broadening (tubing, injector,
detector flow cell, connections) adds variance σ²_total = σ²_column +
σ²_extra. For narrow-bore UHPLC columns the extra-column volume must
be minimized (low-dispersion tubing, small detector cells).

**Worked example.** Column peak σ_t = 3.0 s. A detector flow cell and
transfer line of total volume 10 µL at F = 0.40 mL/min (6.7 µL/s)
contribute an effective σ_extra ≈ 0.5 s of Gaussian dispersion:
σ²_total = 9.0 + 0.25 = 9.25 s² → σ_total = 3.04 s — a ~1.4 % wider
peak and ~3 % fewer effective plates. In capillary-scale or CE–MS
interfaces the same absolute volume can dominate; this is why
post-column volumes are specified in µL, not just detector cell path
length.

Peak asymmetry (tailing factor T = w_0.05/(2·f) where f is the front
half-width at 5 % height; T > ~1.5 indicates problems — secondary
retention, active sites, or overloaded column) is diagnosed by the
tailing factor and affects quantitative accuracy at high loading.

**Tailing worked example.** A peak with front half-width f = 0.10 min
and total 5 %-height width w_0.05 = 0.26 min gives T = 0.26/(2×0.10) =
1.3 — acceptable. T = 1.8 means the rear of the peak carries excess
area, typically from silanol activity on an unendcapped C18 phase or
metal chelation for basic analytes; the fix is a different phase
chemistry (endcapping, polar-embedded C18), a tailing suppressor
additive (verify compatibility), or a pH change that protonates the
analyte — not simply a longer column, which lengthens the absolute
tailing time.

## 4. The van Deemter equation and kinetic theory

### 4.1 van Deemter equation

The height equivalent to a theoretical plate H depends on linear
mobile-phase velocity u:

H = A + B/u + C·u

where (for packed columns):

- A — **eddy diffusion / multipath term**: different flow paths around
  particles; A ≈ 2λ·d_p (λ packing geometry factor ~0.5–1). Independent
  of u.
- B — **longitudinal (axial) diffusion**: molecular diffusion along
  the column axis; B = 2·γ·D_m (γ obstruction factor ~0.6–0.8;
  D_m molecular diffusion coefficient of the analyte in the mobile
  phase, cm²/s). B/u falls with velocity.
- C — **mass-transfer resistance**: finite time for analyte to
  equilibrate between phases; C = C_s + C_m, with C_s ≈ (d_f²/(some
  effective diffusivity))·k/(1+k)²-type expressions (stationary-phase
  mass transfer ∝ film thickness squared) and C_m ≈ d_p²·f(k)/(D_m·u?)
  — precise coefficients depend on column geometry; the scaling is
  C ∝ d_p²/D_m times a retention-factor-dependent function. See
  Knox, Guiochon, and Aris for exact forms (verify equations against
  primary sources before reuse).

The optimum velocity u_opt = √(B/C) minimizes H. For packed LC
columns u_opt is typically ~1–3 mm/s; for capillary GC the optimum
is much higher and the B and C terms differ (Golay equation for
open tubular columns: H = B/u + C·u with different B, C expressions —
see §7).

**Worked example — van Deemter curve for a 5 µm RP-LC column.**
Illustrative coefficients for a well-packed column with D_m =
1.0×10⁻⁵ cm²/s (small molecule in water/acetonitrile):
A ≈ 2λ·d_p with λ ≈ 1 → A = 1.0×10⁻³ cm (10 µm);
B = 2γ·D_m with γ ≈ 0.7 → B = 1.4×10⁻⁵ cm²/s;
C lumped mass-transfer term ≈ 1.5×10⁻³ s (exact value depends on the
Guiochon/Aris coefficient model — verify before reuse; the numbers
below are pedagogical, not a column specification).

u_opt = √(B/C) = √(1.4×10⁻⁵/1.5×10⁻³) = √(9.33×10⁻³) ≈
0.097 cm/s ≈ **0.97 mm/s** — typical of 5 µm packed LC. At the optimum
H_min = A + 2√(BC) = 1.0×10⁻³ + 2√(1.4×10⁻⁵ × 1.5×10⁻³) =
1.0×10⁻³ + 2×1.449×10⁻⁴ = 1.29×10⁻³ cm = **12.9 µm**, giving
h = H/d_p = 2.58 and, for a 15 cm column, N = L/H ≈ **11,600
plates**. Evaluating H(u) = A + B/u + C·u away from the optimum:

| u (mm/s) | B/u term (µm) | C·u term (µm) | H (µm) | h = H/d_p |
|---|---|---|---|---|
| 0.5 | 2.8 | 0.75 | 13.6 | 2.7 |
| 1.0 (≈ u_opt) | 1.4 | 1.5 | 12.9 | 2.6 |
| 3.0 | 0.47 | 4.5 | 15.0 | 3.0 |
| 10.0 | 0.14 | 15 | 25.1 | 5.0 |
| 30.0 | 0.05 | 45 | 55.1 | 11.0 |

The curve is flat near u_opt and rises steeply at high u — too slow
wastes time to longitudinal (B/u) diffusion, too fast starves
mass-transfer equilibration (C·u). For a 15 cm column at H_min,
N = L/H = 15/0.00129 ≈ **11,600 plates**. Halving d_p to 2.5 µm
roughly halves A and C → H_min ≈ 6–7 µm → ~2× plates per length — the
quantitative reason sub-2-µm UHPLC columns are short and fast.

### 4.2 Practical consequences

- Smaller particles reduce A and C (∝ d_p or d_p²) → higher N per
  length → shorter columns give same resolution → faster analysis.
  This drove the sub-2-µm UHPLC revolution.
- Higher temperature lowers mobile-phase viscosity η → higher
  diffusivity D_m ∝ T/η → shifts optimum to higher velocity and
  improves mass transfer; temperature is a major UHPLC method-
  development parameter.
- The van Deemter curve explains why there is an optimum flow rate:
  too slow → longitudinal diffusion broadens peaks; too fast →
  mass-transfer resistance broadens peaks.

### 4.3 Knox equation (reduced form)

The reduced van Deemter equation h = A·ν^(1/3) + B/ν + C·ν (with
reduced velocity ν = u·d_p/D_m and reduced plate height h = H/d_p)
generalizes comparison across columns; typical well-packed values
A ≈ 0.5–1, B ≈ 2, C ≈ 0.1–0.2 for LC (approximate ranges — verify
against Knox 2002 or Guiochon texts). This form separates geometry
from particle size.

**Worked check.** For the §4.1 column at u = 0.097 cm/s,
D_m = 1.0×10⁻⁵ cm²/s, d_p = 5×10⁻⁴ cm: reduced velocity
ν = u·d_p/D_m = 0.097×5×10⁻⁴/1.0×10⁻⁵ ≈ 4.8. With illustrative
coefficients A ≈ 0.8, B ≈ 2, C ≈ 0.12:
h = 0.8·ν^(1/3) + 2/ν + 0.12·ν = 0.8(1.69) + 0.42 + 0.58 ≈ 2.6 —
consistent with h ≈ 2.58 from the dimensional van Deemter form,
confirming that the two descriptions are the same physics. The
ν^(1/3) eddy term (Aris's coupling of eddy and transverse diffusion)
replaces the constant A of the original van Deemter equation.

## 5. Chromatography modes

### 5.1 Planar chromatography (TLC, HPTLC, PC)

Analyte migrates up a plate (silica, alumina, cellulose, RP-18) by
capillary action; mobile phase composition and plate chemistry set
retention. The **retardation factor**:

R_f = d_spot / d_solvent_front   (0 ≤ R_f ≤ 1, dimensionless)

R_f relates to the distribution constant through the phase ratio:
R_f = 1/(1 + K·V_s/V_m) — smaller R_f = stronger retention. R_f is
used for identity screening (co-chromatography with standards) and
method scouting for column chromatography. HPTLC (smaller particles,
densified layers) gives better resolution; forced-flow planar
chromatography (pressurized/rotational planar chromatography)
extends the technique. Paper chromatography is largely historical but
still used for sugars/amino acids in teaching.

**Worked example.** On a silica TLC plate a solvent front migrates
d = 8.0 cm while an analyte spot travels d_spot = 3.2 cm →
R_f = 3.2/8.0 = **0.40**. A co-spotted authentic standard at the same
R_f (±0.02–0.03) supports identity in a screening assay; changing the
mobile phase (e.g., ethyl acetate/hexane ratio) shifts R_f and is the
standard way to improve spot separation before committing to a
column method.

### 5.2 Gas chromatography (GC)

Mobile phase is an inert gas (He, H₂, N₂); analytes must be volatile
or derivatized. Two column types:

- **Packed columns** (~2–4 mm i.d., particles 100–300 µm): lower
  efficiency, higher capacity; mostly obsolete for capillary work.
- **Capillary (open tubular) columns** (~0.1–0.53 mm i.d., film
  0.1–5 µm stationary phase): high N; the standard for trace analysis.

Stationary phases classified by McReynolds constants; selectivity via
phase chemistry (5% phenyl / 95% dimethylpolysiloxane is the generic
"5-type" phase; more selective phases exist). For capillary columns
the Golay equation replaces van Deemter:

H = B/u + C·u,   B = 2·D_m,   C ≈ (k'/(6(1+k')²))·(r²/D_s + ...)·... 

(the exact Golay C coefficient involves film thickness squared and
phase diffusivities — verify form in primary source; the important
scaling is C ∝ r² or d_f², so thinner films give smaller H).

**Worked check (illustrative).** For a 0.25 mm i.d. capillary with
0.25 µm film and helium carrier, the analyte's gas-phase diffusion
coefficient D_m is ~0.1–0.5 cm²/s (orders of magnitude larger than
in liquids), so B = 2D_m ~ 0.2–1 cm²/s and the optimum velocity is
~20–100 cm/s — 10–50× higher than packed LC. The C term scales with
film thickness squared, so thin-film columns reach H_min of tens of
µm → N ~ 10⁴–10⁵ for a 30 m column. This combination — high optimum
velocity *and* high plate count — is why capillary GC resolved complex
volatilized mixtures decades before UHPLC matured; verify D_m values
against literature for the specific carrier gas and temperature.

Common GC detectors: FID (universal hydrocarbons, LOD ~pg/s C), TCD
(universal, less sensitive), ECD (halogenated, extremely sensitive),
NPD (N/P), and MS as the definitive detector (see D086). Headspace
and purge-and-trap sample introduction handle volatiles and VOCs.

### 5.3 High-performance liquid chromatography (HPLC/UPLC)

Mobile phase is pressurized liquid (up to ~1000+ bar for UHPLC);
pump delivers pulse-free gradient or isocratic flow; columns are
stainless-steel tubes packed with 1.5–5 µm particles or monoliths.
Modes: reversed-phase (RP, dominant), normal-phase, ion-exchange,
HILIC, SEC, affinity, chiral. Gradients (changing organic fraction
over time) are routine and improve peak capacity for complex
mixtures; the gradient steepness G (%B/min) is a key parameter.

**Peak capacity** N_c ≈ t_G·gradient slope-based estimate — the number
of peaks resolvable in a gradient separation; modern 2D-LC and
two-dimensional separations push this for proteomics (see D084).

Gradient theory in brief: under a gradient of organic modifier %B
changing at rate G = Δ%B per minute, retention is compressed for
weakly retained early peaks and stretched for strongly retained late
peaks, so a gradient delivers more usable peak capacity than an
isocratic run at comparable analysis time. Shallower gradients (small
G) give higher peak capacity but longer run times and broader late
peaks; steep gradients trade resolution for speed. Quantitative
gradient peak-capacity formulas exist in the Snyder/Dolan literature
(verify exact expressions in Snyder & Dolan, *High-Performance
Gradient Elution*, before quoting) — the practical rule is that
gradient steepness is a method-development parameter on the same
footing as k′ and α.

### 5.4 Supercritical fluid chromatography (SFC)

Mobile phase: supercritical CO₂ (T_c = 31.0 °C, p_c = 73.8 bar —
verify constants) with modifier (methanol, acetonitrile). Combines
GC-like low viscosity/high diffusivity with LC-like solvating power;
green-chemistry appeal; chiral and lipid separations are strong suits.
See D049 for green chemistry context.

### 5.5 Ion chromatography (IC)

Dedicated LC for inorganic ions and small organics: anion or cation
exchange columns with suppressed conductivity detection (electrolytic
suppression converts eluent ions to low-conductivity forms). Trace
anions (F⁻, Cl⁻, NO₃⁻, SO₄²⁻) and cations (Na⁺, K⁺, Ca²⁺, NH₄⁺) in
water, pharmaceuticals, and foods. Non-suppressed conductivity and
amperometric detection are alternatives. See D023 for conductivity.

### 5.6 Size-exclusion chromatography (SEC/GPC)

Separation by hydrodynamic volume through porous stationary phase;
calibration with narrow-MWD standards yields molecular-weight
distribution M_w/M_n (dispersity Ð = M_w/M_n). Applications:
polymer characterization (D037), protein aggregates/monomers,
nanoparticle sizing. No adsorption → mild conditions, high recovery.

**Worked example — SEC calibration.** Narrow standards bracket the
range: a 100 kg/mol standard elutes at V_e = 12.5 mL and a 10 kg/mol
standard at V_e = 15.0 mL (illustrative). Assuming log₁₀M linear in
V_e between them (the usual calibration form over a limited range):
slope = (4 − 5)/(15.0 − 12.5) = −0.40 log units per mL. An unknown
polymer eluting at V_e = 14.0 mL gives
log M = 5 + (−0.40)(14.0 − 12.5) = 4.4 → M ≈ 2.5×10⁴ g/mol. Caveats:
the linear range is limited (very high M excluded at V_0, very low M
fully permeates at V_t), calibration must use the same solvent/
temperature, and band broadening shifts apparent M_w downward for
broad distributions — absolute methods (MALS, viscometry) remove the
calibration dependence entirely.

### 5.7 Affinity and chiral chromatography

Affinity: immobilized biomolecule captures target; eluted with
competitive ligand or pH shift. Chiral: Pirkle-type brush phases,
cyclodextrins, polysaccharide phases (amylose/amylopectin derivatives)
for enantiomeric excess determination — regulatory requirement for
chiral drugs (see D019/D033).

### 5.8 Mode comparison

| Mode | Mobile phase | Analyte class | Typical efficiency N | Detector of choice | Key strength | Key limitation |
|---|---|---|---|---|---|---|
| Capillary GC | inert gas (He, H₂, N₂) | volatiles, thermally stable | ~10⁴–10⁵ | FID, TCD, ECD, MS | speed, high resolution, mature | analytes must be volatile or derivatized |
| Packed GC | same | same, higher capacity | ~10³ | TCD, FID | capacity, preparative scale | lower efficiency than capillary |
| LC (reversed-phase) | pressurized water/organic liquid | broad — pharma, bio, env. | ~10³–10⁴ per column | UV, MS, ELSD, CAD, RI | universal for non-volatiles | lower N than GC/CE; gradient needed for complex mixtures |
| Ion chromatography | aqueous eluent, suppressor | inorganic ions, ionics, small organics | ~10³–10⁴ | suppressed conductivity, MS, amperometry | trace anions/cations | only ionic analytes; eluent constraints |
| SFC | supercritical CO₂ + modifier | mid-polarity, lipids, chiral | ~10³–10⁴ | UV, ELSD, CAD, MS | low viscosity + solvating power; greener | less mature method development ecosystem |
| SEC / GPC | single mobile phase | polymers, biomolecules | deliberately low N | RI, MALS, UV, viscometer | absolute/relative MWD, gentle | cannot resolve small molecules finely |
| TLC / HPTLC | solvent on sorbent plate | screening, purity checks | ~10–10² (per spot) | visual, derivatization, densitometry | cheap, parallel, field-friendly | semi-quantitative; low resolution |
| CZE / CE | aqueous buffer, electric field | charged small molecules | ~10⁵–10⁶ | UV, LIF, MS, conductivity | extreme efficiency, nL injections | only charged analytes (MEKC covers neutrals) |

The table encodes the selection logic of §9: match the analyte's
physical properties (volatility, charge, size, polarity) to the mode
whose separation mechanism exploits the largest property difference
from interferents.

## 6. Electrophoresis

Electrophoresis separates charged species by migration in an
electric field. The electrophoretic mobility μ_e (m²·V⁻¹·s⁻¹) of an
ion is governed by the balance of electric force and friction:

μ_e = v/E  where v is migration velocity (m/s) and E field strength
(V/m). For a spherical ion (Stokes–Einstein–Smoluchowski limit):

μ_e = z·e/(6·π·η·r_h)  (m²·V⁻¹·s⁻¹)

z = charge number, e = 1.602176634×10⁻¹⁹ C, η solvent viscosity
(Pa·s), r_h hydrodynamic radius (m). Mobility depends on charge/size
ratio — smaller, more highly charged ions migrate faster. In
practice μ_e is reported as "mobility" in cm²·V⁻¹·s⁻¹ in CE
literature (1 m²·V⁻¹·s⁻¹ = 10⁴ cm²·V⁻¹·s⁻¹).

Observed velocity also includes electroosmotic flow (EOF): the
charged capillary wall (silica, negatively charged above ~pH 3)
drags bulk solution toward the cathode. In fused-silica capillary
zone electrophoresis (CZE) the two effects superpose:

v_obs = v_electrophoretic + v_EOF

EOF can be reversed by coating the capillary or using low-pH buffers.

Key modes:

- **Capillary zone electrophoresis (CZE)**: free solution in fused
  silica capillary (50–100 µm i.d., 20–100 cm long); extremely high
  efficiency (N ~ 10⁵–10⁶ plates for small molecules); UV detection
  common; quantitative because injection and detection volumes are
  tiny (nL scale).
- **Capillary gel electrophoresis (CGE)**: sieving polymer network
  (linear polyacrylamide or agarose) separates by size; the workhorse
  for DNA/RNA fragment sizing and protein molecular weight — see
  D083 for genomics applications.
- **Isoelectric focusing (IEF)**: separation by pI in a pH gradient;
  proteins focus at their isoelectric point; combined with MS for
  proteomics (see D084).
- **Micellar electrokinetic chromatography (MEKC)**: SDS micelles
  as pseudo-stationary phase separate neutral analytes by partitioning;
  the dominant CE mode for neutral drugs.
- **Capillary electrochromatography (CEC)**: electrophoretic drive
  through a chromatographic packing; combines LC selectivity with
  CE efficiency.
- **Slab gel electrophoresis (PAGE/SDS-PAGE, native PAGE, 2D-PAGE)**:
  the classical protein/DNA separation — see D031/D083.
- **Thin-layer electrophoresis (TLE)** and **immunoelectrophoresis**:
  planar and diagnostic variants; the latter still used clinically
  (e.g., serum protein fractions).

CE figures of merit mirror chromatography: resolution
R_s = (√N/4)(α−1/α)(k'/(1+k')) analog where N = (μ_eo·E·t/L)²-type
expressions; in CE the "retention" analog is migration time relative
to EOF. N in CE for a neutral-marker-separated pair can exceed
10⁵ for a 50 cm capillary — the efficiency advantage over LC for
small ions.

**Worked example — CZE migration and plate count.** Fused-silica
capillary, total length L = 50.0 cm, detection length L_d = 40.0 cm;
30.0 kV applied → field E = 30 000/50 = 600 V/cm. An ion with
apparent mobility μ_app = 7.5×10⁻⁴ cm²·V⁻¹·s⁻¹ (typical for a small
inorganic ion; verify per ion — e.g., Na⁺ and Cl⁻ mobilities differ by
nearly a factor of two):

migration velocity v = μ_app·E = 7.5×10⁻⁴ × 600 = 0.45 cm/s;
migration time t_d = L_d/v = 40.0/0.45 ≈ **89 s**.

Plate count (neglecting EOF for clarity): N = L_d·v/(2D) with
D ≈ 1.2×10⁻⁵ cm²/s gives N = 40.0 × 0.45/(2 × 1.2×10⁻⁵) =
18/2.4×10⁻⁵ ≈ **7.5×10⁵ plates** — one to two orders of magnitude
above a good LC column, because CE has no stationary-phase mass-
transfer term. In practice EOF (typically ~10⁻⁴ cm²·V⁻¹·s⁻¹ near
pH 9 for bare silica, i.e. v_EOF ~ 0.06 cm/s at this field) shifts all
migration times and must be measured with a neutral marker; at low pH
EOF is suppressed and cationic analytes migrate ahead of it while
anions migrate against it and may never reach the detector — a
practical constraint on method design.

## 7. Detection

- **UV-Vis absorbance**: universal for chromophores; LOD ~µg/mL
  range in flow cells (path length limited to ~1–10 mm in capillary/
  microbore formats → higher concentration needed or larger-volume
  flow cells).
- **Fluorescence**: 10–100× more sensitive; derivatization often
  needed (e.g., OPA for amino acids, dansyl chloride for proteins).
- **Refractive index (RI)**: universal but insensitive (~µg/mL);
  used for sugars, polymers, lipids; very sensitive to temperature
  and flow stability.
- **Evaporative light scattering (ELSD)** and **charged aerosol
  detection (CAD/Corona)**: universal LC detectors for non-volatile,
  non-UV analytes (sugars, lipids, APIs without chromophore).
- **Conductivity**: for ions (IC, CE with suppressed or direct
  conductivity).
- **MS**: the definitive detector; see D086.
- **Electrochemical (amperometric)**: constant-potential current;
  highly sensitive for electroactive analytes (catecholamines,
  drugs, carbohydrates after derivatization); requires a three-
  electrode flow cell (see D023).

## 8. Quantitation in separations

Peak area (or height) is proportional to amount injected at low
loading; the **response factor** f relates area to mass:

w_analyte = (A_analyte/A_std)·(m_std/w_std)·w_analyte_response_factor

Simplified: calibration with external standards (peak area vs.
concentration), internal standards (added before injection to correct
for injection/injection-volume variability — mandatory for GC), or
standard additions for matrix-matched quantitation.

**Worked example — internal standard.** In a GC assay an internal
standard (e.g., a homolog or deuterated analog) is added before
injection at c_IS = 100 ng/mL. Prior calibration gave the response
factor RF = (A_analyte/A_IS)/(c_analyte/c_IS) = 1.05. A sample gives
peak areas A_analyte = 12 500 and A_IS = 9800 area counts.

c_analyte = RF × (A_analyte/A_IS) × c_IS
= 1.05 × (12500/9800) × 100 = **134 ng/mL**.

Because both peaks experience the same injection-volume and detector
drift, their ratio is far more reproducible than either area alone —
the reason GC and most regulated LC–MS/MS assays use IS quantitation.
External-standard quantitation remains acceptable for LC–UV when
injection precision is demonstrated by system suitability criteria
(RSD of replicate standard injections typically ≤ 2 %; verify per
pharmacopeial text). Response must be
linear over the working range (verify per D025); detector saturation
and column overload (peak fronting/tailing, k' shifts) mark the upper
limit. Carryover between injections must be < LOD (blank check).

## 9. Method development workflow

1. Define analyte properties: volatility, polarity, charge, pKa,
   thermal stability, UV chromophore.
2. Choose mode: GC for volatiles; LC for thermally labile/polar;
   IC for ions; CE for charged small molecules; SEC for size.
3. Choose stationary phase chemistry (phase selectivity triangle for
   GC; C18 vs. phenyl vs. HILIC vs. ion-exchange for LC).
4. Optimize mobile phase: organic fraction/pH/ionic strength/
   temperature; gradient vs. isocratic.
5. Optimize k' (target ~2–5) then α (chemistry), then N (particle
   size, column length, flow rate via van Deemter optimum).
6. Choose detector (UV → MS for ID; RI/ELSD/CAD for non-chromophores;
   conductivity for ions).
7. Validate per D025 (linearity, range, accuracy, precision, LOD/LOQ,
   robustness).

## 10. Multidimensional separations

LC×LC, GC×GC, LC×GC, CE×CE combine two orthogonal mechanisms to
multiply peak capacity: total peak capacity ≈ product of the two
individual capacities (approximate; modulation/interface losses
reduce it). Comprehensive GC×GC (thermal modulation between two
columns) is established for petrochemicals and flavors; online
LC×LC with active modulation serves proteomics (D084). See D099
for automated multidimensional platforms.

## 11. Applications

- **Pharmaceutical**: assay, impurities, dissolution, chiral purity —
  D034.
- **Environmental**: VOCs/SVOCs (GC–MS), pesticides (LC–MS/MS),
  anions/cations (IC), PFAS (LC–MS/MS) — D041.
- **Clinical/bioanalytical**: therapeutic drug monitoring, steroids,
  immunosuppressants — D035.
- **Food**: contaminants, authenticity, mycotoxins — D077.
- **Forensics**: drug screening, explosives, toxicology — D093.
- **Polymers/materials**: MWD by SEC, additives by GC — D037/D038.
- **Proteomics/metabolomics**: LC–MS/MS, CE–MS — D082/D084.

## 12. Safety

High-pressure LC systems (UHPLC up to ~1300 bar) can release
high-velocity solvent jets on fitting failure — pressure-rated
fittings and shields are mandatory; never open pressurized lines.
GC hydrogen carrier gas is flammable — leak detection required.
Derivatization reagents (silylating agents, isocyanates) are
moisture-sensitive and toxic; handle in fume hoods per SDS (D093).
Chiral and toxic mobile-phase additives (e.g., silver salts in SFC)
require waste segregation. This treatise gives no operational detail
for hazardous configurations.

## 13. Frontier research

- **Comprehensive multidimensional separations** coupled to high-
  resolution MS (GC×GC–TOF-MS, LC×LC–Orbitrap) for non-target
  screening.
- **Ion mobility spectrometry** as a third separation dimension
  (drift time vs. m/z) — see D086.
- **Microfluidic and paper-based separations** for point-of-care and
  field analysis — see D097/D099.
- **Monolithic and superficially porous particles** for high-speed
  separations; 3D-printed chromatography media.
- **Chiral and shape-selective separations** on metal-organic
  frameworks and covalent organic frameworks as stationary phases.
- **Green chromatography**: subcritical water, bio-based solvents,
  SFC replacing hexane-based normal-phase methods — see D049.

## 14. Cross-disciplinary connections

- D021: extraction and sample prep feed all separations.
- D022: detectors and instruments.
- D023: conductivity/amperometric detectors, electrochemical cells.
- D025: validation, calibration, uncertainty of chromatographic data.
- D086/D087/D088: MS, NMR, IR as hyphenated or orthogonal techniques.
- D084/D082: proteomics/metabolomics drive LC–MS development.

## 15. Key equations summary

| Equation | Form | Units | Notes |
|---|---|---|---|
| Retention factor | k' = (t_R − t_0)/t_0 | dimensionless | analytical range ~1–10 |
| Selectivity | α = k'₂/k'₁ = (t_R2−t_0)/(t_R1−t_0) | dimensionless | >1 required |
| Resolution | R_s = (√N/4)((α−1)/α)(k'₂/(1+k'₂)) | dimensionless | baseline ≈ 1.5 |
| Plate count | N = 16(t_R/w)² = 5.54(t_R/W_½)² | dimensionless | w baseline width |
| HETP | H = L/N = A + B/u + C·u | H, L in length; u velocity | van Deemter |
| Retention volume | V_R = V_m(1 + k·V_s/V_m) | volume | or V_m + K V_s |
| R_f (planar) | R_f = d_spot/d_front = 1/(1+K V_s/V_m) | dimensionless | 0–1 |
| Electrophoretic mobility | μ_e = z e/(6πη r_h) | m²·V⁻¹·s⁻¹ | Stokes limit |
| CE efficiency | N ≈ (μ_eo E t/L)²-type | dimensionless | large for small ions |
| Tailing factor | T = w_0.05/(2f) | dimensionless | ~1 ideal; >1.5 problems |
| Golay (capillary GC) | H = B/u + C·u | length | B=2D_m; C ∝ film² |

## 16. Glossary

- **Mobile phase**: fluid carrying the sample through the separation.
- **Stationary phase**: the phase retained in the column/plate.
- **Void time/dead time t_0**: time for unretained marker.
- **Retention time t_R**: time for analyte peak maximum.
- **Retention factor k'**: normalized retention measure.
- **Selectivity α**: relative retention of two peaks.
- **Resolution R_s**: baseline separation measure.
- **HETP / plate height H**: column efficiency length scale.
- **Van Deemter equation**: H(u) = A + B/u + Cu.
- **R_f**: retardation factor in planar chromatography.
- **EOF**: electroosmotic flow in CE.
- **Peak capacity**: number of resolved peaks in a separation space.

## 17. Bibliography (core sources; verify editions before citing)

- Poole, C. F. *The Essence of Chromatography*, Elsevier, 2003.
- Guiochon, G.; Gritti, F.; Katti, A. *Fundamentals of
  Preparative and Nonlinear Chromatography*, Academic Press, 2006.
- Knox, J. H. "Giddings' unified theory of chromatography" — J.
  Chromatogr. A papers (2002–2004) for the Knox equation (verify
  exact citations).
- van Deemter, K.; Zuiderweg, F.; Klinkenstein, A. *Chem. Eng.
  Sci.* 1956, 5, 271–289 — original van Deemter paper (verify
  page/volume).
- Jorgenson, J. W.; Lukacs, K. D. *Anal. Chem.* 1981, 53, 1298–1303 —
  capillary electrophoresis founding paper (verify).
- Snyder, L. R.; Kirkland, J. J.; Dolan, J. W. *Introduction to
  Modern Liquid Chromatography*, 3rd ed., Wiley, 2009.
- International Union of Pure and Applied Chemistry (IUPAC)
  nomenclature for chromatography — Orange Book and PAC papers.
- FDA/EMA bioanalytical method validation guidances (see D025).
- ICH Q2(R2) and ICH Q14 — validation and analytical procedure
  development (see D025).
