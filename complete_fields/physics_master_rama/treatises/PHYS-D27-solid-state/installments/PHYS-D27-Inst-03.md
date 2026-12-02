---
title: "PHYSICS DOMAIN 27 — SOLID STATE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D27-solid-state/installments/PHYS-D27-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D27
department: "VI — Condensed Matter and Materials Physics"
domain_number: 27
domain_title: Solid State Physics
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,600 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics at the level of PHYS-D20; statistical mechanics at the level of PHYS-D07; electromagnetism at the level of PHYS-D11"
mathematical_requirements: "Linear algebra, Fourier analysis, group theory, partial differential equations, variational calculus, tensor calculus"
experimental_requirements: "None assumed; experiments documented with evidence levels inline"
secondary_sources: "Ashcroft & Mermin; Kittel; Ziman; Callaway; Harrison; Phillips; Born & Huang; Maradudin et al.; Nye; Bragg's Crystalline State; Seeger; Cardona & Peter; Yu & Cardona; Madelung data handbook"
---
# PHYSICS DOMAIN 27 — SOLID STATE PHYSICS

```
DOCUMENT ID:            PHYS-D27
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          27
DOMAIN TITLE:           Solid State Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,600 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics at the level of PHYS-D20; statistical mechanics at the level of PHYS-D07; electromagnetism at the level of PHYS-D11
PRIMARY SUBJECTS:       Crystal structure and symmetry, lattice dynamics and phonons, electronic band structure, reciprocal lattices and Brillouin zones, effective mass, Fermi surfaces, pseudopotentials, density-functional theory
RELATED DOMAINS:        PHYS-D07 (Statistical Mechanics), PHYS-D11 (Electromagnetism), PHYS-D13 (Electronics), PHYS-D20 (Quantum Mechanics), PHYS-D26 (Condensed Matter), PHYS-D28 (Materials), PHYS-D29 (Superconductivity), PHYS-D30 (Nanophysics), PHYS-D41 (Experimental), PHYS-D42 (Computational)
MATHEMATICAL REQUIREMENTS: Linear algebra, Fourier analysis, group theory, partial differential equations, variational calculus, tensor calculus
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented with evidence levels inline
PRIMARY SOURCES:        Steno 1669; Haüy 1784; Bragg 1912–1913; Debye 1912; Einstein 1907; Born & von Kármán 1912; Pauli 1925; Bloch 1928/1933; Wilson 1931; Sommerfeld & Bethe 1933; Bouckaert–Smoluchowski–Wigner 1936; Hohenberg & Kohn 1964; Kohn & Sham 1965
SECONDARY SOURCES:      Ashcroft & Mermin; Kittel; Ziman; Callaway; Harrison; Phillips; Born & Huang; Maradudin et al.; Nye; Bragg's Crystalline State; Seeger; Cardona & Peter; Yu & Cardona; Madelung data handbook
KNOWN LIMITATIONS:      Installments 4–10 pending; Parts 3 (remainder)–15 incomplete; all citations drawn from plan/BIBLIOGRAPHY.md ([D27-B01]–[D27-B200]); five bibliography entries flagged *(VERIFY)* (B80, B83, B84, B155, B175) are excluded from citation pending verification; several historical primaries are not in the bibliography and are cited via Nobel lectures and review literature where available
NEXT INSTALLMENT:       PHYS-D27-Inst-04.md (Part 3 §§3.4–3.11 — defect/disorder, transport, dielectric, semiconductor, magnetic, surface/interface concepts, terminology distinctions, misconceptions)
```

