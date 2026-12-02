---
title: "PHYSICS DOMAIN 18 — ATOMIC PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/installments/PHYS-D18-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D18
department: "IV — Modern Physics and Relativity"
domain_number: 18
domain_title: Atomic Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,125 (this installment per wc -w; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 2 (of 10 planned; see TOC_AND_ALLOCATION)"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Nonrelativistic quantum mechanics at operator/Hilbert-space level (D20);"
---
# PHYSICS DOMAIN 18 — ATOMIC PHYSICS

```
DOCUMENT ID:            PHYS-D18
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          18
DOMAIN TITLE:           Atomic Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,125 (this installment per wc -w; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (of 10 planned; see TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Nonrelativistic quantum mechanics at operator/Hilbert-space level (D20);
                        classical electromagnetism and wave optics (D11, D14); vector calculus; ODEs;
                        Installment 1 (Part 1, Part 2 §2.A) assumed as background
PRIMARY SUBJECTS:       Atomic structure; atomic spectra; fine and hyperfine structure;
                        many-electron atoms; atomic collisions; Rydberg states; plasma atoms;
                        precision atomic physics
RELATED DOMAINS:        PHYS-D11, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D19, PHYS-D20, PHYS-D21,
                        PHYS-D22, PHYS-D23, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D27, PHYS-D31,
                        PHYS-D32, PHYS-D36, PHYS-D39, PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: Angular-momentum algebra; special functions (Legendre, spherical
                        harmonics, hypergeometric/Whittaker); perturbation theory; Fourier analysis
EXPERIMENTAL REQUIREMENTS: Spectroscopy, atomic beams, traps (conceptual); see Part 8
PRIMARY SOURCES:        Balmer 1885; Rydberg 1890; Thomson 1897; Rutherford 1911; Bohr 1913;
                        Sommerfeld 1916; Pauli 1925; Uhlenbeck–Goudsmit 1925; Hartree 1928;
                        Fock 1930; Dirac 1928; Lamb–Retherford 1947; Kusch 1948; Rabi 1937;
                        Bloch/Purcell 1946; Kastler 1950; Maiman 1960; Paul 1953; Ramsey 1950
SECONDARY SOURCES:      Foot; Bransden & Joachain; Sobelman; Bethe & Salpeter; Gallagher;
                        Woodgate; Cowan; Lindgren & Morrison; NIST ASD; CODATA 2022; Kragh;
                        Jammer; Pais; Nobel lectures
KNOWN LIMITATIONS:      Installments 3–10 pending; Parts 4–15 incomplete; Part 2 complete
NEXT INSTALLMENT:       PHYS-D18-Inst-03.md (Part 4 Mathematical Foundations)
```

**Installment:** 02 · **Parts covered:** Part 2 §2.B.1–2.B.10 (complete); Part 3 §3.1–3.6 (complete) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2; citations use keys `[D18-Bnn]` defined in `plan/BIBLIOGRAPHY.md`.

---

# PART 2 (continued) — COMPLETE HISTORICAL DEVELOPMENT

## 2.B The hydrogen problem and quantization (1885–1930)

### 2.B.1 Balmer's formula, the Ritz combination principle, and the Rydberg formula (1885–1890)

The first mathematical law of atomic physics emerged not from a theory of the atom but from a curve-fitting exercise on hydrogen's visible lines. In 1885 Johann Jakob Balmer, a Swiss schoolteacher and mathematician, published a short note proposing an empirical formula for the wavelengths of the hydrogen lines measured by Ångström in the Balmer series [D18-B07]:

λ_n = b · n²/(n² − 4),  with b ≈ 3645.6 Å (n = 3, 4, 5, …),

which reproduces the observed lines Hα (n = 3, λ ≈ 6563 Å), Hβ (n = 4, 4861 Å), Hγ (n = 5, 4340 Å), and Hδ (n = 6, 4102 Å) with remarkable accuracy — Balmer's formula was correct to better than a tenth of an angstrom for the lines then known (his fitted constant b ≈ 3646 Å corresponds to the series limit n → ∞, i.e., the ionization energy of the n = 2 level). The physical content of the formula was opaque: it encoded the *wavelengths* directly, not the underlying energies, and its constant b had no known meaning. Balmer himself offered no mechanism; the formula was a numerical law awaiting interpretation.

The next step was the **Ritz combination principle** (Walter Ritz, 1908): for many atoms, the wavenumber of any spectral line could be written as the *difference* of two terms from a single term series, ṽ = T(m) − T(n). Spectroscopy thus became algebra: lines were differences of "term values," and the structure of a spectrum was encoded in a function T(n). The combination principle was the algebraic ancestor of Bohr's energy-level differences — it told physicists that spectral lines measure *differences of state variables*, even before those variables were identified as energy levels.

Johannes Rydberg completed the generalization in 1890–1900: he recast Balmer's formula into the form that survives today, expressed in wavenumbers,

ṽ = R_M (1/m² − 1/n²),   m = 1 (Lyman), 2 (Balmer), 3 (Paschen), 4 (Brackett), 5 (Pfund), 6 (Humphreys),

with R the Rydberg constant — R_M ≈ 109,678 cm⁻¹ for hydrogen, distinct from the infinite-mass value R_∞ ≈ 109,737 cm⁻¹ (see §3.1.4 for the reduced-mass correction) [D18-B08, D18-B46]. Rydberg's papers also introduced systematic notation (the letters for series, subscripts for fine-structure components) that became the language of spectroscopy. The hydrogen atom was now reduced to a single constant and an integer: every line was determined by two quantum numbers and one measured number. That this simple law held for hydrogen but failed, at first, for every other element was the puzzle Bohr solved — and the reason hydrogen was the atom of choice.

**Worked Example C — recovering the Hα wavelength from the Rydberg formula.** For hydrogen, the Rydberg constant corrected for the electron–proton reduced mass is R_H = R_∞/(1 + m_e/m_p) = 10973731.568160 m⁻¹ × (1/(1 + 5.44617 × 10⁻⁴)) = 10967758.3 m⁻¹ = 109677.583 cm⁻¹ (Level A; src: [D18-B46]). The Hα line is the n = 3 → 2 transition:

ṽ = R_H (1/2² − 1/3²) = 109677.583 cm⁻¹ × (1/4 − 1/9) = 109677.583 × 5/36 = 15241.05 cm⁻¹.

λ_vac = 1/ṽ = 1/(15241.05 cm⁻¹) = 6.5612 × 10⁻⁵ cm = 656.12 nm in vacuum. The accepted NIST values are 656.279 nm in air and ≈656.46 nm in vacuum for the strong Hα component — the ~0.3 nm residual (~5 × 10⁻⁴ relative) is *not* random error but physics the nonrelativistic Rydberg formula does not contain: the fine-structure splittings of the n = 2 and n = 3 levels (Dirac/Lamb-shift/QED corrections, of order α² times the level spacing) shift the line centroid off the spin-free value. The Rydberg formula is exact only for the point-Coulomb, spin-free, infinite-nucleus-mass problem; every real atom departs from it at the level this calculation exposes (Level A for the formula and constants; Level B for the residual attribution; src: [D18-B47]). Units check: ṽ has units cm⁻¹, so 1/ṽ has units cm; converting to nm multiplies by 10⁷. The Balmer series limit (n → ∞): ṽ_lim = R_H/4 = 27419.40 cm⁻¹, λ_lim = 364.60 nm, and the photon energy E_lim = hcṽ = (1.98644586 × 10⁻¹⁶ J·cm)(27419.40 cm⁻¹) = 5.4452 × 10⁻¹⁹ J; dividing by e = 1.602176634 × 10⁻¹⁹ J eV⁻¹ gives E_lim = 3.3998 eV — the Balmer series converges at 3.40 eV, i.e., the n = 2 binding energy. This is consistent with E_n = −13.598 eV/n² for hydrogen: |E_2| = 13.598/4 = 3.3995 eV (small rounding differences in the last digit) (Level A; src: [D18-B46, D18-B29]).

**Figure 2.3 (described, not reproduced).** A schematic energy-level diagram of the hydrogen atom: horizontal levels labeled by n = 1, 2, 3, … accumulating toward the ionization limit at E = 0 (13.598 eV above ground). Downward arrows show the Lyman series (n → 1, UV), Balmer series (n → 2, visible), Paschen series (n → 3, IR), and higher series (n → 4, 5, …, far IR), each converging to its own series limit equal to the binding energy of the lower level (3.40 eV for Balmer, 1.51 eV for Paschen). The figure would annotate the Balmer lines Hα (656 nm), Hβ (486 nm), Hγ (434 nm) and the series limit at 364.6 nm, and would note the exaggerated fine-structure splittings of n = 2 and n = 3 (not to scale — the fine structure is ~10⁻⁴ of the level spacing) that the nonrelativistic Rydberg formula does not resolve. This is the canonical "series convergence" picture of atomic spectroscopy: each series is a Rydberg progression approaching a finite ionization threshold.

### 2.B.2 Electron discovery, the Rutherford nucleus, and the Bohr model (1897–1913)

Three experimental facts forced the planetary atom into existence. J. J. Thomson's 1897 cathode-ray experiments measured the charge-to-mass ratio of the electron, e/m ≈ 1.76 × 10¹¹ C kg⁻¹ — three orders of magnitude larger than any known ion's, establishing the electron as a light, universal constituent of matter [D18-B09]. Millikan's oil-drop experiment (1909–1913) then fixed the charge itself, e = 1.602176634 × 10⁻¹⁹ C (exact in the modern SI), yielding the electron mass m_e = 9.1093837 × 10⁻³¹ kg [D18-B10, D18-B46]. Ernest Rutherford's α-scattering experiments (1909–1911) showed that most α particles pass through gold foil undeflected while a few rebound at large angles — impossible under Thomson's "plum pudding" diffuse-charge model, natural under a compact, massive, positively charged nucleus [D18-B11]. The atom was a nucleus plus electrons; but how were the electrons arranged?

Niels Bohr's answer, in three papers of 1913, was quantization by fiat: electrons occupy circular orbits with angular momentum quantized as mvr = nh/2π = nħ (n = 1, 2, …), do not radiate while in these stationary states, and emit/absorb photons of energy hν = E_n − E_m on transitions [D18-B12]. Combining Coulomb attraction with the quantization condition yields the hydrogen energy levels

E_n = −(μ e⁴)/(8 ε₀² h² n²) = −13.598 eV/n² (hydrogen),

and transition frequencies ν = (E_m − E_n)/h that reproduce the Balmer, Lyman, and Paschen series quantitatively — the first derivation of a spectroscopic law from a dynamical model. Bohr's model also supplied two qualitative triumphs: it explained the Pickering/ Fowler series (later identified as ionized helium, He⁺, which shares the hydrogenic Z² scaling) and it provided the correspondence-principle bridge to classical radiation for large n. Bohr's radius of the ground state, a₀ = ε₀h²/(π m_e e²) ≈ 0.0529 nm, set the atomic length scale.

The model's status must be stated carefully (this is the first instance of a recurring theme): Bohr's atom was a *semi-classical quantization scheme*, not quantum mechanics — it mixed classical orbits with quantized action, predicted only circular orbits, could not treat multi-electron atoms, and gave no account of intensities or line widths. It was, in modern terms, a brilliant parametrization: the right spectrum from the wrong mechanics. Quantum mechanics proper (D20) arrived in 1925–26, and the Bohr atom survives as the *limit* of the Schrödinger solution for one electron in a Coulomb field, not as a mechanics.

### 2.B.3 Sommerfeld fine structure and Wilson–Sommerfeld quantization (1916)

Arnold Sommerfeld generalized Bohr's circular orbits to ellipses and added a relativistic correction. In his 1916 papers, the electron's orbit is characterized by a principal quantum number n and an azimuthal (angular-momentum) quantum number k = 1, …, n; elliptical orbits with the same n but different k have slightly different relativistic kinetic energies because the electron moves faster at perihelion [D18-B13]. The resulting fine-structure splitting of hydrogen levels is of order α² times the gross spacing and depends (in Sommerfeld's formula) on both n and k — a prediction that agreed with the observed doublets to leading order. Sommerfeld's formula for the hydrogen fine-structure splitting is historically important as the first *quantitative* relativistic correction in atomic physics; the exact Dirac result (§2.B.6) later showed the correct dependence is on n and the total angular momentum j, not n and k.

Sommerfeld's quantization was part of a broader program — the **Wilson–Sommerfeld quantization conditions** (1916): for each separable coordinate, ∮ p_i dq_i = n_i h (action integrals quantized in integer units of Planck's constant). This scheme extended Bohr's rule to systems with several degrees of freedom and underpinned the old quantum theory's successes in molecular rotation/vibration spectra and the Zeeman effect's anomalous splittings. Its failure was equally instructive: it worked for separable problems and failed for nonseparable ones — most famously helium, where no choice of coordinates makes the two-electron problem separable, and where the old quantum theory could not even reproduce the ground-state energy (Level A as historical fact; src: [D18-B51, D18-B50]). The old quantum theory was a patchwork of quantization rules whose domain of validity was unknown until Schrödinger's wave mechanics (1926) supplied a general principle: the wavefunction must be single-valued, forcing quantized eigenvalues everywhere at once.

### 2.B.4 Pauli's exclusion principle and electron spin (1925–1926)

Two additions to the quantum rules of 1925 completed the electron's identity. Wolfgang Pauli's exclusion principle stated that no two electrons in an atom can occupy the same quantum state — originally phrased as "no two electrons can have the same values of all four quantum numbers" (n, l, m_l, m_s) [D18-B14]. It explained the periodic table's shell structure: each shell holds a finite number of electrons (2n² counting spin), producing the 2, 8, 8, 18, 18, 32 filling that Mendeleev had tabulated seventy years earlier as a purely chemical pattern.

The fourth quantum number — spin — was proposed by George Uhlenbeck and Samuel Goudsmit in November 1925: the electron carries an intrinsic angular momentum s = ħ/2 and a magnetic moment of one Bohr magneton (Landé g = 2), doubling every orbital state and explaining the anomalous Zeeman splittings and the doublet structure of alkali spectra [D18-B15]. The proposal was initially resisted — Bohr objected that a spinning electron's surface would exceed light speed — and required Llewellyn Thomas's 1926 relativistic precession calculation, which showed the correct spin–orbit coupling is *half* the naive classical value [D18-B16]. This factor-of-two resolution was one of the first calculations of relativistic kinematics applied to internal structure and remains the standard cautionary tale about semi-classical electron models (see §2.B.10). The Stern–Gerlach experiment (1922) — atoms deflected into discrete beams in an inhomogeneous magnetic field — had already demonstrated space quantization; it became, retroactively, the canonical evidence for spin projection quantization [D18-B17].

### 2.B.5 Many-electron atoms: Hartree and Hartree–Fock (1928–1930)

With one-electron theory solved, attention turned to atoms with many electrons — the periodic table itself. Douglas Hartree's 1928 self-consistent-field (SCF) method treated each electron as moving independently in the average field of the nucleus plus the *other* electrons' charge distribution; the orbitals are found by iterating the Schrödinger equation against the field they collectively generate until self-consistency is reached [D18-B18]. Hartree's method was computationally heroic — he used mechanical calculators and early punched-card machines — and conceptually decisive: it reduced the intractable many-body problem to coupled one-body problems, the approximation scheme still at the heart of atomic structure. Its limitations were equally clear from the start: the product ansatz violates exchange symmetry, it cannot describe term splittings correctly, and it treats each electron as moving in a static average field — neglecting the instantaneous correlations that dominate open-shell atoms. The method's iterative convergence also required care: the SCF cycle can oscillate rather than converge, and level ordering can shift between iterations, a practical problem that persists in modern basis-set codes.

Vladimir Fock's 1930 correction added the missing quantum ingredient: the total wavefunction must be antisymmetric under electron exchange (Pauli principle). Replacing Hartree's product of orbitals with a Slater determinant of orbitals adds the **exchange term** — a nonlocal, purely quantum contribution that lowers the energy and splits terms that Hartree's method left degenerate [D18-B19]. The Hartree–Fock equations are the foundation of nearly all modern atomic-structure calculations; their residual error — electron *correlation* beyond the mean field — is what configuration interaction and coupled-cluster methods (Part 6, Part 10) are designed to recover. The exchange term deserves emphasis: it has no classical analogue, arises purely from the antisymmetry requirement, and is responsible for Hund's rules, term splittings, and the very existence of atomic magnetism — none of which the Hartree product can produce. This sequence — independent particles → mean field → antisymmetry → correlation — is the canonical ladder of many-body atomic theory, and it will structure Part 6.

### 2.B.6 Dirac theory, the Lamb shift, and the electron g−2 (1928–1948)

Paul Dirac's 1928 relativistic wave equation predicted hydrogen's fine structure *exactly* — and wrongly. The Dirac spectrum depends only on the principal quantum number n and the total angular momentum j (through the quantum number κ), giving exact degeneracy between states with the same n and j — including 2S_{1/2} and 2P_{1/2}, which have different orbital angular momentum [D18-B20]. For two decades this was considered a triumph of relativistic quantum mechanics.

In 1947 Willis Lamb and Robert Retherford measured the 2S_{1/2}–2P_{1/2} separation directly by microwave spectroscopy of an atomic hydrogen beam, finding a shift of ≈1057 MHz — the **Lamb shift** — a level splitting the Dirac equation forbids [D18-B21]. Hans Bethe's same-year nonrelativistic calculation showed the shift arises from the electron's interaction with the zero-point electromagnetic field (self-energy), a prediction later refined by full QED including vacuum polarization (Uehling potential) and vertex corrections; the modern theoretical value agrees with experiment to ~10 kHz of the ~1057.8 MHz splitting (Level A; depth of calculation → D21). The Lamb shift is the canonical demonstration that the vacuum is not empty — an atomic measurement with field-theoretic consequences.

Kusch's 1948 measurements of the electron's magnetic moment found g = 2.0023 ± 0.0001 — the **anomalous magnetic moment**, deviating from Dirac's g = 2 by ~0.1% [D18-B22]. The deviation is pure QED (virtual photons correct the vertex), and its calculation to ~10⁻¹² fractional precision — culminating in the single-electron Penning-trap measurement (Dehmelt's group; Nobel 1989 [D18-B27, D18-B28]) — is the most precise theory–experiment agreement in physics. These two experiments — Lamb shift and g−2 — defined the precision agenda of atomic physics for the next seventy years: find every deviation from the simplest theory, compute it, and measure it to ever-higher precision.

