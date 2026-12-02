---
title: "PHYSICS DOMAIN 28 — MATERIALS PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D28-materials-physics/installments/PHYS-D28-Inst-08.md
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
actual_word_count: "~7,500 (this installment; cumulative updated in"
---
# PHYSICS DOMAIN 28 — MATERIALS PHYSICS

```
DOCUMENT ID:            PHYS-D28
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          28
DOMAIN TITLE:           Materials Physics
DOCUMENT TYPE:          Treatise (installment series — FINAL)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~7,500 (this installment; cumulative updated in
                        continuity record and 00_metadata.json)
COMPLETION STATUS:      INSTALLMENTS COMPLETE — AUDIT PENDING (all 15
                        parts drafted; independent audit per
                        standards/AUDIT_PROMPT.md is the next stage)
ACADEMIC LEVEL:         Graduate monograph; Parts 11–15 are archival and
                        evaluative — they presuppose Parts 1–10
PREREQUISITE KNOWLEDGE: The full treatise through Part 10, plus standard
                        graduate condensed-matter physics (D26/D27),
                        continuum mechanics (D09), and computational
                        methods (D42)
PRIMARY SUBJECTS:       Comparative analysis of domain boundaries;
                        open problems and research frontiers; reference
                        and technical archive (glossary, equation/symbol
                        indices, constants, conversion tables, property
                        tables, timeline, scientists, databases);
                        critical scientific synthesis; research
                        bibliography and source archive
RELATED DOMAINS:        PHYS-D09, PHYS-D26, PHYS-D27, PHYS-D30, PHYS-D38,
                        PHYS-D39, PHYS-D42, PHYS-D43
MATHEMATICAL REQUIREMENTS: Unit analysis and dimensional checks;
                        comparative quantitative reasoning across
                        materials classes; figure-of-merit arithmetic
                        (ZT, specific capacity, Hall–Petch constants)
EXPERIMENTAL REQUIREMENTS: None new — archive part references the
                        characterization suite of Part 8 (§§8.1–8.10)
PRIMARY SOURCES:        CODATA 2022 [B45]; IUPAC atomic weights [B46];
                        primary discovery literature cited in Part 2
SECONDARY SOURCES:      Full bibliography plan/BIBLIOGRAPHY.md (B01–B53);
                        Tier-2 texts Callister [B22], Shackelford [B23],
                        Askeland & Phulé [B24], Ashby & Jones [B25],
                        Barsoum [B28], Hertzberg [B29], Sperling [B31],
                        Strobl [B32], Gibson & Ashby [B33], Porter &
                        Easterling [B34], Marder [B35], Hull & Bacon [B36],
                        Massalski et al. [B37], Miracle & Senkov [B38],
                        Takeuchi & Inoue [B39], Green et al. [B40],
                        Geim & Novoselov [B41], Curtarolo et al. [B42],
                        Saal et al. [B43], Choudhary et al. [B44];
                        history Smith [B49, B50]; NRC [B51]; Hume-Rothery
                        [B52, B53]
KNOWN LIMITATIONS:      Parts 3–5/8/9–10 compression carried from prior
                        installments; Part 3 remains survey-depth; Part 13
                        archive is a working reference, not exhaustive —
                        property tables give representative values only and
                        every Level-C value requires verification before
                        reuse; bibliography consolidation does not replace
                        the authoritative plan/BIBLIOGRAPHY.md
NEXT INSTALLMENT:       NONE — treatise prose-complete. Next stage:
                        independent audit per standards/AUDIT_PROMPT.md →
                        audit/PHYS-D28_AUDIT.md, then errata/corrections.
```

**Installment:** 08 · **Parts covered:** Part 11 Comparative Analysis &
Scientific Relationships · Part 12 Open Problems & Research Frontiers ·
Part 13 Reference & Technical Archive · Part 14 Critical Scientific
Synthesis · Part 15 Research Bibliography & Source Archive — **FINAL
INSTALLMENT; ALL 15 PARTS NOW DRAFTED** · **Evidence classification:**
Levels A–E marked inline where consequential.

**Contents of this installment:**

- PART 11 — Comparative Analysis: 11.1 the authoritative-home rule;
  11.2 boundaries vs D26, D27, D09, D30, D38, D39, D42, D43; 11.3
  shared principles, analogies, and the analogy-equivalence caution.
- PART 12 — Open Problems & Research Frontiers: 12.1 structure–property
  prediction; 12.2 glass transition and metallic-glass structure; 12.3
  HEAs and complex alloys; 12.4 metastable phases and extreme
  environments; 12.5 functional materials (perovskites, multiferroics,
  2D scale-up, topological); 12.6 informatics and ML potentials.
- PART 13 — Reference & Technical Archive: 13.1 glossary; 13.2 equation
  index; 13.3 symbol index; 13.4 constants and unit conversions;
  13.5 phase-diagram reading guide; 13.6 crystal-structure table;
  13.7 property tables (conditions flagged); 13.8 timeline; 13.9
  scientists; 13.10 databases; 13.11 characterization quick-reference;
  13.12 worked unit-check example.
- PART 14 — Critical Scientific Synthesis: 14.1 intellectual
  achievements; 14.2 strongest verified results; 14.3 limitations;
  14.4 relationship with other sciences; 14.5 likely future development.
- PART 15 — Research Bibliography & Source Archive: 15.1 tier structure
  and usage map; 15.2 annotated consolidation of keys B01–B53;
  15.3 standing verification flags for audit.

---

# PART 11 — COMPARATIVE ANALYSIS & SCIENTIFIC RELATIONSHIPS

*This part does what every preceding part deferred: it fixes this
treatise's intellectual boundaries against its neighbors, identifies
the mathematical structures it shares with the rest of physics, and —
as the directive requires — warns where analogy must not be mistaken for
physical equivalence.*

## 11.1 The authoritative-home rule and why it matters here

Materials physics sits at a junction where the condensed-matter program
(D26, D27) ends and engineering begins. The rule ratified in the corpus
blueprint — that shared material lives in exactly one authoritative
treatise and is referenced elsewhere — is unusually consequential for
D28, because nearly every topic it touches is also owned, at least
partially, by a neighbor. Three consequences follow for how this
treatise should be read:

1. **Depth is asymmetric.** Where D26 owns a quantum-mechanical theory
   (Fermi-liquid breakdown, topological invariants), D28 owns its
   materials-level expression (what the theory predicts for a processable
   solid, what characterization can measure, what performance it buys).
   The two are complementary, not duplicative.
2. **Mechanism vs mechanics.** D09 (continuum mechanics) owns the
   rigorous stress–strain field theory, fracture mechanics, and
   constitutive equations; D28 owns the *microstructural* account —
   dislocations, precipitates, grain boundaries — that supplies the
   parameters those continuum theories require [Level A for the division;
   B29, B30].
3. **Method vs application.** D42 owns the numerical methods (molecular
   dynamics algorithms, DFT formalisms, uncertainty quantification);
   D28 owns which methods answer which materials questions and what their
   outputs mean physically.

## 11.2 Boundary map

The following table is the corpus-required cross-reference map
(blueprint §10). "Primary" means the authoritative home; "reference"
means this treatise cites the neighbor's treatment rather than
re-deriving it.

| Neighbor domain | Shared subject | Authoritative home | D28's role | Primary D28 loci |
|---|---|---|---|---|
| **D26 Condensed Matter Physics** | Many-body theory, magnetism theory, phase transitions, topological phases | D26 for theory | Materials-level phenomenology, processing routes, property ranges, characterization evidence | §§3.5–3.7, §5.2, §7.10, §10.5 |
| **D27 Solid State Physics** | Band theory, phonons, crystal symmetry, quantum defects | D27 for quantum detail | Crystallography working toolkit, defect *statistics* and *engineering consequences*, diffraction practice | §§3.3–3.5, §4.1, §4.6, §8.1 |
| **D09 Continuum Mechanics & Elasticity** | Stress/strain tensors, elasticity, plasticity, fracture mechanics | D09 for field theory | Microstructure–property couplings: Hall–Petch, Orowan, transformation toughening, creep mechanisms | §§5.7–5.9, §7.1–7.7 |
| **D30 Nanophysics & Mesoscopic** | Quantum confinement, mesoscopic transport, surface dominance | D30 for quantum regimes | Thin-film and nanocomposite *materials* science: processing, stability, scalable routes | §10.8 |
| **D38 Biophysics** | Biomolecular structure, membranes, biomechanics | D38 for biological detail | Biomedical *materials*: implants, passivation, biodegradation, drug release | §9.4 |
| **D39 Chemical Physics** | Reaction dynamics, solution chemistry, catalysis | D39 for molecular kinetics | Solid-state and surface reaction *materials*: sintering chemistry, corrosion, catalysis supports | §§6.5, §7.12, §9.3 |
| **D42 Computational Physics** | MD, DFT, Monte Carlo, ML methods, V&V | D42 for methods | Materials-specific workflow: descriptors, CALPHAD+ML hybrids, interatomic potentials, databases | §§4.10, §6.10, §§10.9–10.10 |
| **D43 Applied Physics** | Photonics devices, sensors, NDE, engineering systems | D43 for device engineering | Materials enablers: what material property enables which device class | §9.3, §9.7 |

