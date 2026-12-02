---
title: "PHYSICS DOMAIN 38 — BIOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D38-biophysics/installments/PHYS-D38-Inst-13.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D38
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 38
domain_title: Biophysics
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000 (treatise, revised at Inst-12); this installment target ~5,000–6,000"
actual_word_count: "see SESSION CONTINUITY RECORD / 00_metadata.json (measured with `wc -w`)"
completion_status: "IN PROGRESS — Installment 13 (Parts 11–13 complete; see continuity record)"
academic_level: "Postgraduate/research monograph; prerequisites stated where needed"
prerequisite_knowledge: "Parts 1–10 of this treatise in full; archival parts assume"
---
# PHYSICS DOMAIN 38 — BIOPHYSICS

```
DOCUMENT ID:            PHYS-D38
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          38
DOMAIN TITLE:           Biophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000 (treatise, revised at Inst-12); this installment target ~5,000–6,000
ACTUAL WORD COUNT:      see SESSION CONTINUITY RECORD / 00_metadata.json (measured with `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 13 (Parts 11–13 complete; see continuity record)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated where needed
PREREQUISITE KNOWLEDGE: Parts 1–10 of this treatise in full; archival parts assume
                        familiarity with the equation index, glossary, and carried
                        Level C/D flags catalogued in earlier installments
PRIMARY SUBJECTS:       Part 11 — Comparative Analysis & Scientific Relationships:
                        biophysics vs physics, cross-domain table, shared
                        mathematical structures, analogy-vs-equivalence
                        discipline, epistemic role. Part 12 — Open Problems &
                        Research Frontiers: folding, membrane proteins, neural
                        coding, criticality, connectome sufficiency, quantum
                        biology, active matter, aging, morphogenesis, origin of
                        life, contested Level D/E items. Part 13 — Reference &
                        Technical Archive: glossary, equation/symbol index,
                        constants, units, dimensionless numbers, biological
                        parameters, timeline, scientists, publications,
                        textbooks, primary literature.
RELATED DOMAINS:        PHYS-D04, PHYS-D07, PHYS-D08, PHYS-D09, PHYS-D10,
                        PHYS-D11, PHYS-D19, PHYS-D20, PHYS-D24, PHYS-D39,
                        PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D43, PHYS-D44,
                        PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: none new; Part 13 compiles the treatise's equation
                        and symbol inventory for reference
EXPERIMENTAL REQUIREMENTS: None assumed; archival and analytical parts
PRIMARY SOURCES:        Bialek; Phillips et al.; Nelson; Boal; Howard; Alberts;
                        Creighton; Fersht; Vologodskii; de Gennes; Safran;
                        Fung; Alexander; Schmidt-Nielsen; Denny & Yount; Berg;
                        Buzsáki; Kuffler et al.; Gerstner; Hille;
                        Jack/Noble/Tsien; CODATA (B70); RCSB PDB (B69);
                        Janelia/MICrONS (B73); Tier-5 primary keys B79–B105
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (D38-B01–B105); plan/
                        RECONNAISSANCE.md §6 boundary rulings; plan/
                        TOC_AND_ALLOCATION.md ACTUAL MAPPING notes
KNOWN LIMITATIONS:      Parts 14–15 remain (Critical Synthesis, Bibliography).
                        All Level C/D and D/E flags from Parts 1–12 persist and
                        are consolidated in Part 12 below; the bibliography-key
                        gaps (Eigen/Kirkwood/Medawar/Wright; MINFLUX,
                        Neuropixels, expansion microscopy, pose estimation,
                        EPR/DEER, 2DES, NMR, MS, prion biophysics, gecko
                        adhesives) are re-listed for Part-15 resolution. The
                        Part-13 glossary is compressed to ~90 terms against
                        the blueprint's ~200-term aspiration because Parts
                        11–13 share a ~5,000-word minimum-allocation envelope;
                        flagged here rather than silently truncated.
NEXT INSTALLMENT:       PHYS-D38-Inst-14.md (Parts 14–15 — Critical
                        Scientific Synthesis & Research Bibliography; see
                        SESSION CONTINUITY RECORD)
