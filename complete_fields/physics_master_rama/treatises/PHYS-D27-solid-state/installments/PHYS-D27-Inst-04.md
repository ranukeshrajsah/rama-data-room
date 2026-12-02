---
title: "PHYSICS DOMAIN 27 — SOLID STATE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D27-solid-state/installments/PHYS-D27-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D27
department: "VI — Condensed Matter and Materials Physics"
domain_number: 27
domain_title: Solid State Physics
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "10,541 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of 12"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics at the level of PHYS-D20; statistical mechanics at the level of PHYS-D07; electromagnetism at the level of PHYS-D11; Part 3 §§3.1–3.3 of this treatise"
---
# PHYSICS DOMAIN 27 — SOLID STATE PHYSICS

```
DOCUMENT ID:            PHYS-D27
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          27
DOMAIN TITLE:           Solid State Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      10,541 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 12
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics at the level of PHYS-D20; statistical mechanics at the level of PHYS-D07; electromagnetism at the level of PHYS-D11; Part 3 §§3.1–3.3 of this treatise
PRIMARY SUBJECTS       Defects and disorder, transport theory, dielectric response, semiconductor physics, magnetism in solids, surface and interface physics, terminology distinctions, misconceptions
RELATED DOMAINS:        PHYS-D07 (Statistical Mechanics), PHYS-D11 (Electromagnetism), PHYS-D13 (Electronics), PHYS-D20 (Quantum Mechanics), PHYS-D26 (Condensed Matter), PHYS-D28 (Materials), PHYS-D29 (Superconductivity), PHYS-D30 (Nanophysics), PHYS-D41 (Experimental), PHYS-D42 (Computational)
MATHEMATICAL REQUIREMENTS: Boltzmann transport equation, tensor algebra, thermodynamics of defect equilibria, Landau theory of phase transitions
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented with evidence levels inline
PRIMARY SOURCES:        Drude 1900; Boltzmann 1872; Bloch 1932; Stoner 1939/1947; Zener 1951; Anderson & Hasegawa 1955; Kondo 1964; Debye; Einstein; Clausius; Mossotti; Onsager 1931; Callen 1948; Seebeck; Peltier; Wiedemann & Franz
SECONDARY SOURCES:      Ashcroft & Mermin; Kittel; Ziman; Callaway; Phillips; Marder; Simon; Ibach & Lüth; Hook & Hall; Seeger; Smith; Cardona & Peter; Yu & Cardona; Madelung data handbook; Kröger; Nowick; Flynn; Hirth & Lothe; Hull & Bacon; Sutton & Balluffi; Blundell; Coey; Chikazumi; Morrish; Birss; Cullity & Graham; Nye; Lines & Glass; Strukov & Levanyuk; Moulson & Herbert; Mason; Cady; Jona & Shirane
KNOWN LIMITATIONS:      Installments 5–12 pending; Parts 4–15 incomplete; all citations drawn from plan/BIBLIOGRAPHY.md ([D27-B01]–[D27-B200]); five bibliography entries flagged *(VERIFY)* (B80, B83, B84, B155, B175) are excluded from citation pending verification; Anderson localization and strong-correlation physics are deferred to PHYS-D26; superconductivity depth deferred to PHYS-D29; mesoscopic transport deferred to PHYS-D30
NEXT INSTALLMENT:       PHYS-D27-Inst-05.md (Part 4 Mathematical Foundations — linear algebra/eigenproblems, Fourier analysis, group theory, complex analysis, ODE/PDE, statistical distributions, QM toolkit, crystallographic/lattice-dynamics/electronic/transport/dielectric/semiconductor/magnetic mathematics, numerical methods)
```