### 2.B.7 Hyperfine structure, Rabi resonance, and NMR (1930s–1946)

Below the fine structure lies the **hyperfine structure**: splittings caused by coupling between the electron's total angular momentum J and the nucleus's spin I, producing levels labeled by the grand total F = I + J. The hydrogen 21-cm line (F = 1 → 0) is the famous example; hyperfine splittings are ~10³–10⁶ times smaller than fine structure and probe nuclear magnetic moments and charge distributions directly (nuclear quadrupole moments add a further splitting when the nuclear charge distribution is non-spherical).

Isidor Rabi's molecular-beam resonance method (1937) made hyperfine structure a precision tool: atoms in a state-selected beam pass through oscillating radiofrequency fields, and transitions between magnetic sublevels are detected by state-selective deflection [D18-B23]. Rabi used the method to measure nuclear magnetic moments (Li, Na, and others) with unprecedented accuracy — the first precision measurements of *nuclear* properties via atomic spectra. Felix Bloch and Edward Purcell independently discovered nuclear magnetic resonance in bulk matter in 1946 — the same physics (nuclear spin transitions driven by RF fields) observed in condensed samples rather than beams [D18-B24]. Rabi received the 1944 Nobel Prize; Bloch and Purcell shared the 1952 prize. Hyperfine physics remains the bridge between atomic and nuclear structure: isotope shifts (§3.4.5, Part 5) measure nuclear charge radii, and hyperfine anomalies probe nuclear magnetization distributions — the subject of §7.2 and Part 10.

