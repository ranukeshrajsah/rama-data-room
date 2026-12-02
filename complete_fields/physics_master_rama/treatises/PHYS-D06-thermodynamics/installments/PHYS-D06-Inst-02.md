---
title: "PHYSICS DOMAIN 06 — THERMODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/installments/PHYS-D06-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D06
department: "II — Classical and Continuum Physics"
domain_number: 06
domain_title: Thermodynamics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "6,710 (this installment, wc -w incl. markup; cumulative ~10,900)"
completion_status: "IN PROGRESS — Installment 2 of 9 planned"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Multivariable calculus, partial derivatives, differential equations, basic vectors"
primary_subjects: "Equilibrium thermodynamics, heat engines, entropy, phase transitions,"
---
# PHYSICS DOMAIN 06 — THERMODYNAMICS

```
DOCUMENT ID:            PHYS-D06
DEPARTMENT:             II — Classical and Continuum Physics
DOMAIN NUMBER:          06
DOMAIN TITLE:           Thermodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      6,710 (this installment, wc -w incl. markup; cumulative ~10,900)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 9 planned
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Multivariable calculus, partial derivatives, differential equations, basic vectors
PRIMARY SUBJECTS:       Equilibrium thermodynamics, heat engines, entropy, phase transitions,
                        chemical thermodynamics, irreversible thermodynamics (introductory)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D07, PHYS-D08, PHYS-D16,
                        PHYS-D20, PHYS-D24, PHYS-D26, PHYS-D34, PHYS-D39, PHYS-D41,
                        PHYS-D46, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Multivariable and vector calculus, exact differentials, Legendre
                        transforms, convex analysis, Jacobian identities, stability criteria
EXPERIMENTAL REQUIREMENTS: None assumed; domain experiments documented in Part 8
PRIMARY SOURCES:        Carnot 1824; Clausius 1850/1854/1865; Thomson 1851/1852;
                        Clapeyron 1834; Mayer 1842/1845; Joule 1843–50; Gibbs 1873–78;
                        Planck 1897; Carathéodory 1909
SECONDARY SOURCES:      Callen 1948/1985; Fermi 1956; Kittel & Kroemer 1988;
                        Kondepudi & Prigogine 2014; De Groot & Mazur 1962;
                        Truesdell 1980; Cardwell 1971
KNOWN LIMITATIONS:      Installments 3–9 pending; Parts 2b–15 incomplete
NEXT INSTALLMENT:       PHYS-D06-Inst-03.md (Part 4: Mathematical Foundations; Part 5: Laws & Equations)
```

**Installment:** 02 · **Parts covered:** Part 2b (§§2.10–2.21 — Gibbs through modern extensions and controversies) — *complete*; Part 3 (Fundamental Concepts and Terminology) §§3.1–3.13 — *begun, continues into Installment 03* · **Evidence classification:** Levels A–E marked inline where consequential.

> **SIGN CONVENTION (D06, restated and binding).** *Q* is heat transferred **to** the system; *W* is work done **on** the system. For quasi-static boundary (pV) work, δ*W* = −*p* d*V*: compression (d*V* < 0) gives positive work input, expansion gives negative work (the system does work on the surroundings). The first law reads **Δ*U* = *Q* + *W***. Path-dependent differentials are written δ; exact differentials of state functions are written *d*.

---

# PART 2b — HISTORICAL DEVELOPMENT, CONTINUED


![PHYS-D06 Thermodynamics: Planck blackbody spectra B_ν(T)](assets/plots/blackbody.png) <!-- asset:PHYS-D06-blackbody.png -->
## 2.10 Gibbs: *On the Equilibrium of Heterogeneous Substances* (1873–1878)

The single most consequential memoir in the history of thermodynamics appeared in three parts in the *Transactions of the Connecticut Academy of Arts and Sciences* between 1873 and 1878 (B11). Its author, **Josiah Willard Gibbs** (1839–1903), was a professor at Yale whose previous work had been in mathematics and engineering; he published the memoir essentially on his own initiative, with no fanfare, and initially with almost no readers.

Gibbs's achievement was to supply the machinery the founders had lacked. Carnot, Clausius, and Kelvin had treated simple systems — effectively single-phase fluids — and their cycles. Real thermodynamics, Gibbs saw, is the thermodynamics of *heterogeneous systems*: systems divided into phases (ice–water–steam), containing several chemical components, and admitting chemical reactions. Three inventions did the work:

1. **The chemical potential μ.** Gibbs defined for each component *i* in a mixture the partial molar free energy
   > μ_i = (∂G/∂n_i)_{T,P,n_j≠i},
   > the change in Gibbs free energy when one mole of component *i* is added at fixed temperature, pressure, and all other amounts. Chemical equilibrium, phase equilibrium, and reaction spontaneity are all conditions on the μ's: a system is in full equilibrium iff μ_i is the same in every phase that contains it and no reaction lowers G. This single concept unified what had been a zoo of special rules.
2. **The phase rule.** Counting independent intensive variables against equilibrium conditions, Gibbs derived
   > F = C − P + 2
   > for a non-reactive system of *C* components in *P* phases (at fixed overall composition constraints the count is reduced). The rule explains at once why a pure substance has a triple point and critical point but a generic mixture has a univariant curve network, and why the number of coexisting phases can never exceed C + 2. It is among the most economical theorems in all of science.
3. **The graphical method and the fundamental equation.** Gibbs represented equilibrium geometrically — tangent-plane constructions on the free-energy surface, the celebrated "Gibbs phase diagram" — and established the general relation
   > dU = T dS − p dV + Σ_i μ_i dn_i,
   > from which every equilibrium result follows by Legendre transformation and partial differentiation.

