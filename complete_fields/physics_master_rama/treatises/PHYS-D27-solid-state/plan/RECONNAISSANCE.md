---
title: "PHYS-D27 SOLID STATE PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D27-solid-state/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D27-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (Blueprint §13 standard band; ~9–10 installments)"
research_cutoff: 2026-11-24
---
# PHYS-D27 SOLID STATE PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D27-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (Blueprint §13 standard band; ~9–10 installments)
**Research cutoff:** 2026-11-24

## 1. Discipline identity

Solid-state physics is the branch of condensed matter physics devoted to the *physical* properties of crystalline and polycrystalline solids as a consequence of their atomic arrangement, lattice dynamics, electronic band structure, defects, and disorder. Where condensed matter physics (D26) studies phases and emergent phenomena generically — liquids, quantum fluids, many-body theory, topological phases, strong correlations — solid-state physics is the discipline that answers: *given a periodic or quasi-periodic array of atoms, what are its elastic, dielectric, magnetic, optical, and transport properties, and why?*

The unifying objects of study are:

- **The crystal lattice** — Bravais lattices, 14 Bravais classes, 32 point groups, 230 space groups, reciprocal lattice, Brillouin zones, crystal systems, lattices with basis.
- **Lattice excitations** — phonons, acoustic and optical branches, dispersion relations, density of states, specific heat, thermal expansion, Debye and Einstein models, anharmonicity, thermal conductivity of insulators.
- **Electronic structure in crystals** — Bloch theorem, band structure, Fermi surfaces, effective mass, Brillouin-zone integration, nearly-free and tight-binding electrons, pseudopotentials, density-functional band calculations (physics level).
- **Defects and disorder** — point defects (vacancies, interstitials, substitutionals), dislocations, grain boundaries, surfaces, Schottky and Frenkel defects, defect thermodynamics, doping, impurity levels.
- **Transport in solids** — Drude and Boltzmann theory, Fermi-surface transport, electrical conductivity, Hall effect, magnetoresistance, thermoelectric effects (Seebeck, Peltier, Thomson), thermal conductivity (electronic and lattice), carrier scattering mechanisms.
- **Dielectrics and ferroelectrics** — dielectric response, polarization, Clausius–Mossotti, Lorentz local field, optical phonons, ferroelectric phase transitions (physics level), piezoelectricity, pyroelectricity.
- **Semiconductors at the physics level** — intrinsic and extrinsic carriers, band gaps, doping, carrier statistics, heterojunctions (physics level), p–n junctions (physics level), Hall effect in semiconductors, semiconductor lasers (physics level).
- **Magnetism in solids** — local-moment and itinerant magnetism, exchange interactions, spin waves/magnons, Curie–Weiss law, magnetic domains, hysteresis, ferromagnetism, antiferromagnetism, ferrimagnetism, paramagnetism (physics level; many-body/topological magnetism → D26).
- **Surfaces and interfaces** — surface structure, surface states, surface energy, adsorption (physics level), interfaces between solids.

Solid-state physics is the *materials-agnostic physics of solids*: it explains the mechanisms behind semiconductor devices, magnetic storage, dielectrics, and optoelectronics without treating the materials-engineering aspects (synthesis, processing, characterization methods detail) that belong to D28, or the deeply correlated/topological many-body physics that belongs to D26.

## 2. Scope

**In scope:**

*Crystal structure and symmetry*
- Bravais lattices (14 classes), point groups (32), space groups (230), crystal systems (7).
- Reciprocal lattice, first Brillouin zone, high-symmetry points, lattice with basis.
- Crystal growth methods (physical level): Bridgman, Czochralski, zone refining, epitaxy, MBE (physics level).
- Lattice vibrations: phonon dispersion, acoustic/optical branches, density of states, Debye model, Einstein model, anharmonic effects, phonon–phonon scattering, Umklapp processes.
- Lattice dynamics: harmonic approximation, force constants, dynamical matrix, normal modes.

*Electronic structure*
- Bloch theorem, Bloch waves, crystal momentum, reduced zone scheme.
- Nearly-free electron model, tight-binding model, empty-lattice approximation.
- Brillouin zone integration, band structure calculations.
- Effective mass tensor, group velocity, density of states.
- Fermi surfaces: construction, measurement (de Haas–van Alphen, Shubnikov–de Haas), topology.
- Pseudopotentials, plane-wave methods, APW/LAPW/KKR (physics level; algorithms → D42).
- Density-functional theory for band structures (physics level; computational detail → D42).
- Semiclassical electron dynamics in crystals: equations of motion, cyclotron orbits, magnetic breakdown.

