---
title: "PHYSICS DOMAIN 12 — ELECTRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/installments/PHYS-D12-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D12
department: "III — Electromagnetism and Optics"
domain_number: 12
domain_title: Electrodynamics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~7,000"
actual_word_count: "6,918 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
primary_subjects: "Radiation theory, retarded potentials, moving charges, multipole radiation, antennas, waveguides, scattering, radiation sources"
related_domains: "PHYS-D11 (Electromagnetism), PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D49"
mathematical_requirements: "Vector/tensor calculus, Green functions, Fourier analysis, spherical harmonics, asymptotic methods (developed in Parts 4–5)"
experimental_requirements: "None assumed for Parts 1–2; experimental methods documented in Part 8"
primary_sources: "Maxwell 1865; Hertz 1888/1890; Larmor 1897; Liénard 1898; Wiechert 1900; Lorentz 1909; Heaviside 1893–1912; Schwinger 1949; Čerenkov 1937; Frank–Tamm 1937; Ginzburg–Frank; Emma et al. 2010"
secondary_sources: "plan/BIBLIOGRAPHY.md (54 verified entries, keys [D12-B01]–[D12-B54])"
known_limitations: "Installments 2–10 pending; Parts 3–15 incomplete; no equations developed yet beyond historical prediction"
next_installment: "PHYS-D12-Inst-02.md (Part 2 §§2.3–2.5: electron theory → modern XFEL era; Part 3 §§3.1–3.4)"
---
# PHYSICS DOMAIN 12 — ELECTRODYNAMICS

