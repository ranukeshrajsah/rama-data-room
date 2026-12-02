---
title: "PHYS-D18 ATOMIC PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D18-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (10 installments)"
---
# PHYS-D18 ATOMIC PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D18-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (10 installments)

## 1. Discipline identity

Atomic physics is the study of the structure, energy levels, spectra, interactions, and dynamics of atoms — neutral or ionized — and the interplay between their internal quantum structure and their response to electromagnetic fields, collisions, and external probes. It is the first domain in which quantum mechanics is applied to *real, complex, measurable systems* rather than idealized models: it is where the quantum formalism of D20 meets the empirical world of spectral lines, hyperfine splittings, collisional broadening, and precision measurements. Atomic physics historically sits at the bridge between 19th-century spectroscopy and 20th/21st-century quantum theory, and it remains the discipline in which the most stringent tests of fundamental theory (QED, electroweak, gravitational, proton-radius) are routinely performed.

## 2. Scope

**In scope:**
- Atomic structure: hydrogenic (one-electron) atoms; multi-electron atoms; the central-field approximation; screening; electron configuration; term symbols; LS (Russell–Saunders) and jj coupling; angular-momentum algebra for atomic states.
- Atomic spectra: selection rules (electric dipole and higher multipoles); oscillator strengths; line strengths; hyperfine structure; isotope shifts; spectral line profiles (natural, Doppler, pressure/pressure-shift, Zeeman, Stark, self-absorption, instrumental).
- Fine structure (relativistic corrections, spin–orbit, Darwin term; Dirac fine structure) and hyperfine structure (magnetic dipole, electric quadrupole, nuclear moments).
- Exotic/extended atomic states: Rydberg atoms, autoionizing states, core-excited states, negative ions (introductory), highly charged ions (introductory).
- Atomic collisions: elastic and inelastic; excitation/ionization cross sections; charge exchange; Penning and associative ionization; resonant energy transfer; quantum-defect theory applications.
- Plasma atoms (introductory — atom-in-plasma, opacity, Saha/Boltzmann populations; full plasma physics → D36).
- Precision atomic physics: electron g−2, muonium/hydrogen Lamb shift, proton radius puzzle, optical frequency combs and atomic clocks *as precision tests* (full AMO experimental apparatus → D44).
- Laser cooling and trapping: *conceptual preview only* (full treatment → D44; laser physics itself → D15).

**Out of scope (deferred):**
- Quantum mechanics formalism (Hilbert space, operators, scattering theory foundations, identical-particle symmetries beyond their use in atomic structure) → **D20**.
- QED calculations at field-theory depth (renormalization, Feynman diagrams, Lamb shift computation detail) → **D21**; D18 treats Lamb shift and g−2 as *atomic phenomena and measurements*.
- Molecular structure, chemical bonding, molecular spectra → **D19**; collision *chemistry* and reaction dynamics → **D39**.
- Particle physics, nuclei beyond nuclear moments → **D22/D23**.
- AMO experimental methods detail (laser cooling apparatus, ion traps, optical lattice clocks, atom interferometry, frequency-comb engineering) → **D44**; D18 supplies the atomic physics these techniques exploit.
- Plasma physics proper (MHD, kinetic theory, confinement) → **D36**.
- Condensed-matter applications of atomic spectra (ESR/NMR in solids, Mössbauer) → **D26/D27/D38**; D18 covers atomic NMR/hyperfine physics.
- Atomic structure *computational* methods (CI, coupled-cluster, DFT) → **D42** for numerical methods; D18 covers the underlying atomic theory.

## 3. Branch/subdiscipline map

1. History of atomic theory and spectroscopy (Dalton → Avogadro → Cannizzaro → Fraunhofer/Bunsen/Kirchhoff → Balmer/Rydberg → Bohr → Sommerfeld → Pauli → Uhlenbeck–Goudsmit → Hartree/Fock → Dirac → Lamb → Rabi → modern)
2. Atomic structure theory (hydrogenic; central field; screening; configurations; term symbols; LS/jj coupling; angular momentum)
3. Atomic spectra theory (selection rules; oscillator strengths; line profiles; hyperfine; isotope shifts)
4. Fine & hyperfine structure
5. Many-electron atoms and atoms in external fields (Zeeman, Stark, Paschen–Back)
6. Rydberg atoms, autoionizing states, exotic atomic states
7. Atomic collisions and scattering
8. Plasma atoms (introductory)
9. Atomic clocks, precision tests, and fundamental-physics probes
10. Applications (analytical spectroscopy, plasma diagnostics, astrophysics cross-ref D31/D32, metrology)

## 4. Mathematical prerequisites

Vector calculus; complex numbers; differential equations (ODEs and separation of variables); Fourier analysis (line profiles); probability/statistics (Boltzmann populations, Monte Carlo); special functions (Legendre, spherical harmonics, Bessel, hypergeometric/confluent hypergeometric — Whittaker functions); linear algebra and matrix mechanics; angular-momentum algebra (Clebsch–Gordan, Wigner–Eckart, 3j/6j symbols); perturbation theory (Rayleigh–Schrödinger); variational methods; group theory at the level of SO(3)/rotations. D03 supplies special-function and Green's-function formalism; D20 supplies Hilbert-space/operator machinery, which D18 *uses* rather than re-derives.