*Defects and disorder*
- Point defects: vacancies, interstitials, substitutional impurities, Frenkel and Schottky defects.
- Defect thermodynamics: formation energy, equilibrium concentration, Arrhenius behavior.
- Dislocations: edge, screw, mixed; Burgers vector; dislocation density; plastic deformation (physics level).
- Grain boundaries, stacking faults, twins, antiphase boundaries.
- Surfaces: surface energy, surface reconstruction, surface states, work function.
- Impurity levels in semiconductors, acceptor/donor states, compensation.
- Disorder: alloy scattering, impurity scattering, phonon scattering, ionized impurity scattering.
- Metal–insulator transitions at the band level (band insulator vs metal; Anderson localization → D26).

*Transport*
- Drude model and its failures; Boltzmann transport equation.
- Relaxation-time approximation; Matthiessen's rule.
- Electrical conductivity: σ = ne²τ/m; carrier mobility.
- Hall effect: Hall coefficient, Hall mobility, Hall voltage; sign of carriers.
- Magnetoresistance: ordinary and anomalous; Kohler's rule.
- Thermoelectric effects: Seebeck coefficient, Peltier effect, Thomson effect, Kelvin relations.
- Thermal conductivity: Wiedemann–Franz law, lattice thermal conductivity, phonon thermal conductivity.
- Scattering mechanisms: acoustic phonon, optical phonon, ionized impurity, neutral impurity, alloy, boundary.
- Cyclotron resonance, plasma frequency, skin effect.
- Hot carriers, impact ionization, avalanche breakdown.

*Dielectrics and ferroelectrics*
- Dielectric response: polarization P, susceptibility χ, dielectric constant ε.
- Clausius–Mossotti relation, Lorentz local field.
- Electronic, ionic, and orientational polarization.
- Optical phonons and Reststrahlen bands.
- Ferroelectricity: spontaneous polarization, Curie–Weiss law, hysteresis, domains.
- Piezoelectricity: direct and converse effects, tensor properties.
- Pyroelectricity, electrostriction.
- Ferroelectric phase transitions: displacive vs order–disorder (physics level; materials → D28).

*Semiconductors*
- Intrinsic and extrinsic semiconductors: carrier concentration, Fermi level.
- Doping: donors, acceptors, compensation, degenerate semiconductors.
- Carrier statistics: Fermi–Dirac distribution, effective density of states.
- p–n junction: depletion region, built-in potential, diode equation (physics level; device engineering → D13).
- Heterojunctions: band alignment, type I/II/III, quantum wells (physics level; devices → D13/D30).
- Schottky barriers, ohmic contacts.
- Semiconductor lasers: population inversion, stimulated emission, threshold current (physics level).
- Photoconductivity, photodiodes, solar cells (physics level).
- Wide-bandgap semiconductors: SiC, GaN, diamond (physics level; materials → D28).
- Organic semiconductors: hopping transport, polaron formation (physics level).

*Magnetism in solids*
- Local-moment magnetism: Heisenberg model, Curie law, Curie–Weiss law.
- Itinerant magnetism: Stoner model, spin-polarized bands, ferromagnetic metals.
- Antiferromagnetism: Néel state, spin waves, magnetic Brillouin zone.
- Ferrimagnetism: spinel ferrites, garnets.
- Paramagnetism: Pauli paramagnetism, Landau diamagnetism, Van Vleck paramagnetism.
- Magnetic domains: domain walls, hysteresis, coercivity, remanence.
- Exchange interactions: direct, superexchange, double exchange, RKKY (physics level; detailed many-body → D26).
- Spin waves and magnons: dispersion relations, neutron scattering.
- Magnetic anisotropy: magnetocrystalline, shape, magnetoelastic.
- Hard and soft magnetic materials: physics of permanent magnets, soft magnets.

*Surfaces and interfaces*
- Surface structure: low-index planes, surface reconstruction, surface energy.
- Surface states and surface bands.
- Work function, electron affinity.
- Adsorption and catalysis (physics level; chemical detail → D39).
- Interfaces: grain boundaries, heterojunctions, thin films.

**Out of scope (deferred):**