*Figure 11.1 — Materials physics boundary map (schematic).* A central
circle labeled "D28 Materials Physics" is surrounded by eight labeled
neighborhoods arranged by intimacy: D26/D27 (condensed matter,
sharing crystal and many-body concepts), D09 (mechanics), D30
(nanoscale), D38/D39 (biological/chemical interfaces), D42 (methods),
and D43 (applications). Each spoke is annotated with the shared object
(e.g., D26↔D28: "phase transitions, magnetism"; D09↔D28: "fracture,
plasticity"; D42↔D28: "ML potentials, databases"). A second, outer ring
lists the *non*-neighbors — D33 cosmology, D46 quantum gravity — to make
explicit that materials physics has no research-frontier overlap with
fundamental high-energy or cosmological domains; its frontiers are
engineering-adjacent (Part 12). The figure is a boundary clarification,
not a dependency graph.

Two boundary cases deserve prose rather than table cells.

**D26/D27 vs D28 — the deepest seam.** Solid-state physics (D27) asks:
what do the quantum states of a perfect crystal imply? Materials physics
asks: given that real crystals contain dislocations, grain boundaries,
precipitates, and surfaces, what can be made and how does it perform?
The same equation — say, the band structure of a transition metal — is
a D27 result and, in D28, the *input* to a materials decision: it tells
the engineer whether the metal is a good catalyst support, a magnetic
recording medium, or a poor interconnect. When D28 cites band-structure
results it cites them to D27 and does not re-derive them [Level A for
the division of labor].

**D42 vs D28 — method ownership.** Machine-learning interatomic
potentials illustrate the seam precisely: the *architecture* of a graph
neural network potential is D42 territory; the *materials question* —
does a given potential reproduce the martensitic transformation
hysteresis of NiTi, the stacking-fault energies that control twinning in
magnesium, the grain-boundary energies that control sintering — is D28
turf (§10.10) [Level A].

## 11.3 Shared principles, analogies, and the analogy-equivalence caution

Materials physics shares several *mathematical* structures with
neighboring domains, and the treatise has used them repeatedly:

- **Boltzmann statistics** underlie vacancy concentrations (§4.7),
  Arrhenius kinetics (§4.5), and configurational entropy in glasses and
  HEAs (§6.6, §6.9). These are Level-A mathematical tools shared with
  D07 statistical mechanics; the materials-specific content is the
  *energetics* — defect formation energies, activation barriers — that
  set the exponentials.
- **Landau theory** describes ferroelectric, ferromagnetic, and
  martensitic transitions (§5.12, §6.8, §7.3). The shared mathematics is
  D26 territory; the materials content is which order parameters are
  accessible, switchable, and device-compatible.
- **Diffusion equations** (Fick's laws) govern homogenization,
  Kirkendall shift, sintering, and corrosion (§5.6, §§7.11–7.12, §6.5).
  Same PDE as D08 fluid transport — but the *coefficients* are
  microstructure-dependent, and that dependence is the physics.
- **Fracture and failure** use continuum mechanics (D09) fed by
  microstructural inputs (D28): Griffith's energy criterion is a D09
  result; the materials question is what sets the effective surface
  energy — cleavage plane, crack deflection, transformation zone.

The directive's caution is binding here: **mathematical analogy is not
physical equivalence.** Two instructive near-misses occurred implicitly
in this treatise:

- Treating a metallic glass as "a frozen liquid" is a *kinetic* analogy
  (slow dynamics) that must not be read as structural equivalence —
  glasses are amorphous *solids* below T_g, not viscous fluids (§3.8,
  §7.7; the misconception catalog §3.14 exists precisely for this).
- Treating dislocation glide as viscous flow would misapply the
  continuum analogy: dislocation motion is quantized, thermally
  activated, and obstacle-limited — a particle picture, not a
  constitutive one (§7.1).
- The ferromagnet–superconductor analogy (both broken-symmetry ordered
  phases) is powerful for *classification* but the materials physics —
  domains, hysteresis, coercivity — is specific to each system (§7.10,
  D29 boundary).

Where the analogy fails, the treatise has said so; where it holds as
shared mathematics, it has cited the owning domain. That discipline is
the substantive content of Part 11.

---

# PART 12 — OPEN PROBLEMS & RESEARCH FRONTIERS

*This part consolidates every unresolved question flagged across
Installments 01–08. For each problem: precise statement, current
knowledge, the unresolved aspect, competing explanations, experimental
constraints, theoretical obstacles, possible approaches, resolving
evidence, and classification (established / actively researched /
conjectural / speculative). Classification follows the corpus levels:
established problems are Level A facts awaiting solution; actively
researched are Level B–D; speculative are Level E.*

## 12.1 Predictive structure–property modeling across scales

**Problem.** The treatise's central paradigm — processing sets
structure, structure sets properties — is descriptive, not predictive
at the engineering level. No general theory computes a component's
fatigue life or creep rupture from its processing history without
empirical calibration at each link [Level A for the gap].

**Current knowledge.** Individual links are quantified: Hall–Petch and
precipitation strengthening (§5.7–5.9), sintering kinetics (§6.5),
composite load transfer (§7.9). CALPHAD predicts phase equilibria
reliably where assessed [Level B; B37]; ML surrogates interpolate
properties within training domains [Level B; B44].

**Unresolved aspect.** The *chain* — processing → microstructure →
properties → performance — accumulates error at every link, and the
errors are correlated in ways no current model captures. Process
simulations (casting, welding, AM) predict microstructure
statistically, not instance-wise.

**Competing explanations / obstacles.** The obstacle is not a missing
law but missing *state variables*: microstructure is high-dimensional
and current descriptors (grain size, texture, phase fractions) are
projections that discard information relevant to properties like
fatigue and fracture [Level C].

**Approaches.** ICME (integrated computational materials engineering)
frameworks; generative microstructure models; physics-informed ML
[Level D–E for full automation claims]. **Resolving evidence:** blind
prediction competitions (e.g., property prediction on unseen
processing routes) and certified uncertainty quantification [Level D].
**Classification:** actively researched (Level C–D).

## 12.2 Glass transition and metallic-glass structure

**Problem.** Two linked problems. (a) What is the microscopic theory of
the glass transition — the 16-decade slowdown of relaxation at T_g with
no thermodynamic singularity detected? (b) What is the atomic structure
of metallic glasses — dense random packing, paracrystalline, or
something else? [Level B for the problems' existence; D for details]

**Current knowledge.** Free-volume, configurational-entropy
(Adam–Gibbs), and mode-coupling theories each capture part of the
phenomenology (§6.6); Takeuchi–Inoue criteria predict glass-forming
ability empirically [B39]; metallic glasses form at critical cooling
rates spanning ~10⁶ K/s (splat) to ~1 K/s (bulk) [Level B].

**Unresolved aspect.** No theory unifies the kinetic and thermodynamic
signatures; mode-coupling fails below ~1.2 T_g; Adam–Gibbs requires an
unmeasured configurational entropy. For metallic glasses, diffraction
shows only pair correlations; the three-dimensional structure is
inferred, not imaged [Level B].

**Competing explanations.** RFOT (random first-order transition)
theory vs. kinetically constrained models vs. facilitation pictures —
an active theoretical debate [Level D]. Structural models: dense
random packing vs. paracrystalline (medium-range order) vs.
polyhedral-cluster packing [Level D].

**Experimental constraints.** Atomic-resolution imaging of metallic
glasses is limited by beam damage and lack of long-range order;
synchrotron PDF gives only pair statistics [Level B].

**Approaches.** Fluctuation electron microscopy, 4D-STEM (Part 8),
machine-learned structural descriptors, ultrafast calorimetry
(§8.6) [Level D]. **Resolving evidence:** direct measurement of the
putative mosaic length scale in RFOT, or atomic-scale structural
reconstruction validated across probe types [Level D].
**Classification:** actively researched (Level C–D); the "ideal glass"
question is conjectural.

## 12.3 High-entropy and complex concentrated alloys

**Problem.** Do the "four core effects" — high-entropy stabilization,
sluggish diffusion, severe lattice distortion, cocktail effect —
constitute a new alloying paradigm, or are HEAs best understood as
concentrated solid solutions within classical metallurgy? [Level B
for the debate; Miracle & Senkov B38 is the critical reference]

**Current knowledge.** ~hundreds of HEAs characterized; phase
prediction remains unreliable; many "single-phase" HEAs contain
nanoprecipitates at length scales below routine detection (§10.2).
Takeuchi–Inoue criteria work for metallic glasses, not HEAs [B39].

**Unresolved aspect.** Whether configurational entropy stabilizes
phases against competing intermetallics at service temperatures —
the entropy contribution TΔS_conf must be weighed against enthalpy,
and ΔH_mix is often positive enough to defeat it [Level B].

**Competing explanations.** Entropy-stabilization vs.
enthalpy-driven compound formation vs. sluggish-kinetic trapping
(failure to reach equilibrium) [Level D].

**Approaches.** CALPHAD with assessed HEA databases, atom-probe
tomography (3D chemistry at nm scale, §8.8), high-throughput synthesis
(§8.10), and ML phase predictors [Level D]. **Resolving evidence:**
long-term aging studies showing entropy-stabilized phases resist
decomposition that enthalpy alone would predict [Level D].
**Classification:** actively researched; the "paradigm" claim is
conjectural (Level D).

## 12.4 Metastable phases and extreme environments

**Problem.** Three sub-problems. (a) Can metastable phases — martensite,
GP zones, quasicrystals, supersaturated solid solutions — be designed
*deliberately* rather than arrested accidentally? (b) How do materials
behave at fusion-reactor first walls, hypersonic leading edges, and
cryogenic service where no database exists? (c) What is the mechanism
of hydrogen embrittlement — HEDE (hydrogen-enhanced decohesion) vs.
HELP (hydrogen-enhanced localized plasticity)? [Level B for the
problems; D for the mechanism debate]

**Current knowledge.** Non-equilibrium processing routes are mapped
(§10.6); radiation damage (void swelling, embrittlement) is
characterized phenomenologically (§10.7); hydrogen embrittlement is
documented in high-strength steels and titanium alloys [Level B].

**Unresolved aspect.** Metastable-phase lifetimes are set by
kinetics that are themselves structure-dependent — a moving target.
Fusion materials must survive ~14 MeV neutron damage, tritium
retention, and plasma-facing heat loads simultaneously; no material
has been qualified for DEMO-class service [Level C]. The HEDE/HELP
distinction matters because mitigation strategies differ [Level D].

**Approaches.** In-situ irradiation (ion beams, §8.10), accelerated
testing with mechanism-based extrapolation, operando hydrogen
charging, multiscale irradiation models [Level D]. **Resolving
evidence:** direct observation of hydrogen at crack tips
(atom-probe/isotope tracing) and DEMO-relevant materials data
[Level D]. **Classification:** actively researched (Level C–D);
fusion qualification is established-need but evidence-poor.

## 12.5 Functional materials frontiers

**Problem.** Five fronts, each with a specific bottleneck: (a) halide
perovskite solar cells — efficiency >26% demonstrated [B40] but
operational stability unproven; (b) multiferroics — magnetoelectric
coupling too weak for devices; (c) 2D materials — no wafer-scale
single-crystal growth for TMDs/MXenes; (d) topological materials —
crystal quality limits transport signatures; (e) thermoelectrics —
ZT trade-off (§7.10.4) unsolved at scale [Level B for bottlenecks].

**Current knowledge.** Perovskite degradation is mapped to ion
migration, moisture, and UV; encapsulation helps but adds cost
[Level B; B40]. Multiferroic single-phase materials exist
(BiFeO₃-class) but coupling is weak; composite approaches
(particulate, laminate) amplify at interfaces [Level B]. 2D synthesis
yields high-quality mm-scale crystals; wafer-scale remains elusive
[Level B; B41, B17].

**Unresolved aspect.** Whether perovskites can reach 25-year
operational lifetimes; whether multiferroic coupling can reach
technologically useful values; whether 2D materials can be grown
uniformly at 300 mm scale; whether topological surface states survive
realistic disorder [Level C–D].

**Approaches.** Composition engineering, interfacial engineering,
encapsulation, CVD growth optimization, strain engineering, and
high-throughput screening [Level D]. **Resolving evidence:**
IEC-standard perovskite durability data, wafer-scale 2D devices with
uniform properties, room-temperature multiferroic switching
[Level D]. **Classification:** actively researched (Level B–D).

## 12.6 Materials informatics and ML interatomic potentials

**Problem.** ML-driven materials discovery produces candidates faster
than they can be synthesized and validated — the "synthesizability
gap" — and MLIPs trained on one chemistry transfer poorly to another
[Level B for the problem].

**Current knowledge.** Materials Project/AFLOW/OQMD/JARVIS provide
~10⁵–10⁶ computed structures [B18, B42, B43, B44]; MLIPs (GAP, MTP,
MACE, NequIP) reach near-DFT accuracy on trained systems (§10.10);
generative models propose novel compositions [Level B].

**Unresolved aspect.** Predicted-stable materials may be
kinetically inaccessible; predicted properties may fail outside
training distributions; foundation models generalize less than
advertised [Level C–D].

**Approaches.** Active learning with experimental feedback, physics-
informed constraints, uncertainty quantification, autonomous labs
(§10.9) [Level D]. **Resolving evidence:** experimental synthesis and
characterization of a statistically significant fraction of ML-
predicted candidates, with documented success rates [Level D].
**Classification:** actively researched (Level C–D); the "autonomous
discovery" vision is conjectural (Level D–E).

## 12.7 Consolidated frontier table

| # | Problem | Class | Evidence level | Key uncertainty |
|---|---------|-------|---------------|-----------------|
| 1 | Predictive structure–property chain | Active | C–D | State-variable sufficiency |
| 2 | Glass-transition microscopic theory | Active | C–D | RFOT vs kinetic vs facilitation |
| 3 | Metallic-glass atomic structure | Active | C–D | 3D reconstruction |
| 4 | HEA core-effects validity | Active | B–D | Entropy vs enthalpy |
| 5 | Metastable-phase design | Active | C | Lifetime prediction |
| 6 | Fusion first-wall qualification | Established-need | C | No DEMO data |
| 7 | Hydrogen embrittlement mechanism | Active | D | HEDE vs HELP |
| 8 | Perovskite operational stability | Active | B–C | 25-year lifetime |
| 9 | Multiferroic coupling strength | Active | B–D | Device-usable values |
| 10 | 2D wafer-scale growth | Active | B–C | Uniformity at 300 mm |
| 11 | Topological-material quality | Active | B–C | Disorder tolerance |
| 12 | MLIP transferability | Active | C–D | Out-of-distribution |
| 13 | Synthesizability gap | Active | C–D | Prediction→synthesis rate |
| 14 | Hall–Petch inverse regime | Active | C | Softening mechanism |
| 15 | Quasicrystal electronic states | Active | C–D | Critical vs localized |

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE

*This part is the working reference. It consolidates definitions,
equations, symbols, constants, conversion tables, reading guides, and
property tables accumulated across Parts 1–10. Every numerical value
carries units and an evidence flag; Level-C values are representative,
not certified.*

## 13.1 Glossary (condensed)

*Grouped by theme; full definitions in the cited sections. ~200 terms
compressed to one-line entries.*

**Structure & bonding:** structure hierarchy (§3.1); metallic/ionic/
covalent/van der Waals/hydrogen bonding (§3.2); Bravais lattice (§4.1);
close packing FCC/HCP/BCC (§3.3); coordination number; Pauling rules
(§6.1); radius-ratio rule; structure types (NaCl, CsCl, zinc blende,
perovskite, spinel, fluorite, corundum); interstitial vs substitutional
solid solution; Hume-Rothery rules (§2.6, §6.1); electron concentration.

**Defects:** vacancy (§4.7); interstitial; Frenkel pair; Schottky pair;
dislocation (edge/screw/mixed) (§3.5); Burgers vector; dislocation
density; grain boundary; twin; stacking fault; precipitate; GP zone;
Kirkendall porosity (§7.11); void swelling (§10.7); radiation-induced
solute clusters.

**Phases & transformations:** phase vs microconstituent (§3.6);
solid solution; intermetallic compound; line compound; eutectic;
eutectoid; peritectic; monotectic; invariant point; tie-line; lever
rule; Scheil solidification; martensite; bainite; pearlite; retained
austenite; order–disorder; Avrami kinetics (§7.8); TTT/CCT diagrams;
Widmanstätten; spinodal decomposition; miscibility gap; congruent vs
incongruent melting.

**Mechanical properties:** yield strength; ultimate tensile strength;
hardness (Vickers/Knoop); toughness (K_IC); ductility (% elongation/
reduction of area); fatigue limit/endurance; creep; stress relaxation;
DBTT; cleavage; microvoid coalescence; work hardening; recovery;
recrystallization; Hall–Petch; Orowan strengthening; solid-solution
strengthening; precipitation strengthening; transformation toughening;
crack bridging; fiber pullout.

**Thermal & transport:** glass transition T_g; melting T_m; WLF
shift factor; VFT equation; fragility; Kauzmann temperature; specific
heat; thermal expansion; thermal conductivity; diffusivity D; activation
energy Q; Arrhenius behavior; Fick's laws; Kirkendall effect; grain-
boundary vs lattice diffusion; Coble creep; Nabarro–Herring creep;
Larson–Miller parameter; ZT figure of merit; Seebeck coefficient;
electrical conductivity σ; thermal conductivity κ.

**Functional properties:** piezoelectric coefficient d_ijk;
ferroelectric polarization P; coercive field E_c; remanent
polarization P_r; Curie temperature; pyroelectric coefficient;
magnetostriction; magnetocaloric effect; superconducting T_c
(cross-ref D29); thermoelectric figure of merit ZT; photovoltaic
band gap E_g; photocatalytic activity; shape-memory effect;
magnetorheological effect; self-healing efficiency.

**Processing:** casting; wrought processing; powder metallurgy; sintering
(viscous flow, grain-boundary, lattice, surface diffusion);
rapid solidification; severe plastic deformation (ECAP, HPT);
additive manufacturing; welding; heat treatment (annealing,
quenching, tempering, aging); electroplating; physical/chemical vapor
deposition (PVD/CVD); sputtering; ion implantation; irradiation.

**Characterization:** XRD; Rietveld refinement; neutron diffraction;
TEM/STEM; SEM/EDS; AFM/STM; XPS; AES; SIMS; LEED; Raman; IR;
UV-Vis; fluorescence; Mössbauer; SAXS/WAXS; PDF; GISAXS; DSC; DTA;
TGA; dilatometry; tensile test; hardness test; Charpy impact; fatigue
test; creep test; X-ray CT; atom probe tomography; 4D-STEM; EBSD.

**Informatic/advanced:** CALPHAD; Materials Project; AFLOW; OQMD;
JARVIS; NOMAD; SpringerMaterials; descriptor; generative model;
machine-learning interatomic potential (MLIP); GAP; MTP; MACE;
NequIP; active learning; uncertainty quantification; autonomous lab;
high-entropy alloy; refractory HEA; complex concentrated alloy;
metallic glass; quasicrystal; 2D material; MXene; TMD; halide
perovskite; multiferroic; topological material.

## 13.2 Equation index (consolidated E-numbering)

*Primary equations cited across installments; full derivations in cited
sections. E-numbers are corpus-stable within this treatise.*

| Eq | Name | Expression | Defined |
|----|------|------------|---------|
| E1 | Bragg's law | nλ = 2d sinθ | §5.1 |
| E2 | Structure factor | F_hkl = Σf_j exp[2πi(hx_j+ky_j+lz_j)] | §4.6 |
| E3 | Gibbs phase rule | F = C − P + 2 (condensed: F = C − P + 1) | §5.2 |
| E4 | Lever rule | f_α = (C_β−C₀)/(C_β−C_α) | §5.3 |
| E5 | Scheil equation | C_L = C₀ f_L^(k−1) | §5.3 |
| E6 | Ostwald–Freundlich | ln(C_r/C_∞) = 2γV_m/(rRT) | §5.4 |
| E7 | Clausius–Clapeyron | dP/dT = ΔH/(TΔV) | §5.4 |
| E8 | Raoult/Henry + regular solution | ΔG_mix = RTΣX_i lnX_i + ΩX_AX_B | §5.5 |
| E9 | Fick's 1st/2nd laws | J = −D∇C; ∂C/∂t = D∇²C | §5.6 |
| E10 | Arrhenius diffusion | D = D₀ exp(−Q/RT) | §5.6 |
| E11 | Vacancy concentration | n_v/N ≈ exp(−E_v/k_BT) | §4.7 |
| E12 | Hall–Petch | σ_y = σ₀ + k_y d^(−1/2) | §5.7 |
| E13 | Solid-solution strengthening | Δτ ∝ c^{2/3} (Fleischer/Labusch) | §5.8 |
| E14 | Orowan bypass | τ = αGb/λ; τ = αGb√ρ | §5.9 |
| E15 | Rule of mixtures | σ_c = fσ_f + (1−f)σ_m | §5.10 |
| E16 | Halpin–Tsai | η-dependent short-fiber modulus | §5.10 |
| E17 | WLF equation | log a_T = −C1(T−T_ref)/(C2+T−T_ref) | §5.11 |
| E18 | VFT equation | τ = τ₀ exp[B/(T−T₀)] | §5.11 |
| E19 | Piezoelectric constitutive | P_i = d_ijk σ_jk | §5.12 |
| E20 | Ferroelectric Landau | G = G₀ + aP² + bP⁴ | §6.8 |
| E21 | Thermoelectric figure of merit | ZT = S²σT/κ | §5.12 |
| E22 | Nucleation rate | İ = İ₀ exp(−ΔG*/k_BT); ΔG* = 16πγ³/3ΔG_v² | §4.5 |
| E23 | Flory–Huggins | ΔG_mix = RT[φ_p lnφ_p/N + φ_s lnφ_s + χφ_pφ_s] | §4.8 |
| E24 | Polymer Avrami | f(t) = 1 − exp(−Ktⁿ) | §7.8 |
| E25 | Phantom-network modulus | G = ν_e k_B T | §7.8 |
| E26 | Voigt/Reuss bounds | σ_V ≥ σ_c ≥ σ_R | §6.7 |
| E27 | Hashin–Shtrikman bounds | tighter composite bounds | §6.7 |
| E28 | Composite critical length | l_c = σ_f d/(2τ_i) | §7.9 |
| E29 | Gibson–Ashby scaling | E*/E_s ≈ (ρ*/ρ_s)² (bending) or ≈ ρ*/ρ_s (stretching) | §7.9 |
| E30 | Kirkendall marker velocity | v = (D_A−D_B)(dc_A/dx)/c₀ | §7.11 |
| E31 | Effective diffusivity | D_eff = (1−f_gb)D_lat + f_gb D_gb + f_d D_d | §7.11 |
| E32 | Case depth | x ≈ 2√(Dt) | §7.11 |
| E33 | Young wetting | γ_SV = γ_SL + γ_LV cosθ | §7.12 |
| E34 | Work of adhesion | W = γ₁ + γ₂ − γ₁₂ | §7.12 |
| E35 | Faraday corrosion rate | dm/dt = i_corr M/(nF) | §7.12 |
| E36 | Battery theoretical capacity | Q = F/(3.6·M) | §9.2 |
| E37 | TBC heat flux | q = kΔT/L | §9.6 |
| E38 | Configurational entropy | ΔS_conf = RΣx_i ln x_i | §6.9 |
| E39 | Takeuchi–Inoue parameters | λ = D_T/(uΔT); δ; ΔH_mix; Ω = T_mΔS_mix/ΔH_mix | §6.9 |
| E40 | Shear-lag load transfer | σ_f(x) ≈ σ_f[1 − exp(−x/δ)] form | §7.9 |

## 13.3 Symbol index (selected)

| Symbol | Meaning | Units | Defined |
|--------|---------|-------|---------|
| a | Lattice parameter | m (or Å) | §4.1 |
| C | Number of components; also concentration | —; mol/m³ or wt% | §5.2 |
| d | Grain diameter; also interplanar spacing; piezo coefficient | m or nm; m; C/N | §§5.1,5.7,5.12 |
| D | Diffusion coefficient; also dose | m²/s; dpa | §5.6 |
| D₀ | Diffusion pre-exponential | m²/s | §5.6 |
| E | Young's modulus; also energy; electric field | Pa; J; V/m | §5.10 |
| E_g | Band gap | J or eV | §9.3 |
| F | Helmholtz/Gibbs free energy; also Faraday constant | J/mol; C/mol | §§4.3,13.4 |
| f | Volume/mass fraction | — | §5.3 |
| G | Shear modulus; Gibbs free energy; also shear modulus of composite | Pa; J/mol | §5.9 |
| k_B | Boltzmann constant | J/K | §4.7 |
| k_y | Hall–Petch slope | MPa·m^{1/2} | §5.7 |
| K_IC | Fracture toughness | Pa·m^{1/2} | §7.6 |
| l_c | Critical fiber length | m | §7.9 |
| M | Molar mass | kg/mol | §9.2 |
| n | Diffraction order; also electrons transferred; Avrami exponent | — | §5.1 |
| N_A | Avogadro constant | mol⁻¹ | §13.4 |
| P | Number of phases; also polarization | —; C/m² | §5.2 |
| Q | Activation energy; also charge capacity | J/mol; Ah or C | §§5.6,9.2 |
| R | Gas constant | J mol⁻¹ K⁻¹ | §13.4 |
| S | Seebeck coefficient; also entropy | V/K; J mol⁻¹ K⁻¹ | §7.10 |
| σ | Stress; also electrical conductivity | Pa; S/m | §5.7 |
| T_g | Glass transition temperature | K or °C | §5.11 |
| T_m | Melting temperature | K or °C | §3.6 |
| v | Marker velocity; also velocity | m/s | §7.11 |
| x | Case depth; mole/atom fraction; also position | m; — | §7.11 |
| ZT | Thermoelectric figure of merit | — | §5.12 |
| γ | Surface energy | J/m² | §5.4 |
| ΔG | Gibbs free energy change | J/mol | §5.4 |
| ε | Strain | — | §7.1 |
| λ | Thermal conductivity; also Takeuchi parameter | W m⁻¹ K⁻¹; — | §7.10 |
| μ | Chemical potential; also shear modulus | J/mol; Pa | §4.3 |
| ν_e | Effective chain density | m⁻³ | §7.8 |
| ρ | Density; also dislocation density | kg/m³; m⁻² | §5.9 |
| τ | Shear stress; also relaxation time | Pa; s | §5.9 |
| χ | Flory–Huggins interaction parameter | — | §4.8 |
| ω | Angular frequency; also solid angle | rad/s; sr | §8.6 |
| Ω | Regular-solution parameter; also Takeuchi Ω | J/mol; — | §5.5 |
| ΔH_mix | Enthalpy of mixing | J/mol | §6.9 |

## 13.4 Constants and unit conversions

**CODATA 2022 exact values** [B45]:

- Speed of light c = 299,792,458 m/s (exact)
- Planck constant h = 6.62607015×10⁻³⁴ J·s (exact)
- Elementary charge e = 1.602176634×10⁻¹⁹ C (exact)
- Boltzmann constant k_B = 1.380649×10⁻²³ J/K (exact)
- Avogadro constant N_A = 6.02214076×10²³ mol⁻¹ (exact)
- Gas constant R = k_B N_A = 8.314462618… J mol⁻¹ K⁻¹ (exact)
- Faraday constant F = eN_A = 96,485.33212… C/mol (exact)
- Vacuum permeability μ₀ = 4π×10⁻⁷ N/A² (pre-2019; post-2019 measured,
  ≈1.25663706212×10⁻⁶ N/A²)
- Gravitational constant G = 6.67430×10⁻¹¹ m³ kg⁻¹ s⁻² (measured)

**IUPAC standard atomic weights** [B46] used in this treatise:

- Li = 6.94(1) g/mol; C = 12.011(2) g/mol; O = 15.999(3) g/mol;
  Al = 26.982 g/mol; Si = 28.085 g/mol; Ti = 47.867 g/mol;
  Fe = 55.845 g/mol; Co = 58.933194 g/mol; Ni = 58.6934 g/mol;
  Cu = 63.546(3) g/mol; Zn = 65.38 g/mol; Zr = 91.224 g/mol;
  Nb = 92.90637 g/mol; Mo = 95.95 g/mol; Ag = 107.8682 g/mol;
  Sn = 118.710 g/mol; W = 183.84 g/mol; Pb = 207.2 g/mol; U = 238.02891 g/mol.

**Common unit conversions (materials context):**

| From | To | Factor |
|------|-----|--------|
| 1 Å (ångström) | 10⁻¹⁰ m | ×1e-10 |
| 1 GPa | 10³ MPa = 10⁹ Pa | ×1e9 |
| 1 MPa·m^{1/2} | Pa·m^{1/2} | ×1e6 |
| 1 J/mol | 1 kJ/mol | ×1e-3 |
| 1 eV/atom | 96.485 kJ/mol | ×96.485 |
| 1 wt% | 10 g/kg = 10,000 ppm (mass) | ×10 |
| 1 at% (dilute in host) | ≈ (at% × M_host)/M_solute wt% | composition-dependent |
| 1 Ah/kg | 3.6 MJ/kg (if V=1 V) | ×3.6 |
| 1 mAh/g | 1 Ah/kg | = |
| 1 W/m·K | 1 J s⁻¹ m⁻¹ K⁻¹ | = |
| 1 S/m | 1 (Ω·m)⁻¹ | = |
| 1 dpa (displacements per atom) | NRT dose unit | = |
| 1 K/s cooling rate | °C/s | = (ΔT same) |

**Worked example — unit-checked property estimate (§13.12):**
Hall–Petch estimate for a fine-grained low-carbon steel.

- Given: σ₀ ≈ 150 MPa, k_y ≈ 0.60 MPa·m^{1/2} (Level C —
  representative ferritic-steel constants; verify per grade),
  grain diameter d = 10 µm = 1.0×10⁻⁵ m.
- Required: yield strength σ_y.
- Governing: σ_y = σ₀ + k_y d^(−1/2) [E12, §5.7].
- Unit check: d^(−1/2) has units m^(−1/2); k_y [MPa·m^{1/2}] ×
  m^(−1/2) = MPa. ✓
- Substitution: d^(−1/2) = (1.0×10⁻⁵)^(−1/2) = 1/(3.162×10⁻³)
  = 316.2 m^(−1/2).
- Calculation: σ_y = 150 + 0.60 × 316.2 = 150 + 189.7 ≈ **340 MPa**.
- Interpretation: a 10 µm grain size roughly doubles the yield strength
  over the σ₀ baseline; this is the Level-A mechanism operating with
  Level-C constants — the *structure* of the answer is established,
  the *number* is grade-dependent.

*Figure 13.1 — Phase-diagram reading guide (schematic).* A generic
binary eutectic phase diagram with labeled axes (T vs composition,
wt% or at%), the liquidus/solidus curves, the eutectic isotherm and
invariant point, the α and β single-phase fields, the α+L and α+β
two-phase fields, a tie-line at T_e showing lever-rule endpoints C_α
and C_L, and an arrow indicating a Scheil (non-equilibrium)
solidification path diverging from equilibrium. Annotations identify:
(1) lever rule application, (2) eutectic arrest, (3) Scheil liquid
enrichment path. The figure is a reading guide for §13.5 and §5.3 —
it does not depict a specific alloy.

## 13.5 Phase-diagram reading guide

*Quick reference for interpreting any binary diagram in this treatise.*

1. **Axes:** temperature (K or °C) vs composition (atom% or wt% —
   always check which; conversion requires molar masses, §13.4).
2. **Single-phase fields:** labeled α (solvent-rich), β (solute-rich),
   L (liquid), γ, δ etc. Inside a single-phase field, composition =
   overall composition at any T below solidus.
3. **Two-phase fields:** tie-lines are horizontal (isothermal); the
   endpoints give the compositions of the coexisting phases. Lever
   rule [E4] gives phase fractions.
4. **Invariant points:** eutectic (L → α+β, cooling), eutectoid
   (γ → α+β, solid-state), peritectic (L+α → β), monotectic
   (L₁ → L₂+α). At the invariant T, F = 0 for condensed systems
   [E3].
5. **Non-equilibrium:** Scheil [E5] assumes no solid-state diffusion
   and complete liquid mixing — gives maximum solute enrichment and
   predicts eutectic constituent even in hypoeutectic alloys.
6. **Ternary:** composition triangle replaces binary axis; univariant
   lines replace invariant points; isothermal sections are the
   practical tool.
7. **Pressure axis:** the full F = C − P + 2 includes P; condensed
   F = C − P + 1 assumes P fixed. High-pressure phases (e.g., in Earth's
   mantle, §10.7) require the full form.

## 13.6 Crystal-structure quick table

| Structure | Prototype | Lattice | Coordination | Examples | § |
|-----------|-----------|---------|--------------|----------|---|
| FCC | Cu | cubic, a≈3.615 Å (Cu) | 12 | Cu, Al, Ni, Au, γ-Fe, austenitic SS | §3.3 |
| HCP | Mg | hexagonal, c/a≈1.633 ideal | 12 | Mg, Ti (α), Zn, Co | §3.3 |
| BCC | W | cubic, a≈3.165 Å (W) | 8 | Fe (α), W, Mo, Cr, V, Nb, Ta | §3.3 |
| Diamond cubic | C | cubic, a≈3.567 Å | 4 | Si, Ge, diamond | §3.3 |
| Rocksalt (NaCl) | NaCl | cubic | 6:6 | NaCl, MgO, TiO (rocksalt), NiO | §6.1 |
| CsCl | CsCl | cubic | 8:8 | CsCl, β-brass (CuZn) | §6.1 |
| Zinc blende | ZnS | cubic (fcc-based) | 4:4 | ZnS, GaAs, InP, SiC(3C) | §6.1 |
| Wurtzite | ZnS | hexagonal | 4:4 | ZnO, GaN, SiC(6H) | §6.1 |
| Perovskite (ABO₃) | CaTiO₃ | cubic (distorted variants) | 12:6:6 | BaTiO₃, SrTiO₃, halide perovskites | §6.1 |
| Spinel (AB₂O₄) | MgAl₂O₄ | cubic | mixed | MgAl₂O₄, Fe₃O₄, MnZn ferrites | §6.1 |
| Fluorite (CaF₂) | CaF₂ | cubic | 8:4 | CaF₂, UO₂, ThO₂, YSZ | §6.1 |
| Corundum (α-Al₂O₃) | Al₂O₃ | hexagonal/rhombohedral | 6:4 | Al₂O₃, Cr₂O₃, Fe₂O₃(α) | §6.1 |

*Note: lattice parameters are representative (Level B); verify per
material and temperature — thermal expansion shifts them.*

## 13.7 Property tables (representative values — Level C unless noted)

**Structural metals:**

| Material | σ_y (MPa) | σ_UTS (MPa) | E (GPa) | ρ (g/cm³) | Notes |
|----------|-----------|-------------|---------|-----------|-------|
| Low-carbon steel (ferritic) | ~250–350 | ~400–500 | ~200 | ~7.85 | Hall–Petch controlled, §5.7 |
| Austenitic stainless (304) | ~200–300 | ~500–700 | ~193 | ~8.0 | fcc, work-hardening |
| Al 6061-T6 | ~275 | ~310 | ~69 | ~2.70 | precipitation-strengthened, §9.1 |
| Ti-6Al-4V | ~880–1100 | ~950–1100 | ~114 | ~4.43 | α/β alloy, §9.1 |
| Ni superalloy (γ′-strengthened) | ~800–1100 | ~1200–1400 | ~200 | ~8.2 | creep-limited, §9.1 |

**Functional materials:**

| Material | Property | Value | Conditions | Level |
|----------|----------|-------|------------|-------|
| PZT-5A | d₃₃ | ~370 pC/N | room T, poled | B–C |
| BaTiO₃ | P_r | ~0.25 C/m² | room T, ceramic | B–C |
| NiTi | recoverable strain | ~4–8% | pseudoelastic, §9.5 | C |
| Bi₂Te₃ | ZT (max) | ~1.0 (bulk) | ~300 K | B–C |
| Si (c-Si) | band gap E_g | 1.12 eV | 300 K | A |
| MAPbI₃ | band gap E_g | ~1.5 eV | room T, §10.5 | B–C |

**Ceramics/glasses:**

| Material | Property | Value | Conditions | Level |
|----------|----------|-------|------------|-------|
| Al₂O₃ | K_IC | ~4–5 MPa·m^{1/2} | single crystal | B |
| Si₃N₄ | K_IC | ~5–7 MPa·m^{1/2} | dense ceramic | B–C |
| YSZ | thermal conductivity k | 1–2.5 W/m·K | 1000 °C, §9.6 | C |
| Vitreous silica | T_g | ~1200 °C | — | B |
| Zr-based BMG | critical casting thickness | ~10–50 mm | §10.3 | C |

*All property values are representative (Level C) unless noted; they
are for orientation, not design. Design requires certified data per
standard (ASTM/ISO) and per condition.*

## 13.8 Historical timeline (condensed)

- **~3000 BCE:** Bronze age — Cu–Sn alloys; iron working begins.
- **~1200 BCE:** Damascus/wootz steel (lost technology, §2.1).
- **1740:** Benjamin Huntsman — crucible steel.
- **1784:** Cort puddling process.
- **1828:** Berzelius — modern chemical nomenclature.
- **1856:** Bessemer converter [B02].
- **1863–64:** Sorby metallography [B20].
- **1886:** Hall & Héroult aluminum patents [B03].
- **1890s:** Roberts-Austen diffusion measurements [B21].
- **1897:** Ostwald's rule of stages [B19].
- **1906:** Wilm age hardening [B04].
- **1934:** Orowan/Taylor/Polanyi dislocation theory [B08, B09].
- **1938:** Guinier–Preston GP zones [B05].
- **1951–53:** Hall–Petch [B06, B07].
- **1958:** Turnbull–Klement glass formation [B10].
- **1960:** Duwez splat-quenched metallic glass [B11].
- **1960–63:** Smith's history volumes [B49, B50].
- **1974:** NRC materials science survey [B51].
- **1982–84:** Shechtman quasicrystals [B12].
- **1986:** Nobel Prize — Dehmelt/Paul/Paul (ion trap; context only).
- **2004–05:** Graphene isolation [B15].
- **2004:** HEAs (Yeh, Cantor) [B13, B14].
- **2009:** Perovskite solar cell [B16].
- **2010:** Nobel Prize — Geim & Novoselov (graphene).
- **2011:** Nobel Prize — Shechtman (quasicrystals).
- **2011:** MXenes [B17].
- **2013–20:** Materials Project, AFLOW, OQMD, JARVIS [B18, B42–B44].
- **2017:** Miracle & Senkov HEA critical review [B38].
- **2026-11-24:** This treatise's research cutoff.

## 13.9 Key scientists (condensed)

| Scientist | Contribution | § |
|-----------|-------------|---|
| Archimedes-era craftsmen | Early metals, bronze, iron | §2.1 |
| Benjamin Huntsman | Crucible steel (1740) | §2.3 |
| Henry Bessemer | Bessemer converter (1856) | §2.4 |
| Charles Hall / Paul Héroult | Electrolytic aluminum (1886) | §2.4 |
| William Roberts-Austen | Diffusion in metals | §2.5 |
| Josiah Willard Gibbs | Phase rule (1876–78) | §2.5 |
| Wilhelm Ostwald | Crystallization rule, catalysis | §2.5 |
| William Hume-Rothery | Solid-solution rules | §2.6 |
| Alfred Wilm | Age hardening (1906) | §2.6 |
| Alan Guinier / G. D. Preston | GP zones (1938) | §2.6 |
| Egon Orowan / G. I. Taylor / M. Polanyi | Dislocation theory (1934) | §2.6 |
| E. O. Hall / N. J. Petch | Hall–Petch (1951–53) | §2.6 |
| David Turnbull / W. Klement | Glass formation (1958) | §2.8 |
| Pol Duwez | Splat quenching (1960) | §2.8 |
| Dan Shechtman | Quasicrystals (1982) | §2.9 |
| Jien-Wei Yeh / Brian Cantor | HEAs (2004) | §2.10 |
| Andre Geim / Konstantin Novoselov | Graphene (2004) | §2.11 |
| Akihiro Kojima / Tsutomu Miyasaka | Perovskite PV (2009) | §2.12 |
| Michael Naguib / Yury Gogotsi | MXenes (2011) | §2.11 |
| Gerbrand Ceder / Anubhav Jain | Materials Project (2013) | §2.13 |
| Stefano Curtarolo | AFLOW | §2.13 |
| Dane Morgan / others | OQMD | §2.13 |
| Kamal Choudhary et al. | JARVIS | §2.13 |
| D. B. Miracle / O. N. Senkov | HEA critical review | §10.2 |
| Akihisa Takeuchi / Akihiro Inoue | Glass-forming criteria | §6.9 |

## 13.10 Databases and archives

| Database | Contents | Citation |
|----------|----------|----------|
| Materials Project | DFT-computed properties, structures | [B47] |
| AFLOW | High-throughput DFT, prototypes | [B42] |
| OQMD | Open quantum materials database | [B43] |
| NOMAD | Repository for simulation data | [B48] |
| JARVIS | DFT + ML tools, properties | [B44] |
| SpringerMaterials | Experimental property data | — |
| ASM International | Alloy phase diagrams, properties | — |
| CODATA | Physical constants | [B45] |
| IUPAC/CIAAW | Atomic weights | [B46] |

## 13.11 Characterization quick-reference

| Technique | Probe | Information | Spatial resolution | § |
|-----------|-------|-------------|--------------------|---|
| XRD | X-rays | Crystal structure, phase ID | ~µm (bulk avg) | §8.1 |
| Rietveld | X-rays | Quantitative phase fractions | bulk | §8.1 |
| Neutron diffraction | neutrons | Light elements, magnetic | ~µm | §8.1 |
| TEM/STEM | electrons | Structure, defects, EDS | <0.1 nm | §8.2 |
| SEM/EDS | electrons | Morphology, composition | ~nm (EDS ~µm) | §8.2 |
| AFM/STM | probe tip | Surface topography, electronic | <1 nm | §8.3 |
| XPS | X-rays | Surface chemistry, bonding | ~10 nm depth | §8.3 |
| SIMS | ions | Trace elements, depth profile | ~nm lateral | §8.3 |
| Raman | laser | Vibrational modes, phases | ~µm | §8.4 |
| IR spectroscopy | IR | Molecular bonds | bulk | §8.4 |
| UV-Vis | light | Band gap, absorption | bulk | §8.4 |
| SAXS/WAXS | X-rays | Nanostructure, crystallinity | ~nm | §8.5 |
| PDF | X-rays/neutrons | Local structure | bulk avg | §8.5 |
| DSC/DTA/TGA | heat | Phase transitions, mass loss | bulk | §8.6 |
| Dilatometry | length | Thermal expansion | bulk | §8.6 |
| Tensile test | force | σ_y, σ_UTS, ε_f | bulk | §8.7 |
| Hardness (Vickers/Knoop) | indenter | H_V, H_K | ~µm | §8.7 |
| Charpy impact | pendulum | Impact energy | bulk | §8.7 |
| Fatigue test | cyclic load | S-N curve, ΔK_th | bulk | §8.7 |
| Creep test | static load | ε̇(t), t_r | bulk | §8.7 |
| X-ray CT | X-rays | 3D internal structure | ~µm | §8.8 |
| APT | field evaporation | 3D chemistry, nm | <1 nm | §8.8 |
| 4D-STEM | electrons | Time-resolved structure | <0.1 nm | §8.8 |
| EBSD | electrons | Crystal orientation | ~50 nm | §8.8 |

## 13.12 Worked example (cross-reference)

The Hall–Petch worked example appears inline in §13.4 above:
σ_y = σ₀ + k_y d^(−1/2), d = 10 µm → σ_y ≈ 340 MPa (unit-checked;
Level-C constants). A second worked example — Li-ion theoretical
capacity Q = F/(3.6M) for LiCoO₂ → ~274 Ah/kg — appears in §9.2
(Inst-07); the TBC heat-flux example q = kΔT/L for YSZ appears in
§9.6 (Inst-07). These three examples cover the treatise's three
arithmetic modes: property estimation (Hall–Petch), electrochemical
capacity (Faraday law), and thermal design (Fourier conduction).

---

# PART 14 — CRITICAL SCIENTIFIC SYNTHESIS

*This part is the treatise's mature self-evaluation. It separates
scientific conclusions from philosophical interpretation, as the
directive requires.*

## 14.1 Intellectual achievements

Materials physics is the youngest of the major physics disciplines —
the 1954–56 ASM conferences and the 1974 NRC survey [B51] formalized
it — yet it has produced some of the most consequential
physical insights of the twentieth century:

1. **The structure–property paradigm** (Level A). The demonstration
   that processing history, not just composition, determines
   properties — Sorby's metallography [B20], the dislocation theory
   [B08, B09], the Hall–Petch relation [B06, B07] — transformed
   metallurgy from craft to science and remains the discipline's
   organizing principle.

2. **Defect thermodynamics** (Level A). The quantification of
   vacancies, dislocations, and grain boundaries as thermodynamic
   entities with formation energies, equilibrium concentrations, and
   kinetics — built on Gibbs's phase rule [B01] and statistical
   mechanics — is one of the cleanest applications of statistical
   physics to engineering.

3. **Phase-equilibria science** (Level A). CALPHAD [B37], built on
   Gibbs's framework, predicts phase diagrams from assessed
   thermodynamic data and is now the backbone of alloy design.

4. **The glass transition as a fundamental problem** (Level B).
   Materials physics gave the glass transition its modern framing —
   Turnbull–Klement nucleation measurements [B10], free-volume and
   configurational-entropy theories — and it remains one of the
   deepest unsolved problems in condensed-matter physics.

5. **Aperiodic order** (Level A). Quasicrystals [B12] forced a
   revision of the crystallographic restriction theorem and opened
   the field of aperiodic order — a genuine paradigm expansion.

6. **High-dimensional composition space** (Level B). HEAs [B13, B14]
   demonstrated that the materials space is not exhausted by
   dilute-alloy intuition; whether this constitutes a new paradigm or
   an extension of classical metallurgy remains debated (§12.3).

7. **The functional-materials revolution** (Level A). Piezo-,
   ferro-, magneto-, thermoelectric, photovoltaic, and photocatalytic
   couplings — now device-ubiquitous — were systematized by materials
   physics into a coherent property-based taxonomy (§5.12, §7.10).

8. **Materials informatics** (Level B). The Materials Project and its
   successors [B18, B42–B44] demonstrated that high-throughput DFT +
   ML can compress decades of empirical alloy development into
   computational screening — with the synthesizability caveat of §12.6.

## 14.2 Strongest experimentally verified results

The following are Level-A results with direct experimental support:

- **Hall–Petch strengthening** (σ_y = σ₀ + k_y d^(−1/2)) in the normal
  regime, with documented breakdown below ~10–20 nm grain size
  [B06, B07].
- **Dislocation-mediated plasticity** — the Orowan/Taylor/Polanyi
  theory's predictions verified by etch-pit, TEM, and mechanical
  tests across metals [B08, B09].
- **Precipitation strengthening** — GP zones, metastable phases, and
  Orowan bypass verified by TEM, SAXS, and mechanical testing in
  Al-alloy systems [B05].
- **Diffusion-controlled phase transformations** — Fick's laws,
  Arrhenius kinetics, and lever-rule phase fractions verified by
  diffusion couples, radiotracer, and metallography [B21].
- **Glass formation** — Turnbull–Klement nucleation-rate measurements
  and the critical-cooling-rate phenomenology [B10, B11].
- **Quasicrystal diffraction** — tenfold electron diffraction and
  sharp Bragg spots without translational periodicity [B12].
- **Graphene's Dirac-fermion physics** — quantum Hall effect at room
  temperature, massless carriers [B15].
- **Perovskite photovoltaic function** — certified efficiencies >26%
  [B40] — though stability is Level C.
- **CALPHAD phase-diagram prediction** — assessed databases reproduce
  experimental diagrams within stated uncertainty [B37].

## 14.3 Conceptual and mathematical limitations

Materials physics has well-defined limits, and this treatise has
documented them:

1. **No first-principles theory of microstructure formation.**
   Phase-field, phase-field-crystal, and kinetic Monte Carlo models
   describe pattern formation, but predicting *which* microstructure
   a given processing route produces remains part art, part model
   [Level C].

2. **Length-scale coupling is incomplete.** Quantum mechanics (D27)
   sets bond energies; continuum mechanics (D09) sets stress fields;
   neither bridges to the mesoscale microstructure that controls
   properties. Multiscale methods exist but are not yet predictive
   end-to-end [Level C–D].

3. **Statistical mechanics of defects is equilibrium-biased.** Most
   defect theories assume dilute, non-interacting defects. At high
   defect densities (irradiated, heavily deformed, nanocrystalline
   materials), interactions dominate and simple Boltzmann statistics
   fail [Level C].

4. **Phenomenological constitutive models dominate.** Hall–Petch,
   Orowan, Fleischer, Larson–Miller, WLF are all *correlations*, not
   derivations — they work in their domains and fail outside them
   [Level B for the status].

5. **Property data are condition-dependent.** Every property in §13.7
   carries temperature, rate, atmosphere, and specimen-geometry
   dependence; there is no "the" yield strength of steel — only a
   yield strength under specified conditions [Level A].

## 14.4 Relationship with other sciences

Materials physics is inherently interdisciplinary:

- **With physics:** it applies quantum mechanics (D20/D27), statistical
  mechanics (D07), thermodynamics (D06), electromagnetism (D11), and
  relativity (D16, via electronic structure) to condensed-matter
  problems. It is the most *applied* of the physics subdisciplines
  yet contributes fundamental insights (glass transition, quasicrystals,
  HEAs) back to condensed-matter physics.
- **With chemistry:** it shares bonding theory, reaction kinetics,
  and solution thermodynamics with physical chemistry; the boundary
  with chemical physics (D39) is porous — catalysis, corrosion, and
  electrochemistry are jointly owned [Level A].
- **With engineering:** it supplies the material parameters that
  mechanical (D09), electrical (D13), and civil engineering consume.
  The materials–engineering boundary is a continuum, not a wall.
- **With biology:** biomaterials (§9.4) and biophysics (D38) share
  interfaces, but the materials-physics contribution is the
  inorganic/organic boundary physics — passivation, degradation,
  controlled release.
- **With Earth science:** mineral physics, high-pressure phases, and
  geophysical materials are shared with D37; this treatise treats them
  only at the materials level (§10.7).

## 14.5 Likely future development

The most probable trajectory, based on current evidence levels:

1. **AI-accelerated discovery** will compress the synthesis–characterization
   cycle but will not eliminate it — the synthesizability gap (§12.6)
   is a physical constraint, not an informational one [Level C–D].

2. **Multiscale modeling** will become routine for *screening* but
   remain calibration-dependent for *prediction* — expect hybrid
   physics-ML workflows, not pure ML [Level C–D].

3. **Extreme-environment materials** (fusion, space, hypersonics)
   will drive the next decade of alloy and ceramic development —
   radiation damage and hydrogen embrittlement are the binding
   constraints [Level B].

4. **Functional materials** will converge on *multifunctionality* —
   materials that simultaneously bear load, conduct, sense, and
   heal — driving the smart-materials agenda of §9.5 toward
   structural-functional integration [Level B].

5. **Sustainability** will become a first-class design constraint —
   recycling, life-cycle energy, and critical-element substitution
   will join strength and cost in the Ashby selection methodology
   (§9.1, §9.8) [Level B].

6. **The glass transition and HEA questions** will remain open for
   at least another decade — they are deep problems, not engineering
   gaps [Level D].

*The treatise ends where it began: with the recognition that materials
physics is the science of how atoms arrange themselves, and that every
advance in processing, characterization, or computation expands the
reachable region of that arrangement. The structure–property paradigm
is not a finished theory but a productive framework — and its future
is as much about discovering new arrangements as about understanding
the ones we have.*

---

# PART 15 — RESEARCH BIBLIOGRAPHY & SOURCE ARCHIVE

*The authoritative bibliography is plan/BIBLIOGRAPHY.md (53 entries,
keys B01–B53). This part consolidates it by tier and usage, records
the literature cutoff, and flags items requiring audit verification.
Citations throughout the treatise use [Bn] keys only.*

## 15.1 Tier structure and usage map

**Tier 1 — Primary sources (B01–B21):** landmark papers, patents, and
original accounts. Used in Part 2 (history) and wherever a discovery
claim requires primary documentation: Gibbs phase rule [B01];
Bessemer process [B02]; aluminum patents [B03]; age hardening [B04];
GP zones [B05]; Hall–Petch [B06, B07]; dislocation theory [B08, B09];
glass formation [B10]; metallic glass [B11]; quasicrystal [B12]; HEA
[B13, B14]; graphene [B15]; perovskite PV [B16]; MXene [B17];
Materials Project infrastructure [B18]; Ostwald's rule [B19]; Sorby
metallography [B20]; Roberts-Austen diffusion [B21].

**Tier 2 — Authoritative textbooks and monographs (B22–B37, B52–B53):**
standard graduate texts used for definitions, derivations, and
property data. Callister [B22], Shackelford [B23], Askeland & Phulé
[B24], Ashby & Jones [B25], Kittel [B26], Ashcroft & Mermin [B27],
Barsoum [B28], Hertzberg [B29], Lawn & Wilshaw [B30], Sperling [B31],
Strobl [B32], Gibson & Ashby [B33], Porter & Easterling [B34],
Marder [B35], Hull & Bacon [B36], Massalski et al. [B37], Hume-Rothery
[B52, B53].

**Tier 3 — Reviews, databases, institutional sources (B38–B48, B51):**
critical reviews and data resources: Miracle & Senkov HEA review
[B38]; Takeuchi & Inoue glass criteria [B39]; Green et al. perovskite
review [B40]; Geim & Novoselov graphene review [B41]; AFLOW [B42];
OQMD [B43]; JARVIS [B44]; CODATA 2022 [B45]; IUPAC atomic weights
[B46]; Materials Project [B47]; NOMAD [B48]; NRC 1974 survey [B51].

**Tier 4 — Historical reference (B49–B51):** Smith's two-volume history
[B49, B50] for Part 2's historical narrative; NRC survey [B51] for the
discipline's formalization.

## 15.2 Annotated consolidation (key → role in treatise)

| Key | Work (abbrev.) | Role |
|-----|----------------|------|
| B01 | Gibbs 1873–78 | Phase rule foundation — §5.2, §6.2 |
| B02 | Bessemer 1868 | Primary for §2.4 steelmaking |
| B03 | Hall/Héroult patents 1886–89 | Primary for §2.4 aluminum |
| B04 | Wilm patent 1906 | Primary for §2.6 age hardening |
| B05 | Guinier–Preston 1938 | Primary for §2.6 GP zones |
| B06 | Hall 1951 | Primary for §5.7 Hall–Petch |
| B07 | Petch 1953 | Primary for §5.7 polycrystal yield |
| B08 | Orowan 1934 | Primary for §7.1 dislocation theory |
| B09 | Taylor 1934 | Primary for §7.1 slip mechanism |
| B10 | Turnbull–Klement 1958 | Primary for §6.6 glass formation |
| B11 | Duwez et al. 1960 | Primary for §2.8 metallic glass |
| B12 | Shechtman et al. 1984 | Primary for §10.1 quasicrystal |
| B13 | Yeh et al. 2004 | Primary for §2.10, §10.2 HEA |
| B14 | Cantor 2006 | Primary for §2.10 HEA parallel |
| B15 | Novoselov et al. 2004–05 | Primary for §2.11, §10.4 graphene |
| B16 | Kojima et al. 2009 | Primary for §2.12, §10.5 perovskite |
| B17 | Naguib et al. 2011 | Primary for §10.4 MXene |
| B18 | Jain et al. 2013 | Primary for §2.13 Materials Project |
| B19 | Ostwald 1897 | Primary for §2.6 Ostwald's rule |
| B20 | Sorby 1864 | Primary for §2.1–2.2 metallography |
| B21 | Roberts-Austen 1890–1901 | Primary for §2.5 diffusion |
| B22 | Callister & Rethwisch | Introductory text — §3, §9 |
| B23 | Shackelford | Introductory text — §3, §9 |
| B24 | Askeland & Phulé | Introductory text — §3, §9 |
| B25 | Ashby & Jones | Materials selection — §9.1, §13.7 |
| B26 | Kittel 8th ed. | Solid-state physics — §4, §5 |
| B27 | Ashcroft & Mermin | Solid-state physics — §4, §5 |
| B28 | Barsoum 4th ed. | Ceramics — §6.1, §7.7 |
| B29 | Hertzberg | Deformation/fracture — §7.1, §7.6 |
| B30 | Lawn & Wilshaw 2nd ed. | Brittle fracture — §7.6, §7.7 |
| B31 | Sperling 4th ed. | Polymer physics — §7.8 |
| B32 | Strobl 3rd ed. | Polymer physics — §7.8, §6.7 |
| B33 | Gibson & Ashby 2nd ed. | Cellular solids — §7.9 |
| B34 | Porter & Easterling 3rd ed. | Phase transformations — §7.3, §9.1 |
| B35 | Marder 2nd ed. | Condensed matter — §6.8, §7.10 |
| B36 | Hull & Bacon 5th ed. | Dislocations — §7.1, §7.2 |
| B37 | Massalski et al. 1990 | Binary phase diagrams — §5.2, §6.2 |
| B38 | Miracle & Senkov 2017 | HEA critical review — §10.2, §12.3 |
| B39 | Takeuchi & Inoue 2005 | Glass-forming criteria — §6.9 |
| B40 | Green et al. 2014 | Perovskite PV review — §9.3, §10.5 |
| B41 | Geim & Novoselov 2007 | Graphene review — §10.4 |
| B42 | Curtarolo et al. 2012 | AFLOW — §6.10, §13.10 |
| B43 | Saal et al. 2013 | OQMD — §6.10, §13.10 |
| B44 | Choudhary et al. 2020 | JARVIS — §6.10, §13.10 |
| B45 | CODATA 2022 | Constants — §13.4, all worked examples |
| B46 | IUPAC/CIAAW | Atomic weights — §13.4, §13.7 |
| B47 | Materials Project | Database — §13.10 |
| B48 | NOMAD | Repository — §13.10 |
| B49 | Smith 1960 | History — Part 2 §§2.1–2.4 |
| B50 | Smith 1963 | History — Part 2 §2.15 |
| B51 | NRC 1974 | Discipline formalization — §2.15 |
| B52 | Hume-Rothery 1939 | Solid-solution rules — §2.6, §6.1 |
| B53 | Hume-Rothery & Raynor 1962 | Alloys structure — §6.1, §6.2 |

## 15.3 Standing verification flags for audit

The following items were flagged during installment generation and
should be verified in the Stage-9 audit (standards/AUDIT_PROMPT.md):

1. **Part 3 depth:** survey-depth (~250–350 words/subsection) — decide
   whether expansion errata installment is warranted.
2. **Parts 4–5 compression:** ~7,279 words vs ~11,500 TOC allocation —
   compressed scope; check for critical omissions.
3. **Part 8 compression:** ~3,000 words vs ~5,500 TOC allocation.
4. **Parts 9–10 compression:** ~7,600 words vs ~10,000 TOC allocation.
5. **Property-table values:** all Level-C values in §13.7 are
   representative — verify against primary sources before any
   downstream use.
6. **Patent dates:** Hall (1886 filed/1889 granted), Héroult (1886),
   Wilm (1906) — verify against patent records.
7. **Nobel years:** graphene 2010, quasicrystals 2011 — verify.
8. **Lattice parameters:** representative values in §13.6 — verify per
   material.
9. **Hall–Petch constants:** σ₀ and k_y values are Level-C — verify per
   steel grade.
10. **Bibliography completeness:** BIBLIOGRAPHY.md has 53 entries;
    check whether any domain-relevant standard reference (e.g., a
    dedicated phase-field text, a dedicated MLIP review) is missing.

*Literature cutoff: 2026-11-24. No sources after this date are cited.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VI — Condensed Matter and Materials Physics
CURRENT DOMAIN:        28 — Materials Physics
CURRENT DOCUMENT ID:   PHYS-D28
CURRENT PART:          ALL 15 PARTS COMPLETE (Parts 11–15 in Inst-08)
CURRENT CHAPTER:       FINAL — Part 15 Bibliography & Source Archive
COMPLETED SECTIONS:    Part 11 (comparative analysis, boundary map vs
                       D26/D27/D09/D30/D38/D39/D42/D43, analogy-equivalence
                       caution); Part 12 (15 consolidated open problems
                       with classification); Part 13 (glossary ~200 terms,
                       equation index E1–E40, symbol index, CODATA/IUPAC
                       constants, unit conversions, phase-diagram guide,
                       crystal-structure table, property tables, timeline,
                       scientists, databases, characterization quick-ref,
                       worked example); Part 14 (critical synthesis: 8
                       achievements, 9 Level-A results, 5 limitations,
                       interdisciplinary relationships, 6 future directions);
                       Part 15 (bibliography consolidation B01–B53, tier
                       map, verification flags).
SECTIONS IN PROGRESS:  none — prose-complete
REMAINING SECTIONS:    none — audit stage pending
APPROXIMATE WORD COUNT: ~7,500 this installment (wc -w); cumulative
                       recomputed in 00_metadata.json
SOURCES CONSULTED:     CODATA 2022 [B45]; IUPAC [B46]; Miracle & Senkov
                       [B38]; Takeuchi & Inoue [B39]; Green et al. [B40];
                       Curtarolo [B42]; Saal [B43]; Choudhary [B44];
                       Materials Project [B47]; NOMAD [B48]; NRC [B51];
                       Smith [B49, B50]; Hume-Rothery [B52, B53]; plus
                       all Tier-2 texts [B22–B37] for archive consolidation.
EQUATIONS DOCUMENTED:  Equation index E1–E40 consolidated (Bragg, structure
                       factor, phase rule, lever rule, Scheil, Fick, Arrhenius,
                       Hall–Petch, Orowan, rule of mixtures, WLF, VFT,
                       piezo, Landau, ZT, nucleation, Flory–Huggins, Avrami,
                       phantom network, Voigt/Reuss, Hashin–Shtrikman,
                       critical length, Gibson–Ashby, Kirkendall, wetting,
                       Faraday, battery capacity, TBC flux, mixing entropy,
                       Takeuchi–Inoue); WORKED EXAMPLE: Hall–Petch σ_y ≈
                       340 MPa for d=10 µm, σ₀=150 MPa, k_y=0.60 MPa·m^1/2
                       (unit-checked; Level-C constants).
IMPORTANT CONCEPTS ESTABLISHED: authoritative-home rule applied to
                       D26/D27/D09/D30/D38/D39/D42/D43 boundaries;
                       analogy≠equivalence principle; 15-problem frontier
                       map; reference archive (glossary/equation/symbol/
                       constants/tables/timeline/databases); critical
                       synthesis separating Level-A results from Level-C/D
                       frontiers; bibliography tier structure.
FIGURES DESCRIBED:     Fig 11.1 (boundary map: D28 center, 8 neighbor
                       domains with shared objects, outer ring of
                       non-neighbors); Fig 13.1 (phase-diagram reading
                       guide: generic binary eutectic with lever-rule
                       tie-line, eutectic point, Scheil path).
CITATIONS:             All inline citations use [Bn] keys in
                       plan/BIBLIOGRAPHY.md (B01–B53). No fabricated
                       citations. Uncertain values flagged: property
                       tables §13.7 (all Level C), Hall–Petch constants
                       (Level C), lattice parameters (Level B), patent
                       dates (verify), Nobel years (verify).
UNRESOLVED RESEARCH QUESTIONS: all Part-12 problems carried forward —
                       structure–property prediction, glass transition,
                       metallic-glass structure, HEA core effects,
                       metastable design, fusion qualification, hydrogen
                       embrittlement, perovskite stability, multiferroics,
                       2D scale-up, topological quality, MLIP transfer,
                       synthesizability gap, Hall–Petch inverse regime,
                       quasicrystal states. Audit must decide whether
                       Part 3/4–5/8/9–10 compression warrants errata.
KNOWN ERRORS REQUIRING REVIEW: Part 3 survey-depth; Parts 4–5/8/9–10
                       compression (carried flags); §13.7 property values
                       are representative Level-C; §13.6 lattice
                       parameters representative; verify patent/Nobel dates.
EXACT NEXT GENERATION TASK: PROSE-COMPLETE. Run independent audit per
                       standards/AUDIT_PROMPT.md → audit/PHYS-D28_AUDIT.md.
                       Apply corrections as errata installments or new
                       installments per S4. Then update 00_metadata.json
                       status to complete_audited and regenerate
                       00_MASTER_INDEX/corpus_index.json + DOMAIN_INDEX.md
                       per S3.
```

*End of Installment 08 — FINAL. PHYS-D28 Materials Physics prose is
complete through Part 15; the treatise now awaits independent audit.*