## 5. Notation conventions (fixed for this treatise)

- Atomic units: state explicitly when used (a.u.: ħ = m_e = e = 1; lengths in a₀, energies in Hartree); SI conversions given alongside.
- States: |n l m_l m_s⟩ or |γ J M_J⟩ with spectroscopic notation {}^{2S+1}L_J.
- Fine-structure constant α ≈ 1/137.035999 (CODATA 2022); Rydberg constant R_∞ and R_H.
- NIST ASD conventions for level designations and term symbols; wavelengths in vacuum unless stated; air wavelengths flagged where historically quoted.
- SI units throughout; energies may be quoted in eV, cm⁻¹, or GHz with conversions shown.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D20 Quantum Mechanics | D18 assumes Hilbert space, operators, spin, identical particles, perturbation theory, scattering *formalisms* as stated tools. Derivations of QM itself → D20. |
| D11 Electromagnetism | Field theory, multipole expansions as fields → D11; D18 uses multipole radiation theory for transitions. |
| D16 Special Relativity | Dirac equation derivation and relativistic covariance → D16/D20; D18 uses the Dirac hydrogen spectrum and fine-structure results as atomic physics. |
| D19 Molecular Physics | Molecular structure/spectra → D19; D18 may reference diatomics only for isotope-shift context. |
| D21 QED | Lamb shift calculation via QED diagrams, g−2 theory → D21; D18 presents the atomic measurements and their interpretation at the atomic-physics level. |
| D22 Particle Physics | Fundamental constants, beyond-SM probes via atoms → cross-ref; D18 treats the atomic-physics measurement. |
| D23 Nuclear Physics | Nuclear structure → D23; D18 treats nuclear spin, moments, isotope effects *as they appear in atomic spectra*. |
| D26/D27 Condensed Matter | ESR/NMR in solids, Mössbauer, band-structure hyperfine → condensed matter domains. |
| D36 Plasma Physics | Atom-in-plasma models, opacity tables → D18 introductory; plasma kinetics/MHD → D36. |
| D39 Chemical Physics | Reactive collisions, potential-energy surfaces → D39; D18 covers elastic/inelastic atomic collisions and charge exchange at the atomic-physics level. |
| D44 AMO Experimental Physics | Laser cooling, trapping, clocks, frequency combs, atom interferometry → D44; D18 supplies the underlying atomic structure/transition physics and treats precision tests at the conceptual level. |
| D15 Modern & Quantum Optics | Laser physics, cavity QED → D15; D18 uses lasers as spectroscopic probes only. |
| D31/D32 Astrophysics/Stellar | Atomic data for astrophysical plasmas → D31/D32 own applications; D18 owns the atomic data themselves. |

## 7. Key figures and their canonical contributions (verified)

- John Dalton (1803–08): atomic hypothesis, atomic weights — chemical-atom precursor.
- Amedeo Avogadro (1811): Avogadro's hypothesis (equal volumes, equal molecule counts).
- Stanislao Cannizzaro (1858): clarified atomic vs molecular weights using vapor densities.
- Joseph von Fraunhofer (1814–15): solar absorption lines (Fraunhofer lines).
- Robert Bunsen & Gustav Kirchhoff (1859–60): flame spectroscopy, Kirchhoff's three laws of spectroscopy.
- Johann Balmer (1885): Balmer formula for hydrogen visible lines.
- Johannes Rydberg (1888–90): generalized Balmer formula, Rydberg constant.
- George Johnstone Stoney (1891) & J. J. Thomson (1897): electron discovery context; Millikan oil drop (1909–13).
- Ernest Rutherford (1911): nuclear atom from α-scattering.
- Niels Bohr (1913): Bohr model, quantization, correspondence principle.
- Arnold Sommerfeld (1916): elliptical orbits, fine-structure quantum number.
- Wolfgang Pauli (1925): exclusion principle.
- George Uhlenbeck & Samuel Goudsmit (1925): electron spin (with Thomas precession 1926 resolving the factor-of-2 problem).
- Douglas Hartree (1928) & Vladimir Fock (1930): self-consistent field methods.
- Paul Dirac (1928): relativistic wave equation; fine structure.
- Willis Lamb & Robert Retherford (1947): Lamb shift discovery.
- Isidor Rabi (1937; Nobel 1944): molecular-beam magnetic resonance.
- Alfred Kastler (1950): optical pumping (Nobel 1966 with Brossel & Cohen-Tannoudji).
- Norman Ramsey (Nobel 1989): hydrogen maser, separated oscillatory fields.
- Theodor Hänsch & colleagues: laser spectroscopy, frequency combs (Nobel 2005 with Hall).
- Wolfgang Paul (Nobel 1989, with Dehmelt): ion trap.
- Hans Dehmelt (Nobel 1989): single trapped ion; electron g−2.
- Serge Haroche & David Wineland (Nobel 2012): cavity QED / trapped-ion quantum control (cross-ref D24/D44).