```

**Citation convention.** In-text keys such as `[D38-B16]` refer to numbered entries in `plan/BIBLIOGRAPHY.md`. Evidence levels follow `MASTER_DIRECTIVE.md` §7: A = established law/highly confirmed finding; B = strongly supported theory/model; C = well-supported model with known limitations or restricted domains; D = active framework/hypothesis with partial evidence; E = speculative proposal. Claim tags follow `STANDARDS_ADDENDUM.md` S2. No new citations outside `plan/BIBLIOGRAPHY.md` are introduced in this installment; Part 13 compiles only sources already keyed in that file.

**Installment coverage.** This installment covers **Part 11 — Comparative Analysis & Scientific Relationships** (§§11.1–11.5), **Part 12 — Open Problems & Research Frontiers** (§§12.1–12.11), and **Part 13 — Reference & Technical Archive** (§§13.1–13.12), per `plan/TOC_AND_ALLOCATION.md` at blueprint minimum allocation. Parts 14–15 (Critical Synthesis, Bibliography) remain for Inst-14.

## Part 11 — Comparative Analysis and scientific relationships

Parts 1–10 established what biophysics is, how it developed, its concepts, mathematics, laws, frameworks, phenomena, methods, applications, and frontier topics. Part 11 asks the meta-scientific question: **how does biophysics relate to physics proper and to its neighboring domains — and what does the comparison reveal that neither side could see alone?** The comparison is bidirectional: biophysics imports the machinery of physics and returns modified versions of it, tuned by evolutionary history, nonequilibrium boundary conditions, and functional constraints.

### 11.1 Biophysics vs physics: what biophysics adds

Physics proper studies systems whose governing laws are fixed and whose initial conditions are specifiable; biophysics studies systems whose laws are fixed but whose *organization* — sequence, structure, wiring — is itself a product of history and selection. Three additions follow. First, **evolution as a constraint**: biological parameters are not free variables but optimized solutions to survival and reproduction — the ~−70 mV membrane potential, the ~50-nm DNA persistence length, the ~3/4 metabolic exponent are answers to "why here?" questions physics does not pose [D38-B42, D38-B65]. Second, **information as a physical quantity**: neurons, genomes, and receptors process information, so Shannon quantities enter the constitutive description, not merely the analysis [D38-B89, D38-B62]. Third, **nonequilibrium as the default**: living systems are maintained far from equilibrium by continuous energy flux (ATP hydrolysis ~−50 kJ·mol⁻¹, ~20 k_BT per molecule under cellular conditions [D38-B85]), so fluctuation theorems and entropy production replace equilibrium free energies as the organizing concepts [D38-B34, D38-B35, D38-B100]. Biophysics is therefore best described not as a subfield of physics but as physics applied to systems defined by their informational and evolutionary character [D38-B40, D38-B42].

### 11.2 Cross-domain relationships

The following table consolidates the boundary rulings actually exercised across Parts 1–10. In each row, D38 owns the biological-side mechanism; the neighbor owns the general formalism.

| Neighbor domain | What D38 borrows | What D38 contributes back / boundary |
|---|---|---|
| D07 Statistical Mechanics | Ensembles, FDT, fluctuation theorems | Application to single molecules; Jarzynski/Crooks as experimental free-energy tools [D38-B34, D38-B35] |
| D08/D09 Continuum & Fluid Mechanics | Stokes flow, elasticity tensors, poroelasticity | Biological constitutive models: Helfrich, fiber-reinforced composite, active gel [D38-B14, D38-B58, D38-B63] |
| D10 Acoustics | Wave equations, dispersion | Cochlear traveling wave, hearing mechanics [D38-B104, D38-B29] |
| D11/D12 Electromagnetism | Circuit theory, field theory | Bioelectricity: membrane potentials, action potentials, volume-conductor recording [D38-B5, D38-B48] |
| D19 Molecular Physics | Electronic structure, spectroscopy | None imported directly; spectroscopy *applications* to biomolecules treated phenomenologically [D38-B19-class keys in BIBLIOGRAPHY] |
| D20 Quantum Mechanics | QM formalism | Quantum biology at phenomenological level: radical pairs, enzyme tunneling — Level C/D–E, flagged [D38-B103, D38-B20] |
| D24 Quantum Information | Device physics | Neuromorphic/BCI substrate comparison; Landauer-bound estimate for neural computation — Level D [D38-B89, D38-B32] |
| D39 Chemical Physics | TST, reaction dynamics | Enzyme kinetics *application*; Michaelis–Menten and conformational-catalysis framing [D38-B53] |
| D40 Medical Physics | Clinical imaging physics | Biophysical mechanisms only (NMR relaxation origins, tracer kinetics); clinical deployment excluded [D38-B70] |
| D41/D44 Experimental/AMO | Generic method, laser physics | Biophysical measurement *principles* (resolution, SNR, dose limits) without instrument engineering [D38-B16, D38-B21] |
| D42 Computational Physics | Simulation algorithms | What biophysical models predict; MSM/milestoning interpretation [D38-B53] |
| D49/D50 Complexity/Emergence | Chaos, SOC formalism | Neural criticality, active matter at phenomenological level; exponents measured, mechanisms debated [D38-B33, D38-B100, D38-B101] |

**Figure D38-11.1 — Biophysics at the physics–biology boundary.** Schematic of D38's position: physics domains (left: D07 statistical mechanics, D08/D09 continuum mechanics, D11/D12 electromagnetism, D20 quantum mechanics, D39 chemical physics, D42 computational physics) supply formal tools; biology supplies evolved, noisy, information-bearing systems; biophysics (center) is the interface where tools meet biological data. *Arrows* show import direction (formalism) and export direction (test cases: fluctuation theorems tested by single-molecule pulling, continuum models by tissue mechanics, information theory by neural coding). The boundary is porous both ways — active-matter theory developed for cells now feeds condensed-matter physics [D38-B100, D38-B101, D38-B40].

### 11.3 Shared mathematical structures

Across the treatise, a small set of mathematical structures recurs — itself a finding. **Markov processes and master equations** govern ion-channel gating (§5.1), synaptic release, protein conformational transitions, and neural population dynamics — the same Chapman–Kolmogorov skeleton with different state spaces [D38-B83, D38-B95, D38-B31]. **Energy landscapes** G(x) = −k_BT ln P(x) organize protein folding, neural attractor dynamics, and evolutionary fitness landscapes [D38-B13, D38-B50]. **Kramers-type activated processes** — escape over barriers, k ∝ exp(−ΔG‡/k_BT) — describe folding/unfolding, channel gating, bond rupture under force (Bell model), and possibly catalysis [D38-B83, D38-B28, D38-B53]. **Scaling laws and dimensional analysis** connect polymer dynamics (Rouse τ ~ N², reptation D ~ N⁻² [D38-B91, D38-B92]), allometric metabolism (B ~ M^(3/4) [D38-B65]), and biomechanics (bone stress ~ M^(1/3) [D38-B59]). **Diffusion–reaction equations** govern morphogenesis (Turing patterns [D38-B88]), chemotaxis (Berg–Purcell limit [D38-B27]), and intracellular transport [D38-B51]. **Partition functions and binding polynomials** unify hemoglobin cooperativity (Hill/Adair/MWC [D38-B85, D38-B86, D38-B87]), receptor occupancy, and allosteric regulation [D38-B105]. The recurrence is not coincidental: biological systems are stochastic, hierarchical, and far from equilibrium, and these structures are the generic mathematics of such systems — why biophysics is a testbed for physics, not merely an application [D38-B40, D38-B42].

### 11.4 Analogies that are not equivalences

Several attractive analogies used pedagogically in Parts 1–10 must be explicitly qualified:

- **Hodgkin–Huxley ≠ the neuron.** HH is a fitted four-variable phenomenology of one axon; it omits channel noise, neuromodulation, and glial coupling. Markov-state channel models are descendants, not corrections within the same class [D38-B5, D38-B47, Level B/C for quantitative neuron claims].
- **Attractor network ≠ artificial neural network.** Hopfield-type energy landscapes organize recurrent dynamics, but biological networks are asymmetric, spiking, and modulated; the energy function is at best a metaphor for nonequilibrium dynamics — Level C [D38-B50].
- **Criticality ≠ proven.** Avalanches show power laws consistent with critical branching [D38-B33, Level B for statistics], but power laws have non-critical origins and subsampling artifacts; "the brain is critical" remains Level C/D.
- **Fitness landscape ≠ potential energy.** Wright's landscape is mean fitness over genotype space; epistasis, drift, and frequency dependence mean it is not a gradient system — adaptive dynamics' canonical equation is an approximation [Level C].
- **Quantum biology ≠ quantum computing.** Radical-pair magnetoreception may exploit spin chemistry, but claims of macroscopic quantum coherence in cognition or photosynthesis remain Level D/E, flagged as contested in §2.6.5 and §12.6 [D38-B103].
- **Protocell ≠ cell.** Self-assembled vesicles reproduce membrane physics, not metabolism, information storage, or homeostasis — Level D/E for origin-of-life relevance [D38-B14, D38-B41].

### 11.5 Biophysics's epistemic role

Biophysics occupies a distinctive epistemic position: it is where physics is *tested against systems it did not design*. A physicist choosing boundary conditions chooses them; a biophysicist inherits them from evolution. This produces three roles: (i) **constraint discovery** — physical limits (Berg–Purcell sensing [D38-B27], Landauer bound [D38-B89], diffusion-limited transport [D38-B51]) bound what biology *cannot* do; (ii) **mechanism attribution** — when a phenomenon has competing explanations (raft vs continuous membrane; SOC vs tuned criticality; vibration vs shape olfaction), physics supplies discriminating measurements (force spectroscopy, power-law statistics, isotope effects) that convert debate into experiment [Level B/C for current methods]; (iii) **technology transfer** — the same physics that explains the cell enables diagnostics, drugs, and devices (§9). The honest summary: biophysics is neither a subfield of biology nor of physics but a *relationship* between them — the relationship Parts 11–15 have been documenting since Part 1.

## Part 12 — Open problems and research frontiers

The open problems of biophysics are of two kinds: **technical** (a well-posed question awaiting method or data) and **conceptual** (the question itself is contested or ill-posed). This part lists them without pretending to resolve them; every carried Level C/D or D/E flag from Parts 1–10 is re-surfaced here so Part 14's synthesis and Part 15's bibliography expansion can address it explicitly.

### Chapter 12.1 — Molecular and cellular frontiers

#### 12.1 Protein folding: Levinthal resolved conceptually, unsolved ab initio

The Levinthal paradox — random conformational search would exceed the age of the universe — is resolved conceptually by the funnel picture: folding is guided diffusion on a biased landscape, not random search [D38-B13, Level B]. What remains unsolved is **ab initio prediction**: computing rates and pathways from sequence alone. MSMs and milestoning reach ~100-residue proteins on sampled trajectories [D38-B53, Level B/C], but force-field accuracy, rare-event sampling (ms–s), and ΔΔG prediction (~70–80% in blind tests [D38-B52, Level C]) bound current capability. The Levinthal *number* remains a useful diagnostic of how much landscape bias is required [Level B].

**Aggregation and templated conversion.** The same landscape formalism governs off-pathway outcomes: amyloid nucleation barriers are Level B/C [D38-B53]; capsid self-assembly is well-modeled but packaging-motor force is Level C/D; prion templating — how a misfolded conformer converts native protein — remains Level C with no dedicated bibliography key, flagged for Part-15 [Level C]. Whether conversion is templated polymerization, a phase transition, or an enzymatic-like cycle is unresolved [Level C]. **Status:** phenomenology established, mechanism open.

**Interaction networks and the PTM code.** In-vitro binding constants (K_d, k_on, k_off) are Level A measurements [D38-B85], but cellular function depends on concentrations, competing binders, PTM states, and phase separation that in-vitro assays omit — the interactome covers ~10–20% of true interactions and is biased toward abundant soluble proteins [D38-B45, Level C]. Whether PTMs (phosphorylation as switch, §10.1.4) can be formalized as a computable layer on the binding-polynomial formalism is open [Level C/D]. **Status:** measurement-rich, theory-poor.

#### 12.2 Membrane protein structure–function: dynamics vs static snapshots

Membrane proteins constitute ~30% of drug targets yet remain structurally under-determined: they require a lipid-bilayer context, resist crystallization, and function is intrinsically dynamic (gating, transport cycles) [D38-B47, Level B/C]. Cryo-EM delivered structures, but conformational heterogeneity — multiple states in one sample — is now the limiting problem: classification assumes discrete states while real ensembles are continuous and time-dependent [Level C/D, carried flag]. The deeper question is whether static structures plus landscapes suffice, or whether the dynamics (µs–ms exchange measured by DEER, smFRET, HDX-MS — bibliography gaps flagged) are the essential object [Level C/D]. **Status:** structures improving, dynamics unsolved.

### Chapter 12.2 — Neural and systems frontiers

#### 12.3 Neural coding: rate vs temporal vs population — unresolved

Three coding frameworks coexist without a decisive winner: rate coding (mean firing rate carries information [Level B as description]), temporal coding (precise spike timing matters — supported by NMDA coincidence detection and sound localization [Level B/C]), and population coding (distributed ensembles — supported by place/grid cells [D38-B24, D38-B25, Level B]). Evidence does not cleanly discriminate: different areas may use different schemes, and the "code" may be task-dependent rather than universal [D38-B50, Level C]. **Status:** genuinely open.

#### 12.4 Cortical criticality: self-organized vs tuned vs apparent

Neuronal avalanches show power-law statistics (size exponent τ ~ 1.5–1.6, duration α ~ 2) consistent with critical branching [D38-B33, Level B for statistics]. But power laws arise from non-critical mechanisms (thresholded noise, subsampling artifacts), and whether cortex operates *at* criticality, *near* it, or merely *appears* critical is unresolved [D38-B62, Level C/D]. Claimed computational advantages (maximal dynamic range, information transmission) are Level B in theory but Level D in demonstrated biological necessity [D38-B33]. **Status:** statistics established, interpretation contested.

#### 12.5 Connectome sufficiency: structure vs dynamics

The Drosophila hemibrain (~140,000 neurons) and MICrONS mouse dataset (~200,000 neurons) provide wiring diagrams [D38-B73, Level A for existence]. Connectome-constrained models reproduce some dynamics but fail to predict others; synaptic weights, neuromodulatory state, and glial coupling are absent from connectomes — "necessary but not sufficient" is the current verdict [D38-B62, Level C/D]. Whether structure *alone* predicts function, or dynamics are irreducibly dependent on unmeasured variables, is the central open question of systems neuroscience [Level D]. **Status:** data abundant, sufficiency unproven.

#### 12.6 Quantum biology: which quantum effects are functionally relevant

Candidate quantum effects in biology — radical-pair magnetoreception in cryptochrome (Level D/E for the magnetoreception claim [D38-B103]), possible enzyme tunneling (Level C/D), photosynthetic energy-transfer coherence (contested; largely classical-dominated [D38-B103, Level C]) — range from plausible physics to speculation. The functional test is whether decoherence timescales permit the effect to matter at physiological temperature; for radical pairs the answer is plausibly yes for spin chemistry, unproven for whole-organism magnetoreception [Level D/E]. **Status:** the most epistemically fragile area of the treatise.

### Chapter 12.3 — Evolution, aging, and origin frontiers

#### 12.7 Active matter: a universal theory of living systems?

Active-matter theory (Ramaswamy, Marchetti, Vicsek [D38-B100, D38-B101, D38-B102]) describes energy-consuming systems generically, but whether a *universal* description exists — or whether biological specificity (evolution, information, function) defeats universality — is open. Frameworks handle homogeneous active nematics well but struggle with heterogeneous, adaptive, information-processing systems [Level B/C homogeneous, Level D universality]. **Status:** successful in regimes, incomplete as a theory of life.

#### 12.8 Aging physics: why Gompertz, and is reliability theory enough?

The Gompertz hazard law μ(t) = A exp(γt) with γ ~ 0.08–0.1 yr⁻¹ describes human mortality across two centuries of data [Level A as phenomenology], but its physical origin is unexplained: reliability-theory models (Kirkwood's disposable soma, Medawar's mutation accumulation — primary keys absent, flagged) are Level C/D frameworks, not derivations. Whether Gompertz emerges from accumulated damage, programmed senescence, or evolutionary optimization is open; its near-universality across species (with different γ) suggests a deep constraint, none identified [Level C]. **Worked example WE-20:** if γ = 0.09 yr⁻¹, the hazard doubles every ln 2/γ ≈ 7.7 years, and the hazard ratio between ages 30 and 80 is exp(0.09 × 50) = e^4.5 ≈ 90 — mortality risk at 80 is ~90× that at 30, consistent with actuarial tables; the *law* is secure while the *mechanism* is not [Level A for the fit, Level C/D for mechanism]. **Status:** strongest phenomenology, weakest mechanism.

#### 12.9 Morphogenesis: how gene networks specify physical form

Turing reaction–diffusion explains pattern formation qualitatively (spots, stripes, digits) [D38-B88, Level B], but connecting gene regulatory networks to physical form requires coupling chemical patterning to mechanics (growth, adhesion, stiffness) in three dimensions — beyond quantitative models [Level C]. Limb-bud and branching morphogenesis involve hundreds of interacting genes; complete physical description is not feasible [Level C]. **Status:** qualitative success, quantitative gap.

#### 12.10 Origin of life: minimal physical requirements

The RNA-world hypothesis and protocell scenarios are Level C/D–E: autocatalytic polymerization is plausible physics, but error-threshold constraints (Eigen — key absent, flagged), compartmentalization requirements, and the transition from chemistry to Darwinian evolution are unproven [D38-B14, D38-B41, Level D/E]. The minimal physical requirements for life — what distinguishes "alive" from "complex" — remain undefined, a question Part 14 will address. **Status:** active speculation with physical anchors.

#### 12.11 Contested and speculative items (Level D/E)

Explicitly flagged: macroscopic quantum coherence in cognition (Level E), quantum-computing claims for the brain (Level E), "protein second genetic code" speculations (Level E), clinical claims for mechanotherapy and regenerative medicine (Level D), whole-brain emulation feasibility (Level D — connectome sufficiency unproven, §12.5), and any claim that biophysics has "explained life" (Level E — physics explains mechanisms, not purposes). These are catalogued here, not endorsed; Level D/E tags follow the corpus convention.

## Part 13 — Reference and technical archive

This part compiles the treatise's reference apparatus — vocabulary, equations, constants, and bibliographic pointers — compressed to blueprint minimum because Parts 14–15 remain; the glossary is telegraphic rather than exhaustive (limitation flagged in the metadata header).

### 13.1 Glossary (core biophysical vocabulary, ~90 terms)

**Molecular/structural:** active site; allostery; amyloid; binding polynomial; chaperone; conformational selection; cooperativity (Hill); denaturation; detailed balance; energy landscape; folding funnel; free energy (Gibbs/Helmholtz); intrinsically disordered protein; Kd; Kramers rate; Levinthal paradox; molten globule; Markov state model; persistence length; prion; protein folding; quasispecies; seeded growth; steric exclusion; transition-state ensemble; worm-like chain.

**Membrane/transport:** bilayer; capacitance; channel gating; Debye length; Donnan equilibrium; electrochemical potential; facilitated diffusion; GHK equation; Helfrich Hamiltonian; ion channel; lipid raft; liquid–liquid phase separation; membrane potential; Nernst potential; osmotic pressure; partition coefficient; Péclet number; pore-forming toxin; selectivity filter; surface tension; tether force; transporter; unstirred layer; van 't Hoff equation; volume conductor.

**Electrophysiology:** action potential; cable equation; conduction velocity; dendritic integration; ephaptic coupling; gap junction; Goldman equation; Hodgkin–Huxley model; integration (synaptic); membrane time constant; miniature end-plate potential; myelin; node of Ranvier; Poisson–Nernst–Planck; quantal release; refractory period; saltatory conduction; space constant; synaptic vesicle; voltage clamp; whole-cell patch.

**Cell/tissue mechanics:** actin; active gel; blebbing; cortical tension; cross-bridge; cytokinesis; durotaxis; ECM; focal adhesion; fiber-reinforced composite; Frank–Starling; hydrostatic skeleton; integrin; mechanotransduction; mitotic spindle; muscle force–velocity; poroelasticity; sarcomere; tensegrity; traction force; viscoelasticity; Wolff's law; YAP/TAZ.

**Neural/sensory:** avalanche (neuronal); Bayesian brain; Berg–Purcell limit; coding (rate/temporal/population); connectome; criticality; dendritic spine; gain control; grid cell; neural field; neuromodulation; optogenetics; place cell; receptive field; retinotopy; rhythm (theta/gamma); tonotopy; Wilson–Cowan; working memory.

**Evolution/thermodynamics:** adaptive dynamics; allometry; ATP hydrolysis; autocatalysis; Gompertz law; hazard function; Kleiber's law; mutation–selection balance; nonequilibrium steady state; quasispecies; reliability theory; WBE model; fitness landscape.

**Methods:** AFM force spectroscopy; cryo-EM; DEER; FCS; FRET; FRAP; HDX-MS; MINFLUX; NMR; optical tweezers; PALM/STORM; patch clamp; single-molecule fluorescence; STED; super-resolution; tetrode/Neuropixels.

### 13.2 Equation index (master list, symbols, units)

| Equation | Name | Key symbols/units | Section |
|---|---|---|---|
| G(x) = −k_BT ln P(x) | Free-energy landscape | G [kJ/mol or k_BT]; x configurational | §4.3, §5.1 |
| ⟨e^(−W/k_BT)⟩ = e^(−ΔF/k_BT) | Jarzynski equality | W work [kJ/mol]; k_B [J/K] | §5.1 |
| k(F) = k₀ exp(F·x_b/k_BT) | Bell bond rupture | k [s⁻¹]; x_b [nm]; F [pN] | §5.1 |
| f ≈ (k_BT/p)[1/4(1−x/L)⁻² − 1/4 + x/L] | Marko–Siggia WLC | f [pN]; p persistence [nm]; L contour [nm] | §5.1 |
| H = (κ/2)∫(2H)²dA + σA + ΔpV | Helfrich Hamiltonian | κ [J]; σ [J/m² = N/m]; Δp [Pa] | §5.2 |
| E_ion = (RT/zF)ln([ion]_out/[ion]_in) | Nernst equation | E [V]; R [J/mol·K]; F [C/mol] | §5.2 |
| I_ion = g_Na m³h(V−E_Na) + g_K n⁴(V−E_K) + g_L(V−E_L) | Hodgkin–Huxley | I [µA/cm²]; g [mS/cm²]; V [mV] | §5.3 |
| λ²∂²V/∂x² = τ∂V/∂t + (V−V_rest) | Cable equation | λ [µm]; τ [ms] | §5.3 |
| σ = C:ε | Hookean elasticity | σ [Pa]; C [Pa]; ε dimensionless | §5.4 |
| (F+a)(v+b) = (F₀+a)b | Hill force–velocity | F [mN]; v [µm/s]; a,b constants | §5.4 |
| Q = πR⁴ΔP/(8ηL) | Poiseuille flow | Q [m³/s]; R [m]; η [Pa·s] | §5.4 |
| r_parent³ = Σ r_daughter³ | Murray's law | r [m] | §5.4 |
| B ∝ M^(3/4) | Kleiber's law | B [W]; M [kg] | §5.4 |
| ∂a/∂t = −a/τ + ∫w·f(a)dr′ + I | Neural field | a activity; w connectivity [s⁻¹] | §5.5 |
| P(s) ∝ s^(−τ) | Avalanche distribution | τ ~ 1.5–1.6 dimensionless | §5.5, §7.4 |
| μ(t) = A e^(γt) | Gompertz hazard | μ [yr⁻¹]; γ ~ 0.08–0.1 yr⁻¹ | §5.6 |
| k_D = 4π(D_A+D_B)R | Diffusion-limited rate | k_D [m³/mol·s]; D [m²/s]; R [m] | §4.1 |
| τ_R = ζN²b²/(3π²k_BT) | Rouse relaxation | τ_R [s]; ζ friction; N beads; b bond | §4.2 |
| D_rep ~ N⁻²; τ_rep ~ N³ | Reptation scaling | D [m²/s]; τ [s] | §6.1 |
| ΔG° = RT ln(K_d/c°) | Binding free energy | ΔG° [kJ/mol]; K_d [M]; c° = 1 M | §9.1, §4.3 |
| τ_res = 1/(k_on·K_d) | Residence time | τ [s]; k_on [M⁻¹s⁻¹] | §9.1 |
| δc/c ~ (Dat)^(−1/2) | Berg–Purcell limit | D [m²/s]; a [m]; t [s] | §8.1, §9.1 |
| E_FRET = 1/[1+(r/R₀)⁶] | FRET efficiency | E dimensionless; r,R₀ [nm] | §8.1 |
| d_STED ~ λ/(2NA√(1+I/I_sat)) | STED resolution | d [nm]; λ [nm]; NA dimensionless | §8.2 |
| σ_act = ζQ | Active-nematic stress | σ [Pa]; ζ activity; Q nematic order | §10.2 |
| E_Landauer = k_BT ln 2 | Landauer bound | E [J]; ~2.97×10⁻²¹ J at 310 K | §10.3 |
| CTF(s) = −sin χ(s) | Cryo-EM contrast transfer | χ(s) phase [rad]; s spatial freq | §8.1 |

### 13.3 Symbol index (frequently used)

κ bending rigidity [J or k_BT]; σ surface tension [N/m]; η viscosity [Pa·s]; D diffusion coefficient [m²/s]; γ friction coefficient [kg/s] or hazard rate [yr⁻¹]; τ time constant [s or ms]; λ space constant [µm]; K_d dissociation constant [M]; k_on/k_off association/dissociation rates [M⁻¹s⁻¹ / s⁻¹]; R₀ FRET distance [nm]; p persistence length [nm]; L contour length [nm]; f force [pN]; F tension [pN or N]; E potential [V or mV] or FRET efficiency (context-dependent); V volume [m³] or voltage [mV]; a activity/spike amplitude/radius; w connectivity kernel or beam width; N number of residues/beads/neurons; M mass [kg]; B metabolic rate [W]; t time [s]; T temperature [K]; k_B Boltzmann constant; R gas constant; F Faraday constant; c° standard concentration 1 M.

### 13.4 Physical constants and typical biological values

- k_B = 1.380649×10⁻²³ J·K⁻¹ (exact, CODATA 2022 [D38-B70]); k_BT at 310 K (37 °C) = 4.28×10⁻²¹ J ≈ 2.58 kJ·mol⁻¹ ≈ 4.28 pN·nm (298 K: 4.11×10⁻²¹ J).
- R = 8.314462618 J·mol⁻¹·K⁻¹; RT at 310 K = 2.58 kJ·mol⁻¹.
- F = 96485.33212 C·mol⁻¹; RT/F at 310 K ≈ 26.7 mV.
- 1 pN·nm = 0.602 kJ·mol⁻¹ (conversion used throughout; see RECON §10 pitfall).
- ATP hydrolysis ΔG ≈ −50 kJ·mol⁻¹ under cellular conditions ≈ −20 k_BT per molecule [D38-B85, Level B/C].
- Typical membrane potential −70 to −90 mV (resting); action potential peak +30 to +50 mV; Nernst potentials: E_K ≈ −90 mV, E_Na ≈ +60 mV [D38-B48, Level A].
- Diffusion coefficients: small ions ~10⁻⁹ m²/s; proteins ~10⁻¹⁰–10⁻¹¹ m²/s; lipids in bilayer ~10⁻¹² m²/s; water ~2.3×10⁻⁹ m²/s [D38-B51, Level A].
- Typical molecular motor forces 1–10 pN; membrane tether forces 5–30 pN [D38-B44, D38-B19, Level B].
- Landauer bound k_BT ln 2 ≈ 2.97×10⁻²¹ J at 310 K [D38-B89, Level A].

### 13.5 SI units and conversions specific to biophysics

Force: 1 pN = 10⁻¹² N; 1 pN·nm = 10⁻²¹ J = 0.602 kJ·mol⁻¹. Energy: 1 k_BT (310 K) ≈ 4.28 pN·nm ≈ 2.58 kJ·mol⁻¹. Concentration: 1 M = 1 mol·L⁻¹; K_d in M ↔ k_off/k_on in s⁻¹·M⁻¹·M. Current: 1 pA ≈ 6.24×10⁶ elementary charges·s⁻¹ ≈ 6.24×10⁶ ions·s⁻¹ for monovalent ions [D38-B70]. Voltage: 1 mV = 10⁻³ V; RT/F ≈ 26.7 mV at 310 K. Length: DNA persistence length ~50 nm; membrane thickness ~4 nm; cell ~10–100 µm; neuron soma ~10–100 µm, axon up to ~1 m. Time: ms (synaptic), s (fast protein folding), µs–ms (channel gating), ns (diffusion across 10 nm), fs–ps (bond vibrations).

### 13.6 Dimensionless number table

| Number | Definition | Typical biological range | Section |
|---|---|---|---|
| Reynolds Re | ρvL/η | ~10⁻⁶–10⁻³ (cells, cilia); ~10⁻¹–10¹ (small fish); ~10²–10⁶ (large animals) | §3.2, §5.4 |
| Péclet Pe | vL/D | ~10²–10⁴ (nutrient transport in cells); ~10⁻¹–10¹ (bacterial chemotaxis sensing) | §3.2, §4.1 |
| Froude Fr | v/√(gL) | ~0.1–1.0 optimal for walking/running | §5.4, §7.3 |
| Strouhal St | fL/v | ~0.2–0.4 for efficient flapping/swimming | §5.4, §7.3 |
| Deborah De | τ_relax/τ_process | ~0.1–10 (cells, ECM); controls solid vs fluid response | §3.2 |
| Capillary Ca | ηv/σ | ~10⁻³–10⁻¹ (cell blebbing, microfluidics) | §3.2 |
| Womersley Wo | L√(ωρ/η) | ~1–10 (arterial pulsatile flow) | §6.3 |
| Peclet (mass) | vL/D_solute | ~10³–10⁵ (vascular nutrient delivery) | §9.2 |
| Damköhler Da | kL²/D | ~0.1–10 (reaction vs diffusion in tissues) | §4.2 |

### 13.7 Typical biological parameter tables

**Molecular:** protein mass 10–1000 kDa (typical enzyme ~50 kDa); radius of gyration ~1–5 nm; DNA persistence length 50 nm (dsDNA), ~1 nm (ssDNA); protein diffusion D ~ 10⁻¹⁰–10⁻¹¹ m²/s; k_on diffusion-limited ~10⁷–10⁹ M⁻¹s⁻¹; K_d range 10⁻³–10⁻¹² M; enzyme turnover ~10³–10⁴ s⁻¹.

**Membrane/cell:** bilayer thickness ~4 nm; area per lipid ~0.6 nm²; bending rigidity κ ~ 10–25 k_BT; membrane tension σ ~ 10⁻⁶–10⁻³ N/m; cell volume ~1–10⁴ µm³; cytoplasmic viscosity ~10⁻³–10⁻¹ Pa·s (vs water 10⁻³); macromolecular crowding ~200–400 g/L; pH ~7.2; ionic strength ~150 mM.

**Neural:** resting potential −70 mV; action potential duration ~1 ms; conduction velocity 0.5–120 m/s (unmyelinated–myelinated); spike width ~1 ms; synaptic delay ~0.5–1 ms; vesicle release probability ~0.1–0.9; quantal size ~10–100 pA·ms; dendritic spine head ~0.5 µm; axon diameter 0.1–20 µm; synaptic cleft ~20 nm.

**Tissue/organism:** blood viscosity ~3–4× water; heart rate ~1–3 Hz; cardiac output ~5 L·min⁻¹; alveolar surface tension ~30 mN/m (surfactant-reduced); bone elastic modulus ~10–20 GPa; muscle stress ~0.3 MPa; tendon modulus ~1 GPa; skin modulus ~0.1–1 MPa; brain energy ~20 W; neuron count ~10¹¹; synapse count ~10¹⁵.

### 13.8 Timeline of biophysics discoveries (selected)

- 1780s–1791: Galvani frog-leg experiments; animal electricity [D38-B1, D38-B68].
- 1820s–1902: Volta pile; du Bois-Reymond action currents; Helmholtz conduction velocity 1850; Bernstein membrane theory [D38-B2, D38-B3, D38-B68].
- 1925–1954: Gorter–Grendel bilayer; Kleiber's law; Hodgkin–Rushton cable; Hodgkin–Huxley model; Kramers escape; Schrödinger *What Is Life?*; Katz quantal release; Hill muscle; Huxley–Hanson sliding filament [D38-B4, D38-B5, D38-B29, D38-B38, D38-B39, D38-B64, D38-B83, D38-B94–B96].
- 1957–1977: Anfinsen thermodynamic hypothesis; Békésy traveling wave; Perutz/Kendrew structures; Berg–Purcell limit; Helfrich elasticity; Evans aspiration [D38-B8–B11, D38-B14, D38-B15, D38-B27, D38-B104].
- 1976–2000: Neher–Sakmann patch clamp; optical tweezers; single-DNA stretching; single-kinesin force; single-molecule fluorescence/FRET; super-resolution (STED, PALM/STORM) [D38-B7, D38-B16–B22, D38-B97].
- 2003–2020: Beggs–Plenz avalanches; optogenetics; cryo-EM resolution revolution; Drosophila hemibrain connectome [D38-B23, D38-B26, D38-B33, D38-B68, D38-B73, D38-B98, D38-B99].

### 13.9 Key scientists table (selected, alphabetical)

| Scientist | Contribution | Nobel |
|---|---|---|
| Anfinsen | Thermodynamic hypothesis | 1972 |
| Ashkin | Optical tweezers | 2018 |
| Békésy | Cochlear traveling wave | 1961 |
| Berg | Chemoreception limits; random walks | — |
| Bernstein | Membrane theory | — |
| Betzig | PALM super-resolution | 2014 |
| Boyden/Deisseroth | Optogenetics | — |
| Dubochet | Cryo-EM vitrification | 2017 |
| Einstein | Brownian motion | 1921 |
| Evans | Membrane elasticity | — |
| Galvani | Animal electricity | — |
| Helfrich | Membrane bending elasticity | — |
| Hell | STED microscopy | 2014 |
| Hille | Ion channel theory | — |
| Hodgkin/Huxley | Membrane excitability | 1963 |
| Kleiber | Metabolic scaling | — |
| Kramers | Escape rate theory | — |
| Levinthal | Folding paradox | — |
| Moerner | Single-molecule detection | 2014 |
| Murray | Vascular scaling law | — |
| Neher/Sakmann | Patch clamp | 1991 |
| O'Keefe | Place cells | 2014 |
| Perutz/Kendrew | Protein crystallography | 1962 |
| Shannon | Information theory | — |
| Turing | Morphogenesis theory | — |
| WBE (West/Brown/Enquist) | Allometric scaling | — |

### 13.10 Landmark publications index (selected)

| Year | Publication | Significance |
|---|---|---|
| 1791 | Galvani, *De viribus electricitatis* | Animal electricity |
| 1902 | Bernstein, membrane theory | Selective permeability |
| 1925 | Gorter–Grendel bilayer | Membrane structure |
| 1937 | Hodgkin–Rushton, cable theory | Cable equation |
| 1944 | Schrödinger, *What Is Life?* | Founding text |
| 1952 | Hodgkin–Huxley, *J. Physiol.* 117 | Quantitative electrophysiology |
| 1954 | Katz quantal release; Hill muscle; Huxley–Hanson | Synapse, muscle |
| 1970 | Berg–Purcell | Sensing limits |
| 1973 | Helfrich | Membrane elasticity |
| 1976 | Neher–Sakmann | Patch clamp |
| 1995 | Bryngelson–Onuchic–Socci–Wolynes | Funnel model |
| 2003 | Beggs–Plenz | Neural avalanches |
| 2005 | Boyden et al. | Optogenetics |
| 2006 | Betzig PALM; Rust STORM | Super-resolution |
| 2013–17 | Cryo-EM revolution | Structural biology |
| 2020 | Drosophila hemibrain | Connectomics |

### 13.11 Recommended textbooks (annotated)

- **Bialek, *Biophysics: Searching for Principles* (2012) [D38-B40]** — most principled text; information-theoretic framing; essential for Parts 3–5.
- **Phillips, Kondev, Theriot & Garcia, *Physical Biology of the Cell*, 2nd ed. (2012) [D38-B41]** — standard cell-biophysics text; quantitative, problem-rich; best reference for Parts 6–7 cellular topics.
- **Nelson, *Biological Physics: Energy, Information, Life*, 2nd ed. (2020) [D38-B42]** — broadest coverage; energy/information/life synthesis.
- **Boal, *Mechanics of the Cell* (2001) [D38-B43]** — definitive cell/tissue mechanics reference.
- **Howard, *Mechanics of Motor Proteins and the Cytoskeleton* (2001) [D38-B44]** — motor-protein and cytoskeletal mechanics.
- **Hille, *Ionic Channels of Excitable Membranes*, 3rd ed. (2001) [D38-B47]** — the channel bible; pharmacology and selectivity.
- **Jack, Noble & Tsien, *Electric Current Flow in Excitable Cells* (1975) [D38-B48]** — rigorous electrophysiology; cable theory.
- **Gerstner & Kistler, *Spiking Neuron Models* (2002) [D38-B50]** — neuron models and coding.
- **Berg, *Random Walks in Biology*, 3rd ed. (1993) [D38-B51]** — diffusion and transport; foundational for Parts 4–5.
- **Creighton, *Proteins: Structures and Molecular Properties*, 2nd ed. (1993) [D38-B52]** — protein physical chemistry; stability and folding.
- **Vologodskii, *Biophysics of DNA* (2006) [D38-B56]** — DNA mechanics; persistence length and supercoiling.
- **de Gennes, *Scaling Concepts in Polymer Physics* (1979) [D38-B57]** — polymer physics; Rouse/reptation.
- **Safran, *Statistical Thermodynamics of Surfaces, Interfaces, and Membranes* (1994) [D38-B58]** — membrane statistical mechanics.
- **Fung, *Biomechanics* (1997) [D38-B59]** — tissue biomechanics; continuum models.
- **Schmidt-Nielsen, *Scaling* (1984) [D38-B61]** — allometric scaling.
- **Buzsáki, *Rhythms of the Brain* (2006) [D38-B62]** — neural oscillations and network dynamics.
- **Denny & Yount, *Mechanobiology of Cells and Tissues* (2014) [D38-B63]** — modern mechanobiology; YAP/TAZ, durotaxis.
- **Alberts et al., *Molecular Biology of the Cell*, 6th ed. (2015) [D38-B45]** — cell biology context; molecular machines.
- **Purves et al., *Neuroscience*, 5th ed. (2011) [D38-B46]** — neuroscience context.

### 13.12 Primary research literature index

The treatise's primary-source base is `plan/BIBLIOGRAPHY.md` (105 verified entries). Tier-1 landmarks by theme:

- **Electrophysiology:** Hodgkin & Rushton 1937 [D38-B4]; Hodgkin & Huxley 1952 [D38-B5]; Neher & Sakmann 1976 [D38-B7]; Fatt & Katz 1952 [D38-B96]; del Castillo & Katz 1954 [D38-B95]; Rall dendrite work (key absent — flagged); Jack/Noble/Tsien [D38-B48].
- **Protein/membrane:** Anfinsen 1958/1961 [D38-B8, D38-B9]; Perutz 1960 [D38-B10]; Kendrew 1958/1960 [D38-B11]; Levinthal 1969 [D38-B12]; Bryngelson et al. 1995 [D38-B13]; Helfrich 1973 [D38-B14]; Evans & Rawicz 1977 [D38-B15]; Gorter–Grendel 1925 [D38-B39].
- **Single-molecule:** Ashkin 1986 [D38-B16]; Bustamante 1994 [D38-B17]; Strick 1996 [D38-B18]; Svoboda & Block 1994 [D38-B19]; Moerner & Orrit 1999 [D38-B20]; Hell 1994 [D38-B21]; Betzig 2006 [D38-B22]; Rust 2006 [D38-B97]; Dubochet 1988 [D38-B23].
- **Neural/sensory:** O'Keefe & Dostrovsky 1971 [D38-B24]; Hafting 2005 [D38-B25]; Deisseroth 2011 [D38-B26]; Zemelman 2002 [D38-B98]; Boyden 2005 [D38-B99]; Wilson & Cowan 1972 [D38-B31]; Attwell & Laughlin 2001 [D38-B32]; Beggs & Plenz 2003 [D38-B33]; Békésy 1955–57 [D38-B104].
- **Theory/methods:** Einstein 1905–06 [D38-B79, D38-B80]; Langevin 1908 [D38-B81]; von Smoluchowski 1916 [D38-B82]; Kramers 1940 [D38-B83]; Onsager 1931 [D38-B84]; Hill 1910 [D38-B85]; Adair 1925 [D38-B86]; MWC 1965 [D38-B87]; Koshland 1966 [D38-B105]; Turing 1952 [D38-B88]; Shannon 1948 [D38-B89]; Marko & Siggia 1995 [D38-B90]; Rouse 1953 [D38-B91]; de Gennes 1971 [D38-B92]; Flory 1971 [D38-B93]; Jarzynski 1997 [D38-B34]; Crooks 1999 [D38-B35]; Berg & Purcell 1970 [D38-B27]; Bell 1978 [D38-B28]; Hill 1938 [D38-B29]; Huxley & Hanson 1954 [D38-B94]; Murray 1926 [D38-B30]; Kleiber 1932 [D38-B64]; WBE 1997 [D38-B65]; active-matter reviews Ramaswamy 2010, Marchetti 2013, Vicsek & Zafeiris 2012 [D38-B100–B102]; Lambert quantum-biology review 2013 [D38-B103].
- **Flagged gaps for Part-15 expansion:** Eigen (quasispecies), Kirkwood (disposable soma), Medawar (mutation accumulation), Wright (fitness landscape); MINFLUX, Neuropixels, expansion microscopy, pose estimation, EPR/DEER, 2DES, NMR, mass spectrometry, prion biophysics, gecko adhesives — methods/topics used in Parts 7–10 lacking dedicated bibliography keys [Level C for the gap itself].

## Part-13 boundary note and transition to Part 14

With this installment, **Parts 11–13 are complete**: comparative analysis (§§11.1–11.5), open problems (§§12.1–12.11), and the reference archive (§§13.1–13.12) are written. Cumulative `wc -w` through Part 13 is ~99,600 words; remaining work is Parts 14–15 — Critical Scientific Synthesis and Research Bibliography — the final ~2,250-word envelope. All Level C/D and D/E flags from Parts 1–13 are consolidated in Part 12 and must be addressed in the synthesis and bibliography expansion.

## SESSION CONTINUITY RECORD

```
INSTALLMENT:            PHYS-D38-Inst-13.md
COVERAGE THIS SESSION:  Part 11 Comparative Analysis & Scientific
                        Relationships — ALL 5 LEAF SECTIONS: §§11.1–11.5
                        (biophysics vs physics, cross-domain table, shared
                        mathematical structures, analogy-vs-equivalence,
                        epistemic role). Part 12 Open Problems & Research
                        Frontiers — ALL 11 LEAF SECTIONS: §§12.1–12.11
                        (folding/aggregation/interactome-PTM, membrane
                        proteins, neural coding, criticality, connectome
                        sufficiency, quantum biology, active matter,
                        aging/Gompertz [WE-20], morphogenesis, origin of
                        life, contested Level D/E items). Part 13
                        Reference & Technical Archive — ALL 12 LEAF
                        SECTIONS: §§13.1–13.12 (glossary ~90 terms,
                        equation index 23 equations, symbol index, constants,
                        SI units, dimensionless numbers, biological
                        parameters, timeline, scientists, publications,
                        textbooks, primary literature). PARTS 11–13 COMPLETE.
