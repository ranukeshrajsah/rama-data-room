---
title: "PHYS-D11 ELECTROMAGNETISM — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D11-RECON
version: "1.0 — 2026-11-24"
research_cutoff: 2026-11-24
target_treatise_length: "80,000 words (elevated target per BLUEPRINT §13; D11 is foundational for D12–D16)"
deliverable_type: "Stage 1 reconnaissance — planning only, no installments."
---
# PHYS-D11 ELECTROMAGNETISM — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D11-RECON
**VERSION:** 1.0 — 2026-11-24
**Research cutoff:** 2026-11-24
**Target treatise length:** 80,000 words (elevated target per BLUEPRINT §13; D11 is foundational for D12–D16)
**Deliverable type:** Stage 1 reconnaissance — planning only, no installments.

---

## 1. Discipline identity

Electromagnetism is the classical theory of electric and magnetic fields, charges, currents, and matter's response to them, as formulated in the pre-relativistic-covariant framework: Coulomb, Gauss, and the scalar potential for electrostatics; Biot–Savart, Ampère, and the vector potential for magnetostatics; Faraday induction and Maxwell's displacement current for time-dependent fields; and the energy–momentum structure (Poynting vector, Maxwell stress) of the field. It is the second great field theory after Newtonian gravitation and the template for modern physics: it introduces fields as primary physical entities, reveals that electric and magnetic phenomena are aspects of one electromagnetic field, and — via the displacement current — forces a propagating, wave-bearing theory whose quantitative predictions (the speed c) turn out to equal the measured speed of light.

This treatise treats electromagnetism in the **classical, nonrelativistic-covariant** formulation: Galilean-covariant equations supplemented by Maxwell's equations in their standard form, with only a "preview" of relativistic covariance (deferring the full tensor formulation, Lorentz invariance of E/H, and relativistic dynamics to **D16 Special Relativity** and **D21 QFT**). The four Maxwell equations are written and understood in their standard vector-calculus form; their Lorentz covariance is noted but not developed.

## 2. Scope

**In scope:**