- Many-body theory, strongly correlated systems, topological phases, quantum Hall effects, quantum spin liquids, unconventional superconductivity → **D26**.
- Superconductivity deep theory: BCS details, Eliashberg, unconventional pairing, superfluid helium → **D29**. D27 covers superconductors only as a transport/materials phenomenon at introductory level.
- Mesoscopic transport, Coulomb blockade, quantum dots, single-electron devices, quantum chaos in nanostructures → **D30**.
- Materials synthesis, characterization methods detail, structure–property engineering, ceramics, polymers, composites → **D28**.
- Accelerator physics, beam dynamics, RF systems → **D45**.
- Computational methods internals (DFT algorithms, pseudopotential generation, HPC) → **D42**.
- Quantum information formalism → **D24**.
- General statistical mechanics (ensembles, partition functions, fluctuation–dissipation full development) → **D07**.
- Quantum field theory formalism → **D21**.
- General experimental methods (cryogenics, detectors, vacuum technology) → **D41**.
- Classical mechanics, analytical mechanics, mathematical toolkit, measurement metrology → **D01/D02/D03/D04**.
- Atomic and molecular physics details → **D18/D19**.
- Plasma physics → **D36**.
- Biophysics quantum effects → **D38**.
- Chemical physics reaction dynamics → **D39**.
- Applied physics engineering applications → **D43**.

## 3. Branch/subdiscipline map

1. Crystal structure and symmetry (Bravais lattices, point groups, space groups, crystal systems).
2. Lattice dynamics and phonons (dispersion, DOS, specific heat, thermal conductivity, anharmonicity).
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

## 4. Mathematical prerequisites

- Linear algebra: matrices, eigenvalue problems, tensor algebra.
- Group theory: point groups, space groups, representation theory, character tables.
- Fourier analysis: Fourier series, Fourier transforms, reciprocal lattice.
- Complex analysis: contour integration, residue theorem, branch cuts.
- Differential equations: ordinary and partial differential equations.
- Quantum mechanics: Schrödinger equation, perturbation theory, variational methods (→ D20).
- Statistical mechanics: Fermi–Dirac and Bose–Einstein distributions, partition functions (→ D07).
- Electromagnetism: Maxwell's equations in matter, boundary conditions (→ D11).
- Special relativity: relativistic corrections to band structure, spin–orbit coupling (→ D16).
- Numerical methods: band structure calculations, Brillouin zone integration (→ D42).
- Topology: Berry phase, Chern number (introductory; deep treatment → D26).
- Stochastic processes: diffusion, random walks (for transport).
- Tensor calculus: stress, strain, dielectric tensors, magnetic anisotropy tensors.

## 5. Notation conventions (fixed for this treatise)

