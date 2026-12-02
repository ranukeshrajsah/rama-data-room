---
title: "PHYSICS DOMAIN 28 — MATERIALS PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D28-materials-physics/installments/PHYS-D28-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D28
department: "VI — Condensed Matter and Materials Physics"
domain_number: 28
domain_title: Materials Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "6,197 (this installment; cumulative"
---
# PHYSICS DOMAIN 28 — MATERIALS PHYSICS

```
DOCUMENT ID:            PHYS-D28
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          28
DOMAIN TITLE:           Materials Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      6,197 (this installment; cumulative
                        updated in continuity record; placeholder filled per
                        PHYS-D28-ERRATA-01, ERR-11, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 8 planned (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: All of Parts 3–6 of this treatise: defect taxonomy
                        (§3.4–3.5), phase concepts and diagrams (§§3.6–3.7),
                        Gibbs phase rule and solution thermodynamics
                        (§§4.3–4.4, §5.1–5.5), kinetics (Arrhenius/Fick,
                        nucleation/Scheil §4.5, §5.3–5.4, §5.6), defect
                        statistics and strengthening equations (§§4.7, §5.7–5.9),
                        micromechanics (§§4.9, §5.10–5.12), glass and
                        polymer frameworks (§§6.5–6.7)
PRIMARY SUBJECTS:       Physical phenomena and mechanisms in metals, alloys,
                        ceramics, and glasses — dislocation glide, work
                        hardening, twinning; strengthening mechanisms;
                        diffusion-controlled, martensitic, and order–disorder
                        transformations; creep and creep rupture; fatigue
                        initiation; fracture phenomenology; sintering,
                        ceramic toughening, glass transition, and metallic-glass
                        formation
RELATED DOMAINS:        PHYS-D06, PHYS-D07, PHYS-D09, PHYS-D26, PHYS-D27,
                        PHYS-D38, PHYS-D39, PHYS-D42, PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Schmid factor for resolved shear stress; Taylor
                        dislocation-density relation; Arrhenius creep and
                        Larson–Miller parameter; nucleation-and-growth (JMAK)
                        kinetics; martensitic transformation crystallography;
                        WLF/VFT relaxation phenomenology; fracture-mechanics
                        boundary concepts (initiation only)
EXPERIMENTAL REQUIREMENTS: Tensile/cyclic/creep/impact testing, metallographic
                        etching, slip-line analysis, XRD phase identification,
                        thermal analysis, acoustic emission
PRIMARY SOURCES:        Bessemer 1868 [B02]; Hall 1951 [B06]; Petch 1953 [B07];
                        Orowan 1934 [B08]; Taylor 1934 [B09]; Guinier & Preston
                        1938 [B05]; Wilm patent 1906 [B04]; Turnbull & Klement
                        1958 [B10]; Duwez et al. 1960 [B11]; Sorby 1864 [B20];
                        Roberts-Austen 1890–1901 [B21]
SECONDARY SOURCES:      Callister [B22]; Shackelford [B23]; Askeland & Phulé
                        [B24]; Ashby & Jones [B25]; Kittel [B26]; Ashcroft &
                        Mermin [B27]; Barsoum [B28]; Hertzberg [B29]; Lawn &
                        Wilshaw [B30]; Sperling [B31]; Strobl [B32]; Gibson &
                        Ashby [B33]; Porter & Easterling [B34]; Marder [B35];
                        Hull & Bacon [B36]; Massalski [B37]; Miracle & Senkov
                        2017 [B38]; Takeuchi & Inoue 2005 [B39]; Green et al.
                        2014 [B40]; CODATA 2022 [B45]
KNOWN LIMITATIONS:      Installments 6–8 pending; Parts 7b–15 incomplete
NEXT INSTALLMENT:       PHYS-D28-Inst-06.md (Part 7b Phenomena & Mechanisms —
                        polymers §7.8, composites §7.9, functional materials
                        §7.10, diffusion §7.11, surface §7.12 — plus Part 8
                        Experimental Foundations & Measurement)
```

**Installment:** 05 · **Parts covered:** Part 7a Phenomena & Mechanisms —
metals/alloys and ceramics/glasses (§§7.1–7.7) — in progress within Part 7 ·
**Evidence classification:** Levels A–E marked inline where consequential.

**Contents of this installment:**

- PART 7 — Physical Phenomena & Mechanisms (first half): 7.1 Metals —
  elastic/plastic deformation, dislocation glide, work hardening, twinning;
  7.2 Strengthening mechanisms — solid solution, grain size (incl. inverse
  Hall–Petch regime), precipitation, dispersion, fiber; 7.3 Phase
  transformations — diffusion-controlled (nucleation & growth, cellular),
  martensitic (NiTi), order–disorder; 7.4 Creep — diffusional,
  dislocation, Coble/Nabarro–Herring, rupture, Larson–Miller; 7.5 Fatigue
  initiation — cyclic plasticity, persistent slip bands, crack nucleation;
  7.6 Fracture phenomenology — brittle vs ductile, transition temperature,
  cleavage vs microvoid coalescence; 7.7 Ceramics and glasses — sintering
  densification, toughening mechanisms, glass-transition phenomenology,
  metallic-glass formation.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS

*Part 7 asks the operational question of materials physics: which physical
processes actually occur when a material is stressed, heated, corroded, or
irradiated — and what determines which one happens? The part is organized
by material class (§§7.1–7.12). This installment covers the metals,
alloys, ceramics, and glasses half (§§7.1–7.7); the polymers, composites,
functional-materials, diffusion, and surface half follows in
Inst-06. Phenomenology is the level of description here: continuum
fracture and viscoelasticity theory belong to D09, band-level transport to
D27, statistical-mechanical foundations to D07; D28 owns the observed
behavior, its microscopic mechanisms, and its materials-level scaling laws.*