Recognition was delayed by decades. Gibbs had published in an obscure American journal; European thermodynamicists (who knew primarily engineering thermodynamics) largely ignored it until **Wilhelm Ostwald** encountered and championed the memoir in the 1890s, publishing a German translation and repeatedly citing Gibbs as the founder of chemical thermodynamics. By the turn of the century Gibbs's formalism was universal; today essentially every chemical engineer's textbook (B33, B34, B37) descends directly from it. The irony of the delayed recognition is itself instructive: the most general theory of equilibrium was produced by a theorist who never once touched an experiment.

## 2.11 Helmholtz's free energy and the Legendre-transformed potentials

While Gibbs systematized the whole hierarchy, **Hermann von Helmholtz** had anticipated its top element in 1882 ("Die Thermodynamik chemischer Vorgänge," *Sitzungsberichte der Königlich Preussischen Akademie*). Helmholtz introduced what we now call the **Helmholtz free energy**,

> F ≡ U − TS,   dF = −S dT − p dV + Σ μ_i dn_i (at fixed composition),

as the thermodynamic potential natural to the experimental conditions *T* = const, *V* = const: at fixed temperature and volume, spontaneous processes minimize *F*, and the maximum non-expansion work obtainable from a system at constant *T*, *V* is −Δ*F*. Helmholtz's physical insight was to identify which potential controls which experiment: a battery at constant temperature delivers work bounded by Δ*F*, not Δ*U*; a reaction in a flask at atmospheric pressure delivers non-expansion work bounded by Δ*G*. Gibbs completed the hierarchy — enthalpy *H* = *U* + *pV* for constant-pressure systems, and *G* = *H* − *TS* for the constant-(*T*, *p*) conditions of nearly all chemistry — but the structure, the Legendre duality among *U*, *F*, *H*, *G*, was Helmholtz's vision made rigorous (Part 4 develops the mathematics).

## 2.12 Planck: absolute thermodynamic temperature and the 1897 treatise

**Max Planck** (1858–1947) entered thermodynamics as a young physicist seeking to understand radiation, and left having written what is still regarded as the finest classical monograph on the subject: *Vorlesungen über Thermodynamik* (Leipzig: Teubner, 1897; eight editions through 1922; English translation by A. O. Bowman, 1917 — B13).

Planck's thermodynamic contributions:

