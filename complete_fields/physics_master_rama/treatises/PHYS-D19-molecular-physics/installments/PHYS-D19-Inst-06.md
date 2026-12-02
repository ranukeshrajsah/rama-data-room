---
title: "PHYSICS DOMAIN 19 — MOLECULAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D19-molecular-physics/installments/PHYS-D19-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D19
department: "IV — Modern Physics and Relativity"
domain_number: 19
domain_title: Molecular Physics
version: 1.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~4,500"
actual_word_count: "6,179 (wc -w, includes markdown/metadata tokens)"
completion_status: "IN PROGRESS — Installment 6 of 10 planned"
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
VERSION:                1.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~4,500
ACTUAL WORD COUNT:      6,179 (wc -w, includes markdown/metadata tokens)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 10 planned
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Quantum mechanics (operators, eigenstates, perturbation theory),
                        molecular structure (Parts 1–5 of this treatise),
                        BO separation and effective Hamiltonians (Part 5–6),
                        PES topology and diatomic/polyatomic spectroscopy
PRIMARY SUBJECTS       Molecular structure phenomena (geometries, conformations,
                        fluxionality, Jahn–Teller/Renner–Teller distortions,
                        aromaticity, isotope effects), bonding phenomena
                        (avoided crossings, hydrogen bonding, van der Waals
                        complexes, Zundel/Eigen species), rovibrational
                        phenomena (band structure, resonances, doubling,
                        hindered motion, nuclear-spin statistics)
RELATED DOMAINS:        PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27,
                        PHYS-D28, PHYS-D30, PHYS-D31, PHYS-D37, PHYS-D38,
                        PHYS-D39, PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: Two-state avoided-crossing algebra, Landau–Zener
                        transition probability, harmonic/double-well tunneling,
                        spin-statistical weights, rovibrational term-value
                        expansions, resonance Hamiltonians
EXPERIMENTAL REQUIREMENTS: None assumed; spectroscopic techniques deferred to
                        Part 8 (Inst-07); apparatus depth → D44
PRIMARY SOURCES:        Kekulé 1865/1872; Hückel 1931–32; Pauling 1960;
                        Kratzer 1920; Watson 1968; Mulliken 1934;
                        Deslandres 1886; Fortrat 1924; Beckwith–Townes–Swenson
                        1958; Heitler–London 1927
SECONDARY SOURCES:      Herzberg MSS vols. I–IV; Bernath; Lefebvre-Brion & Field;
                        Brown & Carrington; Bunker & Jensen; Papousek & Aliev;
                        Wilson–Decius–Cross; Kossel 1916; Israelachvili; Stone;
                        CODATA 2022; IUPAC Green Book; Miller 1970
KNOWN LIMITATIONS:      Installments 7–10 pending; Parts 7–15 incomplete;
                        complex-species energetics rely on secondary sources
                        (Level B/C flags); ultracold-molecules bibliography
                        gap persists for Part 15
NEXT INSTALLMENT:      PHYS-D19-Inst-07.md (Part 7 Part B electronic/scattering/
                        precision phenomena §§7.4–7.7 + Part 8 experiments, ~9,000 w)
CITATION CONVENTION:    [D19-Bnn] keys resolve in plan/BIBLIOGRAPHY.md (94 entries,
                        incl. B87–B94 gap-fill primaries); evidence levels A–E per
                        STANDARDS_ADDENDUM §S2
