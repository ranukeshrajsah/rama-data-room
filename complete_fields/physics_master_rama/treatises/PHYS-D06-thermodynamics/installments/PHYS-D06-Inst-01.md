---
title: "PHYSICS DOMAIN 06 — THERMODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/installments/PHYS-D06-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D06
department: "II — Classical and Continuum Physics"
domain_number: 06
domain_title: Thermodynamics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "4,197 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (of 9 planned; see continuity record)"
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
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      4,197 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (of 9 planned; see continuity record)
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
KNOWN LIMITATIONS:      Installments 2–9 pending; Parts 2b–15 incomplete
NEXT INSTALLMENT:       PHYS-D06-Inst-02.md (Part 2b: Clausius→Kelvin→Gibbs→Planck→modern; Part 3 complete)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete); Part 2 §§2.1–2.9 (history through the 1850s, closing at a natural boundary) · **Evidence classification:** Levels A–E marked inline where consequential.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D06 Thermodynamics: Planck blackbody spectra B_ν(T)](assets/plots/blackbody.png) <!-- asset:PHYS-D06-blackbody.png -->
## 1.1 Formal definition and etymology

**Thermodynamics** is the branch of physics that studies the transformations of energy in macroscopic systems—especially the conversions between heat, work, and internal energy—and the universal constraints that govern which such transformations are possible and which are forbidden.

The word is a compound of Greek *thermē* (θερμή, heat) and *dynamikos* (δυναμικός, pertaining to force or power), Latinized as *thermodynamica*. It entered scientific vocabulary in the mid-nineteenth century, when William Thomson (Lord Kelvin) explicitly named his project the *dynamical theory of heat*—an inquiry into whether heat is itself a form of motion, and hence whether its transformations are governed by mechanical laws of conservation. When Rudolf Clausius introduced entropy in 1865 he titled his memoirs in the same vein. The name is thus not decorative: thermodynamics was born as the attempt to give "heat" a *dynamics*—a law-governed, quantitatively predictive theory—at a time when the reigning theory (caloric) was collapsing.