- **Absolute thermodynamic temperature.** Where Kelvin had defined temperature via Carnot-engine ratios, Planck showed that the same scale can be derived from the entropy differential alone: a temperature *Θ* such that *dS* = δ*Q*_rev/*Θ* defines a scale that is absolute, independent of any thermometer substance. This "thermodynamic temperature" is the modern definition (Part 5).
- **The third law, in embryo.** Planck argued that entropy must vanish at absolute zero for every perfectly crystalline substance — the earliest formulation of what Nernst would sharpen into the heat theorem (§2.13).
- **The classical synthesis.** Planck's treatise organized the whole of equilibrium thermodynamics — gases, mixtures, phase changes, chemical equilibria — into a single rigorous deductive structure, and set the standard for axiomatic presentation that Callen would later radicalize.

Planck's radiation work of 1900–1901 (the blackbody law and the quantum hypothesis) grew directly out of thermodynamic reasoning about reversible radiation processes — a reminder that thermodynamics' deepest offspring (quantum theory, D20/D24) began as thermodynamic problems.

## 2.13 Nernst's heat theorem and the third law (1906)

**Walther Nernst** (1864–1941), Nobel laureate in chemistry 1920, proposed the **heat theorem** ("Wärmetheorem") in 1906, sharpened in his Nobel lecture (B14): for every process approaching absolute zero, the entropy change tends to zero —

> lim_{T→0} ΔS = 0   for any isothermal change,

equivalently, the heat capacity *C* → 0 as *T* → 0. From it follow the two standard statements of the **third law**: (a) the entropy of a perfect crystal at *T* = 0 is a universal constant (set to zero by convention); (b) absolute zero is unattainable in finitely many operations. Walter Giauque's low-temperature experiments in the 1920s–30s (calorimetry, adiabatic demagnetization with Debye) verified the heat theorem quantitatively and won him the 1949 chemistry Nobel. Third-law violations are known and instructive: glassy solids and certain spin ices retain **residual entropy** at *T* = 0 (ice's residual entropy is Pauling's famous estimate, *R* ln(3/2) per mole of H₂O — a statistical result, Level A).

## 2.14 Einstein 1905: fluctuation theory and the statistical bridge

Einstein's **1905** papers (the light-quantum hypothesis, Brownian motion, and special relativity — the photoelectric paper is B16) belong nominally to other domains, but their thermodynamic content is foundational. Two distinct contributions matter here:

- **Fluctuation–dissipation reasoning.** Einstein's 1902–1904 papers on opalescence and critical fluctuations (not separately catalogued in the bibliography; the statistical foundations are D07 territory) showed that thermodynamic quantities near a critical point acquire fluctuations of macroscopic size — the origin of **critical opalescence**. This was the first quantitative demonstration that thermodynamic potentials have statistical fluctuations, breaking the classical assumption of infinitely sharp equilibrium.
- **Blackbody radiation as a thermodynamic problem.** Einstein's treatment of the photon gas — entropy of radiation, the Wien displacement law as a thermodynamic consequence, and the fluctuation formula ⟨Δ*E*²⟩ = *k_B* T² C_V — supplied the thermodynamic skeleton into which Planck's quantum was inserted. Radiation thermodynamics (Stefan–Boltzmann law σ*T*⁴, Wien's law) remains a purely thermodynamic sector of the theory, derivable without quantum mechanics.

The boundary matters: Einstein *used* thermodynamics to discover statistical mechanics' content, and statistical mechanics' content (D07) is what finally explained *why* the second law holds. Thermodynamics never needed the explanation — but every modern understanding passes through it.

## 2.15 Carathéodory's axiomatic second law (1909)

**Constantin Carathéodory** (1873–1950), a mathematician of the Göttingen school, recast thermodynamics as a pure axiomatic system in "Untersuchungen über die Grundlagen der Thermodynamik" (*Math. Annalen* 67, 1909 — B15). His central move: replace the heat-engine language with **inaccessibility**. The second law becomes the statement that in the neighborhood of every thermodynamic state there exist states that cannot be reached from it by any adiabatic process — a topological, path-based formulation requiring only the concepts of state space, adiabatic surfaces, and the first law. From this single axiom Carathéodory *proved* the existence of an integrating factor 1/*T* for δ*Q*_rev, thereby deriving entropy and absolute temperature as mathematical consequences rather than postulates. This is the rigorous foundation of what Callen would later make pedagogically standard (§2.16); it demonstrated that thermodynamics' axioms can be made as clean as geometry's.

## 2.16 Callen's postulatory formulation and the modern pedagogy

**Herbert Callen**'s *Thermodynamics and an Introduction to Thermostatistics* (1948; 2nd ed. 1985 — B22) rebuilt the subject on an explicit postulatory structure: (postulate 1) equilibrium states are characterized by a minimal set of extensive variables; (postulate 2) entropy is a maximum principle for isolated systems; (postulate 3) entropy is conserved in reversible processes and positive for irreversible ones; with temperature and pressure emerging as partial derivatives of entropy and energy respectively. Callen's presentation — extensive-first, entropy-first, potentials-as-Legendre-duals — became the dominant graduate pedagogy and is the organizing philosophy of this treatise's Part 5. The companion tradition, the **engineering school** (Keenan; Moran & Shapiro; Cengel & Boles — B35, B36, B38), developed the same laws for control volumes and working fluids; both traditions share one axiomatic core.

## 2.17 The twentieth century: irreversible and extended thermodynamics

Once equilibrium was fully axiomatized, attention turned to processes *outside* equilibrium — the frontier the founders had deliberately excluded.

- **Onsager's reciprocal relations (1931).** Lars Onsager proved that near equilibrium, where fluxes *J_i* are linearly driven by thermodynamic forces *X_k* (heat conduction driven by ∇(1/*T*), diffusion by ∇μ, etc.), the phenomenological coefficient matrix is symmetric: *L_ik* = *L_ki* (B19). Microscopic reversibility is the deep origin; the relations have been confirmed in thermoelectricity (Seebeck/Peltier), electrokinetics, and biophysical transport. De Groot & Mazur's *Non-equilibrium Thermodynamics* (1962; B28) made this the standard comprehensive framework; Haase's treatise (B30) extended it.
- **Entropy production and dissipative structures.** Prigogine and collaborators showed that far from equilibrium the entropy-production minimization principle organizes steady states, and that sufficiently driven systems spontaneously form ordered "dissipative structures" (B27; B51 routes to the nonequilibrium home domain D50). This marked the boundary where thermodynamics proper ends and nonequilibrium statistical physics begins.
- **High-pressure thermodynamics.** Percy Bridgman's Harvard laboratory (from 1909) developed the opposed-anvil and piston-cylinder apparatus that first reached kilobar pressures and mapped solid-phase transitions, culminating in his 1940 synthesis *The Physics of High Pressure*. No dedicated bibliography entry exists for Bridgman's works; his results are standard background (evidence level B for the historical facts, A for the pressure values now reproduced in modern EOS data, B44/B45).
- **Modern formalizations.** Müller & Ruggeri's *Rational Extended Thermodynamics* (1998; B29) elevates fluxes to independent field variables; Lebon, Jou & Casas-Vázquez (B52) treat extended irreversible thermodynamics as a field theory. Both are pointers to D50; D06 uses only their equilibrium limit.
- **Quantum thermodynamics.** Quantum heat engines, resource theories, and fluctuation theorems (pointers B53, B54) are active frontiers belonging to D20/D24/D07; thermodynamics supplies their classical skeleton.

## 2.18 Information thermodynamics: Szilard, Landauer, and the demon

A peculiar but now central chapter began with **Leó Szilard**'s 1929 paper (B18): a single-molecule "engine" in which an intelligent being measures the molecule's position, inserts a piston, and extracts work *k_B* T ln 2 per cycle — apparently violating the second law. Szilard showed the resolution: the measurement itself carries an entropy cost. **Rolf Landauer** (1961; B20) sharpened this into a quantitative principle: erasing one bit of information dissipates at least *k_B* T ln 2 of heat. Modern experiments (single-electron boxes, colloidal particles) have verified Landauer's bound directly. The result recast entropy as partly *informational*: thermodynamics is the phenomenology of what can be known and manipulated at macroscopic scale, with deep roots in D24/D07.

## 2.19 Relativistic thermodynamics: the temperature debates

Whether temperature is Lorentz-invariant or transforms with the energy–momentum of a moving body has been contested since Planck and Einstein's 1907 correspondence; Tolman's *Relativity, Thermodynamics and Cosmology* (1934; B42) is the classical treatment. The Tolman–Ehrenfest result — that temperature in a gravitational field varies as *T* √*g_tt* (redshifted) — is now standard in cosmology, but the "moving-body temperature" question (does a moving body appear cooler?) remains debated at the level of definitions. This treatise introduces the topic at statement level in Part 10; the covariant formalism belongs to D16/D17.

## 2.20 Modern extended and rational thermodynamics

Contemporary research has three live directions within reach of this treatise's scope:

- **Extended thermodynamics** (Müller–Ruggeri; B29, B52): constitutive fluxes promoted to state variables, yielding symmetric hyperbolic field theories of dissipative fluids — rigorous but far from the equilibrium core.
- **Stochastic and information thermodynamics** (B18, B20; pointers B53): fluctuation theorems (Jarzynski, Crooks) generalize the second law to small systems where Δ*S* and heat fluctuate; the classical theory is recovered in the macroscopic limit. Depth → D07/D24.
- **Thermodynamic geometry**: the equilibrium state space carries natural Riemannian and contact structures (the Gibbs surface, Weinhold/Ruppeiner metrics); the bridge to information geometry and D50 is sketched in Part 4 §4.11 of the TOC.

## 2.21 Historical controversies: myths and corrections

The history of thermodynamics is unusually rich in myth — Truesdell's *Tragicomical History* (B48) and Cardwell's social history (B49) are the corrective sources. The principal contested points, resolved as follows:

- **Caloric vs. kinetic heat.** Once considered a near-tie settled by experiment, it is now clear the caloric theory was internally inconsistent (it could not explain why specific heats differ between substances, nor the proportionality of all heat-work conversions), and Joule's experiments were decisive, not merely suggestive. The kinetic theory won on *consistency with all data*, not on a single experiment.
- **Mayer vs. Joule priority.** Mayer stated conservation first (1842) but with crude numerical estimates and no controlled experiment; Joule supplied the definitive measurement (1850). Both deserve credit for different halves of the discovery — a standard example of why "who discovered X" is usually the wrong question.
- **Clausius vs. Kelvin second-law formulations.** The two statements are provably equivalent (§2.8), but their *emphasis* differed: Clausius encoded irreversibility in entropy directly; Kelvin framed it as an engine bound. The modern synthesis uses both.
- **Third-law formulations.** Nernst's heat theorem, Planck's zero-entropy postulate, and the unattainability principle are equivalent only for perfect crystals; residual entropies in glasses and spin systems show they diverge — a live subtlety, not a settled dogma.
- **Relativistic temperature.** See §2.19; genuinely unresolved at the definitional level.
- **"Entropy = disorder."** The popular identification is a statistical-mechanical gloss (D07), not a thermodynamic definition; thermodynamic entropy is defined by the Clausius integral and characterized by its increase — "disorder" is at best an intuition, often misleading (a crystal can have higher entropy than a gas mixture in constrained cases).
- **Myth of Carnot's error.** Carnot's caloric assumption was wrong, yet his *theorem* was right — because the theorem depends only on reversibility, not on the heat model. This is the cleanest example in physics of a correct conclusion surviving a wrong theory, and it deserves emphasis against naive readings of scientific progress.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(This installment develops §§3.1–3.13 to a working-definition level. Full mathematical development — exact differentials, Legendre structure, stability — is Part 4 (Installment 03); the formal laws are Part 5.)*

## 3.1 System, boundary, surroundings

**Definition.** A **thermodynamic system** is the portion of the universe under study, separated from everything else — the **surroundings** — by a **boundary**: any surface, real or imagined, across which energy or matter may or may not pass. The boundary is a *conceptual* construct; it need not coincide with a material wall. A gas in a cylinder, the Earth–atmosphere system, a unit cell of a crystal, or "all of spacetime" can each be a system.

**Physical meaning.** The system/boundary/surroundings triad is the bookkeeping device that makes thermodynamics operational: every statement of the laws is a statement *about exchanges across a boundary*. Choose the boundary differently and you get a different (but equally valid) problem — thermodynamics is boundary-relative.

**Conditions and classes.** Systems are classified by what crosses the boundary:

- **Isolated:** no exchange of energy or matter (boundary impermeable and adiabatic). An isolated system's *U* and total mass are constant; its *S* never decreases.
- **Closed:** energy exchange permitted, matter not. Most textbook systems.
- **Open:** both energy and matter exchange (a turbine stage, a cell, Earth's atmosphere). Requires chemical-potential machinery.

Also: **simple** (mechanically homogeneous, non-polarizable, non-magnetic — the only systems classical thermodynamics handles fully) vs. **composite** (with internal walls, fields, surface effects).

**Mathematical representation.** Exchanged quantities are the differentials δ*Q* (heat) and δ*W* (work), or, for open systems, δ*n_i* moles of component *i*; the first law for an open simple system is *dU* = δ*Q* + δ*W* + Σ μ_i δ*n_i*.

**Example.** The gas inside a piston–cylinder is the system; the cylinder walls plus piston are part of the boundary apparatus; the room is surroundings. Compressing the gas, the boundary work δ*W* = −*p* d*V* is work done *on* the system.

**Misconception.** "The boundary is where the action is" — in fact the boundary is arbitrary; what matters is consistent bookkeeping. Equally wrong: treating heat and work as properties *of* the system. They are *transfers across the boundary* — path functions, not state functions. A gas "contains" internal energy, not heat.

## 3.2 Equilibrium

**Definition.** A system is in **thermodynamic equilibrium** when all macroscopic properties have ceased to change with time after the system is isolated from its surroundings. Operationally, equilibrium means the simultaneous satisfaction of four conditions: **mechanical** (uniform pressure, no unbalanced forces), **thermal** (uniform temperature — no heat flow), **chemical** (uniform chemical potentials — no diffusion or reaction), and **phase** (no phase-boundary motion).

**Physical meaning.** Equilibrium is the state to which every isolated system relaxes and in which thermodynamics' laws take their sharpest form. The whole of Part 5 is a theory *of equilibrium states and the processes connecting them*; nonequilibrium is the frontier (§2.17).

**Conditions.** Strictly, true equilibrium requires isolation long enough for all relaxations — including slow ones (glasses never fully equilibrate on human timescales; that's why they have residual entropy). For most purposes "steady on experimental timescales" suffices.

**Mathematical representation.** Equilibrium states form a manifold coordinatized by independent variables (*S*, *V*, {*n_i*}) or any Legendre-equivalent set; equilibrium conditions are stationarity conditions on the appropriate potential (minimum of *S* for isolated, minimum of *F* at fixed *T*, *V*, etc.).

**Example.** Two blocks at different temperatures in contact are not in equilibrium; heat flows until *T* equalizes. A mixture of H₂ and O₂ at room temperature *is* in metastable chemical equilibrium — the reaction is kinetically forbidden, not thermodynamically.

**Misconception.** "Equilibrium = motionlessness." Equilibrium is *macroscopic* stationarity; microscopically, particles move violently. Conversely, steady flow (a river, a running engine) is *not* equilibrium — it requires continuous driving.

## 3.3 State variables: extensive vs. intensive; state vs. path functions

**Definition.** A **state variable** (state function) is a quantity whose value depends only on the current equilibrium state, not on how the system arrived there: *U*, *S*, *H*, *F*, *G*, *V*, *p*, *T*, density ρ. A **path function** — heat *Q* and work *W* — depends on the process connecting two states.

**Extensive vs. intensive.** An **extensive** quantity scales with system size: doubling the system doubles it (*U*, *S*, *V*, *n_i*). An **intensive** quantity is size-independent (*T*, *p*, density, *μ_i*, specific quantities per unit mass/mole). Ratios of extents are intensive (mole fraction *x_i*).

**Physical meaning.** The extensive/intensive distinction is the bookkeeping spine of mixture thermodynamics: partial molar quantities, Gibbs–Duhem relations, and the phase rule all derive from it. Euler's theorem applied to homogeneous functions of degree 1 (all extensive variables are such functions of (*S*, *V*, {*n_i*})) yields the fundamental extensive relations.

**Mathematical representation.** If *X* is extensive, *X*(λ*S*, λ*V*, λ*{*n_i*}) = λ*X*(*S*, *V*, {*n_i*}); intensive quantities are zeroth-order homogeneous.

**Example.** *U* is extensive; temperature is intensive — two blocks in thermal contact have one *T* but two *U*'s.

**Misconception.** "Heat and work are just energy." They are *transfers*, not possessions; only their sum (for adiabatic bookkeeping, Δ*U* = *Q* + *W*) lands in a state function. A 100 J heat transfer and 100 J of work are not interchangeable despite equal energy content — only heat carries entropy.

## 3.4 Pressure, volume, temperature: definitions and operational meanings

**Pressure** *p* is the normal force per unit area exerted by the system on its boundary — operationally, the reading of a manometer or load cell; units Pa = N/m² = J/m³. For an isotropic fluid in equilibrium, *p* is uniform throughout.

**Volume** *V* is the geometric extent of the system — for a simple compressible system the single mechanical variable conjugate to *p*.

**Temperature** exists in two senses that must be kept distinct:

- **Empirical temperature**: whatever a thermometer reads — a convenient ordering of "hotness" via a chosen thermometric property (length of mercury column, resistance, radiation intensity).
- **Thermodynamic (absolute) temperature** *T*: the integrating-factor-defined quantity of §2.12, equivalently the partial derivative (*∂U/∂S*)_V or the Carnot ratio. It is absolute (kelvin, K), has a natural zero, and is *independent of the thermometer*.

**Physical meaning.** Thermodynamic temperature is what makes the second law quantitative: it is the parameter that converts heat transfer into entropy transfer, *dS* = δ*Q*_rev/*T*. Empirical scales (Celsius, Fahrenheit) are approximations to it near reference points; the ITS-90 realizes thermodynamic temperature to ~mK precision (Part 8).

**Conditions.** *p*, *V*, *T* are well-defined only for equilibrium states of simple systems; in nonequilibrium or relativistic settings the naive definitions need revision (§2.19).

**Mathematical representation.** (*T*, *p*) or (*T*, *V*) serve as complete coordinates for a pure simple substance; more generally (*T*, *p*, {*n_i*}).

**Example.** A gas thermometer measures *T* via *pV*/*nR* for an ideal gas; a mercury thermometer reads empirical temperature calibrated against *T*.

