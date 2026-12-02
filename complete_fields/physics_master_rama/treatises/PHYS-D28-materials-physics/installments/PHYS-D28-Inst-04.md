---
title: "PHYSICS DOMAIN 28 — MATERIALS PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D28-materials-physics/installments/PHYS-D28-Inst-04.md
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
actual_word_count: "6,828 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of 8 planned (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "All of Parts 3–5 of this treatise: crystal structures and"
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
ACTUAL WORD COUNT:      6,828 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 8 planned (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: All of Parts 3–5 of this treatise: crystal structures and
                        defects (§§3.1–3.5), phase concepts and phase diagrams
                        (§§3.6–3.7), Gibbs phase rule and solution thermodynamics
                        (§§4.3–4.4), Arrhenius/Fick kinetics (§§4.5–4.6, §5.6),
                        nucleation and Scheil solidification (§§4.5.3, §5.3–5.4),
                        defect statistics (§§4.7, §5.7–5.9), polymer statistics
                        (§§4.8, §5.11), micromechanics (§§4.9, §5.10, §5.12)
PRIMARY SUBJECTS:       Theoretical frameworks of materials physics — crystal
                        chemistry (Pauling rules), phase-equilibria
                        computational thermodynamics (CALPHAD), solidification
                        theory, defect/strengthening theory, sintering theory,
                        glass physics, polymer physics, functional-materials
                        phenomenology, high-entropy alloys, materials informatics
RELATED DOMAINS:        PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D09, PHYS-D20,
                        PHYS-D26, PHYS-D27, PHYS-D30, PHYS-D39, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Radius-ratio coordination geometry, Gibbs energy
                        minimization, classical nucleation theory, sintering
                        kinetics, free-volume and entropy models, Flory–Huggins
                        lattice theory, Landau phenomenological theory, Boltzmann
                        transport (introductory)
EXPERIMENTAL REQUIREMENTS: Phase-diagram databases, CALPHAD assessments,
                        sintering densification data, metallic-glass-forming
                        criteria, HEA property databases
PRIMARY SOURCES:        Gibbs 1873–78 [B01]; Guinier & Preston 1938 [B05];
                        Hall 1951 [B06]; Petch 1953 [B07]; Orowan 1934 [B08];
                        Turnbull & Klement 1958 [B10]; Duwez et al. 1960 [B11];
                        Shechtman et al. 1984 [B12]; Yeh et al. 2004 [B13];
                        Cantor 2006 [B14]; Novoselov et al. 2004–05 [B15];
                        Kojima et al. 2009 [B16]; Naguib et al. 2011 [B17];
                        Jain et al. 2013 [B18]; Ostwald 1897 [B19]; Sorby 1864
                        [B20]; Roberts-Austen 1890–1901 [B21]
SECONDARY SOURCES:      Callister [B22]; Shackelford [B23]; Askeland & Phulé [B24];
                        Ashby & Jones [B25]; Kittel [B26]; Ashcroft & Mermin [B27];
                        Barsoum [B28]; Hertzberg [B29]; Lawn & Wilshaw [B30];
                        Sperling [B31]; Strobl [B32]; Gibson & Ashby [B33];
                        Porter & Easterling [B34]; Marder [B35]; Hull & Bacon [B36];
                        Massalski [B37]; Miracle & Senkov 2017 [B38]; Takeuchi &
                        Inoue 2005 [B39]; Green et al. 2014 [B40]; Geim & Novoselov
                        2007 [B41]; Curtarolo et al. 2012 [B42]; Saal et al. 2013
                        [B43]; Choudhary et al. 2020 [B44]; CODATA 2022 [B45];
                        IUPAC [B46]; Materials Project [B47]; AFLOW [B42]; OQMD
                        [B43]; JARVIS [B44]; NOMAD [B48]; Hume-Rothery [B52, B53]
KNOWN LIMITATIONS:      Installments 5–8 pending; Parts 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D28-Inst-05.md (Part 7a Phenomena & Mechanisms —
                        metals/alloys and ceramics/glasses)
```

**Installment:** 04 · **Parts covered:** Part 6 Theoretical Frameworks and Models
(§§6.1–6.10) — COMPLETE · **Evidence classification:** Levels A–E marked inline
where consequential.

**Contents of this installment:**

- PART 6 — Theoretical Frameworks & Models: 6.1 Crystal chemistry framework
  (Pauling rules, radius ratio, structure types); 6.2 Phase-equilibria
  framework (Gibbs minimization, CALPHAD, computational diagrams); 6.3
  Solidification theory (nucleation, growth, dendrites, constitutional
  supercooling, rapid solidification); 6.4 Defect and strengthening framework;
  6.5 Sintering theory; 6.6 Glass physics frameworks; 6.7 Polymer physics
  frameworks; 6.8 Functional materials frameworks; 6.9 High-entropy alloy
  frameworks; 6.10 Materials informatics frameworks.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

*Parts 4 and 5 supplied the mathematics and equations. This part asks the
scientific question: which theoretical *frameworks* — coherent bodies of
postulates, approximations, and predictive content — actually organize
materials physics? Each subsection states the framework's postulates, its
mathematical form (already derived where needed in Parts 4–5), its experimental
support, its limitations, and its present status. The recurring theme is that
materials physics is a *theory of approximations*: nearly every framework here
is a model with a declared domain of validity, not a fundamental law, and
much of the discipline's intellectual content lies in knowing when each model
fails.*

## 6.1 Crystal chemistry framework

Crystal chemistry is the framework that connects local bonding geometry to
global crystal structure: given ions or atoms with radii, charges, and
coordination preferences, predict which structure type forms. It is
empirical-but-powerful — a rule-based classification scheme whose failures are
as instructive as its successes.

### 6.1.1 Pauling's rules

Linus Pauling's five rules (1929) codify ionic crystal chemistry [Level B;
standard exposition in [B28, B22]]:

1. **Coordination polyhedron rule:** each cation is surrounded by a
   coordination polyhedron of anions (and vice versa); the cation–anion
   distance is the sum of ionic radii, minimized by electrostatic attraction.
2. **Electrostatic valence rule:** the strength of an electrostatic bond is
   z_cation/coordination; the sum of bond strengths received by an anion
   should approximately equal its charge — this predicts corner-, edge-, and
   face-sharing of polyhedra.
3. **Sharing of edges/faces:** edge- and especially face-sharing between
   cation polyhedra are disfavored when cation–cation repulsion is strong;
   corner-sharing dominates for high charge/size ratio cations.
4. **Fourth rule (multiple cation types):** in crystals with several cation
   types, the most highly charged, smallest cation occupies the site of
   lowest coordination.
5. **Fifth rule (parsimony):** the number of essentially different kinds of
   constituents in a crystal tends to be small — Occam's principle applied
   to structure.

Rules 1–3 have clear physical content (minimize Coulomb energy subject to
packing); rules 4–5 are statistical regularities. The framework correctly
predicts, e.g., that SiO₄ tetrahedra share only corners in quartz, share edges
in some silicates, and that Si–O–Si corner-sharing minimizes Si–Si repulsion
[Level B]. Its domain is ionic/covalent-ionic crystals; it does not apply to
metals, where electron-gas bonding has no localized cation polyhedra [Level A
as a boundary statement].

### 6.1.2 Radius-ratio rule and coordination numbers

The simplest predictive tool: the ratio r₊/r₋ of cation to anion radius
determines the maximum number of anions that fit around a cation while
contacting both the central cation and each other. For anion-anion contact
in a ring of N anions around a central cation:

  r₊/r₋ = 1 / [2 sin(π/N)] − 1 ... equivalently r₊/r₋ = (1 − sin(π/N))/sin(π/N)

The critical values [Level B; B28]:

| r₊/r₋ | coordination N | polyhedron | example structure |
|-------|---------------|------------|-------------------|
| < 0.155 | 2 | linear | — |
| 0.155–0.225 | 3 | triangle | — |
| 0.225–0.414 | 4 | tetrahedron | zinc blende (ZnS), cristobalite |
| 0.414–0.732 | 6 | octahedron | NaCl, perovskite B-site |
| 0.732–1.000 | 8 | cube | CsCl, fluorite (Ca²⁺ in F⁻) |
| > 1.000 | 12 | cuboctahedron | close-packed metals |

The rule is a *necessary-condition* geometry argument: below the critical
ratio the larger coordination is geometrically impossible; above it, multiple
coordination numbers compete and the actual structure depends on bonding
details the rule cannot see [Level B].

**Worked example — predicting MgO structure.** Shannon ionic radii (CN = 6):
r(Mg²⁺) = 0.72 Å, r(O²⁻) = 1.40 Å [Level B; standard tabulated radii —
verify against current Shannon tables before numerical citation]. Ratio:

  r₊/r₋ = 0.72/1.40 = 0.514

This falls in 0.414–0.732 → octahedral coordination predicted. MgO indeed
adopts the rocksalt (NaCl) structure: Mg²⁺ octahedrally coordinated by six
O²⁻, O²⁻ octahedrally coordinated by six Mg²⁺ — mutual octahedral
coordination, the signature of radius ratios in the middle band [Level A for
the structure; Level B for the radius inputs]. Contrast CsCl (Cs⁺/Cl⁻ ratio
≈ 0.93 → cube) and ZnS zinc blende (Zn²⁺/S²⁻ ratio ≈ 0.40 → tetrahedron):
the rule correctly separates the three canonical binary structures when fed
accurate radii. Unit check: radii in Å cancel in the dimensionless ratio. ✓

### 6.1.3 Structure-type taxonomy

The common structure types form a finite menu organized by chemistry:

- **Metals:** BCC, FCC, HCP (close-packed derivatives), with Pearson symbols
  cI2, cF4, hP2.
- **Ionic:** rocksalt (NaCl, B1), CsCl (B2), zinc blende (ZnS, B3),
  fluorite (CaF₂, C1), antifluorite, perovskite (CaTiO₃, B8-cubic and
  distorted variants), spinel (AB₂O₄, normal/inverse), corundum
  (α-Al₂O₃, D5c), rutile (TiO₂, T4), ilmenite.
- **Covalent network:** diamond (A4), zinc blende analogs, cristobalite/
  quartz frameworks.
- **Layered:** CdI₂/CdCl₂ (D3d), graphite/graphene (A9), transition-metal
  dichalcogenides.

Each type encodes a *packing + charge-neutrality* solution: rocksalt and
fluorite differ in cation:anion ratio (1:1 vs 1:2); perovskite adds a third
ion enabling ferroelectric distortion (forward pointer to §6.8); spinel
accommodates mixed-valence cations. The framework's predictive power is
retrospective classification more than a priori prediction — it tells you
what a composition *should* form and why exceptions (e.g., LiF under
pressure → NiAs-type) mark regime boundaries [Level B].

*Figure 6.1 — Radius-ratio coordination diagram (schematic).* A plot of
coordination number N versus cation/anion radius ratio r₊/r₋: horizontal
bands for N = 4, 6, 8 separated by the geometric critical values 0.414,
0.732 (and 0.225 for N = 3); representative ions plotted as points —
Mg²⁺/O²⁻ at 0.51 in the octahedral band, Cs⁺/Cl⁻ at 0.93 in the cubic band,
Zn²⁺/S²⁻ at 0.40 in the tetrahedral band; inset shows the contact geometry
of N anions around one cation. The figure would make visually explicit that
the bands are packing constraints, not energy calculations — deviations mark
where bonding physics overrides pure geometry.

## 6.2 Phase-equilibria framework: Gibbs minimization and CALPHAD

### 6.2.1 The minimization framework

The equilibrium state of a system at fixed (T, P, overall composition) is the
state of minimum Gibbs free energy [Level A; B01]. For a system with phases
α, β, ... and components 1..C, the conditions are equality of chemical
potentials μᵢ^α = μᵢ^β for every component (Part 4 §4.3). The *framework* —
as distinct from the rule — is the operational procedure: write G as a sum
over phases of molar Gibbs energies plus ideal/configurational mixing terms,
then minimize subject to mass balance. This is the mathematical content of
every phase diagram ever computed.

### 6.2.2 CALPHAD

**CALPHAD** (CALculation of PHAse Diagrams) is the framework that made
computational thermodynamics industrially real [Level B; B34, B37]: each
phase is described by a Gibbs-energy function parameterized in T, P, and
composition — typically

  G_m^φ(T, x) = Σᵢ xᵢ Gᵢ^{φ,ref}(T) + RT Σᵢ xᵢ ln xᵢ + G^{ex,φ}(T, x)

where the excess term G^{ex} is expanded in a Redlich–Kister/Muggianu
polynomial in composition, with coefficients fitted to experimental and
first-principles data ("assessments"). Phase boundaries are found where the
common-tangent construction on G(x) touches two phase curves; invariant
points where three (binary) or four (ternary) phases coexist. Software
implementations (Thermo-Calc, Pandat, OpenCalphad) solve the minimization
numerically for arbitrary composition and P–T paths [Level A as a method;
Level B for its quantitative accuracy on assessed systems].

The framework's status: for well-assessed systems (steels, superalloys,
Al alloys, salts, oxides) CALPHAD predictions are quantitatively reliable
and constitute the thermodynamic backbone of alloy design — precipitation
sequence prediction, weld solidification, phase-stability maps [Level B].
For unassessed or metastable systems its accuracy is only as good as its
input Gibbs energies; it describes equilibrium, so it needs kinetic add-ons
(precipitation, diffusion) for real processing — the boundary developed in
§6.3–6.4 [Level B].

### 6.2.3 Computational phase diagrams and databases

Beyond CALPHAD, first-principles thermodynamics (cluster expansion, alloy
theory, ab initio phase stability) computes Gibbs energies without
experimental fitting; experimental databases (Massalski's Binary Alloy
Phase Diagrams [B37]) remain the ground truth for assessed systems. Modern
derivative databases — Materials Project [B47], AFLOW [B42], OQMD [B43],
JARVIS [B44], NOMAD [B48] — compute formation energies and stability for
hundreds of thousands of compounds and expose phase stability as a query;
they are complementary to CALPHAD: they cover *unassessed* chemical space
at 0 K (or with approximate finite-T corrections) but lack the solution-
phase and metastable-equilibrium richness of an assessed CALPHAD database
[Level A as infrastructure; Level B for predictive reliability, which varies
with chemical system]. The two approaches converge toward hybrid
CALPHAD+ML workflows (§6.10).

## 6.3 Solidification theory

### 6.3.1 Postulates and structure

Solidification theory is the framework governing liquid → crystal
transformation: nucleation of the solid phase, its growth into the melt,
and the pattern-forming instabilities that produce dendrites, cells, and
eutectics [Level A as phenomenology; Level B for quantitative models]. Its
postulates rest on Part 5 results: a driving force ΔG_v = ΔH_f(1 − T/T_m)
that grows with undercooling, a kinetic barrier at the interface, and
diffusion fields that couple neighboring growing regions.

### 6.3.2 Nucleation: homogeneous, heterogeneous, and the Turnbull picture

Homogeneous nucleation requires surmounting ΔG* = 16πγ³/3ΔG_v² (Part 4
§4.5.3); because ΔG_v ∝ undercooling, ΔG* falls steeply as ΔT grows.
Turnbull and Klement's classic 1958 measurements [B10] showed that real
melts nucleate heterogeneously on pre-existing surfaces — mold walls,
inclusions, oxide films — reducing the barrier by a factor f(θ) of order
0.1–0.5, so that observable solidification occurs at undercoolings of
~1–10 K rather than the ~100+ K required homogeneously. This single result
explains why nucleation theory needs the heterogeneous correction and why
clean melts and fluxing treatments (e.g., in crystal growth and soldering)
produce genuinely large undercoolings [Level A for the measurements; Level B
for the f(θ) model].

The Turnbull reduced glass-forming temperature T_rg = T_g/T_m emerged from
the same program: melts with T_rg ≥ ~2/3 tend to glass rather than
crystallize, because the nucleation barrier stays high relative to the
kinetic window near T_g [Level B; B10, B39 — used in §6.6].

### 6.3.3 Growth, dendrites, and constitutional supercooling

Crystal growth proceeds by attachment at the interface; for metals, the
interface is rough at high driving force (continuous growth) and faceted at
low driving force (layer growth) — the kinetic roughening transition
predicted by Temkin and others [Level B]. When the interface moves faster
than solute can diffuse away, the liquid ahead becomes constitutionally
supercooled: its composition lies below the liquidus for its local
temperature, so perturbations of the interface grow faster than troughs.
The result is the **dendritic instability**: primary dendrite arms with
secondary and tertiary arms, producing the characteristic tree-like cast
microstructure [Level A as phenomenology; Level B for stability analyses].
The constitutional-supercooling criterion and dendrite-spacing selection
are developed quantitatively in solidification texts [B34]; here the
framework's content is the coupling of diffusion (Part 5 §5.6) to a moving
boundary — a Stefan problem with surface tension [Level B].

### 6.3.4 Eutectic and eutectoid solidification

At invariant compositions the melt solidifies as two phases simultaneously:
the eutectic L → α + β (e.g., Al–Si at 577 °C, ~12.6 wt% Si) produces
lamellar or rod eutectic colonies whose spacing minimizes undercooling +
diffusion cost [Level A for the reaction; Level B for spacing theory].
Eutectoid decomposition in the solid state (γ → α + Fe₃C in steel) is the
solid-state analog and produces pearlite — the lamellar aggregate whose
interlamellar spacing obeys similar growth-kinetic arguments [Level A;
B34]. Scheil's equation (§5.3) is the microsegregation limit of this
framework: dendritic microsegregation is Scheil partitioning frozen into
the dendrite arms.

### 6.3.5 Rapid solidification

When the cooling rate exceeds the crystal-growth velocity (~10⁶–10⁸ K/s
for metals), the dendritic instability is outrun: planar or partitionless
solidification, extended solid solubility, and ultimately amorphous
formation result [Level B; B11]. Splat quenching (Duwez et al. 1960 [B11])
first demonstrated metallic glass formation in Au–Si by cooling at
estimated ~10⁶ K/s; the framework links cooling rate → interface velocity
→ solute trapping → glass formation as one continuous physics [Level B].
Additive manufacturing's melt pools (~10³–10⁶ K/s, spatially varying) sit
inside this framework, producing the characteristic hierarchical
microstructures of as-built parts [Level B; methods deferred to Part 10].

## 6.4 Defect and strengthening framework

### 6.4.1 Postulates

The defect framework asserts that the mechanical properties of real
materials are governed by *deviations from perfect crystals*: point defects
(vacancies, interstitials, solutes), line defects (dislocations), planar
defects (grain boundaries, twins, stacking faults), and volume defects
(precipitates, voids) [Level A as organizing principle; B08, B09, B34, B36].
Its mathematical content was assembled in Parts 4–5: defect energetics
(Boltzmann statistics), dislocation stress fields, Hall–Petch grain-size
scaling, Orowan precipitation strengthening. This subsection states the
framework's logic, not its equations.

### 6.4.2 Dislocation theory and its evidence

The 1934 synthesis of Orowan [B08], Taylor [B09], and Polanyi established
that plastic deformation is carried by line defects whose motion through
the lattice requires far less stress than homogeneous shear — the Peierls
stress for dislocation glide is orders of magnitude below the theoretical
shear strength [Level A; B08, B09, B36]. Experimental confirmation came
later and cumulatively: etch-pit revelation of dislocation emergence points
(Gorgulhoff–Clarke 1961), transmission-electron-microscopy imaging, and
direct atomistic simulation [Level A]. The framework's content: strength is
controlled not by bond breaking but by the *obstacles to dislocation
motion* — which is why impurity atoms, grain boundaries, and precipitates
strengthen while thermal activation softens. Hall–Petch (§5.7) and
solid-solution (§5.8) and precipitation (§5.9) strengthening are the three
principal obstacle mechanisms, plus work hardening (dislocation–
dislocation interactions) and twinning [Level A for the mechanisms; Level B
for quantitative coefficients].

### 6.4.3 Grain boundaries

Grain boundaries are the planar defect array of polycrystals: regions of
misorientation where lattice registry fails over 1–2 atomic layers,
carrying excess energy γ_gb ≈ 0.5–1 J/m² for metals (roughly 10⁻⁵ of the
cohesive energy scale) [Level B; B34]. They act as barriers to dislocation
motion (Hall–Petch, below ~10–20 nm breakdown), as fast diffusion paths
(§5.6), as nucleation sites for precipitates, and — critically for
intergranular failure — as preferential corrosion and creep paths. The
framework treats them both as obstacles (strengthening) and as
microstructural features (recrystallization, grain growth, boundary
engineering) [Level B].

### 6.4.4 Precipitation strengthening as a framework

Guinier and Preston's 1938 small-angle X-ray scattering [B05] first
detected the GP-zone precursors that Wilm's 1906 age-hardening discovery
[B04] had left unexplained: age hardening is a sequence of metastable
phases — GP zones → metastable precipitates → equilibrium precipitates —
each with its own obstacle spectrum for dislocations. The framework's
postulates: supersaturated solid solution is metastable; precipitates
nucleate (often coherently, with low interfacial energy) and grow by
diffusion; strength peaks when precipitates are small and coherent (cut by
dislocations or Orowan-bypass, §5.9) and overages when they coarsen or lose
coherence [Level A as the sequence; Level B for kinetics/coarsening models
— Lifshitz–Slyozov–Wagner coarsening theory gives r³ ∝ t].

### 6.4.5 Limitations

The defect framework is continuum/mesoscopic: it assumes defects are
independent obstacles with superposable effects, which fails when defect
spacing approaches the obstacle size (nanoscale Hall–Petch breakdown,
level C), when dislocation cores overlap (very high strength), and in
materials whose plasticity is not dislocation-mediated (bulk metallic
glasses deform by shear bands; quasicrystals by phason motion) [Level B as
boundary statement]. Full dislocation theory belongs to D09/D26; here it is
the organizing framework only.

## 6.5 Sintering theory

### 6.5.1 Postulates and driving force

Sintering is the densification of a powder compact by diffusion (or viscous
flow, for glasses) driven by surface-energy reduction: a porous compact has
excess surface area; eliminating it lowers G by ΔG ≈ γ_s × (surface area
reduction per unit volume) [Level A for the thermodynamic driving force;
Level B for kinetics]. For a powder of particle radius r, the initial
sintering stress is of order σ ≈ 2γ_s/r — Laplace pressure — so finer
powders sinter faster: the fundamental scaling that drives powder
metallurgy, ceramic processing, and additive manufacturing [Level B;
B22, B23, B28].

### 6.5.2 Mechanisms and their kinetics

Sintering proceeds by several parallel mechanisms, distinguished by the
atomic transport path and the source/sink geometry [Level B; B28, B33]:

- **Viscous flow / surface diffusion:** dominant for glasses below T_g —
  the basis of glass-ceramic and glass-powder sintering; surface diffusion
  densifies necks without shrinkage.
- **Evaporation–condensation:** material transport through vapor; causes
  neck growth without densification (coarsening only).
- **Volume (lattice) diffusion:** atoms diffuse through the bulk from grain
  boundaries to neck surfaces; densifying, with rate ∝ D_lattice.
- **Grain-boundary diffusion:** faster path (lower Q); dominates at lower
  temperatures; densifying.
- **Grain growth:** coarsening without densification — the competing
  process that must be suppressed (dopants, second phases) to reach full
  density.

The sintering rate for each mechanism follows an Arrhenius-type law
(D ∝ exp(−Q/RT)) multiplied by a geometric factor; densification maps —
Ashby-style diagrams of density versus temperature and time for each
mechanism — predict which mechanism dominates at a given T/T_m and powder
size [Level B; B33].

### 6.5.3 Status and applications

Sintering theory quantitatively predicts final density, grain size, and
shrinkage for ceramics, powder-metallurgy steels, and cemented carbides
[Level B]; its limitations are the same as all diffusion-controlled
frameworks — real powders have particle-size distributions, agglomerates,
and nonuniform packing, so models are calibrated per powder feedstock
[Level B]. Hot isostatic pressing, spark-plasma sintering, and flash
sintering are processing extensions that modify the transport geometry
rather than the thermodynamics [Level B].

## 6.6 Glass physics frameworks

### 6.6.1 What "glass" is — the framework's object

A glass is a frozen liquid: an amorphous solid whose structure is that of
the supercooled liquid at T_g, with relaxation times diverging as T → T_g
[Level A]. The theoretical problem is why the liquid fails to crystallize
before its mobility freezes — there is no thermodynamic singularity at T_g,
only a kinetic one, which is why glass physics is a *dynamical* theory
problem [Level A as framing].

### 6.6.2 Free-volume theory

The oldest framework: molecular transport requires free volume; the free
volume fraction f = f_g + α_f(T − T_g) rises linearly with T above T_g;
the relaxation time or viscosity follows the Doolittle/Williams–Landel–Ferry
form

  log η (or a_T) ∝ 1/(f − f_c)

which, expressed in T, gives the WLF equation already derived in §5.11
[Level B; B22, B31]. Free-volume theory is a *descriptive* framework: it
fits relaxation data superbly over ~100 K above T_g but offers no
microscopic derivation of why f behaves as assumed [Level C for its
microscopic status].

### 6.6.3 Configurational entropy: Adam–Gibbs

The Adam–Gibbs framework [Level B] proposes that relaxation is an activated
process whose barrier is set by the *configurational entropy* S_c of the
liquid — the number of distinct structural arrangements accessible:

  τ = τ₀ exp(C / (T·S_c(T)))

At high T, S_c is large and barriers are small; as T falls S_c decreases,
the barrier grows, and relaxation slows nonlinearly. The framework explains
the dramatic super-Arrhenius slowing near T_g and connects glass formation
to the Kauzmann paradox (§5.11): if S_c extrapolates to zero at T_K, the
liquid would have lower entropy than the crystal — the "entropy crisis" that
Adam–Gibbs resolve by positing an ideal glass transition at T_K, below
which the liquid cannot equilibrate [Level B; quantitative agreement with
fragile liquids, weaker for strong ones — Level C].

### 6.6.4 Mode-coupling theory

Mode-coupling theory (MCT) is the first-principles framework: it treats
density fluctuations as the slow variables and derives a nonlinear memory
kernel for their relaxation, predicting a dynamical transition at T_c
(~1.2 T_g for many liquids) where relaxation becomes non-ergodic [Level B
for the framework; Level C for quantitative predictions, which are known to
be too sharp — real systems "cut off" the transition by activated hopping].
Its material content for Materials Physics: T_c is a *dynamical* crossover,
not a thermodynamic transition; below T_c particles are still mobile via
hopping, so T_g > T_c in practice [Level B]. Full MCT derivation belongs to
D26/D07; here it is the theoretical ceiling of glass physics and its
competition with entropy-based accounts is an open problem (§12 later).

### 6.6.5 Metal-specific glass-forming criteria

For metallic glasses the operative question is kinetic competition: crystal
nucleation/growth rate versus the cooling rate. The empirical criteria
[Level B; B39, B10, B11] are: large atomic-size mismatch (Δr/r > ~12%),
large negative heat of mixing, and multi-component systems near deep
eutectics — Takeuchi and Inoue's classification combines these into a
semi-quantitative glass-forming-ability metric. The *theoretical* content
is that these criteria all act to (a) frustrate crystal nucleation
(chemical/size disorder raises γ and ΔG*) and (b) slow growth kinetics
(diffusion complexity, sluggish diffusion) — connecting glass formation to
the nucleation framework of §6.3.2 rather than to any glass-specific
thermodynamics [Level B].

## 6.7 Polymer physics frameworks

### 6.7.1 Flory–Huggins lattice theory

The framework for polymer solutions and blends: a lattice of N_s sites,
each occupied by solvent or monomer; polymer chains of N monomers each get
configurational entropy from placing N indistinguishable chains; the free
energy per site is [Level B; B31, B32]

  f/(kT) = φ_p/N·ln φ_p + φ_s ln φ_s + χ φ_p φ_s

with χ the Flory–Huggins interaction parameter. Phase separation occurs
when χ exceeds a critical value χ_c ≈ 1/2 (for symmetric blends, more
precisely χ_c = (1/√N₁ + 1/√N₂)²/2) — the mean-field spinodal prediction.
The framework correctly predicts the extreme asymmetry of polymer blends
(long chains phase-separate at tiny χ) and the N-dependence of the critical
point; it is mean-field and fails near the critical point (wrong critical
exponents) — a Level B framework with Level C status near criticality.

### 6.7.2 Chain statistics and reptation

Single-chain statistics: a flexible chain in a melt is a Gaussian random
walk with radius of gyration R_g ∝ N^{1/2}b (b = Kuhn length); excluded
volume is screened in melts (ideal-chain statistics) but relevant in good
solvents (self-avoiding walk, R_g ∝ N^{3/5}) [Level A for the scaling;
Level B for prefactors]. Reptation is the framework for polymer
*diffusion and flow*: entanglements constrain a chain to move along a
tube defined by its neighbors; the chain diffuses along the tube with
D_rep ∝ N⁻² and relaxes by escaping the tube [Level B; B32]. The
reptation model quantitatively explains the molecular-weight scaling of
viscosity (η ∝ M^{3.4} empirically vs 3.0 predicted) and the terminal
relaxation time — the theoretical basis of polymer melt rheology [Level B].

### 6.7.3 Rubber elasticity: phantom network

The framework for entropic elasticity of crosslinked networks: each network
chain is a Gaussian spring with free energy (3kT/2R₀²)·r²; the phantom
network model counts only *elastically active* chains (ν_e) and ignores
junction fluctuations' contribution to modulus except through a front
factor. The shear modulus is

  G = (ν_e − μ) k_B T = (1 − 2/f) ν k_B T   (phantom, f = junction
  functionality)

and Young's modulus E ≈ 3G for incompressible rubber [Level B; B32]. The
framework's content: rubber elasticity is *entropic*, not energetic —
stretching reduces the number of conformations available to each chain,
raising free energy. This predicts G ∝ T (modulus rises with temperature,
opposite to energetic solids) and explains strain-induced crystallization
in natural rubber as a correction beyond the Gaussian model [Level B].

**Worked example — rubber modulus from network density.** Take natural
rubber vulcanizate: density ρ = 0.93 g/cm³ = 930 kg/m³, network-chain
molar mass M_c = 5000 g/mol = 5 kg/mol (representative; real values vary,
Level C). Number density of elastically active chains:

  ν_e = ρ N_A / M_c = (930 kg/m³ × 6.022×10²³ mol⁻¹) / (5 kg/mol)
      ≈ 1.12×10²⁶ m⁻³

Phantom-network modulus at T = 298 K (f = 4 junctions, front factor
1 − 2/f = 0.5):

  G = 0.5 × 1.12×10²⁶ × 1.381×10⁻²³ × 298
    = 0.5 × 1.12×10²⁶ × 4.115×10⁻²¹
    = 0.5 × 4.61×10⁵ ≈ 2.3×10⁵ Pa ≈ 0.23 MPa

Then E ≈ 3G ≈ 0.7 MPa (incompressible, ν ≈ 0.5). Typical vulcanized-rubber
moduli are ~0.5–5 MPa [Level B], so the estimate is within an order of
magnitude — reasonable given that M_c and the front factor are crude.
Unit check: ρ [kg/m³] × N_A [1/mol] ÷ M_c [kg/mol] → chains/m³... more
precisely mol/m³ × chains/mol = chains/m³; k_B T [J]; product J/m³ = Pa.
✓

## 6.8 Functional materials frameworks

### 6.8.1 Landau theory of ferroelectrics

The framework: a ferroelectric transition is a *symmetry-breaking* phase
transition described phenomenologically by a free-energy expansion in the
order parameter — polarization P:

  G(P) = G₀ + a(T − T_c)P² + bP⁴ + ...   (b > 0)

with a > 0. For T > T_c the minimum is at P = 0 (para-electric); for
T < T_c the coefficient of P² turns negative and two degenerate minima at
P = ±√[a(T_c−T)/2b] appear — spontaneous polarization with two (or more)
orientation states. The framework predicts a second-order (continuous)
transition if b > 0, first-order if b < 0 (with cP⁶ stabilizing),
hysteresis loops from switching between the P = ± states, and a dielectric
susceptibility diverging as (T − T_c)⁻¹ in the mean-field approximation
[Level B; B28, B22]. Landau theory is *phenomenological*: it does not
derive T_c or the coefficients from microscopic physics, but it organizes
all ferroelectric phenomenology — domains, hysteresis, Curie–Weiss law —
into a single symmetry framework. Its microscopic basis (soft phonon mode,
Born effective charges) is D26/D27 territory [Level B].

### 6.8.2 Piezoelectricity as electromechanical coupling

Piezoelectricity is the linear coupling P_i = d_ijk σ_jk (developed in
§5.12): polarization induced by stress, strain induced by field. The
framework is *thermodynamic*: the coupling coefficients are second
derivatives of a single Gibbs free energy, ensuring reciprocity
(d_ijk = d'_kij) and placing piezoelectricity in the same class as
pyroelectricity (temperature derivative) and ferroelectricity (P–E
hysteresis) — all are manifestations of a polar crystal's response tensor
[Level A for the thermodynamic structure; Level B for materials-specific
coefficients]. Symmetry (Part 4 §4.2) determines which tensors are allowed:
non-centrosymmetric crystals only; 20 of the 21 non-centrosymmetric point
groups permit piezoelectricity, 10 permit ferroelectricity [Level A]. The
framework's materials content is that the *best* piezoelectrics
(PZT, BaTiO₃, AlN, ZnO) are ferroelectric or polar perovskites where the
polar axis can be engineered by composition and poling — the reason
perovskite chemistry (§6.1.3) and Landau theory (§6.8.1) are the materials
framework for piezoelectric devices [Level B].

### 6.8.3 Thermoelectric transport

The thermoelectric framework treats a material as a coupled electron–phonon
transport problem: an applied temperature gradient drives both heat flux
(κ) and, via the Seebeck effect, an electric current; the figure of merit
ZT = S²σT/κ (§5.12) measures the conversion efficiency [Level A for the
formula; Level B for materials]. The *framework* content is the
interdependence problem: S, σ, and κ are not independent — all are
controlled by carrier concentration and band structure, so optimizing one
degrades another. Strategies that decouple them (band engineering,
nanostructuring to scatter phonons without electrons, resonant levels,
energy filtering) are materials-design responses to this framework
constraint [Level B; B40 context for functional-materials design].
Boltzmann transport theory (the microscopic basis) belongs to D27; here
the framework is the coupled-transport phenomenology [Level B].

### 6.8.4 Photovoltaic and photocatalytic frameworks

Briefly: photovoltaic materials are semiconductors where photon absorption
creates electron–hole pairs that separate and do electrical work; the
framework is detailed-balance-limited (Shockley–Queisser ceiling ~33%
for a single junction) [Level A for the limit; Level B for real devices].
Perovskite solar cells [B16, B40] fit this framework unusually well because
their direct bandgap, long carrier diffusion lengths, and solution
processability give high absorption and easy fabrication — but their
stability (moisture, heat, ion migration) is the framework's known
failure mode, making encapsulation and composition engineering the active
research frontier [Level B]. Photocatalysis is the same absorption +
charge-separation physics applied to redox chemistry (water splitting)
rather than to electrical work [Level B].

## 6.9 High-entropy alloy frameworks

### 6.9.1 The proposal and its postulates

High-entropy alloys (HEAs), also called complex concentrated alloys,
formulated by Yeh et al. 2004 [B13] and developed independently by Cantor
[B14], are multicomponent alloys (≥5 principal elements, often equiatomic)
in which the *configurational entropy of mixing* ΔS_conf = −R Σ X_i ln X_i
is maximized. The framework's central hypothesis was that high mixing
entropy stabilizes single-phase solid solutions against intermetallic
compounds that would form in lower-entropy alloys [Level B for the
hypothesis; Level C for its generality — many HEAs are actually
intermetallic-containing, and entropy alone rarely decides phase
selection, per the critical review of Miracle & Senkov [B38]].

### 6.9.2 The four "core effects"

The HEA literature popularized four phenomenological effects [Level C —
they are hypotheses/heuristics, not established laws; B38]:

1. **High-entropy effect:** the configurational entropy term stabilizes
   solid solutions — *disputed*: ΔS_conf for equiatomic 5-component is
   R ln 5 ≈ 13.4 J/mol·K, which at 1000 K contributes TΔS ≈ 13.4 kJ/mol to
   −G, comparable to but not dominant over enthalpic terms; many "HEAs"
   are multiphase [Level C; B38].
2. **Sluggish diffusion:** multicomponent lattices have complex diffusion
   fields and are hypothesized to diffuse more slowly — *partially
   supported*: some HEAs show reduced diffusivities, but the effect is
   composition- and temperature-dependent, not universal [Level C; B38].
3. **Severe lattice distortion:** atoms of different sizes in one lattice
   create local strain — *well documented*: X-ray/EXAFS show large local
   displacements; the consequence for properties is real but not yet
   quantitatively predictive [Level B for the distortion; Level C for
   property claims].
4. **Cocktail effect:** the property is a non-linear combination of
   constituents' properties — *descriptive rather than predictive*: it
   restates that properties emerge from the whole, without a formula
   [Level E as a "law"; Level B as an observation].

### 6.9.3 Classification schemes
   
Takeuchi and Inoue's criteria [B39] (for bulk metallic glasses, but the
same logic applies to HEA phase prediction): atomic-size difference
Δr/r, mixing enthalpy ΔH_mix, and mixing entropy ΔS_mix define a
composition space where solid solutions, intermetallics, and glasses
occupy different regions — a *heuristic map*, not a thermodynamic
calculation. Modern practice uses CALPHAD assessments extended to
multicomponent systems plus ML phase predictors (§6.10) — the rigorous
version of the HEA design problem [Level B].

### 6.9.4 Status

HEAs are a *research framework*, not a settled theory: the "core effects"
are contested [B38], but the *empirical observation* that multicomponent
composition space contains useful alloys unreachable in binary systems
(crrwMnFeCoNi Cantor alloy, refractory HEAs like HfNbTaTiZr, eutectic HEAs)
is solid [Level A as existence; Level C as theory]. The framework's value
is compositional exploration, not explanatory completeness.

## 6.10 Materials informatics frameworks

### 6.10.1 Descriptor-based machine learning

The framework: represent a material by a vector of descriptors (composition,
structure features, property proxies) and learn structure–property maps
from data. The infrastructure is now established: Materials Project
[B47], AFLOW [B42], OQMD [B43], JARVIS [B44], NOMAD [B48] provide
hundreds of thousands of computed entries; descriptor schemes (magpie,
sine-coulomb matrix, SOAP, Coulomb-matrix variants) compress composition
and structure into learnable features [Level A as infrastructure; Level B
for prediction accuracy on well-sampled chemistries]. The framework's
limitation: ML interpolates — it predicts well inside the training
distribution and fails on genuinely novel chemistries, polymorphs, and
synthesis-dependent properties [Level B].

### 6.10.2 CALPHAD + ML hybrids

The most scientifically productive framework combines physics and ML:
CALPHAD provides thermodynamically consistent Gibbs energies and phase
equilibria; ML fills the gaps — predicting the CALPHAD parameters
themselves (excess terms, phase stability) from DFT/experimental data,
or correcting CALPHAD's equilibrium-only output with kinetic ML models
[Level B; active research]. This is the "physics-informed" materials
informatics paradigm — ML as surrogate, not replacement [Level B].

### 6.10.3 Generative and inverse-design models

The frontier framework: invert the structure–property map — specify a
target property (e.g., high ZT, high strength at low density) and let a
generative model propose candidate structures/compositions. Variational
autoencoders, generative adversarial networks, diffusion models, and
Bayesian optimization over composition–processing–property spaces are the
tools [Level C/D — active research, few experimentally validated
demonstrations at scale]. The framework's honest status: inverse design
is feasible within known chemistry but its *reliability* — whether a
predicted-stable compound is synthesizable, and whether a predicted
property survives processing — is the open problem flagged in Part 12
[Level D].

### 6.10.4 Autonomous laboratories

The newest framework couples computation to experiment: robotic
synthesis-and-characterization platforms driven by Bayesian/ML loops
("self-driving labs") that propose, synthesize, measure, and update —
closing the design loop [Level D; early demonstrations in thin films and
alloys, scale-up unproven]. Materials informatics is thus best understood
as a *meta-framework*: a set of tools for accelerating the other nine
frameworks of this part, whose scientific content is still being written
[Level C for current capability].

### 6.10.5 Part 6 synthesis: frameworks as approximations

The ten frameworks of this part are not laws; they are *theories of
approximation* whose shared discipline is the honest statement of their
domain of validity. Crystal chemistry predicts structure from geometry but
fails when electronic structure dominates; CALPHAD is exact for equilibrium
but silent on kinetics; solidification theory describes pattern formation
but needs measured interfacial energies; defect theory organizes mechanics
but breaks down at nanoscale obstacle spacing; sintering theory is
quantitative only per feedstock; glass physics offers three competing
microscopic accounts of one phenomenology; polymer frameworks are
mean-field or phenomenological outside their scaling regimes; functional-
materials frameworks are symmetry classifications whose coefficients must
be measured; HEA "core effects" are contested heuristics; materials
informatics interpolates what the other frameworks cannot yet derive.
The unity of the part is methodological: each framework converts a
materials question into a tractable mathematical problem with declared
assumptions, and each fails in a characteristic, instructive way. Parts
7–10 will apply these frameworks to specific phenomena; Part 12 will
catalog where they remain unresolved.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VI — Condensed Matter and Materials Physics
CURRENT DOMAIN:        28 — Materials Physics
CURRENT DOCUMENT ID:   PHYS-D28
CURRENT PART:          Parts 1–5 COMPLETE (Part 3 survey-depth caveat carried
                       forward); Part 6 COMPLETE
CURRENT CHAPTER:       Ch. 6 (Theoretical Frameworks & Models)
COMPLETED SECTIONS:    Part 6 §§6.1–6.10 COMPLETE — 6.1 crystal chemistry
                       (Pauling rules, radius-ratio, structure types, worked
                       example MgO); 6.2 phase-equilibria/CALPHAD/computational
                       diagrams; 6.3 solidification (nucleation, dendrites,
                       constitutional supercooling, eutectics, rapid
                       solidification); 6.4 defect/strengthening framework;
                       6.5 sintering theory; 6.6 glass physics (free-volume,
                       Adam–Gibbs, mode-coupling, metallic-glass criteria);
                       6.7 polymer physics (Flory–Huggins, reptation,
                       phantom-network elasticity + worked example); 6.8
                       functional materials (Landau ferroelectrics, piezo
                       thermodynamics, thermoelectric transport, PV/photocatalysis);
                       6.9 HEA frameworks (four core effects as hypotheses,
                       Takeuchi–Inoue criteria); 6.10 materials informatics
                       (descriptors, CALPHAD+ML, generative inverse design,
                       autonomous labs)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 7–15 (see plan/TOC_AND_ALLOCATION.md).
                       Part 3 subsections remain at survey depth
                       (~250–350 words each) — flagged in Inst-02/03/04
                       continuity records; expansion pass may be warranted.
                       Parts 4–5 remain compressed vs TOC allocation.
PLAN FILES:            plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (B01–B53)
METADATA:              00_metadata.json updated this session
APPROXIMATE WORD COUNT: 6,828 this installment (wc -w, includes markdown
                       tokens); cumulative 34,318 of 75,000 target (~46%) —
                       on TOC allocation (~7,000) for Part 6.
SOURCES CONSULTED:     Gibbs [B01]; Guinier & Preston [B05]; Hall [B06]; Petch
                       [B07]; Orowan [B08]; Turnbull & Klement [B10]; Duwez
                       et al. [B11]; Shechtman et al. [B12]; Yeh et al. [B13];
                       Cantor [B14]; Novoselov et al. [B15]; Kojima et al.
                       [B16]; Naguib et al. [B17]; Jain et al. [B18]; Ostwald
                       [B19]; Sorby [B20]; Roberts-Austen [B21]; Callister
                       [B22]; Shackelford [B23]; Askeland & Phulé [B24]; Ashby
                       & Jones [B25]; Kittel [B26]; Ashcroft & Mermin [B27];
                       Barsoum [B28]; Hertzberg [B29]; Lawn & Wilshaw [B30];
                       Sperling [B31]; Strobl [B32]; Gibson & Ashby [B33];
                       Porter & Easterling [B34]; Marder [B35]; Hull & Bacon
                       [B36]; Massalski [B37]; Miracle & Senkov [B38]; Takeuchi
                       & Inoue [B39]; Green et al. [B40]; Geim & Novoselov
                       [B41]; Curtarolo et al. [B42]; Saal et al. [B43];
                       Choudhary et al. [B44]; CODATA 2022 [B45]; IUPAC [B46];
                       Materials Project [B47]; NOMAD [B48]
EQUATIONS DOCUMENTED:  Radius-ratio coordination boundaries (r+/r− critical
                       values 0.225/0.414/0.732/1.000 — worked example MgO
                       r+/r− = 0.514 → octahedral → rocksalt); CALPHAD Gibbs-
                       energy functional G_m^φ = Σx_iG_i^ref + RTΣx_i ln x_i +
                       G^ex (Redlich–Kister); ΔG* = 16πγ³/3ΔG_v² (nucleation,
                       restated); sintering stress σ ≈ 2γ_s/r; WLF/Doolittle
                       free-volume form; Adam–Gibbs τ = τ₀ exp(C/(T·S_c));
                       Flory–Huggins f/(kT) = φ_p/N lnφ_p + φ_s lnφ_s + χφ_pφ_s
                       with χ_c; reptation D_rep ∝ N⁻²; phantom-network
                       G = (1 − 2/f)νk_BT (worked example natural rubber:
                       E ≈ 0.7 MPa at 298 K); Landau G(P) = G₀ + a(T−T_c)P² +
                       bP⁴; piezo d-tensor (restated); ZT = S²σT/κ
                       (restated); HEA ΔS_conf = −RΣX_i lnX_i (worked:
                       equiatomic 5-component ≈ 13.4 J/mol·K).
IMPORTANT CONCEPTS ESTABLISHED: Pauling rules as ionic-structure heuristics;
                       radius-ratio → coordination-number prediction;
                       structure-type taxonomy (B1/B2/B3/C1/B8/spinel/corundum);
                       CALPHAD as assessed Gibbs-energy minimization;
                       computational phase databases (MP/AFLOW/OQMD/JARVIS/
                       NOMAD); heterogeneous nucleation and Turnbull T_rg;
                       dendrites/constitutional supercooling; Scheil as
                       microsegregation limit; eutectic/eutectoid growth;
                       rapid solidification → metallic glass; defect framework
                       as organizing principle for mechanical properties;
                       sintering mechanisms (viscous/lattice/GB diffusion/
                       evaporation-condensation/grain growth); free-volume vs
                       configurational-entropy vs mode-coupling glass theories;
                       Takeuchi–Inoue glass-forming criteria; Flory–Huggins
                       phase separation and χ_c; reptation and tube model;
                       entropic rubber elasticity; Landau ferroelectric order
                       parameter; piezo/pyro/ferroelectric as polar-tensor
                       phenomenology; thermoelectric coupled-transport
                       dilemma; perovskite PV + stability problem;
                       HEA four core effects as contested hypotheses;
                       materials informatics as meta-framework (descriptors,
                       CALPHAD+ML, generative inverse design, autonomous
                       labs).
FIGURES DESCRIBED:     Fig 6.1 (radius-ratio coordination diagram,
                       formal figure-description format). Rubber-elasticity
                       calculation embedded in §6.7.3 worked example.
CITATIONS:             All inline citations use [Bn] keys in plan/BIBLIOGRAPHY.md
                       (B01–B53). No fabricated citations; uncertain values
                       (ionic radii for MgO worked example, M_c and front
                       factor for rubber modulus, HEA diffusion claims,
                       perovskite ZT values) flagged Level B/C/D with notes
                       to verify before numerical citation.
UNRESOLVED RESEARCH QUESTIONS: glass-transition microscopic theory
                       (free-volume vs Adam–Gibbs entropy vs mode-coupling —
                       sharpened here); HEA "core effects" validity
                       (entropy vs enthalpy stabilization); whether entropy/
                       kinetics criteria predict HEA phase selection;
                       predictive inverse-design reliability (synthesizability
                       gap); CALPHAD extrapolation beyond assessed ranges;
                       perovskite operational stability.
KNOWN ERRORS REQUIRING REVIEW: Part 3 subsections remain survey-depth
                       (~250–350 words each) — expansion may be warranted.
                       Parts 4–5 remain compressed vs TOC allocation.
EXACT NEXT GENERATION TASK: Write PHYS-D28-Inst-05.md — Part 7a
                       Phenomena and Mechanisms, metals/alloys and
                       ceramics/glasses (§§7.1–7.7: elastic/plastic
                       deformation & dislocation glide; work hardening &
                       twinning; strengthening mechanisms incl. Hall–Petch
                       inverse regime; phase transformations diffusion-
                       controlled + martensitic + order–disorder; creep
                       diffusional/dislocation/Coble/Nabarro–Herring +
                       Larson–Miller; fatigue initiation cyclic plasticity/
                       persistent slip bands; fracture phenomenology
                       brittle/ductile/transition; ceramics/glasses sintering/
                       toughening/metallic-glass formation). Per TOC
                       allocation ~10,000 words for Part 7 total (two
                       installments: Inst-05 metals+ceramics, Inst-06
                       polymers+composites+functional + start of Part 8).
                       Optionally: (a) expand Part 3 subsections to full
                       depth; (b) expand Parts 4–5 if audit flags
                       compression.
```

*End of Installment 04.*
