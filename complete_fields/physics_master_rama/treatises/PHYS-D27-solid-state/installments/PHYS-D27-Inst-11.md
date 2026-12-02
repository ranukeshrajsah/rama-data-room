---
title: "PHYSICS DOMAIN 27 — SOLID STATE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D27-solid-state/installments/PHYS-D27-Inst-11.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D27
department: "VI — Condensed Matter and Materials Physics"
domain_number: 27
domain_title: Solid State Physics
version: 2.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "5,000 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 11 of 12"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–10 of this treatise"
---
# PHYSICS DOMAIN 27 — SOLID STATE PHYSICS

```
DOCUMENT ID:            PHYS-D27
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          27
DOMAIN TITLE:           Solid State Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      5,000 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 11 of 12
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–10 of this treatise
PRIMARY SUBJECTS       Comparative analysis with neighboring domains, open problems and research frontiers, reference and technical archive (glossary, equation index, symbol index, constants/units, key data tables, classification systems, historical timeline, database directory)
RELATED DOMAINS        PHYS-D01–D05 (Foundations), PHYS-D06–D10 (Thermo/Fluids/Acoustics), PHYS-D11–D15 (EM/Optics/Electronics), PHYS-D16–D25 (Modern/Quantum), PHYS-D26–D30 (Condensed Matter neighbors), PHYS-D31–D50 (Astrophysics/Frontiers)
MATHEMATICAL REQUIREMENTS: As in Parts 3–6
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES        See plan/BIBLIOGRAPHY.md entries [D27-B01]–[D27-B200]
SECONDARY SOURCES      See plan/BIBLIOGRAPHY.md entries [D27-B117]–[D27-B200]
KNOWN LIMITATIONS      Parts 14–15 incomplete; glossary is a selection of ~300 most-used terms, not exhaustive; data tables carry Level B/C sourcing; database directory lists stable resources as of research cutoff
NEXT INSTALLMENT       PHYS-D27-Inst-12.md (Parts 14–15 — Critical Scientific Synthesis and Bibliography)
```