**Installment:** 03 · **Parts covered:** Part 3 Part A (§§3.1–3.3: crystal structure concepts; lattice dynamics concepts; electronic structure concepts) · **Evidence classification:** claims tagged (Level A–E; src: [D27-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---


![PHYS-D27 Solid State Physics: Phonon dispersion — Debye acoustic + optical branch](assets/plots/phonon_dispersion.png) <!-- asset:PHYS-D27-phonon_dispersion.png -->
## Contents of this installment

- §3.1 Crystal structure concepts — 3.1.1 Bravais lattices; primitive vs conventional cells · 3.1.2 Point groups and space groups · 3.1.3 Crystal systems; lattice parameters · 3.1.4 Reciprocal lattice; first Brillouin zone; high-symmetry points · 3.1.5 Lattice with basis · 3.1.6 Miller indices; crystal planes
- §3.2 Lattice dynamics concepts — 3.2.1 Phonons · 3.2.2 Acoustic vs optical branches · 3.2.3 Dispersion relations; group and phase velocity · 3.2.4 Density of states; Van Hove singularities · 3.2.5 Debye, Einstein, Dulong–Petit · 3.2.6 Anharmonicity; Umklapp processes
- §3.3 Electronic structure concepts — 3.3.1 Bloch theorem; crystal momentum · 3.3.2 Band structure; band gaps · 3.3.3 Metals, semimetals, semiconductors, insulators · 3.3.4 Effective mass tensor; group velocity · 3.3.5 Fermi surface · 3.3.6 Nearly-free electron and tight-binding models · 3.3.7 Pseudopotentials; plane-wave methods · 3.3.8 Density-functional theory for band structures
- Worked example — Fermi energy of copper
- Figure descriptions — Figure 3.1 (FCC Brillouin zone) and Figure 3.2 (phonon branches)

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*Prerequisites: quantum mechanics (PHYS-D20), statistical mechanics (PHYS-D07), electromagnetism (PHYS-D11). This part defines the working vocabulary of solid-state physics: what a crystal *is* (lattice + basis + symmetry), what its vibrations *are* (phonons), and what its electrons *are* (Bloch waves in bands). The full mathematical apparatus is deferred to Part 4; here each concept is defined, physically interpreted, and placed in its domain of validity.*

## 3.1 Crystal structure concepts

### 3.1.1 Bravais lattices; primitive vs conventional cells

A **Bravais lattice** is an infinite array of points generated by integer linear combinations of three linearly independent primitive translation vectors **a**₁, **a**₂, **a**₃:

$$\mathbf{R} = n_1\mathbf{a}_1 + n_2\mathbf{a}_2 + n_3\mathbf{a}_3, \qquad n_i \in \mathbb{Z}. \tag{3.1}$$

Every point of the lattice is equivalent: the environment seen from any lattice point is identical, which is the defining property that distinguishes a Bravais lattice from a general periodic array. In three dimensions there are exactly **14 distinct Bravais lattices**, distributed among the seven crystal systems (§3.1.3): simple cubic (P), body-centered cubic (I), face-centered cubic (F), hexagonal (P), rhombohedral (R, a setting of the hexagonal lattice), simple tetragonal (P), body-centered tetragonal (I), simple orthorhombic (P), base-centered orthorhombic (C), body-centered orthorhombic (I), face-centered orthorhombic (F), monoclinic (P and C), and triclinic (P) [Level A; src: [D27-B118] Ashcroft & Mermin, [D27-B117] Kittel, [D27-B128] Bragg's *The Crystalline State*]. The enumeration of the 14 was completed in the nineteenth century through the work of Bravais, Fedorov, and Schoenflies; its modern derivation — requiring the lattice to be invariant under a discrete group of point operations — is a standard application of group theory developed in Part 4 (§4.2) [Level A; src: [D27-B141] Nye, *Symmetry and Related Properties of Crystals*].

The **primitive cell** is the smallest volume that tiles space by translation alone; its volume is V_p = |**a**₁·(**a**₂×**a**₃)| and it contains exactly one lattice point (counting shared corners fractionally). A **conventional cell** is a larger, usually higher-symmetry cell chosen to display the crystal's full point-group symmetry: the FCC conventional cubic cell has volume a³ and contains four lattice points, while the primitive rhombohedral cell of the same lattice has volume a³/4 [Level A; src: [D27-B117], [D27-B118]]. The choice matters practically: X-ray diffraction and most tabulated lattice parameters refer to the conventional cell, while band-structure counting and Brillouin-zone volumes refer to the primitive cell [Level A; src: [D27-B118], [D27-B171] ICSD for tabulated conventions]. The reciprocal lattice (§3.1.4) is constructed from whichever primitive vectors are chosen, and its first Brillouin zone is the same geometric object regardless of cell choice — only the labeling of high-symmetry points changes [Level A; src: [D27-B118], [D27-B44] Bouckaert–Smoluchowski–Wigner].

### 3.1.2 Point groups and space groups; symmetry operations

The symmetry of a crystal is expressed by operations that leave its structure invariant. The **point-group operations** act on a point about a fixed origin: the identity E; proper rotations C_n about an axis by angle 2π/n; reflections σ in a mirror plane; inversion i through a point; and the composite operations S_n = σ·C_n (improper rotations, or rotoinversions). Because the operation must map the lattice onto itself, only certain rotation orders are allowed in a periodic crystal: in two dimensions n = 1, 2, 3, 4, 6; in three dimensions the allowed axes are n = 1, 2, 3, 4, 6 as well — the famous crystallographic restriction that forbids fivefold axes in periodic crystals (its violation defines quasicrystals, §2.5/§2.7 of the historical account) [Level A; src: [D27-B117], [D27-B141], [D27-B106] Steinhardt & Ostlund for the quasicrystal exception].

Combining all point operations compatible with a lattice yields the **32 crystallographic point groups** (in Schoenflies notation O_h, T_d, D_6h, …; in Hermann–Mauguin notation m-3m, -43m, 6/mmm, …) [Level A; src: [D27-B141], [D27-B128]]. When translations are included, the full symmetry group is a **space group**: in addition to point operations, a space group may contain **screw axes** (rotation followed by translation along the axis) and **glide planes** (reflection followed by translation within the plane). There are exactly **230 distinct space groups** in three dimensions, classified by the International Tables for Crystallography [Level A; src: [D27-B141], [D27-B128]]. The symmetry content of a crystal is not bookkeeping: it determines which tensor properties are allowed (e.g., piezoelectricity requires the absence of a center of inversion [D27-B138] Birss), which phonon modes exist, which band degeneracies are protected, and which X-ray reflections are systematically absent (§3.1.6) [Level A for the group-theoretic statement; src: [D27-B141], [D27-B138]].

### 3.1.3 Crystal systems; lattice parameters

A crystal's lattice is characterized by six **lattice parameters**: three edge lengths a, b, c and three interaxial angles α (between b and c), β (between a and c), γ (between a and b). The **seven crystal systems** are defined by the constraints these parameters must satisfy for the lattice to possess the corresponding point symmetry [Level A; src: [D27-B117], [D27-B141]]:

| System | Constraints | Lattice parameters |
|---|---|---|
| Cubic | a = b = c, α = β = γ = 90° | 1 independent |
| Tetragonal | a = b ≠ c, α = β = γ = 90° | 2 independent |
| Orthorhombic | a ≠ b ≠ c, α = β = γ = 90° | 3 independent |
| Hexagonal | a = b ≠ c, α = β = 90°, γ = 120° | 2 independent |
| Rhombohedral | a = b = c, α = β = γ ≠ 90° | 2 independent |
| Monoclinic | a ≠ b ≠ c, α = γ = 90°, β ≠ 90° | 4 independent |
| Triclinic | a ≠ b ≠ c, α ≠ β ≠ γ ≠ 90° | 6 independent |

(Conventionally the hexagonal and rhombohedral settings are combined as the "hexagonal family"; the 14 Bravais lattices distribute as 3 cubic, 2 tetragonal, 4 orthorhombic, 1 hexagonal, 2 monoclinic, 1 triclinic, and the rhombohedral lattice counted within the hexagonal family — total 14.) Canonical examples fix the physical content: silicon is cubic diamond (Fd-3m) with a = 5.431 Å; gallium arsenide is cubic zinc blende (F-43m) with a = 5.653 Å; α-quartz is trigonal/rhombohedral; calcite is trigonal; graphite is hexagonal [Level A for the space-group assignments; Level B for lattice constants, src: [D27-B161] Madelung data handbook, [D27-B166] Landolt–Bornstein, [D27-B171] ICSD]. Lattice parameters are measured to parts per million by X-ray diffraction — the technique whose physics (Bragg's law, structure factor) is treated in Part 8 — and the values tabulated in the ICSD and ICDD databases are the standard reference [Level A; src: [D27-B171], [D27-B172]].

### 3.1.4 Reciprocal lattice; first Brillouin zone; high-symmetry points

The **reciprocal lattice** is the Fourier dual of the direct lattice: a lattice in k-space whose primitive vectors **b**₁, **b**₂, **b**₃ satisfy

$$\mathbf{a}_i \cdot \mathbf{b}_j = 2\pi\,\delta_{ij}, \tag{3.2}$$

i.e., each reciprocal vector is perpendicular to the two direct-lattice vectors that do not correspond to it, with magnitude 2π divided by the interplanar spacing along that direction [Level A; src: [D27-B118], [D27-B119] Ziman]. A general reciprocal-lattice vector is **G** = h**b**₁ + k**b**₂ + l**b**₃ with integer Miller indices h, k, l (§3.1.6). The reciprocal lattice is what X-ray diffraction actually measures: diffraction occurs when the scattering vector equals a reciprocal-lattice vector (Bragg's law, §2.3) [Level A; src: [D27-B13], [D27-B118]].

The **first Brillouin zone** (1BZ) is the Wigner–Seitz cell of the reciprocal lattice — the set of k-points closer to the origin than to any other reciprocal-lattice point, constructed as the intersection of the perpendicular bisector planes of the shortest **G** vectors [Level A; src: [D27-B44], [D27-B118]]. It is the fundamental domain of crystal momentum: because the Hamiltonian is periodic in **k** with the periodicity of the reciprocal lattice, all distinct Bloch states are labeled by k inside the 1BZ [Level A; src: [D27-B118], [D27-B19] Bloch]. Two reciprocal-lattice dualities recur constantly: a **face-centered** direct lattice has a **body-centered** reciprocal lattice and vice versa, so that the first Brillouin zone of FCC (the lattice of Cu, Al, Si, GaAs) is a *truncated octahedron* — six square faces normal to ⟨100⟩ and eight hexagonal faces normal to ⟨111⟩ — while the BCC direct lattice (Fe, W, Na) has a *rhombic dodecahedron* zone [Level A; src: [D27-B118], [D27-B117]].

The zone's high-symmetry points carry standard labels: **Γ** is the zone center (k = 0); **X** the center of a square face (⟨100⟩ direction); **L** the center of a hexagonal face (⟨111⟩); **W** the corner where square and hexagonal faces meet; **K** and **U** along the hexagonal-face edges, for the FCC zone. Electronic band structures are plotted along symmetry-dictated paths such as Γ–X–W–K–Γ–L–U–W–L–K|U, and phonon dispersions along Γ–X–L–Γ etc.; the path choice follows from the requirement that the path sample all inequivalent directions of the zone [Level A; src: [D27-B44], [D27-B118]]. Bouckaert, Smoluchowski, and Wigner's 1936 paper "Theory of Brillouin zones" [D27-B44] systematized this construction and remains the standard reference for zone geometry; the modern computational treatment (k-point sampling, tetrahedron integration) is deferred to Part 4 §4.4 [Level A; src: [D27-B44]].

### 3.1.5 Lattice with basis; basis vs lattice

A real crystal is rarely a bare Bravais lattice. The general definition is **lattice + basis**: identical motifs (the basis — one or more atoms, ions, or molecules) attached to every lattice point [Level A; src: [D27-B117], [D27-B118]]. The distinction is essential: the lattice specifies the periodicity; the basis specifies what sits at each lattice point and therefore determines the chemistry, the number of atoms per cell, and most of the physics.

Canonical examples fix the pattern. **Diamond** (Si, Ge, C) is an FCC lattice with a two-atom basis at positions (0,0,0) and (¼,¼,¼) of the conventional cubic cell — two interpenetrating FCC sublattices displaced along the body diagonal; its space group is Fd-3m. **Zinc blende** (GaAs, InP, ZnS) has the same two-atom positions but the basis atoms are different species, lowering the symmetry to F-43m and making the crystal non-centrosymmetric — the origin of its piezoelectric and second-order nonlinear-optical properties [Level A; src: [D27-B117], [D27-B138], [D27-B147]]. **Rock salt** (NaCl) is an FCC lattice with a two-atom basis at (0,0,0) and (½,½,½) — alternatively described as two interpenetrating FCC sublattices offset by half a body diagonal. **Perovskite** (CaTiO₃, and the cuprate superconductors of §2.7.4) is a simple cubic lattice with a three-atom basis at the cube corners, face centers, and body center [Level A; src: [D27-B117], [D27-B161]].

The basis count N directly controls the number of phonon branches: a primitive cell with N atoms has 3N phonon branches — three acoustic and 3N−3 optical (§3.2.2) — and supports N electronic bands per spin in the tight-binding sense (§3.3.6). Graphene is the minimal case: a hexagonal lattice with a two-carbon-atom basis, producing the two-atom honeycomb whose inequivalent sublattices generate the Dirac cones of §2.7.5 [Level A; src: [D27-B117], [D27-B52]]. The primitive cell — not the conventional cell — is what enters these counts, which is why silicon's diamond structure (8 atoms per conventional cell, 2 per primitive cell) has six phonon branches, not twenty-four [Level A; src: [D27-B117], [D27-B118]].

### 3.1.6 Miller indices; crystal planes

**Miller indices** provide a compact notation for crystal planes and directions. A family of lattice planes is denoted (hkl), where h, k, l are the smallest integers proportional to the reciprocals of the plane's intercepts on the **a**₁, **a**₂, **a**₃ axes: a plane intercepting at a/h, b/k, c/l has indices (hkl) [Level A; src: [D27-B117], [D27-B128]]. A direction is denoted [uvw] for the vector u**a**₁ + v**a**₂ + w**a**₃ reduced to smallest integers; braces {hkl} denote all symmetry-equivalent planes, angle brackets ⟨uvw⟩ all equivalent directions [Level A; src: [D27-B117], [D27-B141]].

The physical content of Miller indices is threefold. First, the spacing between adjacent (hkl) planes is

$$d_{hkl} = \frac{2\pi}{|h\mathbf{b}_1 + k\mathbf{b}_2 + l\mathbf{b}_3|}, \tag{3.3}$$

which is why the indices appear as the reciprocal-lattice vector in diffraction: Bragg's law 2d·sinθ = nλ (§2.3, Eq. 2.x) becomes the condition **k**_out − **k**_in = **G** [Level A; src: [D27-B13], [D27-B118]]. Second, not all planes contain atoms: the **structure factor**

$$F_{hkl} = \sum_j f_j\, e^{2\pi i (hx_j + ky_j + lz_j)}, \tag{3.4}$$

summed over the basis atoms in the cell, vanishes for systematically absent reflections — for FCC crystals (h,k,l must be all even or all odd), for BCC (h+k+l even), and for the diamond glide planes of the diamond structure (additional absences such as h+k+l = 4n+2) [Level A; src: [D27-B13], [D27-B128], [D27-B118]]. Third, surface notation uses the same indices: a "Si(001) surface" is the crystal cut perpendicular to [001], and surface reconstructions are labeled by the ratio of surface to bulk periodicity — Si(111) 7×7 (§2.7.3) is the (111) plane with a sevenfold supercell in both surface directions [Level A; src: [D27-B87], [D27-B117]]. The complete crystallographic notation — lattice centering symbols P, I, F, A, B, C, R combined with point-group symbols — is documented in the International Tables and summarized in Bragg's *The Crystalline State* [D27-B128] and Nye [D27-B141]; tabulated structural data live in the ICSD and PDF-4+ databases [D27-B171], [D27-B172].

## 3.2 Lattice dynamics concepts

### 3.2.1 Phonons as quantized lattice vibrations

The atoms of a crystal are not fixed; they vibrate about their equilibrium positions. In the **harmonic approximation** the interatomic potential is expanded to quadratic order in the displacements, and the equations of motion become a coupled set of linear oscillators — one for each Cartesian component of each atom in the primitive cell. The normal modes of this system are plane waves labeled by a wavevector **k** (restricted to the first Brillouin zone) and a branch index s = 1…3N, with frequencies ω_s(**k**) determined by the **dynamical matrix** (the mass-weighted force-constant matrix, whose eigenvalue problem is treated in Part 4 §4.3) [Level A; src: [D27-B16] Born & von Kármán 1912, [D27-B132] Born & Huang, [D27-B133] Maradudin et al.].

Second quantization of these harmonic modes produces the **phonon**: the quantum of lattice vibration, carrying energy ħω_s(**k**) and crystal momentum ħ**k** [Level A; src: [D27-B16], [D27-B132]]. Phonons obey Bose–Einstein statistics — they are freely created and destroyed in number — which is why the lattice specific heat follows the Planck/Debye forms rather than the Fermi–Dirac forms of electrons (§3.2.5) [Level A; src: [D27-B14], [D27-B15], [D27-B16]]. The phonon concept was born in Born and von Kármán's 1912 papers "Zur Theorie der Gitterschwingungen" [D27-B16] — the same year Debye published his specific-heat theory [D27-B14] — and the word itself entered the literature through Debye's and later usage; the historical development is treated in §2.4 [Level A; src: [D27-B14], [D27-B16]].

The harmonic approximation's domain of validity is bounded: it is excellent at low temperature and for small displacements, but real crystals are anharmonic (§3.2.6), and the approximation fails qualitatively at phase transitions, where a phonon frequency softens to zero — the **soft mode** mechanism of structural phase transitions reviewed by Cowley [D27-B64], [D27-B65], [D27-B68] and treated in the ferroelectric context by Blinc & Žekš [D27-B67]. Phonons are also not the only lattice excitations: in magnetic crystals the spin-wave quanta (**magnons**) are the magnetic analog, with dispersion relations derived from the Heisenberg model (§3.8); the phonon–magnon distinction is one of the terminology pairs catalogued in §3.10 [Level A; src: [D27-B56] Bloch's T^{3/2} law, [D27-B134]–[D27-B136]].

### 3.2.2 Acoustic vs optical phonons; branches

The 3N branches of a crystal with N atoms per primitive cell divide into two classes. The three **acoustic branches** are the continuation of the three sound waves of the continuum: at long wavelength (k → 0) all atoms in the cell move *in phase*, the crystal translates rigidly, and ω → 0 linearly in k. One acoustic branch is longitudinal (LA, compressional displacement along **k**) and two are transverse (TA, shear displacement perpendicular to **k**) [Level A; src: [D27-B117], [D27-B118], [D27-B132]]. The remaining **3N−3 optical branches** describe *relative* motion of the atoms within the basis: at k = 0 the atoms oscillate against each other with finite frequency, and these modes couple directly to infrared radiation (their name: they are the modes that produce optical absorption in ionic crystals) [Level A; src: [D27-B117], [D27-B118]].

The counting is fixed by the basis: monatomic Bravais crystals (Cu, Al, Fe — one atom per primitive cell) have only three acoustic branches and no optical branches at all; two-atom bases (Si, Ge, diamond; GaAs, zinc blende; graphene) have three acoustic + three optical branches; NaCl-type crystals likewise have three optical branches, but because the basis atoms carry opposite charges the optical modes are strongly infrared-active — the origin of the Reststrahlen bands and the Lyddane–Sachs–Teller relation (§3.6, Part 3 remainder) [Level A; src: [D27-B117], [D27-B118], [D27-B74] Ziman]. The optical branches need not be degenerate: in anisotropic or low-symmetry crystals each branch is a distinct ω_s(**k**) surface, and degeneracies occur only where symmetry requires them — group-theoretic selection rules fixed by the crystal's point group [Level A; src: [D27-B141], [D27-B132]].

### 3.2.3 Dispersion relations; group velocity; phase velocity

The function ω_s(**k**) — the **phonon dispersion relation** — is the central object of lattice dynamics. It is obtained from the eigenvalue problem of the dynamical matrix,

$$\det\left| D_{\alpha\beta}(\kappa\kappa';\mathbf{k}) - \omega^2 M_\kappa\,\delta_{\kappa\kappa'}\delta_{\alpha\beta}\right| = 0, \tag{3.5}$$

discussed in full in Part 4 §4.3; the physical content is that ω depends on **k** because the restoring forces couple atoms separated by lattice vectors [Level A; src: [D27-B132], [D27-B133]]. Two velocities characterize a phonon wave packet: the **phase velocity** v_ph = ω/k (the speed of a point of constant phase) and the **group velocity** v_g = ∂ω/∂k (the speed of energy and information transport) [Level A; src: [D27-B117], [D27-B119]]. For acoustic branches at long wavelength both reduce to the sound velocity — longitudinal ~8–9 km/s and transverse ~5–6 km/s in typical semiconductors (Level B; src: [D27-B161], [D27-B163] tabulated elastic constants) — while near zone boundaries the group velocity drops toward zero at the zone edge where ∂ω/∂k = 0 by symmetry, producing the flat portions of real dispersions that dominate thermal transport (§3.2.6) [Level A for the kinematic statements; src: [D27-B117], [D27-B118]].

Phonon dispersion is measured directly by **inelastic neutron scattering** — a thermal neutron exchanges energy ħω and momentum ħ**k** with the lattice — and by inelastic X-ray and electron scattering; the experimental methods are treated in Part 8 and the theoretical cross-section in the neutron-scattering references [D27-B90], [D27-B91]. Calculated dispersions from density-functional perturbation theory now agree with measured ones to a few percent across most of the zone for simple crystals [Level B; src: [D27-B177]–[D27-B179] for the computational methods, [D27-B133] for the harmonic theory].

### 3.2.4 Density of states; Van Hove singularities

The **phonon density of states** g(ω) counts the number of modes per unit frequency:

$$g(\omega) = \frac{V}{(2\pi)^3}\sum_s \int_{BZ} d^3k\;\delta\big(\omega - \omega_s(\mathbf{k})\big), \tag{3.6}$$

normalized so that ∫g(ω)dω = 3N per primitive cell [Level A; src: [D27-B133], [D27-B117]]. Its shape is controlled by the dispersion: where ω_s(**k**) is flat — ∂ω/∂**k** ≈ 0 — many modes pile up at nearly the same frequency, producing **Van Hove singularities**, integrable divergences (square-root cusps in three dimensions) at saddle points and critical points of the dispersion surfaces [Level A; src: [D27-B133], [D27-B118]]. The acoustic branches contribute a Debye-like ω² law at low frequency (g(ω) ∝ ω² because v_g ≈ const), while each optical branch contributes a peak near its zone-center frequency broadened by dispersion [Level A; src: [D27-B118], [D27-B132]]. The density of states is the bridge between microscopic dispersion and thermodynamics: every thermal and transport property that sums over modes — specific heat, thermal conductivity, neutron-scattering intensity — is a weighted integral of g(ω) [Level A; src: [D27-B133], [D27-B117]].

### 3.2.5 Debye model; Einstein model; Dulong–Petit law

Three model results organize the thermal physics of the lattice. The **Dulong–Petit law** — C_V = 3Nk_B per mole of atoms at temperatures high compared with all phonon frequencies — follows from classical equipartition: each of the 3N quadratic degrees of freedom carries k_BT/2 of kinetic and k_BT/2 of potential energy [Level A; src: [D27-B14] context, [D27-B117]]. Its failure at low temperature — measured specific heats falling far below 3Nk_B — was the puzzle that drove quantum lattice theory (§2.4) [Level A; src: [D27-B14], [D27-B15]].

Einstein's 1907 model [D27-B15] replaced the spectrum by a single frequency ω_E for all 3N modes, giving

$$C_V = 3Nk_B\left(\frac{\theta_E}{T}\right)^2 \frac{e^{\theta_E/T}}{\left(e^{\theta_E/T}-1\right)^2}, \tag{3.7}$$

with Einstein temperature θ_E = ħω_E/k_B; it captures the exponential freezing-out of modes but fails quantitatively because real crystals have a continuum of frequencies, not one [Level A for the model; Level C for its quantitative accuracy; src: [D27-B15], [D27-B14]]. Debye's 1912 model [D27-B14] instead assumes a linear acoustic dispersion ω = vk cut off at ω_D chosen so that the total mode count is 3N, giving the celebrated low-temperature law

$$C_V = \frac{12\pi^4}{5}Nk_B\left(\frac{T}{\theta_D}\right)^3 \quad (T \ll \theta_D), \tag{3.8}$$

with Debye temperature θ_D = ħω_D/k_B, and recovering Dulong–Petit for T ≫ θ_D [Level A; src: [D27-B14]]. The model is exact only in the long-wavelength acoustic limit; optical modes and dispersion curvature produce deviations that are handled by the true density of states (§3.2.4) [Level A; src: [D27-B14], [D27-B133]].

Representative Debye temperatures (Level C; tabulated values from [D27-B163] Touloukian and [D27-B161] Madelung): diamond θ_D ≈ 2230 K (the highest of any solid, reflecting light atoms and stiff bonds), copper θ_D ≈ 343 K, silicon θ_D ≈ 645 K; germanium ≈ 374 K and GaAs ≈ 344 K (Level C; src: [D27-B161], [D27-B163]). The Debye T³ law is the experimental diagnostic of acoustic-phonon-dominated specific heat: it is observed in insulators and in metals after subtracting the small electronic γT term (§3.3 and Part 5 §5.2) [Level A for the law; Level B for specific measurements; src: [D27-B14], [D27-B117]].

### 3.2.6 Anharmonicity; phonon–phonon scattering; Umklapp processes

The harmonic approximation is the zeroth order of lattice dynamics; real crystals are **anharmonic**. Expanding the interatomic potential beyond quadratic order produces phonon–phonon interactions: cubic terms allow one phonon to decay into two (or two to merge into one), quartic terms renormalize frequencies and lifetimes [Level A; src: [D27-B132], [D27-B133]]. These processes have three macroscopic consequences. First, phonons acquire finite lifetimes — they are not exact eigenstates — broadening spectral lines in neutron and optical spectroscopy [Level B; src: [D27-B133], [D27-B90]]. Second, the lattice **expands on heating**: the thermal average of the displacement is nonzero because the potential is asymmetric (the Grüneisen picture; the Grüneisen parameter γ relates thermal expansion to specific heat, treated in Part 7) [Level A; src: [D27-B117], [D27-B133]]. Third, anharmonic scattering limits **thermal conductivity**: in insulators κ_l falls roughly as 1/T at high temperature because phonon–phonon collisions multiply with T, in contrast to metals where electrons dominate κ [Level A for the mechanism; Level B for the T dependence; src: [D27-B117], [D27-B119], [D27-B146] Mason].

The momentum bookkeeping of phonon scattering distinguishes **normal processes** (N-processes), in which the total crystal momentum is conserved, from **Umklapp processes** (U-processes), in which the total momentum changes by a reciprocal-lattice vector **G** — scattering that "wraps around" the Brillouin zone [Level A; src: [D27-B118], [D27-B133]]. Only Umklapp processes degrade heat current, because normal processes merely redistribute momentum among modes; the crossover between N- and U-dominated regimes is what produces the maximum in κ_l(T) of insulators [Level A; src: [D27-B117], [D27-B133]]. The same crystal-momentum conservation — modulo **G** — governs electron scattering in §3.3.1: it is the lattice analog of momentum conservation in a periodic medium, and its violation by disorder, defects, and boundaries is what produces electrical resistance (§3.5) [Level A; src: [D27-B118], [D27-B119]].

## 3.3 Electronic structure concepts

### 3.3.1 Bloch theorem; Bloch waves; crystal momentum

The single most important theorem of solid-state physics states that in a periodic potential V(**r** + **R**) = V(**r**), the one-electron Schrödinger equation has eigenfunctions of the form

$$\psi_{n\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}}\,u_{n\mathbf{k}}(\mathbf{r}), \qquad u_{n\mathbf{k}}(\mathbf{r}+\mathbf{R}) = u_{n\mathbf{k}}(\mathbf{r}), \tag{3.9}$$

proved by Felix Bloch in 1928 [D27-B19] and extended to electron dynamics in his 1933 paper [D27-B22] [Level A; src: [D27-B19], [D27-B22], [D27-B118]]. The wavefunction is a plane wave modulated by a lattice-periodic function; the quantum number **k** — the **crystal momentum** or wavevector — labels the state, restricted to the first Brillouin zone (§3.1.4) [Level A; src: [D27-B118]].

Two subtleties are essential. First, ħ**k** is *not* the true momentum: the canonical momentum operator −iħ∇ acting on ψ gives ħ**k** + (−iħ∇u), which differs from ħ**k** by a periodic part; what is conserved in a perfect crystal is crystal momentum **modulo a reciprocal-lattice vector** — an electron can scatter from **k** to **k**′ only if **k**′ − **k** = **G** + **q** where **q** is the momentum carried by the scatterer (phonon, defect, photon) [Level A; src: [D27-B118], [D27-B119], [D27-B74]]. Second, the Bloch form is exact only for a strictly periodic potential: real crystals have defects, surfaces, and disorder that break periodicity, and amorphous solids have no periodicity at all — there the concept is replaced by localized states and the Anderson problem (deferred to PHYS-D26) [Level A for the theorem's exactness; Level C for its approximate usefulness in disordered systems; src: [D27-B118], [D27-B104]–[D27-B105], [D27-B195]]. The semiclassical equations of electron motion in a band — ħ d**k**/dt = **F**_ext, v = (1/ħ)∇_kE — follow directly from the Bloch form and are derived in Part 4 §4.4 [Level A; src: [D27-B118], [D27-B22]].

### 3.3.2 Band structure; energy bands; band gaps

The eigenvalues E_n(**k**) of the periodic Schrödinger equation, indexed by band n = 1, 2, …, constitute the **band structure**: continuous functions over the Brillouin zone that may overlap or be separated by **band gaps** — energy ranges containing no allowed states [Level A; src: [D27-B118], [D27-B120] Callaway]. Two idealized limits bracket the real problem. In the **empty-lattice approximation** the potential is set to zero and the bands are free-electron parabolas folded back into the first zone by reciprocal-lattice translations; the resulting "bands" touch and cross freely and contain no gaps — a purely geometrical construction used as a reference [Level B as approximation; src: [D27-B118], [D27-B120]]. In the **nearly-free electron model** a weak periodic potential V(**r**) = Σ_G V_G e^{i**G**·**r**} couples free-electron states whose wavevectors differ by **G**; at each Bragg plane (zone boundary) the degeneracy splits by 2|V_G|, opening a gap [Level B as approximation; src: [D27-B118], [D27-B120]]. The complementary **tight-binding limit** — electrons bound to atoms with hopping between neighbors — gives bands as broadened atomic levels (§3.3.6) [Level B; src: [D27-B120], [D27-B121] Harrison].

Real band structures lie between these limits and are computed by the methods of §3.3.6–3.3.8. The qualitative output — which bands cross the Fermi level, where gaps open, where degeneracies sit — determines everything else in this part: whether the material is a metal, semimetal, semiconductor, or insulator (§3.3.3), what the Fermi surface looks like (§3.3.5), and how electrons respond to fields, light, and temperature [Level A for the framework; Level B for computed bands; src: [D27-B118], [D27-B120], [D27-B121]]. The historical assembly of band theory — Wilson's filling classification, Peierls' instability, the Sommerfeld–Bethe synthesis — is treated in §2.5 and §2.8.2 [Level A; src: [D27-B20], [D27-B21], [D27-B23]].

### 3.3.3 Metals, semimetals, semiconductors, insulators

The classification of solids by electronic structure is a statement about band filling and gap size. A **metal** has bands that cross the Fermi level: the Fermi surface is a closed (or multiply connected) surface in k-space enclosing a partially filled band, and there are available states infinitesimally above E_F, giving finite conductivity at T = 0 [Level A; src: [D27-B118], [D27-B20]]. An **insulator** has completely filled bands separated from empty bands by a large gap E_g ≳ several eV; at ordinary temperatures k_BT ≪ E_g, so no carriers are excited and σ → 0 as T → 0 [Level A; src: [D27-B118]]. A **semiconductor** is an insulator with a moderate gap — typically 0.1–3 eV — such that thermal excitation across the gap produces a measurable carrier density that grows exponentially with T (n ∝ e^{−E_g/2k_BT} for intrinsic material) [Level A for the mechanism; Level B for the gap ranges; src: [D27-B118], [D27-B153] Seeger, [D27-B159]–[D27-B161] for tabulated gaps]. A **semimetal** has a small band overlap — valence and conduction bands cross slightly so both electron and hole pockets exist at the Fermi level with very low carrier density; bismuth, graphite, and graphene at charge neutrality are the canonical examples [Level A; src: [D27-B118], [D27-B52]].

The boundary between "semiconductor" and "insulator" is conventional, not sharp: Si (E_g ≈ 1.12 eV at 300 K), Ge (0.66 eV), GaAs (1.42 eV), SiC (2.3–3.3 eV depending on polytype), and diamond (5.5 eV) span the range, and the gap itself is temperature-dependent — it shrinks roughly linearly with T via electron–phonon renormalization, a caution against using 300 K values at other temperatures [Level B for the values; src: [D27-B159] Cardona & Peter, [D27-B160] Yu & Cardona, [D27-B161] Madelung; the temperature dependence is Level A]. A further distinction is **degenerate vs nondegenerate**: when doping or temperature pushes the Fermi level into a band, the material becomes a degenerate semiconductor behaving metal-like in transport — the boundary relevant to transparent conductors and thermoelectrics (§3.7, Part 3 remainder) [Level A; src: [D27-B118], [D27-B153]]. Zero-gap materials — graphene and the Dirac/Weyl semimetals — occupy the limiting case where the conduction and valence bands touch at isolated points or lines [Level A for graphene; Level B for the broader class; src: [D27-B52], [D27-B195]].

### 3.3.4 Effective mass tensor; group velocity

Near a band extremum the dispersion is parabolic, E(**k**) ≈ E_0 + ħ²k_i k_j/(2m*_{ij}), and the curvature defines the **effective mass tensor**

$$\left(\frac{1}{m^*}\right)_{ij} = \frac{1}{\hbar^2}\frac{\partial^2 E}{\partial k_i \,\partial k_j}, \tag{3.10}$$

a symmetric second-rank tensor whose eigenvalues may be positive (electron-like, band minimum) or negative (hole-like, band maximum) and whose eigenvectors give the principal axes [Level A; src: [D27-B118], [D27-B120]]. The effective mass is what enters all transport: the semiclassical acceleration is ħ d**k**/dt = **F**_ext, so dv/dt = **F**_ext/m* — the crystal's periodic potential is entirely absorbed into the mass renormalization [Level A; src: [D27-B118], [D27-B22]]. It is emphatically a tensor, not a scalar: silicon's conduction-band electrons have longitudinal mass m*_l ≈ 0.98 m_e and transverse mass m*_t ≈ 0.19 m_e (six ellipsoidal valleys along ⟨100⟩), while its valence-band holes are warped, described by Luttinger parameters rather than a single mass [Level B for the values; src: [D27-B32], [D27-B33] cyclotron resonance, [D27-B159], [D27-B160]].

The **group velocity** of a Bloch electron is

$$\mathbf{v}(\mathbf{k}) = \frac{1}{\hbar}\nabla_{\mathbf{k}} E(\mathbf{k}), \tag{3.11}$$

the velocity of the wave packet and the quantity measured in transport; at a band extremum v = 0, and the velocity is largest on steep parts of the dispersion [Level A; src: [D27-B118], [D27-B22]]. The **hole** is the quasiparticle of a nearly full band: removing an electron of velocity **v** and charge −e is equivalent to adding a positive carrier of charge +e and velocity −**v**; hole transport, with its positive Hall coefficient and negative effective mass (in the electron picture), is treated in §3.5 [Level A; src: [D27-B118], [D27-B153]]. The effective-mass approximation breaks down when the band is strongly nonparabolic — in narrow-gap semiconductors like InSb, in graphene's linear Dirac spectrum where m* is replaced by the velocity v_F (§2.7.5), and in strongly correlated systems where the quasiparticle picture itself fails (→ PHYS-D26) [Level B for the nonparabolic cases; Level C for the quasiparticle assumption in correlated materials; src: [D27-B52], [D27-B153], [D27-B148]].

### 3.3.5 Fermi surface; Fermi energy; Fermi velocity

At T = 0 all states below the **Fermi energy** E_F are occupied and all above are empty; the surface E(**k**) = E_F in k-space is the **Fermi surface** — a two-dimensional object (a sphere for free electrons, a distorted multi-sheeted surface for real metals) whose topology and geometry control all metallic properties [Level A; src: [D27-B118], [D27-B120]]. The Fermi wavevector k_F fixes the carrier density through the enclosed volume (Luttinger's theorem: the enclosed k-space volume equals the electron density times (2π)³, robust against interactions in a Fermi liquid) [Level A for the free-electron version; Level B for Luttinger's theorem in interacting systems; src: [D27-B118], [D27-B148] Girvin & Yang]. The **Fermi velocity** v_F = (1/ħ)|∇_kE|_{E_F} sets the electron's speed at the Fermi level — ~1.6×10⁶ m/s in Cu, ~10⁶ m/s in graphene — and enters every transport and optical formula [Level B for specific values; src: [D27-B118], [D27-B52]].

The Fermi surface is directly measurable: the **de Haas–van Alphen effect** and **Shubnikov–de Haas oscillations** — quantum oscillations of magnetization and resistance in strong magnetic fields — measure extremal cross-sectional areas of the Fermi surface, A(ε) = 2π(n + γ − φ)ħ/(eB), reconstructing its shape orbit by orbit [Level A for the physics; Level B for the reconstruction technique; src: [D27-B25], [D27-B26], [D27-B32]–[D27-B33] for the cyclotron-resonance determination of effective masses]. The canonical example is copper: its Fermi surface is a distorted sphere with eight "necks" reaching the hexagonal {111} faces of the Brillouin zone — a consequence of the band gaps at the zone boundary pulling the constant-energy surface outward along ⟨111⟩ — and the free-electron estimate E_F ≈ 7 eV (worked example below) agrees with the measured value to ~10% [Level B for the Cu Fermi-surface shape and E_F; src: [D27-B118], [D27-B161]]. In semiconductors and insulators there is no Fermi surface at all — E_F lies in the gap — which is the sharpest structural distinction between metals and nonmetals [Level A; src: [D27-B118]].

### 3.3.6 Nearly-free electron model; tight-binding model

Two complementary approximations bracket the band-structure problem and are the conceptual workhorses of the field. The **nearly-free electron (NFE) model** treats the crystal potential as a weak perturbation on free electrons; its output is plane-wave bands with gaps 2|V_G| opening at each Brillouin-zone boundary, largest for the strongest Fourier components of V(**r**) — in simple metals the gap at the zone boundary is typically 1–10 eV [Level C as approximation; Level B for typical gap sizes; src: [D27-B118], [D27-B120]]. The model is quantitatively reasonable for simple metals (Na, Al, the noble metals) where the pseudopotential is weak, and qualitatively correct everywhere for the *existence* of gaps at zone boundaries [Level C; src: [D27-B118]].

The **tight-binding (TB) model** is the opposite limit: electrons are assumed bound to atomic orbitals with hopping amplitude t(R) = ⟨φ_i|H|φ_j(R)⟩ between sites separated by lattice vector **R**, giving the dispersion

$$E(\mathbf{k}) = \varepsilon_0 + \sum_{\mathbf{R}} t(\mathbf{R})\,e^{i\mathbf{k}\cdot\mathbf{R}}, \tag{3.12}$$

where ε_0 is the atomic level and the sum runs over neighbors [Level C as approximation; src: [D27-B120], [D27-B121], [D27-B117]]. For a single s-orbital and nearest-neighbor hopping on a chain, E(k) = ε_0 + 2t cos(ka) — bandwidth 4|t|; for graphene's two-atom honeycomb basis the same construction produces the two-band Hamiltonian whose eigenvalues E = ±t|f(**k**)| vanish linearly at the K and K′ points, giving the massless Dirac spectrum of §2.7.5 [Level B for graphene's TB description; src: [D27-B52], [D27-B117]]. TB is the natural language for narrow-band systems — organic conductors, transition-metal oxides, and the 2D materials — where bands derive from identifiable atomic orbitals, and its parameters are routinely fitted to DFT bands or experiment [Level B; src: [D27-B120], [D27-B121], [D27-B50]].

### 3.3.7 Pseudopotentials; plane-wave methods

The deep Coulomb potential of the nucleus and the strongly bound core electrons are computationally expensive and physically irrelevant to bonding and band formation. The **pseudopotential method** replaces them by a smooth effective potential acting only on valence electrons — constructed so that the valence wavefunctions match the true ones outside the core region — reducing the plane-wave basis needed for convergence by one to two orders of magnitude [Level A for the method; Level B for its accuracy; src: [D27-B121] Harrison, [D27-B120] Callaway]. The historical development — Slater's APW method of the 1930s–50s, the Phillips–Cohen pseudopotential program of the 1950s–60s — is treated in §2.6.4 [Level A; src: [D27-B120], [D27-B121]]. Modern variants — norm-conserving, ultrasoft, and projector-augmented-wave (PAW) potentials — preserve accuracy while further reducing basis size; the practical implementations live in the open-source codes Quantum ESPRESSO, GPAW, ABINIT, and CP2K [D27-B177]–[D27-B180], with methodological depth deferred to PHYS-D42 [Level A for the methods; Level B for performance claims; src: [D27-B177]–[D27-B180]].

The plane-wave basis itself is natural for periodic systems: Bloch functions are expanded as ψ = Σ_G c_G e^{i(**k**+**G**)·**r**}, and the secular equation becomes a matrix eigenvalue problem in **G**-space whose dimension is set by the kinetic-energy cutoff — a convergence parameter controlled by the pseudopotential hardness [Level A; src: [D27-B118], [D27-B120], [D27-B121]]. The empty-lattice test — setting V = 0 and checking that the bands reproduce free-electron parabolas folded into the zone — is the standard validation of any band code [Level A; src: [D27-B120]].

### 3.3.8 Density-functional theory for band structures

The modern workhorse for computing E_n(**k**) is density-functional theory, founded by the Hohenberg–Kohn theorems [D27-B34] and the Kohn–Sham construction [D27-B35], treated historically in §2.7.1 [Level A; src: [D27-B34], [D27-B35]]. For band structures specifically, DFT solves the Kohn–Sham equations self-consistently in a plane-wave/pseudopotential basis to obtain the effective potential, then diagonalizes the resulting Hamiltonian on a **k**-point mesh to produce E_n(**k**) throughout the Brillouin zone [Level A for the procedure; src: [D27-B46] Sholl & Steckel, [D27-B47] Martin, [D27-B48] Parr & Yang].

DFT's systematic limitations for band structures are part of the concept itself. The Kohn–Sham eigenvalues are *not* exactly quasiparticle energies — they are auxiliary quantities of a fictitious non-interacting system — and the exact exchange–correlation functional has a derivative discontinuity that causes the local-density and gradient approximations to **underestimate semiconductor band gaps by roughly 40–50%** [Level A for the formal statement; Level B for the numerical magnitude; src: [D27-B42] Onida–Reining–Rubio, [D27-B37]–[D27-B38], [D27-B45]]. The standard correction is the **GW approximation**, which computes the electron self-energy Σ = iGW and shifts Kohn–Sham levels to true quasiparticle energies, recovering gaps to ~0.1–0.3 eV accuracy at much higher cost [Level A for the method; Level B for the accuracy; src: [D27-B42], [D27-B43] Aryasetiawan & Gunnarsson]. Modern practice combines DFT with hybrid functionals (mixing exact exchange) or empirical gap corrections for rapid screening, reserving GW and higher-level methods (QPGW, DMFT — deferred to PHYS-D26) for quantitative gaps [Level B as practice; src: [D27-B46], [D27-B47], [D27-B168]–[D27-B170] for the high-throughput databases that consume these calculations]. The Berry-phase and topological invariants computable from the same Kohn–Sham wavefunctions — the modern theory of polarization [D27-B39], [D27-B40] and the topological-band framework of Vanderbilt [D27-B41] — connect this section forward to the topological materials of §2.7.6 and to PHYS-D26 [Level A for the framework; Level B for applications; src: [D27-B39]–[D27-B41]].

---

## Worked example — Fermi energy of copper

*(Real numbers; unit check included. Evidence level: Level A for the free-electron formalism and the FCC lattice of Cu; Level B for the lattice constant and the agreement with the measured Fermi energy.)*

**Setup.** Copper is an FCC monovalent metal: 4 atoms per conventional cubic cell, one 4s conduction electron per atom. With lattice constant a = 3.615 Å (Level B; src: [D27-B161] Madelung, [D27-B166] Landolt–Bornstein), the conduction-electron density is

$$n = \frac{4}{a^3} = \frac{4}{(3.615\times10^{-10}\ \mathrm{m})^3} = \frac{4}{4.724\times10^{-29}\ \mathrm{m}^3} = 8.47\times10^{28}\ \mathrm{m}^{-3}. \tag{W.3.1}$$

Treating the conduction electrons as free — justified for Cu because the 4s band is wide and nearly parabolic, and the Fermi surface is a distorted sphere (§3.3.5) — the Fermi wavevector follows from the enclosed-volume condition k_F³ = 3π²n:

$$k_F = (3\pi^2 n)^{1/3} = \left(3\pi^2 \times 8.47\times10^{28}\right)^{1/3} = \left(2.508\times10^{30}\right)^{1/3} = 1.36\times10^{10}\ \mathrm{m}^{-1}. \tag{W.3.2}$$

Then

$$E_F = \frac{\hbar^2 k_F^2}{2m_e} = \frac{(1.0546\times10^{-34}\ \mathrm{J\,s})^2\,(1.36\times10^{10}\ \mathrm{m}^{-1})^2}{2\,(9.109\times10^{-31}\ \mathrm{kg})} = 1.13\times10^{-18}\ \mathrm{J} = 7.0\ \mathrm{eV}. \tag{W.3.3}$$

**Unit check.** ħk has units of momentum (J·s·m⁻¹ = kg·m·s⁻¹); (ħk)²/2m then has units kg²·m²·s⁻²/kg = J. Converting J to eV via 1 eV = 1.602×10⁻¹⁹ J gives 7.0 eV. The result agrees with the measured Cu Fermi energy (~7 eV, Level B; src: [D27-B118] Ashcroft & Mermin, [D27-B161]) to within ~10% — the discrepancy being the expected error of the free-electron model for a real band structure [Level B].

**Geometry check.** The nearest Brillouin-zone boundary is the hexagonal {111} face at distance π√3/a = 1.51×10¹⁰ m⁻¹ from Γ; k_F = 1.36×10¹⁰ m⁻¹ is ~90% of that distance. In the *empty-lattice* approximation the Fermi sphere would therefore remain just inside the zone — but the real Cu Fermi surface develops eight necks reaching the zone boundary because the band gaps at the {111} faces lower the band energy there, extending the constant-energy surface outward (§3.3.5) [Level B; src: [D27-B118]]. This is a concrete illustration of why the free-electron estimate is a starting point, not the answer: it gets E_F right to 10% but misses the Fermi-surface topology entirely.

## Figure descriptions

**Figure 3.1 — FCC reciprocal lattice and first Brillouin zone.** *Left panel:* the direct FCC lattice of Cu (conventional cubic cell, lattice points at corners and face centers, a = 3.615 Å) and its primitive rhombohedral cell (volume a³/4). *Right panel:* the reciprocal lattice — BCC with cubic constant 4π/a — and its Wigner–Seitz cell, the truncated-octaohedron first Brillouin zone, showing the high-symmetry points Γ (center), X (square-face centers, ⟨100⟩), L (hexagonal-face centers, ⟨111⟩), W (corners), and K (hexagonal-face edges). A sphere of radius k_F = 1.36×10¹⁰ m⁻¹ is drawn inscribed relative to the {111} faces at 1.51×10¹⁰ m⁻¹ — the free-electron Fermi sphere of the worked example, which in reality distorts into the necked Cu Fermi surface. *Physical point:* the Brillouin zone is the fundamental domain of crystal momentum; every band structure E_n(**k**) and every phonon dispersion ω_s(**k**) is defined on this cell and repeated by reciprocal-lattice translation [Level A for the construction; src: [D27-B44], [D27-B118]].

**Figure 3.2 — Phonon dispersion of a diamond-structure crystal (schematic, Si-like).** *Panel:* ω vs **k** along the path Γ–X–W–K–Γ–L of the FCC Brillouin zone, showing the three acoustic branches (LA, TA — the TA branches degenerate along high-symmetry directions by symmetry) rising linearly from Γ with sound velocities ~5–9 km/s, and the three optical branches beginning at finite frequency at Γ (~15 THz for Si, Level C; src: [D27-B161], [D27-B163]) and dispersing downward toward the zone boundary. Flat regions near the zone edges produce the Van Hove singularities of the density of states (§3.2.4). *Physical point:* the 3N = 6 branches reflect the two-atom primitive basis; acoustic modes are in-phase motion with ω → 0 at Γ, optical modes are relative motion of the two sublattices with ω(0) > 0 [Level A; src: [D27-B117], [D27-B132]].

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D27-Inst-03.md — Part 3 Part A (§3.1 crystal structure concepts: Bravais lattices, point groups and space groups, crystal systems, reciprocal lattice and Brillouin zones, lattice-with-basis, Miller indices; §3.2 lattice dynamics concepts: phonons, acoustic/optical branches, dispersion and velocities, density of states and Van Hove singularities, Debye/Einstein/Dulong–Petit models, anharmonicity and Umklapp processes; §3.3 electronic structure concepts: Bloch theorem and crystal momentum, band structure and gaps, metals/semimetals/semiconductors/insulators, effective mass and group velocity, Fermi surface, nearly-free-electron and tight-binding models, pseudopotentials and plane-wave methods, DFT for band structures). Includes one worked example (Fermi energy of copper, with unit and geometry checks) and two figure descriptions.

**Word count:** `7,640` words in this installment (recorded by `wc -w` at time of writing; target 7,000–8,000).

**Split point (binding for Installment 04):** Part 3 continues with §3.4 Defect and disorder concepts (point defects, Frenkel/Schottky defects and defect thermodynamics, dislocations, grain boundaries/stacking faults/twins, surface structure and reconstruction, impurity levels and compensation, alloy scattering and localization → D26), §3.5 Transport concepts (Drude model, Boltzmann equation, relaxation-time approximation, conductivity and mobility, Hall effect, magnetoresistance, thermoelectric effects, thermal conductivity and Wiedemann–Franz, scattering mechanisms), §3.6 Dielectric concepts (polarization, susceptibility, Clausius–Mossotti, optical phonons/Reststrahlen, ferroelectricity, piezoelectricity/pyroelectricity), §3.7 Semiconductor concepts (intrinsic/extrinsic, doping, carrier statistics, p–n junctions, heterojunctions and band alignment, Schottky barriers, semiconductor lasers), §3.8 Magnetic concepts (Heisenberg model, Curie/Curie–Weiss, itinerant/Stoner, antiferromagnetism, ferrimagnetism, exchange interactions, anisotropy), §3.9 Surface and interface concepts, §3.10 terminology distinctions table, and §3.11 common misconceptions catalog — completing Part 3. Estimated ~5,500–6,500 words. Part 4 (Mathematical Foundations, ~8,000 words) then begins in Installment 05; the downstream installment boundaries shift accordingly and should be rebalanced at that point.

**Next installment:** `installments/PHYS-D27-Inst-04.md` — Part 3 §§3.4–3.11 only (no Part 4 material).

**Open flags carried forward:** (i) The "one-third to one-half of physics" claim in §1.4 remains a community estimate — Level C. (ii) Brewster's 1826 optical work is cited via general crystal-optics references [D27-B92]–[D27-B94] (no primary in bibliography). (iii) Landau's phase-transition papers are cited through structural-phase-transition reviews [D27-B64]–[D27-B68]; no Russian primary in bibliography. (iv) Debye temperature values (diamond 2230 K, copper 343 K, silicon 645 K) are Level C tabulated values from [D27-B163]; germanium ≈ 374 K and GaAs ≈ 344 K added this installment at the same Level C via [D27-B161], [D27-B163]. (v) Si lattice constant 5.431 Å and GaAs 5.653 Å are Level B tabulated values via [D27-B161], [D27-B166], [D27-B171]. (vi) Si effective masses m*_l ≈ 0.98 m_e, m*_t ≈ 0.19 m_e are Level B via cyclotron-resonance measurements [D27-B32], [D27-B33] and data handbooks [D27-B159], [D27-B160]. (vii) Cu Fermi energy ≈ 7 eV and Fermi-surface necks are Level B via [D27-B118], [D27-B161]. (viii) Si zone-center optical phonon frequency ~15 THz in Figure 3.2 is Level C via [D27-B161], [D27-B163]. (ix) Si/Ge/GaAs/SiC/diamond band gaps are Level B tabulated values via [D27-B159]–[D27-B161]; the ~40–50% LDA/GGA gap underestimation is Level B via [D27-B42]. (x) Bibliography citation keys are drawn exclusively from `plan/BIBLIOGRAPHY.md`; the five *(VERIFY)* entries (B80, B83, B84, B155, B175) remain excluded from citation. (xi) Carried from prior installments: STM/Bednorz–Müller/von Klitzing/Alferov–Kroemer primaries cited via Nobel lectures/reviews; magic-angle TBG superconductivity Level C; Shockley surface state via [D27-B87]–[D27-B89] (not flagged B84). (xii) The 14-Bravais-lattice and 32-point-group/230-space-group counts are Level A standard crystallographic results cited to [D27-B117], [D27-B118], [D27-B141], [D27-B128]; no derivation given here (deferred to Part 4 §4.2).