- Crystal lattice: **R** = lattice vector, **k** = crystal momentum (Bloch wavevector), **G** = reciprocal lattice vector, **b** = reciprocal lattice vector.
- Brillouin zone: BZ, first Brillouin zone (1BZ), reduced zone scheme.
- Band structure: E_n(**k**) = band energy, n = band index, ψ_nk(**r**) = Bloch wavefunction.
- Effective mass: m* = ħ²/(∂²E/∂k²); effective mass tensor m*_ij.
- Fermi surface: k_F, Fermi energy E_F, Fermi velocity v_F = ħk_F/m*.
- Phonons: ω(**q**) = phonon frequency, **q** = phonon wavevector, polarization vector **e**.
- Density of states: g(E), g(ω), D(E).
- Transport: σ = electrical conductivity, ρ = resistivity, μ = mobility, τ = relaxation time, n = carrier density, p = hole density.
- Hall effect: R_H = Hall coefficient, ρ_xy = Hall resistivity, B = magnetic field.
- Thermoelectric: S = Seebeck coefficient, Π = Peltier coefficient, κ = thermal conductivity.
- Dielectric: P = polarization, χ = susceptibility, ε = dielectric constant, ε_0 = vacuum permittivity.
- Ferroelectric: P_s = spontaneous polarization, T_c = Curie temperature, E_c = coercive field.
- Semiconductor: E_g = band gap, E_c = conduction band edge, E_v = valence band edge, E_F = Fermi level, n = electron concentration, p = hole concentration, N_D = donor concentration, N_A = acceptor concentration.
- Magnetic: M = magnetization, H = magnetic field, B = magnetic induction, χ_m = magnetic susceptibility, T_c = Curie temperature, θ = Curie–Weiss temperature, J = exchange constant, D = spin-wave stiffness.
- Defects: E_f = formation energy, c = equilibrium concentration, b = Burgers vector, ρ_d = dislocation density.
- Constants: ħ = 1.054571817×10⁻³⁴ J·s (exact), k_B = 1.380649×10⁻²³ J/K (exact), e = 1.602176634×10⁻¹⁹ C (exact), m_e = 9.1093837015×10⁻³¹ kg (CODATA 2022), ε_0 = 8.8541878128×10⁻¹² F/m (CODATA 2022), μ_0 = 1.25663706212×10⁻⁶ N/A² (CODATA 2022), μ_B = 9.2740100783×10⁻²⁴ J/T (CODATA 2022).
- Units: SI throughout; eV for energies in semiconductor/solid-state contexts; Å for lattice constants; cm⁻¹ for phonon frequencies where spectroscopists use it.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D26 Condensed Matter Physics | D26 owns many-body theory, strongly correlated systems, topological phases, quantum Hall effects, quantum spin liquids, unconventional superconductivity, Fermi liquid theory, Kondo effect, heavy fermions. D27 owns crystal-specific physics: band theory of specific materials, phonons, defects, semiconductors, dielectrics, magnetism in solids at the band/Heisenberg level. D26 treats band theory only as a tool for many-body/topological work. |
| D28 Materials Physics | D28 owns materials synthesis, characterization methods detail, structure–property engineering, ceramics, polymers, composites, high-entropy materials, materials databases. D27 owns the physics mechanisms underlying material properties. |
| D29 Superconductivity & Superfluidity | D29 owns deep superconductivity theory: BCS details, Eliashberg, unconventional pairing, cuprates, pnictides, heavy-fermion superconductors, superfluid helium, ultracold Fermi gases, applications. D27 covers superconductors only as a transport/materials phenomenon at introductory level (Meissner effect, critical temperature, critical field, penetration depth). |
| D30 Nanophysics & Mesoscopic Physics | D30 owns quantum dots, nanowires, molecular electronics, mesoscopic transport, Coulomb blockade, quantum chaos in nanostructures, moiré band engineering. D27 covers bulk solid-state physics; nanoscale quantum effects → D30. |
| D45 Accelerator Physics | D45 owns beam dynamics, RF systems, magnets, beam diagnostics, colliders, synchrotron radiation, free-electron lasers. D27 covers the solid-state physics of accelerator materials (radiation damage, superconducting magnets physics level). |
| D20 Quantum Mechanics | D20 owns Hilbert-space QM, identical particles, basic scattering. D27 uses QM as a tool for band structure and lattice dynamics. |
| D07 Statistical Mechanics | D07 owns ensembles, partition functions, Boltzmann transport foundations, fluctuation–dissipation. D27 uses these as tools for carrier statistics and phonon statistics. |
| D11 Electromagnetism | D11 owns Maxwell's equations, boundary conditions, multipoles. D27 applies EM to solids: dielectric response, optical properties, plasma frequency. |
| D16 Special Relativity | D16 owns SR kinematics/dynamics. D27 uses SR for relativistic corrections in band structure and spin–orbit coupling. |
| D13 Electronics & Circuit Physics | D13 owns semiconductor device physics, analog/digital electronics, circuit theory. D27 owns the physics of semiconductors; device engineering → D13. |
| D41 Experimental Physics | D41 owns generic instrumentation, cryogenics, detectors, vacuum technology. D27 owns the physics of solid-state measurements (X-ray diffraction, transport, optical spectroscopy). |
| D42 Computational Physics | D42 owns numerical methods, DFT algorithms, pseudopotential generation, HPC. D27 describes what band-structure calculations compute. |
| D44 AMO Experimental Physics | D44 owns laser cooling, atom interferometry, trapped ions, optical clocks. D27 owns solid-state lasers and optoelectronics physics. |
| D39 Chemical Physics | D39 owns reaction dynamics, spectroscopy, chemical bonding physics. D27 owns solid-state spectroscopy (X-ray, neutron, optical) and bonding in crystals. |
| D50 Emergent Physics | D50 owns general emergence philosophy. D27 documents crystal-specific emergence (band structure, phonons, ferroelectricity). |

## 7. Key figures and canonical contributions (verified)

### 7a. Historical timeline (for Part 2)