```
DOCUMENT ID:            PHYS-D12
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          12
DOMAIN TITLE:           Electrodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~7,000
ACTUAL WORD COUNT:      6,918 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus; Maxwell's equations and matter response (D11); special-relativistic four-vector notation at statement level (D16); Green's functions and distributions (D03); Newtonian mechanics (D01)
PRIMARY SUBJECTS:       Radiation theory, retarded potentials, moving charges, multipole radiation, antennas, waveguides, scattering, radiation sources
RELATED DOMAINS:        PHYS-D11 (Electromagnetism), PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector/tensor calculus, Green functions, Fourier analysis, spherical harmonics, asymptotic methods (developed in Parts 4–5)
EXPERIMENTAL REQUIREMENTS: None assumed for Parts 1–2; experimental methods documented in Part 8
PRIMARY SOURCES:        Maxwell 1865; Hertz 1888/1890; Larmor 1897; Liénard 1898; Wiechert 1900; Lorentz 1909; Heaviside 1893–1912; Schwinger 1949; Čerenkov 1937; Frank–Tamm 1937; Ginzburg–Frank; Emma et al. 2010
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (54 verified entries, keys [D12-B01]–[D12-B54])
KNOWN LIMITATIONS:      Installments 2–10 pending; Parts 3–15 incomplete; no equations developed yet beyond historical prediction
NEXT INSTALLMENT:       PHYS-D12-Inst-02.md (Part 2 §§2.3–2.5: electron theory → modern XFEL era; Part 3 §§3.1–3.4)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 §§2.1–2.2 (pre-Maxwell action-at-a-distance and ether models; Maxwell's synthesis; Hertz's experimental verification; radio and microwave era) · **Evidence classification:** Levels A–E marked inline; source class noted as `(src: …)`.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D12 Electrodynamics: Axial E-field of ±q dipole (arbitrary units)](assets/plots/dipole_field.png) <!-- asset:PHYS-D12-dipole_field.png -->
## 1.1 Discipline identity

### 1.1.1 Definition and etymology

**Electrodynamics** is the classical theory of *time-dependent* electromagnetic fields and their sources: the theory that explains how moving charges and time-varying currents generate electric and magnetic fields that propagate through space at finite speed, how those propagating fields carry energy, momentum, and angular momentum away from their sources, and how boundaries, media, and source geometry determine the observable structure of electromagnetic radiation [D12-B20; Level A].

The name is a compound of the Greek *ēlektron* (ἤλεκτρον), the amber whose electrostatic properties were known in antiquity and which gave the field its name, and *dynamis* (δύναμις), power or force. In the nineteenth century "electrodynamics" denoted the dynamical, non-static theory of electricity and magnetism as distinct from "electrostatics" and "magnetostatics"; the qualifier *classical* is retrospective, distinguishing the theory from quantum electrodynamics (domain PHYS-D21) and strong-field quantum regimes. The term itself has a layered history worth preserving: Ampère's *Théorie mathématique des phénomènes électrodynamiques* (1826) used *électrodynamique* for the dynamics of current–current interactions specifically; by mid-century the word had broadened to cover the whole non-static theory; and after Hertz's experiments it became, in effect, the name of the theory of electromagnetic waves. Within this corpus the term is reserved for the radiation-and-waves discipline whose foundational field laws are owned by its neighbor PHYS-D11 (Electromagnetism): D11 establishes Maxwell's equations, matter response, boundary conditions, and quasistatics; D12 develops the phenomena those laws predict when sources vary in time — radiation, propagation in bounded systems, and scattering (Level A; src: RECONNAISSANCE §1; Whittaker [D12-B48]).

Two terminological distinctions must be fixed at the outset, because they govern the whole treatise. First, **electrodynamics vs. electromagnetism**: in modern corpus usage, "electromagnetism" (D11) names the complete classical theory of electric and magnetic phenomena including statics and matter response, while "electrodynamics" (D12) names the radiation and wave-propagation consequences of time-dependent sources. This is a division of labor, not a claim that the physics is different; the field equations are shared. Second, **electrodynamics vs. electronics/circuit theory**: the term "electrodynamics" is sometimes used loosely for circuit analysis, but in this corpus circuit, device, and signal-processing physics belongs to PHYS-D13; D12 stops at the field and wave level, treating transmission lines only as the bridge to waveguide physics.

The discipline's defining commitment is **causality with finite propagation speed**: a field at point **r** and time *t* is determined by the source distribution on the past light cone, at the retarded time *t* − *R*/c, not by the instantaneous source state. Every structure in this treatise — retarded potentials, radiation zones, waveguide modes, scattering amplitudes — is an elaboration of that single commitment.

### 1.1.2 Objects of study

The objects of electrodynamics, in order of increasing structural complexity, are:

1. **Source distributions** — charge density ρ(**r**, t) and current density **J**(**r**, t), including surface and line currents as idealizations. Prescribed (externally given) sources are the primary objects; self-consistent sources, in which the field acts back on the charges, are treated where radiation reaction becomes unavoidable.
2. **The electromagnetic fields** **E**(**r**, t) and **B**(**r**, t) in vacuum and in material media, and their potentials *V* and **A**.
3. **Retarded potentials and radiation fields** — the Green-function solutions of the inhomogeneous Maxwell equations; the near (induction), intermediate, and far (radiation) zones of a source.
4. **Guided and confined fields** — propagation modes of transmission lines, waveguides, and cavities; aperture diffraction.
5. **Scattered fields** — the response of bounded bodies, particles, and surfaces to incident radiation.
6. **Radiation mechanisms** — the characteristic field and spectral signatures of particular source motions and environments: oscillating dipoles, accelerated point charges, synchrotron and undulator emission, bremsstrahlung, Čerenkov and transition radiation, and coherent emission from charge bunches.
7. **Field-carried quantities** — energy flux (Poynting vector), linear and angular momentum of radiation, radiation pressure, and the classical coherence properties of emitted fields.
8. **Source mechanisms as physical processes** — the radiation signature of a particular motion or environment is itself an object of study: a charge in a circular orbit radiates a characteristic synchrotron spectrum; a charge crossing a dielectric boundary radiates transition radiation; a charge moving faster than the phase velocity of light in a medium radiates Čerenkov light. Identifying the mechanism from the spectrum and pattern is a core diagnostic skill of the discipline.

Explicitly outside the object list: the quantum photon content of the field (D20/D21), laser gain media and resonator quantum optics (D15), plasma kinetic theory (D36), and accelerator facility engineering (D45). D12 treats these only at the level needed to place its classical results in context (Level A; src: RECONNAISSANCE §2).

### 1.1.3 Central questions

The discipline is organized around four questions, each of which will organize whole parts of the treatise:

- **How do moving charges create fields at distant points?** The answer — retarded potentials and the Liénard–Wiechert solution — is the formal core of Part 5.
- **Why does radiation carry energy away, and what does that imply for the source?** The energy-momentum content of the radiation zone and the classical radiation-reaction problem are treated in Parts 5 and 10.
- **How do boundaries and media select modes, patterns, and spectra?** Guided-wave theory, antennas, and scattering answer this; Parts 6–8.
- **Where does classical electrodynamics fail, and what replaces it?** Strong fields (Schwinger-limit physics), single-photon regimes, and quantum source statistics mark the boundary with D15/D21/D22; this is a Part 12 question.

## 1.2 Scope and boundaries

### 1.2.1 In-scope phenomena

Within scope, treated at the depth allocated in the table of contents: retarded potentials and the Liénard–Wiechert fields of arbitrarily moving point charges; multipole and antenna radiation including elementary dipoles, arrays, and aperture antennas; guided waves (transmission-line bridge, waveguide and cavity modes, cutoff, dispersion, attenuation); scattering and diffraction at introductory level (Rayleigh small-particle limit, Mie solution for spheres, Born approximation, radar cross section, optical theorem); accelerated-charge radiation including bremsstrahlung, synchrotron and undulator/wiggler emission, Čerenkov radiation, and transition radiation; coherent bunch radiation and the classical free-electron-laser concepts (bunching, superradiance, harmonic generation); radiation energy, momentum, angular momentum, and pressure including the Abraham–Minkowski controversy as a documented interpretive issue; and the experimental and computational foundations of all the above (Level B–C depending on subtopic; src: RECONNAISSANCE §2).

### 1.2.2 Explicit exclusions

The following are deliberately excluded and delegated to their authoritative domains (Level A; src: RECONNAISSANCE §2 boundary table):

| Excluded topic | Owning domain | D12 treatment |
|---|---|---|
| Maxwell's equations, constitutive theory, quasistatics | PHYS-D11 | Used as given |
| Circuit theory, devices, noise | PHYS-D13 | Transmission lines only as bridge to waveguides |
| Ray optics, lenses, fiber modes | PHYS-D14 | EM wave propagation only |
| Laser physics, quantum optics, nonlinear optics | PHYS-D15 | Classical FEL/undulator physics only |
| Covariant field foundations, Lorentz transformations | PHYS-D16 | 4-vector notation used, foundations cited |
| QED, photon statistics, strong-field QED | PHYS-D21/D22 | Classical radiation only; quantum regimes flagged |
| Plasma kinetic theory, MHD | PHYS-D36 | Plasma radiation phenomenology only |
| Accelerator lattice, beam dynamics, FEL facility engineering | PHYS-D45 | Source radiation physics only |
| Dosimetry, therapy, imaging protocols | PHYS-D40 | Radiation-production physics only |

The boundary rule is the corpus-wide *authoritative-home* convention: a topic is developed fully exactly once; elsewhere it is stated at the level needed and cited (BLUEPRINT §4.1). The practical consequence for the reader is that this treatise may use, without re-deriving, results such as the boundary conditions on **E** and **B** at dielectric interfaces (D11), the Lorentz transformation of fields (D16), the Schrödinger description of a photon (D20), or the dielectric function of a plasma (D36); conversely, results developed here — the Liénard–Wiechert fields, the synchrotron spectrum, the radar equation — are cited by those domains rather than re-derived.

Historically, the D11/D12 division mirrors the actual development of the subject. The nineteenth-century physicists themselves did not draw this line: Maxwell's Treatise contains both electrostatics and radiation theory; Hertz's papers contain both induction measurements and wave propagation. The distinction became sharp only in the twentieth century, when the radiation formalism (retarded potentials, multipole expansions, antenna theory) grew large enough to constitute a discipline in its own right. The corpus division is therefore a modern organizational convenience, not a claim that the physics is separable — the field equations are shared, and the radiation phenomena are consequences of those equations under time-dependent sources.

A further boundary concern is internal to Department III. D11 and D12 share Maxwell's equations; the distinction is dynamical, not legal. Whenever a result in this treatise appears to belong to D11 (e.g., the Poynting theorem), the treatment here is limited to its radiation-zone consequences, with the general statement deferred to D11. Conversely, D11 defers to D12 for all time-dependent radiation phenomena. This division is enforced in the cross-reference index (Part 11) and in the domain metadata.

## 1.3 Place in the corpus

### 1.3.1 Prerequisites

This treatise assumes, at statement level with citation rather than re-derivation (BLUEPRINT §5): classical mechanics including oscillators, energy methods, and reference frames (D01); vector calculus in all standard coordinate systems, Green's functions, distributions, Fourier and Laplace transforms, and special functions including Bessel and Hankel functions (D03); Maxwell's equations in vacuum and in linear media, the boundary conditions at material interfaces, polarization **P** and magnetization **M**, the **D** and **H** fields, and the Poynting theorem for energy and momentum flux (D11); Lorentz transformations, four-vector notation, and retarded-time kinematics (D16); measurement conventions, SI units, significant figures, and uncertainty propagation (D04). Numerical constants used throughout — c, ε₀, μ₀, e, m_e, the fine-structure constant α, and the classical electron radius — are taken from CODATA 2022 [D12-B41] and the NIST SI Brochure [D12-B43]. Where a prerequisite result is invoked, its domain is named so the reader can trace the dependency; where a derivation is omitted for length, the omission is flagged and a pointer to the authoritative treatment is given.

### 1.3.2 Position in the generation order

D12 is the sixteenth domain in the blueprint's proposed generation order, authored after D11 and D16 so that its field equations and covariance tools are stable. Its outputs feed D13 (circuits consume the transmission-line physics developed here), D15 (quantum optics builds on the classical radiation results), D36 (plasma physics consumes wave-propagation results), D40/D44/D45 (applications and facilities), and D49 (nonlinear and complex EM systems). Within Department III the dependency chain is D11 → D12 → {D13, D14, D15}: electromagnetism supplies the laws, electrodynamics supplies the radiation and wave physics, and the applied domains consume both. This treatise therefore assumes D11 and D16 as completed prerequisites and cites them freely; it does not re-derive their content.

## 1.4 Relationship to neighboring fields

Electrodynamics sits at the center of Department III and touches nearly every other department. Its nearest neighbors:

- **PHYS-D11 (Electromagnetism)** — the parent discipline. D11 owns the *laws* (Maxwell's equations, boundary conditions, constitutive relations, quasistatic phenomena, electromagnetic energy and momentum of static fields). D12 owns the *consequences of time dependence*: radiation, propagation, scattering. The shared toolkit — potentials, gauges, energy-momentum tensors — is treated in D11; radiation-specific developments live here. No result is duplicated.
- **PHYS-D16 (Special Relativity)** — owns Lorentz covariance as a foundational theory. D12 uses covariant four-vector notation for compact radiation formulas (e.g., the relativistically invariant Liénard power) but does not re-derive the transformations.
- **PHYS-D14 (Classical Optics)** — owns ray optics, thin-lens instruments, and optical interference/diffraction in the scalar-wave sense. D12 owns the vector electromagnetic scattering theory and waveguide modes; the boundary is the full vector boundary-value problem vs. the scalar/paraxial optics approximation.
- **PHYS-D15 (Modern & Quantum Optics)** — owns lasers, cavities as quantum devices, nonlinear optics. D12 supplies the classical radiated-field and classical FEL physics that D15 quantizes.
- **PHYS-D21 (Quantum Field Theory)** — owns photons, QED, vacuum fluctuations. D12's classical results are the ℏ→0 skeleton of that theory; wherever a classical result has a quantum counterpart, the boundary is flagged.
- **PHYS-D36 (Plasma Physics)** — owns plasma kinetic theory and MHD. D12 introduces plasma radiation (cyclotron, synchrotron-in-plasma, free-free) phenomenologically only.
- **PHYS-D49 (Nonlinear Dynamics)** — owns chaos and bifurcation theory. Chaotic antennas and nonlinear media are flagged here; their analysis is deferred.
- **PHYS-D41/D42 (Experimental/Computational Physics)** — own generic detector methodology, statistics of experiments, and solver development/verification. D12 documents EM-specific experiments (Part 8) and benchmark cases but defers general methodology.
- **PHYS-D44/D45 (AMO Experimental / Accelerator Physics)** — D44 owns precision AMO experiments that use ultrafast sources as tools; D45 owns accelerator lattices, RF systems, beam diagnostics, and facility engineering. D12 owns only the radiation physics of the sources themselves.
- **PHYS-D40 (Medical Physics)** — owns dosimetry, therapy planning, and imaging protocols. D12 supplies the physics of X-ray production, radiotherapy sources, and radiation fields; clinical application is deferred.

## 1.5 Major branches and subdisciplines

The treatise's internal architecture, following the reconnaissance map, comprises twelve branches: (1) radiation formalism — retarded Green functions, potentials, and the near/far zone structure of fields; (2) moving-charge radiation — the Larmor formula, the Liénard–Wiechert solution, relativistic generalizations, and the classical radiation-reaction problem; (3) multipole radiation — spherical and Cartesian multipole expansions and the angular momentum carried by radiation; (4) antenna theory — elementary radiators, arrays, aperture antennas, impedance, gain, and pattern synthesis; (5) guided waves — transmission lines, waveguide modes, cavities, cutoff, dispersion, and attenuation; (6) scattering and diffraction — boundary-value solutions, Mie theory, Born approximation, radar cross section, and the optical theorem; (7) radiation mechanisms in matter and plasmas — bremsstrahlung, Čerenkov, transition radiation, and plasma emission phenomenology; (8) relativistic radiation sources — synchrotron, undulator/wiggler, coherent bunch radiation, and classical free-electron-laser physics; (9) field energy, momentum, and pressure — including the Abraham–Minkowski controversy; (10) experimental and computational foundations — antenna ranges, anechoic chambers, scattering measurements, source diagnostics, and CEM pointers; (11) applications — communications, radar, sensing, accelerators, light sources, industry, and medicine-adjacent uses; and (12) historical development — from action-at-a-distance theories through Maxwell, Hertz, the electron-theory era, the radio/microwave era, the synchrotron era, and the XFEL/attosecond era.

## 1.6 Contemporary relevance

Electrodynamics is arguably the most consequential classical field theory in technology. Every wireless communication system, radar, microwave circuit, satellite link, magnetic-resonance imager, particle accelerator light source, and X-ray free-electron laser is a direct application of its results. The synchrotron light sources and XFELs that now serve as the primary photon-science instruments worldwide exist because of the classical radiation physics of relativistic electron beams developed in the twentieth century (Level A; src: Emma et al. 2010 [D12-B18]; synchrotron facility documentation [D12-B47]). Global navigation satellite systems time their signals to nanoseconds using precisely the propagation-delay physics that begins with the retarded-time concept; wireless networks carry information on antennas whose gain and pattern are computed by exactly the formalism developed here; and the radio telescopes that perform aperture-synthesis imaging are large-scale realizations of antenna-array theory.

At the same time, electrodynamics remains an active research discipline at its boundaries. Radiation-reaction theory — making the Abraham–Lorentz–Dirac self-force consistent — is still not fully resolved at the classical level (Level D; src: Rohrlich [D12-B37]). Extreme-field radiation approaching the Schwinger limit probes where classical electrodynamics must hand off to QED (Level D). Inverse scattering — reconstructing sources and shapes from measured fields — is an active mathematical-physics frontier (Level C–D). Causal and loss bounds on electromagnetic media, metamaterials, and transformation optics are active areas where classical field theory meets modern materials science (Level B–D; src: RECONNAISSANCE §10). And ultrafast few-cycle and attosecond pulse physics pushes classical pulse-propagation theory against the quantum boundary (Level B–D). These frontiers are documented in Part 12; the present installment establishes only the classical baseline against which they are measured.

## 1.7 Methodological conventions

Three conventions govern this treatise. **(i) Notation and units:** SI units throughout; c = 299 792 458 m/s exact; ε₀, μ₀, e, m_e, and α from CODATA 2022 [D12-B41]. Retarded time is t_r = t − |**r** − **r**′(t_r)|/c; source point **r**′, field point **r**. Time dependence e^{−iωt} is used for monochromatic problems unless otherwise stated. **(ii) Evidence tagging:** every important claim carries an epistemic level (A–E per MASTER_DIRECTIVE §7) and, where a specific source supports it, a source-class citation of the form [D12-Bnn] into plan/BIBLIOGRAPHY.md. Historical claims cite primary or scholarly-secondary sources; numerical values carry uncertainty or a flag when only approximate historical values are available. **(iii) Figures:** figures are specified textually with number, title, labels, and methodology; they are rendered or archived in Part 13. No figure is presented as experimental evidence unless it reproduces published data with a traceable source. These conventions are fixed for the entire installment series so that later parts can be read independently.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(In this installment: §2.1 before Maxwell; §2.2 Maxwell's synthesis, Hertz's verification, and the radio/microwave era. §§2.3–2.5 — electron theory, covariant electrodynamics and synchrotron radiation, exotic mechanisms and modern sources — continue in Installment 2.)*

## 2.1 Before Maxwell: action at a distance and ether models

### 2.1.1 Early electricity and magnetism

The empirical foundations of electrodynamics were laid across two millennia. The electrostatic effect of amber (*ēlektron*) was recorded by Thales of Miletus (c. 600 BCE) and systematized by William Gilbert in *De Magnete* (1600), who distinguished the electric and magnetic "effluvia," established that the Earth itself is a giant magnet, and — in a conceptual move of lasting importance — treated magnetic attraction as a *force between bodies* rather than as action at a distance through an intervening medium. Charles-Augustin de Coulomb's 1785 torsion-balance measurements gave the inverse-square force law between point charges — the first quantitative law of electricity (Level A; src: Whittaker, *A History of the Theories of Aether and Electricity* [D12-B48]). Benjamin Franklin's single-fluid theory of charge (mid-18th century) supplied the sign convention and the conservation intuition that the later field theory would formalize; Alessandro Volta's pile (1800) made sustained currents available for experiment.

The decisive qualitative discovery came on 21 April 1820, when Hans Christian Ørsted observed that an electric current deflects a nearby magnetic needle — the first evidence of a connection between electricity and magnetism. André-Marie Ampère immediately supplied the quantitative theory: parallel currents attract, antiparallel repel, with a force law that Biot and Savart independently formulated as a line-current integral (1820). Ampère's *Théorie mathématique des phénomènes électrodynamiques* (1826) systematized current interactions and explicitly posed the question of whether magnetic phenomena could be reduced to electric ones — the question Maxwell would answer. Carl Friedrich Gauss (who withheld most of his electromagnetic work, including the scalar and vector potentials that bear his name) and Wilhelm Weber completed the mathematical apparatus: Weber's electrodynamic force law between moving charges contained, in embryo, both the Coulomb force and velocity-dependent induction terms.

Michael Faraday's contribution (1831–1852) was deeper and stranger: his discovery of electromagnetic induction (1831), his invention of the field concept through lines of force, and his demonstration that a changing magnetic field induces an electric field — and, crucially, that the two are aspects of one interaction. Faraday's experimental proof that magnetism could produce electricity and electricity could produce magnetism established the dynamical unity that Maxwell would formalize. His method — intensive experimental investigation combined with a refusal to accept action-at-a-distance — was as influential as his results. Faraday's lines of force were, in his own careful usage, a *representational* device; Maxwell would later take the step Faraday resisted and treat the field as a physical entity with energy and momentum of its own. James Clerk Maxwell, reviewing the state of the field in 1855, counted five known electromagnetic phenomena — production of magnetic fields by currents, electromagnetic induction, action on moving conductors, currents produced in open circuits, and static induction — and recognized that the missing sixth was the generation of magnetic fields by changing electric fields, i.e., the displacement current [D12-B49; Level B].

Two rival theoretical programs competed at mid-century:

- **Action at a distance** (Weber, Neumann, Clausius): forces between charges and current elements transmitted instantaneously or with a finite delay, expressed as potentials obeying wave-like or instantaneous equations. Weber's electrodynamics (1846–1857) could account for Ampère's force law and even predicted (incorrectly, in detail) certain induction effects; Neumann formulated electrodynamic potentials in Lagrangian form in 1845, obtaining an expression for the vector potential of current elements that anticipated the retarded-potential structure by half a century. This tradition was mathematically powerful and, in hindsight, contained seeds of the correct retarded-potential structure — but it lacked a field as an independent dynamical entity, and its instantaneous-action assumption was inconsistent with the finite propagation speed that optics had already established for light.
- **Mechanical ether models** (Kelvin, MacCullagh, and numerous vortex hypotheses): the luminiferous ether carried transverse mechanical waves that were identified with light; electromagnetic phenomena were stresses and displacements in an elastic-solid or fluid ether. William Thomson (Lord Kelvin) proposed vortex-atom models in which atoms were knotted vortices in the ether; George Green and James MacCullagh developed elastic-solid ether models capable of supporting transverse waves; Rankine and others proposed fluid-ether analogies. These models supplied intuition and a mechanical vocabulary but generated an enormous space of underdetermined mechanical hypotheses — Maxwell himself began within this tradition, seeking a mechanical model that would yield the observed electromagnetic relations (see §2.1.2). The ether models' ultimate failure — their inability to produce a consistent mechanical medium supporting the required wave speeds without introducing arbitrary parameters — was one of the forces that pushed field theory toward the more abstract dynamical formulation of 1865.

### 2.1.2 Maxwell's synthesis

James Clerk Maxwell (1831–1879) resolved the impasse in three papers that transformed electricity, magnetism, optics, and mechanics into a single field theory [D12-B01; Level A].

**"On Physical Lines of Force" (1861–1862).** Maxwell modeled the ether as a mechanical medium of molecular vortices (representing magnetic fields) embedded in idle wheels that transmitted rotation between adjacent vortices; electric currents corresponded to the motion of these idle particles. In this vortex model Maxwell *derived* the relation between the magnetic permeability μ and dielectric permittivity ε of the ether and obtained a wave equation whose propagation speed was 1/√(με). Using the then-best measured values of the electromagnetic constants — Weber's and Kohlrausch's ratio of electromagnetic to electrostatic units, essentially what we now call 1/c — he computed a speed "nearly equal to the velocity of light" — the first quantitative hint that light is an electromagnetic wave [D12-B49, B51; Level B — the exact intermediate numerical values vary between accounts and are not reproduced here without a primary transcription]. The vortex model itself was later abandoned, but the wave equation it produced survived.

**"A Dynamical Theory of the Electromagnetic Field" (1865).** Here Maxwell abandoned explicit mechanical modeling in favor of a Lagrangian/dynamical formulation of the field itself — what modern readers recognize as an early Hamiltonian/action-principle treatment of fields. He introduced the **displacement current** ∂**D**/∂t into Ampère's law — the term Maxwell himself later identified as his most important contribution — and wrote the field equations in a form that, in modern notation, are precisely Maxwell's equations [D12-B01; Level A]:

∇·**D** = ρ,   ∇·**B** = 0,
∇×**E** = −∂**B**/∂t,   ∇×**H** = **J** + ∂**D**/∂t.

From these he derived a wave equation for the fields and computed the propagation speed

v = 1/√(ε₀μ₀)  [SI units],

which in vacuum equals the measured speed of light. **Worked example (unit check and numerical evaluation).** In SI, [ε₀] = F·m⁻¹ = C²·N⁻¹·m⁻² and [μ₀] = N·A⁻²; hence [ε₀μ₀] = C²·N⁻¹·m⁻² · N·A⁻² = (C/A)²·m⁻² = s²·m⁻², so 1/√(ε₀μ₀) has units m·s⁻¹ as required. Using CODATA 2022 values ε₀ = 8.8541878128×10⁻¹² F/m and c = 299 792 458 m/s exact, the consistent vacuum permeability is μ₀ = 1/(ε₀c²) = 1.25663706212×10⁻⁶ N/A²; substitution gives 1/√(μ₀ε₀) = 1/√(1.25663706212×10⁻⁶ × 8.8541878128×10⁻¹²) = 1/√(1.112650056×10⁻¹⁷ s²/m²) = 2.99792458×10⁸ m/s — exactly c (Level A; src: CODATA 2022 [D12-B41]; NIST SI Brochure 9th ed. [D12-B43]). Maxwell's 1865 statement was weaker but sufficient: the ratio of the electromagnetic wave speed to the measured speed of light was of order unity, differing by less than the then-available measurement precision — the celebrated near-equality that identified light as electromagnetic radiation [D12-B49; Level B].

It is worth pausing on the physical content of the displacement current, because it is the conceptual pivot of the entire theory. Ampère's original law related the curl of **H** to the conduction current **J** alone; it was incomplete for time-dependent situations because it violated charge conservation — taking the divergence gives ∇·(∇×**H**) = 0 but ∇·**J** ≠ 0 when charge accumulates. Maxwell's fix was to recognize that a time-varying electric displacement **D** constitutes an effective current ∂**D**/∂t, restoring ∇·**J** + ∂ρ/∂t = 0 (the continuity equation) and, more profoundly, coupling the electric and magnetic field equations into a single symmetric dynamical system. The displacement current is what allows a changing electric field to generate a magnetic field — and hence what allows an oscillating charge to radiate rather than merely produce a static near field. Every radiation phenomenon in this treatise traces back to this term.

Maxwell also derived, in the same paper, the correct transverse polarization structure of electromagnetic waves and showed that radiation pressure exists — the field carries momentum. He further showed that the electromagnetic field has an energy density and a stress tensor, completing the dynamical account: the field is not merely a mathematical bookkeeping device but a physical entity that stores energy, carries momentum, and does work on charges. The 1865 paper is thus the founding document of this treatise: it supplied both the field equations and the prediction that time-varying sources radiate.

***A Treatise on Electricity and Magnetism* (1873).** The Treatise consolidated the theory into a systematic exposition — potentials, gauge ideas (in modern reading), boundary conditions, energy density, and stress tensor — and became the working reference for the generation of physicists (including Hertz and Lorentz) who would verify and extend it [D12-B20, B48; Level A]. The Treatise's careful distinction between the electromagnetic field quantities and their mechanical interpretation — and its retention of ether language even as the field concept matured — reflects Maxwell's own position: he used the ether as a heuristic but treated the field equations as the fundamental content. Maxwell died in 1879, before the experimental verification was complete, and before the electron theory of Lorentz would transform the conceptual basis of the theory.

**Figure 2.1 (conceptual).** A timeline diagram of electromagnetic theory, 1600–1937: Gilbert's *De Magnete* (1600); Coulomb's law (1785); Ørsted (1820); Ampère (1820–26); Faraday induction (1831) and lines of force (1846–52); Weber–Neumann potentials (1846–68); Maxwell's two papers and Treatise (1861–73); Hertz's wave experiments (1886–88); Lorentz electron theory (1892–1909); Larmor (1897), Liénard (1898), Wiechert (1900); Čerenkov–Frank–Tamm (1934–37). Each node labeled with the phenomenon contributed; arrows mark intellectual dependence. (Textual description; figure to be rendered in Part 13 archive.)

## 2.2 Experimental verification and the wave era

### 2.2.1 Hertz's experiments

Heinrich Hertz (1857–1894), a student of Helmholtz at Berlin and then professor at Karlsruhe, set out in 1886–1888 to test Maxwell's theory — specifically, to demonstrate that electromagnetic disturbances propagate with finite velocity as predicted [D12-B02; Level A]. His early work with Helmholtz on electromagnetic induction had given him the experimental skill; his later work at Karlsruhe supplied the apparatus. The apparatus was simple and decisive:

- **Transmitter:** a Ruhmkorff induction coil drove sparks across a small gap in a dipole-like circuit — Hertz's "oscillator." The spark gap momentarily completed the circuit, allowing charge to slosh back and forth at the circuit's natural frequency; the spark itself provided the impulsive broadband excitation. The resonant wavelength was set by the geometry of the rods, of order meters. Hertz could tune the frequency by changing the rod lengths and the gap size.
- **Detector:** a second spark gap, sometimes with a parabolic or cylindrical metallic reflector to concentrate the field, was moved through space to map the disturbance. Hertz also used a "resonator" — a loop of wire with a micrometer gap — as a tuned detector, and later a rectangular frame resonator that could be rotated to measure polarization.

Over 1886–1888 Hertz established, in a sequence of experiments published in 1888 and collected in *Untersuchungen über die Ausbreitung der elektrischen Kraft* (1890; English translation 1893) [D12-B02, B03; Level A]:

1. **Propagation with finite velocity.** By detecting phase differences between separated points and measuring standing-wave node spacing (λ/2), and by comparing propagation times over known distances, Hertz found wave speeds "very nearly" that of light — his measurements were consistent with c within his experimental precision (a few percent; see *Electric Waves*, 1893, for the detailed velocity measurements) [D12-B03; Level B — precise per-measurement values require transcription from the 1893 translation].
2. **Standing waves and interference.** Reflecting waves from zinc sheets produced stationary interference patterns; Hertz mapped nodes and antinodes along the propagation direction and verified the wave structure quantitatively, measuring wavelengths directly from node spacing.
3. **Reflection, refraction, and polarization.** Hertz demonstrated reflection from conducting and dielectric bodies (including large asphalt prisms for refraction), diffraction around obstacles, and polarization by wire grids — a complete optical analogy confirming that the radiation was transverse. The wire-grid polarizer was essentially a frequency-selective surface: parallel wires reflect the polarization component with electric field along the wires and transmit the orthogonal component.
4. **The spark as emitter and the field as detector.** Hertz showed the detector spark was itself a source — fields induce currents that re-radiate — an early demonstration of reciprocity in radiation that underlies modern antenna theory.

Hertz's papers also contain the first quantitative radiation measurements of an elementary source: he measured the angular distribution around his oscillator and found the characteristic figure-of-eight pattern of an oscillating electric dipole — maximum radiation broadside to the dipole axis, null along it — a result that Part 5 will derive as the canonical radiation pattern [D12-B20; Level A]. He further showed that the radiation could be focused by parabolic reflectors and that it exhibited the same polarization properties as light.

**Figure 2.2 (Hertz's apparatus, described).** A schematic of the Karlsruhe experiment: (left) the transmitter — a Ruhmkorff induction coil connected to a dipole oscillator of two straight rods with a spark gap at the center, driven to resonance; (center) the propagation region of several meters in the lecture hall; (right) the detector — a second spark-gap resonator (or loop) mounted on an insulating stand, movable along the propagation axis, with a micrometer screw controlling the gap. Standing-wave nodes are indicated along the axis at spacing λ/2; a reflecting zinc sheet at the far end produces the standing pattern. Labels: coil, oscillator rods, spark gap, resonator, zinc reflector, node positions. (Textual description; figure to be rendered in Part 13 archive. Methodology: schematic reconstruction from Hertz's published descriptions in *Untersuchungen* 1890 and *Electric Waves* 1893 [D12-B02, B03].)

Hertz's papers also contain the first quantitative radiation measurements of an elementary source: he measured the angular distribution around his oscillator and found the characteristic figure-of-eight pattern of an oscillating electric dipole — a result that Part 5 will derive as the canonical radiation pattern [D12-B20; Level A].

**Unit check (representative).** Hertz's oscillators operated at frequencies of order tens of MHz with wavelengths of order meters (his published wavelength determinations range over roughly 0.4–20 m depending on the oscillator; e.g., λ ≈ 4.8 m for one configuration is commonly quoted in secondary literature — treat exact per-configuration values as Level C pending primary transcription from *Electric Waves*). For a representative case, f = 60 MHz gives λ = c/f = (2.998×10⁸ m/s)/(6.0×10⁷ s⁻¹) ≈ 5.0 m, consistent with his meter-scale apparatus [D12-B03; Level C]. The corresponding angular frequency is ω = 2πf ≈ 3.8×10⁸ rad/s, and the radiation-zone field of an elementary dipole at distance r would fall as 1/r — the scaling that made meter-scale detection feasible with spark-gap sensitivity [D12-B20; Level A].

The scientific consequence was immediate and decisive: Maxwell's equations were no longer a speculative field theory but a confirmed description of a new class of physical phenomena — electromagnetic waves — and Hertz had effectively discovered radio waves, though he did not pursue the application [D12-B49; Level A]. Hertz's own assessment was cautious: he emphasized that his apparatus produced damped oscillations rather than sustained sinusoidal waves, that his velocity measurements had limited precision, and that the full theoretical apparatus (retarded potentials, radiation reaction, antenna theory) remained to be developed — all correct reservations that the next generation would address. Hertz died in 1894 at age 36, and the practical exploitation of his discovery proceeded without him.

Hertz's results were not accepted uncritically. Within two years, **Édouard Sarasin and Lucien de la Rive** in Geneva (1890) independently reproduced electromagnetic-wave propagation using a different apparatus — a large resonant circuit and a telephone-based detector — and confirmed the wave nature and approximately light-like velocity [D12-B48; Level A]. **George Francis FitzGerald** and others extended the measurements and developed the first quantitative wave-propagation analyses. The convergence of independent experiments within five years of Hertz's publications established electromagnetic radiation as an experimental fact, not a single group's claim — a model of how field theories should be verified.

The transition from Hertz's laboratory to the radio era was mediated by two technical developments that deserve note. First, the **coherer** — a tube of metal filings whose resistance dropped when exposed to a radio-frequency spark — provided a crude but workable detector for the first two decades of wireless telegraphy, until replaced by Fleming's vacuum-tube diode (1904) and the triode (De Forest, 1906–07). Second, the **tuned circuit** — the LC resonator — allowed selectivity: by adjusting inductance and capacitance, a receiver could respond preferentially to one frequency, an early form of frequency-division multiplexing. Both devices were direct applications of circuit electrodynamics (now D13) built on the field theory Hertz had verified; the radiation physics itself — how the antenna radiates, how the wave propagates, how the receiver responds — remained classical electrodynamics throughout.

### 2.2.2 Radio and the microwave era

The transition from laboratory verification to technology was rapid. In 1894–95, working independently within months, **Alexander Popov** (St. Petersburg) and **Guglielmo Marconi** (Bologna/London) demonstrated wireless signaling over increasing distances — Popov's 1895 lightning-rod antenna detecting atmospheric discharges and a coherer-based receiver, Marconi's 1895–96 transatlantic ambitions culminating in the 1901 Poldhu–Newfoundland signal [D12-B48; Level A]. Oliver Lodge's 1894 resonant-circuit demonstrations and Nikola Tesla's high-frequency alternator and magnifying-transmitter work provided the theoretical and experimental scaffolding. These systems were direct applications of Hertz's physics: resonant LC circuits for tuning (the circuit's natural frequency f = 1/(2π√(LC)) selecting the operating frequency), antennas as dipole radiators, and detectors (coherers, later vacuum tubes) as field-to-current transducers. The early spark transmitters were broadband and inefficient by modern standards, but they established that information could be carried by electromagnetic waves at the speed of light — a capability that would reshape civilization within a generation.

The theoretical maturation of antenna physics proceeded in parallel. Heaviside's operational calculus and vector reformulation (1890s–1900s) supplied the mathematical tools; the first quantitative antenna theory — radiation resistance, pattern analysis, mutual coupling — emerged in the 1920s–30s through the work of Beverage, Terman, and others at Bell Labs and MIT, culminating in the Radiation Laboratory series at MIT during World War II [D12-B33, B34; Level A]. The Hansen–Woodyard end-fire condition (1938) — that maximum directivity from a linear array requires progressive phase shift exceeding π radians per element — is a classical result whose proof and applications occupy Part 5.

Two further transformations completed the classical era of electrodynamics before quantum theory displaced it as the frontier:

- **The guided-wave revolution.** The recognition that high-frequency energy travels better in hollow metal pipes than in open wire led to waveguide theory — Rayleigh's 1897 analysis of acoustic wave propagation in tubes provided the mathematical template, applied to electromagnetic waves by Schelkunoff and others in the 1930s — and to the transmission-line theory of Heaviside, which treats cables as distributed inductance and capacitance per unit length. Radar, developed independently in many countries in the 1930s–40s (Watson-Watt's chain-home system in Britain; U.S. SCR-270 and successors), made waveguides, klystrrons (the first practical microwave amplifier, invented by Hansen and the Varian brothers at Stanford in 1937–39), and magnetrons (the high-power oscillator developed by Randall and Boot at Birmingham in 1940) standard components and drove microwave engineering into maturity. The radar equation itself — received power S ∝ Pt Gt Ar σ / (4π)³R⁴ — is a direct consequence of the radiation-zone formalism of Part 5, combining the inverse-square spreading of the radiation field with the antenna gain and the target's radar cross section [D12-B31, B33; Level A].
- **The relativistic-electron era, foreshadowed.** The same period saw the first cyclotrons (Lawrence, 1930) and betatrons, producing electron beams whose synchrotron radiation — predicted classically by Schwinger in 1949 — would become the premier light source of the late twentieth century (§2.4.2, next installment). The observation of synchrotron radiation in accelerators in the 1940s provided the first direct experimental confirmation that relativistic circular motion radiates far more intensely than the nonrelativistic Larmor formula predicts — a result that motivated the full relativistic theory. By the 1950s storage rings were producing synchrotron light as a parasitic byproduct; by the 1980s dedicated synchrotron light sources were a major user facility class; and by 2010 the LCLS free-electron laser at SLAC produced the first ångström-wavelength FEL lasing, extending classical radiation physics into the X-ray regime [D12-B18; Level A].

By 1940 classical electrodynamics had achieved its modern form: Maxwell's equations as the field laws, the Liénard–Wiechert solution for moving charges, antenna and waveguide engineering, and the first relativistic radiation sources. The intervening decades had also produced the electron theory of Lorentz — in which the ether was populated by charged particles whose motion generated the fields — and the first attempts to understand radiation reaction, both of which Installment 2 takes up in §2.3. What remained was to complete the electron theory of radiation reaction, extend the formalism covariantly, and confront the quantum boundary — the subjects of Installment 2.

---

*Installment 1 ends at §2.2.2. Installment 2 continues Part 2 (§2.3 electron theory and retarded potentials; §2.4 covariance and synchrotron radiation; §2.5 Čerenkov/transition/bremsstrahlung and modern XFEL sources) and begins Part 3 (Fundamental Concepts and Terminology, §§3.1–3.4).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        12 — Electrodynamics
CURRENT DOCUMENT ID:   PHYS-D12
CURRENT PART:          2 (through §2.2.2); Part 1 complete
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2)
COMPLETED SECTIONS:    Reconnaissance; TOC/allocation; bibliography (54 entries);
                       Part 1 (§§1.1–1.6 complete); Part 2 §§2.1.1–2.2.2
                       (action-at-a-distance/ether; Maxwell 1861–73; Hertz 1886–88;
                       radio/microwave era)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.3–2.5 (Lorentz/Larmor/Liénard–Wiechert,
                       Abraham/Minkowski, Minkowski covariance, Schwinger synchrotron,
                       Čerenkov/Frank–Tamm, Ginzburg–Frank transition, Koch–Motz,
                       synchrotron era → XFEL/attosecond, computational/metrological era,
                       historical controversies); Parts 3–15 per TOC
APPROXIMATE WORD COUNT: 6,918 this installment (wc -w; cumulative 6,918 of 75,000, ~9%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys [D12-B01]–[D12-B54];
                       primary anchors used: Maxwell 1865 [B01], Hertz 1888/1890 [B02–B03],
                       CODATA 2022 [B41], NIST SI 9th ed. [B43];
                       historical: Whittaker [B48], Darrigol [B49], Siegel [B51],
                       Buchwald [B50], Harman [B52], Nahin [B53]
EQUATIONS DOCUMENTED:  Maxwell field equations (D11-owned, stated); v = 1/√(ε₀μ₀);
                       worked unit check with CODATA values; λ = c/f representative check;
                       radar-equation structure previewed verbally (no derivation yet)
IMPORTANT CONCEPTS ESTABLISHED: finite propagation speed/causality; displacement current;
                       action at a distance vs field theory; ether models; transverse waves;
                       dipole radiation pattern; retarded-time concept (previewed);
                       reciprocity of radiation; waveguide/transmission-line lineage
CROSS-REFERENCES CREATED: D11 (field laws, constitutive theory), D13 (circuits),
                       D14 (optics boundary), D15 (laser handoff), D16 (covariance),
                       D21 (QED boundary), D36 (plasma), D45 (accelerator engineering),
                       D49 (nonlinear/chaos)
UNRESOLVED RESEARCH QUESTIONS: none blocking; Hertz per-measurement numerical values
                       flagged Level C pending transcription from 1893 English edition
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D12-Inst-02.md — complete Part 2
                       (§2.3 electron theory: Lorentz, Larmor 1897, Liénard 1898,
                       Wiechert 1900, Heaviside, Abraham 1903, Minkowski 1908;
                       §2.4 covariance + Schwinger 1949 synchrotron + storage rings/undulators;
                       §2.5 Čerenkov/Frank–Tamm 1937, Ginzburg–Frank transition,
                       Koch–Motz 1959, synchrotron-light era → LCLS 2010, CEM/metrology era,
                       ether/Michelson–Morley, Abraham–Minkowski, priority disputes)
                       then Part 3 §§3.1–3.4 (source concepts, retarded time, potentials,
                       radiation-zone fields per TOC).
```