- **Electrostatics:** Coulomb's law and its limits; charge quantization and conservation; the electric field and scalar potential; Gauss's law; conductors and electrostatic induction; the method of images; boundary value problems (separation of variables, Green's functions at intro level); multipole expansions (monopole, dipole, quadrupole, general spherical and Cartesian harmonics); energy and capacitance; polarization and bound charge; the polarization vector **P**, bound charge densities, depolarization fields; dielectric susceptibility χ_e and permittivity ε (linear response); Clausius–Mossotti relation (intro); ferroelectricity and piezoelectricity (phenomenological level).
- **Magnetostatics:** magnetic poles as formal device (demoting poles in favor of currents); Biot–Savart law; Ampère's circuital law; magnetic field of currents (infinite wire, loop, solenoid, toroid); vector potential **A** and gauge choice (Coulomb gauge intro); magnetic moment and torque; magnetization **M** and bound currents; magnetic susceptibility χ_m and permeability μ; diamagnetism, paramagnetism, ferromagnetism at phenomenological level; hysteresis as phenomenology.
- **Time-dependent fields and electromagnetic induction:** Faraday's law; motional EMF; Lenz's law; induced electric fields and their non-conservative character; self- and mutual inductance; Maxwell's displacement current hypothesis and derivation; the four Maxwell equations in vacuum and in matter (with **P**, **M**, **D**, **H**); electromagnetic waves *as a consequence* of Maxwell's equations — preview only, full radiation theory → D12.
- **Electromagnetic energy and momentum:** field energy density, Poynting's theorem, Poynting vector **S** = **E**×**H**/μ₀ (vacuum) or **E**×**H** (SI general); momentum density ε₀**E**×**B**; Maxwell stress tensor (introductory form and its role in momentum conservation); hidden momentum; the Abraham–Minkowski question flagged as boundary/intro.
- **Quasistatics:** RC, RL, RLC circuits from Maxwell equations; skin depth; low-frequency eddy currents; lumped-element abstraction (full circuit theory → D13).
- **Boundary conditions at media interfaces:** normal/tangential E and H/D and B conditions with and without surface charge/current; reflection/transmission at interfaces (Fresnel intro only — full → D14); waveguide boundary conditions intro (full → D12).
- **Electromagnetic analogies and duality:** electrostatic–gravitational analogy (with caveats); magnetostatics–electrostatics duality; electric–magnetic duality; analogy tables and where they break down (sign of charge, monopole asymmetry).
- **Gauge freedom (introductory):** scalar and vector gauge transformations; why potentials are physical despite gauge freedom; brief note that full gauge theory → D21; Lorentz gauge and wave equations for potentials (intro).

**Out of scope (deferred — boundary rulings):**

| Topic | Owner | D11 treatment |
|---|---|---|
| Radiation, antennas, scattering, waveguides, resonant cavities | **D12 Electrodynamics** | Wave equation derived; plane-wave propagation previewed; all antenna/scattering/waveguide technology → D12 |
| Lasers, nonlinear optics, quantum optics, coherent states | **D15** | Classical EM wave basis only |
| Full circuit theory, devices, signal processing, noise | **D13** | Quasistatic lumped elements intro only |
| Quantum electrodynamics, photons, renormalization, gauge theory proper | **D21** | Gauge invariance noted as a symmetry; no quantization |
| Covariant tensor formulation, Lorentz invariance proofs, relativistic charge/current density | **D16** | Maxwell equations written in 3-vector form; covariance asserted and motivated, not derived |
| Plasma waves, MHD, two-fluid plasma dynamics | **D36** | Conducting media and eddy currents noted; plasma-specific physics → D36 |
| Magnetohydrodynamic dynamo, geodynamo | **D36/D37** | Boundary noted |
| Semiconductor device physics | **D13** | Conductors as boundary-condition media |
| Superconductivity (Meissner effect, London equations) | **D29** | Perfect diamagnetism noted as limit |
| Magnetism of solids (band theory, exchange) | **D27** | Phenomenological susceptibility only |

## 3. Branch/subdiscipline map

1. Electrostatics (Coulomb → Gauss → potential → boundary value problems → multipoles)
2. Matter in electrostatic fields (conductors, dielectrics, polarization)
3. Magnetostatics (Biot–Savart → Ampère → vector potential → magnetic materials)
4. Time-dependent fields (Faraday → displacement current → four Maxwell equations)
5. Electromagnetic energy and momentum (Poynting, stress tensor, field momentum)
6. Quasistatics and lumped circuits (intro)
7. Boundary conditions and interface phenomena
8. Electromagnetic analogies, duality, and symmetry principles
9. Gauge freedom and potentials (introductory)
10. Electromagnetic waves: derivation and preview (full radiation theory → D12)
11. Historical development (Thales → Gilbert → Coulomb → Ørsted → Ampère → Faraday → Maxwell → Hertz → Lorentz → modern)
12. Applications (everywhere electricity/magnetism is used — from motors to MRI to power grids; detailed devices → D13, D40, D41)

## 4. Mathematical prerequisites

Vector algebra and calculus (dot/cross products, divergence, curl, gradient — assumed from D01/D03); multivariable calculus including line/surface/volume integrals; the divergence theorem, Stokes' theorem, Green's identities; ordinary differential equations (RC/RL/RLC); partial differential equations at intro level (Laplace and wave equations); separation of variables in spherical/cylindrical coordinates; Fourier series for periodic charge/current distributions (introductory). D03 supplies authoritative treatments of: Green's functions, special functions (Legendre, Bessel, spherical harmonics), distribution theory (needed for point charges and surface charges), vector calculus identities, PDE classification.

## 5. Notation conventions (fixed for this treatise)

- SI units throughout (post-2019 SI; CODATA 2022 constants).
- Vacuum permittivity ε₀ = 8.8541878128(13)×10⁻¹² F/m; vacuum permeability μ₀ = 1.25663706212(19)×10⁻⁶ N/A² (measured post-2019, not exact); speed of light c = 299 792 458 m/s (exact); fine-structure constant α = e²/(4πε₀ℏc) ≈ 1/137.036 (CODATA 2022). Note: with the 2019 SI redefinition, μ₀ is no longer exactly 4π×10⁻⁷ — treat the difference as negligible at classical precision but flag it.
- Fields: **E** (V/m), **B** (T), **D** (C/m²), **H** (A/m), **P** (C/m²), **M** (A/m).
- Sources: charge density ρ (C/m³), current density **J** (A/m²), surface charge σ (C/m²), surface current **K** (A/m).
- Potentials: scalar potential V or φ (V), vector potential **A** (T·m or Wb/m).
- Constants: Coulomb constant k_e = 1/(4πε₀) ≈ 8.9875517923×10⁹ N·m²/C²; elementary charge e = 1.602176634×10⁻¹⁹ C (exact); electron mass m_e = 9.1093837015(28)×10⁻³¹ kg.
- Conventions: right-handed coordinate system; cross products per standard orientation; phasor notation **allowed** for AC problems but deferred mostly to D13.
- Symbols ∇·, ∇×, ∇² used for divergence, curl, Laplacian; bold for vectors per blueprint §8.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D01 Classical Mechanics | D11 uses Newtonian mechanics (forces on charges, work-energy for charged particles) as given; mechanics of continuum media → D09 |
| D03 Mathematical Physics | D11 *uses* Green's functions, special functions, distributions; authoritative derivations → D03. D11 owns their electromagnetic *applications*. |
| D04 Measurement | D11 defines fields/charges/currents; metrology of electrical units (Josephson, quantum Hall) → D04 |
| D05 Foundations | Philosophical status of fields, action-at-a-distance vs local field ontology → D05; D11 presents the physics |
| D12 Electrodynamics | D12 owns radiation (retarded potentials, multipole radiation, antennas, scattering, waveguides, cavities, synchrotron radiation, Čerenkov). D11 derives the wave equation and proves the speed c, then hands off propagation/antenna/radiation phenomenology to D12. |
| D13 Electronics | Lumped-element theory, devices, signals, noise → D13. D11 derives RC/RL/RLC and skin effect only. |
| D14 Classical Optics | Refraction/reflection/Fresnel coefficients, birefringence, optical instruments → D14. D11 gives boundary conditions and polarization states; wave-optics consequences → D14/D12. |
| D15 Modern & Quantum Optics | All quantum optics → D15 |
| D16 Special Relativity | Covariant EM (field tensor F^{μν}, Lorentz force covariant form, relativistic transformations of E/B) → D16. D11 notes but does not derive covariance. |
| D21 QFT | Gauge theories, photons, QED → D21. D11 presents gauge freedom classically. |
| D26/D27 Condensed Matter | Magnetism of materials (exchange, domains, band theory) → D27; D11 covers phenomenological M, χ_m, hysteresis. |
| D29 Superconductivity | Meissner effect, London equations → D29. D11 notes perfect diamagnetism limit. |
| D36 Plasma Physics | Plasma waves, MHD, two-fluid dynamics → D36. D11 covers eddy currents and conducting media. |
| D37 Geophysics | Geomagnetic dynamo, ionosphere → D37. D11 notes Earth's field as magnetostatics application. |
| D40 Medical Physics | MRI, radiation therapy physics → D40. D11 notes magnetic resonance phenomenon physically. |
| D41 Experimental Physics | Generic experimental methods → D41; EM-specific experiments (Coulomb torsion balance, etc.) stay in D11 Part 8. |
| D49 Nonlinear Dynamics | Nonlinear EM (chaotic circuits, solitons in EM media) → D49. D11 covers linear media. |

## 7. Key figures and their canonical contributions (verified)

- **Thales of Miletus** (c. 585 BCE): amber ( elektron) static attraction — earliest recorded electrical observation.
- **William Gilbert**, *De Magnete* (1600): first systematic magnetic study; Earth as giant magnet; coined "electric" (from elektron) for non-magnetic attraction.
- **Stephen Gray** (1729): distinction between conductors and insulators.
- **Charles du Fay** (1733): two "fluids" (vitreous/resinous) — two-charge hypothesis.
- **Benjamin Franklin** (1747–1752): single-fluid theory; positive/negative charge terminology; lightning as electrical discharge (kite experiment 1752).
- **Charles-Augustin de Coulomb**, *Mémoires de l'Académie royale des sciences* (1785–1791): torsion-balance measurement of inverse-square law for charges and magnetic poles.
- **Hans Christian Ørsted**, *Experiments on the effect of a current on the magnetic needle* (1820): discovery of electromagnetism.
- **André-Marie Ampère** (1820s): force between current elements; electrodynamics foundation; "Ampère's law."
- **Michael Faraday**, *Experimental Researches in Electricity* (1831–1851): electromagnetic induction (1831), field concept, lines of force, diamagnetism (1845).
- **James Clerk Maxwell**, *A Treatise on Electricity and Magnetism* (1873): the field equations (20 quaternion equations), displacement current; statistical mechanics aside → D07.
- **Heinrich Hertz**, *Electric Waves* (1893): generation and detection of radio waves (1886–1888 experiments), confirming Maxwell.
- **Hendrik Lorentz** (1890s–1904): electron theory, Lorentz force law, local-field corrections.
- **J. J. Thomson** (1897): electron discovery.
- **Röntgen** (1895 X-rays), **Zeeman** (1896), **Stark** (1913) — borderline atomic → D18.
- **Pierre Curie** (1895): Curie law for paramagnetism.
- **Paul Langevin**, **Niels Bohr** (1913 atomic model — atomic side → D18).
- **Modern:** Landau–Lifshitz continuum electrodynamics; Jackson/Griffiths/Zangwill texts; antenna theory (Harrington, Balanis → D12); metamaterials (pendulum → D12/D26 boundary).

## 8. Landmark experiments/evidence

- **Coulomb torsion balance** (1777–1785): inverse-square verification to ~1%; modern Eötvös-type and AC experiments confirm to parts in 10¹⁶ (searches for photon mass, fifth force — see Part 12).
- **Ørsted's needle deflection** (1820): first evidence current produces magnetism.
- **Ampère's force measurements** (1820s): F ∝ I₁I₂ dl₁dl₂ sinθ/r².
- **Faraday's induction experiments** (1831): moving magnet near coil → current; changing current in one coil → current in another; the ring experiment.
- **Henry's independent discovery** of induction (1830, published 1831).
- **Maxwell's displacement current** (1861–62 "On Physical Lines of Force"; 1873 Treatise): theoretical prediction that changing E produces B.
- **Hertz's spark-gap experiments** (1886–1888): detected ~50 cm–10 m electromagnetic waves; measured velocity ≈ c; reflection, refraction, polarization of EM waves.
- **Michelson–Morley** (1887): constancy of c — input to D16, flagged here as EM experiment.
- **Kerr/Verdet** magneto-optical effects; **Hall effect** (1879) — borderline solid-state, physically an EM phenomenon.
- **Modern:** precision tests of Coulomb's law (Williams, Faller, Hill 1971; Bartlett & Van Buren 1986); searches for photon mass (Lakes 1998; PDG bound m_γ < 10⁻¹⁸ eV); Schumann resonances (global EM cavity — D12 boundary); LISA/pathfinder for space-based EM tests; cryogenic resonator experiments for α.

## 9. Research literature (primary anchors)

**Tier-1 primary sources:**
- Coulomb, C.-A. de. *Mémoires de mathématique et de physique de l'Académie royale des sciences* (1785–1791), torsion-balance papers.
- Ørsted, H. C. "Experimenta circa effectum ferri magnetici in acum electricum." *Annales de Chimie et de Physique* 17 (1820), 96–106.
- Ampère, A.-M. *Théorie mathématique des phénomènes électrodynamiques, uniquement déduite de l'expérience*. Paris: Duchesne, 1826.
- Faraday, M. *Experimental Researches in Electricity*. 3 vols. London: Taylor & Francis / Royal Institution, 1839–1855 (original papers 1831–1851).
- Maxwell, J. C. *A Treatise on Electricity and Magnetism*. Oxford: Clarendon Press, 1873. (2nd ed. 1881.)
- Maxwell, J. C. "On physical lines of force." *Phil. Mag.* 21–23 (1861–62). (Displacement current origin.)
- Hertz, H. *Electric Waves*. London: Macmillan, 1893 (trans. Jones; lectures 1888, Hamburg).
- Lorentz, H. A. *The Theory of Electrons*. Leipzig: Teubner, 1909. (Collected electron-theory papers.)
- Heaviside, O. *Electromagnetic Theory*. London: "The Electrician" Printing & Publishing Co., 1893–1912. (Vector notation, operational calculus — historical anchor.)
- Larmor, J. *Aether and Matter*. Cambridge, 1900. (Historical.)

**Tier-2 texts (candidate core set, all verified real):**
- Griffiths, D. J. *Introduction to Electrodynamics*, 4th ed. Cambridge, 2013. (Primary pedagogical anchor.)
- Jackson, J. D. *Classical Electrodynamics*, 3rd ed. Wiley, 1999. (Advanced authoritative reference.)
- Zangwill, A. *Modern Electrodynamics*. Cambridge, 2013. (Modern rigorous treatment.)
- Panofsky, W. K. H.; Phillips, M. *Classical Electricity and Magnetism*, 2nd ed. Addison-Wesley, 1962. (Standard graduate text; Dover reprint 2005.)
- Purcell, E. M.; Morin, D. J. *Electricity and Magnetism*, 3rd ed. Cambridge, 2013. (Berkeley Physics Course vol. 2.)
- Feynman, R. P.; Leighton, R. B.; Sands, M. *The Feynman Lectures on Physics*, Vol. II: *The Electromagnetic Field*. Addison-Wesley, 1964. (Lectures 13–22.)
- Sommerfeld, A. *Electrodynamics: Lectures on Theoretical Physics*, Vol. 3, Academic Press, 1964 (English transl.).
- Landau, L. D.; Lifshitz, E. M. *Electrodynamics of Continuous Media*, Course of Theoretical Physics Vol. 8, 2nd ed. Pergamon, 1960/1984. (Matter response: P, M, D, H; boundary conditions.)
- Smythe, W. R. *Static and Dynamic Electricity*, 3rd ed. McGraw-Hill, 1968. (Comprehensive reference; Dover reprint.)
- Stratton, J. A. *Electromagnetic Theory*. McGraw-Hill, 1941. (Classic.)
- Schwartz, M. *Principles of Electrodynamics*. Dover, 1987. (Accessible graduate text.)
- Melcher, J. R. *Continuum Electromechanics*. MIT Press, 1981. (Matter coupling; niche.)
- Harrington, R. F. *Time-Harmonic Electromagnetic Fields*. McGraw-Hill, 1961. (Boundary/AC; defers to D12/D13.)
- Reitz & Milford *Foundations of Electromagnetic Theory*; Ritz & Picard *Foundations of Electromagnetism* — additional verified texts.
- Balanis, C. A. *Antenna Theory*; Harrington *Field Computation by Moment Methods* — for D12 boundary awareness.

**Tier-3 reviews/databases:**
- CODATA 2022 / NIST Fundamental Physical Constants (ε₀, μ₀, α, e, m_e).
- Particle Data Group *Review of Particle Physics* (photon mass bound, fine-structure constant).
- NIST/IEEE SI Brochure (2019 redefinition consequences for μ₀).
- Review articles on searches for Coulomb's-law deviations (e.g., *Living Rev. Relativ.* photon-mass limits).

**Tier-4 historical:**
- Whittaker, E. *A History of the Theories of Aether and Electricity*. 2 vols. Longmans/Harper, 1910/1951/1953. (Standard scholarly history.)
- Siegel, D. M. *Innovation in Maxwell's Electromagnetic Theory*. Cambridge, 1991.
- Darrigol, O. *Electrodynamics from Ampère to Einstein*. Oxford, 2000. (Most rigorous modern history.)
- Buchwald, J. Z. *From Maxwell to Microphysics*. Chicago, 1985.
- Harman, P. M. *Energy, Force, and Matter*. Cambridge, 1982. (19th-c. energy physics.)
- Gillispie, C. C. *Pierre Duhem* — no; replace with: Gillispie, C. C. ed. *Dictionary of Scientific Biography* entries for Coulomb, Ørsted, Ampère, Faraday, Maxwell, Hertz, Lorentz.
- Mott, B. ed. *Old Time Electrics* — historical popular; optional.
- Sneldon, L. *The Midnight Mathematician* (s.f.); historical biographies of Faraday (Williams, T. *Michael Faraday*, Chapman & Hall, 1968; Cantor, G. N. *Michael Faraday: Sandemania*, 1991).

## 10. Known pitfalls to avoid

- **E vs D vs P confusion:** in vacuum **D** = ε₀**E**, **P** = 0; in matter the distinction is constitutive, not fundamental. Do not present **D** as "the real field."
- **H vs B confusion:** **H** is auxiliary; **B** is the fundamental magnetic field entering Lorentz force. Ampère's law in matter involves **H** + bound currents; derive carefully.
- **Displacement current "realness":** it is real (radiation requires it) but "displacement" is a historical misnomer — it is a true current-like source term, not mechanical displacement.
- **Action-at-a-distance vs fields:** do not present Coulomb/Ampère laws as instantaneous action at a distance; retarded potentials → D12/D16, but flag here.
- **Coulomb's law in matter:** valid only for vacuum (or dilute limit); in media use Maxwell + constitutive relations.
- **Magnetic monopoles:** no confirmed monopoles (Level A bound from experiments); present Dirac monopole as theory (Level D), not fact.
- **Vector potential "gauge" vs physical:** **A** is not uniquely defined; only **B** = ∇×**A** is physical classically; magnetic flux quantization is quantum (→ D29/D20).
- **Energy localization:** Poynting vector energy flow is real but its microscopic interpretation is subtle; the Abraham–Minkowski controversy should be flagged not resolved.
- **Skin effect** is a diffusion, not reflection; **eddy currents** are real currents satisfying ∇·**J** = 0.
- **Polarization vs magnetization asymmetry:** electric charges exist as monopoles, magnetic poles do not; this is the deepest asymmetry and must be stated honestly.
- **Sign conventions:** Hall effect, Faraday EMF sign, Lenz's law — standardize and check.
- **"Maxwell's equations in matter"** have multiple equivalent formulations (bound-charge/current vs polarization/magnetization vs D/H); present one consistently, note others.
- **c = 1/√(μ₀ε₀)** is an experimental/empirical result in classical EM (Maxwell derived it theoretically; Hertz measured it); post-2019 SI makes c exact and μ₀ approximate — flag carefully.
- **Historical priority:** Ørsted did not "discover" magnetism; Ampère did not discover induction (Faraday did, independently Henry); Maxwell's displacement current was anticipated qualitatively by Faraday and by Weber/Kirchhoff discussions.

## 11. Completion criteria for this treatise

All 15 parts developed; ~80,000 words target (minimum 75k); audit file `audit/PHYS-D11_AUDIT.md` signed off before status COMPLETE per STANDARDS S4. Every chapter in the TOC_AND_ALLOCATION must reach monograph depth; subtopic count target ≥150 across the hierarchy.