- **1669 Steno** — law of constancy of interfacial angles; foundation of crystallography.
- **1784 Haüy** — theory of crystal structure from integral molecules; identified 6 crystal systems.
- **1826 Brewster** — optical properties of crystals; polarization.
- **1830 Faraday** — discovers electromagnetic induction; later discovers magneto-optical effects.
- **1833 Pouillet** — first measurements of thermal conductivity of metals.
- **1845 Faraday** — discovers Faraday rotation (magneto-optical effect).
- **1857 Clausius** — kinetic theory of gases applied to solids; Clausius–Mossotti relation precursor.
- **1879 Boltzmann** — statistical mechanics foundations.
- **1895 Röntgen** — discovers X-rays; enables X-ray diffraction.
- **1905 Einstein** — explains photoelectric effect; Brownian motion; special relativity.
- **1908–1913 Bragg, W.H.; Bragg, W.L.; Laue; Friedrich; Knipping** — X-ray diffraction of crystals; Bragg's law; Laue spots.
- **1912 Bragg, W.H.** — X-ray crystallography of NaCl, diamond, zinc blende.
- **1913–1916 Debye** — theory of specific heat; predicts T³ law at low T.
- **1916–1918 Born, von Kármán** — lattice dynamics; phonons as quantized lattice vibrations.
- **1923 de Broglie** — wave-particle duality; matter waves.
- **1924–1926 Bose, Einstein, Fermi, Dirac** — quantum statistics; Bose–Einstein and Fermi–Dirac distributions.
- **1925 Pauli** — exclusion principle; explains periodic table.
- **1926 Schrödinger** — wave mechanics; predicts hydrogen atom spectrum.
- **1927 Heisenberg** — uncertainty principle; matrix mechanics.
- **1928 Bloch** — Bloch theorem for electrons in periodic potentials; foundation of band theory.
- **1929–1931 Wilson** — band theory of metals and insulators; explains conductors, semiconductors, insulators.
- **1930 de Haas & van Alphen** — quantum oscillations; Fermi surface measurement.
- **1931 Peierls** — predicts Peierls distortion; instability of 1D metals.
- **1932 Sommerfeld & Bethe** — solid-state physics as a discipline; *Elektronentheorie der Metalle*.
- **1933-1934 Bloch** — electron dynamics in crystals; magnetic breakdown.
- **1934 Mott** — exciton concept; explains color of alkali halides.
- **1935 Landau** — theory of phase transitions; Landau theory.
- **1936-1937 Landau & Lifshitz** — *Theory of the Elasticity of Crystals and Liquid Crystals*.
- **1937 Peierls** — *Quantum Theory of Solids*; comprehensive solid-state text.
- **1940s-1950s** — development of semiconductor physics; transistor invention (1947 Bardeen, Brattain, Shockley).
- **1950s-1960s** — band structure calculations; pseudopotential method; APW method.
- **1958-1965** — development of DFT (Hohenberg–Kohn 1964, Kohn–Sham 1965).
- **1960s-1970s** — surface physics; LEED; Auger spectroscopy; STM (1981 Binnig & Rohrer).
- **1970s-1980s** — high-Tc superconductivity (1986 Bednorz & Müller); graphene isolation (2004 Novoselov & Geim).
- **1990s-2000s** — topological insulators; quantum Hall effects; 2D materials.
- **2010s-2020s** — twisted bilayer graphene; moiré materials; quantum materials by design.

### 7b. Canonical contributions index (for Part 3/6)

- **Steno 1669** — law of constancy of interfacial angles.
- **Haüy 1784** — crystal structure theory; 6 crystal systems.
- **Bragg 1912** — X-ray crystallography; Bragg's law.
- **Laue 1912** — X-ray diffraction discovery.
- **Debye 1912** — specific heat theory; T³ law.
- **Born & von Kármán 1912** — lattice dynamics; phonons.
- **Bloch 1928** — Bloch theorem; band theory foundation.
- **Wilson 1929–1931** — band theory of metals and insulators.
- **Sommerfeld & Bethe 1933** — *Elektronentheorie der Metalle*.
- **Pauli 1925** — exclusion principle; explains periodic table.
- **Peierls 1931** — Peierls distortion; 1D metal instability.
- **Mott 1934** — exciton; color of alkali halides.
- **Landau 1937** — Landau theory of phase transitions.
- **Landau & Lifshitz 1937** — elasticity of crystals.
- **Bardeen, Brattain, Shockley 1947** — transistor invention (Nobel 1956).
- **Shockley 1949** — junction transistor theory; p–n junction physics.
- **Kohn & Sham 1965** — density-functional theory.
- **Hohenberg & Kohn 1964** — DFT foundations.
- **Binnig & Rohrer 1981** — scanning tunneling microscope (Nobel 1986).
- **Novoselov & Geim 2004** — graphene isolation (Nobel 2010).
- **Bednorz & Müller 1986** — high-Tc superconductivity (Nobel 1987).

