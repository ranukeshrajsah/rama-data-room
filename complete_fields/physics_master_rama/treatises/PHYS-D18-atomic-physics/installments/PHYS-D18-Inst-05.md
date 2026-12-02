---
title: "PHYSICS DOMAIN 18 — ATOMIC PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/installments/PHYS-D18-Inst-05.md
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
actual_word_count: "see SESSION CONTINUITY RECORD (wc -w)"
completion_status: "IN PROGRESS — Installment 5 (of 10 planned; see TOC_AND_ALLOCATION)"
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
ACTUAL WORD COUNT:      see SESSION CONTINUITY RECORD (wc -w)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of 10 planned; see TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Nonrelativistic quantum mechanics at operator/Hilbert-space level (D20);
                        angular-momentum algebra (D20/D03); special functions (D03);
                        atomic structure and spectral data conventions (Installments 1–4)
PRIMARY SUBJECTS:       The theoretical frameworks of atomic physics: old quantum theory and
                        its limits; nonrelativistic Schrödinger framework for hydrogenic atoms;
                        Dirac theory of hydrogen; independent-particle model and the
                        central-field approximation; Hartree and Hartree–Fock self-consistent
                        methods; Slater determinants and the Slater–Condon rules; Thomas–Fermi
                        statistical atom; LS/jj/intermediate coupling; atoms in external
                        fields; relativistic and QED corrections; the model hierarchy
RELATED DOMAINS:        PHYS-D03, PHYS-D07, PHYS-D15, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D22,
                        PHYS-D23, PHYS-D24, PHYS-D26, PHYS-D27, PHYS-D31, PHYS-D32, PHYS-D36,
                        PHYS-D39, PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: Central-field Schrödinger equation; variational principle;
                        self-consistent-field iteration; Slater determinants and second
                        quantization at introductory level; perturbation theory for external
                        fields; relativistic corrections to O((Zα)^4); angular-momentum
                        coupling schemes
EXPERIMENTAL REQUIREMENTS: Numerical constants verified against CODATA 2022 and NIST ASD;
                        helium ground-state benchmark energies (exact, Hartree–Fock,
                        variational)
PRIMARY SOURCES:        Bohr 1913; Sommerfeld 1916; Dirac 1928; Hartree 1928; Fock 1930;
                        Thomas 1927; Fermi 1927; Slater 1960; Bethe & Salpeter 1957;
                        Cowan 1981; Gallagher 1994; CODATA 2022; NIST ASD
SECONDARY SOURCES:      Bransden & Joachain 2003; Woodgate 1980; Foot 2005; Corney 1977;
                        Lindgren & Morrison 1986; Edmonds 1957; Varshalovich et al. 1988;
                        Kragh 2012; Jammer 1966
KNOWN LIMITATIONS:      Installments 6–10 pending; Parts 6–15 incomplete; Part 6 treats
                        theoretical frameworks at the level of atomic physics — full
                        relativistic many-body and QED machinery deferred to PHYS-D21