APPROXIMATE WORD COUNT: ~6,375 words (exact `wc -w` in 00_metadata.json)
SOURCES CONSULTED:      plan/RECONNAISSANCE.md §6; plan/TOC_AND_ALLOCATION.md;
                        plan/BIBLIOGRAPHY.md (B01–B105); MASTER_DIRECTIVE.md
                        §5–§9; STANDARDS_ADDENDUM.md S2; Inst-01–12 continuity
                        records
KEY EQUATIONS/RESULTS:  G(x) = −k_BT ln P(x) landscape formalism; shared
                        structures: Markov processes, energy landscapes,
                        Kramers/Bell activated processes, scaling laws,
                        diffusion–reaction, partition functions; analogy
                        qualifications: HH≠neuron, attractor≠ANN,
                        criticality≠proven, fitness landscape≠potential,
                        quantum biology≠quantum computing, protocell≠cell;
                        WE-20: Gompertz hazard doubling ln2/γ ≈ 7.7 yr
                        (γ=0.09), hazard ratio h(80)/h(30) = e^4.5 ≈ 90;
                        k_BT(310K) = 4.28 pN·nm = 2.58 kJ/mol; RT/F ≈ 26.7 mV;
                        1 pA ≈ 6.24e6 ions/s; Landauer 2.97e-21 J at 310 K;
                        figure D38-11.1 (physics–biology boundary)