## 7.1 Metals: elastic and plastic deformation

### 7.1.1 Elastic regime and the onset of plasticity

For small strains a metal deforms elastically: stress σ is proportional to
strain ε through the Young's modulus E (σ = Eε in uniaxial loading), and
the deformation is recoverable because the crystal lattice stores energy
in distorted bonds [Level A]. The elastic limit is marked by the yield
stress σ_y — conventionally the 0.2% offset yield in engineering
practice — at which permanent deformation begins [Level A].

### 7.1.2 Dislocation glide as the plastic mechanism

Plastic deformation in crystalline metals proceeds by the glide of
dislocations (line defects, §3.5) on specific crystallographic slip
systems — planes of high atomic density and close-packed directions within
them [Level A; B08, B09, B36]. The applied stress resolves onto the slip
system through the Schmid factor:

  τ_RSS = σ cos φ cos λ

where φ is the angle between the load axis and the slip-plane normal and
λ the angle between the load axis and the slip direction [Level A].
Resolved shear stress τ_RSS on the most favorably oriented system reaches
the critical resolved shear stress τ_CRSS — the material's intrinsic
resistance to dislocation motion — and slip begins. Because τ_CRSS is
typically 10⁻⁴–10⁻³ of the theoretical shear strength G/2π(1−ν) (the
stress to shear a perfect crystal homogeneously), real metals deform at
stresses orders of magnitude below their elastic estimate would suggest
[Level A]. The Peierls stress — the lattice friction opposing dislocation
motion — is negligible in FCC metals (wide dislocation cores), small in
BCC metals (narrow cores, thermally activated at low T), and significant
in HCP and ceramics where basal slip is geometrically restricted [Level
A for the trend; Level B for quantitative values].

**Worked example — resolved shear stress in a single crystal.** A
[100]-oriented FCC single crystal is pulled in tension at σ = 100 MPa.
The most stressed {111}⟨110⟩ slip system has its plane normal and slip
direction oriented such that φ = λ = 54.7° (the angle between a cube
axis and a face diagonal in a cubic crystal — a geometric identity,
Level A). Then

  τ_RSS = σ cos φ cos λ = 100 MPa × (cos 54.7°)² = 100 × (0.5774)²
        = 100 × 0.3333 = 33.3 MPa

so the crystal's slip system experiences only one-third of the applied
stress — the Schmid factor for this orientation is 0.333, close to the
maximum possible m = 0.5 (reached at φ = λ = 45°). Unit check: cos φ
and cos λ are dimensionless, σ in MPa, τ_RSS in MPa. ✓ This is why
single-crystal yield is orientation-dependent and why polycrystalline
averages (Taylor factor M ≈ 3.06 for random FCC texture) predict a
polycrystal yield near ~3× the single-crystal CRSS [Level B for the
Taylor factor].

Observed evidence for glide: slip-line patterns on polished metal
surfaces (each line is the emergence trace of a dislocation), etch pits
at emergence points, and TEM imaging of dislocation arrays — cumulative
confirmation since the 1934 Orowan–Taylor–Polanyi synthesis [B08, B09;
Level A].

### 7.1.3 Work hardening

As slip proceeds, dislocation density ρ rises: new dislocations are
multiplied at Frank–Read sources and by junction interactions, and the
mean free path for further glide shortens. The Taylor relation connects
macroscopic flow stress to dislocation density:

  σ = σ₀ + α M G b √ρ

where α ≈ 0.3–0.5 is a constant, M the Taylor orientation factor (~3 for
polycrystals), G the shear modulus, b the Burgers vector magnitude, and
ρ the total dislocation density in m⁻² [Level A for the √ρ dependence;
Level B for prefactors]. Annealed metals begin at ρ ≈ 10¹⁰–10¹² m⁻²;
cold work drives ρ to 10¹⁴–10¹⁶ m⁻², raising flow stress severalfold
[Level A]. The phenomenology — increasing stress with strain at roughly
constant volume — is the strain-hardening (work-hardening) curve whose
slope dσ/dε decreases as √ρ growth saturates; it is the reason a bent
paper clip is harder to bend a second time, and it is erased by
recrystallization annealing (§6.4.3) [Level A]. Stage III hardening at
large strains involves dynamic recovery — dislocation annihilation and
rearrangement — bounding the achievable dislocation density [Level B].

Two corollaries matter for the rest of Part 7. First, work hardening is
*self-limiting*: the same dislocation interactions that raise the flow
stress also store energy and create the defect population that drives
recrystallization during annealing — the stored energy of cold work is
the thermodynamic driving force of the reverse transformation [Level A].
Second, the rate dependence is real but modest at ambient temperature:
dislocation glide is thermally activated, so flow stress rises weakly
with strain rate (ε̇ dependence of order 10–50 MPa per decade of strain
rate in structural metals [Level C; verify per alloy]) — a sensitivity
that becomes central at creep temperatures (§7.4) and in impact
loading, where high strain rates suppress the thermal activation that
would otherwise permit slip [Level B].

### 7.1.4 Twinning

In metals with low stacking-fault energy or restricted slip systems,
deformation can alternatively proceed by **twinning** — a cooperative,
near-instantaneous shear of a crystal region into a mirror-image
orientation across a coherent twin boundary [Level A]. Twinning supplies
deformation in HCP metals where only basal slip is easy (the classic
problem of magnesium and zinc ductility), in BCC metals at low
temperatures or high strain rates where thermal activation for slip is
suppressed, and in the martensitic transformation itself (§7.3.2)
[Level A; B34, B36]. Twinning contributes strain in discrete bursts
(serrated yielding in some alloys), and twin boundaries act as both
obstacles (Hall–Petch-type strengthening) and preferential sites for
crack nucleation — the dual role familiar from fatigue studies (§7.5)
[Level B].

