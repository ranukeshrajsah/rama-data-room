---
title: "PHYSICS DOMAIN 43 — APPLIED PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/installments/PHYS-D43-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D43
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 43
domain_title: Applied Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "9,235 (this installment; cumulative 54,424/75,000)"
completion_status: "IN PROGRESS — Installment 7 (of 12 planned; see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 3–5 complete: terminology, mathematics (ODEs, statistics, similitude, FEM usage), and the full equation catalog of Part 5 (§§5.1–5.18)"
---
# PHYSICS DOMAIN 43 — APPLIED PHYSICS

```
DOCUMENT ID:            PHYS-D43
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          43
DOMAIN TITLE:           Applied Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      9,235 (this installment; cumulative 54,424/75,000)
COMPLETION STATUS:      IN PROGRESS — Installment 7 (of 12 planned; see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 3–5 complete: terminology, mathematics (ODEs, statistics, similitude, FEM usage), and the full equation catalog of Part 5 (§§5.1–5.18)
PRIMARY SUBJECTS:       Part 6 Theoretical Frameworks §§6.1–6.20 — model hierarchy, tribology/lubrication/contact/fatigue/fracture/creep/corrosion/solidification/welding/AM/vibration/aeroelastic/vehicle/rotor/reliability/quality/sensor/NDE/optimization/safety frameworks; Part 7 Part A phenomena §7.1–7.8 — tribology, contact, lubrication, wear, fatigue, fracture, creep, corrosion phenomena
RELATED DOMAINS:        PHYS-D01–D13, D26–D30, D36–D45, D49
MATHEMATICAL REQUIREMENTS: constitutive-model structure; dimensionless groups; distribution integrals (Greenwood–Williamson); modal/Fourier decomposition at usage level; probability frameworks (FORM/SORM, Bayesian updating); uncertainty budgets (GUM)
EXPERIMENTAL REQUIREMENTS: tribometer rigs; fatigue/fracture/creep rigs (Part 8 detail deferred); modal testing; corrosion cells; NDE calibration standards; SPC sampling plans
PRIMARY SOURCES:        Bowden & Tabor (1950); Johnson *Contact Mechanics* (1985); Anderson *Fracture Mechanics* (2017); Dowling *Mechanical Behavior of Materials* (2011); Hamrock/Schmid/Jacobson (2004); Gohar (2001); Szeri (2010); Blok (1937); Evans/Wagner–Traud corrosion theory; Kou (2003); Masubuchi (1980); Debroy et al. (2018); Childs (1993); Bisplinghoff/Ashley/Halfman (1955); Pacejka (1989/2012); Bendsøe (1989); Reason (1990); Swain & Guttmann THERP (1983); SAE ARP4761; IEC 61508/61511
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md [D43-B1–B165]: Jost (1966); Hertz (1882); Stribeck (1902); Archard (1953); Basquin (1910/33); Griffith (1921); Irwin (1957); Paris & Erdogan (1963); Coffin/Manson (1953–54); Miner (1945); Larson & Miller (1952); Norton (1929); Monkman & Grant (1956); Weibull (1951); Rice (1968); Milliken; Gillespie; Genta & Morello; Dixon & Hall; Cumpsty; Gülich; Kays & London; Iwnicki; Pacejka; Rausand & Hoyland; O'Connor; Modarres; Melchers; Fraden; Khandpur; Senturia; Lobontiu & Garcia; Randall; Giurgiutiu; Krautkramer; Rose; ASTM/ISO/IEC/SAE standard suite
KNOWN LIMITATIONS:      Installments 8–12 pending; Parts 7B–15 incomplete; most frameworks presented at "usage level" — full derivations deferred to cross-referenced theory domains (D09, D42, D08); several model-selection questions (creep-fatigue interaction model, corrosion-fatigue coupling, EHL starvation criteria) flagged Level C/D pending Part 7B–Part 10 treatment
NEXT INSTALLMENT:       PHYS-D43-Inst-08.md (Part 7 Part B phenomena §7.9–7.23 — solidification → welding → forming → AM → vibration → rotor → aeroelastic → vehicle → rail → rotating-machinery fluids → structural dynamics → sensors → NDE → reliability → human factors → failure analysis; + Part 8 Part A per TOC ~8,000 w)
```

**Installment:** 07 · **Parts covered:** Part 6 complete (§§6.1–6.20 — 20 frameworks) and Part 7 Part A (§§7.1–7.8 — 8 phenomena blocks). · **Evidence classification:** Levels A–E marked inline; empirical correlations and model-selection guidance flagged Level B/C; framework choices that remain research-open flagged Level D.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

Part 5 catalogued the *equations* of applied physics. Part 6 catalogues the *frameworks* — the structured models that turn isolated equations into predictive systems: constitutive laws, contact models, damage models, simulation hierarchies, certification architectures. The organizing idea is the model hierarchy introduced in §6.1: every framework occupies a rung between fundamental law and certified artifact, and choosing the right rung is itself the engineering judgment this treatise documents. Where Part 5 states equations, Part 6 states *when each equation family is the right tool, what its hidden assumptions cost, and what replaces it when assumptions fail.*

## 6.1 The applied-physics model hierarchy: law → constitutive model → empirical correlation → design code → certified artifact

Every prediction in applied physics is a stack of five layers. **Layer 1 — physical law:** conservation of mass, momentum, energy; thermodynamic identities; quantum-electrodynamic material constants. Level A, domain-independent, and essentially never used directly on a real component. **Layer 2 — constitutive model:** a mathematical closure relating stress to strain, current to voltage, flux to gradient — Hooke's law, Newtonian viscosity, Ohm's law, Fick's law, the linear-elastic fracture field. Level A for simple forms, degrading to Level B as nonlinearities, rate effects, and path dependence enter. **Layer 3 — empirical correlation:** power laws, master curves, dimensionless groups fitted to data — Archard's k, Taylor's n, Larson–Miller's C, the Paris constants. Level B/C; valid inside the tested envelope, dangerous outside it. **Layer 4 — design code:** the engineering reduction — allowable-stress tables, knockdown factors, partial safety factors, S–N curves with Marin factors, inspection intervals. Level B/C by construction; its authority is codification, not derivation. **Layer 5 — certified artifact:** the actual designed object — the airframe, the pressure vessel, the gearbox — whose fitness is argued through the whole stack plus testing, analysis, and quality assurance [Level A for the hierarchy itself; B–E for individual rungs; framework after the applied-physics method of Part 1.6].

The hierarchy is also an *uncertainty amplifier analysis*: errors and idealizations compound upward, which is why code margins grow as models move from layer 2 to layer 4, and why a certified artifact carries test evidence the laws alone cannot provide. Two corollaries recur throughout this part: (i) **a model is only as good as its calibration data** — extrapolation in temperature, scale, or duty cycle is the dominant failure mode of empirical frameworks; (ii) **frameworks are chosen by failure mode, not by availability** — one does not pick a fatigue model because it is implemented; one picks the model whose assumptions match the dominant damage mechanism [Level A for the epistemics; the method is the applied-physics method].

## 6.2 Friction/lubrication frameworks: hydrodynamic, EHL, boundary, mixed

The lubrication-framework ladder maps the Stribeck curve of §5.2 onto distinct physical models, each replacing the last as film thickness falls toward surface separation:

- **Hydrodynamic (full-film) theory:** Reynolds' equation ∂/∂x(h³/μ·∂p/∂x) + ∂/∂z(h³/μ·∂p/∂z) = 6U·∂h/∂x governs pressure generation in a converging wedge; bearing design uses Sommerfeld number S = (μN/P)·(R/c)². Assumption: surfaces do not touch; valid when film thickness h ≫ composite roughness σ. Level A for the equation; bearing coefficients Level B [Szeri D43-B41, Hamrock D43-B42].
- **Elastohydrodynamic lubrication (EHL):** in concentrated contacts (gears, rolling bearings) pressure reaches GPa-scale, elastically flattening the surfaces and raising viscosity by orders of magnitude (Barus/Gold equation η = η₀e^{αp}, α ≈ 2×10⁻⁸ Pa⁻¹ for mineral oils). The Hamrock–Dowson formulas give central/minimum film thickness h_c, h_m as functions of dimensionless speed, load, and materials parameters — the working tool of gear and bearing design. Level B for the formulas; the physics (piezo-viscous + elastic + thermal coupling) is Level A [Hamrock D43-B42, Gohar D43-B43].
- **Boundary lubrication:** when h → σ, load is carried by adsorbed/boundary films (fatty acids, ZDDP-derived phosphate glasses); friction is governed by film shear strength τ ≈ τ₀ + αp (Bowden–Tabor adhesion framework). Level B [Bowden & Tabor D43-B6, Tabor D43-B40, Hutchings D43-B39].
- **Mixed-regime transition models:** engineering models (e.g., Greenwood–Johnson-type or look-up interpolation between regime asymptotes) stitch the regimes for bearing selection; scuffing risk is assessed separately via Blok flash temperature T_f = μ·W·|v₁−v₂|/(contact area × thermal effusivity sum) — the flash-temperature criterion remains the industrial scuffing screen [Level B; Blok D43-B121].
- **Starved and thermal EHL:** inlet starvation (finite oil supply) and shear heating degrade film thickness by 20–50% versus fully flooded predictions — increasingly handled by CFD-EHL coupling; research frontier, Level C/D [Gohar D43-B43].