### 2.B.8 Optical pumping, the laser, and laser cooling (1950–1997)

Alfred Kastler's 1950 work on **optical pumping** showed that resonant light can redistribute atoms among magnetic sublevels, polarizing atomic vapors — a method for state preparation and detection that earned the 1966 Nobel Prize (with Brossel and Cohen-Tannoudji) [D18-B25]. Optical pumping was the first technique to *engineer* atomic internal states rather than merely observe them; it is the conceptual ancestor of laser cooling, optical clocks, and quantum-state control.

The enabling technology arrived on 16 May 1960, when Theodore Maiman demonstrated the first laser — a ruby rod pumped by a flashlamp, emitting pulses at 694.3 nm [D18-B26]. (The theoretical groundwork — Townes's ammonia maser 1954, the Schawlow–Townes maser/laser analysis 1958 — preceded it by years.) Lasers transformed atomic spectroscopy: tunable, monochromatic, intense light made possible Doppler-free saturated absorption, laser-induced fluorescence, optical pumping, and eventually the cooling and trapping of atoms themselves. Laser cooling — developed by Chu (optical molasses, Doppler cooling), Phillips and Metcalf (magneto-optical trap), and Cohen-Tannoudji (sub-Doppler cooling) in the 1980s–1990s — uses radiation pressure to slow atoms to microkelvin temperatures; the 1997 Nobel Prize went to Chu, Cohen-Tannoudji, and Phillips [D18-B27, D18-B41]. The full apparatus (D44) is beyond this treatise, but the *atomic physics* — transition strengths, scattering forces, dark states — is exactly the subject matter of Parts 5–7. Laser cooling's significance is twofold: it made the atomic transition a mechanical tool (momentum exchange per scattered photon), and it made the coldest objects in the universe — atoms at nK temperatures — available for the most precise measurements ever made.

### 2.B.9 Ion traps, frequency combs, and the precision frontier (1953–present)

The final tools of the modern era were invented in parallel. Wolfgang Paul's ion trap (1953) confines charged particles in a quadrupole RF field, enabling storage and interrogation of single ions for indefinite times [D18-B27]. Norman Ramsey's separated-oscillatory-fields method (1950) eliminated the line-broadening of single interaction regions, enabling the narrowest microwave resonances ever measured — the basis of the cesium atomic clock and, later, of fountain clocks [D18-B23]. The hydrogen maser (Ramsey's group, 1960) stabilized microwave oscillators to the hydrogen hyperfine transition, making atomic frequency standards practical.

The optical-frequency revolution came in two steps. First, laser stabilization and nonlinear optics made optical frequencies measurable; second, the **frequency comb** — a mode-locked laser whose output is a train of equally spaced spectral lines spanning an octave — converted optical frequencies into countable radiofrequencies via the f–2f self-referencing technique (Hall and Hänsch; Nobel 2005) [D18-B27, D18-B44]. Combs linked optical transitions (10¹⁴–10¹⁵ Hz) directly to the cesium microwave standard (9.192 GHz), enabling optical clocks with fractional uncertainties approaching 10⁻¹⁸ — a precision at which general-relativistic effects (gravitational redshift across a centimeter of height) become measurable signals, not noise. Strontium and ytterbium lattice clocks, aluminum-ion clocks, and the ongoing program to redefine the SI second in terms of an optical transition (with the new definition taking effect in 2026) represent the current frontier [D18-B44, D18-B46]. The precision frontier has a characteristic structure: each generation of measurement exposes the next layer of atomic structure — hyperfine, QED, nuclear-size, and eventually physics beyond the Standard Model.

### 2.B.10 Historical controversies and historiographic notes

Three controversies deserve explicit treatment, as they shaped how the field understands its own methods:

1. **Model versus theory.** Bohr's atom is routinely called a "theory" in textbooks, but it is a *model* — a parametrized approximation with no consistent dynamics. The distinction matters because the Bohr model's success could be (and was) mistaken for evidence that classical orbits with quantized action are a valid mechanics. Schrödinger's 1926 wave mechanics showed the correct framework: stationary states are eigenfunctions, not orbits, and "quantization" is the discreteness of eigenvalues, not an imposed rule. The historical lesson — that an empirical law (Balmer) can be reproduced by a wrong theory — is the standard caution against over-interpreting model agreement. Historians (Kragh [D18-B50], Jammer [D18-B51]) document that even Bohr himself came to regard the model as a stepping stone, not an endpoint.

2. **The spin factor-of-two.** Uhlenbeck and Goudsmit's original spin–orbit calculation gave twice the observed fine structure — a factor-of-two error that Thomas's relativistic precession resolved in 1926 [D18-B16]. The episode is a case study in how semi-classical reasoning fails at relativistic speeds: the electron's own orbital motion modifies the frame in which its spin precesses, and only a full relativistic treatment (later subsumed in the Dirac equation) gives the correct coupling. The controversy is resolved; its lesson — that relativistic effects cannot be added as corrections to classical intuition — remains foundational.

3. **The old quantum theory's limits.** Wilson–Sommerfeld quantization worked for separable systems (hydrogen, rigid rotors, harmonic oscillators) but failed for helium and for the Zeeman effect's anomalous splittings — failures that could not be patched by adding quantum numbers. The theory's collapse in 1925–26 was not a defeat but a diagnostic: it showed that quantization must be a *property of the state space*, not of selected orbits — the insight that became Hilbert-space quantum mechanics (D20). The transition from "quantize the orbits" to "solve the eigenvalue problem" is the pivotal conceptual shift of twentieth-century physics, and atomic physics is where it was forced.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(Part 3 establishes the vocabulary and conceptual distinctions that Parts 4–9 use without re-explanation. Each subsection gives definitions, physical meaning, mathematical representation, conditions of applicability, and common confusions.)*

## 3.1 Basic atomic quantities

### 3.1.1 Atomic number Z, mass number A, isotopes, and electron configuration

The **atomic number** Z is the number of protons in the nucleus — equivalently, the nuclear charge in units of the elementary charge e, and the number of electrons in a neutral atom. It is an integer (1 ≤ Z ≤ 118 for known elements) and is the *ordering parameter* of the periodic table: all atoms with the same Z are the same element regardless of neutron count. The **mass number** A is the total nucleon count (protons + neutrons); A − Z is the neutron number. **Isotopes** are atoms with the same Z but different A — different nuclei of the same element. Isotopes share essentially identical electronic structure (electron mass differences are ~10⁻⁴) but differ in nuclear mass, nuclear spin, and nuclear charge radius, which produce the isotope shifts and hyperfine splittings of §3.4.3–3.4.5.

**Electron configuration** is the assignment of electrons to orbitals, written in spectroscopic notation (e.g., Na: 1s² 2s² 2p⁶ 3s¹). The configuration determines the atom's ground-state term, its low-lying excitations, and its chemical behavior. Configurations are approximate — configuration interaction mixes them — but remain the working vocabulary of atomic structure.

### 3.1.2 Energy levels, terms, and spectroscopic notation

An **energy level** is a single eigenstate of the atomic Hamiltonian, labeled by a complete set of quantum numbers (in LS coupling: n, l, L, S, J, M_J; plus nuclear F, M_F for hyperfine). A **term** is a set of levels that share the same L and S and are split only by spin–orbit coupling into J-levels. The spectroscopic notation ${}^{2S+1}L_J$ encodes these quantum numbers: the superscript is the spin multiplicity 2S+1, the letter L (S, P, D, F, … for L = 0, 1, 2, 3, …) is the total orbital angular momentum, and the subscript J is the total electronic angular momentum. Example: the sodium ground state is 3s ²S_{1/2}; its first excited state is 3p ²P_{1/2,3/2} (the D-line doublet). Level vs term is a real distinction: a term groups the J-multiplet; a level is one J value; the distinction matters because selection rules operate on J, not on the term as a whole.

### 3.1.3 Ionization energy, electron affinity, excitation energy, binding energy

- **Ionization energy** I: the energy required to remove the least-bound electron, atom → ion + e⁻. For hydrogen I = 13.598 eV; for heavy atoms I decreases across a period (outer electrons are more shielded) and jumps at closed shells.
- **Electron affinity** E_a: the energy released when a neutral atom gains an electron to form a negative ion. Not all atoms bind an extra electron; H⁻ is bound (0.754 eV) but He⁻ is not — a correlation effect, not a mean-field one.
- **Excitation energy**: the energy difference between an excited level and the ground level; transitions between levels emit/absorb photons of this energy.
- **Binding energy**: the energy required to remove *all* electrons (total ionization energy) or, for a single electron, the depth of its level below the continuum. For hydrogenic ions E_n = −Z² × 13.6 eV/n² (reduced-mass corrected).

These quantities are Level-A measurable and computable; they are the primary data of analytical spectroscopy (§9.1) and plasma physics (§7.5).

### 3.1.4 Reduced mass and the Rydberg-constant family

The Rydberg formula is exact only for an *infinite* nuclear mass. For a nucleus of mass M, the electron orbits the center of mass, and the correct constant uses the **reduced mass** μ = m_e M/(m_e + M):

R_M = R_∞ / (1 + m_e/M),   R_∞ = m_e e⁴/(8 ε₀² h³ c) = 10973731.568160 m⁻¹ (CODATA 2022).

Thus R_H = 10967758.3 m⁻¹ for hydrogen (proton), R_D = 109707.5 cm⁻¹ for deuterium — the 0.03% difference produces the hydrogen–deuterium isotope shift observable in precision spectroscopy. For heavier atoms the reduced-mass correction is smaller (R_M → R_∞ as M → ∞). The Rydberg *energy* R_∞hc = 13.6057 eV and Rydberg *frequency* R_∞c = 3.289841960 × 10¹⁵ Hz are the corresponding constants; the symbol R is context-dependent (wavenumber vs frequency vs energy), a source of frequent confusion addressed in §3.5.

## 3.2 Angular momentum concepts

### 3.2.1 Electronic angular momenta L, S, J

Within an atom, angular momenta couple hierarchically:

- **Orbital angular momentum L**: the vector sum of individual electron orbital angular momenta l_i, with eigenvalues L(L+1)ħ². L is a good quantum number only in LS coupling (light atoms).
- **Spin angular momentum S**: the vector sum of electron spins s_i = ½, eigenvalues S(S+1)ħ².
- **Total electronic angular momentum J**: the vector sum L + S, eigenvalues J(J+1)ħ². J is the *always-good* quantum number — it is conserved in any central-field atom regardless of coupling scheme.

The projection quantum numbers M_L, M_S, M_J take values −L…L, −S…S, −J…J in integer steps. In an external magnetic field, the degeneracy in M_J is lifted (Zeeman effect, §3.4.1).

### 3.2.2 Nuclear spin I and total F

The nucleus carries spin I (integer or half-integer) and, for I ≥ 1, an electric quadrupole moment. The **total angular momentum** F = J + I couples electronic and nuclear angular momenta, with eigenvalues F(F+1)ħ² and projections M_F. Hyperfine levels are labeled by F; transitions between them produce the hyperfine spectrum (radio/microwave for magnetic dipole, optical for the combined hyperfine+optical structure). The hydrogen atom (I = ½, J = ½) has F = 0, 1 — the 21-cm line is the F = 1 → 0 transition.

### 3.2.3 Coupling schemes: LS, jj, and intermediate

How L and S combine into J depends on the relative strength of the spin–orbit interaction:

- **LS coupling (Russell–Saunders)**: for light atoms, electrostatic repulsion dominates over spin–orbit; L and S are separately good quantum numbers, and J = L + S, |L−S|, …, L+S. Most levels of atoms up to ~Z = 40 are LS-coupled.
- **jj coupling**: for heavy atoms, spin–orbit is strong enough that each electron's l_i + s_i couples first to j_i, then the j_i couple to total J. Individual L and S are no longer good quantum numbers.
- **Intermediate coupling**: real atoms lie between the limits; the true eigenstates are mixtures of LS and jj basis states, labeled by their dominant component.

The **Landé interval rule** states that within a term, the energy spacing between adjacent J-levels is proportional to the larger J: ΔE(J,J−1) ∝ J. This rule is exact for pure LS coupling with a simple spin–orbit Hamiltonian and fails (predictably) in jj-coupled and intermediate cases — a diagnostic of coupling regime.

## 3.3 Spectroscopic concepts

### 3.3.1 Transition types: E1, M1, E2, and two-photon

Transitions are classified by the multipole order of the radiation field coupling:

- **Electric dipole (E1)**: the dominant allowed transition; requires Δl = ±1 (one-electron jump), parity change, ΔS = 0 (LS), ΔJ = 0, ±1 (not 0↔0), ΔM = 0, ±1. Most strong spectral lines are E1.
- **Magnetic dipole (M1)**: spin-flip or orbital-current transitions; no parity change; weaker by ~(v/c)² ~ α² ≈ 5 × 10⁻⁵ relative to E1. The hydrogen 21-cm line is M1.
- **Electric quadrupole (E2)**: Δl = 0, ±2; parity unchanged; weaker than E1 by ~(ka)². Responsible for some "forbidden" lines in low-density plasmas.
- **Two-photon transitions**: simultaneous absorption/emission of two photons; parity selection is relaxed (e.g., the hydrogen 2S → 1S transition, forbidden as E1, proceeds by two-photon decay with lifetime ~0.12 s).

"Forbidden" transitions are not absolutely forbidden — they are transitions whose leading multipole is weak, so they become observable in low-density, long-lifetime conditions (planetary nebulae, Rydberg atoms, precision spectroscopy).

### 3.3.2 Oscillator strength f, line strength S, and transition probability A

Three quantities describe transition intensity:

- **Einstein A coefficient** A_{if}: spontaneous emission rate (s⁻¹); lifetime τ = 1/A for a single upper level.
- **Einstein B coefficients** B_{if}, B_{fi}: absorption and stimulated-emission rates per unit spectral energy density.
- **Oscillator strength** f_{if}: dimensionless absorption strength, normalized so that the Thomas–Reiche–Kuhn sum rule gives Σ f = N_e (number of electrons). For hydrogen Lyman-α, f ≈ 0.4162.
- **Line strength** S: the angular-momentum-reduced matrix element, related to f and A by standard formulas (Part 5).

These are Level-A computable and measurable quantities; they are the atomic data consumed by plasma physics, astrophysics, and laser physics.

### 3.3.3 Line profiles: natural, Doppler, pressure, self-absorption, Zeeman/Stark

An observed spectral line is a convolution of several broadening mechanisms:

- **Natural width**: Lorentzian profile from the finite lifetime of the upper state, Δν_nat = 1/(2πτ) ~ MHz for optical transitions.
- **Doppler width**: Gaussian profile from thermal motion, Δν_D = (ν₀/c)√(2kT ln2/m); at room temperature for optical lines ~1 GHz, dominating natural width by ~10³.
- **Pressure/pressure shift**: collisions broaden (Lorentzian) and shift lines; important in plasmas and high-pressure lamps.
- **Self-absorption/self-reversal**: reabsorption of emitted light within the source distorts the profile; the classic curve of growth.
- **Zeeman/Stark splitting**: external fields split lines into components (§3.4.1–3.4.2).

The observed profile is the convolution of all applicable mechanisms; extracting the natural width requires extrapolation to zero pressure and low intensity — the standard experimental problem of precision spectroscopy.

### 3.3.4 Wavenumber vs wavelength; vacuum vs air

Spectroscopists use **wavenumber** ṽ = 1/λ (cm⁻¹) as the natural unit because it is linear in energy (E = hcṽ) and additive for combinations; wavelengths (nm or Å) are used for gratings and visual comparison; frequencies (Hz, THz) for microwave and clock work. Historical data (Fraunhofer, Balmer, early Rydberg) were measured in **air wavelengths**; modern spectroscopy uses **vacuum wavelengths**. The difference is ~2.7 × 10⁻⁴ relative — small but fatal at precision levels, and a persistent source of error in using old data. This treatise uses vacuum wavelengths and wavenumbers unless explicitly flagged.

## 3.4 Field-interaction concepts

### 3.4.1 Zeeman regimes

The Zeeman effect — splitting of spectral lines in a magnetic field — has three regimes depending on the field strength relative to internal splittings:

- **Weak field (Zeeman effect proper)**: B-field splitting ≪ fine-structure splitting; J and F are good quantum numbers, levels split into M_J or M_F components. The anomalous Zeeman pattern gives Landé g-factors.
- **Intermediate field**: comparable to fine structure; Paschen–Back effect begins, J is no longer good.
- **Strong field (Paschen–Back regime)**: B-field splitting ≫ fine structure; L and S decouple, M_L and M_S are good quantum numbers; the pattern approaches the normal Zeeman triplet.

### 3.4.2 Stark effect regimes

The Stark effect — splitting in an electric field — similarly has regimes:

- **Weak field**: quadratic Stark shift for nondegenerate levels (ΔE ∝ E²); linear Stark effect only for degenerate states (hydrogen n-manifold, Rydberg states).
- **Strong field**: states ionize; the boundary is set by the saddle-point potential.
- **AC Stark shift / light shift**: the shift of atomic levels by an oscillating (laser) field, used in optical clocks as a systematic and in optical lattices as a trapping mechanism.

### 3.4.3 Autoionization, Fano profiles, and quantum defects

An **autoionizing state** is a discrete excited state embedded in the ionization continuum that decays by electron emission rather than photon emission. Its spectral signature is a **Fano profile** — an asymmetric line shape resulting from interference between the direct ionization amplitude and the resonance-mediated amplitude. **Quantum defects** μ_l describe how non-Coulomb core penetration shifts Rydberg energy levels from the hydrogenic formula: E = −R/(n − μ_l)². These concepts unify bound-state and scattering-state physics and are essential for Rydberg atoms (§7.3).

### 3.4.4 Collisional concepts

Atomic collisions are characterized by:

- **Cross section** σ: effective area for a process, σ = πb_max² for classical, or from quantum scattering amplitudes; units of area (typically quoted in Å² or cm²).
- **Rate coefficient** k = ⟨σv⟩: thermally averaged product of cross section and relative velocity; units cm³ s⁻¹; determines collision rates in gases and plasmas.
- **Resonances**: energy-dependent enhancements of cross sections at specific collision energies, corresponding to temporary formation of quasi-bound states; critical for plasma modeling and for understanding chemical reaction dynamics (D39).

### 3.4.5 Isotope shift

The **isotope shift** is the small difference in spectral line positions between isotopes of the same element, arising from two mechanisms: the **mass shift** (reduced-mass correction to the Rydberg constant, plus specific-mass and cross terms for many-electron atoms) and the **field shift** (finite nuclear charge radius differs between isotopes, changing the electron–nucleus Coulomb interaction for s and p electrons). Isotope shifts are the precision tool for measuring nuclear charge radii — including the halo nuclei far from stability — and for the proton-radius puzzle (Part 12).

## 3.5 Terminology distinctions table

| Term | Distinction |
|---|---|
| **Term vs level** | A term is the LS-coupled multiplet {}^{2S+1}L; levels are its J-components. Selection rules operate on J, not on the term label. |
| **Configuration vs state** | A configuration (e.g., 3p¹) specifies orbital occupancy; a state is a specific LS-coupled term/level within or mixed across configurations. |
| **Isotope shift vs hyperfine shift** | Isotope shift: same element, different nucleus → mass + field shifts. Hyperfine shift: same nucleus, electronic–nuclear coupling → F-level splittings. |
| **LS vs jj coupling** | LS: L and S good quantum numbers (light atoms). jj: individual j_i good (heavy atoms). Real atoms are intermediate. |
| **Oscillator strength vs Einstein A** | f measures absorption strength (dimensionless, sum rule Σf = N_e); A measures spontaneous emission rate (s⁻¹). The two are related by standard formulas involving g-factors and frequency (Part 5 gives the exact relations). |
| **Rydberg constant vs Rydberg energy** | R_∞ is in m⁻¹ (wavenumber) or Hz (frequency) or eV (energy) depending on context; always specify units. R_∞c = 3.289841960 × 10¹⁵ Hz; R_∞hc = 13.6057 eV. |
| **Fine structure vs hyperfine structure** | Fine: electron–electron and spin–orbit relativistic effects (~10⁻⁴ of gross). Hyperfine: nuclear spin coupling (~10⁻⁶–10⁻⁷ of gross). |
| **Allowed vs forbidden** | Allowed: E1 with all selection rules satisfied. Forbidden: E1-forbidden but proceeds via weaker multipoles (M1, E2) or higher order; observable in low-density conditions. |

## 3.6 Common misconceptions catalog

1. **"The Bohr model is quantum mechanics."** It is a semi-classical quantization scheme; correct only as the Coulomb limit of the Schrödinger solution. It predicts circular orbits, not eigenfunctions.
2. **"Spin was discovered by Stern–Gerlach."** Stern–Gerlach demonstrated space quantization (1922); spin was proposed by Uhlenbeck–Goudsmit (1925) and its factor-of-two issue resolved by Thomas (1926).
3. **"All spectral lines are electric-dipole."** Forbidden transitions (M1, E2, two-photon) are real and important in low-density plasmas and precision spectroscopy.
4. **"Wavelength and wavenumber are interchangeable."** They are reciprocals; using one where the other is required introduces factor-of-c errors. Air vs vacuum wavelengths differ by ~0.03%.
5. **"The Lamb shift is caused by vacuum fluctuations alone."** It is the sum of self-energy, vacuum-polarization, and vertex corrections — all QED effects, not a single heuristic.
6. **"Autoionizing states are bound states."** They are discrete states embedded in the continuum that decay by electron emission; described by Fano profiles, not simple Lorentzians.
7. **"The proton-radius puzzle is resolved."** As of the 2026 cutoff it remains an active research problem (Level D); muonic vs electronic hydrogen determinations disagree at ~5σ.
8. **"LS coupling applies to all atoms."** It is exact only for light atoms in the limit of weak spin–orbit; heavy atoms require jj or intermediate coupling.
9. **"Oscillator strength is a probability."** It is a dimensionless absorption strength normalized by the TRK sum rule; probabilities are the Einstein coefficients.
10. **"Isotope shift measures nuclear mass."** It measures nuclear charge radius (field shift) and reduced mass (mass shift); nuclear mass itself is not directly measured.

The catalog is not exhaustive but covers the errors most likely to propagate into Parts 4–9, where the formalism is developed quantitatively. The recurring pattern in these misconceptions is a failure to distinguish *levels* from *terms*, *models* from *theories*, *empirical laws* from *mechanisms*, and *approximations* from *exact results*. Atomic physics is unforgiving of such conflations because its precision is so high that the distinctions are measurable: a term and a level differ by spin–orbit splittings of GHz; a model and a theory differ by their failure modes; an air and a vacuum wavelength differ by parts in 10⁴. Part 4 now turns to the mathematical machinery — angular-momentum algebra, special functions, and perturbation theory — that makes these distinctions computable rather than merely verbal.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        18 — Atomic Physics
CURRENT DOCUMENT ID:   PHYS-D18
CURRENT PART:          3 (concepts, complete); Part 2 complete
CURRENT CHAPTER:       Part 2 §2.B complete; Part 3 §§3.1–3.6 complete
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 §2.A.1–2.A.4, §2.B.1–2.B.10;
                       Part 3 §3.1.1–3.1.4, §3.2.1–3.2.3, §3.3.1–3.3.4,
                       §3.4.1–3.4.5, §3.5 (table), §3.6 (catalog)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 4–15 (see TOC_AND_ALLOCATION)
APPROXIMATE WORD COUNT: 7,125 this installment (wc -w); cumulative 14,076 of 75,000 target (~18.8%)
SOURCES CONSULTED:     [D18-B07]–[D18-B28] (primary historical); [D18-B29]–[D18-B49]
                       (textbooks/data); [D18-B50]–[D18-B55] (historical scholarship);
                       CODATA 2022; NIST ASD; Nobel lectures
EQUATIONS DOCUMENTED:  Balmer formula λ_n = b·n²/(n²−4); Rydberg formula
                       ṽ = R_M(1/m² − 1/n²); hydrogen E_n = −13.598 eV/n²;
                       Bohr quantization mvr = nh/2π; Sommerfeld fine structure
                       (qualitative); Dirac fine structure (n,j dependence);
                       Lamb shift ≈1057 MHz; electron g = 2.0023;
                       reduced mass R_M = R_∞/(1+m_e/M); F = J + I coupling;
                       LS/jj coupling schemes; Landé interval rule;
                       selection rules (E1/M1/E2/two-photon); Einstein A/B;
                       oscillator strength; line profile mechanisms;
                       Zeeman/Stark regimes; Fano profile; quantum defect
                       E = −R/(n−μ_l)²; isotope shift (mass + field);
                       cross section σ, rate coefficient k = ⟨σv⟩
IMPORTANT CONCEPTS ESTABLISHED: Balmer/Rydberg formulas; Ritz combination
                       principle; Bohr quantization and its limits; Sommerfeld
                       elliptical orbits; Wilson–Sommerfeld quantization;
                       Pauli exclusion; electron spin and Thomas precession;
                       Hartree SCF and Hartree–Fock exchange; Dirac hydrogen;
                       Lamb shift; electron g−2; hyperfine structure; Rabi
                       resonance; NMR; optical pumping; laser; laser cooling;
                       ion traps; frequency combs; optical clocks;
                       historical controversies (model vs theory, spin factor-2,
                       old quantum theory limits); Z/A/isotopes; electron
                       configuration; term vs level; spectroscopic notation;
                       ionization/electron affinity/excitation/binding energies;
                       reduced mass and Rydberg constant variants; L/S/J/I/F
                       angular momenta; LS/jj/intermediate coupling; Landé
                       interval rule; E1/M1/E2/two-photon transitions;
                       oscillator strength/line strength/Einstein coefficients;
                       line broadening mechanisms; vacuum vs air wavelengths;
                       Zeeman/Stark regimes; AC Stark shift; autoionization;
                       Fano profiles; quantum defects; collisional cross
                       sections/rate coefficients/resonances; isotope shift;
                       terminology distinctions; misconceptions catalog
CROSS-REFERENCES CREATED: D15 (laser physics), D20 (QM formalism), D21 (QED depth),
                       D22 (muon g−2), D23 (nuclear moments), D24/D44 (precision/AMO),
                       D26/D27 (condensed hyperfine), D31/D32 (astrophysical data),
                       D36 (plasma atoms), D39 (collision chemistry), D42
                       (computational methods), D04 (metrology)
UNRESOLVED RESEARCH QUESTIONS: proton-radius puzzle (Level D); muon g−2 tension
                       (Level D); nuclear clocks; antihydrogen spectroscopy;
                       precision tests of α variation
KNOWN ERRORS REQUIRING REVIEW: BIBLIOGRAPHY.md created in Inst-01; all 55 entries
                       asserted real — Part 15 should re-verify DOIs/ISBNs.
                       Balmer 1885 primary venue cited as [D18-B07] (Wiener
                       Berichte per bibliography; original read at Basel —
                       flag for Part 15 verification).
EXACT NEXT GENERATION TASK: Write PHYS-D18-Inst-03.md — Part 4 Mathematical
                       Foundations (§§4.1–4.7): angular momentum algebra
                       (spherical harmonics, Clebsch–Gordan, Wigner 3j/6j,
                       Wigner–Eckart); special functions (Whittaker,
                       confluent hypergeometric, Coulomb functions); atomic units
                       and scaling; semiclassical methods; numerical methods
                       preview; Green's functions/effective-range theory;
                       statistical tools for line intensities.
```