## 8. Landmark experiments/evidence

- X-ray diffraction of NaCl (Bragg 1912); diamond and zinc blende structures.
- Laue diffraction patterns (Friedrich, Knipping, Laue 1912).
- Debye's T³ specific heat law; Einstein's T³ model for diamond.
- Quantum oscillations: de Haas–van Alphen (1930), Shubnikov–de Haas (1930).
- Cyclotron resonance measurements (Dresselhaus, Kaplan, Parsons 1955).
- Hall effect measurements in metals and semiconductors.
- Semiconductor transport: mobility, resistivity, Hall coefficient vs temperature.
- Thermal conductivity of metals and insulators; Wiedemann–Franz law verification.
- Dielectric constant measurements; Clausius–Mossotti relation verification.
- Ferroelectric hysteresis loops; Curie–Weiss law in ferroelectrics.
- Magnetic susceptibility measurements: Curie law, Curie–Weiss law, Pauli paramagnetism.
- Neutron diffraction of antiferromagnets (Shull 1949).
- Inelastic neutron scattering of phonons and magnons.
- Electron diffraction: LEED, RHEED, TEM.
- Auger electron spectroscopy; X-ray photoelectron spectroscopy (XPS).
- STM/STS imaging of surfaces and surface states.
- ARPES measurements of band structure.
- Optical spectroscopy: reflectivity, absorption, photoluminescence, Raman.
- Transport measurements in extreme conditions: high magnetic fields, high pressure, low temperature.
- Semiconductor device characterization: I–V curves, C–V curves, Hall measurements.
- Superconducting transition measurements: resistivity, Meissner effect, critical field.

## 9. Research literature (primary anchors)

Tier-1 primary papers: Steno 1669; Haüy 1784; Bragg 1912; Laue 1912; Debye 1912; Born & von Kármán 1912; Bloch 1928; Wilson 1929–1931; Sommerfeld & Bethe 1933; Pauli 1925; Peierls 1931; Mott 1934; Landau 1937; Bardeen, Brattain, Shockley 1947; Shockley 1949; Hohenberg & Kohn 1964; Kohn & Sham 1965; Binnig & Rohrer 1981; Novoselov & Geim 2004; Bednorz & Müller 1986.

Tier-2 texts: Kittel *Introduction to Solid State Physics*; Ashcroft & Mermin *Solid State Physics*; Ziman *Principles of the Theory of Solids*; Callaway *Quantum Theory of the Solid State*; Harrison *Electronic Structure and the Properties of Solids*; Phillips *Advanced Solid State Physics*; Marder *Condensed Matter Physics*; Simon *The Oxford Solid State Basics*; Blundell *Magnetism in Condensed Matter*; Kittel *Quantum Theory of Solids*; Seitz *The Modern Theory of Solids*; Born & Huang *Dynamical Theory of Crystal Lattices*; Maradudin, Montroll, Weiss, Ipatova *Theory of Lattice Dynamics in the Harmonic Approximation*; Ziman *Electrons and Phonons*; Ziman *Principles of the Theory of Solids*; Hook & Hall *Solid State Physics*; Ibach & Lüth *Solid-State Physics: An Introduction to Principles of Materials Science*; Myers *Kinetics of Materials*; Nye *Physical Properties of Crystals*; Nye *Physical Properties of Crystals*; Lines & Glass *Principles and Applications of Ferroelectrics and Related Materials*; Rabe, Ahn, Triscone *Physics of Ferroelectrics*; Kittel *Introduction to Solid State Physics*; Sze *Physics of Semiconductor Devices* (physics level); Streetman & Banerjee *Solid State Electronic Devices* (physics level); Smith *Semiconductors*; Pierret *Semiconductor Device Fundamentals* (physics level); Blakemore *Semiconductor Statistics*; Lundstrom *Fundamentals of Carrier Transport*; Seeger *Semiconductor Physics*; Cardona & Peter *Fundamentals of Semiconductors*; Yu & Cardona *Fundamentals of Semiconductors*; Madelung *Semiconductors: Data Handbook*; look up specific references.