The working practice across these regimes is a **film-thickness adequacy check**: compute h_min from the regime-appropriate formula (Reynolds bearing theory for journal bearings, Hamrock–Dowson for concentrated contacts), compare against composite surface roughness σ = √(σ₁² + σ₂²), and require a safety factor h_min/σ ≥ 3 for full-film assurance or accept a mixed-regime design with explicit boundary-film chemistry. Where the check fails, the engineering response is geometric (larger radius, higher speed, better surface finish) rather than a different equation — the framework is prescriptive about which knob moves which term [Level B; Hamrock D43-B42, Gülich D43-B91 for pump-bearing analog].

**Figure 6.2.1 (schematic, to be rendered):** a log-scale Stribeck-style map: abscissa sliding speed (or Sommerfeld number), ordinate friction coefficient; four regime bands labeled boundary/mixed/hydrodynamic/EHL with film-thickness-to-roughness ratio h/σ annotated on the top axis (h/σ ≫ 1 full film; ~1 mixed; ≪1 boundary). Caption: "Each regime is governed by a different constitutive closure — Reynolds equation, EHL film formulas, or boundary-film shear — and the transitions occur where h ≈ σ, not at fixed speed." Evidence level: schematic; regime physics Level A/B.

## 6.3 Contact mechanics frameworks: Hertz, elastic-plastic, Greenwood–Williamson, Cattaneo–Mindlin

