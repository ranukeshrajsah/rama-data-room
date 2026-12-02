---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
department: "III — Electromagnetism and Optics"
domain_number: 11
domain_title: Electromagnetism
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "4,349 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (of 10 planned; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector calculus (∇·, ∇×, ∇²); ordinary and partial differential"
---
# PHYSICS DOMAIN 11 — ELECTROMAGNETISM

```
DOCUMENT ID:            PHYS-D11
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          11
DOMAIN TITLE:           Electromagnetism
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      4,349 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (of 10 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus (∇·, ∇×, ∇²); ordinary and partial differential
equations; multivariable integration; Newtonian mechanics (PHYS-D01); elementary
mathematical physics (PHYS-D03 for special functions, Green's functions, distributions)
PRIMARY SUBJECTS:       Electric charge, currents, E and B fields, electrostatics,
magnetostatics, electromagnetic induction, Maxwell's equations, electromagnetic
energy and momentum, quasistatics, boundary conditions, gauge freedom
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D12, PHYS-D13,
PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D21, PHYS-D27, PHYS-D29, PHYS-D36, PHYS-D37,
PHYS-D40, PHYS-D41, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, Gauss/Stokes theorems, Poisson/Laplace and
wave equations, separation of variables, Green's functions, distribution theory
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Gilbert De Magnete (1600); Coulomb Mémoires (1785–1791);
Ørsted Annales (1820); Ampère Théorie (1826); Biot–Savart (1820); Faraday
Experimental Researches (1831–1851); Maxwell On Physical Lines of Force (1861–62);
Maxwell Treatise (1873)
SECONDARY SOURCES:      Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky &
Phillips 1962; Landau & Lifshitz vol. 8; Purcell & Morin 2013; Feynman Lectures
vol. II; Whittaker; Darrigol 2000; Siegel 1991
KNOWN LIMITATIONS:      Installments 2–10 pending; Parts 3–15 incomplete
NEXT INSTALLMENT:       PHYS-D11-Inst-02.md (Part 2 §§2.9–2.12 + Part 3 §3.1 onward)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 §§2.1–2.8 (through Maxwell, ending ~1865) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D11 Electromagnetism: RC charge & RL current step response](assets/plots/rc_rl.png) <!-- asset:PHYS-D11-rc_rl.png -->
## 1.1 Formal definition

**Electromagnetism** is the classical theory of electric charge, electric current, and the electric and magnetic fields that mediate their interactions — including the interaction of those fields with matter — as encapsulated in Coulomb's law, the Biot–Savart law, Faraday's law of induction, the Lorentz force law, and Maxwell's four equations, together with the energy–momentum structure (electromagnetic energy density, Poynting vector, Maxwell stress tensor) that follows from them.

The name is a single word because the theory is a single theory: *electricity* and *magnetism* are not two phenomena that happen to coexist but two aspects of one field. The etymology is instructive. *Electricity* derives from the Greek *ēlektron* (ἤλεκτρον), the amber of Thales of Miletus (c. 585 BCE), which when rubbed attracts light objects — the earliest recorded electrical observation [D11-B01, B02]. *Magnetism* derives from *Magnētis lithos* (Μαγνῆτις λίθος), the stone of Magnesia in Thessaly, the lodestone. Gilbert of Colchester, in *De Magnete* (1600), coined *electricus* for the amber-like attraction to distinguish it from magnetic attraction, and thereby fixed the vocabulary that separates the two phenomena in name while Maxwell's equations reunified them in substance [D11-B02].

Electromagnetism is formulated in SI units throughout this treatise (post-2019 SI; CODATA 2022). Vacuum constants: ε₀ = 8.8541878128(13)×10⁻¹² F m⁻¹; μ₀ = 1.25663706212(19)×10⁻⁶ N A⁻² — **measured, not exact, since the 2019 SI redefinition** (the historical value 4π×10⁻⁷ N A⁻² is retained to ~10⁻¹⁰ relative precision but is no longer definitional); c = 299 792 458 m s⁻¹ (exact); e = 1.602176634×10⁻¹⁹ C (exact); fine-structure constant α ≈ 1/137.036 [D11-B35, B37].

## 1.2 Objects of investigation

The discipline studies six interlocking objects:

1. **Electric charge** — the source of the electric field; quantized in units of e (the electron charge), conserved in all known processes; positive and negative. Charge density ρ (C m⁻³), surface charge σ (C m⁻²), line charge λ (C m⁻¹).
2. **Electric current** — moving charge; conduction current density **J** (A m⁻²), convection current, surface current **K** (A m⁻¹), total current I (A). Bound by the continuity equation ∂ρ/∂t + ∇·**J** = 0 — charge conservation in local form.
3. **The electric field E** (V m⁻¹) and **the magnetic field B** (T = V s m⁻²): vector fields defined operationally by the Lorentz force **F** = q(**E** + **v**×**B**); they carry energy, momentum, and propagate at finite speed.
4. **Matter response** — polarization **P** (C m⁻²) of dielectrics and magnetization **M** (A m⁻¹) of magnetic materials; the auxiliary fields **D** = ε₀**E** + **P** and **H** = **B**/μ₀ − **M**; bound charge and bound current densities.
5. **Potentials** — scalar potential V (V) and vector potential **A** (T·m), defined up to gauge transformations; indispensable computationally, subtle ontologically.
6. **Electromagnetic energy and momentum** — field energy density u = ½(ε₀E² + B²/μ₀) in vacuum; Poynting vector **S** = **E**×**H**; momentum density ε₀**E**×**B**; the Maxwell stress tensor.

## 1.3 Central questions

- **What is charge?** Its quantization, conservation, and additivity are Level A facts; its ultimate nature (why e is the unit, why charge comes in ± pairs with no isolated magnetic poles) remains open — Dirac's quantization argument (Level D) and grand-unified theories provide candidate answers (PHYS-D22).
- **What is a field?** Is the field a convenient bookkeeping device for action-at-a-distance, or a physical entity with energy and momentum? Maxwell's theory forces the latter reading (Part 6).
- **Why do E and B transform into each other?** In different inertial frames, what one observer calls pure E another sees as E plus B — a fact whose full explanation requires the Lorentz-covariant formulation (PHYS-D16) but which already manifests in Maxwell's equations.
- **Why is c = 1/√(μ₀ε₀)?** Maxwell derived the wave speed from his equations and found it equal to the measured speed of light — the first great unification in physics. Post-2019 SI, c is exact and the relation is a statement about ε₀ and μ₀, both measured.
- **Where does the classical theory end?** Quantum electrodynamics (PHYS-D21) quantizes the field; relativity (PHYS-D16) covariantizes it; plasma physics (PHYS-D36), condensed matter (PHYS-D26–D29), and optics (PHYS-D12–D15) extend its applications.

## 1.4 Scope boundaries

This treatise owns the **classical, pre-covariant** formulation. Explicit deferrals (from the domain reconnaissance):

| Topic | Owner | D11 treatment |
|---|---|---|
| Radiation, antennas, scattering, waveguides, cavities, Čerenkov radiation | PHYS-D12 | Wave equation derived; c proven; propagation phenomenology deferred |
| Circuits, devices, signals, noise | PHYS-D13 | RC/RL/RLC and skin effect derived; lumped-element theory deferred |
| Quantum optics, lasers, coherent states | PHYS-D15 | Classical wave basis only |
| Covariant tensor formulation, Lorentz invariance proofs, relativistic charge/current | PHYS-D16 | Maxwell equations in 3-vector form; covariance asserted, not derived |
| Gauge theory proper, photons, QED, renormalization | PHYS-D21 | Gauge freedom as classical symmetry only |
| Plasma waves, MHD, two-fluid dynamics | PHYS-D36 | Conducting media and eddy currents noted |
| Magnetism of solids (exchange, domains, band theory) | PHYS-D27 | Phenomenological M, χ_m, hysteresis only |
| Superconductivity (Meissner effect, London equations) | PHYS-D29 | Perfect diamagnetism as limiting case |
| Geodynamo, ionosphere | PHYS-D37 | Earth's field as magnetostatics application |
| MRI, radiation therapy | PHYS-D40 | Larmor precession at physical level only |

The boundary with PHYS-D12 is the sharpest: D11 derives Maxwell's equations, proves electromagnetic waves exist and travel at c, and stops before retarded potentials, multipole radiation, antennas, and scattering become the subject (previewed in Part 10).

## 1.5 The field as the first modern field theory

Newtonian gravitation (PHYS-D01, D16) is action-at-a-distance: masses exert forces on masses instantaneously across space, with no mediating entity. Maxwell's theory is structurally different: the **field** is a dynamical entity, defined at every point of space and time, carrying energy and momentum, obeying local partial differential equations, and propagating influences at finite speed. The displacement current — ∂**D**/∂t as a source of **H** — is the term that makes this possible; without it, Ampère's law is inconsistent with charge conservation for time-dependent situations.

This ontological shift — from forces between bodies to fields as things — is the template for all subsequent field theories: the Standard Model (PHYS-D21/D22), general relativity (PHYS-D17), and even the effective field theories of condensed matter. Gravitational waves (PHYS-D35) are the direct descendant of Hertz's radio waves. The conceptual difficulty of "empty space carrying energy and momentum" was the price Maxwell paid for a consistent, predictive, unified theory — and it was paid gladly, because the theory predicted light itself.

## 1.6 Major branches and subdisciplines

Following the plan's branch map:

1. **Electrostatics** — Coulomb → Gauss → potential → boundary value problems → multipoles.
2. **Matter in electrostatic fields** — conductors, dielectrics, polarization **P**.
3. **Magnetostatics** — Biot–Savart → Ampère → vector potential → magnetic materials.
4. **Time-dependent fields** — Faraday → displacement current → four Maxwell equations → waves (preview).
5. **Electromagnetic energy and momentum** — Poynting, stress tensor, field momentum.
6. **Quasistatics and lumped circuits** — RC/RL/RLC, skin effect (intro).
7. **Boundary conditions and interface phenomena** — normal/tangential conditions with and without surface sources.
8. **Analogies, duality, and symmetry** — electrostatics–gravity analogy, E↔B duality.
9. **Gauge freedom** — scalar and vector potentials, gauge transformations, why potentials matter.
10. **Historical development** — Parts 2 (this installment and Installment 2).

## 1.7 Contemporary relevance

Classical electromagnetism is the daily computational engine of the modern world: the power grid (generation, transmission, transformation — PHYS-D43), electronics (PHYS-D13), magnetic resonance imaging (PHYS-D40), radio and radar (PHYS-D12), particle accelerators (PHYS-D45), and virtually every sensor and actuator. It remains the framework in which precision tests of fundamental physics are expressed — searches for photon mass, fifth forces, and deviations from Coulomb's law (Part 12). Its classical equations are also the low-energy limit against which quantum electrodynamics is calibrated: α is measured through EM phenomena, and the fine-structure constant is the most precisely determined constant in physics.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(§§2.1–2.8 in this installment, ending at Maxwell's *Treatise* (1873) with the narrative boundary placed at the 1865 "Dynamical Theory of the Electromagnetic Field"; Hertz, Heaviside, Lorentz, and the 20th century continue in Installment 2.)*

## 2.1 Prehistory and antiquity: amber and lodestone

The two phenomena that would merge into electromagnetism were observed separately for millennia. Thales of Miletus (c. 585 BCE) recorded that amber (*ēlektron*), when rubbed with fur, attracts light objects such as straw and chaff — the first documented electrical observation [D11-B01, B02]. Theophrastus (*On Stones*, c. 300 BCE) noted that certain stones attract iron, the magnetic counterpart. Both observations were qualitative curiosities; neither Greek nor Roman natural philosophy produced a quantitative theory, and the distinction between the two attractions was not systematically maintained — lodestone and amber were often conflated in medieval lapidaries.

The critical observation was **quantitative**: the force between charged or magnetic bodies falls off with distance. This could not be established without precision instrumentation, which did not exist before the 18th century. The conceptual work of the intervening centuries was instead **definitional**: distinguishing electricity from magnetism, attraction from repulsion, conductors from insulators.

## 2.2 Gilbert and the scientific study of magnetism

**William Gilbert** (1544–1603), physician to Elizabeth I, published *De Magnete, Magneticisque Corporibus, et de Magno Magnete Tellure* (London, 1600) — the first systematic experimental treatise on a physical phenomenon since Archimedes [D11-B02]. Gilbert's contributions were multiple:

- **Terrella experiments**: he magnetized a spherical lodestone and showed that a small compass needle behaves on it exactly as on Earth — establishing that Earth itself is a giant magnet, with magnetic poles near (but not coincident with) the geographic poles.
- **The dipole nature of magnetism**: he recognized that every magnet has two poles, that like poles repel and unlike attract, and that breaking a magnet yields two smaller magnets — pole indivisibility as an empirical fact.
- **The electricity–magnetism distinction**: Gilbert showed that amber's attraction is different in kind from lodestone's — it acts on all light bodies, not just iron; it is destroyed by moisture; it has no directional character analogous to poles. He coined *electricus* for the former, fixing the terminological split that would persist until Maxwell.
- **Method**: Gilbert insisted on experiment over authority — "in the investigation of occult matters, everyone is his own best witness" — and his treatise is a landmark of the experimental method.

Gilbert's error was equally instructive: he denied that electricity and magnetism could be related, a judgment that held for two centuries. His work nevertheless founded the discipline: the magnetic compass, the first precision instrument of navigation, was given a physical explanation.

## 2.3 Eighteenth-century electrostatics: fluids, jars, and conductors

The 18th century built the empirical foundation for Coulomb. Key developments:

- **Stephen Gray** (1729): distinguished **conductors** from **insulators** — metals transmit charge, glass and resin do not; a boy suspended by silk threads could be electrified at one end while standing on an insulated platform. This established that charge can move through matter, a fact whose dynamical theory would take another century.
- **Charles du Fay** (1733): proposed the **two-fluid theory** — vitreous (glass-rubbed) and resinous (amber-rubbed) electricity are distinct fluids; like fluids repel, unlike attract. This explained the existence of both attraction and repulsion within a fluid picture.
- **Benjamin Franklin** (1747–1752): the **single-fluid theory** — electricity is one fluid; electrification is an excess or deficit of it; "positive" and "negative" denote surplus and deficiency (Franklin's sign convention, reversed from du Fay's, survives to this day). Franklin's kite experiment (1752) established lightning as electrical discharge — the first connection between laboratory electricity and atmospheric phenomena.
- **The Leyden jar** (1745, Ewald Georg von Kleist; independently Pieter van Musschenbroek): a glass vessel coated inside and out with metal foil storing charge — the first capacitor, enabling quantitative charge measurements and the study of discharge.
- **Abbé Nollet** and others mapped the "electric fire" phenomenologically; Jean-Antoine Nollet's *lettres* and the *Mémoires de l'Académie* of the period record the explosion of electrostatic research.

By 1780, electrostatics had precision instruments (electroscopes, pith-ball electroscopes, condensing electroscopes) but no quantitative law. The force law was still unknown.

## 2.4 Coulomb and the inverse-square law

**Charles-Augustin de Coulomb** (1736–1806), engineer and member of the Académie royale des sciences, resolved the central question with the **torsion balance** — a device he had invented for measuring tiny torques. His memoirs in the *Mémoires de mathématique et de physique* (1785, 1788–89, 1789–91) [D11-B03] reported:

- **Charges**: the force between two small charged spheres varies as the **inverse square of their separation** and is proportional to the product of their charges: F = k_e q₁q₂/r² (modern form; Coulomb expressed it in terms of "masses" of electricity).
- **Magnetic poles**: the same inverse-square law holds for the force between magnetic poles.
- **Sign**: like charges/poles repel, unlike attract — confirming the two-sign structure.

Cavendish had earlier (1770s, unpublished until 1879) performed null experiments bounding deviations from the inverse-square law; Coulomb's torsion balance gave the first quantitative measurement. The inverse-square form is the same as Newton's gravitation — a structural hint, not yet understood, that would only resolve with field theory. Modern tests (Williams, Faller & Hill 1971; later work) confirm the inverse-square law to parts in 10¹⁶, and searches for photon mass place m_γ < 10⁻¹⁸ eV (PDG) — Coulomb's law remains one of the most precisely verified laws in physics [D11-B38, B52].

The inverse-square law, however, is **action-at-a-distance**: it asserts an instantaneous influence across empty space with no mediating mechanism. This was philosophically uncomfortable (Newton himself had expressed the same discomfort about gravity) but mathematically sufficient. The resolution — fields — awaited Ørsted, Ampère, and Faraday.

## 2.5 Current electricity: Volta, Ohm, and the first circuits

While electrostatics matured, a second electrical phenomenon emerged from biological studies:

- **Luigi Galvani** (1791): frog-leg contractions from contact with metals — "animal electricity," a debated interpretation.
- **Alessandro Volta** (1800): the **voltaic pile** — alternating zinc and copper discs separated by brine-soaked cloth produced a steady current. Volta correctly interpreted it as contact electricity between dissimilar metals ("On the Electricity excited by the mere Contact of conducting Substances," *Phil. Trans.* 90, 403–431 [D11-B05]); Galvani's animal electricity was a red herring. The pile provided the first continuous current source — the battery — and made quantitative current studies possible.
- **Georg Simon Ohm** (1827): *Die galvanische Kette, mathematisch bearbeitet* — the **Ohm's law** V = IR, derived from an analogy with Fourier's heat conduction; initially rejected by German physicists, it became foundational [D11-B09].
- **Humphry Davy** (1807–08): electrolysis — quantitative decomposition of compounds by current, laying groundwork for atomic-scale charge concepts and Faraday's later laws.

These developments supplied the **sources** — steady currents — whose magnetic effects would be discovered by Ørsted and quantified by Ampère.

## 2.6 Ørsted and the birth of electromagnetism

**Hans Christian Ørsted** (1777–1851), professor at Copenhagen, discovered in 1820 that an electric current deflects a magnetic compass needle [D11-B06]. His experiment — a wire carrying current placed parallel to a magnetic needle — showed a deflection perpendicular to both, a result he published as "Experimenta circa effectum ferri magnetici in acum electricum" (*Annales de Chimie et de Physique* 17, 1820). This was the **first demonstration that electricity and magnetism are related** — the event that created the field of electromagnetism.

The discovery was communicated rapidly through European scientific networks: Arago demonstrated it to the Académie des Sciences in Paris within weeks. The response was immediate and quantitative:

- **Jean-Baptiste Biot** and **Félix Savart** (1820) measured the force between a current element and a magnetic pole, establishing the **Biot–Savart law** — the inverse-square, directional force law for current elements [D11-B07].
- **Pierre-Simon Laplace** recast their result as a force on a current element: d**F** ∝ I d**l** × **B**, the modern form of the magnetic force on a current.
- **André-Marie Ampère** (1775–1836), already famous for electrodynamics work, developed the comprehensive theory: the **force between current elements** (Ampère's force law), the equivalence of current loops to magnetic dipoles, and the first mathematical theory of electrodynamics [D11-B08]. Ampère's *Théorie mathématique des phénomènes électrodynamiques* (1826) is the founding treatise.

Ampère's formulation used action-at-a-distance between current elements — mathematically complete but conceptually unsatisfying. His force law is not symmetric under exchange of the two current elements (unlike Coulomb's law for charges), a defect that later led to its replacement by the field formulation. The Biot–Savart law, in contrast, gives the field directly: **B**(r) = (μ₀/4π)∫ **J**(r')×(r−r')/|r−r'|³ dV' — the magnetic analog of Coulomb's law, and the starting point of magnetostatics.

## 2.7 Faraday: induction, fields, and lines of force

**Michael Faraday** (1791–1867), bookbinder's apprentice turned Royal Institution professor, was the most experimental and most conceptual physicist of the era. His *Experimental Researches in Electricity* (original papers 1831–1851; collected in 3 vols., 1839–1855 [D11-B10]) is a masterpiece of systematic experimentation:

- **Electromagnetic induction (1831)**: changing magnetic flux through a circuit induces an electromotive force — demonstrated by moving a magnet into and out of a coil, by opening/closing a nearby circuit, and by the famous **ring experiment** (a changing current in one coil induces current in a second, magnetically coupled coil). Joseph Henry independently discovered induction (1830, published 1831). This is the phenomenon behind every generator, transformer, and electric motor.
- **Electro-magnetic rotation (1832)**: continuous rotation of a current-carrying wire in a magnetic field — the first electric motor, demonstrating that magnetic forces can do mechanical work.
- **Electrolysis laws (1833–34)**: quantitative laws of chemical decomposition by current — the amount of substance decomposed is proportional to the charge passed; the proportionality constant (Faraday constant) links electricity to atomic-scale charge.
- **The field concept**: Faraday's deepest contribution was conceptual. He introduced **lines of force** — a visual, physical picture of the field as real curves filling space, beginning on positive charges and ending on negative, or closing on themselves around currents. For Faraday, the field was not a mathematical convenience but a physical reality — "force" extended through space. This was the conceptual breakthrough that Maxwell would mathematize.
- **Diamagnetism (1845)**: Faraday discovered that all materials are weakly repelled by magnetic fields (diamagnetism), and that bismuth is strongly diamagnetic — the first magnetic property distinct from ferromagnetism.

Faraday's field concept was initially dismissed by the mathematical physicists (including Maxwell's predecessors) as unmathematical — a pictorial metaphor rather than a theory. Its vindication would come through Maxwell's equations.

## 2.8 Maxwell: the field equations and the displacement current

**James Clerk Maxwell** (1831–1879) synthesized the scattered discoveries into a single mathematical theory. His work proceeded in three stages:

**Stage 1 — "On Faraday's Lines of Force" (1855–56)**: Maxwell recast Faraday's lines as a fluid-flow analogy, establishing that the field can be represented mathematically.

**Stage 2 — "On Physical Lines of Force" (1861–62)**: Maxwell constructed a mechanical model — vortices in an elastic medium with idle wheels between them — from which he derived the relations between electric and magnetic phenomena. This model, though physically wrong as mechanics, yielded the correct mathematical structure. Critically, Maxwell introduced the **displacement current**: a changing electric field ("displacement" in his vortex picture) produces a magnetic field, just as a conduction current does. This term — ∂**D**/∂t — resolved the inconsistency between Ampère's law and charge conservation for time-dependent fields, and made electromagnetic waves possible.

**Stage 3 — "A Dynamical Theory of the Electromagnetic Field" (1865)**: Maxwell presented the theory in its modern form — twenty equations in quaternion notation (later reduced to four vector equations by Heaviside and Hertz) relating **E**, **B**, **D**, **H**, ρ, and **J**. He showed that the equations predict electromagnetic waves propagating at speed c = 1/√(μ₀ε₀), which he identified with the measured speed of light — the first theoretical prediction that light is electromagnetic. The *Treatise on Electricity and Magnetism* (1873, 2nd ed. 1881 [D11-B12]) is the comprehensive statement; it contains the field equations, the energy theorem, and the electromagnetic theory of light.

Maxwell's theory was initially received with skepticism — it was mathematically elegant but lacked direct experimental confirmation of its most radical prediction: that electromagnetic waves exist and propagate at light speed. That confirmation came with Hertz (Part 2 continues in Installment 2).

### Worked example — field of a point charge

To fix the level of rigor used in this treatise, we evaluate the simplest nontrivial solution of the electrostatic field equations.

**Problem.** A point charge q sits at the origin in vacuum. Find **E**(r) and V(r).

**Solution.** For r ≠ 0, the charge density vanishes, so Gauss's law ∇·**E** = ρ/ε₀ reduces to ∇·**E** = 0, and Faraday's law in electrostatics gives ∇×**E** = 0, hence **E** = −∇V with ∇²V = 0 away from the origin. Spherical symmetry demands **E** = E(r) r̂. Applying Gauss's law to a sphere of radius r centered on the charge:

∮ **E**·d**A** = E(r)·4πr² = q/ε₀

⟹ **E**(r) = (1/4πε₀) q/r² r̂ = k_e q/r² r̂,  k_e = 8.9875517923×10⁹ N m² C⁻².

The potential follows from V = −∫**E**·d**l** = k_e q/r (choosing V(∞) = 0). The singularity at r = 0 is handled distributionally: ∇²(1/r) = −4πδ³(r), so Poisson's equation ∇²V = −ρ/ε₀ is satisfied with ρ = qδ³(r) — the Dirac delta is not a convenience but the correct representation of a point source (PHYS-D03 supplies the distribution theory).

**Physical interpretation.** The inverse-square field is the unique spherically symmetric solution of Laplace's equation in vacuum with the correct source strength; it is also the static limit of the retarded field (PHYS-D12) — for a charge at rest, retardation effects vanish and Coulomb's law is exact.

### Figure 1 — Field lines of a point charge and a dipole

Figure 1 (to be rendered in the archival edition) shows: (a) radial field lines of a positive point charge, with arrowheads pointing outward and density falling as 1/r²; (b) the field of an electric dipole — two equal and opposite charges ±q separated by small distance d — with field lines emerging from +q, curving around, and terminating on −q; in the far field (r ≫ d) the pattern approaches that of a pure dipole with moment **p** = q**d**, and the field falls as 1/r³ on the equatorial plane and 1/r³ along the axis with angular dependence (3cos²θ − 1). The figure illustrates the superposition principle and the multipole hierarchy (monopole → dipole → higher) developed in Part 3.

---

*Installment 1 ends at §2.8 (Maxwell's 1865 Dynamical Theory; the 1873 Treatise is noted as the culminating statement). Installment 2 continues Part 2 (§§2.9–2.12: Hertz's confirmation, Lorentz's electron theory, 20th-century developments, and historical controversies) and begins Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        11 — Electromagnetism
CURRENT DOCUMENT ID:   PHYS-D11
CURRENT PART:          2 (historical development, through §2.8)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2)
COMPLETED SECTIONS:    Blueprint; D11 reconnaissance; TOC/allocation; bibliography
                       (54 entries); Part 1 complete (§§1.1–1.7); Part 2 §§2.1–2.8
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.9–2.12; Parts 3–15 (see TOC_AND_ALLOCATION)
APPROXIMATE WORD COUNT: ~4,350 of 80,000 target (~5%)
SOURCES CONSULTED:     Gilbert 1600; Coulomb 1785–91; Ørsted 1820; Biot–Savart 1820;
                       Ampère 1826; Faraday 1831–55; Maxwell 1861–62, 1865, 1873;
                       Volta 1800; Ohm 1827; CODATA 2022; NIST SI Brochure 2019;
                       Whittaker; Darrigol 2000; Siegel 1991; PDG photon-mass bound
EQUATIONS DOCUMENTED:  Coulomb's law F = k_e q₁q₂/r² (verbal+numeric); point-charge
                       field E = k_e q/r² r̂ and V = k_e q/r (worked example);
                       Biot–Savart law stated (full development in Part 5);
                       ∇·E = ρ/ε₀, ∇²V = −ρ/ε₀, ∇·B = 0 previewed
IMPORTANT CONCEPTS ESTABLISHED: two-fluid vs one-fluid charge theories; conductors
                       vs insulators; torsion balance; inverse-square law; action-at-
                       a-distance vs field ontology; displacement current; lines of
                       force; induction; electrolysis laws; diamagnetism; c =
                       1/√(μ₀ε₀); μ₀ measured not exact (post-2019 SI)
CROSS-REFERENCES CREATED: PHYS-D01 (Newtonian mechanics base), PHYS-D03 (vector
                       calculus, distributions, Green's functions), PHYS-D12
                       (radiation, antennas — boundary), PHYS-D13 (circuits),
                       PHYS-D16 (covariance), PHYS-D21 (QED), PHYS-D22 (GUT/monopoles),
                       PHYS-D26/D27 (magnetic materials), PHYS-D29 (superconductivity),
                       PHYS-D36 (plasma), PHYS-D37 (geodynamo), PHYS-D40 (MRI),
                       PHYS-D45 (accelerators), PHYS-D49 (nonlinear media)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none; note TOC_AND_ALLOCATION estimated Inst-01 at
                       ~9,500 words covering only ancient→Ørsted, but user directive
                       for this write was ~4,000–5,000 words through Maxwell ~1865 —
                       plan file should be updated to reflect realized pacing.
EXACT NEXT GENERATION TASK: Write PHYS-D11-Inst-02.md — Part 2 §§2.9–2.12
                       (Hertz 1886–88, Lorentz electron theory, 20th century,
                       historical controversies: action-at-a-distance vs contact,
                       ether debates, two-fluid vs one-fluid, priority disputes
                       Faraday/Henry, Ampère/Biot-Savart) then Part 3 §§3.1–3.6
                       (charge, E field, potential, flux, dipole, multipoles).
```