IMPORTANT CONCEPTS ESTABLISHED: biophysics as physics applied to evolved,
                        informational, nonequilibrium systems; cross-domain
                        boundary rulings table; analogy-vs-equivalence
                        discipline; epistemic roles (constraint discovery,
                        mechanism attribution, technology transfer); open
                        problems classified technical vs conceptual; all
                        carried flags consolidated in Part 12; glossary
                        compressed to ~90 terms (blueprint ~200 aspirational)
CROSS-REFERENCES CREATED: PHYS-D04 (Landauer, information thermodynamics),
                        PHYS-D07 (statistical mechanics tools), PHYS-D08/D09
                        (continuum/fluid borrowing), PHYS-D10 (acoustics),
                        PHYS-D11/D12 (electromagnetism), PHYS-D19 (molecular
                        physics boundary), PHYS-D20 (quantum biology),
                        PHYS-D24 (neuromorphic/BCI), PHYS-D39 (chemical
                        physics), PHYS-D40 (medical physics), PHYS-D41/D44
                        (experimental/AMO methods), PHYS-D42 (computational),
                        PHYS-D49/D50 (complexity/SOC)
UNRESOLVED RESEARCH QUESTIONS: all carried flags from Inst-1–12 persist;
                        consolidated in Part 12 §§12.1–12.11: ab initio folding
                        Level C; membrane-protein dynamics Level C/D; interactome
                        coverage Level C; prion/amyloid mechanism Level C;
                        neural coding unresolved Level C; criticality
                        SOC-vs-tuned Level C/D; connectome sufficiency
                        Level C/D; quantum biology Level C/D–E; active-matter
                        universality Level D; Gompertz mechanism Level C/D
                        (law itself Level A); morphogenesis quantitative gap
                        Level C; origin-of-life Level D/E; contested items
                        Level E; glossary compression Level — (documentation
                        limitation, not scientific)