**Misconception.** "Temperature measures average kinetic energy." True only for ideal gases (and only the translational part); for general systems *T* is defined by entropy, not by molecular motion — a distinction that matters for plasmas, magnets, and negative-temperature spin systems (Part 7 §7.10).

## 3.5 Heat vs. temperature vs. internal energy

The three quantities most confused by beginners:

- **Internal energy** *U*: the total energy of the system in its center-of-mass frame — molecular kinetic, potential, chemical, nuclear, field energies. A **state function**. For an ideal monatomic gas *U* = (3/2)*nRT* (equipartition, statistical origin D07).
- **Heat** *Q*: energy crossing the boundary *solely because of a temperature difference*. A **path function**, not a substance, not "contained" anywhere. Microscopically (D07), heat is disorganized energy transfer — energy carried by many degrees of freedom without macroscopic organization.
- **Temperature** *T*: the intensive parameter governing the *direction* of spontaneous heat flow — heat flows from high *T* to low *T*. It is the "thermal potential" (in the sense that electric potential drives charge, *T* drives entropy).

**Physical meaning.** *U* is what the system has; *Q* and *W* are what flows across the boundary; *T* is what drives the flow. The first law, Δ*U* = *Q* + *W*, says the transfers change the possession; the second law says *T* sets which transfers are spontaneous.