Tier-3 reviews/databases: CODATA 2022 constants; Materials Project; AFLOW; NOMAD; INSPIRE-HEP; ICDD PDF database; ICSD database; Landolt-Börnstein; CRC Handbook; NIST databases; arXiv cond-mat.

Tier-4 historical: Nobel lectures (Bragg 1915, Born 1954, Bardeen/Brattain/Shockley 1956, Shockley 1956, Binnig/Rohrer 1986, Novoselov/Geim 2010, Bednorz/Müller 1987); archive.org historical texts.

## 10. Known pitfalls to avoid

- Drude model quantitatively wrong (wrong specific heat, mean free path paradox) — present as historical stepping stone.
- Bloch theorem requires periodic potential; amorphous solids and surfaces violate it.
- Band theory is a single-particle approximation; electron–electron interactions can qualitatively change the picture (→ D26).
- Effective mass is a tensor, not a scalar; sign depends on band curvature.
- Fermi surface is a surface in k-space, not real space; de Haas–van Alphen measures extremal cross-sectional areas.
- Hall coefficient sign does not always indicate carrier type in multi-band systems.
- Matthiessen's rule is approximate; fails when scattering mechanisms are coupled.
- Wiedemann–Franz law holds only at low T and for elastic scattering; fails for inelastic scattering.
- Clausius–Mossotti relation assumes spherical cavities; fails for anisotropic crystals.
- Ferroelectricity requires broken inversion symmetry; not all polar materials are ferroelectric.
- Curie–Weiss law is mean-field; fails near T_c due to fluctuations.
- Semiconductor band gap is temperature-dependent; don't use 300 K values at other temperatures.
- p–n junction physics requires careful treatment of depletion approximation; real junctions have non-idealities.
- Magnetic domains are not always simple; domain walls can be complex.
- Spin waves are not exact; magnon–magnon interactions matter at high T.
- Superconductors are perfect diamagnets, not perfect conductors; Meissner effect is distinct.
- Phonon dispersion requires anharmonic corrections at high T; harmonic approximation fails.
- Thermal conductivity of insulators is limited by anharmonic scattering and boundaries.
- Surface states can dominate transport in nanostructures; bulk band structure may not apply.
- Dislocation density affects mechanical properties; don't confuse with point defect concentration.
- Grain boundaries scatter carriers; polycrystalline vs single-crystal properties differ.
- Amorphous solids lack long-range order; band theory doesn't apply directly.
- Quasicrystals have forbidden rotational symmetry; not periodic crystals.
- Topological insulators are not covered here; → D26.
- Strongly correlated electron systems are not covered here; → D26.
- Mesoscopic transport is not covered here; → D30.
- Superconductivity deep theory is not covered here; → D29.
- Materials engineering (synthesis, processing) is not covered here; → D28.
- Accelerator physics is not covered here; → D45.

## 11. Evidence-level conventions

Following the corpus standard (MASTER_DIRECTIVE §7, STANDARDS_ADDENDUM §S2):

- **Level A** — Established physical laws and highly confirmed findings (e.g., Bloch theorem, Bragg's law, Pauli exclusion principle, Fermi–Dirac statistics, Maxwell's equations in matter).
- **Level B** — Strongly supported theories and models with extensive experimental evidence (e.g., band theory of solids, phonon theory, Boltzmann transport, semiconductor physics, ferroelectricity).
- **Level C** — Well-supported models with known limitations or restricted domains of validity (e.g., Drude model, nearly-free electron model, tight-binding model, Clausius–Mossotti relation, Curie–Weiss law, relaxation-time approximation).
- **Level D** — Active theoretical frameworks or research hypotheses with partial evidence (e.g., exciton condensation, certain surface reconstructions, topological surface states in specific materials).
- **Level E** — Speculative proposals, conjectures, and unverified interpretations.

Source classes per STANDARDS_ADDENDUM §S2:
- Established law: authoritative textbook and/or primary source.
- Experimental finding: original experiment or collaboration paper.
- Numerical constant: CODATA/BIPM.
- Historical discovery: primary historical source or reliable scholarly history.
- Current research: recent peer-reviewed literature (record cutoff date).
- Speculative theory: explicitly identified unconfirmed status (Level D/E).

## 12. Leaf-topic map (50–100 leaves)

