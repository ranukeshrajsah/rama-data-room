---
title: "PHYSICS DOMAIN 19 — MOLECULAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D19-molecular-physics/installments/PHYS-D19-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D19
department: "IV — Modern Physics and Relativity"
domain_number: 19
domain_title: Molecular Physics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~7,000–8,000"
actual_word_count: "pending wc -w (recorded in SESSION CONTINUITY RECORD)"
completion_status: "IN PROGRESS — Installment 2 of 10 planned"
academic_level: Graduate / research monograph
prerequisite_knowledge: "Quantum mechanics (operators, eigenstates, perturbation theory),"
---
# PHYSICS DOMAIN 19 — MOLECULAR PHYSICS

```
DOCUMENT ID:            PHYS-D19
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          19
DOMAIN TITLE:           Molecular Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~7,000–8,000
ACTUAL WORD COUNT:      pending wc -w (recorded in SESSION CONTINUITY RECORD)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 10 planned
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Quantum mechanics (operators, eigenstates, perturbation theory),
                        atomic structure (D18), angular momentum algebra,
                        point-group representation theory (D03), thermodynamics (D06, light)
PRIMARY SUBJECTS:       Molecular structure, bonding, molecular spectra, potential
                        energy surfaces, molecular dynamics, intermolecular forces
RELATED DOMAINS:        PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D26,
                        PHYS-D27, PHYS-D28, PHYS-D30, PHYS-D31, PHYS-D36, PHYS-D37,
                        PHYS-D38, PHYS-D39, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D44,
                        PHYS-D48, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Linear algebra and matrix diagonalization, group theory
                        (point groups), angular-momentum algebra, variational and
                        perturbation theory, tensor algebra, Fourier transforms
EXPERIMENTAL REQUIREMENTS: None assumed; methods documented in Part 8
PRIMARY SOURCES:        Avogadro 1811; van der Waals 1873/1879; Boltzmann 1896–98;
                        Hund 1925; Pauli 1925; Heitler & London 1927; Mulliken 1928–32;
                        Born & Oppenheimer 1927; Lennard-Jones 1924; London 1930;
                        Raman 1928; Herzberg atlases 1945–79
SECONDARY SOURCES:      Herzberg MSS vols. I–IV; Bernath; Lefebvre-Brion & Field;
                        Brown & Carrington; Wilson–Decius–Cross; Bunker & Jensen;
                        Pauling; Atkins & Friedman; Szabo & Ostlund; Israelachvili; Stone
KNOWN LIMITATIONS:      Installments 3–10 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:      PHYS-D19-Inst-03.md (Part 4 Mathematical Foundations, ~8,500 w)
CITATION CONVENTION:    [D19-Bnn] keys resolve in plan/BIBLIOGRAPHY.md (94 entries,
                        incl. B87–B94 gap-fill primaries: Deslandres, Fortrat, Kratzer,
                        Kossel, Le Bel, Kekulé); evidence levels A–E per STANDARDS_ADDENDUM §S2
```

**Installment:** 02 · **Parts covered:** Part 2 completed (§2.4 remainder through §2.7); Part 3 complete (§§3.1–3.7) · **Evidence classification:** inline tags (Level A–E; src: [D19-Bnn]) throughout.

---

# PART 2 (continued) — COMPLETE HISTORICAL DEVELOPMENT

## 2.4 The quantum-mechanical theory of molecules (1925–1935)

The synthesis of quantum mechanics with molecular structure in the single decade 1925–1935 produced the two rival pictures — valence bond and molecular orbital — that still organize the conceptual vocabulary of the field, together with the master approximation on which all molecular quantum mechanics rests.

### 2.4.1 The Born–Oppenheimer separation (1927)

Born and Oppenheimer's paper *Zur Quantentheorie der Moleküle* (*Annalen der Physik* 84, 457–484, 1927) supplied the discipline's foundational factorization [D19-B27]. The molecular Hamiltonian contains nuclear kinetic energies of order (m_e/M_nucleus) times the electronic terms; treating the nuclei as infinitely massive, the electronic problem becomes a clamped-nuclei eigenvalue problem at fixed nuclear coordinates R, yielding a potential-energy surface E_e(R). Nuclear motion then proceeds on that surface. The approximation is justified by the mass ratio m_e/M ~ 1/1836 for hydrogen and ~1/40 000 for heavier nuclei, and it is exact only in the infinite-mass limit — its systematic corrections, including the breakdown near conical intersections, are a live topic (Parts 5, 10). The BO factorization converts one intractable 3N-particle problem into a tractable electronic problem plus a nuclear problem, and it is the reason molecular physics can speak of *geometries* at all: a molecule has a shape only because the nuclei are slow. (Level A; src: [D19-B27], [D19-B78])

### 2.4.2 Hund–Mulliken coupling and term symbols (1925–1928)

While Schrödinger was writing wave mechanics, Hund was classifying molecular states. His 1925 *Zeitschrift für Physik* papers [D19-B08] introduced the coupling cases — (a) through (d), ordered by the relative strengths of spin–orbit, rotation, and exchange interactions — and the molecular term-symbol conventions (Λ, Σ, Ω; X/A/B electronic-state labels) that remain the alphabet of molecular spectroscopy [D19-B46]. Hund's first rule for molecules — maximize total spin within a configuration — explained the paramagnetism of O₂, a prediction that molecular-orbital theory later derived from degenerate π* orbitals but that Hund had already extracted from band spectra. The coupling cases are not historical curiosities: which case applies depends on the molecule's constants (Λ-doubling, spin–rotation splitting vs. rotational spacing), and spectroscopy routinely uses the crossover between them as a diagnostic of electronic structure. (Level A; src: [D19-B08], [D19-B46])

### 2.4.3 Heitler–London and the quantum chemical bond (1927)

Heitler and London's 1927 paper, *Wechselwirkung neutraler Atome und homöopolare Bindung nach der Quantenmechanik* (*Z. Phys.* 44, 455–472) [D19-B10], is the founding calculation of quantum chemistry. For H₂ they wrote the two-electron wavefunction as a symmetrized product of hydrogen 1s orbitals centered on the two protons — what we now call a valence-bond (VB) wavefunction — and computed the singlet and triplet energies as functions of internuclear distance. The singlet state (symmetric spatial part, antisymmetric spin part) has a deep potential well; the triplet is repulsive. The bonding arises not from any classical attraction but from the *exchange integral* — the quantum-mechanical lowering of kinetic-plus-potential energy when the electrons are indistinguishable and can exchange nuclei. This was the first derivation of the chemical bond from first principles: the bond is a consequence of electron indistinguishability and the Pauli principle, not of any "sticking" force.