- **Hertz elastic contact:** the §5.3 equations are the baseline for elastic concentrated contacts; they assume parabolic gap, small strains, and purely elastic response — adequate until mean pressure p_m ≈ 1.1·Y·σ_y (the elastic limit, Y ≈ 1.6 for Poisson 0.3 under a rigid flat punch idealization; Johnson's book gives the canonical factors). Level A [Johnson D43-B44, Hertz D43-B7].
- **Elastic-plastic contact:** beyond the elastic limit, Johnson's expanding-cavity and fully plastic models (p_m saturating near 3·σ_y) treat Brinell-type indentation and heavily loaded asperities; hardness H ≈ 3σ_y is the engineering anchor. Level B [Johnson D43-B44].
- **Rough-surface models:** Greenwood–Williamson treats the interface as N spherical asperities of radius β with Gaussian summit heights; real contact area A_r ∝ W/(β·σ_s)·(asperity density factor) — independent of nominal pressure to first order, which is the deep result explaining why friction ∝ load. Level B [Johnson D43-B44].
- **Tangential contact:** Cattaneo–Mindlin solves the stick-slip annulus for a Hertz contact under tangential force Q < μP, giving partial slip that governs fretting fatigue initiation — the reason fretting cracks nucleate at the slip-annulus boundary. Level A for the elasticity; Level B for its direct use in fretting-life prediction [Johnson D43-B44, Dowling D43-B46].

**Worked example — Greenwood–Williamson-style real area of contact (real numbers).** A ground steel surface carries load W = 500 N through N = 10⁶ contacting asperities (effective summit density for a lapped surface, order-of-magnitude — flagged Level C), each junction shears at τ ≈ 200 MPa (boundary-film shear strength, Level C). If junctions grow until τ·A_r = W (fully plastic junctions, the Bowden–Tabor/Archard-consistent limit): A_r = 500 N/(200×10⁶ Pa) = 2.5×10⁻⁶ m² = 2.5 mm². If the nominal contact patch is A_n = 100 mm², the real/apparent area ratio is 0.025 — the classic result that real contact area is ~1–3% of apparent for metal pairs [Level B framework; N and τ Level C illustrative]. **Unit check:** N/(N/m²) = m² ✓; the conclusion (A_r ∝ W, independent of A_n) is the framework's content — nominal pressure does not enter, which is why doubling the patch size does not halve the stress per junction. This is also why Archard's V = kWL/H has k as a materials-pair constant rather than a pressure function.

## 6.4 Fatigue frameworks: stress-life, strain-life, crack-growth, damage-tolerance; rainflow

Four complementary frameworks cover the fatigue space (§5.5 supplied the equations; here the *selection logic*):

- **Stress-life (Basquin + Marin + mean-stress correction):** for high-cycle fatigue of nominally elastic components — the default for shafts, bolts, and most rotating machinery. Requires an endurance-limit or fitted S–N curve and Marin factor corrections for size, surface, temperature. Level B for the model; Level C for constant accuracy [Dowling D43-B46, Budynas D43-B29].
- **Strain-life (Coffin–Manson + Neuber notch correction):** for low-cycle fatigue where nominal stress exceeds yield locally — press fits, notches, bolted joints in tension-tension cycling. The elastic–plastic strain amplitude drives life; mean-stress corrections are less standardized than in HCF. Level B [Dowling D43-B46, Socie/Fatemi critical-plane extension B95].
- **Crack-growth (LEFM/EPFM + Paris family):** for components with known or assumed initial flaws — the damage-tolerance philosophy. Life = ∫ da/(CΔK^m) from a₀ to a_c; initial flaw size a₀ is the dominant uncertainty, which is why NDE capability (Part 8) couples directly to life prediction. Level B [Anderson D43-B47/48, Paris & Erdogan B13].
- **Damage-tolerance design philosophy:** three certification philosophies organize the *usage* of these frameworks: **safe-life** (life demonstrated below scatter band with replacement before retirement), **fail-safe** (multiple load paths + inspection such that a single failure is survivable), and **damage-tolerance** (assumed initial damage grows detectably before reaching critical). The philosophy choice precedes the model choice — it defines what the analysis must prove [Level A for the taxonomy; B for quantitative criteria].

The three philosophies differ not in physics but in *epistemic allocation*: safe-life assumes the material/geometry is sufficiently understood that a demonstrated minimum life suffices (aircraft engine disks historically); fail-safe assumes individual failure is possible but system-level redundancy absorbs it (multiple spars, crack stoppers); damage-tolerance assumes flaws exist and manages them through inspection intervals — the analysis must show that a flaw at the detection threshold grows to critical size in *two inspection intervals* (the standard two-interval rule), which makes inspection capability part of the design equation rather than an afterthought. Fatigue scatter (typically factor ~3–5 on life even in controlled tests) is what forces these philosophies — deterministic life prediction alone cannot certify a component [Level B; Dowling D43-B46, Anderson D43-B47].
- **Cycle-counting frameworks:** rainflow counting (ASTM E1049) converts irregular load histories into equivalent reversal cycles for Miner summation; the Downing–Socie algorithm is the reference implementation. Critical-plane methods (Fatemi–Socie) extend to multiaxial, non-proportional loading where scalar stress-life fails. Level B for rainflow; Level C for critical-plane multiaxial models [Fatemi & Socie B95, Downing & Socie B96].

**Worked example — rainflow counting + Miner damage (real numbers).** A notched bracket sees the strain/stress history (in units of alternating-equivalent stress amplitude applied to a known S–N curve): peaks 100, −60, 120, −40, 80 MPa (simplified turning-point sequence). Rainflow extraction yields three closed cycles plus a residue: approximately cycles of range 160 MPa (100→−60), 180 MPa (−60→120), and 120 MPa (120→−40→80 residue closed at end). Assume the component's S–N (Basquin form σ_a = 800·N_f^{−0.09}, Level C illustrative) and fully reversed equivalent amplitude σ_a = Δσ/2. For the 180 MPa-range cycle: σ_a = 90 MPa → N_f = (800/90)^{1/0.09} = (8.889)^{11.11} ≈ e^{11.11·ln8.889} = e^{11.11×2.185} = e^{24.28} ≈ 3.5×10¹⁰ — effectively infinite; the point of the example is the *procedure*: each range converts to N_f via the S–N curve and damage D = Σ n_i/N_fi accumulates (here ≈ 3 cycles of ~10¹⁰-life each → D ≈ 10⁻¹⁰, negligible — correctly signaling the stress levels are far below fatigue relevance). **Unit check:** Δσ in MPa → σ_a in MPa → N_f dimensionless cycles ✓. Real applications use thousands of reversals from flight/load spectra; this miniature demonstrates the counting→damage pipeline and, importantly, that rainflow must be applied to *strain* (or stress at the critical plane) not raw load.

## 6.5 Fracture frameworks: LEFM, EPFM, and the three design philosophies

- **LEFM (K-field):** K_I = Yσ√(πa) characterizes the near-tip field for small-scale yielding; K_Ic (ASTM E399, thickness-corrected plane-strain) is the material property; failure when K_max ≥ K_Ic or when da/dN reaches instability K_c(a) — the K–R-curve for tearing materials [Anderson D43-B47/48, B23]. Level A/B.
- **EPFM (J-integral, CTOA/CTOD):** J = J_Ic replaces K for large-scale yielding; J-dominance requires specimen geometry constraints (J-Q theory, Loss-of-J-dominance corrections); essential-work-of-fracture and CTOA methods cover fully plastic thin-sheet tearing [Anderson D43-B47, B127]. Level A for J theory; Level C for specimen-transfer accuracy.
- **Dynamic fracture:** crack speeds approaching the Rayleigh wave speed (~0.5–0.6 c_R fraction of material wave speed... typically expressed as v_crack/c_R ≈ 0.3–0.6 observed) introduce inertia corrections (K_d = k_d(v)·K_static); relevant to pressurized-vessel burst and pipeline rupture arrest — arrest toughness K_Ia > K_Ic is required for running cracks to stop [Level B; Anderson D43-B47].
- **Constraint and specimen geometry:** K_Ic measured in plane strain requires thickness B ≥ 2.5(K_Ic/σ_y)² (ASTM E399 validity criterion); thinner sections yield apparent toughness K_Q that overstates the material property — the thickness effect is why ship plate and aircraft skin use J-based or CTOD criteria instead. Level A [Anderson D43-B48, B23].
- **The three philosophies** (safe-life/fail-safe/damage-tolerance, §6.4) map onto fracture practice: damage-tolerance requires a demonstrated inspection capability whose smallest detectable flaw a_NDE satisfies a_NDE < a_crit with margin — linking POD (Part 8) directly to fracture mechanics. Level A for framework; POD thresholds Level C.

## 6.6 Creep frameworks: Norton, Larson–Miller, Kachanov–Rabotnov damage mechanics

- **Phenomenological laws:** Norton power law and Larson–Miller master curves (§5.7) remain the engineering workhorses for isothermal component life; Monkman–Grant links rate to ductility. Level B [Norton B126, Larson & Miller B17, Monkman & Grant B128].
- **Continuum damage mechanics (CDM):** Kachanov–Rabotnov internal-variable models add a damage variable D (0→1) whose evolution couples to the constitutive law — σ_eff = σ/(1−D)^m — enabling finite-element implementation of creep rupture with spatially varying stress/temperature. The Rabotnov form (1−D)^{−ν} is standard in turbine-disk and boiler-tube life codes. Level B for the framework; Level C for parameter universality [Dowling D43-B46, Rausand & Hoyland D43-B143].
- **Creep–fatigue interaction:** cyclic plasticity + hold-time creep damage summed via Robinson–Taira-type rules (frequency-modified, ductility-exhaustion, or strain-range partitioning models). Model selection remains case-dependent — flagged unresolved from Inst-06; the honest statement is that no single interaction law is universally validated, and code practice (ASME III, API 579) codifies specific versions for specific geometries [Level C for models; B/C for code status].

The interaction is physically richer than damage summation suggests: hold time at tensile peak opens grain-boundary cavities that cyclic plasticity then links into cracks — so creep-fatigue damage is often *multiplicative* rather than additive, and tensile holds at zero frequency can be more damaging than fast cycling at the same strain range. The frequency-modified Coffin–Manson form Δε = (c1ν^{c3}N_f^{c2}) captures this empirically for specific alloy classes; ductility-exhaustion models track creep-strain accumulation toward ε_f; neither is universally validated across material systems — hence the Level C flag and the need for component-specific test data [Level C; Dowling D43-B46].

## 6.7 Corrosion frameworks: mixed potential, passivity breakdown, pitting, SCC, corrosion–fatigue coupling

- **Mixed-potential / Evans-diagram framework:** the §5.8 electrochemistry is the base layer; engineering use adds environmental severity parameters (chloride concentration, temperature, dissolved O₂, pH) as modifiers of i₀ and passivation potential. Level A for electrochemistry; Level C for environmental correlation to service life.
- **Passivity breakdown:** the passive film is metastable — breakdown potentials and metastable pitting transients (detected by potentiostatic noise/EN) give probabilistic pitting-initiation models; pit propagation then follows ohmic + diffusion-controlled kinetics inside the pit (the pit becomes its own electrochemical cell — Evans's "autocatalytic" mechanism). Level B [Fontana D43-B52, Jones D43-B53].
- **Crevice corrosion:** the occluded-geometry cell — oxygen depletion + metal-ion hydrolysis acidify the crevice (pH can drop below 2), destroying passivity locally; prevention is geometric (avoid crevices) rather than alloy selection. Level A for mechanism; B for modeling.
- **SCC mechanistic models:** two families — anodic dissolution (strain-enhanced dissolution at crack tip, e.g., carbonate SCC of pipelines) and hydrogen-assisted cracking (H₂ generation/entry → decohesion; hydrogen embrittlement overlaps). Mechanism identification (fractography: intergranular vs quasi-cleavage) precedes model choice; life prediction uses K_ISCC thresholds + da/dt laws (da/dt = A·K_I^n·exp(−Q/RT)-type). Level B for frameworks; Level C for quantitative life prediction [Jones D43-B53, Evans D43-B51].
- **Corrosion–fatigue coupling:** synergistic — cyclic stress ruptures passive films each cycle (film-rupture mechanism), exposing fresh metal; da/dN in corrosive environment can exceed inert-environment rates by 2–10× with near-threshold behavior; superposition (fatigue + SCC) models apply where both mechanisms operate. Level B for mechanisms; Level C for prediction [Dowling D43-B46].

## 6.8 Solidification frameworks: enthalpy method, phase-field preview, mushy-zone, hot tearing

- **Enthalpy method:** solves the Stefan problem numerically by treating latent heat as a source term distributed across the mushy zone — the standard foundry/AM solidification simulation framework (ProCAST/AM-model class tools). Level B for method; validation Level C [Dantzig & Rappaz D43-B60].
- **Mushy-zone models:** the two-phase region is modeled with permeability–Darcy flow (feeding flow), latent-heat release ∝ solid fraction derivative, and solute rejection per Scheil-with-diffusion (back-diffusion parameter α = D_s·t_f/L² interpolating Scheil↔lever rule — the practical fix for microsegregation prediction). Level B [Dantzig & Rappaz D43-B60, Flemings D43-B59].
- **Hot-tearing models:** hot-tearing susceptibility ∝ accumulated strain rate during the vulnerable solid-fraction interval (f_s ≈ 0.7–0.95) vs a material critical strain; coupled thermo-mechanical FE predicts crack-prone regions in castings and weld solidification. Level C for quantitative criteria [Dantzig & Rappaz D43-B60].
- **Phase-field preview:** diffuse-interface methods resolve dendrite tip morphology directly from capillarity + solute diffusion — research-level, not yet engineering practice; flagged Level D for production use [Dantzig & Rappaz D43-B60].

Two phenomena deserve mechanism-level attention because they control cast-weld defect formation: **macrosegregation** — interdendritic fluid flow driven by thermal and solutal buoyancy redistributes solute over centimeter scales (freckles, channel segregates); it is predicted by the same mushy-zone permeability model and prevented by stirring/magnetic damping or rapid solidification [Level B; Dantzig & Rappaz D43-B60]. **Shrinkage porosity** — the ~3–6% volume deficit on solidification must be fed by liquid flow through the mushy zone; when feeding pressure drops below the cavitation threshold, voids nucleate — the Niyama criterion (G/√Ṫ above a critical value) is the standard feeding-risk metric used in casting simulation [Level B; Flemings D43-B59].

## 6.9 Welding frameworks: Rosenthal heat flow, HAZ microstructure, residual stress, distortion

- **Heat-flow layer:** Rosenthal moving-source solutions (point/line, thick/thin plate) → cooling-time formulas (t_8/5, t_8/3) → HAZ thermal-cycle reconstruction. Level B [Kou D43-B58].
- **HAZ microstructure models:** CCT/TTT diagrams (Bain-lineage, B120) map thermal cycles to phase constituents; hardness prediction uses cooling-time–hardness correlations (e.g., Yurioka-type); Level B [Kou D43-B58, Porter & Easterling D43-B62].
- **Residual-stress frameworks:** three approaches — (i) inherent-strain / shrinkage-volume methods (each weld pass deposits incompatible plastic strain), (ii) thermo-mechanical FE with temperature-dependent yield, (iii) elastic superposition of measured/estimated shrinkage forces. Distortion prediction couples residual stress to structural compliance (angular distortion ∝ shrinkage force × span³/stiffness). Level B for methods; Level C for absolute accuracy [Masubuchi D43-B141].
- **Distortion & PWHT:** post-weld heat treatment relieves residual stress by creep relaxation above ~0.4–0.5 T_m; codes (ASME BPVC IX, B162; AWS D1.1, B161) specify when PWHT is mandatory. Level A for code existence; B for stress-relief effectiveness models.

## 6.10 Additive manufacturing frameworks: melt-pool models, defect criteria, microstructure links

- **Melt-pool thermal models:** Eagar–Tsai/Rosenthal-type moving heat sources adapted for AM — Gaussian or top-hat heat distribution, keyhole vs conduction-mode regimes distinguished by dimensionless keyhole number (or the Kh ≈ f(vaporization threshold)); melt-pool dimensions calibrated to in-situ pyrometry/thermography. Level B [Debroy et al. D43-B22, Gibson et al. D43-B61].
- **Defect criteria:** lack-of-fusion maps (energy density E = P/v vs hatch spacing/overlap), keyholing threshold (normalized enthalpy or porosity onset models), balling for low-energy regimes; process maps (speed–power–hatch) are now standard practice — derived from thermal models + experimental validation. Level B for map construction; Level C for defect-free guarantees [Debroy D43-B22, ASTM F42 suite B164].
- **Microstructure–property links:** solidification rate G and thermal gradient R (Rosenthal-derived) set cell spacing λ ∝ (G·R)^{−1/2}-type relations → yield strength via Hall–Petch on cell walls; anisotropy traced to epitaxial columnar grains along build direction; residual stress from the same thermal field + constraint. Level B for mechanisms; Level C for quantitative property prediction [Debroy D43-B22, Porter & Easterling D43-B62].

## 6.11 Vibration frameworks: modal analysis, receptance/FRF, OMA, damping models

- **Modal analysis (EMA):** experimental modal analysis — measured FRFs decomposed into modes (ω_n, ζ_n, mode shapes) via curve-fitting (polyreference, pLSCF); the working tool for ground-vibration testing (GVT) and modal surveys. Level A for method [Rao D43-B34, Randall D43-B77].
- **Receptance/FRF methods:** the frequency-response function H(ω) = X/F (displacement/force, receptance) or accelerance ω²H is the complete linear-system description; multiple-input-multiple-output (MIMO) FRFs enable substructuring and model updating (analytical model corrected to match test FRFs — the standard CAE-validation loop). Level A [Rao D43-B34].
- **Operational modal analysis (OMA):** modal parameters extracted from output-only data (running machinery, in-flight aircraft) — no measured force; works when excitation is broadband and modes lightly damped; the basis of in-service monitoring. Level B [Randall D43-B77].
- **Damping models:** viscous (hysteresis-free, amplitude-independent), hysteretic/structural (frequency-independent, amplitude-dependent — the honest model for metals' material damping), Coulomb (dry friction, amplitude-dependent, non-smooth); Rayleigh damping C = αM + βK is the FE convenience form with limited physical basis — flagged as the usual modeling compromise [Level B; VDI 3830 damping guideline B155].

## 6.12 Aeroelasticity frameworks: strip theory usage, flutter speed, vortex shedding/Scruton

- **Strip/theodorsen theory usage:** classical flutter analysis reduces the lifting surface to 2-D airfoil sections (Theodorsen thin-airfoil theory) coupled to structural modes; the flutter determinant det[M p² + K − q·Q(k,M)] = 0 is solved by p-k or k-method iteration over Mach/reduced frequency — the framework behind every aircraft flutter clearance (MIL-A-8870/CMH-17 practice). Full 3-D CFD-CSD flutter is Level B/C; the strip framework remains Level A for conceptual design [Bisplinghoff D43-B63].
- **Flutter speed estimation:** binary flutter (bending–torsion coupling, typical of wings) vs single-degree stall flutter (bridge decks, sign structures — the Scanlan bridge-deck model); divergence speed q_D = stiffness/(∂L/∂α aeroelastic derivative) sets the static upper bound — flutter must occur below or near divergence margin. Level B [Bisplinghoff D43-B63, Holmes D43-B64].

The flutter mechanism is worth stating physically: in binary flutter, structural bending and torsion modes couple through aerodynamic damping terms that change sign — one mode's aerodynamic damping goes negative while extracting energy from the other; the coupled system then has an eigenvalue with positive real part (growing oscillation). In practice the clearance is demonstrated not by a single flutter speed but by a *flutter boundary* over the Mach–altitude envelope, plus a required margin (historically 1.15–1.2 via MIL-A-8870 practice) above any predicted or test-observed boundary — the margin absorbs model uncertainty exactly as the §6.1 hierarchy predicts [Level B; Bisplinghoff D43-B63].
- **Vortex-shedding framework:** Strouhal shedding f_s = St·U/D drives resonant response when f_s ≈ f_n; the Scruton number Sc = 2δ_s·m_e/(ρD²) (δ_s structural log-decrement, m_e equivalent mass per length) quantifies susceptibility — high Sc suppresses lock-in; the design tool for chimneys, bridges, cables. Level B [Scruton et al. D43-B132].

## 6.13 Vehicle dynamics frameworks: bicycle model, Pacejka magic formula, multibody models

- **Linear bicycle model:** the §5.14 linear-tire model gives closed-form steady-state and transient handling — the conceptual framework for understeer gradient, neutral steer, and stability derivatives. Level B [Gillespie D43-B68, Genta & Morello D43-B69].
- **Nonlinear tire models:** Pacejka's magic formula F_y = D sin[C arctan(Bα − E(Bα − arctan Bα))] captures the full slip-angle curve including saturation — the industry-standard tire model for vehicle simulation (its 1989 "wheel slip magic formula" paper, B19, is the primary). Level B [Pacejka D43-B19/71, Milliken D43-B70].
- **Multibody vehicle models:** Adams/RecurDyn-class multibody dynamics assemble rigid/flexible bodies with tire, suspension, and powertrain subsystems for full-vehicle simulation — the engineering framework for ride/handling/braking studies; real-time versions feed driving simulators. Level B for tool class; model fidelity Level C [Shabana D43-B140].

## 6.14 Rotor dynamics frameworks: Jeffcott/Laval, FE rotor models, bearing coefficients, stability

- **Jeffcott/Laval rotor:** the §5.15 single-mass model is the canonical teaching and first-pass design tool — critical speeds, unbalance response, critical-speed passage transients. Level A for the model [Den Hartog D43-B35].
- **Finite-element rotor models:** consistent-mass beam elements + gyroscopic matrices + bearing stiffness/damping → Campbell diagrams with mode shapes; the standard for multi-disk compressors/turbines; API 617-style separation-margin requirements codify the acceptance criteria. Level A for method; Level B for margin values [Childs D43-B36, Wittenburg D43-B33].
- **Bearing-coefficient models:** fluid-film bearings characterized by 8 coefficients (k_xx, k_xy, c_xx, c_xy...) from Reynolds-equation solution (Lund's perturbation method); tilting-pad bearings reduce cross-coupled stiffness → suppress oil whirl; anisotropic bearings split criticals (horizontal/vertical pairs). Level B [Childs D43-B36].
- **Stability framework:** oil whirl onset ~0.42–0.48× first critical; oil whip locks to running speed above first critical; seal cross-coupled stiffness (Alford-type forces) can destabilize at higher speeds — the modern stability criterion combines bearing + seal + aerodynamic cross-coupling. Level B [Childs D43-B36].

## 6.15 Reliability frameworks: Weibull analysis, FMEA/FMECA, FTA, FORM/SORM, Bayesian updating

- **Life-data analysis:** Weibull/exponential/lognormal fitting to failure and censored data (MLE with likelihood for suspensions); Weibull++/ReliaSoft-class tools; goodness-of-fit tests (Anderson–Darling for Weibull). Level A for method [Weibull B18, Modarres D43-B82, Rausand & Hoyland D43-B143].
- **Inductive methods:** FMEA/FMECA (MIL-STD-1629A, B160) ranks failure modes by RPN/severity-criticality; FTA decomposes top events via AND/OR gates with basic-event probabilities; both are mandatory elements of certification safety cases (SAE ARP4761, B159). Level A for methods; Level C for RPN arithmetic validity [Reason D43-B144, Swain & Guttmann B142].
- **Structural reliability methods:** FORM (Hasofer–Lind) and SORM map the failure surface in standard-normal space giving β and pf; Monte Carlo for complex problems; load/resistance factor calibration (LRFD) derives from target β. Level B for methods; code calibration Level C [Melchers D43-B84].
- **Bayesian updating:** inspection findings (NDE results, condition-monitoring alarms, fleet data) update prior failure models — posterior distributions for damage state feed remaining-life prediction; the mathematical spine of condition-based maintenance and digital-twin certification. Level B; deployment practice Level C [Rausand & Hoyland D43-B143, Modarres D43-B82].

Bayesian updating deserves emphasis because it is the only framework in §6.15 that *reduces* uncertainty with evidence rather than assuming it: a prior Weibull life distribution updated by, say, a fleet's first 5,000 failure-free hours shifts the posterior mean life and narrows its credible interval — the mechanism by which field data corrects MIL-HDBK-217-style generic predictions (which are notoriously pessimistic for modern parts) and by which inspection results update crack-growth posteriors in damage-tolerance programs [Level B; Rausand & Hoyland D43-B143].

## 6.16 Quality/statistical frameworks: SPC, capability, acceptance sampling, DMAIC, lean

- **SPC:** Shewhart control charts (X̄-R, p, c, u) with Western Electric run rules detect special-cause variation; process-capability indices C_p = (USL−LSL)/6σ and C_kk = min[(USL−μ)/3σ,(μ−LSL)/3σ] quantify margin; standard in every production line [Level A; Shewhart B3].
- **Acceptance sampling:** Dodge–Romig single/double sampling plans by AOQL/AQL with OC curves; still legally mandated in many procurement specs despite ANSI/ASQ Z1.4 superseding the original tables [Level A; Dodge & Romig B111].
- **Six Sigma / DMAIC:** define–measure–analyze–improve–control structure with 6σ-equivalent defect-rate framing; the statistical machinery overlaps SPC but adds DOE (design of experiments) and process-improvement methodology [Level B; Keller & Pyzdek B114].
- **Lean production:** Ohno's TPS waste taxonomy (muda/mura/muri), just-in-time, kanban, jidoka — a *systems* framework rather than a statistical one; the physics connection is throughput/queueing theory (Kingman-type approximations) and variability propagation [Level B; Ohno B113].

## 6.17 Sensor frameworks: transduction chains, bridge theory, FBG, MEMS

- **Transduction chain model:** every sensor = measurand → primary transduction (strain→resistance, pressure→capacitance, acceleration→displacement) → signal conditioning → digitization; the framework organizes sensitivity budgets, noise, and error sources at each stage [Level A; Fraden B74, Khandpur B75].
- **Bridge measurement theory:** Wheatstone/strain-gauge bridges convert ΔR/R = GF·ε into voltage; full/half/quarter-bridge configurations trade sensitivity vs temperature compensation; self-heating and lead-resistance errors bounded by excitation voltage choice — the §3.9 vocabulary gains its measurement-theoretic structure here [Level A; Wheatstone B118, Fraden B74].
- **FBG interrogation physics:** Bragg wavelength λ_B = 2n_eff·Λ shifts with strain (∂λ/∂ε ≈ 1.2 pm/με... typical gauge factor ~1.2 pm/µε at 1550 nm) and temperature (∂λ/∂T ≈ 10–13 pm/°C); cross-sensitivity resolved by reference gratings or hybrid strain/temp measurement; WDM interrogation is the standard readout [Level A; Hill & Meltz B21].
- **MEMS sensing principles:** capacitive (comb-drive accelerometers), piezoresistive (gauge factor ~100–200 vs ~2 metals), resonant (frequency-output sensors with built-in ADC-like stability), thermal (thermopiles); damping physics (squeeze-film vs structural) sets bandwidth and Q — the framework connecting device physics to system bandwidth [Level A/B; Senturia B76, Lobontiu & Garcia B149].

## 6.18 NDE frameworks: UT beam physics, ET skin depth, RT contrast, AE, guided waves

- **Ultrasonic testing:** pulse-echo/through-transmission; beam spread (sin θ ≈ λ/D), near/far field transition N ≈ D²/4λ, attenuation mechanisms (scattering, absorption, grain noise in austenitic welds); flaw-sizing via amplitude comparison or time-of-flight (TOFD, phased-array focusing per ASTM E2491, B150). Level A for wave physics; Level B for sizing accuracy [Krautkramer B79, ASM NDE Handbook B81].
- **Eddy current:** skin depth δ = √(ρ/(πfμ)) (worked in Inst-05) sets penetration; impedance-plane analysis separates lift-off from flaw signals; pulsed EC and remote-field techniques extend to ferromagnetic tubes. Level A/B [ASM B81, ASTM suite B150].
- **Radiography:** contrast ∝ thickness×density×Z differences (Beer–Lambert μx); DR/CR digital radiography and XCT/tomosynthesis (ASTM E1316 terminology, B150; MIL-HDBK-1823A POD, B152) — probability of detection statistics are the reliability layer of NDE: POD(a) curves determine what flaw sizes a method can certify. Level B [B150–B152].
- **Acoustic emission:** transient elastic waves from crack growth/dislocation motion; Kaiser effect (emissions cease below prior max load) and Felicity ratio characterize damage; source characterization (location, mode) via sensor arrays; ASTM E1316/E976/E1106 cover terminology/response/calibration [Level B; ASM B81, B150].
- **Guided-wave NDT:** Lamb-wave dispersion relations ω(k) give mode families; pitch-catch/pulse-echo over meters of structure; mode conversion at defects; the framework for pipeline/panel SHM (Alleyne/Lowe/Cawley primaries B139; Rose's text B80). Level B [Rose B80, B139].

## 6.19 Optimization frameworks: topology optimization, DFM/DFA, reliability-based design

- **Topology optimization:** SIMP interpolation ρ^p penalizes intermediate densities; the compliance-minimization problem min C = FᵀU s.t. volume fraction ≤ V̄ solved by OC/MMA methods; Bendsøe's 1989 founding paper (B20) and Bendsøe–Sigmund's textbook (B90) are the canon. Manufacturing constraints (min member size, overhang, draft) are now embedded — the framework feeds AM design [Level A for method; B for production readiness].
- **DFM/DFA:** design-for-manufacture rules are physics-informed constraints (draft angles vs demolding force, wall thickness vs cooling time in casting, feature size vs minimum tool radius); concurrent engineering applies the §6.1 hierarchy backward — choosing layer-4-feasible geometries early [Level B].
- **Reliability-based design optimization (RBDO):** replaces deterministic constraints g(X)≥0 with probabilistic P_f ≤ target, optimizing via FORM inside the loop — the framework merging §6.15 reliability with §6.19 optimization; research-to-practice gradient, Level C [Melchers D43-B84].

## 6.20 Safety frameworks: defense-in-depth, ALARP, HAZOP/FTA/FMEA, Swiss-cheese, HFACS

- **Defense-in-depth:** layered protection — inherent safety (eliminate hazard), engineered barriers, procedural controls, administrative controls — each layer assumed imperfect; the organizing principle of nuclear/process safety [Level A; IEC 61508/61511, B156/B157].
- **ALARP:** "as low as reasonably practicable" — risk reduction required until cost/gross disproportionality stops it; the legal-ethical framework of UK-style safety law and process-industry practice [Level B].
- **HAZOP/FTA/FMEA suite:** HAZOP (guide-word deviation analysis on P&IDs), FTA (top-down logic), FMEA/FMECA (bottom-up component analysis), all feeding the safety case; SAE ARP4761 (B159) structures these for aircraft: FHA→PSSA→SSA→FTA/FMEA hierarchy [Level A for methods].
- **Swiss-cheese model:** Reason's latent/active failure framework — organizational defenses each have holes; accidents occur when holes align; human-factors layer connects to HFACS (human factors analysis and classification system) and THERP quantified human-error probabilities (B142/B144) [Level B for model; Level C for quantification].
- **Functional safety standards:** IEC 61508/61511 define safety integrity levels (SIL 1–4) via target failure probabilities and demand modes; ISO 26262 for automotive — the certification framework for safety-instrumented systems [Level A for standards existence; Level B for SIL derivation].

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (Part A: §7.1–7.8)

Part 5 gave the equations; Part 6 gave the frameworks. Part 7 describes the *phenomena themselves* — the physical mechanisms by which materials, contacts, and environments produce the behavior the equations approximate. Part A covers the solid-mechanics/tribology/corrosion cluster (§7.9–7.23 continue in Inst-08/09). Each subsection compresses the mechanism narrative that a single equation cannot carry; where a phenomenon has a mature quantitative model, the link back to Part 5/6 is made explicitly.

## 7.1 Tribological phenomena: stick-slip, junction growth, friction heating, third bodies, fretting, scuffing

**Friction at the asperity level:** real contact occurs at ~1–3% of nominal area (§6.3); friction arises from adhesion junctions sheared at each micro-contact plus ploughing of harder asperities through softer material. **Junction growth** (Bowden–Tabor): a junction under tangential load grows — its area expands until shear strength is reached — explaining why static friction > kinetic friction and why junction growth continues under dwell time (the mechanism behind seizure and "stiction" in precision mechanisms) [Level B; Bowden & Tabor B6]. **Stick-slip:** when the friction–velocity curve has negative slope (∂μ/∂v < 0, common in boundary/mixed regimes with velocity-strengthening then weakening films), the steady sliding state is unstable — the system oscillates between stuck and slipping; the canonical model is the mass-spring-slider on a falling-friction branch, producing sawtooth force traces familiar from earthquake faults (same mathematics, rate-and-state friction) and brake judder [Level B; Hutchings B39]. The stick-slip instability also has a constructive use: it is the actuation principle of friction drives and violin bows — controlled negative-slope friction converts smooth motion into useful periodic force. **Friction heating:** flash temperatures at asperity contacts reach hundreds of °C in milliseconds — Blok's partition-of-heat theory (B121) underlies both scuffing prediction and the thermal degradation of boundary films [Level B]. **Third-body layers:** wear debris accumulates between surfaces forming a mechanically mixed layer ("tribofilm") that can protect (glaze) or abrade; its composition (oxide, amorphous, metallic) is measurable by Raman/XPS and is now a design variable in formulated lubricants [Level B/C]. **Fretting:** small-amplitude oscillatory contact (bolt holes, shrink fits, spline teeth) produces debris + oxide debris beds ("fretting debris," typically iron oxides) plus crack nucleation at the stick–slip boundary predicted by Cattaneo–Mindlin partial slip (§6.3) — the leading cause of premature fatigue failure in assembled structures [Level B; Dowling B46]. **Scuffing/seizure:** catastrophic adhesive failure when flash temperature + pressure destroy the protective film — the welding of asperities then tearing; Blok flash temperature and the alternative "critical temperature" (intake-oil temperature rise) criteria remain the engineering screens [Level B; Blok B121].

## 7.2 Contact phenomena: Hertzian pressure, subsurface shear maxima, plasticity onset, micro-contact

Under a Hertzian circular contact, maximum pressure p₀ = 3P/(2πa²) sits at the surface center; subsurface stresses peak below the surface — maximum orthogonal shear stress at z ≈ 0.48a (for ν = 0.3) and maximum shear stress τ_max ≈ 0.31·p₀ at z ≈ 0.48a beneath the center; for line contact the maxima shift (z ≈ 0.78b, τ_max ≈ 0.30·p₀). These subsurface maxima explain why rolling-contact fatigue (bearings, gears) initiates *below* the surface — white-etching layers and spall initiation at ~0.5b depth are textbook signatures [Level A; Johnson B44, Harris B38]. **Plasticity onset:** subsurface yield begins when τ_max reaches k (shear yield) — the elastic limit corresponds to mean contact pressure p_m ≈ 1.1·Y·σ_y; beyond it, a plastic zone grows from the subsurface shear max toward the surface — fully plastic contact gives p_m ≈ 3σ_y (Brinell hardness relation) [Level B; Johnson B44]. **Micro-contact of rough surfaces:** nominally flat rough surfaces touch at discrete junctions whose population and size follow the summit-height distribution (§6.3 GW framework); as load increases, existing junctions grow and new ones engage — the real-area/load proportionality emerges from this statistical ensemble rather than any single asperity law [Level B; Johnson B44]. **Figure 7.2.1 (schematic, to be rendered):** Hertzian contact cross-section — parabolic pressure distribution p(r) = p₀√(1−r²/a²), subsurface τ_max contours peaking at z ≈ 0.48a beneath center, plastic-zone boundary sketched for overloaded case; annotations give p_m = (2/3)p₀ and the subsurface yield location. Caption: "Subsurface shear maxima — not surface stress — initiate rolling-contact fatigue; the plastic zone boundary marks where the elastic Hertz model ends." Evidence level: schematic; stress field Level A.

## 7.3 Lubrication phenomena: hydrodynamic wedge, EHL film collapse/starvation, viscosity–pressure, thermal effects

**Hydrodynamic wedge:** a converging gap drags fluid via Couette action; pressure builds until it supports the load — the physics of journal bearings, thrust pads, and gear-mesh inlet regions; Reynolds cavitation (film rupture at divergent region) sets the pressure boundary condition. Level A [Szeri B41]. **EHL film collapse:** in concentrated contacts the film is only ~0.1–1 μm thick; it collapses catastrophically when speed drops, load rises, or viscosity falls — the "EHL collapse" boundary in bearing operation maps to the Stribeck curve's mixed regime; starvation (inlet not fully flooded) reduces film 20–50% below fully-flooded predictions [Level B; Hamrock B42, Gohar B43]. **Viscosity–pressure effect:** mineral oils' viscosity rises ~10⁴× at GPa contact pressures (Barus α ≈ 1.5–2.5×10⁻⁸ Pa⁻¹) — this is what makes EHL possible at all; without piezo-viscosity the film would be an order thinner [Level B; Hamrock B42]. **Thermal effects in EHL:** shear heating in the inlet and film reduces effective viscosity — thermal reduction factors can cut predicted film thickness by 30%+ at high slide-to-roll ratios; fully thermal EHL (Greenwood/Gupta-type flash-temperature corrections) is the current modeling frontier for high-speed gears [Level B/C; Gohar B43].

## 7.4 Wear phenomena: adhesive, abrasive (two-/three-body), fatigue pitting, corrosive, fretting, erosion, cavitation

- **Adhesive wear:** junction growth + shear produces material transfer — the Archard law's physical basis; severe adhesive wear (scuffing) vs mild (oxidational) are distinguished by debris chemistry (metallic transfer vs oxide debris) [Level B; Archard B9, Hutchings B39].
- **Abrasive wear:** hard particles/asperities cut grooves — two-body (fixed counterface, like sandpaper) vs three-body (loose particles between surfaces, like lapping compound); hardness ratio >1.2 prevents abrasion (the materials-selection rule); wear rate ∝ hardness ratio inverse and load [Level B; Hutchings B39].
- **Fatigue wear:** cyclic contact stresses nucleate subsurface cracks (§7.2) that propagate to the surface as pits/spalls — the dominant gear/bearing wear mode; pitting life follows Lundberg–Palmgren-type statistics (Weibull life distribution over stressed volume — the theoretical root of the ISO 281 bearing-life L₁₀ = (C/P)^p form) [Level B; Harris B38, Zaretsky B37].
- **Corrosive wear:** wear + corrosion synergy — tribofilm removal exposes fresh metal accelerating both; the wear-corrosion interaction is multiplicative not additive [Level B; Fontana B52].
- **Fretting:** §7.1 — debris beds + crack nucleation; distinct from sliding wear by its small amplitude and partial-slip contact [Level B].

The unifying thread across all seven wear modes is the **energy pathway**: every wear mechanism converts mechanical work into either plastic deformation (adhesive/abrasive cutting), surface-energy creation (crack advance in fatigue wear), or chemical free-energy change (corrosive wear). The Archard coefficient k is therefore interpretable as a partition fraction — the share of frictional work going into wear-irrelevant channels (heat, elastic storage) versus material removal — which is why k spans 10⁻⁸ (mild oxidational) to 10⁻² (severe adhesive) across the tribology literature [Level B; Hutchings B39, ASM Handbook B45].
- **Erosion:** particle/slurry impingement removes material by cutting + fatigue; erosion rate ∝ velocity^n (n ≈ 2–3 for metals) and angle-dependent (peak at 20–30° for ductile metals — cutting mechanism — vs 90° for brittle — fatigue mechanism) [Level B; Hutchings B39].
- **Cavitation erosion:** collapsing vapor bubbles produce micro-jets and shock waves pitting surfaces — pump impellers, propellers, hydraulic valves; incubation period then acceleration as pits concentrate stress [Level B].

## 7.5 Fatigue phenomena: initiation sites, striations, beach marks, mean stress, notch sensitivity, corrosion fatigue, creep-fatigue

**Crack initiation** occurs where the local stress/strain amplitude peaks: surface-initiated at persistent slip bands (PSBs — the extrusion/intrusion ridge mechanism of Stage I cracking), notches, and corrosion pits; subsurface-initiated at inclusions (alumina, sulfides) and defects where hydrostatic tension + shear concentrate — explaining why clean steels and shot-peened surfaces shift initiation sites and extend life [Level B; Dowling B46]. **Stage II propagation** produces characteristic **striations** on fracture surfaces — one striation per cycle, spacing ∝ da/dN (typically 0.1–1 μm at 10⁻⁸–10⁻⁷ m/cycle growth rates); striation spacing is the forensic tool connecting a fracture surface back to the Paris-law growth rate [Level A for the mechanism; B for quantification]. **Beach marks** are macroscopic arrest lines marking overload pauses or environment changes — the "tide marks" of fatigue history readable by fractography [Level A]. **Mean-stress effects:** tensile mean stress accelerates growth (Goodman-type corrections; physically via crack-closure reduction — Elber's closure concept reduces effective ΔK) [Level B; B124/B125]. **Notch sensitivity:** q = 1/(1+a/r) with Neuber/Peterson notch-radius a — sharp notches raise K_t but fatigue notch factor K_f saturates because the highly stressed volume is tiny; the size effect compounds it [Level B; Dowling B46]. **Corrosion fatigue:** passive-film rupture each cycle (§6.7) — synergistic acceleration, near-threshold sensitivity; hydrogen charging from cathodic protection can *worsen* fatigue — the reason cathodic protection of high-strength steels requires potential limits [Level B; Jones B53]. **Creep-fatigue interaction:** at T > ~0.4–0.5 T_m, hold-time creep damage superposes on cyclic damage — the interaction is non-linear (frequency-modified, ductility-exhaustion, or SRP models); hold times at peak tensile strain are far more damaging than compression holds (tension holds open creep cavitation) [Level B; Dowling B46].

Two more fatigue subtleties matter in practice: **small-crack effects** — cracks shorter than ~1–2 grain diameters grow faster than the long-crack Paris law predicts because they are embedded in the local grain-scale stress field (the El Haddad small-crack model ΔK_eff = ΔK·√(a/(a+a₀)) corrects this), which is why components can fail from "non-damaging" nominal stress levels if the microstructure is susceptible [Level B; Anderson B47]. **Overload effects** — a single tensile overload creates a residual compressive zone at the crack tip that retards subsequent growth (the "overload retardation" effect); compressive overloads accelerate it — the basis of load-spectra testing and proof-load strategies [Level B; Dowling B46].

## 7.6 Fracture phenomena: ductile tearing, cleavage, intergranular, transition temperature, dynamic effects

**Ductile fracture** proceeds by microvoid nucleation at inclusions → growth → coalescence into the characteristic cup-and-cone fracture; the dimpled surface records the void population; J-integral/CTOD quantify the tearing resistance (J-R curves) — stable tearing precedes instability in tough materials [Level A; Anderson B47, B48]. **Cleavage** is brittle crystallographic fracture along {001} planes in BCC steels — produces faceted, river-patterned surfaces; controlled by the fracture-stress σ_f across carbide particles (Stroh/Petch model lineage); the ductile-to-brittle transition temperature T_8dB... the temperature below which Charpy/CTOD collapse — is the defining structural concern for ferritic steels, shifted by neutron irradiation, strain rate, and constraint (thicker = more constraint = higher apparent transition) [Level B; Anderson B48]. **Intergranular fracture** follows grain boundaries — from temper embrittlement, SCC, or creep cavitation linking boundaries (the "rock-candy" appearance); mechanism identification by fractography precedes any life model [Level B]. **Dynamic fracture:** crack speeds up to ~0.5c_R involve inertia (K_d = k_d·K_static); arrest requires K_Ia > K_Ic under running conditions; relevant to pipeline rupture, pressure-vessel burst, and fragmenting failures — runaway fracture converts stored elastic energy to surface energy + kinetic energy of fragments [Level B; Anderson B47].

## 7.7 Creep phenomena: primary/secondary/tertiary stages, grain-boundary sliding, cavitation, relaxation vs creep

**Three-stage creep:** primary creep — dislocation multiplication/density evolution, decreasing rate; secondary (steady-state) — Norton-law regime, constant ε̇; tertiary — accelerating damage: void nucleation at grain boundaries/inclusions, necking, microcrack coalescence → rupture. The Monkman–Grant relation ε̇_ss·t_r ≈ ε_f links steady-state rate to rupture ductility — physically it says creep life is governed by accumulated strain reaching a critical value [Level B; Norton B126, Dowling B46]. In component terms, primary creep consumes a fixed small fraction of life (~5–10% typically) and tertiary accelerates from damage localization — which is why Larson–Miller extrapolation from secondary-stage data works: the *rate* in the Norton regime predicts the *time* to the strain-exhaustion point, and the master curve collapses temperature precisely because ε̇·t_r ≈ const encodes strain exhaustion [Level B; Larson & Miller B17, Monkman & Grant B128]. **Grain-boundary sliding** contributes at high homologous temperature (T > ~0.6 T_m) and fine grain sizes — Coble (grain-boundary diffusion, n ≈ 1) vs Nabarro–Herring (lattice diffusion) creep mechanisms have different stress exponents and activation energies; the transition grain size matters for alloy design (single-crystal superalloys eliminate boundaries → superior creep) [Level B; Dieter B50]. **Cavitation:** at high T/σ, grain-boundary voids nucleate (often at inclusions) and grow by diffusion or creep-controlled growth → intergranular rupture; the mechanism behind creep-rupture embrittlement and the reason heat-resistant steels are kept clean (low S, P) [Level B]. **Stress relaxation vs creep:** creep is constant-stress/time-dependent-strain; relaxation is constant-strain/time-dependent-stress — same underlying diffusion/dislocation physics, different boundary condition; relaxation governs bolt preload, press-fit loosening, and gasket seating — often the governing design limit at moderate T where creep strain is small but stress decay is significant [Level B; Dowling B46].

## 7.8 Corrosion phenomena: passivation/breakdown, pitting propagation, crevice chemistry, galvanic series, SCC mechanisms, hydrogen embrittlement

**Passivation:** the passive film (2–5 nm Cr₂O₃ on stainless, Al₂O₃ on Al, TiO₂ on Ti) forms when the metal dissolves faster than the oxide dissolves — a kinetic barrier lowering i_corr by 3–5 orders; breakdown initiates by Cl⁻ adsorption competing with O²⁻/OH⁻ in the film's defect structure (the point-defect model — vacancies/metal interstitials transport cations through the film) [Level B; Fontana B52, Jones B53]. **Pitting propagation:** once a pit stabilizes (depth > ~width escape), its interior becomes anodic and its mouth cathodic — the "differential aeration cell"; inside, metal-ion hydrolysis (Mⁿ⁺ + H₂O → MOH + nH⁺) drops pH to ~1–2 preventing repassivation — the autocatalytic mechanism; propagation rates follow ohmic + diffusion control (~mm/year for stainless in seawater once initiated) [Level B; Evans B51]. **Crevice chemistry:** §6.7 — O₂ depletion + hydrolysis acidification inside occluded geometries; the critical crevice chemistry can sustain pH < 2 indefinitely [Level A for mechanism; B for thresholds]. **Galvanic series:** in mixed-metal contact the more-active metal (anode) corrodes accelerated by the cathode's larger area — the area-ratio rule (small anode/large cathode is catastrophic); the galvanic series orders practical alloys for atmospheric/marine service but is environment-dependent — a ranking aid, not a law [Level B; Jones B53]. **SCC mechanisms:** two families — anodic dissolution at crack-tip strain zones (carbonate-bicarbonate pipeline SCC; classic caustic SCC) and hydrogen-assisted (H₂S cracking, cathodic-protection hydrogen charging of high-strength steels); mechanism identified by fractography + environment; thresholds K_ISCC and da/dt laws govern remaining-life assessment [Level B; Jones B53, Evans B51]. **Hydrogen embrittlement:** H enters steel at cathodic sites/traps (dislocations, interfaces, MnS inclusions — why Ca-treated clean steels resist HE); it reduces fracture toughness/cohesion — HE fracture is intergranular or quasi-cleavage; mitigation: material cleanliness, bake-out, potential control [Level B; Fontana B52].

The practical corrosion-phenomena hierarchy for design is worth stating: **uniform corrosion** is predictable by Faraday's law (§5.8) and managed by thickness allowance; **localized corrosion** (pitting, crevice, galvanic, SCC) is not predictable from average rates — it is managed by material/environment screening, design details (crevice avoidance, area-ratio control, stress relief), and inspection; **environmentally assisted cracking** (SCC, HE, corrosion fatigue) is managed by thresholds (K_ISCC, potential limits, ΔK thresholds) plus fracture-mechanics-based remaining-life analysis — the three phenomena demand three different engineering responses, which is why "corrosion rate" alone never characterizes service degradation [Level B; Jones D43-B53].

---

## Boundary note and hand-off

**Part 6 is now COMPLETE** (§§6.1–6.20): the five-layer model hierarchy, four lubrication regimes with the EHL framework, four contact-mechanics frameworks, four fatigue frameworks plus damage-tolerance philosophy, LEFM/EPFM fracture frameworks, creep constitutive + damage-mechanics + interaction frameworks, five corrosion frameworks, solidification (enthalpy/mushy-zone/hot-tear/phase-field), welding (heat-flow/HAZ/residual-stress/distortion), AM (melt-pool/defect criteria/microstructure links), vibration (modal/FRF/OMA/damping), aeroelasticity (strip/flutter/Scruton), vehicle (bicycle/magic-formula/multibody), rotor (Jeffcott/FE/bearing-coefficients/stability), reliability (Weibull/FMEA/FTA/FORM-SORM/Bayesian), quality (SPC/sampling/DMAIC/lean), sensors (transduction/bridges/FBG/MEMS), NDE (UT/ET/RT/AE/guided waves), optimization (topology/DFM/RBDO), and safety (defense-in-depth/ALARP/HAZOP-Swiss-cheese/HFACS/SIL). **Part 7 Part A** (§§7.1–7.8) delivered the eight core solid-mechanics phenomena blocks: tribology, contact, lubrication, wear, fatigue, fracture, creep, corrosion. **Part 7 Part B** (§§7.9–7.23: solidification through human factors and failure analysis) plus **Part 8 Part A** (testing practice §8.1–8.6) remain for Inst-08 per TOC (~8,000 w).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        43 — Applied Physics
CURRENT DOCUMENT ID:   PHYS-D43
CURRENT PART:          7 Part A (COMPLETE — §7.1–7.8 delivered);
                       Part 6 COMPLETE (§§6.1–6.20); Part 7 Part B pending
CURRENT CHAPTER:       Part 7 Part B boundary (§7.9)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.8); Part 2 complete (§§2.1–2.12);
                       Part 3 complete (§§3.1–3.14); Part 4 complete
                       (§§4.1–4.10); Part 5 complete (§§5.1–5.18);
                       Part 6 complete (§§6.1–6.20); Part 7 §7.1–7.8
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 §7.9–7.23; Part 8 §§8.1–8.12; Part 9 §§9.1–9.12;
                       Part 10 §§10.1–10.15; Parts 11–15 per TOC
APPROXIMATE WORD COUNT: ~54,424 cumulative (6,944 + 7,392 + 6,977 + 7,879 +
                       8,437 + 7,560 + 9,235) of 75,000 target
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md [D43-B1–B165]; worked examples
                       use Greenwood–Williamson real-area estimate
                       (A_r = 2.5 mm² on 100 mm² nominal, ratio 0.025,
                       N and τ flagged Level C) and rainflow+Miner
                       miniature pipeline (procedure demonstration,
                       D ≈ 10^-10 correctly signaling sub-critical
                       stress); figure 6.2.1 Stribeck-regime map and
                       figure 7.2.1 Hertzian subsurface-stress schematic
                       (both schematic, evidence flagged)
EQUATIONS DOCUMENTED:  framework-level only — Reynolds lubrication eq
                       (stated), Barus η=η0·e^(αp) α≈2e-8 Pa^-1, Blok
                       flash-temperature form T_f = μW|Δv|/(A·effusivity
                       sum), Hertz subsurface maxima (τ_max≈0.31p0 at
                       z≈0.48a circular / 0.78b line), elastic limit
                       p_m≈1.1Yσy vs plastic p_m≈3σy, GW A_r∝W
                       independence of nominal pressure, Strouhal
                       f_s=St·U/D + Scruton Sc=2δ_s·m_e/(ρD²),
                       Cattaneo–Mindlin partial-slip stick annulus,
                       FBG λ_B=2nΛ with ∂λ/∂ε≈1.2 pm/µε, ∂λ/∂T≈10–13
                       pm/°C, skin depth δ=√(ρ/πfμ), SIMP ρ^p,
                       ISO 281 L10=(C/P)^p via Lundberg–Palmgren
                       weakest-link, K_ISCC+da/dt SCC laws, CDM
                       σ_eff=σ/(1−D)^m Rabotnov form, creep
                       ε̇_ss·t_r≈ε_f Monkman–Grant physical reading,
                       pitting autocatalysis pH~1–2, hydrogen traps
                       (MnS/Ca-treatment)
IMPORTANT CONCEPTS ESTABLISHED: five-layer model hierarchy (law →
                       constitutive → empirical correlation → design
                       code → certified artifact) as the Part-6 spine;
                       regime-transition logic (models chosen by
                       failure mode, not availability); lubrication
                       regime map tied to h/σ ratio; GW result that
                       real contact area is ~1–3% apparent and
                       pressure-independent; damage-tolerance design
                       philosophy trio (safe-life/fail-safe/damage-
                       tolerance) preceding model choice; POD↔a_crit
                       linkage for NDE; creep damage mechanics as
                       FE-implementable rupture; corrosion mechanism
                       taxonomy (anodic dissolution vs hydrogen-
                       assisted SCC) tied to fractographic ID;
                       subsurface shear maxima as rolling-contact-
                       fatigue origin; striation spacing as fracture-
                       surface forensics; third-body/tribofilm as
                       design variable; starvation/thermal EHL
                       degradation factors; Scruton number as vortex-
                       shedding susceptibility metric; FORM/SORM as
                       the RBDO bridge; defense-in-depth + ALARP +
                       Swiss-cheese + SIL as the safety architecture
CROSS-REFERENCES CREATED: D09 (contact/continuum theory), D42
                       (numerical methods for CDM/FE), D08 (lubrication
                       fluid mechanics), D26–D28 (materials mechanisms),
                       D13 (electrochemistry fundamentals), D04
                       (metrology/uncertainty via GUM B26), ASTM
                       E399/E466/E1049/E2491/E1316, MIL-HDBK-1823A,
                       ISO 9712/20816/21940, IEC 61508/61511/61709,
                       SAE ARP4761, MIL-STD-1629A, ASME BPVC IX,
                       AWS D1.1, ISO/ASTM 52900, ASTM F42
UNRESOLVED RESEARCH QUESTIONS: creep-fatigue interaction model
                       selection STILL OPEN (Robinson-Taira vs
                       ductility-exhaustion vs SRP — flagged Level C,
                       needs Part 10.4 extreme-environment treatment);
                       corrosion-fatigue quantitative prediction
                       remains Level C; EHL starvation criteria and
                       fully-thermal EHL coefficients Level C/D;
                       phase-field solidification flagged Level D for
                       production use; critical-plane multiaxial
                       fatigue Level C; dynamic-fracture arrest
                       toughness K_Ia data sparse (Level B/C);
                       hydrogen-embrittlement thresholds for specific
                       alloys need datasheet-level verification;
                       RBDO and digital-certification methods Level C;
                       specific-speed/understeer-gradient notation
                       reconciliation STILL PENDING (carried from
                       Inst-06 — now due before Part 15);
                       TOC installment table still stale (carried).
                       Carried forward: Rosenthal papers, EN 1011-2,
                       De Haller primary, ISO 21940 renumbering — all
                       still flagged for Part 15 bibliography work;
                       ~50+ earlier uncited-but-discussed topics
                       largely resolved by B111–B165 but new flags
                       added this installment: Lundberg–Palmgren
                       1947 bearing-life papers, Elber crack-closure
                       1970, Stroh/Petch cleavage-model primaries,
                       Nabarro–Herring/Coble creep-diffusion
                       primaries, point-defect passive-film model,
                       Hasofer–Lind FORM paper, Scanlan bridge-deck
                       aeroelastic model, MIL-A-8870 flutter-clearance
                       spec, Kingman queueing approximation, ASTM
                       Z1.4/AQL sampling tables.
KNOWN ERRORS REQUIRING REVIEW: rainflow worked example uses a
                       simplified 5-point history yielding 3 cycles —
                       adequate for pipeline demonstration but real
                       histories need ASTM E1049 algorithm verification;
                       Basquin illustrative constants (σ_f'=800 MPa,
                       b=-0.09) are Level C generics — flagged inline;
                       GW worked example's N=10^6 asperities and τ=200
                       MPa are order-of-magnitude Level C — flagged;
                       "~0.31p0 at 0.48a" subsurface values are the
                       canonical ν=0.3 circular-contact results —
                       verify against Johnson table before Part 13
                       archive; FBG gauge factor ~1.2 pm/µε at 1550 nm
                       is standard but temperature-dependent — flag
                       for verification.
EXACT NEXT GENERATION TASK: Write PHYS-D43-Inst-08.md — Part 7 Part B
                       phenomena (§7.9–7.23 per TOC): solidification
                       (§7.9 dendrite growth, constitutional
                       supercooling, macrosegregation, shrinkage
                       porosity, hot tearing, mold-metal heat
                       transfer); welding (§7.10 HAZ thermal cycles,
                       residual stress, distortion, defects);
                       forming (§7.11 yield criteria, Lüders bands,
                       work hardening, springback, earing, redrawing
                       limit); AM (§7.12 melt-pool dynamics,
                       keyholing, balling, lack-of-fusion, residual
                       stress, anisotropy, powder-bed); vibration
                       (§7.13 resonance, beating, jump phenomena,
                       modal coupling, damping mechanisms, isolators);
                       rotor (§7.14 critical-speed passage,
                       subsynchronous whirl, oil whip, rub signatures,
                       thermal bow); aeroelastic (§7.15 divergence,
                       binary flutter, VIV lock-in, galloping,
                       buffeting); vehicle (§7.16 weight transfer,
                       roll steer, tire saturation, understeer/
                       oversteer transition, ABS/ESC); rail (§7.17
                       hunting, flange contact, curving, wheel/rail
                       wear, squeal); rotating-machinery fluids (§7.18
                       cavitation inception, passage vortex, tip
                       leakage, stall surge); structural dynamics (§7.19
                       wind vibration, footbridge crowd sync, seismic
                       amplification); sensors (§7.20 piezo leakage,
                       self-heating, FBG cross-sensitivity, MEMS
                       damping); NDE (§7.21 beam spread/attenuation,
                       skin effect, radiographic contrast, AE
                       generation, guided-wave mode conversion);
                       reliability (§7.22 bathtub regimes, wear-out vs
                       random, common-cause, hidden failures);
                       human factors (§7.23 slip/lapse/violation,
                       automation surprises, fatigue — physics-
                       adjacent, flagged appropriately); PLUS Part 8
                       Part A (§8.1–8.6 testing practice) if word
                       budget allows (~8,000 w per TOC — likely split:
                       Part 7B ~5,500 w + Part 8A ~2,500 w, or push
                       Part 8A to Inst-09; check TOC allocation).
```