**Conditions.** Heat requires a temperature difference (or more precisely, entropy-carrying energy transfer); work requires a generalized force acting through a displacement (pressure × volume change, electric field × charge, surface tension × area).

**Mathematical representation.** *Q* = ∫ δ*Q*, with δ*Q*_rev = *T dS* along reversible paths — the only place heat becomes a state differential.

**Example.** Heating water at constant pressure: *Q* = *nC_p*Δ*T* raises *U* by *nC_V*Δ*T* and does expansion work *p*Δ*V* = *nR*Δ*T*. Temperature is the control parameter; heat and work are the budget items.

**Misconception.** "Hot objects contain heat." They contain *internal energy*; heat exists only in transit. "Heat is a form of energy" — more precisely, heat is *energy transfer driven by temperature difference*, a process not a substance. And "temperature is energy per particle" — only as an ideal-gas proportionality, not a definition.

## 3.6 Work: boundary work, pV work, shaft and other work

**Definition.** **Work** *W* is energy transferred across the boundary by a macroscopic force acting through a displacement — *not* by a temperature difference. In the sign convention, *W* > 0 is work done **on** the system.

**Types.**

- **Boundary (pV) work**: work associated with volume change against pressure. For quasi-static processes δ*W* = −*p* d*V*; for irreversible expansion against constant external pressure *p_ext*, *W* = −*p_ext*Δ*V*; for free expansion into vacuum *W* = 0.
- **Shaft/stirring work**: work transmitted by rotating shafts, paddles (Joule's apparatus), electrical work, surface work (*γ* d*A*), magnetic work (*μ*₀*H*d*M*).
- **Non-PV work** *W*_other = ∫ Σ *F_i* d*x_i* generalized forces.

**Physical meaning.** Work is the *organized* energy transfer — energy that could in principle be fully converted to mechanical effect. This is why engines are bounded by the second law: only work, not heat, is "gradeable" energy.

**Conditions.** Quasi-static boundary work uses the *system's* pressure *p*; irreversible processes must use the actual resisting pressure. Work is path-dependent — the same Δ*V* via different *p*(*V*) paths gives different *W* (area under the curve on a *p*–*V* diagram).

**Mathematical representation.** *W* = ∫ δ*W*; for the simple compressible case *W* = −∫ *p* d*V*.

**Example.** Isothermal expansion of ideal gas against vacuum: *W* = 0 (no resisting pressure), yet *Q* = *nRT* ln(*V*₂/*V*₁) is absorbed and Δ*U* = 0 — all heat becomes internal rearrangement. Against a piston: *W* = −*nRT* ln(*V*₂/*V*₁) (work done *by* the gas, negative in our convention).

**Misconception.** "Work is only pV work." Any generalized force × displacement counts — electrical, magnetic, surface, elastic. "Work and heat are interchangeable" — they are both energy transfers but heat alone carries entropy; converting heat wholly to work in a cycle is exactly what the second law forbids.

## 3.7 Entropy as state function

**Definition (preview; full development Part 5).** **Entropy** *S* is the state function defined for reversible processes by *dS* = δ*Q*_rev/*T*, extended to all processes by *dS* ≥ δ*Q*/​*T* (the Clausius inequality). It measures the number of microscopic arrangements consistent with a macrostate (statistical meaning, D07), and its increase measures irreversibility.

**Physical meaning.** Entropy is the thermodynamic arrow of time made quantitative: for an isolated system Δ*S* ≥ 0 always, equality iff reversible. It also quantifies the "quality" of energy — heat at high *T* carries less entropy per joule than heat at low *T*.

**Conditions.** Defined only for equilibrium states and quasi-static bookkeeping; for irreversible processes the entropy change of the system is still defined (state function) but δ*Q*/​*T* underestimates it — the difference is entropy *generation*.

**Mathematical representation.** *S* is extensive, a function of (*U*, *V*, {*n_i*}) — or (*U*, *V*) for a pure substance; *T* = (*∂U*/∂*S*)_V; *p* = *T*(∂*S*/∂*V*)_U.

**Example.** Free expansion of ideal gas into vacuum: *Q* = *W* = 0, Δ*U* = 0, but *S* increases by *nR* ln(*V*₂/*V*₁) — irreversibility generated entropy from nothing but the removal of a constraint.

**Misconception.** "Entropy = disorder." This statistical gloss (D07) fails as a definition — entropy is defined by the Clausius integral, and its increase is a *law*, not a tendency. "Entropy is conserved" — only for reversible adiabats; in general it is generated.

## 3.8 Reservoirs, heat sources and sinks, the environment

**Definition.** A **thermal reservoir** (heat bath, heat source/sink) is an idealized body of unlimited heat capacity whose temperature does not change when finite heat is exchanged with it — the thermodynamic analogue of an infinite charge reservoir or voltage source.

**Physical meaning.** Reservoirs are the environment against which the second law is formulated: the Kelvin–Planck statement forbids converting heat from a *single* reservoir entirely to work; the Carnot bound is defined relative to two reservoir temperatures. In practice, the oceans, atmosphere, and any large thermal mass approximate reservoirs.

**Conditions.** A reservoir must be large compared to the system of interest and equilibrated internally; its temperature is well-defined.

**Mathematical representation.** For a reservoir at *T_r*, any heat δ*Q* exchanged changes its entropy by δ*Q*/​*T_r* with no temperature change; combined-system entropy change for heat δ*Q* from reservoir to system at *T*: δ*S*_total = δ*Q*(1/*T* − 1/*T_r*) ≥ 0, which *is* the Clausius statement in differential form.

**Example.** A refrigerator's cold reservoir is the refrigerated space; its hot reservoir is the kitchen. The Carnot refrigerator's COP bound is *T_c*/(*T_h* − *T_c*) — reservoir temperatures enter as parameters.

**Misconception.** "Reservoirs are just big heat capacities." They are an idealization: infinite capacity *and* internally equilibrated *and* fixed intensive state — a finite bath's temperature drifts and the simple formulas fail.

## 3.9 Homogeneous vs. heterogeneous systems; phases; components

**Definition.** A **phase** is a region of a system with uniform intensive properties throughout — mechanically separable from other phases by an interface across which properties change discontinuously (for first-order transitions) or continuously (critical). A **homogeneous system** is a single phase; a **heterogeneous system** contains two or more phases (ice + water + steam; oil + water + air).

**Components** are the minimum number of chemically independent constituents needed to express the composition of every phase — for a salt solution, two (water + NaCl); for air, effectively three (N₂ + O₂ + Ar, since the ratio is fixed by chemistry); for a reacting mixture, fewer than the number of species if reactions constrain them.

**Physical meaning.** Phase and component counting is the combinatorics behind Gibbs's phase rule: the number of independent intensive variables is fixed by *F* = *C* − *P* + 2 (non-reacting). Phase boundaries are where chemical potentials equalize across phases.

**Mathematical representation.** A heterogeneous system's state requires specifying the amount and state of *each phase*; equilibrium conditions are μ_i^α = μ_i^β for each component present in phases α, β.

**Example.** Water at its triple point has three phases (ice Ih, liquid, vapor) and *C* = 1, *P* = 3 → *F* = 0: the triple point is a unique point in (*T*, *p*). Air is a homogeneous gas mixture with *C* ≈ 3.

**Misconception.** "Phases are just states of matter." A phase is defined by *uniformity of intensive properties and mechanical separability*, not by the label solid/liquid/gas — liquid crystals, superfluids, and plasma are phases too. "Components = molecules present" — components are the *independent* constituents; NaCl solution has 2 components though it contains 3 species.

## 3.10 Pure substances vs. mixtures; solutions

**Definition.** A **pure substance** is a system with a single chemical component — all its phases share the same composition (water in ice, liquid, vapor form). A **mixture** contains multiple components whose relative amounts may differ between phases. A **solution** is a homogeneous mixture, typically liquid or solid, where one component (solvent) dissolves another (solute); **ideal solutions** obey Raoult's law, real solutions deviate via activity coefficients.

**Physical meaning.** Purity is what makes a pure substance's phase diagram a function of only (*T*, *p*) — its boiling point at given *p* is fixed. Mixtures have composition as an additional variable, producing richer phase behavior (azeotropes, eutectics) and requiring chemical potentials rather than simple latent heats.

**Conditions.** "Pure" is an idealization; real samples have impurities at the ppm level that shift transition points measurably (e.g., freezing-point depression — a colligative property, Part 7 §7.8).

**Mathematical representation.** For a mixture, state variables include mole fractions {*x_i*}; chemical potentials μ_i(*T*, *p*, {*x_j*}) replace the single μ of a pure substance; Gibbs free energy *G* = Σ μ_i *n_i*.

**Example.** Seawater boils at higher *T* and freezes at lower *T* than pure water; the shifts are colligative — they depend on solute mole fraction, not identity. Distillation exploits differing μ_i volatility.

**Misconception.** "A pure substance has one phase." No — pure water routinely has ice + water + vapor coexisting. "Mixtures behave like weighted averages of pure components" — interactions between components (activity coefficients) can be strong; ideal mixing is the exception, not the rule.

## 3.11 Terminology discipline: confusable pairs

The following pairs are systematically confused in the literature and are fixed here once and for all (deeper treatment in Part 13 glossary):

| Pair | Distinction |
|------|-------------|
| **Heat vs. temperature** | Heat is transferred energy (J); temperature is the intensive parameter (K) that drives it and measures state. A spark has high *T*, little *Q*. |
| **Work vs. energy** | Work is energy *transfer* by organized force × displacement; energy is a state function. The same joule can arrive as heat or work; only its destination differs. |
| **Enthalpy vs. heat** | Enthalpy *H* = *U* + *pV* is a state function; at constant pressure, *Q_p* = Δ*H* — the heat equals the enthalpy *change*, not enthalpy itself. *H* is not "heat content." |
| **Entropy vs. disorder** | Entropy is defined by δ*Q*_rev/*T* and its increase is a law; "disorder" is a statistical-mechanics gloss (D07), not the definition. |
| **Intensive vs. extensive** | Scaling with size vs. not; governs which quantities can be equalized at equilibrium (intensive) vs. which add (extensive). |
| **Chemical potential vs. energy per mole** | μ_i = (∂*G*/∂*n_i*) is the *partial molar* free energy — the relevant potential for phase/chemical equilibrium; "energy per mole" of pure substance is *U*/*n*, a different object. |
| **Heat capacity vs. latent heat** | *C* = δ*Q*/d*T* measures temperature-driven heat; latent heat is heat at constant *T* during a phase change — the same δ*Q* with d*T* = 0, requiring the entropy formulation. |
| **Quasi-static vs. reversible** | Quasi-static = slow enough to pass through equilibrium states (necessary but not sufficient); reversible = quasi-static *and* no entropy generation. All reversible processes are quasi-static; not vice versa. |

## 3.12 Worked example: chemical potential and phase equilibrium

The machinery of §3.9–3.10 becomes concrete in the simplest possible calculation: the temperature dependence of water's vapor pressure from chemical-potential equality. At liquid–vapor coexistence, equilibrium requires μ_liq(*T*, *p*) = μ_vap(*T*, *p*); along the coexistence curve this condition holds identically, and differentiating it yields the **Clausius–Clapeyron equation** (full derivation Part 5; used here at statement level).

For vaporization with molar latent heat *L* ≈ 40.7 kJ/mol near 373 K and molar volumes *V*ᵥ ≫ *V*_l, the approximation

> d(ln *p*)/d*T* = *L*/(*RT*²)

integrates to *p*(*T*) = *p*₀ exp[−*L/R*(1/*T* − 1/*T*₀)]. Taking *p*₀ = 1 atm at *T*₀ = 373.15 K (Level A): at *T* = 373.25 K (0.1 K above boiling),

> ln(*p*/1 atm) = −(40700/8.314)(1/373.25 − 1/373.15) ≈ 0.0353 → *p* ≈ 1.036 atm.

So water at 100.10 °C has a vapor pressure ~3.6% above one atmosphere — which is why a pressure cooker at ~2 atm reaches ~120 °C: the *T* at which *p*_sat = 2 atm solves the same equation, giving *T* ≈ 394 K ≈ 121 °C. (Experimental: 120.2 °C at 2 atm — the ~1 K discrepancy is nonideality of steam and the constant-*L* approximation; Level A data from IAPWS, B45.) This single calculation — chemical-potential equality → coexistence condition → engineering device — is the entire logic of chemical thermodynamics in miniature.

## 3.13 Figure note and boundary

**Figure description (archive program):** *Figure 3.1 — Thermodynamic system schematic.* A piston–cylinder containing gas, with labeled system boundary (dashed), surroundings (room), heat flow *Q* across boundary from a hot reservoir at *T_h*, work flow *W* = −*p* d*V* across the moving piston, and the first-law balance Δ*U* = *Q* + *W* annotated at the boundary. Companion figure: *Figure 3.2 — P–T phase diagram of water* showing the fusion curve's negative slope (ice floats), the triple point at 273.16 K/611.7 Pa, and the critical point at 647.1 K/22.06 MPa.

Part 3 continues in Installment 03 with §§3.14+ (termination table completion and the misconceptions catalog in expanded form) alongside Part 4 (Mathematical Foundations). The concepts defined here — system, equilibrium, state variables, *T*, *Q* vs *W*, *U*, *H*, *S*, potentials, μ, phases, mixtures — are the vocabulary; Parts 4–5 supply the grammar.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        06 — Thermodynamics
CURRENT DOCUMENT ID:   PHYS-D06
CURRENT PART:          2b complete; Part 3 begun (§§3.1–3.13)
CURRENT CHAPTER:       Ch. 2b–3
COMPLETED SECTIONS:    Part 2b §§2.10–2.21 (Gibbs 1873–78; Helmholtz F; Planck 1897;
                       Nernst heat theorem/third law; Einstein 1905 fluctuation/statistical
                       bridge; Carathéodory 1909; Callen postulatory; 20th c. — Onsager,
                       de Groot & Mazur, Prigogine, Bridgman; information thermo — Szilard,
                       Landauer; relativistic thermo debates; modern extended/rational/quantum;
                       controversies catalog) — Part 2 HISTORY COMPLETE.
                       Part 3 §§3.1–3.13 (system/boundary; equilibrium; state variables;
                       p,V,T empirical vs thermodynamic; heat vs T vs U; work types;
                       entropy intro; reservoirs; phases/components; pure vs mixture;
                       confusable-pairs table; worked example: Clausius–Clapeyron vapor
                       pressure; figure notes)
SECTIONS IN PROGRESS:  Part 3 — §§3.14+ pending (termination table expansion, misconceptions
                       catalog completion); then Part 4–5 per TOC
REMAINING SECTIONS:    Part 3 remainder; Parts 4–15 (see TOC_AND_ALLOCATION.md;
                       9 installments planned)
APPROXIMATE WORD COUNT: this installment 6,710 (wc -w, incl. markup/tables); cumulative
                       ~10,900 of 75,000 (~15%)
SOURCES CONSULTED:     Gibbs 1873–78 (B11); Planck 1897 (B13); Nernst 1906/Nobel lecture (B14);
                       Einstein 1905 (B16); Carathéodory 1909 (B15); Callen 1948/1985 (B22);
                       Onsager 1931 (B19); De Groot & Mazur 1962 (B28); Müller & Ruggeri (B29);
                       Haase (B30); Kondepudi & Prigogine (B27); Szilard 1929 (B18); Landauer
                       1961 (B20); Tolman 1934 (B42); Truesdell 1980 (B48); Cardwell 1971
                       (B49); Denbigh (B33); Smith/Van Ness/Abbott (B34); Berry et al. (B37);
                       Moran & Shapiro (B35); Bejan (B36); Cengel & Boles (B38); quantum-thermo
                       pointers (B53, B54); IAPWS/NIST data (B44, B45)
                       NOTE: Bridgman's high-pressure work has NO dedicated BIBLIOGRAPHY entry;
                       mentioned historically without fabricated citation (evidence Level B).
EQUATIONS DOCUMENTED:  μ_i = (∂G/∂n_i)_{T,P}; phase rule F = C − P + 2;
                       F = U − TS; H = U + pV; G = H − TS; Gibbs fundamental eq.
                       dU = TdS − pdV + Σμᵢdnᵢ; Clausius–Clapeyron d ln p/dT = L/RT²;
                       worked example p(T) for water (1.036 atm at 373.25 K; ~2 atm → ~394 K)
IMPORTANT CONCEPTS ESTABLISHED: chemical potential as unifying equilibrium variable;
                       Legendre-transformed potentials hierarchy; thermodynamic vs empirical
                       temperature; heat/work as boundary transfers not state functions;
                       extensive/intensive distinction; phase/component counting; confusable
                       pairs fixed (heat≠temperature, work≠energy, enthalpy≠heat,
                       entropy≠disorder, quasi-static≠reversible)
CROSS-REFERENCES CREATED: PHYS-D07 (statistical foundations, fluctuations, negative T),
                       PHYS-D08 (transport), PHYS-D16/D17 (relativistic thermo), PHYS-D20/D24
                       (quantum/info thermo), PHYS-D26 (critical phenomena), PHYS-D34/D46
                       (BH thermo), PHYS-D39 (kinetics), PHYS-D49/D50 (nonequilibrium),
                       SUP-04 (IAPWS/NIST property data)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D06-Inst-03.md — Part 4 (Mathematical Foundations:
                       §4.1–4.11 per TOC) then Part 5 (Fundamental Laws, Principles &
                       Equations §5.1–5.9). Begin with exact differentials and state-space
                       geometry; close Part 3 remainder (termination table, misconceptions
                       catalog) if space allows. Carry sign convention forward verbatim.
```