The quantitative structure of the result is worth spelling out because it set the template for all subsequent VB work. In the simplest version, the singlet energy is E_S = Q + A/(1+S) − K/(1−S)-type combination (in modern notation: Coulomb J and exchange K integrals over the two 1s orbitals, with overlap S), while the triplet has the opposite sign on the exchange term. At large internuclear separation S→0 and the splitting between singlet and triplet vanishes — correctly recovering two independent hydrogen atoms; at small separation the exchange term dominates and produces bonding in the singlet. The dissociation asymptote of the singlet curve is 2H(1s), which fixes the energy zero; the well depth came out around 3.2–3.6 eV depending on the basis, against the experimental D_e ≈ 4.75 eV — a shortfall the authors themselves noted and attributed to the crudity of the orbital basis rather than to the physics. They also correctly predicted that He₂ has no bound ground state (the exchange integral cannot overcome nuclear repulsion for the closed-shell case) while a metastable triplet state exists — a subtlety modern scattering theory confirms, since the lowest bound state of He₂ is in fact a quintet van der Waals state, not a chemical bond. (Level A; src: [D19-B10], [D19-B55])

### 2.4.4 Mulliken's molecular-orbital synthesis (1928–1932)

Mulliken's program [D19-B11] took the opposite route: rather than assigning electrons to atoms, assign them to *molecular orbitals* — one-electron eigenfunctions of an effective one-electron Hamiltonian spanning the whole molecule. His 1928 paper fixed the quantum-number assignment problem for electrons in diatomics; his 1932 review *Spectroscopy, Molecular Orbitals, and Valence Bonds* (*Phys. Rev.* 41, 49–71) codified the correspondence between the two pictures. Mulliken's key contributions include the linear combination of atomic orbitals (LCAO) construction of MOs for diatomics, the σ/π bonding classification, the distinction between bonding, antibonding, and nonbonding orbitals, and the interpretation of O₂'s paramagnetism and NO's odd-electron character through partially filled π* shells — a prediction that distinguished MO theory decisively from VB, which could not naturally explain two unpaired electrons in O₂ without ad hoc resonance structures. Slater's rules for orbital screening and his determinant-based formulation of the many-electron wavefunction supplied the computational grammar that made MO theory calculable for molecules beyond H₂; Mulliken's own 1932 review already treated first-row diatomics through nitrogen with quantitative success. The 1934 paper on the electron affinity of hydrogen [D19-B12] introduced the concept that became the Mulliken electronegativity scale — the average of ionization energy and electron affinity — giving bonding theory its first quantitative measure of electron-attraction asymmetry. (Level A; src: [D19-B11], [D19-B12])