Formally, the discipline may be defined as follows (cf. Callen's postulatory formulation, B32): **thermodynamics is an axiomatic, macroscopic theory of equilibrium states and the processes connecting them, formulated entirely in terms of bulk, measurable quantities and independent of any microscopic model of matter.**

Two features of this definition deserve emphasis:

1. **Macroscopic.** Thermodynamics speaks of pressure *p*, volume *V*, temperature *T*, internal energy *U*, entropy *S*—quantities defined for systems of ~10²³ particles, measured by instruments whose own atomic structure is invisible to the theory. No appeal to atoms, molecules, or phase space is permitted within the theory itself.
2. **Axiomatic.** Unlike Newtonian mechanics, which grew from specific laws about point masses, thermodynamics was constructed—by Carnot, Clausius, Kelvin, and Gibbs—as a formal system: postulates (the laws) plus definitions, from which consequences are derived by mathematics. This is its deepest methodological novelty.

A corollary, of equal importance: because its axioms concern only bulk variables, thermodynamics applies equally to steam, to magnets, to living tissue, to neutron-star matter, and to hypothetical substances never yet observed. Its conclusions are among the most general in all of physics—often compared, in this respect, to the conservation laws themselves.

## 1.2 Objects of study

The objects of thermodynamics are **macroscopic systems** and the **processes** they undergo. The taxonomy developed formally in Part 3; its outlines are:

- **Thermodynamic systems.** Any region of space or collection of matter bounded by a surface we choose—the boundary—separating it from its surroundings. Systems are classified as *isolated* (no exchange of energy or matter), *closed* (energy exchange only), or *open* (both energy and matter); and as *simple* (mechanically homogeneous, non-polarizable, non-magnetic) or *composite*.
- **Equilibrium states.** A system is in thermodynamic equilibrium when, after isolation from its surroundings, nothing macroscopic changes: pressures equalize, temperatures equalize, chemical potentials equalize. The equilibrium state is completely specified by a small set of independent variables (the *postulate of state*); all other thermodynamic quantities are functions of these.
- **Processes.** Any transition between states: heat transfer across a temperature difference, work transfer across a moving boundary, chemical reaction, phase change, mixing. A process is *reversible* if it can be traversed backward leaving no trace in the surroundings, and *irreversible* otherwise; a process executed infinitely slowly through equilibrium states is *quasi-static*. Reversibility is an idealization whose role is precisely to define the bounds on all real processes.
- **Reservoirs.** Idealized environments of unlimited heat capacity at fixed temperature ("heat baths") that can exchange energy without changing state. The concept is essential because the second law is formulated relative to reservoirs; the environment of Earth itself functions as one.
- **Cycles.** Sequences of processes returning a system to its initial state. Because state functions vanish around a cycle, cycles isolate the *non-state* quantities—net heat and net work—and are therefore the natural setting for the first and second laws' operational content.

## 1.3 Central questions

Thermodynamics exists to answer a small number of deep questions:

1. **What transformations of energy are possible?** Given a system in a given state and a specified interaction with its surroundings, which final states are accessible?
2. **What limits the efficiency of energy conversion?** Why can no engine convert heat entirely into work, and what is the maximum fraction convertible between temperatures *T* and *T′*? (Answered: the Carnot bound, §2.9.)
3. **What is temperature?** Not "hotness" as a sensation but an intensive variable defined—ultimately—through the second law; why does it exist at all as a universal parameter of equilibrium?
4. **What is entropy?** A state function whose increase measures irreversibility, whose conservation underlies all equilibrium, and whose statistical meaning (D07) made it the most philosophically charged quantity in physics.
5. **Which reactions and phase changes proceed spontaneously, and where do they stop?** The chemical-potential machinery answering this is the content of chemical thermodynamics.
6. **What happens out of equilibrium?** Near equilibrium, fluxes are driven by forces with remarkable symmetry (Onsager reciprocity); far from equilibrium, thermodynamics proper ends and nonequilibrium physics (D49, D50) begins.

## 1.4 Scope boundaries

D06 owns **equilibrium thermodynamics and its immediate phenomenological extensions**. The neighboring domains are demarcated as follows:

- **PHYS-D07 (Statistical Mechanics)** owns the microscopic foundations: ensembles, partition functions, Boltzmann's *S* = *k_B* ln *W*, kinetic theory, fluctuations, transport theory. D06 uses equilibrium thermodynamics as the *target* D07 must reproduce and notes correspondences without deriving them.
- **PHYS-D08 (Fluid Mechanics)** owns transport phenomena—viscosity, thermal conductivity, the Navier–Stokes equations. D06 supplies the thermodynamic inputs (equations of state, enthalpy, entropy) and the thermodynamic side of compressible flow (stagnation properties, shock jumps).
- **PHYS-D26 (Condensed Matter Physics)** owns the critical phenomena of phase transitions—critical exponents, universality, the renormalization group. D06 covers the phenomenological classification (Clapeyron, Ehrenfest, introductory Landau theory) and defers depth.
- **PHYS-D34/D46 (Black Hole / Quantum Gravity)** own authoritative black-hole thermodynamics; D06 previews only the area–entropy analogy.
- **PHYS-D16/D17 (Special/General Relativity)**: relativistic thermodynamics (Tolman–Ehrenfest effect, moving-body temperature) is introduced at the classical-statement level in D06; fully covariant formulations route to D16/D17.
- **PHYS-D20/D24 (Quantum Mechanics / Quantum Information)**: quantum statistics, quantum heat engines, and the deep treatment of Landauer's principle belong there; D06 treats blackbody radiation thermodynamically (Stefan–Boltzmann, Wien displacement) without quantum derivation.
- **PHYS-D39 (Chemical Physics)** owns reaction kinetics and combustion dynamics; D06 owns reaction *thermodynamics* (equilibria, Δ*G*, Nernst equation) only.
- **PHYS-D36 (Plasma Physics)** owns plasma thermodynamics.

## 1.5 Why thermodynamics is the most general physical theory

No other branch of physics is simultaneously so general and so useful. Its axioms are independent of the microscopic constitution of matter: they hold for ideal gases and neutron-star crusts alike, for water and for quark–gluon plasma (in the equilibrium limit). Historically it was the **first theory built as a formal axiomatic system** rather than as a reduction to mechanics—a methodology later adopted by field theory, statistical mechanics, and quantum theory. It also possesses an unmatched record of *quantitative universality*: the second law forbids perpetual motion of the second kind for *any* conceivable device; the third law fixes the absolute zero that anchors every cryogenic measurement; the chemical potential governs batteries, metallurgy, and biochemistry with identical formalism.

Its limits are equally instructive: thermodynamics says *that* certain processes are forbidden but not *how fast* they proceed (that is kinetics, D39/D07), and it is silent on fluctuations (D07). These silences are precisely what statistical mechanics was invented to fill.

## 1.6 Branches and subdisciplines

Within its domain, thermodynamics organizes into:

1. **Equilibrium thermodynamics** — the core: laws, state functions, potentials, phase equilibria, chemical equilibria.
2. **Phase-transition thermodynamics** — coexistence, phase diagrams, critical phenomenology at introductory level (depth → D26).
3. **Chemical thermodynamics** — mixtures, solutions, reaction equilibria, electrochemistry.
4. **Irreversible thermodynamics** — entropy production, flux–force pairs, Onsager reciprocity (introductory; depth → D07/D50).
5. **Information thermodynamics** — Szilard engine, Landauer limit, Maxwell's demon at macroscopic level (deep treatment → D24/D07).
6. **Relativistic thermodynamics** — Tolman–Ehrenfest effect and temperature-definition debates (preview; context → D16/D17).
7. **Black-hole thermodynamics** — Bekenstein–Hawking area–entropy and temperature analogies (preview; authoritative → D34/D46).
8. **Quantum thermodynamics** — quantum heat engines and resource theories (preview; depth → D20/D24).

## 1.7 Contemporary relevance

Thermodynamics is not a historical curiosity but a live engineering and scientific instrument:

- **Energy systems**: every power plant, refrigerator, heat pump, and battery is designed within its bounds; exergy analysis (B36) quantifies the destruction of available work.
- **Climate science**: the greenhouse effect is, at heart, a radiative-thermodynamic problem; the entropy budget of the Earth system is a modern application (Part 9).
- **Information physics**: Landauer's principle (k_B T ln 2 per bit erased) ties thermodynamics to computation, with implications for data centers and the physics of information (Part 10).
- **Materials and chemistry**: phase diagrams, CALPHAD databases, battery thermodynamics, and protein folding all run on the same formalism.
- **Frontiers**: quantum thermodynamic devices, black-hole information (via D34/D46), and stochastic thermodynamics of molecular machines (via D07/D24) are active research areas.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(This installment covers §§2.1–2.9, through the establishment of the mechanical theory of heat and entropy by the mid-1850s—a natural boundary. §§2.10–2.13 — Helmholtz's free energy, Gibbs, Planck, Nernst, Carathéodory, Callen, and the twentieth-century extensions — are deferred to Installment 02.)*

## 2.1 Pre-scientific heat concepts and engine precursors

Before thermodynamics existed, heat was understood through two rival substances: **caloric** — a weightless, self-repellent fluid that flows from hot to cold bodies, is conserved, and whose total quantity in the universe is fixed — and **phlogiston**, an even older principle explaining combustion and respiration. Both were *substance* theories: heat was *stuff*, like water in a tank.

The engines that would eventually demand a better theory appeared first. The **atmospheric steam engine** of Thomas Newcomen (1712) pumped water from mines using steam condensing under a piston; James Watt's improvements (separate condenser, 1765–69; rotary motion, 1781; governor, 1788) made steam power the driver of the Industrial Revolution. Watt's engines were analyzed by engineers—John Smeaton, Jonathan Hornblower—who discovered empirically that efficiency depends on the *temperature difference* between steam and condenser, not on the steam pressure alone. This is the first experimental hint of what Carnot would make a theorem: the motive power of heat resides in the temperature *fall*.

## 2.2 Sadi Carnot and the Réflexions (1824)

Nicolas Léonard Sadi Carnot (1796–1832), son of Lazare Carnot, published at age 27 the *Réflexions sur la puissance motrice du feu* (1824) — the founding document of thermodynamics. Carnot asked a question no one had posed mathematically: **what is the maximum work obtainable from a given quantity of heat, and what determines it?**

Working within the caloric framework, Carnot reasoned by analogy with waterwheels: just as a waterwheel extracts work from the *fall* of water between two levels, a heat engine should extract work from the *fall* of caloric between two temperatures. He defined the **reversible cycle** — an idealized sequence of operations (isothermal expansion and compression, adiabatic expansion and compression) that can be run backward with no net effect on the surroundings — and proved, within his theory, that *all reversible engines operating between the same two temperatures have the same efficiency, and none can exceed it*. This is the **Carnot theorem**, and it is the first universal bound in physics.

The famous irony: Carnot's physics was wrong and his conclusions were right. He believed caloric was conserved in every process—so that in a cycle, heat absorbed equals heat rejected. The first law of thermodynamics (energy conservation, §2.3–2.4) would later show that in a real engine heat is *converted* to work, not merely transported. Yet the efficiency bound survives intact because it depends only on the reversibility idealization, not on the caloric model. Carnot died of cholera in 1832; his book sold poorly and was nearly forgotten until Clausius rescued it in the 1850s. Its English translation by R. H. Thurston appeared in 1897 (B50).

## 2.3 Mayer and the mechanical equivalent of heat

The energy-conservation side of the story begins independently and almost simultaneously.

**Julius Robert von Mayer** (1814–1878), a German physician, published in 1842 (*Annalen der Chemie und Pharmacie* 42, 233–240; B2) a short paper arguing from physiological observations—blood's color difference between arteries and veins, the heat animals produce—that *force* (German *Kraft*, encompassing mechanical work and heat) is quantitatively interconvertible and conserved. He estimated the mechanical equivalent of heat from the work done by the human body, obtaining values near the modern one within ~10%. Priority disputes with Joule followed; Mayer's estimates were crude but his *conservation principle* was first.

**James Prescott Joule** (1818–1889) supplied the decisive quantitative evidence. Between 1843 and 1850 he performed the famous **paddle-wheel experiments** (B3): a paddle wheel stirred water in an insulated vessel, and the temperature rise was measured with mercury thermometers calibrated to 1/200 °F. The work done by falling weights was equated to the heat produced, yielding the mechanical equivalent of heat ≈ 4.19 J/cal (later refined to 4.1868 J/cal exactly for the thermochemical calorie). Joule's 1850 paper in the *Philosophical Transactions* reported the definitive value. His experiments also included gas compression, electromagnetic heating (the Joule–Thomson precursor and the "Joule heating" of current), and the absolute-temperature proposal (§2.5). Joule's results, replicated across many substances and methods, established that heat is not a substance but a *mode of energy transfer* — the kinetic-theory view.

The conservation principle itself was given its general form by **Hermann von Helmholtz** in *Über die Erhaltung der Kraft* (1847): in every physical process, the sum of "live forces" (kinetic + potential energy) is constant; heat is molecular motion. Helmholtz's paper synthesized mechanics, electricity, magnetism, and physiology under one conservation law — the first law of thermodynamics in embryo.

## 2.4 Clausius: the mechanical theory of heat (1850–1865)

**Rudolf Julius Emanuel Clausius** (1822–1888) performed the decisive theoretical synthesis. In a series of papers beginning with "Über die bewegende Kraft der Wärme" (*Annalen der Physik* 79, 1850; B4) he:

1. **Replaced caloric with a kinetic theory of heat** — heat as molecular motion, heat transfer as energy transfer.
2. **Restated the first law** in the modern form: for a closed system, the heat absorbed equals the increase of internal energy plus the work done *by* the system (Δ*U* = *Q* − *W*_by, equivalent to our adopted convention Δ*U* = *Q* + *W*_on; see Sign Convention below).
3. **Rescued and generalized Carnot's theorem**, replacing Carnot's caloric reasoning with the correct energetic reasoning — this is the origin of the **Clausius–Kelvin statement** of the second law.
4. **Introduced entropy** (*die Entropie*, 1865; B6) — from Greek *en* (in) + *trope* (transformation), "energy transformed" — as a state function whose increase measures the irreversibility of processes. His famous formulation: *Die Entropie der Welt strebt einem Maximum zu* — the entropy of the world tends to a maximum.
5. **Derived the Clausius–Clapeyron equation** for coexistence curves (the Clapeyron equation itself had been written by Clapeyron in 1834 within Carnot's framework; B8) and laid the foundations of chemical thermodynamics later completed by Gibbs.

Clausius's 1854 paper ("Über eine veränderte Form des zweiten Hauptsatzes…", *Pogg. Ann.* 93) gave the **Clausius inequality**: for any cycle, ∮ δ*Q*/*T* ≤ 0, with equality iff reversible — the first precise mathematical statement of the second law. The 1865 memoirs (B6) defined entropy via *dS* = δ*Q*_rev/*T* and established its role as the state function governing all irreversible processes.

## 2.5 Kelvin: the absolute temperature scale (1848–1852)

**William Thomson** (1824–1907), later Lord Kelvin, approached the same physics from the engineering side — he had worked on steam-engine efficiency at Glasgow before turning to fundamental questions. His contributions:

- **Absolute temperature** (1848 paper; B7): he proposed a temperature scale independent of any particular thermometric substance, defined by Carnot's theorem — the ratio of absolute temperatures equals the ratio of heats exchanged in reversible engines. This is the conceptual origin of the **kelvin**, now fixed exactly by the definition *k_B* = 1.380649×10⁻²³ J/K (SI 2019). Thomson's scale placed absolute zero at −273.15 °C on the Celsius scale (the value −273.16 °C relative to the ice point was later refined via the triple point of water, 273.16 K exactly).
- **Kelvin–Clausius statement of the second law**: "It is impossible, by means of inanimate material agency, to derive mechanical effect from any portion of matter by cooling it below the temperature of the coldest of the surrounding objects" — no engine can absorb heat from a single reservoir and convert it wholly to work.
- **Dynamical theory of heat**: Thomson explicitly framed thermodynamics as the dynamics of heat — the etymological source of the discipline's name.

## 2.6 Sign conventions and the first law (fixed policy)

Because the history mixes conventions, this treatise fixes one explicitly and flags every departure:

> **SIGN CONVENTION (D06).** *W* is the work done **on** the system; *Q* is heat transferred **to** the system. For a quasi-static process involving only boundary (pV) work, δ*W* = −*p* d*V* (compression, d*V* < 0, gives positive work input). The first law reads **Δ*U* = *Q* + *W***, with *U* the internal energy. Heat-engine literature often writes *W*_by = −*W*_on and Δ*U* = *Q* − *W*_by; whenever such a source is quoted, the conversion is stated explicitly. Differential heat and work are written δ (inexact differentials) because they are path-dependent, while *d* denotes exact differentials of state functions.

This convention follows Clausius–Callen and is the one used throughout Parts 5–9 unless flagged otherwise.

## 2.7 The mechanical equivalent of heat: the debates resolved

The caloric-versus-kinetic controversy (§2.13 below) was settled quantitatively by three converging lines:

1. **Joule's mechanical equivalent** (§2.3): heat produced ∝ work done, same ratio for all substances and methods tested.
2. **Regnault's precise calorimetry** (1840s–60s; B12): meticulous measurements of gas specific heats, latent heats, and vapor densities supplied the data against which any theory had to be tested; Regnault's values for the mechanical equivalent agreed with Joule's within experimental error.
3. **The kinetic-theory consistency check**: once Clausius and Maxwell developed the molecular picture (D07 territory), the specific heats of gases predicted by equipartition matched experiment approximately — the first microscopic *explanation* of thermodynamic quantities, though the theory's foundation remained macroscopic.

By the late 1850s, the caloric theory was dead: heat was energy in transit, work was energy in transit, and their sum conserved internal energy. What remained missing was the *direction* — why heat flows one way, why engines have efficiency limits, why time has an arrow. That was Clausius's entropy.

## 2.8 Entropy and the second law: the Clausius–Kelvin synthesis

The second law emerged in two equivalent formulations whose equivalence was proved by Clausius and Kelvin independently:

- **Clausius statement**: heat cannot pass spontaneously from a colder to a hotter body.
- **Kelvin–Planck statement**: no cyclic device can absorb heat from a single reservoir and produce a net amount of work.

The equivalence proof (standard; reproduced in Part 5) constructs a composite engine+refrigerator violating one statement iff it violates the other. Entropy was Clausius's mathematical encoding of this asymmetry: for a reversible process *dS* = δ*Q*_rev/*T*, and for any real (irreversible) process *dS* > δ*Q*/*T* — the **Clausius inequality**. The entropy of an isolated system never decreases; this is the formal expression of the arrow of time at the macroscopic level.

## 2.9 Worked example: the Carnot efficiency bound

The cleanest derivation of the central result of all thermodynamics — and the reason Carnot's book is still read — runs as follows. Consider a reversible cycle operating between a hot reservoir at *T_h* and a cold reservoir at *T_c*, exchanging heats *Q_h* (absorbed) and *Q_c* (rejected) and producing net work *W*_by = *Q_h* − *Q_c* (first law around the cycle, Δ*U* = 0).

For the reversible cycle, Clausius's equality applies to each isothermal leg:

- Hot isotherm (at *T_h*): *Q_h* = *T_h* Δ*S*.
- Cold isotherm (at *T_c*): *Q_c* = *T_c* Δ*S* — with the *same* entropy change magnitude, because the adiabatic legs connect the same two states and *dS* = 0 on adiabats, so the entropy rise on the hot leg equals the entropy fall on the cold leg.

Therefore

> **η_Carnot = W_by / Q_h = 1 − Q_c/Q_h = 1 − T_c/T_h.**

Numerical illustration (Level A; the bound is exact): a steam plant rejecting heat at *T_c* = 300 K (≈27 °C cooling water) and receiving steam at *T_h* = 800 K has η ≤ 1 − 300/800 = 0.625. No engineering improvement can exceed 62.5% for those reservoir temperatures; real Rankine plants achieve ~0.35–0.45 because of irreversibilities (Part 7). The result is often misquoted as applying to *any* engine; it applies only to reversible cycles between two *thermal reservoirs* — real engines are irreversible and necessarily fall below it. Note the temperature must be absolute (kelvin): the formula is meaningless on the Celsius scale, which is why Thomson's absolute scale was not a convenience but a necessity.

**Figure description (for the archive's figure program):** the *Carnot cycle on a T–S diagram* — a rectangle bounded by two isotherms (*T_h* top, *T_c* bottom) and two vertical adiabats. The area enclosed equals the net work output *W* = (*T_h* − *T_c*)Δ*S*; the heat absorbed is the top edge length *T_h*Δ*S*; efficiency = area/top-edge = 1 − *T_c*/*T_h*. This diagram, introduced by Clapeyron and Gibbs and now universal, is the single most important figure in thermodynamics.

## 2.10 Boundary of this installment

The narrative here closes at the mid-1850s: caloric is dead, energy is conserved, the second law is formulated, entropy exists, absolute temperature exists, and the Carnot bound is proved. The remaining history — Helmholtz's free-energy precursor (1847, noted above), the delayed recognition and monumental synthesis of **Josiah Willard Gibbs** (*On the Equilibrium of Heterogeneous Substances*, 1873–78), **Max Planck**'s absolute thermodynamic temperature and treatise (1887–97), **Walther Nernst**'s heat theorem (1906), **Carathéodory's** axiomatic second law (1909), **Onsager's** reciprocal relations (1931), **Szilard** and **Landauer** on information (1929, 1961), and the modern postulatory school of **Callen** — belongs to Installment 02 (Part 2b) and beyond. The historical controversies catalog (§2.13 in the full TOC) will likewise be completed there.

---

*Installment 1 ends at Part 2 §2.9/§2.10. Installment 2 continues Part 2b (§§2.10–2.13: Gibbs through modern developments and controversies) and completes Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        06 — Thermodynamics
CURRENT DOCUMENT ID:   PHYS-D06
CURRENT PART:          2 (historical development, through §2.10 boundary)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2a)
COMPLETED SECTIONS:    Blueprint plans (RECON, TOC, BIBLIOGRAPHY); Part 1 complete
                       (§§1.1–1.7); Part 2 §§2.1–2.9 (prehistory → Carnot → Mayer/Joule/
                       Clausius/Kelvin → entropy → Carnot efficiency worked example)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2b §§2.10–2.13 (Gibbs, Planck, Nernst, Carathéodory, Callen,
                       Onsager, Szilard/Landauer, controversies); Parts 3–15
                       (see TOC_AND_ALLOCATION.md; 9 installments planned)
APPROXIMATE WORD COUNT: ~4,700 of 75,000 target (~6%); this installment ~4,700 words
SOURCES CONSULTED:     Carnot 1824; Mayer 1842; Joule 1850; Clausius 1850/1854/1865;
                       Thomson 1851/1852; Clapeyron 1834; Helmholtz 1847;
                       Gibbs 1873–78 (cited, treated in Inst-02); Planck 1897;
                       Carathéodory 1909; Callen 1948/1985; Fermi 1956;
                       Kondepudi & Prigogine 2014; Truesdell 1980; Cardwell 1971;
                       BIBLIOGRAPHY.md entries B1–B50
EQUATIONS DOCUMENTED:  ΔU = Q + W (sign convention fixed); δW = −p dV; dS = δQ_rev/T;
                       Carnot efficiency η = 1 − T_c/T_h (worked example with numbers);
                       Clausius inequality ∮ δQ/T ≤ 0 (stated)
IMPORTANT CONCEPTS ESTABLISHED: thermodynamics as axiomatic macroscopic theory;
                       system/boundary/equilibrium/process/reservoir/cycle taxonomy;
                       sign convention (work ON system); caloric vs kinetic theory;
                       Carnot theorem & reversible cycle; mechanical equivalent of heat;
                       entropy (εν τροπη = "energy transformed"); Clausius vs Kelvin
                       second-law statements; absolute temperature; T–S Carnot diagram
CROSS-REFERENCES CREATED: PHYS-D07 (statistical foundations), PHYS-D08 (transport),
                       PHYS-D16/D17 (relativistic thermo), PHYS-D20/D24 (quantum/info),
                       PHYS-D26 (critical phenomena), PHYS-D34/D46 (BH thermo),
                       PHYS-D36 (plasma), PHYS-D39 (kinetics), PHYS-D49/D50 (noneq)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D06-Inst-02.md — Part 2b (§§2.10–2.13:
                       Helmholtz 1847 detail → Gibbs 1873–78 → Planck 1887–97 →
                       Nernst 1906 → Carathéodory 1909 → Callen modern → Onsager 1931 →
                       Szilard 1929/Landauer 1961 → 20th-c. extensions → controversies)
                       then Part 3 complete (concepts & terminology, incl. termination table).
```