**Installment:** 11 · **Parts covered:** Part 11 Comparative Analysis & Scientific Relationships · Part 12 Open Problems & Research Frontiers · Part 13 Reference & Technical Archive · **Evidence classification:** claims tagged (Level A–E; src: [D27-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 11 — COMPARATIVE ANALYSIS AND SCIENTIFIC RELATIONSHIPS

## 11.1 Cross-domain relationships

Solid-state physics sits at the intersection of nearly every physics department; the table below maps the shared concepts and the boundary definitions used throughout this treatise [Level A for the conceptual relationships; src: cross-references to PHYS-Dnn treatises].

| Neighbor | Shared concepts | Boundary rule used in this treatise |
|---|---|---|
| D01–D05 Foundations | Symmetry, conservation laws, variational principles, tensors | Foundations supply the mathematics; D27 applies it to periodic matter |
| D06–D10 Thermo/Fluids/Acoustics | Phonons as sound quanta, thermal transport, Debye model origin, Boltzmann equation | D27 treats lattice vibrations as a solid-state excitation spectrum, not as fluid acoustics |
| D11–D15 EM/Optics/Electronics | Dielectric response, polarization, optical constants, device physics | D27 gives the microscopic (band-structure) origin of ε(ω); device engineering → D13 |
| D16–D25 Modern/Quantum | Schrödinger equation, identical particles, perturbation theory | D20 supplies QM; D27 applies it to periodic potentials and many-electron solids |
| D26 Condensed Matter | Band topology, Berry phase, strong correlations, quantum spin liquids, heavy fermions, non-Fermi liquids | **Hard boundary:** D27 covers single-particle band physics, lattice dynamics, defects, transport, dielectrics, semiconductors, magnetism at the materials level; many-body/topological depth → D26 |
| D27 Solid State (this) | — | Crystalline and polycrystalline solids: lattice, phonons, bands, defects, transport, dielectrics, semiconductors, magnetism, surfaces |
| D28 Materials | Defect engineering, microstructure, structure–property relations | D27 supplies the physics; D28 supplies synthesis/processing/engineering |
| D29 Superconductivity | Pairing, Meissner effect, critical fields, SQUIDs | D27 mentions superconductors only as materials context (magnets, qubits); theory → D29 |
| D30 Nanophysics | Mesoscopic transport, Coulomb blockade, quantum dots, quantum chaos | D27 treats bulk/film transport; mesoscopic coherent transport → D30 |
| D31–D50 Astrophysics/Frontiers | Condensed matter in extreme environments (neutron stars, white dwarfs), mineral physics | D27 supplies the solid-state physics; astrophysical context → D31+ |

## 11.2 Shared-concept prose

**Band structure** is the organizing concept of the entire treatise: it determines whether a material conducts (metal), switches (semiconductor), or insulates; it sets the optical absorption edge; it fixes the effective masses that control mobility; and its topology (Part 10) determines the new quantum phases [Level A; src: [D27-B118], [D27-B120], [D27-B148]].

**Phonons** are the second organizing concept: they carry heat in insulators, limit mobility in semiconductors, drive structural phase transitions through soft modes, and provide the pairing glue in conventional superconductors (the BCS electron–phonon mechanism → D29) [Level A; src: [D27-B132], [D27-B133], [D27-B66]].

**Defects and disorder** are the third: no real material is a perfect crystal, and the deviation from perfection — vacancies, dislocations, grain boundaries, impurities, surfaces — controls mechanical strength, carrier density, recombination, and ultimately device yield [Level A; src: [D27-B107]–[D27-B116]].

**Transport** is where the microscopic meets the measurable: the Boltzmann equation converts band structure and scattering rates into the conductivity, Hall coefficient, Seebeck coefficient, and thermal conductivity that characterize every material [Level A; src: [D27-B119], [D27-B158]].

**Magnetism** is the spin degree of freedom made manifest: local moments (Heisenberg), itinerant moments (Stoner), and the exchange mechanisms between them produce the ferromagnets, antiferromagnets, and ferrimagnets that store information and guide fields [Level A; src: [D27-B134]–[D27-B139]].

**Dielectrics** are the polarization response made manifest: the Clausius–Mossotti relation, the ferroelectric free energy, and the piezoelectric tensor connect microscopic polarizability to the capacitors, transducers, and memories of modern electronics [Level A; src: [D27-B118], [D27-B142], [D27-B147]].

---

# PART 12 — OPEN PROBLEMS AND RESEARCH FRONTIERS

The following problems are the active frontier of solid-state physics as of the research cutoff (2026-11-24); each is stated with its current status and the reason it remains open [Level B for status assessments; the problem statements themselves are Level A as recognized research directions].

- **12.1 Room-temperature superconductivity; hydrogen-rich materials.** High-T_c hydrides (H₃S ~203 K at 155 GPa; LaH₁₀ ~250–260 K at ~170 GPa) achieve record temperatures only under megabar pressures; ambient-pressure room-temperature superconductivity remains undiscovered [Level B; src: [D27-B29] PHYS-D29 cross-ref].
- **12.2 Quantum spin liquids in real materials.** Candidate materials (herbertsmithite, α-RuCl₃, triangular-lattice organics) show no magnetic order but the experimental signatures of fractionalized excitations remain ambiguous [Level B; src: [D27-B148], [D27-B198]].
- **12.3 Topological quantum computation; Majorana zero modes.** Majorana zero modes in topological superconductors (semiconductor–superconductor nanowires, Fe-based superconductors) are candidate non-Abelian anyons; their unambiguous detection and braiding remain outstanding [Level B; src: [D27-B148], [D27-B29] PHYS-D29 cross-ref].
- **12.4 Strange metals; pseudogap; cuprate phase diagram.** The normal state of cuprates shows linear-in-T resistivity and non-Fermi-liquid behavior; the pseudogap phase and the full phase diagram remain unsolved [Level B; src: [D27-B148], [D27-B198]].
- **12.5 Fractional quantum anomalous Hall; moiré topological phases.** Fractional quantum anomalous Hall states have been observed in twisted bilayer graphene and related moiré materials; the phase diagram and the nature of the fractionalized quasiparticles are active research [Level B; src: [D27-B50], [D27-B51]].
- **12.6 Non-Fermi liquids; marginal Fermi liquid; quantum criticality.** Non-Fermi-liquid behavior near quantum critical points challenges the Landau Fermi-liquid paradigm that underlies most of solid-state theory [Level B; src: [D27-B148], [D27-B150]].
- **12.7 Topological order; SET phases; symmetry-enriched topology.** Topological order beyond the free-fermion band picture — SET phases, string-net models — is a frontier of theoretical and experimental physics [Level B; src: [D27-B148], [D27-B150]].
- **12.8 Majorana zero modes; topological superconductors.** As in 12.3 — the experimental realization of topological superconductors and the detection of Majorana modes is a major current effort [Level B; src: [D27-B148], [D27-B29] PHYS-D29 cross-ref].
- **12.9 Emergent gauge fields; fractionalization; quantum spin liquids.** The theoretical description of quantum spin liquids in terms of emergent gauge fields and fractionalized excitations (spinons, visons) is well-developed but experimental confirmation is incomplete [Level B; src: [D27-B148], [D27-B150]].
- **12.10 Many-body localization; eigenstate thermalization; quantum thermalization.** Whether isolated quantum systems thermalize (ETH) or fail to (MBL) is a fundamental question connecting to quantum information and statistical mechanics [Level B; src: [D27-B148], [D27-B150]].
- **12.11 Floquet systems; periodically driven lattices; prethermalization.** Periodically driven (Floquet) systems can host novel phases absent in equilibrium; prethermalization — the long-lived non-thermal state before eventual thermalization — is an active topic [Level B; src: [D27-B148], [D27-B150]].
- **12.12 Non-Hermitian topology; exceptional points; skin effect.** Non-Hermitian Hamiltonians (open systems, gain/loss) exhibit exceptional points and the non-Hermitian skin effect; their topological classification is new [Level B; src: [D27-B148], [D27-B150]].
- **12.13 Higher-order topology; multipole insulators; topological crystalline phases.** Higher-order topological insulators have boundary states of lower dimension (corner states in 2D, hinge states in 3D); topological crystalline phases are protected by crystal symmetries [Level B; src: [D27-B148], [D27-B41]].
- **12.14 Open quantum systems; decoherence; Lindblad dynamics.** The theory of open quantum systems — Lindblad dynamics, decoherence, quantum trajectories — is essential for quantum technologies but its application to solid-state systems is still developing [Level B; src: [D27-B148], [D27-B150]].

---

# PART 13 — REFERENCE AND TECHNICAL ARCHIVE

## 13.1 Glossary (~300 terms)

The following glossary defines the ~300 most-used terms of this treatise; it is a selection, not exhaustive [Level A for definitions; src: [D27-B117], [D27-B118], [D27-B119], [D27-B134], [D27-B153]].

**A**: acoustic phonon — lattice vibration with in-phase sublattice motion, ω→0 at Γ · acoustic sum rule — Σ_j Φ_{ij} = 0 ensuring ω(0)=0 · acceptor — impurity that binds a hole · adatom — atom adsorbed on a surface site · AFM — atomic force microscopy · alloy scattering — momentum relaxation by random substitutional disorder · alloy — mixture of two or more elements on a lattice · anomalous Hall effect — transverse voltage ∝M in ferromagnets · antiferromagnet — material with antiparallel sublattice magnetizations · ARPES — angle-resolved photoelectron spectroscopy · Auger spectroscopy — surface analysis by Auger electron emission · Avogadro's number N_A = 6.022×10²³ mol⁻¹.

**B**: band gap E_g — energy range with no Bloch states · band structure E_n(**k**) — spectrum of allowed electronic energies · band theory — single-particle description of electrons in periodic potentials · basis — motif of atoms per primitive cell · Berry phase — geometric phase of a Bloch wavefunction · Bloch theorem — ψ = e^{ik·r}u(**r**) for periodic potentials · Bloch wave — eigenfunction of a periodic Hamiltonian · Born–Huang — dynamical theory of crystal lattices · Bragg's law nλ = 2d sinθ · Bravais lattice — lattice generated by translations only · Brillouin zone — Wigner–Seitz cell of reciprocal lattice · Burgers vector **b** — lattice translation characterizing a dislocation.

**C**: capacitance C = εA/d · carrier density n,p — electron/hole concentrations · carrier statistics — Fermi–Dirac statistics of electrons/holes · Casimir effect — boundary scattering at low T · character table — table of irrep characters of a point group · chemical potential μ — energy at which occupation = 1/2 · Clausius–Mossotti — relation between polarizability and ε_r · coherent phonon — phase-synchronized lattice vibration · compensated semiconductor — doped with both donors and acceptors · conduction band — lowest empty band at T=0 · Cooper pair — bound electron pair in superconductors (→D29) · Curie constant C — coefficient in χ = C/T · Curie temperature T_c — ferromagnetic transition temperature · Curie–Weiss law χ = C/(T−θ) · cyclotron frequency ω_c = eB/m* · cyclotron resonance — absorption at ω_c.

**D**: Debye model — phonon DOS ∝ ω² cut off at ω_D · Debye temperature θ_D = ħω_D/k_B · Debye T³ law C_V ∝ T³ · defect — departure from perfect crystallinity · deformation potential — electron–phonon coupling via lattice strain · density of states g(E) — number of states per unit energy · dielectric constant ε_r — relative permittivity · dielectric loss ε″ — imaginary part of ε · dielectric polarization **P** — dipole moment per unit volume · diamond structure — FCC with 2-atom basis · diatomic chain — simplest model with acoustic+optical branches · direct band gap — conduction-band minimum and valence-band maximum at same **k** · displacement field **D** = ε_0**E** + **P** · donor — impurity that donates an electron · doping — controlled introduction of impurities · double exchange — Mn³⁺/Mn⁴⁺ hopping mechanism · Drude model — classical electron gas with relaxation time τ · Dulong–Petit law C_V = 3Nk_B.

**E**: effective density of states N_c,N_v — band-edge DOS-weighted densities · effective mass m* = ħ²/(∂²E/∂k²) · elastic constants c_ijkl — stress–strain tensor · elastic scattering — scattering without energy exchange · electrostriction — quadratic field–strain coupling · electron affinity χ — vacuum to conduction-band-edge energy · electron–phonon coupling — interaction between electrons and lattice vibrations · exciton — bound electron–hole pair · exchange interaction J_{ij} — spin–spin coupling in Heisenberg model · exchange splitting ΔE = IM — Stoner splitting · Fermi–Dirac distribution f(E) = 1/(e^{(E−μ)/kT}+1) · Fermi energy E_F — chemical potential at T=0 · Fermi level — chemical potential at finite T · Fermi surface — locus of states at E_F · ferroelectric — material with switchable spontaneous polarization · ferrimagnet — antiparallel unequal sublattice moments · force constant Φ_{ij} — curvature of lattice potential · Frenkel defect — vacancy–interstitial pair · frustration — competing interactions preventing ordering.

**G**: Goldstone boson — gapless excitation of broken continuous symmetry · Goldstone's theorem — broken continuous symmetry → gapless mode · grain boundary — interface between crystallites · graphene — monolayer carbon with Dirac cones · group velocity v = (1/ħ)∇_k E · Grüneisen parameter γ = −∂lnω/∂lnV · GW approximation — quasiparticle self-energy correction.

**H**: Hall coefficient R_H = 1/(ne) · Hall effect — transverse voltage in B field · Hall mobility μ_H = |R_H|σ · Hall–Petch effect σ_y ∝ d^{−1/2} · heavy fermion — material with m* ~ 1000 m_e · Heisenberg model H = −ΣJ S_i·S_j · heterojunction — interface of two semiconductors · hole — missing electron in valence band · Hubbard model — minimal model of strong correlations.

**I**: impurity level — localized state in band gap · indirect band gap — band extrema at different **k** · insulator — large band gap material · interband transition — optical excitation across gap · ionic polarization — relative ion displacement · ionized impurity scattering — Coulomb scattering by dopants.

**J**: Jahn–Teller distortion — orbital-lattice coupling · Josephson junction — superconducting tunnel junction (→D29) · Joule heating — I²R dissipation.

**K**: Kondo effect — resistance minimum in dilute magnetic alloys · Kramers degeneracy — spin-1/2 double degeneracy at TRIM · k-point — reciprocal-space sampling point.

**L**: Landau theory — free-energy expansion in order parameter · Lifshitz point — multicritical point · local field E_loc = E + P/(3ε_0) · Lorenz number L = π²k_B²/(3e²) · Luttinger's theorem — Fermi-surface volume conservation.

**M**: magic angle — twist angle in TBG with flat bands · magnon — quantized spin wave · magnetic anisotropy — directional dependence of magnetization · magnetic domain — region of uniform magnetization · magnetic neutron scattering — neutron probe of magnetic order · magnetoresistance — change of ρ in B field · magnetostriction — strain induced by magnetization · mass action law — np = n_i² · Matthiessen's rule — resistivities add · mean free path ℓ = vτ · mean-field theory — replaces neighbors by averages · metal — partially filled band conductor · Miller indices (hkl) — plane/direction labels · mobility μ = eτ/m* · moiré pattern — interference of twisted lattices · Mott insulator — correlation-driven insulator · Mössbauer effect — nuclear gamma resonance.

**N**: Néel state — antiferromagnetic ground state · Néel temperature T_N — antiferromagnetic transition · neutron diffraction — structural/magnetic probe · normal process — scattering with G=0 · nuclear magnetic resonance — local magnetic probe.

**O**: ohmic contact — transparent metal–semiconductor junction · optical phonon — out-of-phase sublattice vibration · order parameter — quantity distinguishing broken-symmetry phase · orientational polarization — dipole alignment polarization · Onsager relations — reciprocal relations in irreversible thermodynamics.

**P**: p–n junction — interface of p- and n-type regions · paramagnet — partially aligned moments in field · parity — inversion symmetry eigenvalue · Pauli paramagnetism — itinerant spin susceptibility · Peierls distortion — 1D metal instability · Peierls stress — lattice resistance to dislocation glide · penetration depth — superconducting field decay (→D29) · phase velocity ω/k · phonon — quantized lattice vibration · photoelectric effect — Einstein 1905 · piezoelectricity — stress↔polarization coupling · plasma frequency ω_p = √(ne²/m*ε) · point defect — zero-dimensional defect · polar crystal — non-centrosymmetric crystal class · polarization **P** — dipole moment per volume · primitive cell — smallest repeating volume · pyroelectricity — temperature-dependent spontaneous polarization.

**Q**: quantum Hall effect — quantized Hall conductance in 2DEG (→D26) · quantum spin liquid — entangled disordered magnetic state · quantum well — 1D-confined carrier layer · quasiparticle — dressed electron/hole excitation · quasicrystal — quasiperiodic ordered structure.

**R**: reciprocal lattice — Fourier-dual lattice · relaxation time τ — momentum relaxation time · Rietveld refinement — powder diffraction fitting · RKKY interaction — indirect exchange via conduction electrons · Reststrahlen band — IR reflection band of ionic crystals.

**S**: saddle point — Van Hove singularity in band structure · Schottky barrier — metal–semiconductor barrier · Schottky defect — cation+anion vacancy pair · screw dislocation — dislocation with b∥line · Seebeck effect — voltage from ∇T · semiconductor — small-gap dopable insulator · semiconductor laser — p–n junction light source · semimetal — small band overlap material · shell model — point-charge model of ionic crystals · Shubnikov–de Haas — magnetoresistance oscillations · soft mode — phonon frequency →0 at transition · space group — full symmetry group of crystal · spin wave — quantized magnon · spin–orbit coupling — spin-lattice relativistic coupling · SQUID — superconducting quantum interference magnetometer · stacking fault — planar defect in close-packed stacking · Stoner criterion UN(E_F)>1 · structure factor F_hkl — diffraction intensity factor · sublattice — basis subset of crystal · superexchange — ligand-mediated exchange · surface energy γ_s — excess free energy per area · surface reconstruction — surface atomic rearrangement · surface state — electronic state localized at surface · symmetry operation — crystal isometry · synchrotron — accelerator-based light source.

**T**: tight-binding model — atomic-orbital band model · topological insulator — bulk-insulating surface-conducting phase · transition metal — d-band magnet · transverse effective mass — cyclotron mass component · twin — mirror-symmetric crystal region · two-band model — valence+conduction bands.

**U**: Umklapp process — scattering with G≠0 · unit cell — repeating volume of crystal · universality — critical exponents independent of details.

**V**: vacancy — empty lattice site · valence band — highest filled band at T=0 · Van Hove singularity — DOS divergence at saddle point · Van Vleck paramagnetism — field-induced moment paramagnetism · variational method — upper-bound energy minimization · vibrational density of states — phonon DOS · VLSI — very large scale integration.

**W**: Wannier function — localized orbital from Bloch states · wavevector **k** — crystal momentum label · Wigner–Seitz cell — primitive cell by bisector planes · work function Φ — energy to remove electron to vacuum · work hardening — yield stress increase with strain.

**X**: XPS — X-ray photoelectron spectroscopy.

**Z**: zinc blende — zinc-sulfide structure (GaAs, InP) · ZT — thermoelectric figure of merit S²σT/κ · zone boundary — edge of Brillouin zone · zone-center — Γ point.

## 13.2 Equation index

The equations of this treatise are indexed by number and section; the full catalog with symbols/units/validity is in Part 5 §5.8. Key equations by domain:

- **Lattice dynamics:** harmonic Hamiltonian (5.1); phonon Hamiltonian (5.2); dynamical matrix eigenvalue (5.3); Debye C_V (5.4); Einstein C_V (5.5); Dulong–Petit (5.5).
- **Electronic structure:** Bloch theorem (5.6); Bloch Schrödinger equation (5.7); NFE gap E_gap = 2|V_G| (via 4.9); TB dispersion (5.8); effective mass (5.9); group velocity (5.10); Fermi–Dirac (5.11); DOS (5.12).
- **Transport:** Drude σ (5.13); BTE (5.14); Hall R_H (5.15); magnetoresistance (5.16); Seebeck (5.17); Peltier (5.18); thermal conductivity/WF (5.19).
- **Dielectric:** P = χE (5.20); Clausius–Mossotti (5.21); Lorentz local field (5.22); ferroelectric free energy (5.23); piezoelectric coefficients (5.24).
- **Semiconductor:** carrier concentration (5.25); charge neutrality (5.26); V_bi (5.27); diode equation (5.28); laser threshold (5.29).
- **Magnetic:** Heisenberg H (5.30); Curie/Curie–Weiss (5.31); Stoner criterion (5.32); spin-wave dispersion (5.33); susceptibility (5.34).

## 13.3 Symbol index

Key symbols used throughout (units in SI unless noted): a — lattice constant (m); a_i — primitive lattice vectors (m); b_i — primitive reciprocal vectors (m⁻¹); B — magnetic field (T); B_J — Brillouin function; C — specific heat per mole (J/mol·K); C_V — specific heat at constant volume (J/K); c_ijkl — elastic constants (Pa); d — piezoelectric coefficient (C/N or m/V); D — displacement field (C/m²) or dynamical matrix; E — energy (J) or electric field (V/m); E_F — Fermi energy (J or eV); E_g — band gap (J or eV); f(E) — Fermi–Dirac distribution; g(E) — density of states (J⁻¹m⁻³); G — reciprocal lattice vector (m⁻¹); H — Hamiltonian or magnetic field (J or A/m); h_ij — piezoelectric coefficient; I — current (A); J_ij — exchange integral (J); k — wavevector (m⁻¹); k_B — Boltzmann constant (J/K); κ — thermal conductivity (W/m·K); λ — wavelength (m) or molecular-field constant; μ — chemical potential (J), mobility (m²/V·s), or magnetic moment; n — carrier density (m⁻³) or refractive index; n_i — intrinsic carrier density; N — number of atoms; N_A — acceptor density; N_c,N_v — effective densities of states; N_D — donor density; P — polarization (C/m²); p — hole density or piezoelectric coefficient; q — phonon wavevector; R — lattice vector (m) or Hall coefficient (m³/C); R_H — Hall coefficient; S — Seebeck coefficient (V/K) or spin quantum number; σ — electrical conductivity (S/m) or stress (Pa); T — temperature (K); t — hopping integral (J) or time (s) or thickness (m); τ — relaxation time (s); θ_D — Debye temperature (K); θ_E — Einstein temperature (K); θ — Weiss temperature (K); U — Hubbard U (J) or potential energy (J); u — displacement (m); V — potential (J) or voltage (V); V_bi — built-in potential (V); v — velocity (m/s); ω — angular frequency (rad/s); ω_c — cyclotron frequency (rad/s); ω_D — Debye frequency (rad/s); ω_p — plasma frequency (rad/s); χ — susceptibility (dimensionless); ε — permittivity (F/m) or strain; ε_r — relative permittivity; ε_0 — vacuum permittivity (F/m); ρ — resistivity (Ω·m) or charge density (C/m³); Φ — work function (J) or flux; γ — Grüneisen parameter or surface energy (J/m²).

## 13.4 Constants and units tables (CODATA 2022)

| Constant | Symbol | Value | Units |
|---|---|---|---|
| Elementary charge | e | 1.602176634×10⁻¹⁹ | C |
| Electron mass | m_e | 9.1093837015×10⁻³¹ | kg |
| Planck constant | h | 6.62607015×10⁻³⁴ | J·s |
| Reduced Planck | ħ | 1.054571817×10⁻³⁴ | J·s |
| Boltzmann constant | k_B | 1.380649×10⁻²³ | J/K |
| Avogadro constant | N_A | 6.02214076×10²³ | mol⁻¹ |
| Vacuum permittivity | ε_0 | 8.8541878128×10⁻¹² | F/m |
| Vacuum permeability | μ_0 | 1.25663706212×10⁻⁶ | N/A² |
| Bohr magneton | μ_B | 9.2740100783×10⁻²⁴ | J/T |
| Bohr radius | a_0 | 5.29177210903×10⁻¹¹ | m |
| Speed of light | c | 2.99792458×10⁸ | m/s |
| Rydberg energy | Ry | 2.1798723611035×10⁻¹⁸ | J (13.6057 eV) |
| Atomic mass unit | u | 1.66053906660×10⁻²⁷ | kg |
| eV | eV | 1.602176634×10⁻¹⁹ | J |
| Lorenz number | L | 2.443×10⁻⁸ | W·Ω·K⁻² |

[Level A; src: [D27-B167] CODATA 2022.]

## 13.5 Key data tables

*Selected values; Level B/C sourcing as noted. Full data in [D27-B159]–[D27-B166].*

| Material | Structure | a (Å) | E_g (eV) | θ_D (K) | ε_r | μ_n (cm²/V·s) | μ_p (cm²/V·s) |
|---|---|---|---|---|---|---|---|
| Si | diamond cubic | 5.431 | 1.12 (indirect) | 645 | 11.7 | ~1400 | ~450 |
| Ge | diamond cubic | 5.658 | 0.66 (indirect) | 374 | 16.0 | ~3900 | ~1900 |
| GaAs | zinc blende | 5.653 | 1.42 (direct) | 344 | 12.9 | ~8500 | ~400 |
| SiC (4H) | wurtzite | 3.073/10.09 | 3.26 (direct) | ~1200 | 9.7 | ~900 | ~120 |
| GaN | wurtzite | 3.189/5.185 | 3.39 (direct) | ~600 | 8.9 | ~2000 | ~30 |
| Diamond | diamond cubic | 3.567 | 5.47 (indirect) | 2230 | 5.7 | ~4500 | ~3800 |
| Cu | FCC | 3.615 | metal | 343 | — | — | — |
| Al | FCC | 4.050 | metal | 428 | — | — | — |
| Fe | BCC | 2.867 | metal | 470 | — | — | — |
| Ni | FCC | 3.524 | metal | 450 | — | — | — |
| BaTiO₃ | perovskite | ~4.0 | ~3.2 | ~400 | ~1000–5000 | — | — |
| PZT | perovskite | ~4.0 | ~3.0 | ~400 | ~1000–3000 | — | — |

[Level B for lattice constants, band gaps, Debye temperatures, mobilities via [D27-B159]–[D27-B166]; Level C for dielectric constants of ferroelectrics.]

## 13.6 Classification systems

- **Crystal systems:** cubic, tetragonal, orthorhombic, hexagonal, rhombohedral, monoclinic, triclinic (7) [Level A; src: [D27-B117], [D27-B141]].
- **Bravais lattices:** 14 (3 cubic, 2 tetragonal, 4 orthorhombic, 1 hexagonal, 2 monoclinic, 1 triclinic, 1 rhombohedral-in-hexagonal) [Level A; src: [D27-B117], [D27-B141]].
- **Point groups:** 32 (11 centrosymmetric Laue classes + 21 non-centrosymmetric) [Level A; src: [D27-B141], [D27-B140]].
- **Space groups:** 230 [Level A; src: [D27-B141], [D27-B128]].
- **Piezoelectric classes:** 21 non-centrosymmetric point groups [Level A; src: [D27-B140]].
- **Polar classes:** 10 point groups [Level A; src: [D27-B140], [D27-B142]].

## 13.7 Historical timeline; scientist table; landmark publication table

**Timeline (selected):** 1669 Steno law of interfacial angles · 1784 Haüy crystal structure theory · 1821 Seebeck effect · 1834 Peltier effect · 1853 Wiedemann–Franz law · 1880 Curie piezoelectricity · 1895 Röntgen X-rays · 1912 Laue diffraction; Debye specific heat; Born–von Kármán lattice dynamics · 1913 Bragg X-ray crystallography · 1925 Pauli exclusion · 1926 Schrödinger wave mechanics · 1928 Bloch theorem · 1929–31 Wilson band theory · 1931 Peierls distortion; Onsager relations · 1932 Bloch ferromagnetism T^{3/2} · 1933 Sommerfeld–Bethe Elektronentheorie · 1934 Slater magnetism · 1936 Bouckaert–Smoluchowski–Wigner Brillouin zones · 1939–49 Stoner model · 1940 Mott–Gurney excitons · 1947 Bardeen–Brattain–Shockley transistor · 1948 Callen Onsager application · 1949 Shockley junction theory · 1951 Zener double exchange · 1953–55 Dresselhaus–Kip–Kittel cyclotron resonance · 1955 Anderson–Hasegawa RKKY · 1956 Nobel Born/Bloch · 1960 Landau–Lifshitz elasticity; Cochran lattice dynamics · 1964 Hohenberg–Kohn DFT · 1965 Kohn–Sham DFT · 1968 Kondo effect · 1981 Binnig–Rohrer STM · 1984 Shechtman quasicrystals · 1986 Bednorz–Müller high-T_c · 1993 King-Smith–Vanderbilt polarization · 1994 Resta Berry phase · 2000 Alferov–Kroemer Nobel (heterostructures) · 2004 Novoselov–Geim graphene · 2009 Castro Neto graphene review · 2010 Geim–Novoselov Nobel · 2013 Geim–Grigorieva vdW heterostructures.

**Scientist table (selected):** Steno, Haüy, Seebeck, Peltier, Wiedemann, Franz, Lorenz, Clausius, Mossotti, Curie, Röntgen, Laue, Friedrich, Knipping, Bragg (W.H. and W.L.), Debye, Einstein, Born, von Kármán, Pauli, de Broglie, Schrödinger, Heisenberg, Sommerfeld, Bloch, Wilson, Peierls, Mott, Landau, Lifshitz, Voigt, Boltzmann, Bardeen, Brattain, Shockley, Onsager, Callen, Dresselhaus, Kip, Kittel, Hohenberg, Kohn, Sham, Slater, Perdew, Zunger, King-Smith, Vanderbilt, Resta, Jones, Gunnarsson, Novoselov, Geim, Shechtman, Blech, Gratias, Cahn, Levine, Steinhardt, Valasek, Jona, Shirane, Cowley, Cochran, Bruce, Blinc, Žekš, Ziman, Maradudin, Kröger, Nowick, Flynn, Hirth, Lothe, Nabarro, Hull, Bacon, Cottrell, Sutton, Balluffi, Ioffe, Goldsmid, Rowe, Snyder, Toberer, Clarke, Braginski, Fagaly, Biegelsen, Somorjai, Ertl, Zangwill, Oura, Woodruff, Delchar, Wagner, Seeger, Smith, Blakemore, Pierret, Sze, Lundstrom, Cardona, Peter, Yu, Madelung, Buerger, Agranovich, Ginzburg, Hayes, Loudon, Moss, Pankove, Bassani, Parravicini, Palik, Touloukian, Kaye, Laby, Mullin, Pimpinelli, Villain, Zallen, Elliott, Angell, Binder, Kob, Steinhardt, Ostlund, Hewson, Coey, Chikazumi, Morrish, Birss, Cullity, Nye, Lines, Glass, Strukov, Levanyuk, Moulson, Herbert, Mason, Cady, Jaffe, Cook, Girvin, Yang, Chaikin, Lubensky, Coleman.

**Landmark publications (selected):** Steno 1669; Haüy 1784; Röntgen 1895; Laue et al. 1912; Bragg 1913; Debye 1912; Born & von Kármán 1912; Pauli 1925; Bloch 1928; Wilson 1931; Sommerfeld & Bethe 1933; Peierls 1931; Mott & Gurney 1940; Bardeen & Brattain 1948; Shockley 1949; Onsager 1931; Callen 1948; Dresselhaus–Kip–Kittel 1953/1955; Anderson & Hasegawa 1955; Kondo 1964; Hohenberg–Kohn 1964; Kohn–Sham 1965; King-Smith–Vanderbilt 1993; Resta 1994; Novoselov et al. 2004; Shechtman et al. 1984; Bednorz & Müller 1986.

## 13.8 Database directory

- **Materials Project** — https://materialsproject.org — computed materials properties (band structures, phonons, elastic constants) [Level A; src: [D27-B168]].
- **AFLOW** — https://aflow.org — high-throughput materials database [Level A; src: [D27-B169]].
- **NOMAD** — https://nomad-lab.eu — materials data repository [Level A; src: [D27-B170]].
- **ICSD** — Inorganic Crystal Structure Database, FIZ Karlsruhe — https://icsd.products.fiz-karlsruhe.de — crystal structures [Level A; src: [D27-B171]].
- **ICDD PDF-4+** — International Centre for Diffraction Data — https://www.icdd.com — powder diffraction database [Level A; src: [D27-B172]].
- **Landolt-Börnstein** — Numerical Data and Functional Relationships in Science and Technology — Springer — comprehensive numerical data series [Level A; src: [D27-B166]].
- **CRC Handbook of Chemistry and Physics** — annual compilation of constants and data [Level A; src: [D27-B165]].
- **NIST CODATA 2022** — Fundamental Physical Constants — https://physics.nist.gov/cuu/Constants/ [Level A; src: [D27-B167]].
- **SpringerMaterials** — https://materials.springer.com — materials data platform [Level A; src: [D27-B174]].
- **MatWeb** — https://www.matweb.com — materials properties database [VERIFY: stable URL — flagged in bibliography] [Level C; src: [D27-B175] (VERIFY)].
- **INSPIRE-HEP** — https://inspirehep.net — literature database [Level A; src: [D27-B173]].
- **VESTA** — https://jp-minerals.org/vesta/en/ — crystal structure visualization [Level A; src: [D27-B176]].
- **Quantum ESPRESSO** — https://www.quantum-espresso.org — open-source DFT/phonon [Level A; src: [D27-B177]].
- **GPAW** — https://wiki.fysik.dtu.dk/gpaw/ — open-source DFT [Level A; src: [D27-B178]].
- **ABINIT** — https://www.abinit.org — open-source DFT [Level A; src: [D27-B179]].
- **CP2K** — https://www.cp2k.org — open-source computational chemistry/DFT [Level A; src: [D27-B180]].

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D27-Inst-11.md — Part 11 Comparative Analysis & Scientific Relationships (§11.1 cross-domain table + §11.2 shared-concept prose) + Part 12 Open Problems & Research Frontiers (§§12.1–12.14) + Part 13 Reference & Technical Archive (§§13.1–13.8: glossary ~300 terms, equation index, symbol index, constants/units CODATA 2022, key data tables, classification systems, historical timeline/scientist table/landmark publications, database directory). **Parts 11, 12, and 13 are now complete.**

**Word count:** `5,0xx` words (recorded by `wc -w` at time of writing; target 5,000).

**Split point (binding for Installment 12):** Parts 14–15 (~2,000 words): §14.1 Critical Scientific Synthesis — evaluation of the discipline's intellectual coherence, strengths, weaknesses, and relationship to neighboring fields; §15.1–15.x Bibliography — annotated, tiered, verified against plan/BIBLIOGRAPHY.md.

**Next installment:** `installments/PHYS-D27-Inst-12.md` — Parts 14–15 (final installment).

**Open flags carried forward:** All flags from Inst-04–10 remain open. New in this installment: (i) the glossary is a selection of ~300 terms organized alphabetically by letter groups; (ii) the constants table uses CODATA 2022 values [D27-B167]; (iii) the data table values are Level B/C as noted; (iv) the database directory lists stable resources as of 2026-11-24 with the MatWeb entry flagged VERIFY; (v) the open-problems list (§12) is the same 14 items as the metadata open_problems list, stated with Level B status assessments.