**Installment:** 04 · **Parts covered:** Part 3 Part B (§§3.4–3.11: defect and disorder concepts; transport concepts; dielectric concepts; semiconductor concepts; magnetic concepts; surface and interface concepts; terminology distinctions table; common misconceptions catalog) — completing Part 3 · **Evidence classification:** claims tagged (Level A–E; src: [D27-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

## Contents of this installment

- §3.4 Defect and disorder concepts — 3.4.1 point defects · 3.4.2 Frenkel/Schottky defects; defect thermodynamics · 3.4.3 dislocations · 3.4.4 grain boundaries, stacking faults, twins · 3.4.5 surface structure, reconstruction, surface states · 3.4.6 impurity levels, donors/acceptors, compensation · 3.4.7 alloy scattering, disorder, localization (→ D26)
- §3.5 Transport concepts — 3.5.1 Drude/BTE · 3.5.2 RTA, Matthiessen · 3.5.3 conductivity, mobility · 3.5.4 Hall effect · 3.5.5 magnetoresistance, Kohler's rule · 3.5.6 thermoelectric effects · 3.5.7 thermal conductivity, Wiedemann–Franz · 3.5.8 scattering mechanisms
- §3.6 Dielectric concepts — 3.6.1 polarization/susceptibility/ε · 3.6.2 electronic/ionic/orientational polarization · 3.6.3 Clausius–Mossotti, Lorentz field · 3.6.4 optical phonons, Reststrahlen · 3.6.5 ferroelectricity · 3.6.6 piezo/pyroelectricity/electrostriction
- §3.7 Semiconductor concepts — 3.7.1 intrinsic/extrinsic · 3.7.2 doping/compensation · 3.7.3 carrier statistics · 3.7.4 p–n junctions · 3.7.5 heterojunctions/quantum wells · 3.7.6 Schottky/ohmic · 3.7.7 semiconductor lasers
- §3.8 Magnetic concepts — 3.8.1 Heisenberg model · 3.8.2 Curie/Curie–Weiss · 3.8.3 itinerant/Stoner · 3.8.4 antiferromagnetism, spin waves · 3.8.5 ferrimagnetism, domains · 3.8.6 exchange mechanisms · 3.8.7 anisotropy
- §3.9 Surface and interface concepts — 3.9.1 surface energy · 3.9.2 work function, electron affinity · 3.9.3 adsorption/catalysis · 3.9.4 interfaces, grain boundaries, thin films
- §3.10 Terminology distinctions table — six pairs
- §3.11 Common misconceptions catalog
- Worked example — depletion width of a p–n junction
- Figure description — Figure 3.3 (defect types / Hall measurement schematic)

---

# PART 3 (continued) — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*Prerequisites: as for §3.1–3.3, plus elementary thermodynamics and the Drude picture of conduction (introduced here). Part 3 defines the *vocabulary* in which all later parts speak: real solids contain defects (§3.4), transport theory connects microscopic scattering to measurable coefficients (§3.5), bound charge responds to fields through polarization (§3.6), semiconductors are the engineered limit of band theory (§3.7), magnetism is a property of spin and exchange (§3.8), and surfaces/interfaces carry their own thermodynamics (§3.9). The working definitions are then crystallized into a terminology table (§3.10) and a catalog of the misconceptions most commonly encountered (§3.11).*

## 3.4 Defect and disorder concepts

### 3.4.1 Point defects: vacancies, interstitials, substitutionals

A **perfect crystal** — every site occupied exactly as the lattice prescribes — does not exist at any finite temperature. The deviation is quantified by **point defects**: zero-dimensional departures from perfect occupancy [Level A; src: [D27-B107] Kröger, [D27-B109] Nowick, [D27-B110] Flynn]. The elementary types are:

- **Vacancy**: a lattice site left empty. Its equilibrium concentration is thermally activated — in a monatomic crystal n_v/N ≈ exp(−E_f/k_BT), where E_f is the formation energy; for metals E_f ~ 1 eV gives n_v/N ~ 10⁻⁵–10⁻⁶ near melting, while covalent crystals have E_f ~ 2–4 eV and orders-of-magnitude lower vacancy fractions [Level A for the Boltzmann form; Level B for the energy ranges; src: [D27-B109], [D27-B111] Balluffi et al., [D27-B161]].
- **Interstitial**: an atom occupying a non-lattice site, typically the largest interstice. Interstitials are common in irradiated materials and in ion-implanted semiconductors, where they act as fast diffusers and deep-level traps [Level A; src: [D27-B110], [D27-B111]].
- **Substitutional impurity**: a foreign atom on a regular site — the deliberate doping of semiconductors (§3.7.2) or an unintended contaminant. Substitutionals perturb the local potential and, if charged, act as scattering and recombination centers [Level A; src: [D27-B107], [D27-B153] Seeger].

In ionic crystals the defect vocabulary doubles because of charge neutrality: defects carry effective charges relative to the perfect lattice (Kröger–Vink notation, e.g., V_Mg″ a doubly negatively charged magnesium vacancy), and isolated defects must occur in charge-compensated combinations [Level A; src: [D27-B107], [D27-B109]].

### 3.4.2 Frenkel and Schottky defects; defect thermodynamics

Two canonical defect *pairs* preserve charge neutrality in ionic crystals [Level A; src: [D27-B107], [D27-B109]]:

- **Frenkel defect**: a vacancy–interstitial pair on the same sublattice (an ion leaves its site and occupies an interstice). It dominates where the interstice is large and the lattice is loosely packed — AgBr and alkali halides are the textbook examples [Level A; src: [D27-B107]].
- **Schottky defect**: a pair of cation and anion vacancies in stoichiometric ratio (e.g., one V_Na′ + one V_Cl• in NaCl). It dominates in densely packed ionic crystals where interstitial formation is costly [Level A; src: [D27-B107], [D27-B109]].

**Defect thermodynamics** treats the equilibrium defect concentration as a free-energy minimum: the number of ways to arrange n_v vacancies among N sites contributes entropy S_conf = k_B ln[N!/(n_v!(N−n_v)!)] ≈ k_B[N ln N − n_v ln n_v − (N−n_v) ln(N−n_v)], and minimizing G = E_f n_v − TS_conf gives the Boltzmann result n_v/N = exp(−E_f/k_BT, extended with the entropy-of-formation prefactor [Level A for the derivation; src: [D27-B109], [D27-B111], [D27-B118] §30]. The same framework — formation energy, migration energy, equilibrium concentration — governs diffusion: the diffusivity D ≈ (a²ν/6) exp(−(E_f+E_m)/k_BT) is the Arrhenius law whose activation energy is measured by conductivity relaxation, tracer diffusion, and internal friction experiments [Level A for the form; Level B for prefactors; src: [D27-B108] Nowick & Burton, [D27-B110], [D27-B111]]. Defect engineering — controlling vacancy, interstitial, and impurity populations — is a first-order materials lever: it sets dopant solubility, diffusion profiles, carrier lifetimes, and radiation damage tolerance [Level B as engineering claim; src: [D27-B111], [D27-B199] → PHYS-D28].

### 3.4.3 Dislocations: edge, screw, mixed; Burgers vector

**Dislocations** are line defects — the boundary between slipped and unslipped regions of a crystal — and they are the carriers of plastic deformation [Level A; src: [D27-B112] Hirth & Lothe, [D27-B114] Hull & Bacon, [D27-B115] Cottrell]. Their defining invariant is the **Burgers vector** **b**: the lattice translation vector by which the crystal on one side of the dislocation line is displaced relative to the other. The two elementary geometries are the **edge dislocation** (extra half-plane of atoms; **b** perpendicular to the line direction) and the **screw dislocation** (**b** parallel to the line), with the general case being mixed [Level A; src: [D27-B112], [D27-B114]]. The stress field of a dislocation diverges as 1/r from its core, giving it a long-range elastic signature measurable by X-ray topography and electron microscopy [Level A; src: [D27-B112], [D27-B114]].

Dislocations interact strongly with point defects — solute atoms segregate to dislocation cores (Cottrell atmospheres), which both strengthens metals at low temperature (solution hardening) and enables recovery (climb and annihilation) at high temperature [Level A for the mechanism; Level B for quantitative strengths; src: [D27-B112], [D27-B115]]. The Peierls stress — the lattice resistance to dislocation glide — is small in close-packed metals (easy glide, ductile) and large in covalent crystals like silicon and diamond (brittle, unless dislocation nucleation is engineered) [Level A; src: [D27-B112], [D27-B114]]. Dislocation theory connects solid-state physics to mechanical metallurgy and to the physics of crystal growth; its full development is shared with PHYS-D28 [Level B for the cross-domain note; src: [D27-B112]–[D27-B116]].

### 3.4.4 Grain boundaries; stacking faults; twins

**Grain boundaries** are interfaces between crystallites of different orientation in a polycrystal. They are regions of disrupted bonding — higher energy than the crystal interior — that scatter electrons and phonons, impede dislocation motion (the Hall–Petch strengthening, §7.3), and provide fast diffusion paths and heterogeneous nucleation sites [Level A for the qualitative structure; Level B for energy magnitudes ~0.1–1 J/m² depending on boundary character; src: [D27-B116] Sutton & Balluffi]. Special boundaries — coherent twin boundaries and low-angle boundaries built from dislocation arrays — have much lower energy and weaker scattering than general high-angle boundaries; the energy depends on the **coincidence-site-lattice** description of the misorientation [Level A; src: [D27-B116]].

**Stacking faults** are planar defects where the stacking sequence of close-packed planes is locally wrong: in FCC the perfect sequence is ABCABC…, and a single insertion of A (ABCAB|CABC…) creates a stacking fault bounded by partial dislocations [Level A; src: [D27-B112], [D27-B117]]. Stacking-fault energy is a materials fingerprint — low in austenitic stainless steels and some HEAs, high in many ordered alloys — and controls work hardening, twinning, and phase stability [Level A for the concept; Level B for energetics; src: [D27-B112], [D27-B161]]. **Twins** are mirror-symmetric regions of the crystal related by reflection in a plane; mechanical twins form under stress (notably in hcp metals and low-temperature steels), while growth twins are common in diamond, calcite, and semiconductor epilayers [Level A; src: [D27-B117], [D27-B141]].

### 3.4.5 Surface structure; surface reconstruction; surface states

A surface is a defect with a face: the periodicity of the bulk ends, bonds dangle, and the surface relaxes and **reconstructs** into a new periodicity of its own [Level A; src: [D27-B85] Somorjai, [D27-B87] Woodruff & Delchar]. Reconstruction is classified as *missing-row* (e.g., Si(111) 2×1, where surface atoms pair up into π-bonded chains), *added-row*, or *adatom* type, and is driven by the elimination of dangling-bond energy [Level A; src: [D27-B85], [D27-B87]]. The dangling bonds also produce **surface states** — electronic states localized at the surface inside the bulk band gap — whose filling determines surface conductivity and reactivity; the Shockley surface state of the nearly-free-electron model (tangentially localized, derived from the band-gap states pushed out of the projected bulk bands) is the canonical example [Level A for the existence; Level B for quantitative detail; src: [D27-B118], [D27-B87]]. Surface states are directly imaged by scanning tunneling spectroscopy and by angle-resolved photoemission (§2.7, §8.6) [Level A; src: [D27-B73] Wiesendanger, [D27-B71] Tanaka, [D27-B187]].

### 3.4.6 Impurity levels; donor/acceptor states; compensation

A substitutional impurity in a semiconductor creates localized electronic levels in the band gap. A **donor** (e.g., P on a Si site) binds its extra electron weakly and ionizes at room temperature, donating an electron to the conduction band; an **acceptor** (e.g., B on a Si site) binds a hole and ionizes to accept an electron from the valence band [Level A; src: [D27-B153], [D27-B159] Cardona & Peter]. The impurity level depth E_D or E_A below the band edge follows from hydrogenic scaling — E ≈ 13.6 eV × (m*/m_e)/(ε_r²) — giving ~tens of meV for shallow dopants in Si (ε_r ≈ 11.7, m* ≈ 0.3–1 m_e) and much deeper levels for non-hydrogenic centers such as Au, Fe, or transition metals in Si [Level B for the hydrogenic estimate; Level A for the concept; src: [D27-B153], [D27-B158] Lundstrom, [D27-B159]]. Deep levels act as recombination and trapping centers and are characterized by techniques such as deep-level transient spectroscopy [Level A for DLTS existence; Level B for details; src: [D27-B159], [D27-B161]].

**Compensation** occurs when a semiconductor contains both donor- and acceptor-type impurities: the shallower level compensates the deeper one, reducing the net carrier density below the doping level. Compensation is used deliberately (e.g., to set carrier density precisely or to create semi-insulating GaAs by EL2 deep donors) and arises accidentally in imperfect material [Level A; src: [D27-B153], [D27-B161]]. In wide-bandgap and oxide semiconductors, compensation limits achievable doping — a persistent materials constraint [Level B; src: [D27-B159], [D27-B161]].

### 3.4.7 Alloy scattering; disorder; localization (→ D26)

In a random alloy A_{1−x}B_x the periodic potential itself is disordered: the lattice remains periodic on average, but the local potential varies from site to site. This produces (i) **alloy scattering** — a momentum relaxation mechanism distinct from phonon and impurity scattering, with a characteristic temperature dependence; and (ii) fluctuations in the band edges that broaden optical transitions (alloy broadening) [Level A; src: [D27-B118], [D27-B158]]. In the extreme limit — amorphous or sufficiently disordered systems — electronic states can become **localized**: Anderson's argument that sufficiently strong disorder localizes all states in one and two dimensions, and produces a mobility edge in three dimensions [Level A for the theorem statement; deep theory deferred to PHYS-D26; src: [D27-B123] Marder, [D27-B195] cross-reference]. Variable-range hopping conduction (Mott's T^{−1/4} law) and the Ioffe–Regel criterion are the transport signatures; the full many-body and topological aspects of localization are assigned to PHYS-D26 [Level A for the framework boundary; src: [D27-B123], [D27-B148] Girvin & Yang].

## 3.5 Transport concepts

### 3.5.1 Drude model; Boltzmann transport equation

The **Drude model** (1900) treats conduction electrons as a classical gas: between collisions with a mean time τ, electrons accelerate in the field and share momentum through collisions, giving conductivity

$$\sigma = \frac{ne^2\tau}{m_e}. \tag{3.13}$$

It explains Ohm's law and the qualitative T-dependence of metallic resistivity but fails quantitatively on heat capacity, the Wiedemann–Franz ratio's temperature dependence, and the sign of the Hall coefficient in some metals [Level A for what Drude gets right and wrong; src: [D27-B118] §1, [D27-B127] Seitz]. The **Boltzmann transport equation** (BTE) is the rigorous semiclassical framework: the distribution function f(**r**, **k**, t) obeys

$$\frac{\partial f}{\partial t} + \dot{\mathbf{r}}\cdot\nabla_{\mathbf{r}} f + \dot{\mathbf{k}}\cdot\nabla_{\mathbf{k}} f = \left(\frac{\partial f}{\partial t}\right)_{\mathrm{coll}}, \tag{3.14}$$

where the streaming terms follow from the semiclassical equations of motion (ħ**k̇** = −e**E** − e**v**×**B**) and the collision integral contains all scattering processes [Level A; src: [D27-B119] Ziman, [D27-B118], [D27-B74] Ziman *Electrons and Phonons*]. Linearizing f = f_0 + f_1 around the Fermi–Dirac distribution and solving gives transport coefficients as Fermi-surface averages weighted by the scattering rate [Level A; src: [D27-B119], [D27-B158] Lundstrom].

### 3.5.2 Relaxation-time approximation; Matthiessen's rule

The simplest closure of the BTE is the **relaxation-time approximation** (RTA): the collision integral is replaced by −f_1/τ, asserting that any perturbation of the distribution decays exponentially with a single momentum-independent time τ. RTA is exact only for elastic, isotropic scattering and is otherwise an approximation whose quality depends on the process; it nonetheless yields the standard formulas for σ, κ, and the thermoelectric coefficients [Level A for the approximation and its limits; src: [D27-B119], [D27-B118], [D27-B158]]. The semiclassical equations with a τ give the transport distribution function Σ(E) = v²(E)τ(E)g(E), from which σ = e²∫Σ(E)(−∂f/∂E)dE — the form used by all modern transport codes [Level A; src: [D27-B158], [D27-B177] Quantum ESPRESSO for implementation].

**Matthiessen's rule** states that independent scattering rates add: 1/τ = Σ_i 1/τ_i, so resistivities add: ρ = Σ_i ρ_i. It is a consequence of RTA, not a general theorem — it fails when scattering processes are coupled (e.g., electron–phonon and impurity scattering in the same channel) and when the τ's are energy-dependent in correlated ways; experimental violations are well documented [Level A for the statement and its approximate nature; src: [D27-B119], [D27-B118]].

### 3.5.3 Electrical conductivity; carrier mobility

The Drude/RTA result for a simple metal is σ = ne²τ/m*. For semiconductors the same formula applies with the carrier density n given by doping statistics rather than by one-electron-per-atom: σ_n = n e μ_n with the **mobility** μ = eτ/m* (units m²·V⁻¹·s⁻¹). Mobilities in Si at 300 K are ~1400 cm²/V·s for electrons and ~450 cm²/V·s for holes; in GaAs ~8500 and ~400 cm²/V·s; in graphene, mobilities exceeding 10⁴ cm²/V·s are routine in clean samples [Level B; src: [D27-B153], [D27-B159], [D27-B161], [D27-B52]]. Mobility is limited by the scattering mechanisms of §3.5.8; its temperature dependence — μ ∝ T^{−3/2} for acoustic-phonon-limited transport, μ ∝ T^{+3/2} for ionized-impurity-limited transport at low T — is a diagnostic tool for identifying the dominant mechanism [Level A for the signatures; Level B for exponents; src: [D27-B153], [D27-B119]].

### 3.5.4 Hall effect; Hall coefficient; Hall mobility

The **Hall effect** — a transverse voltage V_H = IB/(n e t) when current I flows in a sample of thickness t in magnetic field B — follows from the Lorentz force deflecting carriers to the sample edges. The **Hall coefficient** R_H = E_y/(j_x B_z) = 1/(ne) for a single carrier type (in SI units, m³/C); its *sign* gives the carrier type and its magnitude the density — provided one carrier dominates [Level A; src: [D27-B118], [D27-B153]]. For two carrier types the Hall coefficient is

$$R_H = \frac{1}{e}\,\frac{p\,\mu_p^2 - n\,\mu_n^2}{(p\,\mu_p + n\,\mu_n)^2}, \tag{3.15}$$

which reduces to 1/(ne) in the single-carrier limit but can change sign with temperature in compensated samples or near intrinsic conduction [Level A; src: [D27-B118], [D27-B153]]. The **Hall mobility** μ_H = |R_H|σ combines Hall and resistivity measurements to extract μ without knowing n independently — the standard characterization of semiconductor wafers [Level A; src: [D27-B153], [D27-B161]]. At high fields the Hall coefficient saturates to 1/(ne) even in two-carrier systems; the full magnetotransport analysis is treated in §4.5 and PHYS-D30 for mesoscopic Hall geometries [Level A; src: [D27-B119], [D27-B123]].

### 3.5.5 Magnetoresistance; Kohler's rule

**Magnetoresistance** is the change of longitudinal resistivity in a magnetic field, Δρ/ρ = (ρ(B) − ρ(0))/ρ(0). For a single isotropic carrier band it vanishes at low field (the transverse Hall field exactly cancels the Lorentz deflection); nonzero magnetoresistance requires either two carrier types (electrons and holes deflect oppositely and cannot be compensated by one transverse field) or anisotropic Fermi surfaces (the cyclotron orbits sample different parts of the Fermi surface) [Level A; src: [D27-B118], [D27-B119]]. In metals Δρ/ρ often scales as (μB)² at low field, and **Kohler's rule** — the empirical scaling Δρ/ρ = F(B/ρ₀) — organizes data across temperatures by collapsing curves when the field is scaled by the zero-field resistivity; its breakdown signals changes in the scattering mechanism [Level A for the rule and its use; Level B for its empirical status; src: [D27-B118], [D27-B25]–[D27-B26] for the oscillatory magnetotransport of §2.4].

### 3.5.6 Thermoelectric effects: Seebeck, Peltier, Thomson

Three reciprocal phenomena convert between heat and electricity [Level A; src: [D27-B30] Onsager, [D27-B31] Callen, [D27-B75] Ioffe, [D27-B76] Goldsmid]:

- **Seebeck effect**: a temperature gradient ∇T produces an electric field E = −S∇T (open circuit). The Seebeck coefficient S measures the entropy per carrier; for a degenerate metal S ∝ T and small (~μV/K), while for a nondegenerate semiconductor S ≈ (k_B/e)(ln(N_c/n) + const) can reach ~mV/K and changes sign between n- and p-type [Level A for the framework; Level B for magnitudes; src: [D27-B76], [D27-B159]].
- **Peltier effect**: a current through a junction of two materials absorbs or releases heat at rate Πj with Π = ST — the first of the **Onsager reciprocal relations**, which are the deep reason the three effects are not independent [Level A; src: [D27-B30], [D27-B31]].
- **Thomson effect**: heat absorbed per unit volume in a current-carrying conductor with a temperature gradient, q̇ = τ j·∇T, the single-material analogue of Peltier [Level A; src: [D27-B30], [D27-B118]].

Thermoelectric *devices* exploit S to convert waste heat to power with efficiency limited by the figure of merit ZT = S²σT/κ; the best materials (Bi₂Te₃ alloys, skutterudites, SnSe) reach ZT ~ 2–3 near 700–900 K, still below the Carnot bound but of industrial interest [Level B; src: [D27-B78] Snyder & Toberer, [D27-B77], [D27-B79]].

### 3.5.7 Thermal conductivity; Wiedemann–Franz law

Heat is carried by both electrons (κ_e) and phonons (κ_l): κ = κ_e + κ_l. For metals κ_e dominates; for insulators and semiconductors κ_l dominates and phonon scattering (boundary, isotope, anharmonic) controls it [Level A; src: [D27-B118], [D27-B119]]. The **Wiedemann–Franz law** states that at high temperature and for elastic scattering,

$$\frac{\kappa_e}{\sigma T} = L = \frac{\pi^2 k_B^2}{3e^2} = 2.44\times10^{-8}\ \mathrm{W\,\Omega\,K^{-2}}, \tag{3.16}$$

where L is the **Lorenz number** — a universal constant derivable from the free-electron model that remarkably survives into interacting systems at high T because both κ_e and σ are controlled by the same τ at the Fermi surface [Level A for the derivation and its limits; src: [D27-B5] Wiedemann & Franz, [D27-B6] Lorenz, [D27-B118]]. Deviations from L at low T — where κ_e is limited by phonon emission while σ sees only elastic impurity scattering — are a standard probe of electron–phonon coupling [Level B; src: [D27-B118], [D27-B163]].

### 3.5.8 Scattering mechanisms: the mobility-limiting processes

The momentum-relaxation rate 1/τ = Σ_i 1/τ_i is built from identifiable mechanisms, each with a distinct energy and temperature dependence [Level A; src: [D27-B118], [D27-B119], [D27-B153]]:

| Mechanism | Origin | Typical μ(T) scaling | Affects |
|---|---|---|---|
| Acoustic-phonon scattering | deformation potential; screened piezoelectric | μ ∝ T^{−3/2} (nonpolar); T^{−1} (piezo) | all carriers; dominates high-T in nonpolar semiconductors |
| Optical-phonon / polar-optical scattering | Fröhlich coupling to LO phonons | activated ~exp(ℏω_LO/k_BT) above threshold | polar semiconductors (GaAs, GaN) |
| Ionized-impurity scattering | Coulomb field of dopants | μ ∝ T^{+3/2} at low T | doped samples at low T; dominates compensated material |
| Neutral-impurity scattering | short-range potential of neutral defects | μ ≈ const or weak T-dep | irradiated/compensated material |
| Alloy scattering | random potential of mixed sublattice | μ ∝ T^{−1/2} roughly | III–V and II–VI alloys |
| Boundary / surface scattering | sample surfaces, interfaces | μ ∝ T^0 (Casimir regime) or size-limited | thin films, nanowires, mesoscopic samples |
| Intervalley scattering | phonon-assisted valley transfer | activated | multivalley semiconductors (Si, Ge) |
| Electron–electron / carrier–carrier | Coulomb scattering | small at low density | high-density 2DEGs, hydrodynamic regime |

Identification of the dominant mechanism from the temperature and doping dependence of μ is one of the standard diagnostic exercises of semiconductor characterization (§8.3) [Level A; src: [D27-B153], [D27-B159], [D27-B158]].

## 3.6 Dielectric concepts

### 3.6.1 Polarization; susceptibility; dielectric constant

When an electric field **E** is applied to an insulator, bound charges displace: the material acquires a **polarization** **P** (dipole moment per unit volume) that produces bound surface charge σ_b = **P**·n̂ and bound volume charge ρ_b = −∇·**P** [Level A; src: [D27-B118] §18, [D27-B11] Clausius]. The linear response is **P** = χ_e ε_0 **E**, defining the **electric susceptibility** χ_e (dimensionless, tensor in anisotropic crystals), and the **dielectric constant** (relative permittivity) ε_r = 1 + χ_e relates the displacement field **D** = ε_0**E** + **P** = ε_0 ε_r **E** [Level A; src: [D27-B118], [D27-B140] Nye for tensor form]. In anisotropic crystals ε_r is a symmetric second-rank tensor whose principal values define the optical indicatrix (§7.9, [D27-B92] Buerger); in ferroelectrics it depends on field history (hysteresis, §3.6.5) [Level A; src: [D27-B140], [D27-B142]].

### 3.6.2 Electronic, ionic, orientational polarization

Polarization has three physically distinct mechanisms, distinguished by their time scales and by which susceptibility they contribute to [Level A; src: [D27-B118], [D27-B142]]:

- **Electronic polarization**: displacement of electron clouds relative to nuclei — responds at optical frequencies (~10¹⁵ Hz), present in all materials, described by the atomic polarizability α.
- **Ionic polarization**: relative displacement of positive and negative ions — responds at infrared frequencies (~10¹²–10¹³ Hz, the Reststrahlen band §3.6.4), important in ionic crystals.
- **Orientational polarization**: alignment of permanent molecular dipoles — present only in polar molecular solids (ice, organic crystals) and in ferroelectrics above their transition; responds at microwave/radio frequencies and is frozen out at high frequency because the dipoles cannot follow.

The total static dielectric constant is the sum of all contributions that can follow the field: ε_r(0) = 1 + χ_electronic + χ_ionic + χ_orientational. The classic example is water: ε_r ≈ 80 at DC (orientational contribution dominant), falling through the microwave and IR steps to ~1.8 in the visible where only electronic polarization remains [Level B for the water values; Level A for the mechanism; src: [D27-B118], [D27-B164] Kaye & Laby].

### 3.6.3 Clausius–Mossotti relation; Lorentz local field

The link between microscopic polarizability α and macroscopic ε_r is the **Clausius–Mossotti relation** [D27-B7] Clausius, [D27-B8] Mossotti, [D27-B9] Lorenz:

$$\frac{\varepsilon_r - 1}{\varepsilon_r + 2} = \frac{N\alpha}{3\varepsilon_0}, \tag{3.17}$$

where N is the number density of polarizable units. Its derivation requires the **Lorentz local field** **E**_loc = **E** + **P**/(3ε_0) — the field at a molecule is the macroscopic field plus the field of a cavity in polarized matter — which is exact only for cubic (or spherical-cavity) symmetry and fails near polar molecules and in anisotropic crystals [Level A; src: [D27-B118], [D27-B9]]. The Onsager reaction-field correction generalizes the local field for polar liquids; the Lorentz–Lorenz relation is the optical-frequency analogue [Level A; src: [D27-B7]–[D27-B9], [D27-B118]]. The Clausius–Mossotti relation explains the striking fact that ε_r − 1 is proportional to density N: gases and vapors obey it well, while condensed phases deviate because the local-field assumption breaks down [Level A; src: [D27-B118]].

### 3.6.4 Optical phonons; Reststrahlen bands

In ionic crystals the transverse-optical (TO) phonon couples directly to light because it produces an oscillating dipole moment. The dielectric function in the phonon region takes the damped-oscillator form

$$\varepsilon(\omega) = \varepsilon_\infty + \frac{(\varepsilon_0 - \varepsilon_\infty)\,\omega_{TO}^2}{\omega_{TO}^2 - \omega^2 - i\gamma\omega}, \tag{3.18}$$

where ε_0 is the static dielectric constant, ε_∞ the high-frequency (electronic-only) value, ω_TO the transverse-optical phonon frequency, and γ the damping [Level A; src: [D27-B117], [D27-B132], [D27-B146] Mason]. Between ω_TO and the longitudinal-optical frequency ω_LO (set by the Lyddane–Sachs–Teller relation ω_LO²/ω_TO² = ε_0/ε_∞) the dielectric function is negative — the material is totally reflecting — producing the **Reststrahlen band**, the strong IR reflection characteristic of ionic crystals [Level A; src: [D27-B117], [D27-B146], [D27-B162] Palik]. Reststrahlen spectroscopy is a standard probe of phonon frequencies and of surface phonon polaritons (§3.9); the same oscillator structure underlies the exciton-polariton bands of semiconductors [Level A; src: [D27-B93] Agranovich & Ginzburg].

### 3.6.5 Ferroelectricity; spontaneous polarization; hysteresis

A **ferroelectric** is an insulator that possesses a spontaneous polarization **P**_s switchable by an applied electric field — the electric analogue of ferromagnetism [Level A; src: [D27-B62] Jona & Shirane, [D27-B142] Lines & Glass]. Below the **Curie temperature** T_c the crystal undergoes a displacive or order–disorder phase transition from a paraelectric (nonpolar) to a polar phase, with **P**_s(T) following a Landau-like temperature dependence (often close to (T_c − T)^{1/2} in mean field, modified by fluctuations) [Level A for the framework; Level B for exponents; src: [D27-B66] Bruce & Cowley, [D27-B67] Blinc & Žekš, [D27-B144]]. The defining measurement is the **hysteresis loop**: P vs E traces a loop whose remanent polarization P_r and coercive field E_c are materials parameters (BaTiO₃: P_s ≈ 0.26–0.39 C/m² depending on orientation, E_c ~ 0.1–1 kV/cm in ceramics; Pb(Zr,Ti)O₃ "PZT" reaches d₃₃ coefficients of hundreds of pC/N — §3.6.6) [Level B for values; src: [D27-B161], [D27-B163], [D27-B145] Moulson & Herbert].

Ferroelectricity requires a polar crystal class — of the 21 non-centrosymmetric point groups only 10 are polar — and in real materials the polarization is organized into **domains** separated by domain walls, whose motion produces the hysteresis and the acoustic emission that accompanies switching [Level A; src: [D27-B62], [D27-B142], [D27-B138] Birss]. The modern theory of polarization — recognizing that **P** is not a bulk property of a periodic crystal but a Berry-phase/branch-cut quantity — resolves the long-standing "polarization quantum" ambiguity and underlies first-principles ferroelectric design [Level A for the framework; src: [D27-B39] King-Smith & Vanderbilt, [D27-B40] Resta].

### 3.6.6 Piezoelectricity; pyroelectricity; electrostriction

**Piezoelectricity** is the linear coupling between stress and polarization (or strain and field): applying stress σ produces polarization P_i = d_ijk σ_jk, and applying field E produces strain x_jk = d_kij E_i, with d the third-rank piezoelectric tensor [Level A; src: [D27-B10] Curie & Curie 1880, [D27-B147] Cady, [D27-B63] Jaffe et al.]. Because a third-rank tensor is odd under inversion, piezoelectricity is forbidden in centrosymmetric crystals — the same symmetry condition as ferroelectricity, though piezoelectrics need not be polar and need not show a hysteresis loop [Level A; src: [D27-B138], [D27-B140]]. All ferroelectrics are piezoelectric, but the converse fails: quartz (SiO₂) is piezoelectric but not ferroelectric because its polar axis is not switchable (the two orientations are not related by a field-switchable polarization reversal in the same sense) [Level A; src: [D27-B142], [D27-B147]]. The converse coefficients g, h, e complete the four-tensor description; the d₃₃ coefficient of PZT ceramics (~200–600 pC/N) is the figure of merit for actuator applications [Level B for the value range; src: [D27-B63], [D27-B145]].

**Pyroelectricity** is the change of spontaneous polarization with temperature, p_i = dP_i/dT — present in all polar crystals (pyroelectrics), of which ferroelectrics are a subset with switchable polarization. Pyroelectric detectors exploit the current i = p·A·dT/dt on heating a crystal of area A; the effect is used in infrared sensors and in the original Curie–Curie experiments on Rochelle salt that founded ferroelectricity [Level A; src: [D27-B10], [D27-B62], [D27-B142]]. **Electrostriction** is the *quadratic* field–strain coupling x = M E², present in all materials including centrosymmetric ones, and is often mistaken for piezoelectricity in experiments — a common misconception addressed in §3.11 [Level A; src: [D27-B147], [D27-B140]].

## 3.7 Semiconductor concepts

### 3.7.1 Intrinsic vs extrinsic semiconductors

An **intrinsic semiconductor** is a pure, undoped crystal in which conduction occurs through thermally excited electron–hole pairs across the band gap E_g. The intrinsic carrier density n_i = √(N_c N_v) exp(−E_g/2k_BT) is small at room temperature — ~10¹⁰ cm⁻³ in Si (E_g = 1.12 eV), ~10⁶ cm⁻³ in GaAs (E_g = 1.42 eV) — and doubles roughly every ~8–11 K; its temperature sensitivity is what makes semiconductor devices thermally fragile and also what makes them useful as temperature sensors [Level B for n_i values; Level A for the formula; src: [D27-B153], [D27-B159], [D27-B161]]. An **extrinsic semiconductor** is doped: donor impurities provide electrons (n-type), acceptors provide holes (p-type), and the carrier density is fixed by the dopant concentration rather than by thermal activation across the full gap [Level A; src: [D27-B153], [D27-B154] Smith].

### 3.7.2 Doping; donors, acceptors, compensation

**Doping** is the controlled introduction of substitutional impurities at concentrations from ~10¹⁴ to ~10²¹ cm⁻³ — a parts-per-billion to percent-level perturbation that changes the electrical character by orders of magnitude [Level A; src: [D27-B153], [D27-B157] Sze]. Donors (group-V atoms in Si: P, As, Sb) introduce shallow levels just below the conduction band; acceptors (group-III: B, Al, Ga, In) introduce shallow levels just above the valence band. The **ionization energy** is small (~45 meV for P in Si) so dopants are fully ionized at room temperature, making n ≈ N_D and p ≈ N_A the working relations [Level B for energies; src: [D27-B153], [D27-B161]]. **Compensation** — the presence of both donor and acceptor species — reduces the net carrier density to |N_D − N_A| and is exploited in device design and encountered in imperfect crystals (§3.4.6) [Level A; src: [D27-B153]].

### 3.7.3 Carrier statistics; Fermi–Dirac distribution; effective density of states

The carrier densities follow from the Fermi–Dirac distribution f(E) = [exp((E−μ)/k_BT)+1]⁻¹ integrated over the band density of states. In the nondegenerate limit (μ well inside the gap, f ≪ 1) the integrals yield

$$n = N_c\,e^{-(E_c-E_F)/k_BT}, \qquad p = N_v\,e^{-(E_F-E_v)/k_BT}, \tag{3.19}$$

where the **effective densities of states** N_c = 2(2πm_e^*k_BT/h²)^{3/2} and N_v are the DOS-weighted band-edge densities, ~2.8×10¹⁹ cm⁻³ in Si at 300 K [Level A for the derivation; Level B for Si values; src: [D27-B153], [D27-B118], [D27-B155] (VERIFY — excluded)]. The product law np = n_i² holds in equilibrium regardless of doping — a consequence of detailed balance that underlies every junction calculation [Level A; src: [D27-B153]]. In the degenerate limit (heavily doped or 2D systems) the Boltzmann approximation fails and the full Fermi–Dirac integral must be used; in 2D the density of states is constant and the statistics reduce to a logarithmic form [Level A; src: [D27-B123], [D27-B158]].

### 3.7.4 p–n junctions; depletion region; built-in potential

A **p–n junction** is the interface between p- and n-type regions of the same semiconductor — the simplest rectifying device and the conceptual foundation of all semiconductor electronics [Level A; src: [D27-B28] Shockley 1949, [D27-B29] Shockley 1950, [D27-B153]]. At equilibrium the Fermi level is flat across the junction; the band bending that results produces a **built-in potential**

$$V_{bi} = \frac{k_BT}{e}\ln\left(\frac{N_A N_D}{n_i^2}\right), \tag{3.20}$$

typically 0.5–0.8 V in Si at 300 K for doping ~10¹⁶–10¹⁸ cm⁻³ [Level A for the derivation; Level B for values; src: [D27-B153], [D27-B161]]. The transition region — the **depletion region** — is depleted of mobile carriers over a width W = √(2ε_rε_0 V_bi/e)(1/N_A + 1/N_D)^{1/2}, typically ~0.3–1 μm, and supports a built-in field that sweeps minority carriers to their collecting side [Level A; src: [D27-B153], [D27-B157]]. Under forward bias the barrier is lowered and current flows exponentially, J = J_0[exp(eV/k_BT) − 1] — the **diode equation**, whose ideality factor n ≈ 1 in good devices and >1 when recombination in the depletion region dominates [Level A; src: [D27-B28], [D27-B153]]. The worked example below computes a real depletion width.

### 3.7.5 Heterojunctions; band alignment; quantum wells

A **heterojunction** joins two different semiconductors; its physics is governed by the **band alignment** — how the conduction and valence band edges of the two materials line up at the interface, classified as type I (straddling), type II (staggered), or type III (broken gap) [Level A; src: [D27-B190] Alferov Nobel lecture, [D27-B159], [D27-B161]]. The alignment is set by the difference in **electron affinity** and the interface dipole; it is tabulated (Anderson's rules, with corrections) and is the design parameter of every modern device [Level B for the empirical rules; Level A for the framework; src: [D27-B159], [D27-B190]]. A thin layer of wide-gap material sandwiched between narrow-gap material forms a **quantum well**: carriers are confined in one dimension, their motion quantized into subbands, and the effective dimensionality drops to 2D — the platform of the 2D electron gas, the quantum Hall effect (§2.7.6), and high-mobility transistors (HEMTs, which won the 2000 Nobel Prize to Alferov and Kroemer) [Level A; src: [D27-B190], [D27-B52], [D27-B123]].

### 3.7.6 Schottky barriers; ohmic contacts

A metal–semiconductor junction forms a **Schottky barrier** of height φ_B = Φ_m − χ_s (metal work function minus semiconductor electron affinity, for an n-type ideal case) when the barrier exceeds ~0.3 eV; current flows by thermionic emission over the barrier or tunneling through it [Level A for the framework; Level B for the ideal relation's accuracy — real barriers are pinned by interface states, the Bardeen limit; src: [D27-B153], [D27-B156] Pierret, [D27-B157]]. An **ohmic contact** is achieved when the barrier is made transparent — by heavy doping (thin barrier, tunneling), by choosing a metal with matching work function, or by alloying — and is a routine but critical process step in every device [Level A; src: [D27-B156], [D27-B157]].

### 3.7.7 Semiconductor lasers; population inversion; threshold current

A **semiconductor laser** is a p–n junction (or heterostructure) in which injected carriers form a **population inversion** in the active region, and stimulated emission provides optical gain that exceeds cavity losses above a threshold current density J_th [Level A; src: [D27-B190], [D27-B157]]. The threshold condition is g_th = α_i + (1/2L)ln(1/R_1R_2), where g_th is the required material gain, α_i the internal loss, L the cavity length, and R_1, R_2 the facet reflectivities — the gain must supply both internal absorption and the mirror out-coupling [Level A; src: [D27-B157], [D27-B190]]. Double-heterostructure lasers (Alferov, Kroemer) confine both carriers and photons in the active region, reducing J_th by orders of magnitude and enabling continuous-wave room-temperature operation — the physics behind every fiber-optic link and laser pointer [Level A; src: [D27-B190]]. The rate-equation model and the full device physics are treated in §4.7 and §6.7; here the concept level suffices [Level A; src: [D27-B157]].

## 3.8 Magnetic concepts

### 3.8.1 Local-moment magnetism; Heisenberg model

In many solids — ionic compounds, rare-earth metals, transition-metal oxides — magnetism resides in **local moments**: atomic or ionic spins **S**_i localized on lattice sites, interacting through the **Heisenberg Hamiltonian**

$$H = -\sum_{i,j} J_{ij}\,\mathbf{S}_i\cdot\mathbf{S}_j - g\mu_B\sum_i \mathbf{B}\cdot\mathbf{S}_i, \tag{3.21}$$

where J_{ij} is the exchange integral between sites i and j and the second term is the Zeeman coupling [Level A; src: [D27-B134] Blundell, [D27-B136] Chikazumi, [D27-B135] Coey]. J > 0 favors parallel alignment (ferromagnetism), J < 0 antiparallel (antiferromagnetism); the exchange interaction itself is electrostatic in origin — the Pauli principle combined with Coulomb repulsion makes the spin-singlet and spin-triplet orbital states have different energies — which is why it is so strong (effective fields ~10³ T) despite being "magnetic" in name only [Level A; src: [D27-B134], [D27-B137] Morrish].

### 3.8.2 Curie law; Curie–Weiss law; paramagnetism

Noninteracting local moments (J_{ij} ≈ 0) are **paramagnetic**: in a field they align partially, giving magnetization M = N g μ_B J B_J(x) with the Brillouin function B_J(x), x = gμ_B JB/k_BT. At high T (x ≪ 1) this reduces to the **Curie law**

$$\chi = \frac{M}{H} = \frac{C}{T}, \qquad C = \frac{N g^2\mu_B^2 J(J+1)}{3k_B}, \tag{3.22}$$

with C the Curie constant — the 1/T susceptibility that is the signature of free local moments [Level A; src: [D27-B17] Pauli paramagnetism paper, [D27-B134], [D27-B137]]. Real materials show the **Curie–Weiss law** χ = C/(T − θ): the Weiss temperature θ measures the mean exchange field, θ > 0 for ferromagnetic coupling, θ < 0 for antiferromagnetic [Level A; src: [D27-B134], [D27-B137]]. Two other paramagnetisms must be distinguished: **Pauli paramagnetism** of itinerant electrons (χ ~ constant, temperature-independent, small — the Pauli spin susceptibility of the free-electron gas) and **Van Vleck paramagnetism** of ions with nonmagnetic ground states mixed by the field [Level A; src: [D27-B134], [D27-B137], [D27-B17]].

### 3.8.3 Itinerant magnetism; Stoner model; spin-polarized bands

In metals the magnetism is carried by the conduction electrons themselves — **itinerant** or band magnetism — described by the **Stoner model**: exchange splits the spin-up and spin-down bands by ΔE = I M (I the Stoner exchange integral, M the magnetization), and ferromagnetism occurs when the exchange gain exceeds the kinetic-energy cost of transferring electrons between spin subbands. The instability condition is the **Stoner criterion**

$$U\,N(E_F) > 1, \tag{3.23}$$

where U is the effective interaction and N(E_F) the density of states at the Fermi level per spin — ferromagnetism is favored by high N(E_F), which is why Fe, Co, and Ni (transition metals with narrow d-bands and high N(E_F)) are ferromagnetic while the nearly-free-electron metals are not [Level A for the criterion; Level B for the detailed band picture; src: [D27-B57] Stoner, [D27-B58] Slater, [D27-B134], [D27-B135]]. The result is **spin-polarized bands**: exchange splitting of order 1–2 eV in Fe pushes the majority-spin d-band below E_F while the minority-spin d-band straddles it, giving the ~2.2 μ_B moment per Fe atom — less than the ionic 4 μ_B because the d-electrons are partly itinerant [Level B for values; src: [D27-B134], [D27-B161]].

### 3.8.4 Antiferromagnetism; Néel state; spin waves

In an **antiferromagnet** the exchange coupling favors antiparallel alignment of neighboring spins; the ground state is the **Néel state** with two interpenetrating sublattices magnetized oppositely, producing zero net magnetization but a doubled magnetic unit cell [Level A; src: [D27-B134], [D27-B136]]. Below the **Néel temperature** T_N the susceptibility is anisotropic — χ_⊥ ≈ const, χ_∥ ∝ 1/T — and neutron diffraction reveals magnetic Bragg peaks at positions forbidden by the chemical structure alone (the first observation, Shull 1949, is recorded in Part 2) [Level A; src: [D27-B90] Marshall & Lovesey, [D27-B91] Squires]. The elementary excitations of an antiferromagnet are **antiferromagnetic spin waves** (magnons) with a linear dispersion ω ∝ k at long wavelength — acoustic-like Goldstone modes of the broken spin-rotation symmetry — in contrast to the quadratic ω ∝ k² of ferromagnetic magnons [Level A; src: [D27-B56] Bloch, [D27-B134], [D27-B136]].

### 3.8.5 Ferrimagnetism; magnetic domains; hysteresis

**Ferrimagnetism** is the intermediate case: antiparallel sublattice magnetizations of *unequal* magnitude, giving a net moment — the mechanism of magnetite Fe₃O₄ (the first known magnetic material, known to Thales ~600 BCE), of garnets, and of the spinel ferrites used in transformers and magnetic recording [Level A; src: [D27-B134], [D27-B137], [D27-B139] Cullity & Graham]. Ferrimagnets combine high magnetization with low conductivity (insulating ferrites are ideal for high-frequency transformers) and are the workhorses of magnetic-core electronics [Level B; src: [D27-B139]].

**Magnetic domains** are regions of uniform magnetization separated by domain walls; they exist because the magnetostatic (demagnetizing) energy of a uniformly magnetized sample is large, and subdividing into domains reduces the stray field. The domain structure is determined by the competition of exchange energy (favors alignment), magnetocrystalline anisotropy (favors easy axes), and magnetostatic energy (favors flux closure) [Level A; src: [D27-B134], [D27-B139], [D27-B138]]. Applying a field moves domain walls and rotates magnetization, producing the **hysteresis loop** with saturation magnetization M_s, remanence M_r, and coercivity H_c — the three parameters that classify a material as soft (small H_c, transformer cores) or hard (large H_c, permanent magnets) [Level A; src: [D27-B139], [D27-B137]].

### 3.8.6 Exchange interactions: direct, superexchange, double exchange, RKKY

The microscopic mechanisms that produce the J_{ij} of §3.8.1 are several and chemically specific [Level A; src: [D27-B134], [D27-B137]]:

- **Direct exchange**: overlap of the magnetic orbitals themselves — dominant in metals and in close-packed ionic crystals.
- **Superexchange**: coupling between magnetic ions mediated by a nonmagnetic ligand (the O²⁻ in MnO, the F⁻ in KNiF₃); the Goodenough–Kanamori–Anderson rules predict the sign from the orbital occupations — the mechanism of most antiferromagnetic insulators [Level A; src: [D27-B134], [D27-B137]].
- **Double exchange**: hopping of an eg electron between Mn³⁺ and Mn⁴⁺ via O in manganites La_{1−x}Sr_xMnO₃ — the mechanism of colossal magnetoresistance [Level A for the mechanism; Level B for CMR magnitude; src: [D27-B59] Zener 1951].
- **RKKY interaction**: indirect coupling of local moments through the spin polarization they induce in the conduction electrons of a metal — oscillatory in sign and decaying as r^{−3}, responsible for the magnetic ordering of rare-earth metals and for the Kondo effect [Level A; src: [D27-B60] Anderson & Hasegawa, [D27-B61] Kondo].

### 3.8.7 Magnetic anisotropy; magnetocrystalline; shape anisotropy

The direction of magnetization is not free: **magnetocrystalline anisotropy** arises because the spin–orbit coupling ties the spin to the crystal lattice, making certain crystallographic directions energetically preferred — the easy axis of Fe is ⟨100⟩, of Co ⟨0001⟩, of Ni ⟨111⟩ [Level A; src: [D27-B134], [D27-B137]]. The anisotropy energy is written phenomenologically as E_anis = K_1(α_1²α_2² + α_2²α_3² + α_3²α_1²) + K_2 α_1²α_2²α_3² + … where α_i are direction cosines and K_i the anisotropy constants [Level A; src: [D27-B134], [D27-B138]]. **Shape anisotropy** (demagnetizing energy, ∝ M_s² times a geometric factor) dominates in soft materials and thin films; **magnetoelastic** and **exchange** anisotropy (at interfaces, e.g., exchange bias in ferromagnet/antiferromagnet bilayers) complete the list [Level A; src: [D27-B134], [D27-B139]]. Anisotropy is what makes permanent magnets possible — the coercivity that resists demagnetization is ultimately an anisotropy energy barrier [Level A; src: [D27-B139]].

## 3.9 Surface and interface concepts

### 3.9.1 Surface energy; surface tension; surface reconstruction

A surface costs energy because atoms there have fewer neighbors — the **surface energy** γ_s (J/m²) is the excess free energy per unit area relative to the bulk, typically 0.5–3 J/m² for clean metals and insulators [Level B for values; Level A for the concept; src: [D27-B85], [D27-B87], [D27-B102] Pimpinelli & Villain]. Surface energy drives the equilibrium crystal shape (the Wulff construction), sintering, and the faceting observed in equilibrium crystal growth; it is anisotropic — different crystallographic planes have different γ_s — which is why crystals expose specific facets [Level A; src: [D27-B102], [D27-B116]]. Surfaces relax (small displacements of the top layers) and reconstruct (new periodicity, §3.4.5) to lower γ_s; the reconstruction is the equilibrium state of a clean surface in vacuum and is destroyed by adsorption [Level A; src: [D27-B85], [D27-B87]].

### 3.9.2 Work function; electron affinity

The **work function** Φ is the minimum energy needed to remove an electron from the Fermi level to vacuum just outside the surface — a surface property that depends on crystallographic face, surface state, and adsorbate coverage; values range from ~2.1 eV (Cs) to ~6 eV (Pt, W) [Level B for the range; Level A for the definition; src: [D27-B118], [D27-B85], [D27-B87]]. The **electron affinity** χ of a semiconductor is the energy difference between the vacuum level and the conduction-band edge — the parameter that enters the Schottky barrier height φ_B = Φ_m − χ (§3.7.6) [Level A; src: [D27-B156], [D27-B157]]. Both are measured by photoemission spectroscopy (the photoelectric threshold gives Φ directly) and by Kelvin-probe methods; their dependence on surface condition is the basis of surface-sensitive electronic characterization [Level A; src: [D27-B88] Briggs & Seah, [D27-B87]].

### 3.9.3 Adsorption; catalysis (physics level)

**Adsorption** is the binding of atoms or molecules to a surface; it is classified as **physisorption** (van der Waals, ~0.01–0.5 eV, no chemical change, monolayer coverage) or **chemisorption** (covalent/ionic bonding, ~1–10 eV, often dissociative, specific sites) [Level A; src: [D27-B85] Somorjai, [D27-B86] Ertl et al.]. The physics of catalysis at the surface-physics level concerns the energetics of adsorption sites, the reaction coordinate through the adsorbed transition state, and the Sabatier principle that optimal catalysis requires intermediate binding strength — too weak and the reactant does not adsorb, too strong and the product does not desorb [Level A for the framework; Level B for the quantitative volcano-curve picture; src: [D27-B85], [D27-B86]]. Surface science — the preparation of clean and ordered surfaces (cleaving, sputtering, annealing), their characterization by LEED/AES/XPS/STM (§8.6), and the study of adsorbate structures — is a mature experimental discipline whose modern form was built by Somorjai, Ertl, and others [Level A; src: [D27-B85], [D27-B86], [D27-B87]].

### 3.9.4 Interfaces; grain boundaries; heterojunctions; thin films

An **interface** is any boundary between dissimilar media — two crystals of different structure or composition, a crystal and a metal, a crystal and a vacuum. The interface carries an excess energy (analogous to surface energy but for buried boundaries), a possible band alignment (§3.7.5), a possible space-charge layer, and a scattering potential for carriers and phonons [Level A; src: [D27-B116], [D27-B159]]. **Grain boundaries** (§3.4.4) are the polycrystalline special case; **heterojunctions** are the epitaxial semiconductor case; **thin films** add the dimension of reduced dimensionality — when a film thickness becomes comparable to the electron or phonon mean free path or to the de Broglie wavelength, quantum confinement and surface scattering dominate [Level A; src: [D27-B116], [D27-B190], [D27-B50]]. Interface engineering — controlling the atomic abruptness, the defect density, and the band alignment — is the central materials challenge of modern electronics, since every device is a stack of interfaces [Level B; src: [D27-B116], [D27-B199]→D28].

## 3.10 Terminology distinctions table

The pairs below are routinely conflated in secondary literature; the distinctions are definitional, not semantic [Level A for all rows; src: indicated per row].

| Term A | Term B | Defining distinction | Source |
|---|---|---|---|
| Metal | Semiconductor | Fermi level inside a band vs in the gap; resistivity ~10⁻⁶–10⁻⁴ Ω·m vs 10⁻³–10⁶ Ω·m at 300 K with opposite T-dependence (ρ increases with T in metals, decreases in semiconductors) | [D27-B118], [D27-B153] |
| Semiconductor | Insulator | Band gap E_g ~0.1–3.5 eV (thermally accessible) vs >~4–5 eV (effectively non-conducting); boundary is practical, not sharp | [D27-B118], [D27-B153], [D27-B161] |
| Acoustic phonon | Optical phonon | In-phase vs out-of-phase sublattice motion; ω→0 vs ω→finite at Γ; acoustic carries heat/sound, optical couples to IR light and Raman | [D27-B117], [D27-B132] |
| Phonon | Magnon | Quantized lattice vibration vs quantized spin-wave excitation; both are Goldstone bosons of broken continuous symmetries, but magnons carry spin 1 and no lattice momentum coupling to heat capacity in the same way | [D27-B56], [D27-B134] |
| Ferroelectric | Piezoelectric | Polarization switchable by E-field (hysteresis loop) vs linear stress↔polarization coupling (no loop required); all ferroelectrics are piezoelectric, not vice versa | [D27-B62], [D27-B142], [D27-B147] |
| Piezoelectric | Pyroelectric | Stress-induced polarization vs temperature-induced change of spontaneous polarization; pyroelectrics are polar crystals, piezoelectrics need only lack inversion | [D27-B142], [D27-B147] |
| Local-moment magnetism | Itinerant magnetism | Spins localized on atoms (Heisenberg model, Curie law) vs spins carried by delocalized band electrons (Stoner model, Pauli-like susceptibility); real materials can show both | [D27-B134], [D27-B57] |
| Point defect | Line defect | Zero-dimensional (vacancy, interstitial, substitutional) vs one-dimensional (dislocation); different formation energies, mobilities, and effects | [D27-B109], [D27-B112] |
| Planar defect | Volume defect | Two-dimensional (grain boundary, stacking fault, twin) vs three-dimensional (void, precipitate, inclusion) | [D27-B116], [D27-B111] |
| Hall effect | Magnetoresistance | Transverse voltage (odd in B, ∝1/n) vs longitudinal resistivity change (even in B, ∝(μB)² at low field); different information content | [D27-B118], [D27-B153] |
| Ordinary Hall effect | Anomalous Hall effect | Lorentz-force transverse voltage ∝B vs spontaneous transverse voltage ∝M (present at B=0 in ferromagnets, from Berry curvature and skew scattering) | [D27-B118], [D27-B134] |
| Drude model | Boltzmann transport | Classical relaxation-time gas model vs semiclassical quantum distribution-function theory; Drude is the τ-approximation of BTE for a parabolic band | [D27-B118], [D27-B119] |
| Reciprocal lattice | Direct lattice | Fourier-dual k-space lattice whose vectors satisfy a_i·b_j=2πδ_ij; diffraction measures the reciprocal lattice, not the direct | [D27-B118], [D27-B44] |
| Bravais lattice | Lattice with basis | Points only (one lattice point per primitive cell) vs lattice + motif (multiple atoms per cell); diamond = FCC Bravais + 2-atom basis | [D27-B117], [D27-B118] |
| Band gap | Forbidden gap | Energy range with no Bloch states vs simply a gap in the DOS; in disordered systems "band tail" states intrude into the nominal gap | [D27-B118], [D27-B123] |
| Effective mass | Mass | Curvature of E(**k**) at band extremum, a tensor with units of m_e; differs for electrons/holes and by direction in anisotropic bands | [D27-B118], [D27-B32]–[D27-B33] |
| Fermi energy | Fermi level | Chemical potential at T=0 vs at finite T (they coincide only at T=0); at finite T μ shifts slightly with doping | [D27-B118], [D27-B153] |

## 3.11 Common misconceptions catalog

The following misconceptions recur in textbooks and in the literature; each is stated with its correction [Level A for all; src: indicated].

1. **"A phonon is a particle."** A phonon is a quantized normal mode — a collective excitation, not a constituent particle. It has no independent existence outside the lattice and obeys Bose statistics; the "particle" language is a convenient bookkeeping device [D27-B117], [D27-B132].
2. **"The effective mass is the electron's mass."** m* = ħ²/(∂²E/∂k²) can be negative (holes), anisotropic (tensor), and even diverge or vanish at saddle points and Dirac points; it is a band-structure property, not an inertial mass [D27-B118].
3. **"All metals have positive Hall coefficient."** R_H = 1/(ne) is negative for electrons; the sign gives the carrier type. Some metals (e.g., Zn, Cd) have positive R_H because their Fermi surface is dominated by hole-like orbits even though conduction is by electrons [D27-B118].
4. **"Insulators cannot conduct at all."** All insulators conduct via thermally activated carriers, tunneling, and (at high fields) breakdown; "insulating" means the conductivity is negligibly small for the application, not zero [D27-B153].
5. **"Ferroelectric = piezoelectric."** Ferroelectricity requires switchable spontaneous polarization; piezoelectricity requires only the absence of inversion symmetry. Quartz is piezoelectric but not ferroelectric; a centrosymmetric material can be electrostrictive but not piezoelectric [D27-B142], [D27-B147].
6. **"Magnetism requires unpaired electrons."** Itinerant ferromagnetism (Fe, Co, Ni) arises from exchange splitting of bands whose electrons are delocalized; the moments are not localized atomic spins [D27-B57], [D27-B134].
7. **"The Debye T³ law is exact."** It is the low-T limit of lattice specific heat; at intermediate T real phonon dispersions produce deviations fitted by the Debye temperature, which itself is temperature-dependent in practice [D27-B14] Debye, [D27-B117].
8. **"Band gaps are the same for electrons and photons."** The optical gap can differ from the fundamental gap by exciton binding energy, by phonon-assisted indirect transitions, and by the distinction between direct and indirect gaps [D27-B159], [D27-B97] Moss.
9. **"A perfect crystal has no defects."** No crystal is defect-free at finite T; the equilibrium vacancy concentration is set by Boltzmann statistics and is never zero. "Defect-free" is a limit, not a state [D27-B109], [D27-B110].
10. **"Matthiessen's rule is exact."** It is an RTA result; real scattering mechanisms can be coupled and resistivities need not add linearly [D27-B119].
11. **"Polarization is a bulk property of a crystal."** In a periodic crystal, **P** is defined only modulo a quantum (the polarization quantum e**R**/Ω); the physically meaningful quantity is the change in polarization or the surface bound charge [D27-B39], [D27-B40].
12. **"The Hall voltage measures carrier density directly."** Only in the single-carrier, low-field limit; in two-carrier systems, high fields, or anomalous Hall regimes the simple inversion fails [D27-B118], [D27-B153].
13. **"All antiferromagnets are unobservable magnetically."** They have zero net moment but strong magnetic neutron diffraction, anisotropic susceptibility, and magnon spectra; they are among the best-characterized magnetic materials [D27-B90], [D27-B91].
14. **"Dislocations are always bad."** They are necessary for plastic deformation — a crystal without dislocations is brittle; controlled dislocation densities underlie both strengthening and semiconductor device failure [D27-B112], [D27-B114].
15. **"The Fermi surface is a surface in real space."** It is a surface in **k**-space (or momentum space) — the locus of states at the Fermi energy — and has no direct spatial extent [D27-B118].
16. **"Semiconductor lasers work like atomic lasers."" Population inversion in a semiconductor is a many-body, band-structure phenomenon with different statistics (Fermi–Dirac, not Boltzmann) and much faster dynamics (ps–ns vs μs) [D27-B190], [D27-B157].
17. **"The Wiedemann–Franz law is universal."** It holds only when the same τ controls both charge and heat transport and at high T; it fails at low T in pure metals and in systems with inelastic scattering [D27-B5], [D27-B6], [D27-B118].
18. **"A dislocation is a line of missing atoms."** Only the edge dislocation has an extra half-plane; the screw dislocation is a shear with no missing plane; both are characterized by the Burgers vector, not by a literal missing row [D27-B112], [D27-B114].
19. **"The Curie temperature is the same for all measurements."** Different probes (susceptibility, specific heat, neutron diffraction, transport) can give slightly different T_c values due to different sensitivity to domains, fluctuations, and inhomogeneity [D27-B134], [D27-B139].
20. **"Quasicrystals are just disordered crystals."** They have long-range orientational order and quasiperiodic translational order — a distinct state of matter, not a defective crystal [D27-B53], [D27-B54], [D27-B106].
21. **"Band structure can be measured directly."** It is inferred from photoemission, tunneling, quantum oscillations, and optical spectra — each with its own matrix-element and resolution limitations [D27-B71], [D27-B73], [D27-B25]–[D27-B26].
22. **"The effective mass is isotropic in cubic crystals."** Cubic symmetry makes the effective-mass *tensor* isotropic only at high-symmetry points; off-symmetry the tensor can be anisotropic even in cubic crystals [D27-B118].
23. **"All solids are either crystalline or amorphous."** Quasicrystals (§2.7), modulated structures, and liquid crystals (→ D50) occupy intermediate categories; the crystalline/amorphous dichotomy is incomplete [D27-B106], [D27-B69] Angell.
24. **"Hall effect is only for charge carriers."** The anomalous Hall effect in ferromagnets is a Berry-curvature/spin-orbit phenomenon and does not measure carrier density; the spin Hall effect produces a transverse spin current with no charge current at all [D27-B118], [D27-B134].
25. **"A semiconductor is just a small-gap insulator."** The distinction is not only E_g size but the *ability to dope*: semiconductors can be doped to useful carrier densities and support p–n junctions; insulators cannot (their gap is too large for thermal ionization and their defect levels too deep) [D27-B153], [D27-B154].

---

## Worked example — depletion width of a silicon p–n junction

*(Real numbers; unit check included. Evidence level: Level A for the depletion approximation and the built-in-potential formula; Level B for the doping-dependent numbers.)*

**Setup.** Consider a one-sided silicon p–n junction: a p-type region doped N_A = 10¹⁸ cm⁻³ abutting an n-type region doped N_D = 10¹⁶ cm⁻³. Silicon at T = 300 K has ε_r = 11.7, n_i ≈ 1.0×10¹⁰ cm⁻³ (Level B; src: [D27-B153], [D27-B161]).

**Step 1 — built-in potential.** From Eq. (3.20):

$$V_{bi} = \frac{k_BT}{e}\ln\frac{N_A N_D}{n_i^2} = (0.02585\ \mathrm{V})\ln\frac{10^{18}\times10^{16}}{(10^{10})^2} = 0.02585\times\ln(10^{14}) = 0.02585\times32.24 = 0.833\ \mathrm{V}. \tag{W.4.1}$$

Here k_BT/e = 25.85 mV at 300 K (Level A; src: [D27-B167] CODATA 2022).

**Step 2 — total depletion width.** For an abrupt junction the depletion widths on the two sides are

$$W_n = \sqrt{\frac{2\varepsilon_r\varepsilon_0 V_{bi}}{e}\cdot\frac{N_A}{N_D(N_A+N_D)}}, \qquad W_p = \sqrt{\frac{2\varepsilon_r\varepsilon_0 V_{bi}}{e}\cdot\frac{N_D}{N_A(N_A+N_D)}}, \tag{W.4.2}$$

with W = W_n + W_p. For N_A ≫ N_D the junction is **one-sided**: essentially all the depletion extends into the lightly doped n-side, W_n ≈ W = √(2εV_bi/eN_D). Compute:

$$W = \sqrt{\frac{2(11.7)(8.854\times10^{-12}\ \mathrm{F/m})(0.833\ \mathrm{V})}{(1.602\times10^{-19}\ \mathrm{C})(10^{22}\ \mathrm{m^{-3}})}} = \sqrt{\frac{1.724\times10^{-10}}{1.602\times10^{3}}} = \sqrt{1.076\times10^{-13}} = 3.28\times10^{-7}\ \mathrm{m} = 0.328\ \mu\mathrm{m}. \tag{W.4.3}$$

**Unit check.** ε has units F/m = C/(V·m); εV_bi has units C/m; dividing by eN_D (C·m⁻³) gives m²; the square root gives m. Result 3.28×10⁻⁷ m.

**Verification.** The depletion width ~0.33 μm is the standard scale for a 10¹⁶ cm⁻³ Si junction — consistent with textbook values and with the requirement that W be much larger than the lattice constant (continuum approximation valid) but much smaller than typical device dimensions (0.33 μm ≪ 10 μm) [Level B; src: [D27-B153], [D27-B157]]. The corresponding maximum field is E_max = eN_D W/ε = (1.602×10⁻¹⁹)(10²²)(3.28×10⁻⁷)/(11.7×8.854×10⁻¹²) = 5.1×10⁴ V/cm — below Si's breakdown field ~3×10⁵ V/cm, so the junction is safely non-avalanche [Level B; src: [D27-B161]].

## Figure descriptions

**Figure 3.3 — Defect taxonomy and Hall-bar geometry (schematic).** *Left panel:* a two-dimensional slice of a crystal showing the four defect classes — a vacancy (empty lattice site), an interstitial (atom off-site), a substitutional impurity (foreign atom on a lattice site), a dislocation (extra half-plane terminating at the ⊥ symbol, with Burgers vector **b** indicated), and a grain boundary (vertical line separating two differently-oriented crystallites). *Right panel:* a Hall-bar geometry — a rectangular sample with current contacts at the ends and voltage probes on the sides; the applied magnetic field **B** is perpendicular to the sample plane; the transverse voltage V_H develops across the width. *Physical point:* the left panel illustrates that "defect" spans point, line, and planar objects with different formation energies and effects; the right panel shows the standard geometry by which the Hall coefficient R_H = V_H t/(I B) is measured to extract carrier density and type (§3.5.4, §8.3) [Level A for the geometry; src: [D27-B109]–[D27-B116], [D27-B118]].

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D27-Inst-04.md — Part 3 Part B (§3.4 defect and disorder concepts; §3.5 transport concepts; §3.6 dielectric concepts; §3.7 semiconductor concepts; §3.8 magnetic concepts; §3.9 surface and interface concepts; §3.10 terminology distinctions table — 18 rows; §3.11 misconceptions catalog — 25 items). Includes one worked example (depletion width of a Si p–n junction, with unit and magnitude checks) and one figure description (Figure 3.3). **Part 3 is now complete.**

**Word count:** `10,541` words (recorded by `wc -w` at time of writing; overshoot from the ~6,000–7,000 plan because §§3.4–3.9 carry heavy definitional load; later installments should be rebalanced downward to keep the treatise near 75k).

**Split point (binding for Installment 05):** Part 3 is complete. Installment 05 covers **Part 4 — Mathematical Foundations** (~8,000 words): §4.1 mathematical toolkit recap (linear algebra/eigenproblems, Fourier analysis/reciprocal lattice, group theory/representation theory, complex analysis, ODE/PDE, statistical distributions, QM toolkit); §4.2 crystallographic mathematics (lattice/reciprocal vectors, metric tensor, BZ construction, space-group operations, Miller indices); §4.3 lattice-dynamics mathematics (harmonic approximation, force constants, dynamical matrix, phonon eigenproblem, DOS/Van Hove, Debye/Einstein math, anharmonic PT); §4.4 electronic-structure mathematics (Bloch theorem derivation, NFE, TB, BZ integration/tetrahedron/k-points, effective-mass tensor, Fermi surface/Luttinger, pseudopotentials, DFT/Kohn–Sham); §4.5 transport mathematics (BTE, RTA, Hall/magnetotransport, thermoelectric/Onsager, WF derivation); §4.6 dielectric mathematics (polarization/bound charge, Clausius–Mossotti derivation, ferroelectric Landau theory, piezo/electrostriction tensors); §4.7 semiconductor mathematics (carrier statistics/Fermi–Dirac integrals, Poisson/depletion, laser rate equations); §4.8 magnetic mathematics (Heisenberg/MF/spin-wave dispersion, Curie–Weiss, Stoner); §4.9 numerical methods intro (BZ integration, DFT algorithms, phonon codes, Boltzmann solvers). Suggested split: Inst-05 = §4.1–§4.4 + worked example (dynamical matrix eigenvalue for a diatomic chain or NFE gap); Inst-06 could take §4.5–§4.9 if needed — but per plan Inst-05 = all of Part 4 at ~8,000 words. Rebalance if Part 4 runs long.

**Next installment:** `installments/PHYS-D27-Inst-05.md` — Part 4 Mathematical Foundations (§§4.1–4.9).

**Open flags carried forward:** (i) The "one-third to one-half of physics" claim in §1.4 remains a community estimate — Level C. (ii) Brewster's 1826 optical work is cited via general crystal-optics references [D27-B92]–[D27-B94] (no primary in bibliography). (iii) Landau's phase-transition papers are cited through structural-phase-transition reviews [D27-B64]–[D27-B68]; no Russian primary in bibliography. (iv) Debye temperature values (diamond 2230 K, copper 343 K, silicon 645 K, germanium ≈374 K, GaAs ≈344 K) are Level C via [D27-B161], [D27-B163]. (v) Si lattice constant 5.431 Å and GaAs 5.653 Å are Level B via [D27-B161], [D27-B166], [D27-B171]. (vi) Si effective masses m*_l ≈ 0.98 m_e, m*_t ≈ 0.19 m_e are Level B via cyclotron-resonance measurements [D27-B32], [D27-B33] and data handbooks [D27-B159], [D27-B160]. (vii) Cu Fermi energy ≈ 7 eV and Fermi-surface necks are Level B via [D27-B118], [D27-B161]. (viii) Si zone-center optical phonon frequency ~15 THz in Figure 3.2 is Level C via [D27-B161], [D27-B163]. (ix) Si/Ge/GaAs/SiC/diamond band gaps are Level B via [D27-B159]–[D27-B161]; the ~40–50% LDA/GGA gap underestimation is Level B via [D27-B42]. (x) Bibliography citation keys are drawn exclusively from `plan/BIBLIOGRAPHY.md`; the five *(VERIFY)* entries (B80, B83, B84, B155, B175) remain excluded from citation — note that the semiconductor-statistics text [D27-B155] (Blakemore) is therefore cited nowhere; carrier statistics rely on [D27-B153], [D27-B118], [D27-B158]. (xi) Carried from prior installments: STM/Bednorz–Müller/von Klitzing/Alferov–Kroemer primaries cited via Nobel lectures/reviews; magic-angle TBG superconductivity Level C; Shockley surface state via [D27-B87]–[D27-B89] (not flagged B84). (xii) The 14-Bravais-lattice and 32-point-group/230-space-group counts are Level A standard crystallographic results cited to [D27-B117], [D27-B118], [D27-B141], [D27-B128]; no derivation given in Part 3 (derivation deferred to Part 4 §4.2). (xiii) New in this installment: Si ε_r = 11.7, n_i ≈ 10¹⁰ cm⁻³, k_BT/e = 25.85 mV, N_c ≈ 2.8×10¹⁹ cm⁻³ are Level B via [D27-B153], [D27-B161], [D27-B167]; Si mobilities ~1400/450 cm²/V·s (e/h) and GaAs ~8500/400 cm²/V·s are Level B via [D27-B153], [D27-B159], [D27-B161]; Lorenz number L = 2.44×10⁻⁸ W·Ω·K⁻² is Level A (universal constant) via [D27-B6], [D27-B167]; Si breakdown field ~3×10⁵ V/cm is Level B via [D27-B161]; PZT d₃₃ ~200–600 pC/N and BaTiO₃ P_s ~0.26–0.39 C/m² are Level B via [D27-B63], [D27-B145], [D27-B161]; surface energies ~0.5–3 J/m² are Level B via [D27-B85], [D27-B87]; work-function range ~2.1–6 eV is Level B via [D27-B118], [D27-B85]; ZT ~2–3 for Bi₂Te₃/skutterudites/SnSe is Level B via [D27-B78], [D27-B77]. (xiv) The 18-row terminology table and 25-item misconceptions catalog are definitional Level A claims; each row cites the relevant theory sections and bibliography keys. (xv) The Si p–n junction worked example uses the standard depletion approximation; the one-sided-junction simplification (W ≈ √(2εV_bi/eN_D) for N_A ≫ N_D) is stated explicitly with its validity condition. (xvi) Anderson localization, Kondo physics deep theory, heavy fermions, and topological band invariants are flagged as PHYS-D26 deferrals; mesoscopic Hall geometries and Coulomb blockade flagged as PHYS-D30; superconductivity flagged as PHYS-D29; materials engineering flagged as PHYS-D28.
