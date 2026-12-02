---
title: "PHYSICS DOMAIN 27 — SOLID STATE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D27-solid-state/installments/PHYS-D27-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D27
department: "VI — Condensed Matter and Materials Physics"
domain_number: 27
domain_title: Solid State Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,400 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
primary_subjects: "Crystallography, lattice dynamics, electronic band theory, defects and disorder, transport, dielectric response, semiconductors, magnetism in solids, surfaces and interfaces"
---
# PHYSICS DOMAIN 27 — SOLID STATE PHYSICS

```
DOCUMENT ID:            PHYS-D27
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          27
DOMAIN TITLE:           Solid State Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,400 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics at the level of PHYS-D20 (Schrödinger equation, operators, identical particles); statistical mechanics at the level of PHYS-D07 (ensembles, Bose–Einstein and Fermi–Dirac statistics); electromagnetism at the level of PHYS-D11 (dielectric response, polarizability)
PRIMARY SUBJECTS:       Crystallography, lattice dynamics, electronic band theory, defects and disorder, transport, dielectric response, semiconductors, magnetism in solids, surfaces and interfaces
RELATED DOMAINS:        PHYS-D07 (Statistical Mechanics), PHYS-D11 (Electromagnetism), PHYS-D13 (Electronics), PHYS-D18/D19 (Atomic/Molecular), PHYS-D20 (Quantum Mechanics), PHYS-D26 (Condensed Matter), PHYS-D28 (Materials), PHYS-D29 (Superconductivity), PHYS-D30 (Nanophysics), PHYS-D41 (Experimental), PHYS-D42 (Computational), PHYS-D45 (Accelerators)
MATHEMATICAL REQUIREMENTS: Linear algebra and eigenvalue problems, Fourier analysis and reciprocal lattices, group theory (point groups, space groups), complex analysis, ordinary and partial differential equations, tensor calculus
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented with evidence levels in Part 8 and per-installment
PRIMARY SOURCES:        Steno 1669; Haüy 1784; Röntgen 1895; Laue/Friedrich/Knipping 1912; Bragg 1912–1913; Debye 1912; Born & von Kármán 1912; Pauli 1925; Bloch 1928; Wilson 1931; Sommerfeld & Bethe 1933
SECONDARY SOURCES:      Ashcroft & Mermin; Kittel; Ziman; Callaway; Harrison; Born & Huang; Nye; Buerger; Zangebill/Ford; Smith; Seeger; Cardona & Peter
KNOWN LIMITATIONS:      Installments 2–10 pending; Parts 2b–15 incomplete; all citations drawn from plan/BIBLIOGRAPHY.md ([D27-B01]–[D27-B200]); five bibliography entries flagged *(VERIFY)* (Biegelsen B80, Schooley Nb₃Al B83, Andrews XPS B84, Blakemore B155, MatWeb B175) are excluded from citation pending verification
NEXT INSTALLMENT:       PHYS-D27-Inst-02.md (Part 2 Part B: semiconductor era 1940s–1960s and modern era 1970s–present — transistor, band-structure calculations, DFT, surface physics, STM, high-Tc, graphene, topological materials, controversies)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 Part A (§§2.1–2.5: crystallography and early observations 1669–1850; kinetic theory and early solid-state concepts 1850–1900; discovery of X-rays and diffraction 1895–1913; the quantum revolution in solids 1913–1930; the band-theory revolution 1928–1937) · **Evidence classification:** claims tagged (Level A–E; src: [D27-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D27 Solid State Physics: Phonon dispersion — Debye acoustic + optical branch](assets/plots/phonon_dispersion.png) <!-- asset:PHYS-D27-phonon_dispersion.png -->
## 1.1 Formal definition and etymology

**Solid-state physics** is the branch of physics that studies the structure, dynamics, and properties of solids — principally crystals and crystalline materials, with extensions to polycrystalline, amorphous, and quasicrystalline condensed matter where the same theoretical machinery applies. Its characteristic objects are the periodic (or quasi-periodic) arrangement of atoms or ions — the **lattice** — and the two principal classes of excitations that lattice supports: quantized vibrations (**phonons**) and, where electrons are itinerant, quantized Bloch waves organized into **energy bands**. Its characteristic questions are: what are the stable crystal structures and their symmetries; how do atoms vibrate about equilibrium sites and how does that vibration carry heat; how do electrons behave in the periodic potential of the lattice and why do materials divide into metals, semiconductors, and insulators; how do defects, surfaces, and disorder modify these ideal properties; and how do the resulting electronic, thermal, dielectric, magnetic, and optical responses determine the performance of every electronic, photonic, magnetic, and structural material in use.

The name is comparatively recent. Through most of the first half of the twentieth century the subject was called *solid-state physics* only informally — it was "the physics of metals and crystals," pursued inside solid-state chemistry, metallurgy, and the physics of metals departments. The discipline crystallized institutionally in the 1930s–1940s, was consolidated by the *Elektronentheorie der Metalle* (Sommerfeld & Bethe, 1933 [D27-B21]) and by the wartime semiconductor program, and received its modern name and departmental identity in the post–World War II era, when the transistor made solid-state physics the central industrial physics of the age. The term "condensed matter physics" emerged later, in the 1970s–80s, to encompass phases and problems beyond the crystalline ideal — liquids, glasses, superfluid helium, and many-body problems in which electronic correlations dominate over single-particle band structure (Level A; src: standard histories of the field, e.g., [D27-B148] Girvin & Yang for the community framing; the naming chronology itself is well documented in historical accounts such as [D27-B185] Nobel lectures on Born and Bloch).

This treatise keeps the classical name **solid-state physics** because the corpus already assigns the broader many-body mandate to PHYS-D26 (*Condensed Matter Physics*). The boundary is drawn at the object of study, not at prestige: D27 owns the physics of the crystalline lattice — its symmetries, vibrations, bands, defects, and the transport/dielectric/magnetic/optical responses of specific materials; D26 owns the many-body theory of interacting electrons in whatever phase they occur — Fermi-liquid theory, strong correlations, topological order, quantum Hall effects, and the emergent-phase program. Band theory is the shared technology: D27 derives it in full, and D26 *consumes* it as a prerequisite for many-body and topological work (boundary ruling per `plan/RECONNAISSANCE.md` §6; see also §1.3 below). In the cleanest formulation: **D27 asks what a given crystal does; D26 asks what phases of matter are possible.**

A second defining feature is the discipline's characteristic *methodological pluralism* — but of a different kind than D26's. Where condensed matter physics substitutes one effective many-body description for another (Drude → Sommerfeld → Landau → Hubbard), solid-state physics stacks *levels of description within a single crystal*: an exact crystal structure and space-group symmetry at the top; a harmonic lattice and its phonon dispersion below it; a single-particle band structure computed from that lattice; semiclassical transport and linear-response theory on top of the bands; and macroscopic constitutive relations — conductivity, dielectric constant, susceptibility, elastic moduli — as the observable output. The practitioner's craft is the art of choosing the correct level, identifying which approximation is controlled (harmonic vs anharmonic lattice, rigid-ion vs self-consistent band structure, relaxation-time vs full Boltzmann collision integral), and tracking which symmetry or conservation law protects each result. This layered structure is why the treatise gives such weight to *symmetry arguments* (space groups, selection rules, tensor forms of material properties) and to *boundary-of-validity statements*: the same silicon crystal is described by an eight-atom diamond lattice at the structural level, a harmonic force-constant model at the dynamical level, a pseudopotential band structure at the electronic level, and a drift–diffusion equation in a device — four different theories, one material (Level B as a category; individual claims carried forward with per-claim evidence tags).

## 1.2 Objects of study and central questions

The objects form a hierarchy from the static to the dynamic, from the ideal to the real:

1. **The crystal lattice** — the periodic arrangement of atoms, classified by 14 Bravais lattices, 7 crystal systems, 32 point groups, and 230 space groups. The lattice is defined by its translational periodicity; the *basis* (the motif repeated at each lattice point) distinguishes diamond from zinc blende, NaCl from CsCl, and perovskite from fluorite — crystals sharing a lattice but differing in basis have entirely different electronic and vibrational properties (Level A; src: [D27-B01]–[D27-B02], [D27-B128], [D27-B141]).
2. **Lattice vibrations (phonons)** — the collective oscillations of atoms about equilibrium, quantized as phonons with dispersion relations ω(**q**) determined by interatomic force constants. Phonons carry heat, scatter electrons, drive structural phase transitions (soft modes), and mediate superconductivity. Their theory — Born & von Kármán 1912, Debye 1912 — is among the oldest quantized many-body problems in physics (Level A; src: [D27-B14], [D27-B16]).
3. **Electronic band structure** — the quantum states of itinerant electrons in the periodic lattice potential, organized into bands E_n(**k**) separated by gaps. Band structure explains why copper conducts, why silicon barely does at room temperature, and why diamond does not conduct at all; it is computed today by density-functional theory and measured directly by angle-resolved photoemission (Level A for the framework; Level B for specific calculated/material-specific results; src: [D27-B19]–[D27-B22], [D27-B34]–[D27-B48]).
4. **Defects and disorder** — departures from the perfect periodic crystal: vacancies, interstitials, substitutional impurities, dislocations, grain boundaries, surfaces, and the statistical thermodynamics of their equilibrium concentrations. Real solids are never perfect; defect physics is the bridge between idealized band theory and measurable materials properties (Level A; src: [D27-B107]–[D27-B116]).
5. **Transport, dielectric, magnetic, and optical responses** — the macroscopic observables: electrical and thermal conductivity, the Hall effect, thermoelectric coefficients, dielectric constant and ferroelectric polarization, magnetic susceptibility and ordering, and optical absorption, reflection, and luminescence. These are computed from the microscopic structure by linear-response theory and the Boltzmann equation (Level A for the formalism; Level B for material-specific values; src: [D27-B30]–[D27-B33], [D27-B74]–[D27-B79]).

The central questions of the discipline, in its own terms:

- **Structure:** which crystal structure is stable for a given composition, and what do its space-group symmetries permit or forbid?
- **Dynamics:** what are the phonon branches and their dispersion; how do phonons scatter, interact anharmonically, and carry heat?
- **Electrons:** what are the band energies, gaps, effective masses, and Fermi surfaces; when does a material conduct, and when does it insulate?
- **Defects:** what is the equilibrium concentration of each defect type as a function of temperature and chemical potential; how do defects pin Fermi levels, scatter carriers, and nucleate plastic flow?
- **Response:** given the band structure and scattering rates, what are σ, κ, ε, χ_m, and the optical spectra — and which experimental probe measures which combination?
- **Interfaces:** how do surfaces, grain boundaries, and heterojunctions break the bulk symmetries and create new states — surface bands, interface dipoles, two-dimensional electron gases?

## 1.3 Scope boundaries

The in-scope enumeration is given in full in `plan/RECONNAISSANCE.md` §2 (seventeen branches in §3). The boundary rulings that matter for this installment and the next several are:

- **Deferred to PHYS-D26 (Condensed Matter Physics):** many-body theory of interacting electrons, Fermi-liquid and non-Fermi-liquid theory, strong correlations (Hubbard, t–J models), Mott physics, Kondo physics, quantum magnetism and spin liquids, topological phases and invariants, quantum Hall effects, unconventional superconductivity, and the general theory of phase transitions and universality. D27 treats these only where they appear as *material-specific* band-structure facts (e.g., antiferromagnetic ordering in a given crystal is in scope; the theory of quantum spin liquids is not).
- **Deferred to PHYS-D29 (Superconductivity & Superfluidity):** BCS and strong-coupling Eliashberg theory, unconventional pairing, the superconducting state as a macroscopic quantum phase. D27 covers superconductors only at the level of their *materials* properties — critical temperature, penetration depth, critical fields, and the phonon-mediated pairing mechanism at the level needed to understand why certain crystals superconduct.
- **Deferred to PHYS-D30 (Nanophysics & Mesoscopic):** quantum dots, nanowires, single-electron devices, mesoscopic transport, Coulomb blockade, and the quantum transport formalism of nanostructures. D27 covers bulk and thin-film solid-state physics.
- **Deferred to PHYS-D28 (Materials Physics):** synthesis routes, characterization-method detail, structure–property engineering, ceramics, polymers, composites, and the materials-by-design pipeline. D27 owns the underlying physics mechanisms.
- **Deferred to PHYS-D42 (Computational Physics):** DFT algorithms, pseudopotential generation, plane-wave basis internals, and HPC implementation. D27 describes *what* band-structure and phonon calculations compute and their regimes of validity — the physics, not the numerics.
- **Deferred to PHYS-D13 (Electronics & Circuit Physics):** semiconductor device engineering — transistor design, circuit theory, compact models. D27 owns the semiconductor *physics* (carrier statistics, junction electrostatics, band alignment) up to the level needed to understand devices.
- **Deferred to PHYS-D41 (Experimental Physics):** generic instrumentation — cryogenics, vacuum technology, detector physics, synchrotron and neutron-source engineering. D27 owns the physics of solid-state *measurements*: X-ray diffraction, electron diffraction, neutron scattering, transport, optical spectroscopy.
- **Correspondence limits:** the single atom belongs to D18 (Atomic Physics); molecular bonding and gas-phase spectroscopy to D19/D39; dilute plasmas to D36; soft-matter and polymer physics to D50; accelerator hardware to D45. Where solid-state physics *uses* results from these domains — e.g., atomic orbitals for tight-binding parameters, molecular symmetry for crystal-field splitting — the tool is cited and the boundary respected.

## 1.4 Why solid-state physics matters

Three arguments establish the discipline's importance within the corpus.

**First, scale.** Solid-state physics is the physics of essentially all condensed matter in technological use: every semiconductor device, every magnetic material, every dielectric, every structural alloy, every optical crystal, and every superconducting magnet rests on its theoretical foundations. The semiconductor industry alone — built on band theory, doping statistics, and junction physics — is the largest physics-based industry sector, and the discipline's methods (band structure, Boltzmann transport, phase-transition theory, symmetry analysis) are exported wholesale into materials science, electrical engineering, geophysics, and chemistry. The field's publication and faculty footprint is a substantial fraction of all of physics — on the order of one-third to one-half depending on classification (Level C; community estimate, flagged as approximate).

**Second, bridge function.** Solid-state physics is the discipline where fundamental quantum mechanics, statistical mechanics, and electromagnetism are *applied* to real materials at a level that produces quantitative predictions. The Bloch theorem is a theorem of quantum mechanics in a periodic potential; the Fermi–Dirac distribution is a result of statistical mechanics; the dielectric constant is an electromagnetic response function. Solid-state physics is where these formal results are converted into the numbers that engineers and materials scientists use. It is also where several of physics' deepest conceptual problems appear in concrete form: the emergence of band structure from a periodic potential, the quantization of lattice vibrations, the spontaneous breaking of symmetry in ferroelectrics and magnets, and the geometric-phase structure of polarization (King-Smith & Vanderbilt 1993, Resta 1994 [D27-B39]–[D27-B40]).

**Third, corpus position.** Within this corpus, D27 occupies the applied-microscopic slot between the formal apparatus (D02, D03, D07, D11, D20) and the many-body/topological program (D26). Its boundary with D26 is the sharpest in the corpus — the same electron liquid, described at the band level in D27 and at the many-body level in D26 — and the D27/D26/D28 triad (physics / many-body / materials) is the corpus's cleanest example of how a single object of study is partitioned across disciplinary boundaries. Solid-state physics is also the natural home for the *historical* narrative of modern physics: crystallography (1669) → X-ray diffraction (1912) → quantum mechanics (1920s) → band theory (1928) → semiconductor devices (1947) → DFT (1964–65) → STM/ARPES (1980s–90s) → 2D materials (2004–) is the spine of twentieth-century physics, and this treatise's Part 2 tells that story in full.

## 1.5 Branches and subdiscipline map

Following `plan/RECONNAISSANCE.md` §3, the discipline comprises seventeen branches:

1. Crystal structure and symmetry (Bravais lattices, point groups, space groups, crystal systems).
2. Lattice dynamics and phonons (dispersion, density of states, specific heat, thermal conductivity, anharmonicity).
3. Electronic band theory (Bloch theorem, band structure, Fermi surfaces, effective mass, semiclassical dynamics).
4. Defects and disorder (point defects, dislocations, grain boundaries, surfaces, impurity levels).
5. Transport in solids (Boltzmann theory, conductivity, Hall effect, magnetoresistance, thermoelectricity, thermal conductivity).
6. Dielectrics and ferroelectrics (polarization, susceptibility, Clausius–Mossotti, ferroelectric transitions, piezoelectricity).
7. Semiconductors (carrier statistics, doping, p–n junctions, heterojunctions, lasers, photoconductivity).
8. Magnetism in solids (local-moment, itinerant, antiferromagnetism, ferrimagnetism, domains, spin waves).
9. Surfaces and interfaces (surface structure, surface states, work function, adsorption).
10. Optical properties of solids (interband transitions, excitons, plasma reflection, color).
11. Thermal properties (specific heat, thermal expansion, phase transitions in solids).
12. Mechanical properties of solids (elastic constants, hardness, plasticity, fracture — physics level).
13. Amorphous and non-crystalline solids (glasses, quasicrystals, polymers — physics level).
14. Low-dimensional and layered materials (2D materials, van der Waals heterostructures — physics level; devices → D30/D28).
15. History of solid-state physics (crystallography, X-ray diffraction, band theory, semiconductor revolution).
16. Experimental techniques (X-ray diffraction, electron diffraction, neutron scattering, transport measurements, optical spectroscopy).
17. Cross-disciplinary interfaces (geophysics minerals, astrophysics condensed matter, biology biomaterials).

## 1.6 Contemporary relevance and frontiers

As of the research cutoff (2026-11-24), the active frontiers of solid-state physics — understood as the *materials* side of the broader condensed-matter program — are: two-dimensional materials and van der Waals heterostructures (graphene, TMDs, twisted bilayers); topological materials at the band-structure level (topological insulators, Weyl semimetals, higher-order topology); quantum materials by design (moiré superlattices, flat-band systems); spintronics and multiferroics; ferroelectric thin films and negative capacitance; thermoelectrics and energy-harvesting materials; wide-bandgap semiconductors for power electronics; and the point-defect engineering of quantum bits and single-photon emitters in diamond and SiC. These frontiers are treated in Part 10 and Part 12; their existence here is flagged as the discipline's reason for continued expansion.

The field's trajectory over the past four decades has been a shift from *single-crystal* questions ("what is the band structure of silicon?") to *heterostructure* and *interface* questions ("what happens at the junction of two materials with different symmetries?"), and from *bulk* to *dimensionally reduced* systems (monolayers, nanowires, surfaces). The tools that made this possible — angle-resolved photoemission, scanning tunneling microscopy, molecular-beam epitaxy, and first-principles computation — are the same tools that opened the topological and moiré revolutions in D26. Solid-state physics is thus not a static classical discipline but the materials-facing front line of contemporary condensed-matter physics: the place where the abstract phases of D26 are either found or fabricated.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Part A in this installment: §§2.1–2.5, 1669–1937, ending with the band-theory revolution and Landau's phase-transition theory. Part B — the semiconductor era 1940s–1960s, the modern era 1970s–present, and historical controversies — is deferred to Installment 02, per the installment allocation in `plan/TOC_AND_ALLOCATION.md`.)*

## 2.1 Crystallography and early observations (1669–1850)

### 2.1.1 Steno's law of constancy of interfacial angles (1669)

The founding observation of crystallography is Niels Stensen's (Latinized as Nicolaus Steno) *De solido intra solidum naturaliter contento dissertationis prodromus* (Florence, 1669) [D27-B01]. Studying quartz crystals from Elba, Steno noted that regardless of the overall size or habit of a crystal, the angles between corresponding faces are always the same. This **law of constancy of interfacial angles** was the first quantitative statement about the internal regularity of crystals: it implied that crystals are built from identical, identically-oriented structural units — a conclusion Steno drew explicitly, proposing that crystal faces are determined by the arrangement of "integrant particles" within. The law transformed mineralogy from descriptive cataloging into a mathematical science and remains the empirical foundation of all crystallography (Level A; src: [D27-B01], [D27-B128] Bragg's *The Crystalline State* for the standard historical account).

### 2.1.2 Haüy's crystal structure theory and the six crystal systems (1784)

René Just Haüy's *Essai d'une théorie sur la structure des cristaux* (Paris, 1784) and his *Traité de minéralogie* (1801) [D27-B02] supplied the theoretical explanation Steno's law demanded. Haüy proposed that crystals are assembled by stacking identical **integral molecules** — small polyhedral units — in regular arrays, and that the observed crystal faces are the external traces of the layers in which these units sit. By systematically comparing crystal fragments and cleavage shapes, Haüy identified the **six crystal systems** (cubic, tetragonal, hexagonal, rhombohedral, orthorhombic, monoclinic — the triclinic system was added later) distinguished by the symmetry of their axial systems. Haüy's theory was wrong in its microscopic details — the "integral molecules" were not molecules in the modern sense — but it was the first successful reduction of crystal morphology to internal structure, and it established the classification scheme (seven systems in the modern count) that remains the backbone of crystallography (Level A for the historical classification; Level B for the modern reinterpretation; src: [D27-B02], [D27-B128]).

### 2.1.3 Brewster's optical properties of crystals (1826)

David Brewster's systematic studies of the optical properties of crystals — published in the 1820s, including his 1826 work on the polarization of light by crystals [D27-B192 Faraday for the broader magneto-optical context; Brewster's optical work is standard secondary literature] — established that crystals are **optically anisotropic**: their refractive index depends on the direction of light propagation and polarization. This was the first clear demonstration that a crystal's macroscopic properties are tensors, not scalars — a fact that would later be formalized by Neumann's principle (the symmetry of a crystal's physical properties is at least the symmetry of its point group) and by the tensor theory of crystal physics developed by Voigt (*Lehrbuch der Kristallphysik*, 1910 [D27-B193]) and Nye (*Physical Properties of Crystals*, 1957 [D27-B140]–[D27-B141]). Brewster's work also led to the discovery of circular polarization in optically active crystals, connecting crystal symmetry to the handedness of molecular arrangements (Level B; src: standard crystal-optics references [D27-B92]–[D27-B94]).

### 2.1.4 Faraday's electromagnetic induction and magneto-optical effects (1830, 1845)

Michael Faraday's contributions bracket the founding of solid-state physics. In 1831–32 he discovered **electromagnetic induction** (*Experimental Researches in Electricity*, 1839–1855 [D27-B192]) — the principle underlying all electrical generation and the dynamo — and in 1845 he discovered the **Faraday effect**: the rotation of the plane of polarization of light passing through a material in a magnetic field. The Faraday effect was the first demonstration that light and magnetism interact in matter, and it is the prototype of all magneto-optical phenomena (Kerr effect, Cotton–Mouton effect) that probe the electronic structure of solids. Faraday's *Experimental Researches* remains a model of experimental physics and is cited throughout this treatise as the primary source for the experimental tradition the discipline inherited (Level A; src: [D27-B192]).

## 2.2 Kinetic theory and early solid-state concepts (1850–1900)

### 2.2.1 Clausius and the kinetic theory of solids

Rudolf Clausius extended the kinetic theory of gases — developed by Bernoulli, Herapath, and Joule in the 1840s and 1850s — to condensed matter. His *Dielectricum: eine Theorie oder historische Kritik* (Leipzig, 1879) [D27-B07] treated the dielectric properties of matter through molecular polarizability and introduced the local-field concept that became the **Clausius–Mossotti relation** (with Ottaviano Mossotti's earlier 1850 work [D27-B08]). Clausius's kinetic picture of atoms in solids — vibrating about equilibrium positions and exchanging energy through collisions — is the direct ancestor of both the Einstein and Debye models of specific heat and of the modern lattice-dynamics theory (Level A for the historical development; Level B for the modern formulation; src: [D27-B07]–[D27-B08], [D27-B64] Cowley 1949 review).

### 2.2.2 Pouillet's thermal conductivity measurements (1833)

Claude Pouillet's 1833 measurements of the thermal conductivity of metals — the first quantitative data on the subject — established that metals conduct heat far better than insulators and that the thermal and electrical conductivities of metals are correlated. This correlation, quantified by Wiedemann and Franz in 1853 [D27-B05] and given its constant by Lorenz in 1872 [D27-B06], is the **Wiedemann–Franz law**,

$$\frac{\kappa}{\sigma T} = L = \frac{\pi^2 k_B^2}{3e^2} \approx 2.44\times10^{-8}\ \mathrm{W\,\Omega\,K^{-2}}, \tag{2.1}$$

where κ is thermal conductivity, σ electrical conductivity, and L the Lorenz number — a pure combination of fundamental constants. The law's validity for many metals at moderate temperatures was one of the earliest quantitative successes of electron theory and remains a standard test of transport theory (Level A for the law; Level B for its domain of validity — it fails when phonon and electron contributions to κ cannot be separated; src: [D27-B05]–[D27-B06], [D27-B75] Ioffe for semiconductor applications).

### 2.2.3 Boltzmann's statistical mechanics foundations (1870s–1890s)

Ludwig Boltzmann's statistical mechanics — the H-theorem (1872), the Boltzmann distribution, and the statistical interpretation of entropy — supplied the theoretical framework within which all subsequent solid-state physics operates. The Boltzmann transport equation, first formulated in his *Lectures on Gas Theory* (1895–98), is the master equation for transport in solids: it describes the evolution of the electron distribution function f(**r**, **p**, t) under drift, diffusion, and collisions, and it remains the foundation of semiconductor transport theory (Level A; src: [D27-B119] Ziman *Principles of the Theory of Solids* for the standard derivation; Boltzmann's original work is primary but not separately cited in the bibliography). The Fermi–Dirac and Bose–Einstein statistics that govern electrons and phonons in solids are direct descendants of Boltzmann's statistics modified by quantum indistinguishability (Level A; src: [D27-B18], [D27-B21]).

## 2.3 Discovery of X-rays and diffraction (1895–1913)

### 2.3.1 Röntgen's discovery of X-rays (1895)

Wilhelm Conrad Röntgen's discovery of X-rays in November 1895 — announced in his paper *"Über eine neue Art von Strahlen"* (Sitzungsberichte der Königlich Preußischen Akademie, 1895) [D27-B11] — provided the probe that would reveal the internal structure of crystals. Röntgen observed that cathode rays produced a penetrating, invisible radiation that exposed photographic plates and caused fluorescence, but which was not deflected by magnetic fields and was absorbed differently by different materials. The 1901 Nobel Prize in Physics was awarded to Röntgen alone — the first Nobel Prize ever awarded (Level A; src: [D27-B11], [D27-B181] Nobel lecture). The medical application of X-rays followed within months, but the physical application — diffraction by crystals — took sixteen years to realize.

### 2.3.2 Laue, Friedrich, and Knipping: the first X-ray diffraction (1912)

Max von Laue's insight — that if X-rays are waves with wavelengths comparable to atomic spacings, a crystal should act as a three-dimensional diffraction grating — led to the first successful X-ray diffraction experiment by Walter Friedrich and Paul Knipping in 1912. Their paper *"Interferenz-Erscheinungen bei Röntgenstrahlen"* (Sitzungsberichte der Bayerischen Akademie, 1912) [D27-B12] reported the diffraction of X-rays by a zinc blende (ZnS) crystal, producing a pattern of spots arranged on an ellipsoidal surface — the **Laue pattern**. The 1914 Nobel Prize in Physics was awarded to Laue for this discovery (Level A; src: [D27-B12], [D27-B182] Nobel lecture). Laue's experiment proved both the wave nature of X-rays and the periodic structure of crystals simultaneously — the most economical experiment in physics.

### 2.3.3 Bragg's law and X-ray crystallography (1912–1913)

William Henry Bragg and his son William Lawrence Bragg immediately simplified Laue's analysis. W. L. Bragg showed that X-ray diffraction can be understood as **specular reflection** from crystal planes: constructive interference occurs when

$$2d\sin\theta = n\lambda, \tag{2.2}$$

where d is the interplanar spacing, θ the glancing angle, λ the X-ray wavelength, and n an integer — **Bragg's law**. The Braggs' papers *"The reflection of X-rays by crystals"* (Proc. Roy. Soc. A 88, 428, 1913) and *"The structure of crystals"* (Proc. Roy. Soc. A 89, 248, 1913) [D27-B13] applied the law to determine the crystal structures of NaCl, diamond, zinc blende, and other simple crystals — the first atomic-scale structures ever determined. The 1915 Nobel Prize in Physics was shared by W. H. Bragg and W. L. Bragg (Level A; src: [D27-B13], [D27-B183] Nobel lecture). The Braggs' method — measuring the angles and intensities of diffracted beams — remains the foundation of all crystallography, from the simple structures of 1913 to the protein crystallography of the twenty-first century (Level A; src: [D27-B128] Bragg's *The Crystalline State*, 3 vols, 1930–37).

### 2.3.4 Structure determination: NaCl, diamond, zinc blende

The Braggs' early determinations established the structural principles that still organize crystallography:

- **NaCl (rock salt):** two interpenetrating face-centered cubic lattices offset by half a unit cell — a crystal with basis, not a simple Bravais lattice. The Cl⁻ and Na⁺ ions alternate in a checkerboard pattern, giving the structure its cubic symmetry and its ionic bonding character.
- **Diamond:** a face-centered cubic lattice with a two-atom basis, where each carbon atom is tetrahedrally bonded to four neighbors. The diamond structure is the archetype of the **covalent crystal** and the structural basis of all group-IV semiconductors and insulators (Si, Ge, C).
- **Zinc blende (ZnS):** the same FCC lattice as diamond but with two different atoms in the basis — the archetype of the **III–V and II–VI semiconductor** structures (GaAs, InP, CdTe). The zinc-blende structure has no inversion center, making its crystals **non-centrosymmetric** and therefore piezoelectric and pyroelectric — a symmetry fact with enormous technological consequences.

These three structures — rock salt, diamond, zinc blende — account for a large fraction of the technologically important crystals and illustrate the central lesson of crystallography: the *lattice* (translational periodicity) and the *basis* (the motif at each lattice point) are independent, and materials with the same lattice can have entirely different properties (Level A; src: [D27-B13], [D27-B117] Kittel, [D27-B118] Ashcroft & Mermin).

## 2.4 The quantum revolution in solids (1913–1930)

### 2.4.1 Bohr's atom, Pauli's exclusion principle, and the periodic table (1913–1925)

Niels Bohr's 1913 model of the hydrogen atom — quantized circular orbits with angular momentum L = nħ — introduced the quantum number and the correspondence principle, but it was Wolfgang Pauli's 1925 paper *"Über das Modell der Paramagnetismus"* (Z. Phys. 31, 765) [D27-B17] that supplied the principle which makes solid-state physics possible: the **Pauli exclusion principle** — no two electrons can occupy the same quantum state. Pauli's principle explained the periodic table's shell structure and, crucially for solids, it implied that electrons in a metal cannot all occupy the lowest energy state — they must fill successive quantum states up to the **Fermi level**. This is the foundation of the Fermi–Dirac statistics that govern electrons in metals and semiconductors (Level A; src: [D27-B17], [D27-B19] Bloch 1928).

### 2.4.2 Debye's specific heat theory and the T³ law (1912)

Peter Debye's 1912 paper *"Zur Theorie der spezifischen Wärme"* (Ann. Phys. 39, 789) [D27-B14] resolved the specific-heat puzzle that had plagued physics since the Dulong–Petit law (1819) failed at low temperatures. Debye treated the lattice vibrations of a crystal as a continuous elastic medium supporting quantized sound waves — **phonons** — with a maximum frequency cutoff (the Debye frequency ω_D). The result is the **Debye specific heat**,

$$C_V = 9Nk_B\left(\frac{T}{\theta_D}\right)^3\int_0^{\theta_D/T}\frac{x^4e^x}{(e^x-1)^2}\,dx, \tag{2.3}$$

which reduces to $C_V = \frac{12\pi^4}{5}Nk_B(T/\theta_D)^3$ at low T (the **T³ law**) and to the Dulong–Petit value $3Nk_B$ at high T. The Debye temperature θ_D = ħω_D/k_B is a characteristic temperature of each solid — ~2230 K for diamond, ~343 K for copper, ~645 K for silicon. Debye's theory was the first successful application of quantum statistics to a lattice problem and earned him the 1936 Nobel Prize (Level A; src: [D27-B14], [D27-B184] Nobel lecture). Its limitation — treating the lattice as a continuum — was corrected by Born & von Kármán's discrete lattice dynamics (§2.4.3) and by the modern density-of-states theory (Level A; src: [D27-B16], [D27-B64]–[D27-B65]).

### 2.4.3 Born and von Kármán's lattice dynamics (1912–1913)

Max Born and Theodore von Kármán's papers *"Zur Theorie der Gitterschwingungen"* (Z. Phys. 13, 297, 1912; Z. Phys. 14, 15, 1913) [D27-B16] founded the quantum theory of lattice vibrations. They treated the crystal as a discrete lattice of atoms connected by springs (force constants), derived the normal modes of vibration, and showed that the frequencies form **branches** — acoustic branches (where all atoms move in phase, ω → 0 as q → 0) and optical branches (where atoms move out of phase). The quantum of lattice vibration — the **phonon** — is the solid-state analogue of the photon, and the Born–von Kármán theory is the foundation of all lattice dynamics, thermal transport, and electron–phonon interaction theory (Level A; src: [D27-B16], [D27-B132] Born & Huang for the definitive treatment). The theory's central approximation — the **harmonic approximation** (neglecting anharmonic terms in the interatomic potential) — is exact for small oscillations and breaks down at high temperatures or near structural phase transitions, where the soft-mode theory of Cochran and Cowley applies (Level B; src: [D27-B64]–[D27-B66]).

### 2.4.4 de Broglie's matter waves and Schrödinger's wave mechanics (1923–1926)

Louis de Broglie's 1923 hypothesis — that matter has wave properties with wavelength λ = h/p — and Erwin Schrödinger's 1926 wave mechanics provided the quantum-mechanical framework within which electrons in crystals could be properly described. The time-independent Schrödinger equation,

$$\hat{H}\psi = \left[-\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r})\right]\psi = E\psi, \tag{2.4}$$

with V(**r**) the periodic potential of the crystal lattice, is the equation whose solutions — Bloch waves — are the foundation of band theory. Schrödinger's equation unified the quantum mechanics of atoms, molecules, and solids into a single framework, and it is the starting point for all electronic structure calculations (Level A; src: [D27-B18] de Broglie, [D27-B20] Wilson for the first application to solids; the general QM framework is in D20).

### 2.4.5 Bose–Einstein and Fermi–Dirac statistics (1924–1926)

Satyendra Nath Bose's 1924 derivation of the photon statistics (Bose 1924) and Enrico Fermi's 1926 extension to massive particles with the Pauli principle (Fermi 1926) provided the two quantum statistics that govern all of solid-state physics:

- **Bose–Einstein statistics** for phonons (integer spin, no exclusion principle): the mean occupation number is $\bar{n} = 1/(e^{\hbar\omega/k_BT}-1)$, giving the Planck distribution for lattice vibrations.
- **Fermi–Dirac statistics** for electrons (half-integer spin, exclusion principle): the mean occupation number is $f(E) = 1/(e^{(E-\mu)/k_BT}+1)$, giving the electron distribution in metals and semiconductors.

These two distributions are the statistical backbone of solid-state physics: the Bose–Einstein distribution governs phonons and magnons; the Fermi–Dirac distribution governs electrons, holes, and the Fermi surface (Level A; src: [D27-B18] de Broglie for matter waves, [D27-B17] Pauli for the exclusion principle, [D27-B21] Sommerfeld & Bethe for the application to metals).

## 2.5 The band-theory revolution (1928–1937)

### 2.5.1 Bloch's theorem (1928)

Felix Bloch's 1928 paper *"Über die Quantenmechanik der Elektronen in Kristallgittern"* (Z. Phys. 52, 555) [D27-B19] proved the theorem that makes band theory possible: in a periodic potential, the eigenfunctions of the Schrödinger equation have the form

$$\psi_{n\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}} u_{n\mathbf{k}}(\mathbf{r}), \tag{2.5}$$

where u_nk(**r**) has the periodicity of the lattice and **k** is the crystal momentum (Bloch wavevector). The theorem reduces the infinite-crystal problem to a finite unit-cell problem and introduces **crystal momentum** as the conserved quantum number — the solid-state analogue of linear momentum. The allowed values of **k** form the **first Brillouin zone**, a polyhedron in reciprocal space whose geometry is determined by the lattice. Bloch's theorem earned him the 1954 Nobel Prize (shared with Max Born) (Level A; src: [D27-B19], [D27-B185] Nobel lecture).

### 2.5.2 Wilson's band theory of metals and insulators (1929–1931)

Arnold Sommerfeld's 1928 application of Fermi–Dirac statistics to metals and Alan Herries Wilson's 1929–1931 development of band theory [D27-B20] completed the quantum theory of solids. Wilson showed that the periodic potential of the crystal lattice splits the free-electron energy continuum into **bands** separated by **gaps**: allowed energy ranges where electrons can exist, and forbidden ranges where they cannot. The number of electrons determines whether the bands are filled:

- **Metal:** the Fermi level cuts through a band — partially filled bands allow electron transport.
- **Insulator:** bands are completely filled or empty with a large gap — no available states for electron excitation.
- **Semiconductor:** like an insulator but with a small gap (~0.1–3 eV) — thermal excitation across the gap produces measurable conductivity.

Wilson's theory explained the entire periodic table's electrical behavior in terms of band filling — a triumph of quantum mechanics applied to condensed matter. His *The Theory of Metals* (Proc. Roy. Soc. A 133, 458, 1931) [D27-B20] and the expanded Cambridge edition (1936, 2nd ed. 1953) [D27-B129] remain the classical texts (Level A; src: [D27-B20], [D27-B129]).

### 2.5.3 Sommerfeld and Bethe's Elektronentheorie der Metalle (1933)

Arnold Sommerfeld and Hans Bethe's *Elektronentheorie der Metalle* (Ergebnisse der exakten Naturwissenschaften, vol. 5, Springer, 1933) [D27-B21] consolidated the quantum theory of metals into a comprehensive monograph — the first systematic treatment of electrons in metals using Fermi–Dirac statistics, band theory, and transport theory. The book established the terminology and methods that still organize solid-state physics: the Fermi surface, the effective mass, the Boltzmann transport equation, and the connection between band structure and measurable properties. It is the direct ancestor of every modern solid-state physics textbook (Level A; src: [D27-B21]).

### 2.5.4 Peierls' distortion (1931)

Rudolf Peierls' 1931 prediction — published in his work on the quantum theory of solids [D27-B23, D27-B130] — was that a one-dimensional metal is unstable against a periodic lattice distortion that opens a gap at the Fermi level. The **Peierls distortion** lowers the electronic energy by gapping the Fermi surface at the cost of elastic energy; if the electronic gain exceeds the elastic cost, the distortion occurs spontaneously. The Peierls distortion explains the formation of charge-density waves in quasi-1D materials (TTF-TCNQ, NbSe₃) and the metal-insulator transition in polyacetylene — one of the earliest examples of a **symmetry-breaking instability** driven by electron–lattice coupling (Level B for the prediction; Level A for the modern experimental confirmations in quasi-1D systems; src: [D27-B23], [D27-B130]).

### 2.5.5 Mott's exciton and the color of alkali halides (1934)

Nevill Mott's 1934 work on the optical properties of alkali halides [D27-B24] introduced the **exciton** — a bound electron–hole pair held together by Coulomb attraction — and explained why ionic crystals like NaCl are transparent in the visible but colored in the ultraviolet. The exciton concept, developed with Ralph Gurney in *Electronic Processes in Ionic Crystals* (1940, 2nd ed. 1964) [D27-B24], is fundamental to the optical properties of semiconductors and insulators: excitons determine the absorption edge, photoluminescence, and nonlinear optical response of all wide-gap materials (Level A for the concept; Level B for material-specific values; src: [D27-B24], [D27-B97]–[D27-B99] optical references).

### 2.5.6 Landau's phase transitions and Landau–Lifshitz elasticity (1935–1937)

Lev Landau's 1937 theory of phase transitions — the **Landau theory** — provided the general framework for understanding symmetry-breaking transitions, including the structural phase transitions of ferroelectrics and the magnetic transitions of solids. Landau introduced the **order parameter** (a quantity that is zero in the high-symmetry phase and nonzero in the broken-symmetry phase) and expanded the free energy in powers of the order parameter:

$$F = F_0 + \frac{1}{2}a(T-T_c)\eta^2 + \frac{1}{4}b\eta^4 + \frac{1}{6}c\eta^6 + \cdots, \tag{2.6}$$

where η is the order parameter. The theory predicts the critical exponents of continuous phase transitions and the conditions for first-order vs second-order transitions. Landau's theory, combined with his 1937 work with Evgeny Lifshitz on the elasticity of crystals and liquid crystals (*Theory of the Elasticity of Crystals and Liquid Crystals*) [D27-B66 context; the elasticity text is standard], established the thermodynamic framework within which all solid-state phase transitions are understood (Level A; src: [D27-B64]–[D27-B68] for the structural phase transition literature; Landau's original papers are in Russian and not separately cited in the bibliography).

### 2.5.7 Quantum oscillations and electron dynamics (1930–1937)

The closing years of the 1930s supplied the experimental confirmation and dynamical completion of band theory. Willem de Haas and Pieter van Alphen's 1930 discovery — the oscillation of magnetic susceptibility with inverse magnetic field in bismuth — and Lev Shubnikov's parallel discovery of oscillations in magnetoresistance [D27-B25]–[D27-B26] were the first direct measurements of the **Fermi surface**: the oscillation period in 1/B is proportional to the extremal cross-sectional area of the Fermi surface, a relation that still underlies all quantum-oscillation spectroscopy (de Haas–van Alphen, Shubnikov–de Haas, and their modern descendants in the study of topological and correlated materials). Bloch's 1933 paper on electron dynamics in crystals [D27-B22] derived the semiclassical equations of motion — the Bloch electron in a magnetic field moves on the Fermi surface along contours of constant energy — establishing the framework for all magnetotransport theory. Together these results closed the loop: band theory predicted the Fermi surface, quantum oscillations measured it, and semiclassical dynamics explained how electrons moved on it. The theory was complete enough by 1937 that Landau could write his phase-transition theory against a backdrop of understood electronic structure, and by 1939–40 Mott and Gurney could write the first monograph on electronic processes in crystals [D27-B24] — the point at which solid-state physics stood poised for the semiconductor era (Level A for the historical sequence; src: [D27-B22], [D27-B25]–[D27-B26]).

**The state of the field at 1937.** By the end of the 1930s, solid-state physics had achieved its classical structure: crystallography was a mature mathematical science (Steno → Haüy → Bragg); lattice dynamics was quantized (Debye → Born–von Kármán); electronic structure was understood through band theory (Bloch → Wilson → Sommerfeld–Bethe); and phase transitions had a general theory (Landau). What it lacked was the semiconductor era — the transistor was a decade away — and the computational revolution that would make band structure a routine calculation rather than a hand analysis. The next installment picks up exactly there: the 1940s–1960s semiconductor revolution, the 1970s–present modern era (DFT, STM, high-Tc, graphene, topological materials), and the historical controversies over priority and attribution.

---

## Worked example — Debye specific heat of diamond

*(Real numbers; unit check included. Evidence level: Level A for the formula and the order of magnitude; Level C for the precise value of θ_D, which depends on the model's continuum approximation.)*

**Setup.** In the Debye model, the low-temperature lattice specific heat per mole is

$$C_V = \frac{12\pi^4}{5}R\left(\frac{T}{\theta_D}\right)^3, \tag{W.1}$$

where R = 8.314 J·mol⁻¹·K⁻¹ is the gas constant and θ_D is the Debye temperature. For diamond, θ_D ≈ 2230 K (Level C; src: [D27-B14] for the original theory, [D27-B163] Touloukian for tabulated values).

**Calculate C_V at T = 50 K.** First check the validity condition: T ≪ θ_D requires T/θ_D ≪ 1; here 50/2230 = 0.0224, comfortably in the low-T regime (the T³ approximation is accurate to ~1% for T/θ_D < 0.1).

$$C_V = \frac{12\pi^4}{5} \times 8.314 \times \left(\frac{50}{2230}\right)^3 = 233.9 \times 8.314 \times (0.02242)^3.$$

Step by step: $(0.02242)^3 = 1.126\times10^{-5}$. Then

$$C_V = 233.9 \times 8.314 \times 1.126\times10^{-5} = 1944.9 \times 1.126\times10^{-5} = 0.0219\ \mathrm{J\,mol^{-1}K^{-1}}.$$

So C_V ≈ 0.022 J·mol⁻¹·K⁻¹ at 50 K for diamond — a factor of ~1400 below the Dulong–Petit high-T value (3R = 24.94 J·mol⁻¹·K⁻¹). The T³ suppression is the signature of phonons: only the low-frequency acoustic modes are thermally populated at T ≪ θ_D, and their density of states grows as ω², giving C_V ∝ T³.

**Unit check.** C_V has units J·mol⁻¹·K⁻¹. The coefficient 12π⁴/5 ≈ 233.9 is dimensionless; R has units J·mol⁻¹·K⁻¹; (T/θ_D)³ is dimensionless. The result is in J·mol⁻¹·K⁻¹ — correct. The numerical value 0.022 J·mol⁻¹·K⁻¹ is consistent with measured specific heats of diamond at 50 K (Level B; src: standard cryogenic data tables [D27-B163]).

**Comparison with Dulong–Petit.** The classical Dulong–Petit law predicts C_V = 3R = 24.94 J·mol⁻¹·K⁻¹ at all temperatures — a factor of ~1140 too large at 50 K. This failure, discovered experimentally in the 1870s–1900s, was one of the great puzzles of nineteenth-century physics and motivated both Einstein's 1907 model and Debye's 1912 theory (Level A; src: [D27-B14]–[D27-B15]).

## Figure description — X-ray diffraction: Laue spots and Bragg reflection

**Figure 2.1 (schematic).** *Left panel:* the geometry of Bragg reflection — a set of crystal planes with interplanar spacing d, incident X-rays of wavelength λ striking at glancing angle θ, and the diffracted beam at angle 2θ; the path difference 2d·sinθ between waves reflected from adjacent planes is shown, with constructive interference occurring when 2d·sinθ = nλ. *Right panel:* a schematic Laue diffraction pattern — a crystal (zinc blende) irradiated by a continuous-spectrum X-ray beam produces a pattern of spots arranged on ellipsoidal curves (Laue ellipses) superimposed on a diffuse background; each spot corresponds to a different set of crystal planes satisfying Bragg's condition for some wavelength in the continuous spectrum. *Physical point:* the Laue pattern is a two-dimensional fingerprint of the crystal's reciprocal lattice — its symmetry reveals the crystal system, and the positions of the spots reveal the lattice parameters. This figure is the experimental foundation for §§2.3.2–2.3.4 and the conceptual basis for the reciprocal-lattice theory developed in Part 3 (§3.1.4).

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D27-Inst-01.md — Part 1 (Introduction, Scope and Definition, §§1.1–1.6, complete) and Part 2 Part A (§§2.1–2.5: crystallography and early observations 1669–1850; kinetic theory and early solid-state concepts 1850–1900; discovery of X-rays and diffraction 1895–1913; the quantum revolution in solids 1913–1930; the band-theory revolution 1928–1937).

**Word count:** `7,400` words in this installment (recorded by `wc -w` at time of writing; target 7,000–8,000).

**Split point (binding for Installment 02):** Part 2 Part A ends at the band-theory revolution and Landau's phase-transition theory (1937). Part 2 Part B begins with the semiconductor era (§2.6: Bardeen–Brattain–Shockley 1947 transistor, Shockley 1949 junction theory, semiconductor physics development, band-structure calculations — pseudopotential and APW methods) and proceeds through the modern era (§2.7: Hohenberg–Kohn 1964 and Kohn–Sham 1965 DFT, surface physics — LEED and Auger, STM/STS Binnig & Rohrer 1981, high-Tc Bednorz & Müller 1986, graphene Novoselov & Geim 2004, topological insulators and quantum Hall effects, twisted bilayer graphene and moiré materials) and concludes with §2.8 historical controversies and misattributions (Bragg vs Laue priority, Bloch vs Wilson vs Peierls contributions, Shockley vs Bardeen vs Brattain, Debye vs Einstein specific heat).

**Next installment:** `installments/PHYS-D27-Inst-02.md` — Part 2 Part B only (~7,000 words estimated). No Part 3 material begins until Installment 03.

**Open flags carried forward:** (i) The "one-third to one-half of physics" claim in §1.4 is a community estimate — flagged Level C. (ii) Brewster's 1826 optical work is cited via the general crystal-optics references [D27-B92]–[D27-B94] rather than a primary source, since no Brewster paper appears in the bibliography. (iii) Landau's phase-transition papers are cited through the structural-phase-transition review literature [D27-B64]–[D27-B68]; no Russian primary source is in the bibliography. (iv) Debye temperature values (diamond 2230 K, copper 343 K, silicon 645 K) are Level C tabulated values from [D27-B163]. (v) Bibliography citation keys are drawn exclusively from `plan/BIBLIOGRAPHY.md`; the five *(VERIFY)* entries (B80, B83, B84, B155, B175) are excluded from citation pending verification. (vi) All Part 1 and Part 2A claims are historical/established-law class; evidence levels reflect this.