The following leaf topics form the atomic units of the treatise. Each leaf will be developed to monograph depth in the appropriate part.

**Crystal structure & symmetry (8 leaves)**
1. Bravais lattices (14 classes)
2. Point groups (32)
3. Space groups (230)
4. Crystal systems (7)
5. Reciprocal lattice and Brillouin zones
6. Lattice with basis
7. Crystal growth methods (physics level)
8. X-ray crystallography (Bragg's law, structure determination)

**Lattice dynamics & phonons (10 leaves)**
9. Harmonic approximation
10. Dynamical matrix and normal modes
11. Phonon dispersion relations
12. Acoustic and optical phonons
13. Density of states
14. Debye model
15. Einstein model
16. Specific heat of solids
17. Thermal expansion
18. Anharmonic effects and phonon–phonon scattering

**Electronic structure (12 leaves)**
19. Bloch theorem
20. Bloch waves and crystal momentum
21. Nearly-free electron model
22. Tight-binding model
23. Empty-lattice approximation
24. Brillouin zone integration
25. Band structure calculations
26. Effective mass tensor
27. Group velocity and density of states
28. Fermi surfaces
29. Pseudopotentials
30. Density-functional theory for band structures

**Defects & disorder (10 leaves)**
31. Point defects (vacancies, interstitials, substitutionals)
32. Frenkel and Schottky defects
33. Defect thermodynamics and formation energy
34. Dislocations (edge, screw, mixed)
35. Grain boundaries and stacking faults
36. Surface structure and reconstruction
37. Surface states and surface bands
38. Impurity levels in semiconductors
39. Alloy scattering and disorder
40. Metal–insulator transitions at band level

**Transport (12 leaves)**
41. Drude model
42. Boltzmann transport equation
43. Relaxation-time approximation
44. Electrical conductivity
45. Carrier mobility
46. Hall effect
47. Magnetoresistance
48. Thermoelectric effects (Seebeck, Peltier, Thomson)
49. Thermal conductivity
50. Wiedemann–Franz law
51. Scattering mechanisms (phonon, impurity, alloy, boundary)
52. Cyclotron resonance and plasma frequency

**Dielectrics & ferroelectrics (8 leaves)**
53. Dielectric response and polarization
54. Susceptibility and dielectric constant
55. Clausius–Mossotti relation
56. Lorentz local field
57. Electronic, ionic, and orientational polarization
58. Optical phonons and Reststrahlen bands
59. Ferroelectricity and hysteresis
60. Piezoelectricity and pyroelectricity

**Semiconductors (10 leaves)**
61. Intrinsic semiconductors
62. Extrinsic semiconductors and doping
63. Carrier statistics (Fermi–Dirac)
64. p–n junctions
65. Heterojunctions and band alignment
66. Schottky barriers
67. Semiconductor lasers
68. Photoconductivity and photodiodes
69. Wide-bandgap semiconductors
70. Organic semiconductors

**Magnetism in solids (10 leaves)**
71. Local-moment magnetism (Heisenberg model)
72. Curie law and Curie–Weiss law
73. Itinerant magnetism (Stoner model)
74. Antiferromagnetism
75. Ferrimagnetism
76. Paramagnetism (Pauli, Landau, Van Vleck)
77. Magnetic domains and hysteresis
78. Exchange interactions (direct, superexchange, double exchange, RKKY)
79. Spin waves and magnons
80. Magnetic anisotropy

**Surfaces & interfaces (4 leaves)**
81. Surface energy and surface tension
82. Work function and electron affinity
83. Adsorption and catalysis (physics level)
84. Interfaces between solids (grain boundaries, heterojunctions, thin films)

**Optical properties (4 leaves)**
85. Interband transitions
86. Excitons
87. Plasma reflection
88. Color and optical absorption

**Thermal & mechanical properties (4 leaves)**
89. Specific heat (lattice + electronic)
90. Thermal expansion
91. Elastic constants and mechanical properties
92. Phase transitions in solids

**Amorphous & non-crystalline (3 leaves)**
93. Glasses and amorphous solids
94. Quasicrystals
95. Polymers (physics level)

**Low-dimensional materials (3 leaves)**
96. 2D materials (graphene, TMDs)
97. Van der Waals heterostructures
98. Layered materials physics

**Experimental techniques (4 leaves)**
99. X-ray diffraction and crystallography
100. Electron diffraction (LEED, RHEED, TEM)