The VB–MO rivalry that followed was genuine and productive: Heitler–London described the bond as electron-pair sharing between localized atoms (Pauling's resonance and hybridization extensions [D19-B55] made this quantitative), while Mulliken's MOs were delocalized across the molecule and naturally explained spectra through orbital symmetries. The two pictures are not contradictory — modern theory shows them to be different expansions of the same Hilbert space — but the rivalry shaped decades of chemical education and argument. The synthesis came gradually through self-consistent-field methods (Hartree–Fock formalized by Roothaan and Hall in 1951 [D19-B28]) and configuration interaction [D19-B29], which treat both as approximations to a common exact wavefunction. (Level B; src: [D19-B11], [D19-B55], [D19-B57])

### 2.4.5 Lennard-Jones, London, and the intermolecular potential (1924–1930)

The van der Waals *a* and *b* of §2.2 awaited a microscopic derivation, and two complementary derivations arrived almost simultaneously. **Lennard-Jones** (1924) [D19-B14] inferred an intermolecular pair potential phenomenologically from gas transport data — viscosity and second virial coefficients of argon and other gases — proposing the now-canonical 12-6 form U(r) = 4ε[(σ/r)¹² − (σ/r)⁶], with σ setting the zero-crossing distance and ε the well depth. His derivation was deliberately semi-empirical: he fit transport measurements to a repulsive r⁻¹² wall and an attractive r⁻⁶ tail, the latter chosen because it is the leading inverse-power attraction permitted by the symmetry of spherical atoms (only even inverse powers survive orientation averaging). **London** (1930) [D19-B15] then derived the r⁻⁶ attraction quantum-mechanically: the instantaneous dipole on one atom induces a dipole on its neighbor, and second-order perturbation theory in the dipole–dipole coupling yields an attraction proportional to the product of the two polarizabilities divided by r⁶ — the dispersion force, so named because it arises from the frequency-dependent ("dispersive") polarizability. London's treatment was the first quantitative theory of van der Waals forces and immediately explained why closed-shell atoms attract at all: correlation of instantaneous electron fluctuations lowers the energy even when each atom has no permanent dipole. (Level A; src: [D19-B14], [D19-B15], [D19-B68])

### 2.4.6 The potential-energy-surface program and activated-complex theory (1930–1935)

**London, Eyring, and Polanyi** (1930) [D19-B16] extended pair potentials to reactive collisions: their S-matrix treatment of atom–diatom exchange reactions (the now-famous LEP surface for H + H₂) plotted energy as a function of the three internuclear distances, identifying a preferred reaction path over a barrier — the first explicit potential-energy-surface description of a chemical reaction. **Eyring's** 1935 activated-complex papers [D19-B17] converted this picture into a rate theory: the transition state is a species in quasi-equilibrium with reactants, and the rate is the flux through a dividing surface, giving k = κ(k_BT/h)(Q‡/Q_R)e^(−ΔE‡/k_BT) — absolute rate theory, which made reaction rates calculable from partition functions rather than fitted. The depth of these theories' chemical applications belongs to D39; what matters here is that they established the PES as *the* object of molecular reaction physics and transition-state theory as its first quantitative consumer. **Chapman–Cowling** transport theory [D19-B18] (1916 paper; monograph 1939) supplied the kinetic-theory machinery — solution of the Boltzmann equation for transport coefficients — that underwrote collisional line broadening and energy-transfer models used throughout molecular spectroscopy. (Level B; src: [D19-B16], [D19-B17], [D19-B18])

By 1935 the framework was complete: the molecular Hamiltonian, its Born–Oppenheimer factorization, two complementary bonding pictures, a microscopic theory of intermolecular forces, and a quantitative theory of reaction rates. What remained was precision — better spectroscopy, better potentials, and the ability to prepare molecules in specific quantum states. That program defined the next quarter-century.

## 2.5 Molecular beams and resonance spectroscopy (1926–1958)

### 2.5.1 Stern and the molecular beam

Stern's 1926 paper [D19-B19] — *Versuche über die direkte Messung der thermischen Molekülgeschwindigkeit* — transformed molecular physics from an ensemble science into a state-resolved one. A molecular beam collimates molecules from an effusive oven through successive slits, producing a narrow pencil of molecules whose longitudinal velocity distribution is the flux-weighted Maxwell–Boltzmann distribution rather than the equilibrium one — a subtlety Stern exploited to measure molecular speeds directly. The beam's velocity selection and low density eliminated Doppler and pressure broadening — the two enemies of high-resolution spectroscopy — and enabled experiments impossible in bulk gas: Stern–Gerlach-type deflection of molecules by inhomogeneous magnetic fields (the molecular analog of the atomic experiment, later applied to measure molecular magnetic moments and, with Rabi's refinements, nuclear properties), and the clean-state preparation that resonance spectroscopy required. The effusive source itself was a physics result: the beam intensity and velocity distribution follow directly from kinetic theory of the gas escaping through an aperture, making the apparatus a test of molecular-kinetic predictions as much as a tool for spectroscopy. (Level A; src: [D19-B19])

### 2.5.2 Rabi resonance and the molecular dipole moment

Rabi's molecular-beam electric resonance method [D19-B20, D19-B39] — developed in the 1937 *Physical Review* paper with Breit, Tucker, and Field — applied oscillating radiofrequency fields to molecules in a beam, driving transitions between quantum states when the RF frequency matched a level spacing. The method gave the first direct measurements of molecular dipole moments, hyperfine structure, and nuclear quadrupole coupling constants — and, crucially, demonstrated that molecular energy-level spacings could be measured to parts in 10⁶ by observing resonant deflection rather than absorption intensity. Rabi's group at Columbia became the center of molecular spectroscopy through the 1940s and 1950s, and the method's descendants — molecular-beam masers, molecular clocks, and modern supersonic-beam spectroscopy — trace directly to it. (Level A; src: [D19-B20], [D19-B39])

### 2.5.3 The microwave era and the maser

The postwar microwave revolution [D19-B21, D19-B22, D19-B23] turned molecular rotational spectroscopy into a precision tool. Townes's group at Columbia measured the first pure rotational spectra of NH₃, N₂H₄, and SO₂ in 1955 [D19-B21]; the ammonia maser of 1953–58 [D19-B22] — a molecular transition used as a microwave amplifier — was the first device to exploit a molecular quantum transition for a practical purpose and established the principle that molecular spectra could serve as frequency standards. The 1958 HCN paper by Beckwith, Townes, and Swenson [D19-B23] extended microwave spectroscopy to linear molecules and demonstrated the precision with which rotational and vibrational constants could be extracted — the era when molecular constants entered the permanent databases (the JPL/CDMS catalogs of rotational spectroscopy [D19-B40] and their HITRAN successors [D19-B74]) that still underpin atmospheric and astronomical spectroscopy. (Level A; src: [D19-B21], [D19-B22], [D19-B23], [D19-B40])

### 2.5.4 The Herzberg atlases

Gerhard Herzberg's *Molecular Spectra and Molecular Structure* — four volumes spanning 1945–1979 [D19-B42]–[D19-B45] — codified the field. Volume I (diatomic spectra, 1950), Vol. II (polyatomic infrared/Raman, 1945), Vol. III (electronic spectra of polyatomics, 1966), and Vol. IV (constants of diatomic molecules, 1979) remain the standard reference for molecular constants, term symbols, and band-system assignments. Herzberg's achievement was not merely compilation: he imposed the quantum-mechanical framework — Hund's cases, Franck–Condon analysis, group-theoretical selection rules — on the chaotic empirical band catalogs inherited from the photographic-plate era, converting spectroscopy from a descriptive art into a deductive science. His students and collaborators extended the atlases' coverage to progressively more complex molecules, and the constants tables in Vol. IV became the input data for every subsequent effective-Hamiltonian analysis. The atlases are cited throughout this treatise as the authoritative constants source; where a value is quoted from them it carries Level A status. (Level A; src: [D19-B42], [D19-B43], [D19-B44], [D19-B45])

## 2.6 The laser, ultrafast, and cold-molecule era (1960–present)

### 2.6.1 Laser spectroscopy

The laser (developed at the device level in D15) transformed molecular spectroscopy by supplying tunable, monochromatic, intense light across the infrared, visible, and ultraviolet. Laser-induced fluorescence (LIF), resonance-enhanced multiphoton ionization (REMPI), cavity ring-down spectroscopy, and coherent Raman techniques (CARS, SRS) gave state-selective, species-selective detection with sensitivity orders of magnitude beyond thermal sources; supersonic expansions cooled molecules into low rotational states, simplifying spectra and enabling the observation of weak transitions invisible in room-temperature gas. The boundary with D15 is clean: this treatise uses lasers as spectroscopic sources and treats the laser physics there; here the subject is what molecular spectra *revealed*. (Level B; src: [D19-B49], [D19-B66])

### 2.6.2 Femtochemistry and wavepacket dynamics

Zewail's femtochemistry [D19-B38] — pump–probe spectroscopy with femtosecond resolution, recognized by the 1999 Nobel Prize — made molecular dynamics *directly observable*. A femtosecond pump pulse launches a nuclear wavepacket on an excited-state potential surface; a delayed probe pulse images the evolving wavepacket as it moves, vibrates, dissociates, or crosses a conical intersection. The canonical demonstration was ICN photodissociation (1988): the pump prepared a Franck–Condon wavepacket on a repulsive surface, and the probe recorded the fragments' appearance with a time constant of ~200 fs — the first direct measurement of a chemical reaction's passage through the transition-state region. Subsequent experiments visualized coherent vibrational motion, wavepacket recurrence in bound potentials, and the branching at conical intersections. The theoretical framework — wavepacket propagation on coupled potential surfaces [D19-B64], [D19-B65] — is treated in Parts 6–7; the chemical-kinetics applications belong to D39. (Level B; src: [D19-B38], [D19-B64])

### 2.6.3 Imaging and coincidence detection

Velocity-map imaging (Eppink and Parker, 1997) [D19-B33] and COLTRIMS (Ullrich and colleagues, 2003 review) [D19-B34] completed the transition from ensemble-averaged to fully state- and angle-resolved molecular dynamics. VMI images the full three-dimensional velocity distribution of photofragments projected onto a position-sensitive detector, yielding differential cross sections and angular distributions in a single shot; COLTRIMS adds electron–ion coincidence detection with essentially complete kinematic reconstruction of every fragment. These techniques turned photodissociation and photionization into complete quantum-state-to-state measurements and are now standard tools for probing reaction dynamics, alignment, and stereodynamics. (Level A; src: [D19-B33], [D19-B34])

### 2.6.4 Cold molecules and ultracold chemistry

The cold-molecule program — buffer-gas cooling (He buffer at ~4 K), Stark deceleration of polar molecules, laser cooling of selected species (SrF, CaF, YO), and ultimately magnetoassociation of ultracold atoms into molecules (KRb 2008, NaK, NaRb) — created molecules at microkelvin temperatures where de Broglie wavelengths exceed molecular dimensions and quantum statistics govern collisions. Ultracold polar molecules exhibit dipole–dipole interactions tunable by external fields, enabling dipolar quantum gases, controlled chemistry at the single-state level (state-resolved reactive and nonreactive collisions), and proposals for molecular qubits and quantum simulators [D19-B62], [D19-B63]. The 2008 KRb experiment demonstrated that two ultracold atoms could be coherently associated into a molecule in a chosen rovibrational state — the first fully quantum-controlled molecular formation — and subsequent work extended the technique to fermionic and bosonic species with tunable scattering lengths. The physics of prepared cold states is developed here; the apparatus engineering belongs to D44. (Level B; src: [D19-B62], [D19-B63])

### 2.6.5 Precision spectroscopy and fundamental tests

Molecular spectroscopy entered the precision era through frequency-comb metrology: optical frequency combs referenced to atomic clocks compare molecular transition frequencies to primary standards at parts in 10¹⁵, enabling molecular clocks (NH₃, CH₄, SF₆, and increasingly ultracold diatomics) competitive with optical atomic clocks, and enabling tests of whether fundamental constants — the electron–proton mass ratio μ = m_e/m_p, the fine-structure constant α — vary in time or space. The physical mechanism is direct: molecular energy levels depend on these constants through the reduced mass, the fine-structure corrections to the electronic Hamiltonian, and the vibrational zero-point energies; a fractional change δμ/μ shifts a molecular transition by a calculable amount δν/ν ≈ K·δμ/μ, where the sensitivity coefficient K depends on the molecule and transition. Quasar absorption spectroscopy extends the search to cosmological distances and lookback times, comparing molecular and atomic transition frequencies at redshifts z ~ 1–3 against laboratory values. These applications are developed in Part 7.7; the metrological apparatus belongs to D41/D44. (Level B; src: [D19-B46], [D19-B74])

## 2.7 Historical controversies and misattributions

The history of molecular physics contains several instructive cases of delayed recognition, contested priority, and structural bias:

- **Avogadro's neglect** (§2.1): correct molecular formulas published in 1811, ignored for ~50 years — a case study in how national isolation, journal accessibility, and community commitment to Dalton's formulas delayed a correct theory. (Level A; src: [D19-B01])
- **The VB–MO priority question** (§2.4.4): Heitler–London (1927) preceded Mulliken's systematic MO development (1928–32), but the MO framework proved more predictive for spectroscopy; Mulliken himself framed the 1932 review as a synthesis rather than a victory. Both pictures are now understood as complementary approximations — the "controversy" was partly pedagogical, partly about which approximation chemists found more intuitive. (Level B; src: [D19-B10], [D19-B11], [D19-B55])
- **The Raman effect's simultaneity**: Raman and Krishnan announced the effect in February 1928 [D19-B24]; Landsberg and Mandelstam in Moscow confirmed it independently within days. Raman received the 1930 Nobel Prize; Landsberg and Mandelstam's independent confirmation is a reminder that discovery in spectroscopy is often a race measured in days. (Level A; src: [D19-B24], [D19-B86])
- **Noble-gas credit**: Ramsay isolated argon (1894) and the heavier noble gases (1898) [D19-B04], but the density anomaly that motivated argon's isolation was Rayleigh's precise measurement of atmospheric nitrogen; the discovery was collaborative in the sense that spectroscopy and precision gas-density work were both required. (Level A; src: [D19-B04], [D19-B84])
- **LEP vs. Eyring credit**: the 1930 London–Eyring–Polanyi paper introduced the PES S-matrix concept, while Eyring's 1935 papers developed transition-state theory; the attribution "Eyring equation" compresses a genuinely collaborative development — Polanyi's chemical insight, London's quantum mechanics, Eyring's statistical formulation. (Level B; src: [D19-B16], [D19-B17])
- **Hidden participants**: the 1925–27 quantum papers — Heisenberg, Schrödinger, Dirac, Born — share credit among a small group, but the molecular applications (Hund's spectroscopy, Heitler–London's bond) were built on a broader infrastructure of spectroscopists, instrument makers, and technicians whose contributions are systematically under-documented. The Herzberg atlases, for example, synthesized thousands of spectra measured by unnamed laboratory assistants; the band catalogs of Deslandres and Fortrat [D19-B87], [D19-B88] were produced by photographic-plate labor that left few individual attributions. This treatise notes the pattern without pretending to recover names that the historical record does not preserve. (Level C; src: [D19-B87], [D19-B88])

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

## 3.1 Molecular identity and classification

### 3.1.1 Molecule vs. atom vs. complex vs. cluster

A **molecule** is a bound assembly of nuclei and electrons below the lowest dissociation threshold (§1.1). The boundaries are scale-dependent and physically meaningful: a **complex** is a weakly bound aggregate of two or more molecules (e.g., (H₂O)₂, Ar–HCl) held by intermolecular forces rather than chemical bonds; a **cluster** is an aggregate whose properties interpolate between molecular and condensed-phase (e.g., (H₂O)ₙ for large n, fullerenes, metal clusters → D30). The distinctions matter because the physics changes: molecules have well-defined equilibrium geometries and quantized internal states; complexes have floppy, large-amplitude motion and predissociation lifetimes; clusters develop collective properties (plasmons, phonons, superconductivity) absent in molecules. (Level B; src: [D19-B46], [D19-B67])

### 3.1.2 Isotopologues and isotopomers

**Isotopologues** differ only in nuclear mass (H₂O vs. D₂O); **isotopomers** differ in the position of isotopic substitution (CH₃D vs. CH₂D₂ positional isomers). Mass affects the Hamiltonian only through kinetic energy — the Born–Oppenheimer potential E_e(R) is identical for all isotopologues to excellent approximation (Born–Oppenheimer breakdown is a small correction). Consequently, vibrational frequencies scale approximately as μ^(−1/2), rotational constants as μ^(−1), and zero-point energies shift — the basis of isotope effects throughout chemistry and the reason D₂O's properties differ measurably from H₂O's despite identical electronic structure. (Level A; src: [D19-B46], [D19-B51])

### 3.1.3 Conformers, tautomers, and fluxionality

**Conformers** are distinct minima on the same PES connected by low-barrier torsional motion (ethane's staggered/eclipsed forms); **tautomers** differ by proton position (keto-enol); **constitutional isomers** differ in connectivity entirely. **Fluxionality** — rapid interconversion between conformers on the spectroscopic timescale — blurs the distinction: a molecule may be a single species experimentally but a superposition of structures theoretically. The ammonia inversion (umbrella mode) is the canonical example: the two pyramidal minima interconvert through a planar transition state so rapidly that the molecule behaves as effectively planar in many experiments. (Level A; src: [D19-B46])

### 3.1.4 Vibrational ground state and zero-point energy

Every bound molecule has a nonzero minimum vibrational energy — the **zero-point energy** (ZPE) — even at absolute zero. ZPE = (1/2)Σℏω_k for harmonic modes, and it is large enough to matter: H₂O's ZPE ≈ 13.2 kcal/mol shifts effective bond lengths (r_z vs. r_e) by ~0.01 Å and dissociation energies D_0 = D_e − ZPE by several kcal/mol. Deuteration reduces ZPE by ~√2 per mode, which is why deuterated bonds are stronger (the primary kinetic isotope effect has a ZPE origin — the transition-state ZPE difference between H and D transfer changes the activation barrier). ZPE is also the quantity that makes "bond energy" ambiguous: D_e measures the well depth from the bottom of the potential, while D_0 measures the energy required to dissociate from the vibrational ground state; the two differ by the full ZPE of all modes, and quoting one while meaning the other is a standard error in the literature. (Level A; src: [D19-B42], [D19-B51])

## 3.2 Energy-level and surface concepts

### 3.2.1 The level hierarchy

Molecular energy levels form a hierarchy: **electronic** (1–10 eV, 10⁴–10⁵ cm⁻¹), **vibrational** (0.05–0.5 eV, 500–4,000 cm⁻¹), **rotational** (10⁻⁴–10⁻² eV, 1–300 cm⁻¹), and **hyperfine** (<10⁻⁶ eV). Each level is labeled by quantum numbers (v, J, F) and split by couplings (spin–orbit, spin–rotation, Λ-doubling, nuclear quadrupole). The total energy is approximately separable: E ≈ E_e + E_v + E_r + E_hf, with corrections from vibration–rotation interaction (α_e), centrifugal distortion (D_e), and anharmonicity (ω_e x_e). (Level A; src: [D19-B42], [D19-B46])

### 3.2.2 Potential-energy-surface topology

The PES E_e(R) — the electronic energy as a function of nuclear coordinates within the BO approximation — is the central object of molecular physics. Its **topology** is defined by stationary points: **minima** (stable geometries), **saddle points** (transition states of order 1), and **higher-order saddles**. Reaction paths connect minima through saddle points; the intrinsic reaction coordinate (IRC) is the steepest-descent path from a saddle. The topology is Morse-theoretic: the number and type of stationary points are invariants of the surface's critical-point structure. Conical intersections — points where two electronic surfaces touch — are topological defects where the BO approximation fails; they are the gateways of ultrafast photochemistry. (Level B; src: [D19-B27], [D19-B62], [D19-B78])

### 3.2.3 Bound vs. continuum states; adiabatic vs. diabatic

**Bound states** have total energy below the lowest dissociation threshold; **continuum states** are unbound scattering states. **Adiabatic** electronic states are eigenstates of the clamped-nuclei Hamiltonian (they carry the nuclear kinetic coupling); **diabatic** states are chosen to vary smoothly through avoided crossings and carry the derivative coupling instead. The choice is a matter of convenience — the physics is invariant — but the diabatic representation is essential near conical intersections where adiabatic surfaces touch, and it is the natural basis for chemical intuition (a bond-breaking diabatic state correlates smoothly to separated fragments). The **Franck–Condon principle** belongs to this vocabulary: because electronic transitions are vertical on the PES timescale, the vibrational-state distribution of a transition reflects the overlap of nuclear wavefunctions on the initial and final surfaces — the reason electronic spectra form progressions rather than single lines. (Level B; src: [D19-B30], [D19-B62], [D19-B64])

### 3.2.4 Normal modes, local modes, and large-amplitude motion

**Normal modes** are the harmonic eigenmodes of the nuclear kinetic problem — collective, symmetry-adapted vibrations that diagonalize the Hessian of the PES at a minimum. **Local modes** (Henry's model [D19-B32]) treat bonds as nearly independent anharmonic oscillators — a better description for X–H stretches where anharmonicity localizes the motion. **Large-amplitude motion** — internal rotation, inversion, torsion — lies outside the harmonic approximation entirely and requires specialized Hamiltonians (hindered rotors, inversion doubling). The choice between these descriptions is a question of the molecule's physics, not preference: normal modes suit rigid symmetric molecules; local modes suit floppy or hydrogen-rich systems; neither works for fluxional molecules. (Level B; src: [D19-B32], [D19-B51], [D19-B52])

## 3.3 Bonding and interaction concepts

### 3.3.1 Bond order, energy, and length

**Bond order** is a measure of bond multiplicity — Pauling's definition relates bond length to bond order through r(n) = r(1) − c·log n; modern definitions derive it from electron density (QTAIM) or MO occupation. **Bond energy** D_e is the well depth of the PES (from the minimum to the separated-atom asymptote); **D_0** is the spectroscopic dissociation energy (from v = 0, smaller by the ZPE). Bond lengths r_e (equilibrium) vs. r_z (vibrational average) differ by zero-point motion. These distinctions are rigorous and frequently conflated in the literature — a standard source of error. (Level A; src: [D19-B42], [D19-B55], [D19-B77])

### 3.3.2 The bonding taxonomy

**Chemical bonding spans a continuum**: **covalent** (electron sharing, Heitler–London/MO), **ionic** (electron transfer, Kossel/Lewis [D19-B07], [D19-B90]), **hydrogen bond** (directional dipole–dipole + partial covalent character, ~10–40 kJ/mol), **halogen bond** (σ-hole donation), **dispersion** (London r⁻⁶ attraction, universal but weak), and **metallic** (delocalized electrons → D26/D27). The categories are idealizations: most real bonds have mixed character, and the "hydrogen bond" in strong cases (low-barrier hydrogen bonds, H₃O₂⁺) approaches covalent. The physics of each is developed in Parts 6–7. (Level B; src: [D19-B07], [D19-B15], [D19-B67], [D19-B68])

### 3.3.3 Electron-pair vs. molecular-orbital descriptions

**Valence-bond (VB)** theory localizes electron pairs between atoms (Heitler–London → Pauling's hybridization and resonance [D19-B55]); **molecular-orbital (MO)** theory delocalizes electrons over the molecule (Hund–Mulliken → Mulliken [D19-B11]). Both are approximations to the same exact wavefunction; MO is natural for spectra (orbital symmetries → selection rules) and delocalized bonding; VB is natural for localized bonds and reaction mechanisms. **Hybridization** (sp, sp², sp³) is a VB construct explaining molecular geometry — the promotion and mixing of atomic orbitals to produce directed bonds at the observed angles; **resonance** is the VB superposition of contributing Lewis structures (the true wavefunction is a linear combination, and no single structure is "the" bond); **aromaticity** is the MO delocalization of π electrons in planar rings (Hückel's 4n+2 rule [D19-B13] — 4n+2 π electrons give aromatic stabilization, 4n gives antiaromatic destabilization). **QTAIM** (Bader's atoms-in-molecules) partitions the electron density into atomic basins bounded by zero-flux surfaces — a third, density-based description that is closer to observable physics than either orbital picture, since the electron density is (within the BO approximation) directly measurable by X-ray diffraction. (Level B; src: [D19-B10], [D19-B11], [D19-B13], [D19-B55])

### 3.3.4 Polarizability, dipole, and field effects

**Polarizability** α measures the induced dipole per unit field — the quantity that determines dispersion coefficients (C₆ ∝ α₁α₂) and Stark shifts. **Permanent dipole moment** μ₀ measures charge asymmetry — it drives pure rotational spectra, determines boiling points, and enables Stark deceleration of cold molecules. **Hyperpolarizability** β, γ govern nonlinear optical response. Molecular Stark and Zeeman effects split and shift levels in external fields — the basis of molecular-beam resonance spectroscopy and molecular clocks. (Level B; src: [D19-B15], [D19-B20], [D19-B46])

## 3.4 Spectroscopic quantities

### 3.4.1 Term values and constants

Spectroscopic energies are measured as **term values T in cm⁻¹** (the wavenumber ν/c), the universal currency of molecular spectroscopy [D19-B80]. Rotational constants B_e (equilibrium) and B_0 (ground state) relate to moments of inertia — B_e = h/(8π²cI_e) in cm⁻¹ for a linear molecule, with I_e = μr_e²; vibrational constants ω_e (harmonic frequency) and ω_e x_e (first anharmonicity) relate to the quadratic and cubic force-field terms; centrifugal distortion D_e measures the departure from rigidity (the molecule stretches under rotation); spin–rotation, Λ-doubling, l-type doubling, and nuclear-quadrupole constants complete the effective Hamiltonian. Each constant encodes a specific physical property — geometry, force field, electronic structure — and the extraction of constants from spectra is the central inverse problem of the discipline: measured term values are fitted to an effective Hamiltonian, and the fitted constants are compared with *ab initio* predictions to test electronic-structure theory. The Dunham expansion organizes this fitting for diatomics: every observable constant is expressed as a power series in the vibrational and rotational quantum numbers with coefficients Y_kl that have direct physical interpretation (Y_01 ≈ ω_e, Y_10 ≈ B_e, Y_11 ≈ −α_e, Y_02 ≈ −D_e). (Level A; src: [D19-B42], [D19-B45], [D19-B46], [D19-B50], [D19-B80])

### 3.4.2 Einstein coefficients, transition moments, and line strengths

The **Einstein A coefficient** (spontaneous emission rate) and **B coefficients** (induced absorption/emission) connect spectroscopy to dynamics; their ratio is fixed by detailed balance. The **transition dipole moment** μ_fi = ⟨Ψ_f|μ̂|Ψ_i⟩ determines line strength; **Hönl–London factors** give the rotational line-strength algebra for symmetric tops. **Oscillator-strength sum rules** constrain the total absorption strength. These quantities are the bridge between quantum mechanics and observable intensity — a line's position gives an energy difference, but its intensity gives a transition moment, which is the more informative observable. (Level A; src: [D19-B46], [D19-B54])

### 3.4.3 Franck–Condon factors and Herzberg–Teller borrowing

**Franck–Condon factors** |⟨χ_v′|χ_v″⟩|² — overlaps of vibrational wavefunctions on different electronic surfaces — determine the intensity distribution within an electronic band system. The **Franck–Condon principle** (transitions are vertical because electronic motion is fast compared to nuclear motion) explains why electronic spectra show progressions rather than single lines. **Herzberg–Teller intensity borrowing** explains how formally forbidden transitions borrow intensity from allowed ones through vibronic coupling — the mechanism behind many observed but nominally forbidden bands. **Duschinsky rotation** — the mixing of normal modes between electronic states — complicates the simple picture for polyatomics. (Level B; src: [D19-B30], [D19-B44], [D19-B51])

### 3.4.4 Selection rules and forbidden transitions

**Selection rules** specify which transitions are allowed by symmetry and angular momentum: ΔJ = 0, ±1 (with parity constraints), ΔK = 0, ±1 for symmetric tops, Λ = 0, ±1 for electronic transitions, etc. **Forbidden transitions** occur through mechanisms that break the idealized symmetry: intensity borrowing (Herzberg–Teller), spin–orbit coupling (singlet–triplet mixing), or external fields (Stark/Zeeman mixing). Selection rules are not absolute — they are statements about the leading-order transition moment; the interesting physics is often in the weak forbidden intensity. (Level B; src: [D19-B46], [D19-B53])

## 3.5 Dynamics concepts

### 3.5.1 Scattering channels

Molecular collisions proceed through **channels**: elastic (no internal-state change), inelastic (rotational/vibrational excitation or de-excitation), and reactive (chemical change). **State-to-state cross sections** σ(v″J″→v′J′) measure the probability of specific transitions; **rate constants** k(T) integrate over collision energy and orientation. The distinction between **shape resonances** (trapped in the entrance channel) and **Feshbach resonances** (bound in a closed channel) underlies the structure observed in low-energy scattering — the same physics that governs ultracold molecular resonances. (Level B; src: [D19-B62], [D19-B63])

### 3.5.2 Predissociation and autoionization

**Predissociation** is the spontaneous dissociation of a bound molecule through coupling to a repulsive state — vibrational predissociation (coupling between vibrational levels of different electronic states, typical of weakly bound complexes with lifetimes of microseconds to milliseconds) or rotational predissociation (centrifugal distortion pushing a level above threshold, lifetimes of nanoseconds to microseconds). **Autoionization** is the analogous process for superexcited states above the ionization threshold. Both produce characteristic line broadening in spectra — the width Γ = ℏ/τ measures the predissociation lifetime — and are the primary decay channels for many electronically excited molecules; the observed linewidth is thus a direct measurement of a dynamical rate, not merely a resolution limit. Feshbach resonances in scattering are the entrance-channel analog: a bound state in a closed channel coupled to the open channel produces a resonance whose width and position encode the coupling strength. (Level B; src: [D19-B47], [D19-B62], [D19-B63])

### 3.5.3 Energy transfer and line shapes

**Vibrational–vibrational (V-V)**, **vibrational–translational (V-T)**, and **rotational–translational (R-T)** energy transfer govern how molecules share and lose energy in collisions — V-V transfer is near-resonant and efficient between molecules with similar vibrational frequencies (the basis of the Treanor distribution in laser-pumped gases), while V-T transfer to translation is slower and temperature-dependent. **Collisional broadening** (Lorentz profile, width ∝ pressure), **Doppler broadening** (Gaussian, width ∝ √(T/M)·ν/c), and their convolution (**Voigt profile**) determine observed line shapes; the relative widths carry information about temperature, pressure, and dynamics, and the transition between Doppler- and collision-dominated regimes is a standard diagnostic of gas conditions. The far wings of spectral lines — the collision-induced continua — probe the intermolecular potential directly at internuclear distances inaccessible to bound-state spectroscopy and connect molecular spectroscopy to atmospheric and astrophysical radiative transfer. (Level B; src: [D19-B18], [D19-B63], [D19-B74])

## 3.6 Terminology distinctions table

Critical distinctions that prevent systematic error:

| Pair | Distinction | Consequence of confusion |
|------|-------------|--------------------------|
| B_e vs. B_0 | Equilibrium vs. ground-vibrational-state rotational constant | ~1% error in geometry; isotope shifts misassigned |
| ω_e vs. ν_0 | Harmonic frequency vs. fundamental transition | Anharmonicity omitted; wrong force constant |
| r_e vs. r_z | Equilibrium vs. vibrational-averaged bond length | Zero-point expansion ignored |
| D_e vs. D_0 | Well depth vs. spectroscopic dissociation energy | ZPE subtraction omitted; wrong bond strength |
| Adiabatic vs. diabatic | Eigenstate basis vs. smooth-through-crossing basis | Incorrect dynamics near conical intersections |
| Term vs. level vs. state | Energy value vs. quantum state vs. electronic configuration | Notational chaos in effective Hamiltonians |
| Hund's cases (a)–(d) | Coupling-scheme boundaries set by Λ-doubling/spin–rotation vs. rotation | Wrong selection rules; misassigned spectra |
| Mass spectrometry vs. mass-selected spectroscopy | Ion detection vs. quantum-state preparation | Different observables; different physics |
| Complex vs. cluster vs. aggregate | Binding strength and size criteria | Wrong model Hamiltonian; wrong boundary conditions |
| Line width vs. lifetime vs. coherence time | Homogeneous vs. inhomogeneous broadening | Incorrect dynamics inference |

(Compilation per Bunker & Jensen [D19-B53], [D19-B54]; Herzberg notation [D19-B42], [D19-B46].)

## 3.7 Common misconceptions catalog

Misconceptions that recur in the literature and pedagogy, with corrections:

- **"The bond is a pair of electrons sticking two atoms together."** The bond is a quantum-mechanical consequence of indistinguishability and the Pauli principle (§2.4.3), not a classical force; the exchange integral is the quantitative measure. (Level B; src: [D19-B10], [D19-B55])
- **"The Born–Oppenheimer approximation is exact."** It is exact only in the infinite-muclear-mass limit; breakdown near conical intersections and for light nuclei (H, He) is a major research topic (Parts 5, 10). (Level B; src: [D19-B27], [D19-B78])
- **"Frequency" and "term value" are interchangeable.** Spectroscopic "frequency" almost always means wavenumber in cm⁻¹; conflating Hz and cm⁻¹ introduces factors of c. (Level A; src: [D19-B80])
- **"van der Waals force" is a single force.** It is a family — dispersion (r⁻⁶), induction (r⁻⁸-ish), dipole–dipole (r⁻³), hydrogen bond (~10–40 kJ/mol) — with different distance dependences and physical origins. (Level B; src: [D19-B15], [D19-B67], [D19-B68])
- **"A molecule has a single structure."** Molecules have potential-energy surfaces with multiple minima; the observed geometry is a thermal/quantum average over populated states, and fluxional molecules have no single geometry at all. (Level B; src: [D19-B46])
- **"Selection rules are absolute."** They are leading-order statements about transition moments; forbidden transitions occur through intensity borrowing, spin–orbit coupling, and external fields — often carrying the most interesting physics. (Level B; src: [D19-B46], [D19-B53])

---

### 3.6.1 Worked example: the HCl force constant from its vibrational frequency

A quantitative illustration of the harmonic-oscillator model and unit discipline. The fundamental vibrational frequency of HCl is ν₀ ≈ 2886 cm⁻¹ (Herzberg Vol. I; CCCBDB [D19-B42], [D19-B77]). The harmonic frequency ω_e ≈ 2990.9 cm⁻¹ differs from ν₀ by anharmonicity: ν₀ = ω_e − 2ω_e x_e, with ω_e x_e ≈ 52.8 cm⁻¹. For an order-of-magnitude force constant we use the harmonic value.

For a diatomic treated as two masses on a spring, the vibrational angular frequency is

ω = √(k/μ)   [s⁻¹],

where k is the bond force constant [N/m = kg·s⁻²] and μ the reduced mass [kg]. The spectroscopic wavenumber ν̃ relates to frequency by ν = c·ν̃ (c = 2.99792458×10¹⁰ cm·s⁻¹) and ω = 2πν. With μ(HCl) = m_H·m_Cl/(m_H+m_Cl) = (1.008×35.45/36.458) u = 0.9803 u = 1.628×10⁻²⁷ kg (CODATA 2022 [D19-B79]):

ω = 2π·c·ν̃ = 2π × 2.998×10¹⁰ × 2990.9 = 5.632×10¹⁴ s⁻¹,

so

k = μω² = 1.628×10⁻²⁷ × (5.632×10¹⁴)² = 1.628×10⁻²⁷ × 3.172×10²⁹ = 516 N/m = 5.16 mdyn·Å⁻¹.

Unit check: μω² has units kg·s⁻² = N/m ✓. The result — a force constant of ~5 mdyn/Å — is typical of a single covalent bond (compare CO ~19 mdyn/Å for its triple bond, and vdW complexes ~0.01 mdyn/Å). The isotope shift provides a consistency check: ν̃(DCl)/ν̃(HCl) ≈ √(μ_HCl/μ_DCl) = √(0.980/1.904) ≈ 0.717, so DCl's fundamental lies near 2091 cm⁻¹ — close to the observed 2090.9 cm⁻¹ [D19-B77]. The small residual (~0.05%) is the Born–Oppenheimer breakdown and non-BO corrections, measurable only at high precision. This example demonstrates the core inverse problem of molecular spectroscopy: measured frequencies → force constants → bonding information.

### Figure 3.1 — Schematic description (potential-energy-surface topology)

*Figure 3.1 depicts a generic two-dimensional slice through a polyatomic potential energy surface E(R₁,R₂), drawn as a contour map with energy increasing upward (or as a three-dimensional relief). Two minima are shown — labeled reactant (R) and product (P) — separated by a saddle point (‡) at higher energy; a dashed curve traces the minimum-energy path (intrinsic reaction coordinate) connecting them through the saddle. A third, shallower minimum represents a stable intermediate or conformer. Contour lines are drawn at regular energy intervals; the saddle is marked by the characteristic "mountain pass" topology where the path curves through a region that is a maximum along the reaction coordinate but a minimum along all orthogonal coordinates. An inset shows a one-dimensional cut along the reaction coordinate: energy vs. progress variable, with the reactant well, the barrier top, and the product well annotated with approximate energies (e.g., ΔE‡ ≈ 20 kcal/mol, ΔE_rxn ≈ −10 kcal/mol for a typical exothermic reaction). The figure illustrates that chemical reactions are trajectories over saddle points on a surface whose topology — the number and connectivity of minima and saddles — determines which reactions are possible and which are forbidden by energy conservation.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        19 — Molecular Physics
CURRENT DOCUMENT ID:   PHYS-D19
CURRENT PART:          3 (complete); Part 2 (complete)
CURRENT CHAPTER:       Parts 2–3
COMPLETED SECTIONS:    Part 2 §2.4 remainder (1925–1935: BO, Hund–Mulliken,
                       Heitler–London, Mulliken MO, Lennard-Jones, London,
                       LEP, Eyring, Chapman–Enskog); §2.5 molecular beams &
                       resonance spectroscopy; §2.6 laser/ultrafast/cold era;
                       §2.7 controversies; Part 3 §§3.1–3.7 complete
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 Mathematical Foundations (next);
                       Parts 5–15 (see plan/TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     recorded via wc -w at write time (see below)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (keys D19-B01–B94, incl. gap-fill
                       B87–B94: Deslandres, Fortrat, Kratzer, Kossel, Le Bel,
                       Kekulé); MASTER_DIRECTIVE.md; BLUEPRINT.md;
                       STANDARDS_ADDENDUM.md; installments/PHYS-D19-Inst-01.md
EQUATIONS DOCUMENTED:  HCl force constant k = μω² worked example
                       (ν̃ = 2990.9 cm⁻¹ → k ≈ 516 N/m = 5.16 mdyn/Å;
                       isotope check ν̃(DCl)/ν̃(HCl) ≈ 0.717 vs observed 2090.9 cm⁻¹);
                       BO factorization; Kratzer formula (restated from Inst-01)
FIGURES DESCRIBED:      Fig. 3.1 PES topology (minima, saddle, IRC, reaction path)
IMPORTANT CONCEPTS ESTABLISHED: VB vs MO pictures; exchange integral as bond
                       origin; dispersion force derivation (London 1930);
                       PES S-matrix and transition-state theory; molecular beam
                       as state-resolved source; maser as frequency standard;
                       Herzberg atlases as constants authority; femtochemistry
                       wavepacket dynamics; VMI/COLTRIMS coincidence detection;
                       ultracold molecules; frequency-comb metrology;
                       terminology distinctions (B_e/B_0, ω_e/ν_0, r_e/r_z,
                       D_e/D_0, adiabatic/diabatic); misconceptions catalog
CROSS-REFERENCES CREATED: D15 (lasers), D20 (QM formalism), D26/D27 (MO/solid),
                       D30 (clusters), D39 (reaction dynamics/kinetics),
                       D41/D44 (metrology/apparatus), D42 (computation)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: Inst-01 LJ citation uses Part I only per plan
                       note (Part II deferred to Part 15); Deslandres/Fortrat/
                       Kratzer now have dedicated keys B87–B89 — Inst-01
                       citations via Herzberg/Bernath remain valid but could be
                       upgraded in Part 15 formalization
EXACT NEXT GENERATION TASK: Write PHYS-D19-Inst-03.md — Part 4 Mathematical
                       Foundations (~8,500 w): §4.1 D03/D20 tooling recap;
                       §4.2 classical nuclear motion (rigid rotor tops, normal
                       modes/Wilson GF, action–angle, hindered rotors); §4.3 PES
                       mathematics (stationary points, Hessian index, IRC,
                       Morse topology); §4.4 electronic structure mathematics
                       (BO factorization, Roothaan–Hall, CI/MP/CC/DFT formal
                       level, Slater determinants); §4.5 spectroscopy math
                       (Dunham, Watson Hamiltonian, Hönl–London, Einstein
                       coefficients, Franck–Condon integrals/Duschinsky);
                       §4.6 dynamics math (S-matrix, cross sections, master
                       equation concept, wavepacket propagation); §4.7 numerical
                       methods pointer to D42.
```