KNOWN ERRORS REQUIRING REVIEW: Parts 1–13 complete. Remaining work: Parts
                        14–15 (Critical Synthesis + Bibliography) — final
                        ~2,250-word envelope. NOTE: Inst-13 wrote ~6,375
                        words (vs ~5,000–6,000 projected range), pushing
                        cumulative `wc -w` to ~99,617 and the projected
                        final to ~101,900 — marginally ABOVE the re-revised
                        ~100,000 target. Options for Inst-14: write Parts
                        14–15 at strict blueprint minimum (~2,250) and
                        accept ~101,800, or re-revise target_words once
                        more to ~102,000 at Inst-14 completion; decision
                        deferred to that session per allocation discipline.
                        All Level C/D
                        and D/E flags from Parts 1–13 consolidated in Part 12
                        and must be addressed in Part 14 synthesis and Part
                        15 bibliography expansion. Bibliography gaps flagged
                        across installments (Eigen, Kirkwood, Medawar, Wright;
                        MINFLUX, Neuropixels, expansion microscopy, pose
                        estimation, EPR/DEER, 2DES, NMR, MS, prion biophysics,
                        gecko adhesives, Rall dendrite model) must be resolved
                        or explicitly flagged in Part 15.
EXACT NEXT GENERATION TASK: Write PHYS-D38-Inst-14.md — Parts 14–15
                        (Critical Scientific Synthesis §§14.1–14.8 +
                        Research Bibliography §15 annotated ~50-entry
                        bibliography) at ~2,250 words, the FINAL installment.
                        Address all Part-12 open problems and Part-1–13
                        carried flags in synthesis; expand bibliography to
                        close flagged key gaps (Eigen, Kirkwood, Medawar,
                        Wright; MINFLUX, Neuropixels, expansion microscopy,
                        pose estimation, EPR/DEER, 2DES, NMR, MS, prion
                        biophysics, gecko adhesives, Rall) with verified real
                        references only. Update 00_metadata.json: version
                        1.4, status COMPLETE pending audit, actual_words to
                        final cumulative wc -w, sections_completed += Parts
                        14–15, parts_completed += 14–15. Then generate
                        audit/PHYS-D38_AUDIT.md per standards/AUDIT_PROMPT.md
                        before marking COMPLETE.
```