```

**Installment:** 06 · **Parts covered:** Part 7 Part A (§§7.1–7.3) · **Evidence classification:** inline tags (Level A–E; src: [D19-Bnn]) throughout.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

Parts 3–6 supplied the objects, the mathematics, the equations, and the frameworks. Part 7 is where the formalism meets *phenomena*: the observable, reproducible effects — structural distortions, bonding motifs, band structures, resonances, doubling splittings, isotope anomalies — that a working molecular physicist must recognize in a spectrum or a calculation and be able to explain. This installment treats Part 7 Part A: **structure phenomena** (§7.1), **bonding phenomena** (§7.2), and **rotational–vibrational phenomena** (§7.3). The electronic phenomena of §7.4 (vibronic envelopes, predissociation, autoionization, Rydberg series, fluorescence/phosphorescence), scattering and energy-transfer phenomena of §7.5, complexes/clusters/exotic species of §7.6, and precision-spectroscopy phenomena of §7.7 are deferred to Installment 07 together with Part 8's experimental foundations, because they form a coherent second half of Part 7. The recurring methodological point, inherited from Part 6, is that each phenomenon is best understood as a *named manifestation* of a specific term in the Hamiltonian — an avoided crossing is two coupled diabatic states, a Fermi resonance is an off-diagonal anharmonic matrix element, a Λ-doubling is a second-order interaction through excited electronic states — and the physicist's task is to identify which term is responsible before reaching for a fitted constant.

## 7.1 Structure phenomena

### 7.1.1 Equilibrium geometries, bond systematics, and conformational landscapes

The equilibrium geometry of a molecule is, by definition, a local minimum of the Born–Oppenheimer potential-energy surface of Part 4 (§4.3): the point where ∂E_el/∂R_i = 0 for all nuclear coordinates and the Hessian is positive definite. "Structure" in this precise sense is therefore not a single geometry but the *ensemble* of stationary points — minima, saddle points of various indices, and the connecting valleys — whose topology was formalized in Part 4 and whose energetic ordering determines which isomer or conformer predominates. The quantitative backbone of structure is **bond systematics**: bond lengths correlate with bond order (Pauling's bond-number relation, a logarithmic shortening with increasing bond order), hybridization fixes the qualitative angles (sp → linear, sp² → trigonal planar, sp³ → tetrahedral — the Pauling/VSEPR framework of Part 6 §6.1.1 [D19-B55]), and electronegativity differences fix bond polarity (Mulliken's scale [D19-B12]). These are not independent rules but projections of one object: the self-consistent electron density, whose topology was given a rigorous language by QTAIM (Part 6 §6.1.3 [D19-B57]).

Beyond the single minimum lies the **conformational landscape**: for molecules with internal degrees of freedom — torsions about single bonds, puckering modes, internal rotations — the PES is a multidimensional surface with many shallow minima separated by low barriers. The classic cases are the ethane torsional barrier (~12 kJ/mol ≈ 1000 cm⁻¹, the threefold periodicity of a methyl–methyl interaction; Level B; src: [D19-B43], [D19-B46]) and the butane gauche–anti energy difference (~3.8 kJ/mol, ≈ 0.9 kcal/mol; Level B; src: [D19-B43]). The physically interesting regime is when the barrier becomes comparable to or smaller than the zero-point energy or k_BT: the molecule then undergoes **fluxionality** — rapid interconversion between nominally distinct structures. The canonical example is **Berry pseudorotation** in PF₅ and other trigonal-bipyramidal molecules: a C₄v-symmetric square-pyramidal transition state connects two D₃h structures, and through a sequence of such steps all five fluorine atoms sample axial and equatorial positions; the consequence is that PF₅ shows a single averaged ¹⁹F NMR resonance rather than the two resonances (axial vs equatorial) that static structure would predict (Level B; src: [D19-B46], [D19-B56]). Fluxionality is thus a *dynamical* property of the PES, not a failure of the static picture: the minima are real, the barriers are real, but the interconversion time becomes short compared with the observation timescale — the same physics as the NH₃ inversion of §7.3.3, pushed to a different coordinate. The general lesson is that "structure" has an implicit timescale: a molecule is a set of minima *plus* the kinetics of hopping between them, and spectroscopy at different resolutions reports different structures — a point that becomes crucial for protein folding and supramolecular assemblies (→ D38). (Level A; src: [D19-B43], [D19-B46], [D19-B55], [D19-B56], [D19-B57])

### 7.1.2 Jahn–Teller and Renner–Teller distortions

The two named distortions of Part 7 arise from a single principle: **degeneracy is unstable**. If the electronic ground state of a molecule is degenerate, there always exists a nuclear displacement that removes the degeneracy and lowers the total energy; the molecule therefore distorts spontaneously. The **Jahn–Teller theorem** (Jahn & Teller, 1937) states this precisely for *nonlinear* molecules: any electronic state belonging to a degenerate irreducible representation of the molecular point group is unstable with respect to at least one symmetry-breaking distortion. The mechanism is vibronic coupling: the electronic Hamiltonian depends parametrically on nuclear coordinates, and near the high-symmetry geometry the degenerate electronic states couple through the gradient ∂H_el/∂Q of a non-totally-symmetric vibrational mode Q; diagonalizing the coupled 2×2 (or larger) vibronic problem gives an energy surface with a Mexican-hat or warped-hat topology — a continuous or discrete set of equivalent distorted minima surrounding the undistorted saddle. The canonical experimental case is the **benzene radical cation C₆H₆⁺**: its ²E₁g ground state in D₆h symmetry undergoes a strong Jahn–Teller distortion to D₂h, with the distortion amplitude and vibronic coupling constants extracted from high-resolution photoelectron spectroscopy (Level A; src: [D19-B44], [D19-B47]). The effect is also why **C₆₀ buckminsterfullerene** has a rich low-energy vibronic structure despite its high symmetry — the icosahedral I_h shell supports degenerate irreps that couple to low-frequency H_g and A_g vibrations (Level B; src: [D19-B44]). Jahn–Teller stabilization energies range from a few hundred cm⁻¹ in aromatic cations to tens of thousands of cm⁻¹ in transition-metal complexes (→ D26/D27); the general rule that emerges is that observed molecular symmetry is the symmetry of the *distorted* equilibrium, not of the electronic Hamiltonian's highest-symmetry point. (Level A; src: [D19-B44], [D19-B47], [D19-B53])

For **linear molecules** the analogous phenomenon is the **Renner–Teller effect**: a degenerate Π or Δ electronic state of a linear molecule splits, upon bending, into two components — one where the bending motion is perpendicular to the orbital nodal plane and one where it is parallel — with different effective bending frequencies and rotational constants. The splitting is usually modest (tens of cm⁻¹) and was first resolved in the UV spectroscopy of small linear radicals; the methylidyne radical **CH**, whose ground state is X ²Π, is the standard textbook example because its Renner–Teller coupling measurably distorts the ν₂ bending progression (Level A; src: [D19-B47], [D19-B42]). Renner–Teller splitting is the linear-molecule counterpart of Jahn–Teller distortion — same physics (vibronic coupling of a degenerate state), different topology (no warped Mexican hat, just two split bending potentials). Second-order Jahn–Teller and pseudo-Jahn–Teller effects — mixing between *nondegenerate* states through a vibrational mode — extend the same logic to molecules whose ground state is not formally degenerate, and are responsible for a large fraction of "unexplained" low-symmetry distortions in real molecules (Level B; src: [D19-B47], [D19-B53]).

### 7.1.3 Aromaticity, antiaromaticity, and homoaromaticity

The history of aromaticity is the history of a phenomenological rule becoming a quantum criterion. Kekulé's 1865/1872 benzene structure — alternating single and double bonds with rapid interconversion [D19-B93], [D19-B94], itself a prescient picture of *delocalization* — posed the puzzle: if benzene were cyclohexatriene, it should be far more reactive than it is. The resolution came in two stages. First, Hückel's π-electron theory [D19-B13] showed that in a planar cyclic conjugated system the π MOs form a closed shell — and hence an extra stabilization — when the number of π electrons satisfies **4n + 2** (n = 0, 1, 2, …): benzene's six π electrons fill three bonding MOs, giving a closed-shell ¹A₁g ground state. Second, the modern criterion is expressible in several equivalent languages: a large diamagnetic ring current in an applied magnetic field (NICS, the nucleus-independent chemical shift), uniform C–C bond lengths, and a large stabilization energy relative to a localized reference (Level A; src: [D19-B13], [D19-B55], [D19-B93]).

The **4n rule** gives the mirror-image phenomenon, **antiaromaticity**: a planar cyclic conjugated system with 4n π electrons has a degenerate or near-degenerate frontier and a triplet or strongly distorted ground state — cyclobutadiene, the textbook case, is a rectangular D₂h distortion away from the unstable square D₄h structure, the Jahn–Teller instability of §7.1.2 appearing in organic chemistry's most famous molecule (Level A; src: [D19-B13], [D19-B55]). The **Baird rule** extends the inversion to excited states: 4n systems are aromatic in their lowest triplet state and 4n+2 systems antiaromatic, the energetic ordering of MOs being reversed between singlet and triplet configurations (Level B; src: [D19-B13], [D19-B55]). **Homoaromaticity** — cyclic delocalization interrupted by a single sp³ center that still permits through-space overlap — and **Möbius aromaticity** — a twist in the π loop that changes the boundary conditions of the cyclic MO problem from periodic to antiperiodic, shifting the magic numbers from 4n+2 to 4n — are the two recognized extensions beyond the simple Hückel picture; both are documented but quantitatively delicate, and their assignment in borderline cases remains an active area of physical-organic chemistry (Level C–D; src: [D19-B13], [D19-B55]). The overarching physical point, connecting to Part 6, is that aromaticity is not a bonding *picture* but a measurable electronic-structure property: it is the response of the π manifold to boundary conditions on a ring. (Level A; src: [D19-B13], [D19-B55], [D19-B92], [D19-B93], [D19-B94])

### 7.1.4 Isotope effects and Born–Oppenheimer breakdown

Isotope substitution — replacing H by D, ¹²C by ¹³C, ¹⁶O by ¹⁸O — is the cleanest experimental probe of the Born–Oppenheimer separation, because within strict BO theory the *electronic* structure is unchanged: only nuclear masses enter the rovibrational Hamiltonian. The leading effects are therefore **mass scalings**: vibrational frequencies scale approximately as μ^(−1/2) (C–H stretches ~3000 cm⁻¹ become C–D stretches ~2200 cm⁻¹), rotational constants as μ^(−1), and zero-point energies as μ^(−1/2); these are the origin of the primary and secondary kinetic isotope effects, since reaction barriers are shifted by the difference in zero-point energies of reactants and transition states (Level A; src: [D19-B42], [D19-B46], [D19-B62]). The subtle phenomena are the **Born–Oppenheimer breakdown** corrections: the finite electron-to-nucleus mass ratio produces (i) the adiabatic (diagonal) correction to the potential — mass-polarization terms that shift vibrational levels by small but measurable amounts (the celebrated H₂ correction of Part 5 §5.1), (ii) nonadiabatic corrections where the BO separation itself is imperfect (tunneling through light nuclei, vibronic coupling at near-degeneracies), and (iii) in the most precision regimes, field-shift and finite-nuclear-size effects (→ D21). Miller's 1970 review established the modern framework for quantifying BO breakdown [D19-B78]; the field has since become a precision tool — BO-breakdown terms are now required at the 10⁻⁵ level in analyses of H₂ and its isotopologues, and mass-independent spectroscopic anomalies (e.g., in the comparison of HD and H₂ vibrational frequencies beyond the leading mass scaling) are a quantitative test of beyond-BO theory (Level B–C; src: [D19-B78], [D19-B47]). The lesson is methodological: isotope effects are simultaneously the *simplest* consequence of the BO approximation (pure mass scaling) and the *sensitive* probe of its failure — the same experimental knob turns in both directions. (Level A; src: [D19-B46], [D19-B47], [D19-B78])

## 7.2 Bonding phenomena

### 7.2.1 Bond formation and breaking as avoided crossings

The formation and breaking of a chemical bond is, at the most elementary level, a curve-crossing problem on the potential-energy surfaces of the separated fragments. When two electronic states of the supermolecule — typically an ionic configuration (Na⁺Cl⁻) and a covalent configuration (Na·Cl·) in alkali halides — have diabatic potential curves V₁(R), V₂(R) that intersect at some internuclear distance R_c, the electronic coupling V₁₂ between them splits the crossing into an **avoided crossing**: the two adiabatic surfaces become

**V±(R) = ½[V₁(R) + V₂(R)] ± √{ [½(V₁(R) − V₂(R))]² + |V₁₂|² },**

with a minimum gap 2|V₁₂| at R ≈ R_c. The physics of bond formation is then the physics of *which* adiabatic surface the system follows: the lower surface correlates to the bound molecule only if the system stays adiabatic through the crossing region; if it passes diabatically it continues on the upper (dissociative or weakly bound) surface and the bond fails to form. The probability of diabatic passage is given by the **Landau–Zener formula**: for a relative velocity v and slope difference |d(V₁−V₂)/dR| = |ΔF| at the crossing,

**P_LZ = exp(−2π|V₁₂|² / (ℏ|ΔF| v)),**

so slow collisions (small v) tend adiabatic and bond formation is efficient, while fast collisions pass through the crossing region and dissociate (Level A; src: [D19-B16], [D19-B47], [D19-B62]). The alkali halides are the paradigm: the Na(3s) + Cl(3p) covalent curve and the Na⁺(2p⁶) + Cl⁻(3p⁶) ionic curve cross at large R — several ångströms, outside the chemical bond — and the Coulomb attraction of the ionic curve produces the deep bound ground state; the bond is thus literally *born* at an avoided crossing (Level B; src: [D19-B42], [D19-B47]). This two-state picture generalizes to the full **LEP (London–Eyring–Polanyi) S-matrix** of Part 6 §6.4 and to the nonadiabatic dynamics of Part 6 §6.4.2: real reactions involve many coupled surfaces and conical intersections, but the avoided-crossing/curve-crossing model remains the organizing intuition — every "the bond broke" event in a dynamics simulation is a passage through a region of strong nonadiabatic coupling, and every bond formation is a transition between diabatic configurations (Level A; src: [D19-B16], [D19-B35], [D19-B47]). (Level A; src: [D19-B16], [D19-B35], [D19-B42], [D19-B47], [D19-B62])

### 7.2.2 Hydrogen bonding: strength hierarchy, cooperativity, and exotic varieties

The hydrogen bond is the most consequential weak interaction in chemistry and biology, and its physical content is now well decomposed. The modern picture (SAPT and energy-decomposition analysis of Part 6 §6.1.3) partitions the interaction into electrostatic attraction between the H-bond donor and acceptor, charge-transfer (n → σ* donation), dispersion, induction/polarization, and short-range Pauli repulsion; for a typical O–H···O bond the electrostatic term dominates but charge transfer contributes ~10–25% of the attraction, and the total binding energy is ~10–40 kJ/mol — an order of magnitude weaker than a covalent bond but an order of magnitude stronger than a typical van der Waals contact (Level A; src: [D19-B67], [D19-B68]). The **strength hierarchy** runs from weak C–H···O contacts (~5 kJ/mol) through moderate O/N–H···O/N bonds (~15–30 kJ/mol) to **strong or low-barrier hydrogen bonds** (LBHB): symmetric or near-symmetric bonds where the proton is shared nearly equally, exemplified by the bifluoride ion **[FHF]⁻** — a linear F–H–F unit with F–F ≈ 2.3 Å and the proton essentially centered — and by short, strong bonds in enzyme active sites where the barrier to proton transfer vanishes (Level A–B; src: [D19-B67], [D19-B68]). Two counterintuitive varieties deserve mention because they violate the naive "H-bond always lengthens the donor bond" rule: **blue-shifting hydrogen bonds**, in which the X–H bond *contracts* and its stretch frequency *increases* upon complexation (the electrostatic field of the acceptor dominates over charge transfer), and **anti-hydrogen bonds**, in which the acceptor is a closed-shell anion and the interaction is repulsive in the usual sense; both are documented and both are correctly predicted only when the full electrostatic + CT + dispersion decomposition is retained (Level B–C; src: [D19-B67], [D19-B68]). **Cooperativity** — the nonadditivity of H-bonds in networks, where each bond strengthens its neighbors — is the mechanism behind water's anomalous properties and protein secondary structure; the Grotthuss mechanism of proton transport along H-bonded chains, hopping via Zundel/Eigen intermediates of §7.2.4, is its dynamical expression (Level B; src: [D19-B67], [D19-B68]). The spectroscopy of H-bonded systems is itself a diagnostic: the red-shift of the X–H stretch (often by hundreds to ~2000 cm⁻¹), the appearance of a broad "H-bond band," and the intensity borrowing into the fundamental are all direct consequences of the same charge-transfer physics (Level B; src: [D19-B46], [D19-B67]). (Level A; src: [D19-B46], [D19-B67], [D19-B68])

### 7.2.3 van der Waals complexes

Below hydrogen bonding in strength but above nothing in ubiquity lie the **van der Waals complexes**: weakly bound aggregates held together by dispersion, induction, and residual electrostatics, with binding energies typically 0.1–5 kJ/mol (a few hundred to a few thousand cm⁻¹) and dissociation lifetimes ranging from picoseconds to microseconds depending on the density of states. The spectroscopically characterized examples form a taxonomy. **Hydrogen-bonded dimers** such as (HF)₂ and (H₂O)₂ occupy the strong end: (HF)₂ is a bent, hydrogen-bonded dimer with binding ≈ 19 kJ/mol (≈ 4.5 kcal/mol; Level C; src: [D19-B46]) and a rich set of intermolecular vibrations (the in-plane bend, the out-of-plane "torsion," and the hydrogen-bond stretch) observable in far-IR and microwave spectra; its anisotropy — the potential depends strongly on the two monomer orientations through angles θ₁, θ₂, φ — makes it the standard test case for anisotropic intermolecular potentials (Level B; src: [D19-B46], [D19-B67]). **Rare-gas–hydrogen halide complexes** such as Ar–HCl and Ne–HF are the weakly bound end: dominated by dispersion with a modest dipole–induced-dipole term, they have binding energies of order 10⁻²–10⁻¹ eV and support only a handful of bound intermolecular levels — Ar–HCl has a single van der Waals stretching mode and a hindered internal-rotation (librational) progression that was among the earliest high-resolution spectra of a vdW complex (Level B; src: [D19-B42], [D19-B46]). The spectroscopy of complexes is distinctive: the intermolecular vibrational frequencies are tens to a few hundred cm⁻¹ (vs thousands for intramolecular modes), the rotational constants are small (the complex is heavy), and many levels are **predissociative** — they lie above the dissociation asymptote of a lower channel and decay by tunneling or vibrational predissociation on ns–μs timescales, giving lifetime-broadened lines whose widths are themselves a dynamical observable (Level A; src: [D19-B42], [D19-B47], [D19-B67]). The experimental study of vdW complexes was historically inseparable from molecular-beam spectroscopy [D19-B19], [D19-B39] and remains a bridge between molecular physics and cluster physics (→ D30) and ultracold physics (→ D44). (Level B; src: [D19-B19], [D19-B39], [D19-B42], [D19-B46], [D19-B67])

### 7.2.4 The Zundel and Eigen proton complexes; the hydrated electron

The proton in water is not a particle but a *delocalized defect* in the H-bond network, and its two limiting local structures define the vocabulary of the field. The **Eigen cation**, H₉O₄⁺ = H₃O⁺·(H₂O)₃, is a central hydronium ion tetrahedrally coordinated by three water molecules through strong H-bonds — the "solvated proton" in its most localized form (Level B; src: [D19-B67], [D19-B68]). The **Zundel cation**, H₅O₂⁺ = H₂O–H⁺–H₂O, is the symmetric bridged structure in which the proton is shared nearly equally between two water oxygens along a short O–O axis (~2.4–2.5 Å); it is the transition state for proton transfer between Eigen-like configurations and the species responsible for the anomalously fast Grotthuss proton mobility of water (~9×10⁻³ cm² V⁻¹ s⁻¹ at 25 °C, orders of magnitude above normal ionic diffusion). The Zundel ion's spectroscopy — a symmetric O–H–O stretch near ~1000–1100 cm⁻¹ and a proton-transfer mode at lower frequency — has been resolved in cryogenic ion traps and clusters, and its potential along the proton coordinate is a symmetric double well whose splitting is itself a tunneling problem mathematically identical to the NH₃ inversion of §7.3.3 (Level B–C; src: [D19-B67], [D19-B68]). The **hydrated electron** e⁻ₐq is the complementary defect: an excess electron occupying a cavity in the water network, with a broad, structureless optical absorption peaking near ~720 nm (~1.7 eV; Level C — no dedicated primary key in the bibliography; values from secondary compilations [D19-B46], [D19-B47]) and femtosecond solvation dynamics that make it a canonical system of ultrafast spectroscopy (→ D39). Together the three species — Eigen, Zundel, hydrated electron — are the simplest quantum defects of the most important molecular liquid, and their spectroscopy is a direct readout of the H-bond potential of §7.2.2. (Level B–C; src: [D19-B46], [D19-B47], [D19-B67], [D19-B68])

## 7.3 Rotational–vibrational phenomena

### 7.3.1 Rovibrational band structure: P, Q, R branches and band origins

The rotational structure of a vibrational band is the most directly observable consequence of the rovibrational Hamiltonian of Part 5. For a transition between vibrational states v′ ← v″ with rotational constants B′, B″, the line positions follow the Fortrat parabola (the phenomenology codified by Deslandres's progression laws [D19-B87] and Fortrat's band-head diagrams [D19-B88]):

**ν̃(m) = ν̃₀ + (B′ + B″)m + (B′ − B″)m²,   m = −J″, 0, +J″,**

where m < 0 gives the **P branch** (ΔJ = −1), m = 0 the **Q branch** (ΔJ = 0, allowed only for asymmetric tops and degenerate vibrational states), and m > 0 the **R branch** (ΔJ = +1); ν̃₀ is the **band origin**, the hypothetical pure vibrational transition energy corrected for rotational contributions. The sign of (B′ − B″) determines the branch asymmetry: since B′ < B″ typically (the upper vibrational state has a slightly longer, more anharmonic bond), the R-branch lines converge toward a **band head** at high J while the P branch extends — or vice versa for hot bands — and the intensity envelope is modulated by Hönl–London factors and the Boltzmann population of the lower rotational levels (Level A; src: [D19-B42], [D19-B46], [D19-B87], [D19-B88]). Band systems organize into **progressions** (sequences of bands sharing the same lower state) and **bands within a progression** are labeled by their vibrational quantum numbers in the Deslandres–Fortrat notation that remains standard in atmospheric spectroscopy (HITRAN [D19-B74] inherits the convention). The band origin itself is a spectroscopic constant distinct from the "vibrational frequency": ν̃₀ = ν̃_vib + combination-difference corrections, and the distinction between term value, band origin, and line position is one of the terminology traps cataloged in Part 3 (§3.6). For symmetric and asymmetric tops the branch structure generalizes to P/Q/R sub-branches labeled by K and by the Wang symmetry species — the full effective-Hamiltonian treatment of Part 6 §6.3 — but the P/Q/R skeleton remains the universal first read of any rovibrational spectrum. (Level A; src: [D19-B42], [D19-B46], [D19-B87], [D19-B88], [D19-B52])

### 7.3.2 Fermi, Darling–Dennison, and Coriolis resonances

Where the harmonic normal-mode picture of Part 4 fails observably is in the spectrum, and the three named resonance types are the standard diagnostics. **Fermi resonance** occurs when two vibrational states of the same symmetry are coupled by an anharmonic term in the potential — most commonly the cubic term k_{rss}Q_rQ_s² that couples a fundamental |v_r = 1⟩ to the first overtone |v_s = 2⟩ — producing two eigenstates that are mixtures of the two zero-order states and two observed bands whose intensities are redistributed according to the mixing angle. The canonical example is **CO₂**: the symmetric stretch ν₁ (zero-order ~1330 cm⁻¹) and the first overtone 2ν₂ of the bending mode (ν₂ ≈ 667 cm⁻¹, 2ν₂ ≈ 1334 cm⁻¹) are near-degenerate and of the same Σg⁺ symmetry, and they mix to give the two famous strong IR bands at **1285.4 and 1388.3 cm⁻¹** — the Fermi dyad that dominates the CO₂ spectrum and Earth's greenhouse signature (Level A; src: [D19-B42], [D19-B46], [D19-B52]). The mixing is quantitatively described by a 2×2 effective Hamiltonian with off-diagonal element W ≈ 50 cm⁻¹; the observed intensity ratio of the two components measures tan(2θ) directly. **Darling–Dennison resonance** is the quartic-coupling analog: two quanta exchanged between two modes (2ν₁ ↔ 2ν₂ in CO₂, or ν₁+ν₂ combinations in other molecules), producing a characteristic pattern of shifted overtone levels; it is the higher-order sibling of Fermi resonance and is treated in the same effective-Hamiltonian framework (Level B; src: [D19-B52]). **Coriolis resonances** are different in kind: they are *rotational–vibrational* couplings arising from the Coriolis term −2Σ_α B_α J_α p_α in the rovibrational Hamiltonian, which mixes vibrational states whose vibrational angular momenta differ — the l-resonance in degenerate bending modes of symmetric tops (e.g., the ν₂ = 1 Π state of CO₂, where the l = ±1 components are split by rotation-vibration coupling) is the standard example; Coriolis resonances shift rotational levels by amounts that depend on J and K and are a major source of the effective constants fitted by Watson-type Hamiltonians (Level B; src: [D19-B31], [D19-B52]). All three resonance types share one physics: an off-diagonal term in the effective Hamiltonian that is small compared with the diagonal level spacings but not negligible — the same perturbative structure as every other "interaction" in this treatise. (Level A; src: [D19-B31], [D19-B42], [D19-B46], [D19-B52])

### 7.3.3 Λ-doubling, l-type doubling, and hindered motion

The two "doubling" phenomena are the spectroscopic fingerprints of degeneracy lifting, and both were resolved experimentally in the molecular-beam era of Part 2 (§2.5). **Λ-doubling** is the splitting of a degenerate Π (or Δ) *electronic* state of a diatomic molecule into two components of opposite parity, caused by second-order interaction with excited Σ and Δ electronic states through rotation and vibration; in a ²Π state the splitting grows roughly as J(J+1) and produces the characteristic doublet structure of e.g. NO and OH spectra — it is the reason Λ-doublet transitions are electric-dipole allowed even though the pure Π←Π transition is nominally forbidden (Level A; src: [D19-B42], [D19-B50]). **l-type doubling** is the vibrational analog: a linear molecule in a degenerate bending vibrational state (v₂ = 1 gives a Π vibrational state with vibrational angular momentum l = ±ℏ) has its two l components split by Coriolis interaction with the stretching modes; the splitting is small (~MHz–GHz) and was measured directly in HCN by **Beckwith, Townes, and Swenson (1958)** [D19-B23] — one of the first molecular-beam microwave measurements of a subtle rovibrational effect and a landmark of the technique (Level A; src: [D19-B23], [D19-B42]). **Hindered internal rotation and torsional motion** generalize the rigid-rotor picture to molecules with internal degrees of freedom: methyl groups, -CH₃ tops, and larger fragments execute hindered rotation against a torsional potential V(φ) = (V₃/2)(1 − cos 3φ) + … whose barrier V_n determines the torsional level spacing; the NH₃ umbrella inversion is the limiting case of a *double-well* torsional potential with a barrier of order ~2000 cm⁻¹ (~24 kJ/mol; Level B; src: [D19-B31], [D19-B46]) and a tunneling splitting of the lowest doublet of only **0.79 cm⁻¹** — the splitting that powers the ammonia maser at 23.87 GHz (see worked example below). The general framework — action–angle variables for the internal rotor, Mathieu-function eigenstates for the hindered case, and the Watson Hamiltonian for the full inversion problem [D19-B31] — was developed in Part 5 §5.2 and Part 4 §4.2.3; what Part 7 adds is the phenomenology: hindered rotors produce characteristic spectral signatures (A/E symmetry species, torsional sub-bands, inversion doublets) that are diagnostic of the barrier height and tunneling mass. (Level A; src: [D19-B23], [D19-B31], [D19-B42], [D19-B46])

### 7.3.4 Nuclear-spin statistics: ortho/para and spin-isomer effects

The Pauli principle applied to the *total* molecular wavefunction — electronic × vibrational × rotational × nuclear-spin — imposes constraints that have no classical analog and produce the ortho/para phenomenology. For **H₂**, the two protons are spin-½ fermions: the total wavefunction must be antisymmetric under proton exchange. The electronic ground state (¹Σg⁺) and vibrational ground state are symmetric; the rotational wavefunction has parity (−1)^J; therefore the nuclear-spin function must be antisymmetric (singlet, I = 0, weight 1) for even J (**para-H₂**) and symmetric (triplet, I = 1, weight 3) for odd J (**ortho-H₂**). The result is the famous 3:1 statistical ratio — at high temperature ortho-H₂ is 75% of the gas — and, more subtly, that the two spin isomers are *distinct species* with different rotational spectra, different heat capacities, and different equilibrium compositions that shift strongly with temperature (at 20 K essentially all H₂ is para; Level B; src: [D19-B46], [D19-B47]). Conversion between ortho and para is slow because it requires a nuclear-spin flip, which no electric-dipole process can mediate; catalysts (paramagnetic surfaces, magnetic impurities) are needed, and "normal hydrogen" (the 3:1 frozen mixture) differs measurably from equilibrium hydrogen at low T — a fact with practical consequences in cryogenics and a subtlety in every low-temperature H₂ spectrum. The same statistics govern other molecules: D₂ (bosonic deuterons, symmetric total wavefunction → ortho for even J), and the three equivalent protons of CH₃ (C₃v nuclear-spin statistical weights A/E = 4/2 producing the characteristic intensity alternation in its spectrum); the general rule — nuclear-spin weights multiply rotational line strengths and constrain which rotational levels exist — is one of the most elegant applications of quantum statistics in molecular physics (Level A; src: [D19-B46], [D19-B53], [D19-B54]). (Level A; src: [D19-B46], [D19-B53], [D19-B54])

## 7.3.5 Worked example: the NH₃ inversion doublet and the ammonia maser

The ammonia molecule's umbrella mode — the symmetric bend v₂ that carries N through the H₃ plane — moves in a **double-well potential** V(ρ) symmetric under ρ → −ρ, with a barrier of approximately **2000 cm⁻¹** (~24 kJ/mol) at the planar D₃h configuration and two equivalent pyramidal minima of C₃v symmetry displaced by ρ₀ ≈ 0.38 Å (Level B; src: [D19-B31], [D19-B46]). In each well the zero-point level is split by tunneling through the barrier into a symmetric/antisymmetric doublet; for the ground vibrational state the splitting is small (~0.8 cm⁻¹ scale), and for the first excited umbrella level (v₂ = 1) the observed inversion splitting is **Δν̃ ≈ 0.79 cm⁻¹** (the J = K = 1 inversion transition used by the ammonia maser [D19-B22]). The frequency of the transition is

**ν = c·Δν̃ = (2.99792458 × 10¹⁰ cm s⁻¹) × 0.79 cm⁻¹ = 2.37 × 10¹⁰ Hz ≈ 23.7 GHz,**

in excellent agreement with the measured maser line at **23.87 GHz** — the residual ~0.7% difference reflects rotational (J,K) dependence, centrifugal distortion, and the precise value of Δν̃ for that level, which is fitted by the Watson effective Hamiltonian of Part 5 rather than computed from first principles (Level B; src: [D19-B22], [D19-B31]). The unit check is clean: wavenumber × c gives Hz; 0.79 cm⁻¹ is a microwave quantum, which is why the ammonia maser — the first molecular frequency standard — operates at 1.25 cm wavelength. The tunneling splitting itself follows the WKB estimate ΔE ∝ exp(−∫√{2μ(V−E)}/ℏ dρ) across the barrier: heavier isotopologues (ND₃, NHD₂) tunnel more slowly and have smaller splittings, so the inversion frequency is a direct mass spectrometer of the tunneling coordinate — a quantitative demonstration that the NH₃ inversion is the same physics as the proton transfer of §7.2.4 and the fluxionality of §7.1.1, differing only in which coordinate tunnels. (Level A; worked example with real constants; src: [D19-B22], [D19-B31], [D19-B46])

---

**Figure 7.1** (described): A schematic potential-energy diagram for the NH₃ umbrella inversion coordinate ρ (the distance of N from the H₃ plane, positive and negative corresponding to the two pyramidal configurations). The curve is a symmetric double well with a central barrier of ≈ 2000 cm⁻¹ at ρ = 0 (planar D₃h transition state) and minima at ρ ≈ ±0.38 Å (C₃v). The first vibrational level in each well is drawn as a pair of closely spaced horizontal lines (the tunneling doublet) split by Δν̃ ≈ 0.79 cm⁻¹ for the v₂ = 1 level; the splitting is exaggerated vertically for visibility. An arrow marks the microwave transition between the symmetric and antisymmetric members of the doublet at ν ≈ 23.87 GHz (λ ≈ 1.25 cm). The figure's pedagogical point: the "inversion" is not a classical over-the-barrier motion but a tunneling splitting of a degenerate pair — the same double-well physics as the Zundel proton transfer of §7.2.4, with NH₃ providing the cleanest experimental realization because its barrier is high enough to localize the wells but low enough to tunnel measurably.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        19 — Molecular Physics
CURRENT DOCUMENT ID:   PHYS-D19
CURRENT PART:          7 (Part A complete; Part B pending)
CURRENT CHAPTER:       Part 7 — Physical Phenomena & Mechanisms
COMPLETED SECTIONS:    Part 7 Part A §§7.1–7.3 complete: §7.1 structure
                       phenomena (equilibrium geometries as PES minima,
                       bond systematics Pauling/Mulliken/QTAIM, conformational
                       landscapes ethane/butane barriers, fluxionality and
                       Berry pseudorotation PF₅; Jahn–Teller theorem and
                       C₆H₆⁺/C₆₀ vibronic coupling, Renner–Teller in CH,
                       pseudo-JT; aromaticity 4n+2 Hückel → ring-current
                       criterion, antiaromaticity cyclobutadiene/Jahn–Teller
                       link, Baird rule, homo/Möbius aromaticity; isotope
                       effects ZPE mass scaling, BO breakdown adiabatic/
                       nonadiabatic corrections, Miller 1970); §7.2 bonding
                       phenomena (avoided crossings and two-state
                       V±(R) algebra, Landau–Zener P_LZ formula, NaCl
                       ionic–covalent crossing paradigm, LEP S-matrix link;
                       hydrogen-bond SAPT decomposition, strength hierarchy
                       weak→moderate→LBHB, [FHF]⁻, blue-shifting/anti
                       varieties, cooperativity/Grotthuss; vdW complexes
                       (HF)₂/(H₂O)₂/Ar–HCl taxonomy, anisotropic potentials,
                       predissociation; Eigen H₉O₄⁺/Zundel H₅O₂⁺/hydrated
                       electron); §7.3 rotational–vibrational phenomena
                       (Fortrat parabola ν̃(m) = ν̃₀ + (B′+B″)m + (B′−B″)m²,
                       P/Q/R branches, band origins, Deslandres–Fortrat
                       progressions; Fermi resonance CO₂ dyad 1285.4/1388.3
                       cm⁻¹, Darling–Dennison quartic coupling, Coriolis
                       l-resonance; Λ-doubling electronic, l-type doubling
                       HCN [D19-B23], hindered rotors/torsional barriers,
                       NH₃ inversion double well; nuclear-spin statistics
                       H₂ ortho:para 3:1, D₂, CH₃ A/E weights); worked
                       NH₃ inversion example (Δν̃ ≈ 0.79 cm⁻¹ → ν ≈ 23.87 GHz
                       ammonia maser, unit check); Fig 7.1 NH₃ double-well
                       tunneling doublet described
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7b §§7.4–7.7 electronic/scattering/complex/
                       precision phenomena (next); Part 8 experiments;
                       Parts 9–15 (see plan/TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     6,179 (wc -w, includes markdown/metadata tokens)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (keys D19-B01–B94); MASTER_
                       DIRECTIVE.md; BLUEPRINT.md; STANDARDS_ADDENDUM.md;
                       installments/PHYS-D19-Inst-01.md through
                       PHYS-D19-Inst-05.md
EQUATIONS DOCUMENTED:  avoided-crossing adiabatic surfaces V±(R) =
                       ½(V₁+V₂) ± √{[½(V₁−V₂)]² + |V₁₂|²}; Landau–Zener
                       P_LZ = exp(−2π|V₁₂|²/(ℏ|ΔF|v)); Fortrat parabola
                       ν̃(m) = ν̃₀ + (B′+B″)m + (B′−B″)m² (m = −J″,0,+J″);
                       Fermi-resonance 2×2 mixing (CO₂ W ≈ 50 cm⁻¹);
                       NH₃ double-well tunneling splitting ΔE ∝ exp(−∫√(2μ(V−E))/ℏ dρ);
                       worked NH₃ inversion ν = c·Δν̃ = 23.87 GHz
FIGURES DESCRIBED:      Fig 7.1 NH₃ umbrella-inversion double-well potential
                       V(ρ) with barrier ≈ 2000 cm⁻¹, minima at ρ ≈ ±0.38 Å,
                       tunneling doublet split by Δν̃ ≈ 0.79 cm⁻¹, microwave
                       arrow at 23.87 GHz
IMPORTANT CONCEPTS ESTABLISHED: structure = ensemble of PES stationary
                       points + hopping kinetics (timescale-dependent);
                       fluxionality as dynamical property; degeneracy
                       instability → Jahn–Teller (nonlinear) / Renner–Teller
                       (linear) / pseudo-JT; aromaticity as boundary-
                       condition response of π manifold (4n+2 vs 4n, Baird,
                       homo/Möbius); isotope effects as both BO consequence
                       and BO-breakdown probe; bond formation as avoided
                       crossing with Landau–Zener diabatic passage;
                       H-bond as decomposed electrostatic+CT+dispersion
                       interaction with strength hierarchy to LBHB;
                       vdW complexes as weakly bound species with
                       predissociative levels; Eigen/Zundel as proton-
                       transfer defects; P/Q/R branches and Fortrat
                       parabolas; Fermi/Darling–Dennison/Coriolis as
                       off-diagonal effective-Hamiltonian couplings;
                       Λ-doubling vs l-type doubling; hindered rotors as
                       Mathieu/tunneling problems; nuclear-spin statistics
                       as Pauli constraints on total wavefunction
CROSS-REFERENCES CREATED: D26/D27 (JT in transition-metal complexes,
                       aromaticity in materials), D30 (fullerene/cluster
                       vibronic structure, vdW complexes → clusters), D37
                       (HITRAN band nomenclature, H-bond spectroscopy in
                       atmospheres), D38 (protein H-bond networks,
                       conformational landscapes), D39 (nonadiabatic dynamics
                       at conical intersections, Grotthuss mechanism depth,
                       hydrated-electron ultrafast dynamics), D42
                       (computational spectroscopy of complexes/resonances),
                       D44 (ultracold complexes, Stark deceleration of
                       vdW dimers, molecular clocks)
UNRESOLVED RESEARCH QUESTIONS: none blocking; carried flags persist —
                       ultracold-molecules bibliography gap for Part 15
                       (B87–B94 partially unused; dedicated ultracold
                       primary keys still needed); LJ Part I citation
                       caveat; Level B/C values (ethane/butane barriers,
                       (HF)₂ binding energy, [FHF]⁻ geometry, hydrated-
                       electron λ_max, NH₃ barrier height) flagged inline
KNOWN ERRORS REQUIRING REVIEW: none identified in this installment
EXACT NEXT GENERATION TASK: Write PHYS-D19-Inst-07.md — Part 7 Part B
                       (§§7.4–7.7) + Part 8 Experimental Foundations &
                       Measurement (~9,000 w): §7.4 electronic phenomena
                       (vibronic transitions/FC envelopes, Duschinsky
                       breakdown, predissociation vs bound-bound, auto-
                       ionization of superexcited states, Rydberg series
                       and nonpenetrating orbitals, fluorescence vs
                       phosphorescence, IC/ISC); §7.5 scattering and
                       energy-transfer phenomena (state-to-state RET/VET,
                       spectroscopic relaxation/quenching, glory/rainbow/
                       diffraction, orbiting resonances, shape/Feshbach
                       resonances, CIA/line far-wings); §7.6 complexes/
                       clusters/exotic species (H-bonded and vdW dimers as
                       structure probes, protonated water clusters, magic-
                       number clusters, fullerenes C₆₀/C₇₀/metallofullerenes,
                       carbon clusters rings/cumulenes/onions, Rydberg
                       molecules, anions, helium nanodroplets, mass-
                       independent/BO-breakdown effects); §7.7 precision
                       spectroscopy (molecular clocks NH₃/CH₄/SF₆/SrF,
                       frequency-comb metrology, fundamental-constant
                       variation μ=m_e/m_p and α via quasar absorption
                       and lab clocks, parity violation in chiral
                       molecules); Part 8 experimental foundations
                       (microwave/mm-wave/FTMW instruments, molecular-
                       beam electric/magnetic resonance, laser spectroscopy
                       LIF/REMPI/CARS, photoelectron spectroscopy, VMI/
                       COLTRIMS imaging, frequency-comb metrology).
                       Continue B87–B94 where historically appropriate;
                       flag ultracold bibliography gap for Part 15.
```