NEXT INSTALLMENT:       PHYS-D18-Inst-06.md (Part 7 Physical Phenomena & Mechanisms, §§7.1–7.6)
```

**Installment:** 05 · **Parts covered:** Part 6 (§§6.1–6.7) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2; citations use keys `[D18-Bnn]` defined in `plan/BIBLIOGRAPHY.md`.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

*(Part 6 answers the question every working atomic physicist asks first: **which model should I use, and how much accuracy will it buy?** Atomic physics has no single Hamiltonian that is both exactly solvable and realistic. What exists is a ladder of approximations — from Bohr–Sommerfeld orbits through the Schrödinger hydrogen atom, the Dirac hydrogen atom, the self-consistent-field atom, configuration interaction, many-body perturbation theory, and finally bound-state QED — each rungs trading exactness for tractability. The history of the discipline *is* the history of climbing this ladder. This part therefore treats each framework as a physical theory in its own right: its postulates, its mathematical structure, its successes, its failures, and its domain of validity. The worked example (§6.4.6) computes the helium ground-state energy with a simple variational wavefunction — the simplest calculation that demonstrates why electron correlation is the central unsolved problem of atomic structure. Figure 6.1 maps the model hierarchy.*)

## 6.1 The old quantum theory: Bohr–Sommerfeld framework and its limits

### 6.1.1 What the framework was

The old quantum theory — Bohr's 1913 quantization conditions as generalized by Sommerfeld in 1916 and Wilson into the Wilson–Sommerfeld rule — was not a theory of matter waves; it was a set of *selection rules imposed on classical orbits*. Its postulates were few and explicit (Level A; src: [D18-B12], [D18-B55]):

1. An electron in a stationary state occupies a classical orbit obeying the ordinary equations of motion.
2. Only orbits satisfying the quantization condition are allowed.
3. Radiation is emitted or absorbed only in transitions between stationary states, with frequency given by the Einstein relation ν = ΔE/h.
4. In the limit of large quantum numbers, quantum frequencies approach classical orbital frequencies — the correspondence principle.

Sommerfeld's contribution was to apply the quantization conditions to relativistic elliptical orbits and to introduce the azimuthal and radial quantum numbers n_φ and n_r, giving the generalized Wilson–Sommerfeld rule

∮ p_i dq_i = n_i h   (i = radial, azimuthal),

whose modern descendant is the WKB quantization condition with Maslov corrections developed in Part 4 (§4.4.2; Level A; src: [D18-B60], [D18-B32]).

### 6.1.2 What it achieved

The framework's successes were real and quantitative, not merely qualitative (Level A):

- **The hydrogen spectrum.** The Bohr condition mvr = nh/2π combined with Coulomb force balance yields E_n = −13.598 eV/n² and the Rydberg formula of Part 5 §5.1 — the entire Lyman, Balmer, Paschen, Brackett, Pfund, and Humphreys series in one stroke.
- **Fine structure.** Sommerfeld's relativistic correction to elliptical orbits reproduced the observed splitting of hydrogen lines to leading order, correctly predicting the n-dependent, j-like structure in the α²Z² approximation.
- **The correspondence principle.** It correctly dictated the asymptotic behavior of transition frequencies and provided the only available bridge between classical and quantum regimes before wave mechanics existed.
- **The helium ion.** Because He⁺ is hydrogenic (one electron), the framework predicted its spectrum with the same accuracy as hydrogen — a prediction spectacularly confirmed when the Pickering–Fowler series, originally catalogued as a "proto-hydrogen," was identified by Bohr in 1913 as the spectrum of ionized helium (Level A; src: [D18-B62], [D18-B55]).

### 6.1.3 The mathematical character of the framework

It is worth being precise about what kind of object the old quantum theory was, because its hybrid nature explains both its power and its limits. The dynamical equations were classical — Newtonian orbits under Coulomb force, relativistic corrections where Sommerfeld included them — but the *allowed* solutions were selected by conditions that had no classical justification: the action integrals had to be integer multiples of h. This is why the theory could be internally inconsistent: it applied classical mechanics where classical mechanics was wrong (the electron in a Coulomb orbit radiates continuously and should spiral into the nucleus within ~10⁻¹⁰ s, a fact known since Larmor's work and made explicit by Rutherford's own students) while imposing quantum conditions where classical mechanics was silent. Every genuine advance of 1913–1925 can be read as an attempt to repair one of these inconsistencies — Bohr's correspondence principle (1918) repaired the connection to classical physics, Pauli's exclusion principle (1925) repaired the statistics, Uhlenbeck and Goudsmit's spin (1925) repaired the Zeeman effect, and Thomas's precession (1926) repaired the spin–orbit factor of two. Wave mechanics did not so much solve these problems as dissolve them: once the electron is a wave, there is no orbit to radiate, no classical action to quantize, and spin-orbit coupling emerges from the Dirac equation rather than being inserted [D18-B51].

### 6.1.4 Why it failed

The framework's failures were equally instructive, and each failure pointed directly at the correct replacement theory (Level A; src: [D18-B51], [D18-B50], [D18-B55]):

- **No helium atom.** The two-electron problem had no classical-orbit quantization that reproduced even the ground-state energy. Bohr himself resorted to ad hoc perturbative arguments; the variational result of §6.4.6 shows why no orbit-based picture could work: the electrons are not on orbits at all.
- **Spin was missing.** The Stern–Gerlach experiment (1922) showed space quantization inconsistent with orbital angular momentum alone, and the anomalous Zeeman effect could not be accommodated. Electron spin appeared only in 1925 [D18-B15].
- **The fine-structure factor of two.** Sommerfeld's relativistic correction overestimated the spin–orbit contribution by a factor of two until Thomas showed that the electron's spin precesses relativistically in the atomic frame, halving the naive result (Level A; src: [D18-B16], [D18-B32]).
- **No intensities, no selection rules from first principles.** Which transitions were strong and which forbidden was inserted by fiat; only after wave mechanics did selection rules emerge as consequences of matrix elements and parity.
- **No statistics.** The exclusion principle (1925) had no dynamical origin in the old theory [D18-B14].

### 6.1.5 Assessment

The old quantum theory is best understood as a *scaffold*: a set of correct quantization rules attached to an incorrect classical substrate. Its equations of motion were classical; its boundary conditions were quantum. Wave mechanics (1925–26) kept the quantization and discarded the orbits. The framework remains pedagogically indispensable — it is how the Rydberg formula is most often first derived — but no working atomic physicist uses it as a computational tool. (Level A for the history; the verdict is a historiographical judgment, Level A; src: [D18-B50], [D18-B51].)

## 6.2 The nonrelativistic Schrödinger framework for hydrogenic atoms

### 6.2.1 The one-electron Coulomb problem

The replacement framework is the time-independent Schrödinger equation for a particle of mass μ (the reduced mass of electron–nucleus system, Part 3 §3.1.4) in the Coulomb potential of a nucleus of charge +Ze:

[−ħ²/(2μ) ∇² − Ze²/(4πε₀ r)] ψ(r,θ,φ) = E ψ(r,θ,φ).

Because the potential is central, the equation separates in spherical coordinates (Part 4 §4.3.1): the angular part gives spherical harmonics Y_l^m(θ,φ) with eigenvalues ħ²l(l+1) and ħm; the radial equation becomes the Whittaker equation, whose regular solutions truncate to Laguerre polynomials only when

E_n = −μ c² (Zα)² / (2n²) = −hc R_M Z²/n²,   n = 1, 2, 3, …,

with the accidental degeneracy that for each n there are n² states (l = 0…n−1, |m| ≤ l). This framework is *exact* for any one-electron Coulomb system: hydrogen, He⁺, Li²⁺, and the entire iso-electronic sequence (Level A; src: [D18-B29], [D18-B32], [D18-B33]).

The n² degeneracy deserves comment, because it is *not* generic. For a generic central potential V(r) the l-degeneracy survives (spherical symmetry) but the n-degeneracy does not: different l states with the same n have different energies whenever V deviates from pure Coulomb form. The Coulomb potential is special — its classical orbits close (Bertrand's theorem) and its quantum problem has a hidden SO(4) symmetry — which is precisely why hydrogen is the only atom solvable in closed form and why every other atom requires the machinery of §6.4 (Level B; src: [D18-B33], [D18-B29]). The practical consequence: in hydrogen, states of different l but the same n are degenerate and any small perturbation mixes them strongly (the origin of the linear Stark effect of §6.5.2); in every other atom, l is already split by the non-Coulomb core and only a residual quantum defect remains.

### 6.2.2 What "hydrogenic" buys

The hydrogenic framework supplies three things no other starting point does simultaneously:

1. **Closed-form wavefunctions.** ψ_{nlm} = R_{nl}(r) Y_l^m(θ,φ) with R_{nl} built from associated Laguerre polynomials (Part 4 §4.3.1). Every matrix element of a one-body operator between hydrogenic states is analytically computable — the raw material of all atomic structure calculations.
2. **A complete orthonormal basis.** The hydrogenic functions form a discrete basis below threshold and, together with Coulomb continuum functions, a complete set — the standard starting basis for configuration-interaction calculations of many-electron atoms (Level A; src: [D18-B38], [D18-B39]).
3. **Exact scaling laws.** Hydrogenic energies scale as Z², lengths as 1/Z, velocities as Zαc (Part 4 §4.4.1). These scaling relations let one estimate, e.g., the size of a muonic hydrogen atom (replace m_e by m_μ ≈ 206.8 m_e: radius shrinks by ~207, binding energy grows by ~(207)² ≈ 4.3×10⁴ — the basis of the muonic-hydrogen Lamb-shift and proton-radius programs, Level A; src: [D18-B33], and cross-ref D23).

### 6.2.3 The framework's boundaries

The Schrödinger–Coulomb framework is nonrelativistic, spin-free (spin enters only as a spectator quantum number), and single-particle. Each boundary generates a correction hierarchy: relativity → Dirac (§6.3); spin → spin–orbit and spin–spin terms (Parts 5 §5.5, 6.6); more than one electron → the many-electron frameworks of §6.4. For one-electron ions the framework remains essentially exact: for He⁺ the neglected effects are reduced-mass recoil (included exactly), finite nuclear size (negligible for light nuclei), and QED corrections (§6.6) — the residual uncertainty in He⁺ transition frequencies is at the parts-per-billion level or better (Level A/B; src: [D18-B33], [D18-B47]).

Two further features of the hydrogenic framework deserve note. First, the spectrum is *scale-free*: the same Rydberg formula governs optical transitions (eV scale), radio transitions (hyperfine, 10⁻⁵ eV), and — via the reduced-mass scaling — the spectra of muonic and pionic atoms, which are hydrogenic systems with a heavier orbiting particle (cross-ref D23; Level B). Second, the Coulomb problem has an exact *negative-energy* continuum as well as the positive-energy scattering continuum; the Dirac theory later revealed the negative branch as the Dirac sea, a historical detail that mattered enormously for the development of quantum field theory (Level B; src: [D18-B33]).

### 6.2.4 Perturbations of the Coulomb potential: quantum defects

When the potential is Coulomb *at large r* but deviates at small r — as for an alkali atom whose valence electron penetrates a closed-shell core — the framework survives through perturbation theory. The non-Coulomb core modifies the short-range phase of the radial wavefunction, and the effect on bound states is parameterized by the quantum defect δ_l (or μ_l = −δ_l/π), giving E = −hcR_M/(n − δ_l/π)² (Level A; src: [D18-B34], [D18-B41], [D18-B47]). Quantum defect theory — the systematic connection between bound-state energies and low-energy scattering phase shifts — is developed fully in Part 10; here it suffices to note that it is the bridge between §6.2 (bound Coulomb states) and §6.5/Part 7 (scattering). (Level B; src: [D18-B34].)

The physical content of the quantum defect is that the valence electron spends most of its time outside the core, where it sees an effective charge of +1 (the nucleus minus the closed-shell electrons), so its energy is hydrogenic to leading order; the defect δ_l encodes the small penetration into the core, which depends on l because s and p electrons penetrate more than d and f. This is why alkali spectra look like hydrogen spectra with shifted series limits — the sodium D-lines, for example, fit the same Rydberg formula with an effective quantum number n* = n − δ_l that differs for s and p states (Level B; src: [D18-B34], [D18-B47]).

## 6.3 The Dirac theory of hydrogen

### 6.3.1 From Schrödinger to Dirac

Dirac's 1928 equation [D18-B20] replaced the Schrödinger operator with a first-order relativistic Hamiltonian linear in momentum, built from 4×4 gamma matrices acting on a four-component spinor that packages particle and antiparticle degrees of freedom. The equation is unusual among wave equations in being *simultaneously* first-order in space and time and Lorentz-covariant; its four components encode the two spin states of the electron and the two of the positron. For the Coulomb potential the equation is exactly solvable, and its bound-state spectrum depends only on n and the total angular momentum j = l ± ½ — *not* on l separately (Level A; src: [D18-B20], [D18-B33]).

The exact energy is

E_{n,j} = mc² [1 + (Zα)²/(n − |κ| + √(κ² − (Zα)²))²]^{−1/2},   κ = ∓(j + ½),

which for Zα ≪ 1 expands to the working form (Level A; src: [D18-B29], [D18-B32]):

E_{n,j} ≈ mc² − (mc²/2)(Zα)²/n² · [1 + (Zα)²/n (1/(j + ½) − 3/(4n)) + O((Zα)⁴)].

### 6.3.2 Fine structure resolved

Three consequences deserve emphasis:

1. **The Sommerfeld puzzle is resolved.** Sommerfeld's old-theory fine structure depended on both n and l (through eccentricity); Dirac's depends on n and j only — so states of the same j but different l (e.g., 2S_{1/2} and 2P_{1/2}) are degenerate. For hydrogen, n = 2: the 2P_{3/2} level lies above 2P_{1/2} by the Dirac splitting

ΔE_FS(2P) ≈ (α⁴mc²/64)   (in the n = 2 case; general expression from the formula above)

≈ 4.5×10⁻⁵ eV ≈ 10.9 GHz for Z = 1 (Level A; src: [D18-B20], [D18-B33]; the value follows directly from the expansion above with CODATA constants [D18-B46]). The corresponding splitting for the Balmer-α line is what gives the Hα line its characteristic doublet structure, resolved since the earliest high-resolution spectroscopy.

2. **The 2S_{1/2}–2P_{1/2} degeneracy is exact in Dirac theory.** Both have n = 2, j = ½. Their observed separation — the Lamb shift of 1057.8 MHz measured by Lamb and Retherford in 1947 [D18-B21] — is therefore *purely* a QED effect, not a Dirac effect. This is why the Lamb shift became the decisive experimental fact forcing quantum electrodynamics beyond the Dirac equation (Level A; src: [D18-B21], [D18-B50]).

3. **The electron g-factor.** The Dirac equation predicts the electron magnetic moment g = 2 exactly (in units of eħ/2m_e). Kusch's 1947–48 measurements found g = 2.0023193…, the anomalous magnetic moment — the first experimental hint of the Schwinger α/(2π) correction (Level A; src: [D18-B22], [D18-B33]).

### 6.3.3 The structure of the Dirac spectrum

The Dirac quantum number κ packages the two good quantum numbers j and the parity-related quantum number into a single integer: κ = −(j + ½) for l = j + ½ states and κ = +(j + ½) for l = j − ½ states. Each bound level is therefore a *doublet* (2j + 1 magnetic substates, two possible l values for j > ½). The formula's most striking feature — the degeneracy of states with the same n and j but different l — is not an accident: it reflects an extra symmetry of the Coulomb–Dirac problem, the relativistic analogue of the Schrödinger problem's accidental SO(4) degeneracy (Level B; src: [D18-B33]). In a non-Coulomb central potential (any real multi-electron atom) this degeneracy is lifted: 2S_{1/2} and 2P_{1/2} no longer coincide, which is why the Lamb shift is only cleanly defined for hydrogen.

### 6.3.4 Where Dirac theory ends

The point-nucleus Dirac equation has an internal limit: for a point Coulomb source the 1s wavefunction collapses and the binding energy diverges when Zα → 1, i.e., Z → 137. Real nuclei have finite size, which regularizes the divergence; for heavy ions (Z ≳ 100) finite-nuclear-size corrections to binding energies reach the percent level and must be included (Level B; src: [D18-B33]). Dirac theory is also single-particle: it says nothing about electron–electron interaction, which is why §6.4 exists.

## 6.4 Many-electron atoms

No atom heavier than hydrogen admits an exact solution. The many-electron frameworks are organized by *which interactions are treated exactly and which are approximated*.

### 6.4.1 The independent-particle model and configuration assignment

The zeroth approximation treats each electron as moving independently in the nuclear field plus an average field of the others. Within it, the Pauli exclusion principle — each spin-orbital occupied by at most one electron — determines the ground-state configuration: fill orbitals in order of increasing energy, subject to Hund's rules for open shells (Level A; src: [D18-B14], [D18-B29], [D18-B32]).

This model explains the periodic table's shell structure, the existence of terms ^{2S+1}L_J (Part 3 §3.2), and — crucially — *why* atomic spectra have the complexity they do: each configuration supports multiple LS terms, each term multiple J levels, each level hyperfine components (Part 3). It does not, by itself, predict energies: the orbital energies and term splittings require the machinery below.

The filling order itself is an empirical regularity with a partial theoretical basis. The Madelung (n + l) rule reproduces the observed configuration sequence for the ground states of neutral atoms with few exceptions, but it is not a theorem — relativistic effects in heavy atoms (the lanthanide/actinide contraction, the 6d/5f competition) produce well-known violations that are themselves diagnostic of the underlying physics (Level B; src: [D18-B29], [D18-B32]). The independent-particle model is thus best viewed as an organizing principle for classification, not a dynamical theory: it tells us *which* states exist and *approximately* in what order, while §6.4.2–6.4.5 supply the energies.

### 6.4.2 The central-field approximation and screening

Replacing the true electron–electron repulsion 1/r_ij by its spherical average reduces the N-electron problem to N coupled one-electron problems in a *central* potential V(r) = −Ze²/(4πε₀r) + V_screen(r), where V_screen accounts for the closed shells. This is the central-field approximation (Level B; src: [D18-B32], [D18-B38]).

Its consequences:

- **Screening.** Inner electrons partially cancel the nuclear charge, so valence electrons see an effective charge Z_eff < Z. This is why alkali atoms behave as hydrogen-like valence electrons orbiting a compact ionic core — and why their quantum defects δ_l are small but nonzero (Part 4 §4.4.2; Level B; src: [D18-B34]).
- **Term structure.** Within a configuration, different LS terms differ only through the non-spherical (anisotropic) part of the electron repulsion. The spherical average shifts all terms of a configuration together; the residual splits them — the origin of LS-term intervals and Hund's rules (Level B; src: [D18-B38], [D18-B63]).
- **jj coupling in heavy atoms.** As Z grows, the spin–orbit interaction (∝ Z⁴α²) eventually exceeds the electrostatic term-splitting (∝ Z²α² in scaled form), so jj coupling becomes the better basis (§6.4.5; Level B; src: [D18-B38], [D18-B39]).

### 6.4.3 Hartree self-consistent field; Hartree–Fock; Slater determinants

**Hartree's method (1928)** [D18-B18] made the central-field approximation self-consistent: each electron moves in the field of the nucleus plus the *actual* charge density of all other electrons, ρ(r) = Σ_j |ψ_j(r)|². The orbitals and the density must be solved simultaneously — the Hartree self-consistent-field (SCF) equations. Iterating from a guess converges to a stationary point that minimizes the energy within the space of *product* wavefunctions ψ(1,…,N) = Π_i φ_i(i).

**Fock's correction (1930)** [D18-B19] restored the Pauli principle properly. Product wavefunctions are not antisymmetric; the correct N-electron wavefunction is a Slater determinant

Ψ(1,…,N) = (1/√N!) det[φ_i(j)],

whose expansion generates *exchange* terms: each electron's field includes an exchange potential arising from antisymmetry, lowering the energy relative to Hartree's. The Hartree–Fock equations are the SCF equations with this exchange included (Level A; src: [D18-B19], [D18-B38], [D18-B63]).

**Slater–Condon rules** give the matrix elements of the Hamiltonian between Slater determinants: nonzero only for determinants differing by at most two spin-orbitals; the two-electron integrals reduce to Coulomb (direct) F^k and exchange G^k integrals (Level A; src: [D18-B63], [D18-B38]). These rules are the computational engine of atomic term-energy calculations.

Two practical points about Hartree–Fock deserve emphasis. First, the method is *size-consistent* in the sense that the energy of a collection of widely separated atoms equals the sum of their individual HF energies — a property that truncated CI lacks and that makes HF the mandatory starting point for thermochemistry and for the MBPT/CC hierarchy (Level B; src: [D18-B39]). Second, HF orbitals are *not* the physical orbitals of any observable: they are auxiliary functions whose only rigorous meaning is through the determinant. This is why "the 3d electron in copper" is a useful picture but not an operator — a distinction that matters whenever spectroscopy is interpreted in terms of orbital energies rather than term energies (Level B; src: [D18-B38]).

### 6.4.4 Thomas–Fermi model: the statistical atom

An instructive limiting case, due to Thomas (1927) and Fermi (1927) [D18-B61], treats the atomic electrons as a degenerate Fermi gas in the self-consistent nuclear-plus-electron potential. The model yields a universal screening function φ(x) depending on the scaled radius x = r/(0.885 a₀ Z^{−1/3}) — the famous Z^{−1/3} atomic radius scaling — and a total binding energy scaling as E_TF ≈ −0.77 Z^{7/3} Hartree (Level B; src: [D18-B61], [D18-B32]).

The Thomas–Fermi atom is quantitatively poor for light atoms (it predicts no shell structure and fails badly for H, He, Li) but becomes qualitatively reasonable for heavy atoms, and its descendants — density-functional theory — are among the most successful practical tools in all of physics (cross-ref D27, D42; Level B). The model's chief lesson is that *statistical* treatments capture the gross energetics while missing the shell oscillations that spectroscopy measures.

A useful check on the TF scaling is the total binding energy. The TF energy E_TF ≈ −0.77 Z^{7/3} Hartree predicts, for example, that the binding energy per electron grows as Z^{4/3} — faster than the Z² of hydrogenic scaling but slower than the Z^{7/3} of the total, reflecting the increasing importance of electron–electron repulsion as the atom grows. For uranium (Z = 92) this gives a total binding of order −0.77 × 92^{7/3} ≈ −0.77 × 3.8×10⁴ ≈ −3×10⁴ Hartree ≈ −8×10⁵ eV ≈ −0.8 MeV — the correct order of magnitude for the *total* atomic binding energy, dominated by the deeply bound inner shells (Level C; src: [D18-B61], [D18-B32]).

### 6.4.5 LS, jj, and intermediate coupling; term energies

The electrostatic electron repulsion splits a configuration into LS terms; spin–orbit coupling then splits each term into J levels. Three coupling regimes cover all atoms (Level A; src: [D18-B38], [D18-B29]):

- **LS (Russell–Saunders) coupling** — light atoms (Z ≲ 40 for most spectra): electrostatic ≫ spin–orbit. L and S are good quantum numbers; J = |L−S|…L+S.
- **jj coupling** — heavy atoms (Z ≳ 80): each electron's j_i = l_i ± ½ is good; the total J is built by coupling j_i's. Configuration 6p² of Pb-like atoms is the textbook example.
- **Intermediate coupling** — the generic case: neither L,S nor individual j_i are exact; the physical states are mixtures. Mathematically, jj-coupled basis states form a complete set, so *any* intermediate-coupling state is exactly representable as a superposition; the Hamiltonian matrix in that basis is diagonalized numerically (Level A; src: [D18-B39], [D18-B43]).

The transition between regimes is not sharp and is itself Z-dependent: for a given atom some configurations are LS-like (the outer, weakly bound electrons) while others are jj-like (the inner, relativistically contracted ones). This is why real heavy-atom spectra are always computed in intermediate coupling, with LS and jj serving as limiting interpretations (Level B; src: [D18-B38]).

**Hund's rules** — maximum S, then maximum L, then minimum J for less-than-half-filled shells (maximum J for more-than-half) — are empirical rules that follow from the Pauli principle and the sign structure of the Coulomb/exchange integrals (Level B; src: [D18-B38]). For the carbon ground configuration 1s²2s²2p², the allowed terms are ³P, ¹D, ¹S; Hund's rules put ³P lowest, and since the shell is less than half full, J = 0 (³P_0) is the absolute ground level — matching the observed C I ground term (Level A; src: [D18-B47]).

A further subtlety is *seniority*: for more-than-half-filled shells the hole formalism makes the rules symmetric, and for configurations like d³ or fⁿ the number of LS terms grows combinatorially. This is why heavy-element term structure is computed, not enumerated — the Slater–Condon machinery of §6.4.3 is run numerically, and only the resulting eigenvalues are compared with experiment (Level B; src: [D18-B38]).

**Term energies** in LS coupling are computed from the Slater–Condon F^k and G^k integrals. In Cowan's normalization, for the p² configuration one finds E(³P) = F⁰ − F²/25, E(¹D) = F⁰ + F²/25, E(¹S) = F⁰ + 2F²/5 (with F² > 0), giving the correct ordering ³P < ¹D < ¹S and the Landé interval-rule spacing within ³P (Level B; src: [D18-B38]). *Caveat:* Slater's original F_k and Cowan's F^k differ by denominator factors, so coefficients quoted from different texts are not directly comparable — a persistent source of confusion (Level B; src: [D18-B38], [D18-B63]).

### 6.4.6 Worked example: the helium ground state by the variational method

The helium atom is the simplest system beyond hydrogen and the standard proving ground for every correlation method. We compute its ground-state energy with the simplest sensible trial wavefunction.

**Setup.** Hamiltonian (a.u., ħ = m_e = e = 4πε₀ = 1):

H = −½∇₁² −½∇₂² − Z/r₁ − Z/r₂ + 1/r₁₂,   Z = 2.

**Trial function.** A symmetric product of 1s orbitals with variational exponent ζ:

ψ(r₁,r₂) = (ζ³/π) exp[−ζ(r₁ + r₂)],   normalized to 1.

**Expectation value.** The standard integrals (evaluated in Bethe & Salpeter [D18-B33] and every graduate text) give, per electron, ⟨T⟩ = ζ²/2 and ⟨V_en⟩ = −Zζ, while the interelectronic repulsion for this trial function is ⟨1/r₁₂⟩ = 5ζ/8. Hence

E(ζ) = 2(ζ²/2 − Zζ) + 5ζ/8 = ζ² − (2Z − 5/8)ζ.

**Minimization.** dE/dζ = 2ζ − (2Z − 5/8) = 0 → ζ* = Z − 5/16 = 2 − 0.3125 = 1.6875 (in units of a₀⁻¹). Then

E_min = −(Z − 5/16)² = −(1.6875)² = −2.8477 a.u.

**Unit check.** 1 Hartree = 27.211386 eV (CODATA 2022 [D18-B46]), so E_min = −2.8477 × 27.2114 eV = −77.48 eV. The variational principle guarantees E_min ≥ E_exact.

**Comparison.**

| Method | E (a.u.) | E (eV) | Shortfall vs exact |
|---|---|---|---|
| Hydrogenic Z=2, no e–e | −4.0000 | −108.85 | — |
| First-order perturbation | −3.3750 | −91.85 | — |
| **Variational (this example)** | **−2.8477** | **−77.48** | **1.52 eV (1.9%)** |
| Hartree–Fock limit | −2.8617 | −77.87 | 1.15 eV |
| Exact nonrelativistic | −2.9037 | −79.01 | 0 |

(Level A for the benchmark values; src: [D18-B33], [D18-B38]. The HF and exact numbers are the standard Hylleraas-era results for He I 1s².)

**Interpretation.** The variational wavefunction captures screening — the optimal ζ = 1.6875 is far below Z = 2 because each electron partially shields the other — but it treats both electrons as distinguishable orbitals and omits *electron correlation*: the true wavefunction has a cusp structure in r₁₂ that no product of orbitals can represent. The gap between HF (−2.8617) and exact (−2.9037), 0.042 a.u. ≈ 1.15 eV, is the *correlation energy* — the single most important quantitative fact about many-electron atoms, and the reason configuration interaction, coupled cluster, and quantum Monte Carlo exist (Level A; src: [D18-B39], [D18-B38]).

### 6.4.7 The beyond-Hartree–Fock hierarchy (preview)

The modern computational ladder is: HF (mean field + exchange) → CI/MCHF (explicit correlation within a basis) → MBPT (correlation as perturbation series in 1/Z or in residual interaction) → coupled-cluster (exponential ansatz, size-consistent) → explicitly correlated methods (r₁₂-dependent basis functions) → full CI/QED limit. Detailed coverage belongs to PHYS-D42; the atomic-physics content is that *every precision number in modern spectroscopy* — e.g., the He 1s² Lamb shift of order 1.8 GHz or the fine-structure intervals of light atoms to kHz — requires climbing at least to the MBPT/CC level (Level B; src: [D18-B39], [D18-B33]).

The distinction between CI and coupled-cluster is worth stating because it is the difference between a *method* and a *philosophy*. CI expands the wavefunction in determinants and diagonalizes the Hamiltonian in a truncated space — systematic but not size-consistent at finite truncation. Coupled-cluster writes the wavefunction as e^T|HF⟩, where T generates excitations; the exponential form restores size-consistency order by order and is the method of choice for high-precision atomic energies (Level B; src: [D18-B39]). MBPT, in the Brueckner–Goldstone formulation, computes correlation corrections as Goldstone diagrams order by order in the residual interaction — the tool that connects the simple helium example of §6.4.6 to the precision frontier (Level B; src: [D18-B39], [D18-B33]).

## 6.5 Atoms in external fields

External fields probe atomic structure directly and define entire subfields of spectroscopy.

### 6.5.1 Static magnetic field: the Zeeman effect and its regimes

The interaction H_Z = μ_B(**L** + g_s**S**)·**B** (with g_s ≈ 2) splits magnetic sublevels. Three regimes organize the phenomenology (Level A; src: [D18-B29], [D18-B37]):

- **Weak field** (Zeeman splitting ≪ fine structure): J and F remain good; splitting ΔE = g_J μ_B M_J B with the Landé g-factor g_J = 1 + [J(J+1) + S(S+1) − L(L+1)]/[2J(J+1)] — the anomalous Zeeman effect.
- **Intermediate field:** fine and Zeeman splittings comparable; neither J nor L,S are good; numerical diagonalization required.
- **Strong field (Paschen–Back):** Zeeman ≫ fine structure; L, S, M_L, M_S decouple; ΔE → μ_B B(M_L + 2M_S).

The hydrogen ground state has g_J = 2 and the famous 21-cm hyperfine line; alkali D-lines are the canonical anomalous-Zeeman demonstrations. The Zeeman effect is also the operating principle of every magnetic trap, atomic magnetometer, and the spin-polarized targets used in scattering experiments — one Hamiltonian, a century of applications (Level A; src: [D18-B29], [D18-B41]).

### 6.5.2 Static electric field: the Stark effect

The Stark Hamiltonian H_S = e**F**·**r** has no first-order effect for nondegenerate levels of definite parity — the linear Stark shift vanishes and the leading term is quadratic, ΔE = −½α_d F² (polarizability α_d; Level A; src: [D18-B29], [D18-B35]). Two exceptions matter:

- **Hydrogen and hydrogenic atoms:** the l-degeneracy makes opposite-parity states (e.g., 2S and 2P) degenerate, so a linear Stark effect appears — the basis of early quantum-defect and Stark-spectroscopy work.
- **Rydberg states:** polarizability scales as ~n⁷, so laboratory fields produce enormous shifts, quadratic-to-linear crossover, and the Stark-map/avoided-crossing structure that underlies Rydberg quantum information (cross-ref D44; Level B; src: [D18-B34]).

Field ionization — the classical-over-barrier or tunneling escape of an electron over the Stark-suppressed Coulomb barrier — sets the practical limit of static-field manipulation; the Keldysh parameter γ = ω√(2mI_p)/(eF) distinguishes multiphoton (γ ≫ 1) from tunneling (γ ≪ 1) ionization (Level B; src: [D18-B32], cross-ref D15).

The Stark effect also illustrates a general principle of atomic physics: *degeneracy determines perturbation order*. In hydrogen the accidental l-degeneracy promotes the nominally second-order Stark effect to first order; in non-hydrogenic atoms the same field is purely quadratic. This is why the "same" external perturbation can be treated completely differently depending on the unperturbed spectrum — a lesson that recurs throughout the treatise (Level B; src: [D18-B35]).

### 6.5.3 Oscillating fields: AC Stark shift and dressed states

A near-resonant oscillating field dresses the atomic states; in the rotating-wave approximation the light shift is Ω²/(4Δ) for detuning Δ and Rabi frequency Ω (Level A; src: [D18-B29], [D18-B41]). Dressed-state pictures unify laser cooling, optical clocks (light shifts are a leading systematic), and strong-field physics. The framework is perturbative in Ω/Δ; when Ω becomes comparable to level spacings the dressed-state basis must be diagonalized exactly (Level B).

### 6.5.4 Field-dressed structure: avoided crossings and level repulsion

When two field-dressed states of the same symmetry approach in energy as a field parameter varies, they do not cross: the coupling between them produces an avoided crossing whose minimum gap is twice the coupling matrix element. This is the atomic analogue of the no-crossing rule of molecular physics and the mechanism behind Landau–Zener transitions, which govern everything from Rydberg-state preparation to adiabatic rapid passage in NMR (Level A; src: [D18-B34], [D18-B24]). In Rydberg atoms the Stark maps — energy versus field for high-n manifolds — show dense lattices of such crossings, and their controlled navigation is a mature experimental technique (cross-ref D44; Level B).

## 6.6 Relativistic and QED corrections to atomic levels

The Dirac equation of §6.3 captures relativistic kinematics and the leading spin–orbit physics, but precision atomic physics requires corrections it does not contain (Level B; src: [D18-B33], [D18-B39]):

1. **Lamb shift** — vacuum polarization and electron self-energy (bound-state QED). Scales approximately as α(Zα)⁴mc²/n³ times a logarithmic factor; 1057.8 MHz for H 2S−2P_{1/2} [D18-B21], ~8.2 GHz for the 1S level. This is the flagship QED-in-atom observable.
2. **Hyperfine structure** — nuclear magnetic moment (Fermi contact, dipole, quadrupole terms of Part 5 §5.5) and nuclear recoil. For H 1s, 1420.405751768 MHz — the most precisely measured frequency in physics after optical clocks (Level A; src: [D18-B24], [D18-B46]).
3. **Finite nuclear size and polarizability** — modifies s-state wavefunctions at the origin; crucial for the proton-radius puzzle (§12; Level D).
4. **Retardation and two-photon exchange** — the Bethe–Salpeter treatment of electron–electron and electron–nucleus interactions beyond instantaneous Coulomb (Level B; src: [D18-B33]).
5. **Nuclear recoil and polarizability** — beyond the reduced-mass correction already included; matters at the 10⁻⁹–10⁻¹² fractional level for the lightest nuclei (Level B; src: [D18-B33]).

For precision spectroscopy the hierarchy is usually written as a sequence of effective Hamiltonians: Dirac–Coulomb → +Breit → +self-energy/vacuum-polarization → +recoil → +nuclear structure. Each term has a definite order in α and Zα, which is what makes the expansion convergent and controllable rather than a fit (Level B; src: [D18-B39]).

The full machinery is bound-state QED and relativistic many-body theory — formally the domain of PHYS-D21, with computational methods in PHYS-D42. For atomic physics the operative point is hierarchical: each correction is smaller than the last by powers of α or Zα, so the ladder Dirac → MBPT/CC → QED converges rapidly for light atoms and slowly (but still converges) for heavy ones.

The Lamb shift itself deserves a word on its structure, because it is the cleanest example in physics of a *calculated* QED effect. The dominant contribution is the electron self-energy — the emission and reabsorption of virtual photons that the bound electron can do but a free electron cannot, because the bound state restricts the available intermediate states. Bethe's 1947 nonrelativistic calculation gave the 2S level a shift proportional to (α/π)(Zα)⁴mc² times the Bethe logarithm ln(K(2S)/Ry), where K is a mean excitation energy; modern evaluations include the Uehling vacuum-polarization potential, the Wichmann–Kroll term, and two-loop corrections, and the theoretical uncertainty for hydrogen is now at the hertz level for optical transitions (Level A/B; src: [D18-B33], [D18-B21]). This is the calculation that turned the Lamb shift from a mystery into the most precisely tested prediction in quantum electrodynamics.

## 6.7 The model hierarchy and approximation limits

Figure 6.1 summarizes the frameworks of this part as a ladder of increasing fidelity and cost:

> **Figure 6.1 (description).** A vertical ladder diagram titled "Model hierarchy for atomic structure." Bottom rung: Bohr–Sommerfeld orbits (qualitative, hydrogen only). Next: Schrödinger–Coulomb (exact for one electron, analytic). Next: Dirac hydrogen (adds fine structure, g=2). Next: central-field + quantum defects (alkali/Rydberg). Next: Hartree–Fock (mean field + exchange; misses correlation). Next: CI / MBPT / coupled-cluster (correlation recovered). Top: bound-state QED + finite nucleus (precision frontier). Side annotations give typical accuracy: spectroscopic term energies — 10⁻¹ eV (hydrogenic), 10⁻³ eV (HF for light atoms), 10⁻⁶–10⁻⁹ eV (MBPT/CC + QED for benchmark transitions). Arrows on the right mark which rung each later part uses: Part 7 phenomena → central-field/QDT level; Part 8 precision experiments → MBPT/CC/QED level; Part 10 exotic atoms → Dirac+QED level.

The practical rules for choosing a framework (Level B; src: [D18-B38], [D18-B39]):

- **Hydrogenic or hydrogen-like ions** → Schrödinger–Coulomb is essentially exact; add Dirac for fine structure, QED for precision.
- **Alkali and alkaline-earth Rydberg states** → quantum defect theory on a Coulomb basis.
- **Low-to-moderate Z, moderate precision** → Hartree–Fock with semi-empirical parameters, or MBPT.
- **High precision (kHz-level optical transitions, fundamental-constant tests)** → coupled-cluster or CI+MBPT with full relativistic + QED corrections.
- **Very heavy atoms (Z ≳ 70)** → jj-coupled Dirac–Fock plus MBPT; nonrelativistic LS methods fail qualitatively.

The boundary cases are instructive. For medium-Z atoms (say Sr, Z = 38) the fine structure is large enough that LS coupling is only approximate and intermediate-coupling fits are standard; for the lanthanides the open 4f shell makes the problem strongly correlated and single-reference methods struggle — a known frontier (§12). For highly charged ions the effective Z is large and the system becomes *more* hydrogenic, not less: stripping electrons reduces electron–electron correlation, so HCI spectra approach the Dirac–Coulomb limit and become the cleanest tests of bound-state QED in strong fields (Level B; src: [D18-B33], [D18-B39]).

No rung is "the" atomic theory; the discipline is the *systematic control of approximations* — knowing which interaction has been treated exactly, which perturbatively, and which neglected, and at what price in accuracy. That control is what separates atomic physics from numerology, and it is why the same electron that Bohr put in a circle in 1913 can now be computed to twelve significant figures in a coupled-cluster-QED calculation.

There is one more entry on the ladder that is easy to overlook: the *experimental* model. Every framework above is tested not against "the atom" but against measured transition frequencies, ionization energies, and scattering cross sections — the data archive of Part 13 and the NIST ASD [D18-B47]. A framework's domain of validity is ultimately an empirical statement: HF is "good to ~1% of correlation energy" not because of a theorem but because that is what the comparison with experiment shows for light atoms. This is why atomic physics remains, at its core, an experimental science: the hierarchy is a map, but the territory is measured.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        18 — Atomic Physics
CURRENT DOCUMENT ID:   PHYS-D18
CURRENT PART:          6 (complete)
CURRENT CHAPTER:       Part 6 §§6.1–6.7 complete
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 §2.A.1–2.A.4, §2.B.1–2.B.10;
                       Part 3 §3.1–3.6; Part 4 §4.1–4.7;
                       Part 5 §5.1–5.12; Part 6 §6.1, §6.2.1–6.2.4, §6.3.1–6.3.3,
                       §6.4.1–6.4.7, §6.5.1–6.5.3, §6.6, §6.7
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 7–15 (see TOC_AND_ALLOCATION); Part 7 Phenomena/
                       Mechanisms is next
APPROXIMATE WORD COUNT: 7,004 this installment (wc -w); cumulative 34,967 of
                       75,000 target (~46.6%)
SOURCES CONSULTED:     [D18-B12] Bohr 1913; [D18-B13] Sommerfeld 1916;
                       [D18-B14] Pauli 1925; [D18-B15] Uhlenbeck–Goudsmit 1925;
                       [D18-B16] Thomas 1927; [D18-B18] Hartree 1928;
                       [D18-B19] Fock 1930; [D18-B20] Dirac 1928;
                       [D18-B21] Lamb–Retherford 1947; [D18-B22] Kusch 1948;
                       [D18-B24] Bloch/Purcell 1946; [D18-B29] Foot 2005;
                       [D18-B32] Bransden & Joachain 2003; [D18-B33] Bethe &
                       Salpeter 1957; [D18-B34] Gallagher 1994; [D18-B35] Woodgate
                       1980; [D18-B37] Corney 1977; [D18-B38] Cowan 1981;
                       [D18-B39] Lindgren & Morrison 1986; [D18-B41] Metcalf &
                       van der Straten 1999; [D18-B43] Varshalovich et al. 1988;
                       [D18-B46] CODATA 2022; [D18-B47] NIST ASD; [D18-B50]
                       Kragh 2012; [D18-B51] Jammer 1966; [D18-B55] Bohr Nobel
                       lecture 1936; [D18-B60] Langer 1937; [D18-B61] Thomas–
                       Fermi 1927; [D18-B62] Pickering–Fowler 1896–97;
                       [D18-B63] Slater 1960
EQUATIONS DOCUMENTED:  Wilson–Sommerfeld ∮p dq = nh; hydrogenic spectrum
                       E_n = −hcR_MZ²/n²; hydrogenic scaling Z², 1/Z, Zαc;
                       quantum defect E = −hcR_M/(n−δ_l/π)²; Dirac exact E_{n,j}
                       formula and Zα≪1 expansion; Dirac 2P fine splitting
                       ≈10.9 GHz; g_J Landé formula; Thomas–Fermi Z^{−1/3}
                       radius / Z^{7/3} energy scaling; Slater determinant and
                       Slater–Condon rules; Hund's rules; p² term energies in
                       Cowan normalization; helium variational E(ζ) = ζ² −
                       (2Z−5/8)ζ, ζ* = Z−5/16, E_min = −2.8477 a.u. = −77.48 eV;
                       HF −2.8617 a.u.; exact −2.9037 a.u.; correlation energy
                       0.042 a.u. ≈ 1.15 eV; Zeeman regimes and g_J formula;
                       quadratic Stark ΔE = −½α_dF²; AC Stark Ω²/4Δ; Keldysh
                       parameter; Lamb shift scaling α(Zα)⁴mc²/n³
NEW WORKED EXAMPLE:   Helium ground-state variational calculation with real
                       numbers and unit checks (Hartree → eV conversion via
                       CODATA 2022 Hartree)
NEW FIGURE:           Figure 6.1 — model hierarchy ladder (description only)
FLAGS/UNCERTAINTIES:  Slater F_k vs Cowan F^k normalization caveat flagged
                       inline (§6.4.5); Thomas–Fermi energy prefactor quoted
                       as ≈0.77 Z^{7/3} Hartree (Level B — standard quoted
                       value, recommend re-verification in Part 15); Dirac 2P
                       splitting value derived from expansion rather than
                       quoted from a primary table (Level A via formula);
                       bibliography B56–B63 now available — B56/B57 not needed
                       this installment, B58–B63 partially used
NEXT INSTALLMENT:     PHYS-D18-Inst-06.md — Part 7 Physical Phenomena &
                       Mechanisms (§§7.1 Atomic spectra; §7.2 Fine & hyperfine;
                       §7.3 Rydberg atoms; §7.4 Collisions; §7.5 Plasma–atom;
                       §7.6 Field-dressed atoms). Open threads to carry:
                       Ramsey–Townsend minimum and Levinson's theorem now
                       citable via [D18-B58], [D18-B59]; Fano profiles §7.1.3;
                       isotope-shift phenomenology §7.2.3; charge exchange /
                       Penning / Förster §7.4; Saha-Boltzmann plasma populations
                       §7.5.
```