## 8. Landmark experiments/evidence

- Fraunhofer's solar spectrum (1814); Kirchhoff/Bunsen spectral analysis (1859–60).
- Balmer/Rydberg hydrogen series (1885–90).
- Rutherford α-scattering (1909–11).
- Bohr model vs spectra (1913); Sommerfeld fine structure (1916).
- Stern–Gerlach experiment (1922) — spin quantization evidence.
- Lamb–Retherford microwave measurement (1947) — 2S_{1/2}–2P_{1/2} shift ≈ 1057 MHz.
- Kusch precision g−2 electron measurements (1947–48) — anomalous magnetic moment.
- Rabi molecular beam resonance (1937); NMR (Bloch/Purcell 1946; Nobel 1952 Rabi).
- Kastler optical pumping (1950); Cohen-Tannoudji laser cooling (Nobel 1997, with Chu & Phillips).
- Dehmelt single-electron trap (Nobel 1989); g−2 electron (Harvard 2006/2008; Fermilab muon g−2 2021).
- Hydrogen/deuterium 1S–2S spectroscopy; CODATA Rydberg/proton-radius determinations.
- Frequency-comb optical clocks (Hänsch/Hall, Nobel 2005); Sr/Yb/Al⁺ lattice clocks.

## 9. Research literature (primary anchors)

Tier-1 primary: Bohr (1913, Phil. Mag.); Sommerfeld (1916); Uhlenbeck & Goudsmit (1925, Naturwissenschaften); Pauli (1925); Hartree (1928, Proc. Cambridge Phil. Soc.); Fock (1930, Z. Phys.); Lamb & Retherford (1947, Phys. Rev.); Dirac (1928, Proc. Roy. Soc.); Rabi (1937, Phys. Rev.); Kastler (1950); Nobel lectures archive.
Tier-2 texts (candidate set, verified real): Foot, *Atomic Physics* (Oxford, 2nd ed. 2005); Foot & Foley, *Atomic, Molecular and Optical Physics* (Imperial College Press); Sobelman, *Atomic Spectra and Radiative Transitions* (Springer); Bransden & Joachain, *Physics of Atoms and Molecules* (2nd ed., Pearson); Bethe & Salpeter, *Quantum Mechanics of One- and Two-Electron Atoms* (Springer); Lindgren & Morrison, *Atomic Many-Body Theory* (2nd ed., Springer); Drake (ed.), *Handbook of Atomic, Molecular, and Optical Physics* (Springer); Gallagher, *Rydberg Atoms* (Cambridge); Metcalf & van der Straten, *Laser Cooling and Trapping* (Springer); Foot, Fox & Holmgren, *Optical Lattice Clocks*; Woodgate, *Elementary Atomic Structure*; Herzberg, *Atomic Spectra and Atomic Structure*; Corney, *Atomic and Laser Spectroscopy*; C.J. Foot (ed.) also *Atomic Physics* companion; Haken & Wolf *Moleküle...* (skip); Cowan *The Theory of Atomic Structure and Spectra*; Edmonds *Angular Momentum in Quantum Mechanics*; Varshalovich *Quantum Theory of Angular Momentum*; NIST Atomic Spectra Database (ASD) documentation; Kelly *Atomic and Ionic Spectroscopy*; Gillaspy review on EBIT.
Tier-3: CODATA/NIST constants; NIST ASD; IAEA/NIST atomic data evaluations; PDG; Nobel Prize official records.
Tier-4 historical: Kragh *Niels Bohr and the Quantum Atom*; Jammer *The Conceptual Development of Quantum Mechanics*; Kuhn *Black-Body Theory and the Quantum Discontinuity*; Pais *Niels Bohr's Times*.

## 10. Known pitfalls to avoid

- "Bohr model" presented as QM — it is a semi-classical precursor; flag approximation limits.
- Spin "discovered" by Stern–Gerlach alone — correct attribution: Uhlenbeck–Gouldsmit proposal + Thomas precession; Stern–Gerlach is evidence.
- Factor-of-2 spin–orbit error history (Thomas precession) — include.
- LS vs jj coupling regimes confused; intermediate coupling reality.
- Selection rules stated without multipole/rank context; forbidden transitions (M1/E2) are real.
- Vacuum vs air wavelengths historically mixed (Fraunhofer/Balmer used air).
- Rydberg constant vs Rydberg energy confusion; reduced-mass corrections.
- Lamb shift attributed solely to "vacuum fluctuations" without the full QED picture (also self-energy/vertex).
- Proton-radius puzzle framed as resolved when status is *active research* (Level D).
- Autoionizing states confused with bound states; Fano profiles needed.
- Overstating laser cooling as D18 content — D44 owns apparatus.
- Historical misattribution: Balmer formula preceded Rydberg generalization; Ritz combination principle; Paschen–Back vs Zeeman regimes.

## 11. Completion criteria

All 15 parts developed; ≥50k words (target 75k, 10 installments); audit file `audit/PHYS-D18_AUDIT.md` signed off before COMPLETE status.