*Figure 7.1 — Dislocation glide and the stress–strain curve (schematic).* A
polished single-crystal surface showing parallel slip lines emerging from
one slip system; below it, an engineering stress–strain curve annotated
with the elastic slope E, the 0.2%-offset yield σ_y, the
strain-hardening region labeled with increasing dislocation density
ρ ∝ (σ−σ₀)² from the Taylor relation, and a schematic edge dislocation
with Burgers vector b gliding on its slip plane. The figure condenses §7.1:
the curve is the ensemble signature of millions of discrete slip events.

## 7.2 Strengthening mechanisms

The engineering problem of alloy design reduces to a catalog of ways to
increase resistance to dislocation motion or crack advance without
catastrophic loss of toughness. The mechanisms compose approximately
additively in stress units (a reasonable but not exact rule [Level C]).

### 7.2.1 Solid-solution strengthening

Solute atoms distort the host lattice; the resulting strain fields
interact with dislocation stress fields, pinning or forcing dislocations
to bow between them. The Fleischer/Labusch relations (§5.8) give the
magnitude: Δσ ∝ c^n with n ≈ 1/2 at dilute concentrations, rising toward
linear in concentrated solutions; the proportionality depends on the
mismatch parameter δ = (1/a)(da/dc) between solute size and lattice
parameter [Level B; B34, B36]. Size and modulus mismatches dominate;
valence effects matter in ionic systems. The Hume-Rothery solubility
rules [B52, B53] predict which solutes dissolve — the precondition for
solid-solution strengthening — making this mechanism the reason dilute
alloys (brass, bronze, mild steel's substitutional solutes) work
[Level A for existence; Level B for coefficients].

### 7.2.2 Grain-size strengthening: Hall–Petch and its breakdown

The most robust strengthening mechanism: yield stress rises as grain size
d falls,

  σ_y = σ₀ + k_y d^(−1/2)

(Hall 1951 [B06], Petch 1953 [B07]), because grain boundaries impede
dislocation motion and pile-ups transmit stress to neighboring grains
[Level A for the regime d ≳ 10–20 nm]. Hall's original data on iron and
mild steel and Petch's polycrystalline extension established the law;
the physical picture (dislocation pile-ups at boundaries, ledge sources
in adjacent grains) is standard [B34, B36]. Representative k_y values
span ~0.05–1 MPa·m^(1/2) across alloy classes — e.g., low-carbon steels
~0.5–0.7, aluminum alloys ~0.07–0.15 (Level C; verify per alloy grade).

Below ~10–20 nm the relation breaks down and ultimately inverts:
nanocrystalline metals show a **reverse Hall–Petch** regime where
strength saturates or falls as grains shrink below ~10 nm, attributed to
GB sliding, Coble creep, and triple-junction-mediated plasticity
[Level B; active research boundary]. The breakdown is one of the open
problems carried into Part 12.

### 7.2.3 Precipitation and dispersion strengthening

The age-hardening sequence (§6.4.4) converts supersaturated solid
solutions into obstacle arrays: GP zones → metastable intermediate
precipitates (θ″ in Al–Cu) → equilibrium precipitates (θ) [Level A;
B04, B05]. Each stage has characteristic size, spacing, and coherence;
the peak-strength condition balances obstacle density against coarsening
(Ostwald ripening, Lifshitz–Slyozov–Wagner r³ ∝ t) — the reason
age-hardenable alloys have an optimal aging time [Level A as sequence;
Level B for kinetics]. Dislocations interact with precipitates either by
cutting coherent particles or by Orowan looping around incoherent ones
(§5.9) [Level A].

**Dispersion strengthening** is the ceramic-particle analog: stable,
incoherent oxide/carbide particles (e.g., Al₂O₃ in SAP aluminum, ThO₂
historically) pin boundaries and force Orowan looping [Level A].
**Fiber strengthening** embeds continuous fibers in a matrix; load
transfers by shear at the interface and the composite strength follows
the rule of mixtures and interface-shear-lag models (§5.10; deep
treatment in §7.9) [Level A].

### 7.2.4 Composition of mechanisms

Real alloys combine mechanisms: a precipitation-hardened, fine-grained,
solid-solution-strengthened superalloy exploits all simultaneously.
Because each mechanism resists a different dislocation process
(obstacle spacing, boundary transmission, lattice friction, modulus
mismatch), approximate additivity in σ_y holds to ~10–20% [Level C].
The design problem — maximize ΣΔσ while retaining fracture toughness —
is the central tension of structural alloy design (§7.6) [Level B].

A further distinction separates *strength* from *hardness* and
*stiffness*: E is set by bonding and is nearly unalterable by these
mechanisms, while hardness (indentation resistance) tracks yield strength
plus work hardening under the indenter, and toughness — the energy
absorbed before fracture — often *decreases* as strength rises, because
the same obstacles that block dislocations also blunt the plastic zone
that would otherwise absorb energy. This inverse strength–toughness
general trend (with exceptions: transformation-toughened ceramics, TRIP
steels) is the materials-level expression of the fact that plasticity is
the damage-tolerance mechanism [Level B; B29].

## 7.3 Phase transformations in metals and alloys

### 7.3.1 Diffusion-controlled transformations: nucleation and growth

Most solid-state transformations — precipitation, eutectoid decomposition,
recrystallization, ordering — proceed by nucleation of the product phase
followed by diffusion-controlled growth [Level A; B34]. The kinetic
framework (§6.3.2) applies with the solid-state driving force
ΔG_v ≈ ΔH(ΔT/T_m)-type undercooling below the equilibrium temperature;
interface mobility replaces liquid diffusion. The Johnson–Mehl–Avrami–
Kolmogorov (JMAK) equation describes the transformed fraction:

  f(t) = 1 − exp(−K t^n)

with n = 1–4 depending on nucleation mode (site-saturated vs continuous)
and growth dimensionality [Level A for the functional form; Level B for
n values]. The exponent n carries information: site-saturated nucleation
(pre-existing nuclei, e.g., on grain boundaries) with three-dimensional
growth gives n ≈ 3; continuous nucleation adds +1, so n ≈ 4; diffusion-
controlled growth lowers n by ~0.5 per dimension. Reading n from
kinetic data is a standard diagnostic for the transformation mechanism
[Level B]. Pearlite formation in eutectoid steel is the canonical
lamellar example: alternating ferrite and cementite plates grow
cooperatively at a rate set by carbon diffusion and interface energy,
producing the fine interlamellar spacing that gives pearlite its
strength [Level A; B34]. Cellular precipitation and discontinuous
precipitation are the boundary-layer variants when solute transport
localizes at moving interfaces [Level B].

Growth morphology deserves a note: diffusion-controlled growth is
inherently morphological. When the product phase must reject solute
ahead of its interface (as cementite rejects carbon into austenite, or
proeutectoid ferrite rejects carbon), the interface destabilizes into
cells or dendrites — the solid-state analog of the constitutional-
supercooling instability of §6.3.3 — producing Widmanstätten side-plate
structures and cellular colonies rather than compact particles [Level A
for the morphological consequence; Level B for the instability analysis].
The resulting microstructure is therefore *processing-path-dependent*:
the same alloy gives pearlite, bainite, or martensite depending on the
cooling path through the TTT/CCT diagrams that map these kinetic
competition windows [Level A for the diagrammatic method].

### 7.3.2 Martensitic transformation and shape-memory alloys

The martensitic transformation is the athermal, diffusionless
alternative: the parent lattice shears cooperatively into a product
lattice of different symmetry — in steels, FCC austenite → body-centered
tetragonal martensite in Fe–C; in NiTi, cubic B2 austenite → monoclinic
B19′ martensite [Level A; B34]. Because no diffusion is required, the
transformation proceeds at near the speed of sound on cooling below the
martensite-start temperature M_s, and it is *reversible* on reheating —
the crystallographic basis of the **shape-memory effect**: deform the
martensite (it accommodates strain by twinning and detwinning of variants),
then heat above A_f and the austenite restores the original shape
[Level A; NiTi is the canonical alloy].

Two phenomena follow directly. **Pseudoelasticity (superelasticity)**:
above A_f, applied stress induces martensite mechanically; on unloading
the transformation reverses, giving recoverable strains of ~8% — orders
of magnitude beyond Hookean elasticity — exploited in stents, actuators,
and eyeglass frames [Level A]. **One-way shape memory**: deformation in
the martensitic state followed by heating restores the austenitic shape.
The transformation hysteresis (M_s/M_f vs A_s/A_f) reflects the
interface friction of the martensitic interface; its magnitude and
temperature dependence are materials-specific [Level B]. Thermodynamics:
the driving force is the chemical free-energy difference between phases,
which increases with undercooling below M_s; the athermal kinetics
contrast sharply with the thermally activated JMAK kinetics of §7.3.1
[Level A for the distinction].

The crystallographic signature is distinctive: the product forms as thin
plates or lenticular plates bounded by an invariant-plane strain — a
lattice correspondence in which the habit plane is an undistorted,
unrotated plane of the parent crystal. The phenomenological theory of
Wells–Waintal–Read and Bowles describes the lattice deformation as a
Bain strain plus a rigid-body rotation, parameterized by three numbers
(two principal strains and a shear) measured by electron microscopy — the
"phenomenological theory of martensite" [Level B; B34]. Because the
transformation is diffusionless and athermal, it can be *stress-induced*
as well as thermally induced — the basis of pseudoelasticity — and its
kinetics are governed by interface mobility rather than diffusion, giving
transformation fractions that saturate in microseconds once initiated
[Level A for the timescale contrast; Level B for interface mechanics].

### 7.3.3 Order–disorder transformations

A distinct class: atoms on a lattice site interchange sublattices —
Cu₃Au-type ordering, B2 ordering in Fe–Al/Fe–Co, L1₂ in Ni₃Al — driven
by negative enthalpy of mixing on ordered sites. The framework is
Bragg–Williams (Part 4 §4.7): long-range order parameter S falls
continuously to zero at T_c in a second-order-like transition, with
antiphase boundaries and domain structures in the ordered state
[Level A for the phenomenology; Level B for mean-field quantitative
status]. Ordering is a *strengthening* event in some alloys (Ni₃Al,
ordered intermetallics) and a *softening/embrittlement* event in others
(age-hardening-relevant ordering in Ni-base superalloy γ′ precipitates
— L1₂-ordered Ni₃(Al,Ti) is the precipitation-strengthening phase of
turbine alloys) [Level A].

## 7.4 Creep: time-dependent deformation at high temperature

### 7.4.1 Phenomenology and the deformation map

Below roughly half the absolute melting temperature, metals deform
measurably under load over timescales of interest — **creep**. The
creep curve shows three regimes: primary (decelerating, as dislocations
and defects organize), secondary/steady-state (constant minimum creep
rate ε̇_min — the design quantity), and tertiary (accelerating, damage
accumulation culminating in rupture) [Level A]. Which microscopic
mechanism carries the strain depends on homologous temperature T/T_m and
normalized stress σ/E — the **creep deformation map** concept
(Figure 7.2) [Level B; B33, B29].

*Figure 7.2 — Creep deformation map (schematic).* Axes: normalized stress
σ/E (log) versus homologous temperature T/T_m. Fields: at low T and high
stress, plasticity/low-temperature creep; intermediate, dislocation
creep (power-law); at high T/low stress, diffusional creep split into
Nabarro–Herring (lattice diffusion) and Coble (grain-boundary diffusion)
regimes separated by a grain-size boundary; a region of intergranular
fracture/radiation damage at high T low stress. Contours of constant
ε̇_min overlay the fields. The map condenses §7.4: the mechanism is set
by position on the map, not by the material alone.

### 7.4.2 Diffusional creep: Nabarro–Herring and Coble

At high T and low stress, deformation proceeds by stress-directed
vacancy diffusion. **Nabarro–Herring creep** transports vacancies through
the lattice from compressive to tensile surfaces; **Coble creep** uses
grain boundaries as the fast path (lower activation energy, dominant at
smaller grain size and lower T) [Level A]. Both give Newtonian creep,
ε̇ ∝ σ (linear in stress), with rates:

  ε̇_NH ∝ D_l Ω σ / (d² k_B T)     (Nabarro–Herring, grain size d)
  ε̇_C   ∝ δ D_gb Ω σ / (d³ k_B T) (Coble, δ = GB width)

— stress linear, grain-size inverse-square (NH) or inverse-cube (Coble),
Arrhenius in T [Level B for exponents; B29, B34]. The practical
consequence: fine grain size strengthens at room temperature
(Hall–Petch) but *weakens* at creep temperatures (Coble) — the central
tension in turbine-alloy design, addressed by grain-boundary
engineering and single-crystal components [Level A].

### 7.4.3 Dislocation creep: power-law breakdown

At intermediate stresses, creep is dislocation-mediated — climb-controlled
glide, climb bypass of obstacles, subgrain formation — giving the
empirical power law (Norton equation):

  ε̇_min = A σ^n exp(−Q_c/RT)

with n ≈ 3–8 depending on mechanism (dislocation climb n≈4–5, glide
n≈3, grain-boundary sliding can exceed 7) and Q_c an effective activation
energy [Level A for the form; Level B for coefficients]. The transition
to diffusional creep occurs where ε̇ ∝ σ crosses ε̇ ∝ σ^n; the
power-law–diffusional boundary is stress- and temperature-dependent
[Level B]. Power-law breakdown at very low stresses (ε̇ drops below the
Norton extrapolation near the diffusional boundary) is the subject of
ongoing research [Level C/D].

Two further phenomenological laws organize the data. The **Monkman–Grant
relation** ε̇_min · t_r ≈ constant ties creep rate to rupture life — the
basis for life-fraction rules (sum of t_i/t_r,i ≤ 1 for variable
conditions) used in damage-tolerant design [Level B; B29]. And the
**activation energy** Q_c extracted from ε̇(T) at fixed stress typically
approximates either lattice self-diffusion (Nabarro–Herring), grain-
boundary diffusion (Coble), or dislocation climb — a diagnostic that
identifies the operative mechanism without microscopy [Level B].
Creep cavitation — the nucleation of grain-boundary voids that ultimately
link into a creep crack — is the microscopic bridge between steady-state
deformation and rupture, and its sensitivity to grain-boundary chemistry
(excess sulfur, boron segregation) is a major alloy-design variable
[Level B; B29].

### 7.4.4 Creep rupture and life prediction

Rupture is the terminal event: void nucleation at grain boundaries or
inclusions, growth by diffusion, coalescence, final fast fracture —
the mechanism is essentially environmentally assisted cavitation
[Level B; B29]. Empirical life models extrapolate short-term test data
to service life. The **Larson–Miller parameter** is the standard:

  LMP = T (C + log₁₀ t_r)

where T is absolute temperature (K), t_r the rupture time (h), and C a
material constant ≈ 20 for ferritic steels (larger for superalloys) [Level
B; verify C per alloy]. Master curves of LMP vs σ collapse data over wide
T–t ranges, enabling extrapolation — with the caveat that creep damage
is history-dependent and mechanisms can change across the extrapolated
range [Level B as method; Level C for extrapolation reliability].

**Worked example — Larson–Miller rupture check.** A creep-resistant steel
has measured rupture data: at T = 600 °C = 873.15 K, t_r = 10⁴ h at
σ = 100 MPa [representative values; Level C — illustrative]. With
C = 20:

  LMP = 873.15 × (20 + log₁₀(10⁴)) = 873.15 × (20 + 4) = 873.15 × 24
      = 20,955.6 K·(log-parameter units)

Unit check: T [K] × (C + log t_r) [dimensionless] → K; LMP is a
parameter, not a physical unit — its utility is that all (T, t_r) pairs
with the same LMP give the same stress on a master curve [Level A for
the algebra; Level C for the specific numbers]. If service requires
50,000 h at 550 °C = 823.15 K, then log₁₀ t_r = 4.699 and the required
LMP at that stress is 823.15 × 24.699 = 20,332 — *lower* than 20,956, so
the 100 MPa stress is not automatically safe; one must read the actual
master curve, which is the point of the method: it organizes the data,
it does not replace them. ✓

## 7.5 Fatigue: initiation-dominated life

### 7.5.1 The cyclic problem

Repeated loading below the monotonic yield still causes failure —
**fatigue**. The life is spent almost entirely in *initiation*: the first
microcrack nucleates after 10⁴–10⁷ cycles depending on stress amplitude,
then propagates rapidly at the end (propagation mechanics → D09). The
design quantity is the S–N curve: stress amplitude vs cycles to failure,
with the fatigue limit (steels, ~10⁷–10⁸ cycles) below which nominally
infinite life occurs — though modern understanding treats "infinite" as
extremely long, not infinite [Level A for the curve; Level B for the
limit's reality].

### 7.5.2 Cyclic plasticity and persistent slip bands

Even when the nominal stress is elastic, local plasticity concentrates at
surface irregularities: slip bands emerge where the resolved shear stress
is highest. With cyclic loading, dislocations organize into
**persistent slip bands (PSBs)** — thin surface layers of intense cyclic
slip that extrude/intrude material, forming the surface intrusions and
extrusions that nucleate microcracks [Level A; B29]. The extrusion itself
is a dislocation-emergence consequence: dislocations arriving at a free
surface leave behind a step; cyclic slip sharpens the step into a crack
nucleus. PSBs are the characteristic initiation site in smooth,
defect-free specimens — meaning fatigue strength is controlled by the
most favorably oriented grains at the surface, not the bulk [Level A for
PSB mechanism; Level B for the extrusion geometry].

### 7.5.3 Other initiation sites

In engineering materials with inclusions, second phases, or defects,
initiation shifts to the stress concentrators: nonmetallic inclusions
(MnS, oxides), voids, corrosion pits, and notch roots. The mechanisms
share a theme — cyclic plasticity at a geometrically or chemically
heterogeneous site produces a crack nucleus faster than homogeneous
slip-band formation [Level A as classification; Level B for site
ranking per alloy]. Environment accelerates initiation dramatically:
corrosion fatigue and hydrogen-assisted cracking operate here (surface
phenomena §7.12 deferred to Inst-06) [Level B].

### 7.5.4 Cyclic stress–strain response

The mechanical signature of fatigue is the **hysteresis loop**: each
cycle traces a closed σ–ε path whose area is the plastic work dissipated
per cycle — the energy that ultimately feeds crack growth. The loop's
width measures the cyclic plastic strain amplitude; its stabilization
after a few thousand cycles (cyclic hardening or softening depending on
the initial state) defines the steady-state response that Basquin and
Coffin–Manson parameterize [Level A; B29]. Mean stress matters
separately: tensile mean stress accelerates initiation ( Goodman-type
corrections), compressive mean stress suppresses it — the reason
shot-peening and surface treatments, which impose compressive residual
stress, are standard fatigue-life extensions [Level A for the
direction; Level B for magnitude]. Notch sensitivity follows the same
logic in reverse: stress concentrations that would be harmless
monotonically become crack nuclei under cyclic loading [Level A].

### 7.5.5 Empirical frameworks

The Basquin relation σ_a = σ_f′ (2N_f)^b and the Coffin–Manson
ε_a = ε_f′ (2N_f)^c describe high- and low-cycle regimes respectively
[Level A for the forms; Level B for coefficients]. Fatigue life is thus
governed by *cyclic* plastic strain amplitude, not elastic stress — the
deep reason notches and surface finish dominate fatigue performance
[Level A]. Crack propagation, threshold ΔK_th, and fracture-mechanics
methods are deferred to D09; §7.6 treats only the brittle/ductile
competition at final fracture.

## 7.6 Fracture phenomenology

### 7.6.1 Brittle vs ductile fracture

Fracture splits into two phenomenological classes [Level A; B29, B30]:

- **Ductile fracture** precedes by extensive plastic deformation;
  internally, voids nucleate at inclusions/second phases, grow, and
  coalesce into a microvoid-coalescence (MVC) crack; the fracture
  surface shows dimples. The sequence is staged: void nucleation at a
  hard particle under triaxial stress, growth by plastic hole expansion,
  internal necking between adjacent voids, and final ligament failure —
  each stage contributing to the measured toughness [Level A for the
  mechanism; Level B for the sequence detail; B29]. Energy absorption is
  high — the reason ductile metals are damage-tolerant.
- **Brittle fracture** occurs with little plasticity, by cleavage across
  crystal planes (BCC metals show {001} facets) or by intergranular
  separation; the surface is faceted/flat, energy absorption low.
  Cleavage initiates where dislocation mobility is insufficient to blunt
  a crack nucleus — which is why cleavage is thermally activated in
  reverse: *lower* temperature suppresses the dislocations that would
  otherwise shield the tip [Level A; B29].

### 7.6.2 The ductile-to-brittle transition

BCC metals — ferritic steels most famously — exhibit a sharp
**ductile-to-brittle transition temperature (DBTT)**: below it, yield is
high and plasticity is thermally suppressed, so cracks run by cleavage;
above it, dislocation mobility restores ductile MVC failure. The Charpy
impact energy curve vs T is the standard phenomenological record
[Level A; B29]. The mechanism is the competition between dislocation
glide (needs thermal activation in BCC) and cleavage (athermal); alloy
design (Ni, Mn lowering DBTT; P raising it) manipulates this boundary.
The catastrophic failures of Liberty ships in cold water are the
historical proof that DBTT is an engineering variable, not a curiosity
[Level A for history]. Not all brittle fracture is low-temperature: FCC
metals can fail by intergranular separation when grain boundaries are
embrittled — by impurity segregation (temper embrittlement in steels,
phosphorus and tin at boundaries), hydrogen, or environmental attack —
showing that "brittle" describes the *path*, not the cause [Level A;
B29].

### 7.6.3 Fracture toughness boundary

The materials-level quantity is fracture toughness K_IC (MPa·√m): the
critical stress-intensity for crack growth, measured per ASTM standards
[Level A for the quantity; its mechanics → D09]. Metals typically show
K_IC ≈ 50–200 MPa·√m (ductile tearing) while ceramics show ≈ 2–10 —
the four-order gap that defines the structural-materials divide and
motivates §7.7's toughening mechanisms [Level B for ranges; verify per
material]. Ceramics fail by Griffith-type fast fracture from
processing flaws (surface scratches, pores) because their plasticity is
too limited to blunt cracks [Level B; B30].

## 7.7 Ceramics and glasses: sintering, toughening, and the glassy state

### 7.7.1 Sintering densification phenomenology

Powder ceramics densify by the mechanisms of §6.5 — viscous flow (glasses),
lattice diffusion, grain-boundary diffusion — driven by surface-energy
reduction. The phenomenology is staged: initial neck growth between
particles (surface diffusion, no shrinkage), intermediate densification
(with shrinkage), final-stage pore elimination limited by grain growth
[Level A; B28, B33]. Densification maps predict which mechanism operates
at a given T/T_m; the engineering knobs are powder size (finer → faster,
via σ ≈ 2γ_s/r), temperature, atmosphere, and dopants that segregate to
grain boundaries to suppress grain growth [Level A for the scaling;
Level B for maps]. Real ceramics reach 95–99.9% theoretical density;
the residual porosity is the dominant strength-limiting flaw population
alongside machining damage [Level B].

### 7.7.2 Ceramic fracture and toughening mechanisms

Because ceramics cannot blunt cracks plastically, their fracture
toughness is intrinsically low (~2–5 MPa·√m for oxides, ~3–10 for
non-oxides) [Level B; B30]. Nature and engineering respond with
**toughening mechanisms** — extrinsic (acting behind the crack tip) and
intrinsic (acting at the tip) [Level B; B28, B30]:

- **Transformation toughening** (the most successful): metastable
  tetragonal ZrO₂ in a cubic matrix transforms to monoclinic at a crack
  tip, with a volume expansion (~4%) that closes the crack and absorbs
  energy — raising toughness of yttria-stabilized zirconia to ~10–15
  MPa·√m and enabling its use in thermal barrier coatings, hip joints,
and cutting tools [Level A for the mechanism; Level B for values].
- **Crack bridging and deflection**: elongated grains or whiskers bridge
  the crack wake; the bridging tractions absorb energy and raise the R
  curve [Level B; B28].
- **Microcracking and crack deflection** around weak interfaces
  (e.g., in SiC/Si₃N₄ with glassy grain-boundary phases) sacrifices some
  strength for toughness [Level B].
- **Fiber reinforcement** (C, SiC in glass-ceramic matrices) extends the
  composite logic of §7.2.5 into ceramics [Level A].

The unifying physics: each mechanism converts crack-extension energy
into surface creation, plasticity, or phase-transformation work —
quantified as rising R-curve behavior rather than a single K_IC [Level B].

### 7.7.3 Glass transition: phenomenology

A glass forms when a liquid's relaxation time exceeds the experimental
timescale before crystallization intervenes (§6.6). The *phenomenology*
is the viscosity/relaxation divergence: η follows Vogel–Fulcher–Tammann
or WLF forms (§5.11), with fragility m = d log η / d(T_g/T)|_{T_g} classifying
"strong" (SiO₂, m≈20) vs "fragile" (o-terphenyl, polymers, m≈80–100)
liquids [Level A for fragility as classification; Level B for values].
At T_g the material is solid on human timescales but structurally still
a liquid — the correct statement is "amorphous solid below T_g," not
"slow liquid," correcting the common misconception (§3.14) [Level A].
The glass transition is a kinetic crossover, not a thermodynamic phase
transition; its microscopic theory remains open (§6.6, Part 12)
[Level A for status].

### 7.7.4 Metallic glass formation

For metals, the competition is nucleation/growth of crystals versus the
cooling rate: the critical cooling rate Ṫ_c for glass formation ranges
from ~10⁶ K/s (Au–Si splat-quenched ribbons, Duwez 1960 [B11]) to <1 K/s
for bulk metallic glasses (Pd- or Zr-based multicomponent alloys)
[Level A for the range; Level B for specific alloys]. The criteria of
§6.6.5 — size mismatch >~12%, negative mixing enthalpy, deep eutectics
(Takeuchi–Inoue [B39]) — act by frustrating nucleation and slowing
diffusion. The resulting materials have no grain boundaries or dislocation
sources in the classical sense; they deform by shear-band formation —
a liability for ductility that composite/second-phase strategies address
[Level A for deformation mode; Level B for toughening strategies].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VI — Condensed Matter and Materials Physics
CURRENT DOMAIN:        28 — Materials Physics
CURRENT DOCUMENT ID:   PHYS-D28
CURRENT PART:          Parts 1–6 COMPLETE (Part 3 survey-depth caveat;
                       Parts 4–5 compression caveat both carried forward);
                       Part 7 IN PROGRESS (7a done, 7b pending)
CURRENT CHAPTER:       Ch. 7 (Physical Phenomena & Mechanisms)
COMPLETED SECTIONS:    Part 7a §§7.1–7.7 COMPLETE — 7.1 metals elastic/
                       plastic deformation, Schmid resolved shear stress,
                       Taylor dislocation-density work hardening, twinning;
                       7.2 strengthening (solid solution, Hall–Petch +
                       reverse regime, precipitation/GP-zone sequence,
                       dispersion, fiber); 7.3 transformations (JMAK
                       diffusion-controlled, martensitic/NiTi shape memory
                       + pseudoelasticity, order–disorder Bragg–Williams);
                       7.4 creep (deformation map, Nabarro–Herring/Coble/
                       power-law, rupture, Larson–Miller worked example);
                       7.5 fatigue initiation (S–N, PSBs, Basquin/Coffin–
                       Manson, initiation-site taxonomy); 7.6 fracture
                       phenomenology (brittle/ductile, DBTT, K_IC boundary);
                       7.7 ceramics/glasses (sintering stages, transformation
                       toughening/zirconia, crack bridging, glass-transition
                       fragility phenomenology, metallic-glass critical
                       cooling rates)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7b §§7.8–7.12 (polymers §7.8: glass transition
                       & WLF phenomenology, viscoelasticity, Avrami
                       crystallization, rubber elasticity, polymer failure;
                       composites §7.9: load transfer, fiber pullout, crack
                       deflection, cellular solids; functional §7.10: piezo,
                       ferroelectric domains, magnetostriction,
                       thermoelectric, PV, photocatalysis, shape memory;
                       diffusion §7.11: Kirkendall, GB vs lattice diffusion;
                       surface §7.12: surface energy, wetting, adhesion,
                       corrosion initiation, passivation); then Parts 8–15.
                       Per TOC allocation Part 7 totals ~10,000 words split
                       across Inst-05/06.
PLAN FILES:            plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (B01–B53)
METADATA:              00_metadata.json updated this session
APPROXIMATE WORD COUNT: 6,197 this installment (wc -w,
                       includes markdown tokens; placeholder filled per
                       PHYS-D28-ERRATA-01, ERR-11, 2026-11-24); cumulative updated in
                       metadata — Parts 7a complete at survey+depth hybrid.
SOURCES CONSULTED:     Bessemer [B02]; Hall [B06]; Petch [B07]; Orowan [B08];
                       Taylor [B09]; Guinier & Preston [B05]; Wilm [B04];
                       Turnbull & Klement [B10]; Duwez et al. [B11]; Sorby
                       [B20]; Roberts-Austen [B21]; Callister [B22];
                       Shackelford [B23]; Askeland & Phulé [B24]; Ashby &
                       Jones [B25]; Kittel [B26]; Ashcroft & Mermin [B27];
                       Barsoum [B28]; Hertzberg [B29]; Lawn & Wilshaw [B30];
                       Sperling [B31]; Strobl [B32]; Gibson & Ashby [B33];
                       Porter & Easterling [B34]; Marder [B35]; Hull & Bacon
                       [B36]; Massalski [B37]; Miracle & Senkov [B38];
                       Takeuchi & Inoue [B39]; Green et al. [B40]; CODATA
                       2022 [B45]
EQUATIONS DOCUMENTED:  Schmid factor τ_RSS = σ cosφ cosλ; Taylor relation
                       σ = σ₀ + αMGb√ρ; Hall–Petch σ_y = σ₀ + k_y d^(−1/2)
                       (inverse regime boundary ~10–20 nm); JMAK f(t) =
                       1 − exp(−Kt^n); martensitic transformation
                       crystallography (B2→B19′, FCC→BCT); Nabarro–Herring/
                       Coble creep ε̇ ∝ σ/d², σ/d³; Norton power law ε̇ = Aσ^n
                       exp(−Q/RT); Larson–Miller LMP = T(C + log₁₀ t_r)
                       (worked example 873.15 K × 24 = 20,956 K·param);
                       Basquin σ_a = σ_f′(2N_f)^b and Coffin–Manson ε_a =
                       ε_f′(2N_f)^c; sintering stress σ ≈ 2γ_s/r (restated);
                       WLF/VFT fragility m = d log η/d(T_g/T)|_{T_g}.
IMPORTANT CONCEPTS ESTABLISHED: dislocation glide on slip systems and the
                       Peierls-stress hierarchy (FCC<BCC<HCP/ceramics);
                       work hardening via dislocation-density Taylor scaling;
                       twinning as alternative slip mode (HCP, low-SFE,
                       martensite); strengthening-mechanism additivity;
                       GP-zone→metastable→equilibrium precipitation sequence;
                       Hall–Petch breakdown at nanoscale; JMAK vs athermal
                       transformation kinetics; martensitic shape memory and
                       pseudoelasticity (NiTi); order–disorder L1₂/B2
                       strengthening; creep deformation maps and
                       NH/Coble/Norton regimes; Larson–Miller life
                       extrapolation; fatigue initiation via PSBs and stress
                       concentrators; DBTT in BCC steels; brittle/ductile
                       fracture and K_IC class gap; sintering staged
                       densification; zirconia transformation toughening and
                       R-curves; glass fragility and kinetic T_g; metallic-
                       glass critical cooling rates vs Takeuchi–Inoue criteria.
FIGURES DESCRIBED:     Fig 7.1 (dislocation glide + stress–strain curve
                       schematic); Fig 7.2 (creep deformation map —
                       normalized stress vs T/T_m with mechanism fields).
CITATIONS:             All inline citations use [Bn] keys in plan/BIBLIOGRAPHY.md
                       (B01–B53). No fabricated citations. Uncertain values
                       (k_y ranges, K_IC ranges, creep coefficients, C in
                       Larson–Miller, NiTi strains, zirconia toughness,
                       fragility indices) flagged Level B/C with note to
                       verify per material before numerical citation.
UNRESOLVED RESEARCH QUESTIONS: Hall–Petch inverse-regime mechanism;
                       power-law breakdown at low creep stress; fatigue-limit
                       reality at very long lives; glass-transition microscopic
                       theory (carried); metallic-glass ductility
                       mechanisms; transformation-toughening limits.
KNOWN ERRORS REQUIRING REVIEW: Part 3 subsections remain survey-depth;
                       Parts 4–5 remain compressed vs TOC allocation.
EXACT NEXT GENERATION TASK: Write PHYS-D28-Inst-06.md — Part 7b
                       Phenomena & Mechanisms §7.8 polymers (glass
                       transition/WLF phenomenology, viscoelasticity,
                       Avrami crystallization kinetics, rubber elasticity,
                       polymer failure modes); §7.9 composites (load
                       transfer, fiber pullout, crack deflection, cellular
                       solids/Gibson–Ashby); §7.10 functional phenomena
                       (piezoelectric coupling, ferroelectric domains &
                       switching, magnetostriction, thermoelectric
                       transport, photovoltaic absorption & charge
                       separation, photocatalysis, shape-memory recap);
                       §7.11 diffusion phenomena (Kirkendall effect,
                       grain-boundary vs lattice diffusion, diffusion-
                       controlled growth); §7.12 surface phenomena
                       (surface energy, wetting, adhesion, corrosion
                       initiation, passivation). Then begin Part 8
                       Experimental Foundations & Measurement (§8.1
                       diffraction onward) — per TOC, Inst-06 covers
                       7b + Part 8 (~10,500 words). Optionally revisit
                       Part 3/4–5 depth expansions.
```

*End of Installment 05.*
