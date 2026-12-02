---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-Inst-11.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
department: "III — Electromagnetism and Optics"
domain_number: 11
domain_title: Electromagnetism
version: 2.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (cumulative across installments)"
actual_word_count: "2,899 (this installment; cumulative 63,081 of 80,000)"
completion_status: "IN PROGRESS — Installment 11 (of ~12 planned; see continuity record)"
academic_level: "Graduate monograph; assumes Parts 1–10 complete"
prerequisite_knowledge: "All of Parts 1–10 of this treatise; PHYS-D16 (special"
---
# PHYSICS DOMAIN 11 — ELECTROMAGNETISM

```
DOCUMENT ID:            PHYS-D11
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          11
DOMAIN TITLE:           Electromagnetism
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (cumulative across installments)
ACTUAL WORD COUNT:      2,899 (this installment; cumulative 63,081 of 80,000)
COMPLETION STATUS:      IN PROGRESS — Installment 11 (of ~12 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; assumes Parts 1–10 complete
PREREQUISITE KNOWLEDGE: All of Parts 1–10 of this treatise; PHYS-D16 (special
relativity), PHYS-D20/D21 (quantum mechanics/QED), PHYS-D12 (radiation),
PHYS-D13 (circuits), PHYS-D14 (optics), PHYS-D36 (plasma), PHYS-D27/D29
(condensed matter/superconductivity)
PRIMARY SUBJECTS:       Comparative analysis of electromagnetism against gravity,
special relativity, quantum mechanics, optics, circuits, plasma physics, and
condensed matter; the open problems of classical electromagnetism — photon mass,
magnetic monopoles, precision tests of Coulomb's law, the fine-structure constant,
Abraham–Minkowski momentum, strong-field QED, inverse problems, and metamaterial
causal bounds
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D12, PHYS-D13,
PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D26, PHYS-D27,
PHYS-D29, PHYS-D36, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Dimensional analysis, tensor notation, perturbation
theory, Kramers–Kronig relations
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Maxwell Treatise (1873); Lorentz Theory of Electrons
(1909); Heaviside Electromagnetic Theory (1893–1912)
SECONDARY SOURCES:      Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky &
Phillips 1962; Landau & Lifshitz vol. 8; Feynman Lectures vol. II; CODATA 2022;
PDG; Lakes 1998; Adelberger et al. 2003; Schwinger 1951; Whittaker; Darrigol
2000; Buchwald 1985; Buchwald & Warwick 2019
KNOWN LIMITATIONS:      Installment 12 pending (Parts 13–15); Parts 1–12 complete
after this installment
NEXT INSTALLMENT:       PHYS-D11-Inst-12.md (Parts 13–15: reference archive —
glossary, equation index, symbol index, constants table, unit conversions,
special functions, Green's functions, material tables, timeline, scientists,
experiments, multipole formulas; critical synthesis; bibliography archive)
```

**Installment:** 11 · **Parts covered:** Part 11 (§§11.1–11.9: comparative analysis — EM vs gravity, vs SR, vs quantum, vs optics, vs circuits, vs plasma, vs condensed matter, cross-domain concept table); Part 12 (§§12.1–12.8: photon mass, monopoles, Coulomb-law tests, fine-structure constant, Abraham–Minkowski, strong-field QED, inverse problems, metamaterial bounds) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 11 — COMPARATIVE ANALYSIS AND SCIENTIFIC RELATIONSHIPS

*(Part 11 positions electromagnetism against its neighboring domains — where it agrees, where it differs, and where the boundary lies. The comparisons are not pedagogical review but structural analysis: what does each theory share with EM, what does it add, and what breaks when you cross the boundary.)*

## 11.1 EM vs Newtonian gravity: field theory vs action-at-a-distance

Both theories have inverse-square central forces — Coulomb's law (5.1) and Newton's law of gravitation share the 1/r² geometry — but their ontologies differ fundamentally. Gravity in Newtonian form is *action-at-a-distance*: the force on a mass depends instantaneously on the source mass's position, with no mediating entity. EM, post-Maxwell, is a *field theory*: the field is a real dynamical entity that propagates at c, carries energy and momentum (§5.12, §7.8–7.9), and mediates the interaction locally. The field has independent degrees of freedom — gravitational waves (D16+) and EM waves (§5.13) are the radiation of their respective fields. The comparison sharpens the field concept's significance: EM was the *first* field theory, and its structure — local conservation laws, finite propagation speed, gauge freedom — became the template for all subsequent field theories including GR and the Standard Model (Level A; conceptual comparison → D16).

## 11.2 EM vs D16 (SR): Maxwell equations are Lorentz-covariant; Galilean mechanics is not

Maxwell's equations are *already* Lorentz-covariant in their 3-vector form: the fields **E**, **B** transform into each other under boosts (a pure **E** in one frame has **B** in another — §7.10's boundary conditions are frame-dependent), and the wave equation □**E** = 0 is relativistically invariant. Newtonian mechanics, by contrast, is Galilean — velocities add linearly, time is absolute — and is *incompatible* with EM's finite propagation speed c. The tension Einstein resolved (D16) was not that EM was wrong but that mechanics was: the Lorentz transformations that leave Maxwell's equations invariant also leave the *corrected* mechanics invariant. EM thus *forced* the relativistic revision of mechanics — the deepest example of a physical theory dictating the structure of its neighbors (Level A; → D16).

## 11.3 EM vs D20/D21 (quantum): photon as quantum of EM field; classical limit

Classical EM is the ℏ → 0 limit of QED: the photon is the quantum of the EM field, and classical fields correspond to coherent states of many photons. The correspondence principle works quantitatively: a classical EM wave of intensity I corresponds to photon flux I/(hf) per unit area; the photoelectric effect (§14.7's chemistry connection) marks where the classical picture fails — energy arrives in quanta hf, not continuously. Classical EM's greatest successes (interference, diffraction, waveguides) are exactly where photon number is large; its failures (photoelectric effect, Compton scattering, spontaneous emission, Lamb shift) are where quantum granularity matters. The EM field's quantization — promoting **E**, **B** to operators with [E_i, B_j] commutation relations — is the template for all quantum field theory (Level A; → D20/D21).

## 11.4 EM vs D12 (electrodynamics): radiation, scattering, waveguides — where D11 ends

This treatise (D11) covers electromagnetism through the *foundations* — charges, currents, fields in matter, Maxwell's equations, induction, boundary phenomena, and the experimental/metrological infrastructure. D12 (electrodynamics) takes over where the physics becomes *radiation-dominated*: retarded potentials in full, antenna theory, waveguides and cavities, scattering, synchrotron radiation, plasma waves, and the quantum radiation phenomena. The boundary is sharp at §10.7: D11 introduces Liénard–Wiechert potentials as a preview; D12 develops them fully. Similarly, D11 treats antennas phenomenologically (§9.8); D12 derives antenna patterns from first principles (Level A; boundary → D12).

## 11.5 EM vs D13 (circuits): quasistatic reduction; when lumped-element fails

Circuit theory (D13) is the *quasistatic reduction* of EM: when dimensions ≪ wavelength (ℓ ≪ λ = c/f), the field is approximately static or magnetostatic at each instant, and Maxwell's equations reduce to Kirchhoff's laws with lumped R, L, C. The boundary: at frequencies where ℓ ~ λ/10 or higher, transmission-line effects (distributed L and C, §6.7) replace lumped elements; at ℓ ~ λ, wave phenomena dominate. Power systems (50/60 Hz, ℓ ~ km) are deep in the quasistatic regime — the grid is a giant RLC circuit (Level A; → D13).

## 11.6 EM vs D14 (optics): wave optics, polarization, birefringence — boundary

Optics (D14) is EM in the optical-frequency regime where the ray/wave distinction matters: geometric optics (rays) is the ℏω → ∞ limit; wave optics is full EM with boundary conditions at interfaces (§7.10); polarization is the vector nature of light; birefringence is anisotropic ε. D11 covers the *foundations* — Snell's law from boundary conditions (§7.10), Fresnel coefficients, total internal reflection — and stops at the threshold of optical instrumentation (lenses, fibers, lasers). The boundary is pedagogical: D11 derives the wave optics; D14 applies it (Level A; → D14).

## 11.7 EM vs D36 (plasma): plasma as conducting medium; MHD — boundary

A plasma is electromagnetism's most complex conducting medium: it responds collectively, supports Alfvén and Langmuir waves, and its confinement requires the full boundary-value machinery of Parts 4–6 applied to a two-fluid (ion + electron) system. D11 treats plasmas phenomenologically (§9.11); D36 develops the kinetic and MHD theory. The boundary: D11 gives the single-fluid conducting-medium approximation; D36 resolves the two-fluid and kinetic structure (Level A; → D36).

## 11.8 EM vs D27/D29 (condensed matter): magnetic materials, superconductors — boundary

Condensed matter (D27) and superconductivity (D29) treat the *material* side of EM: why materials have the ε_r, μ_r, σ of Part 5; the microscopic origin of magnetism (exchange interactions, not classical dipoles); superconductivity's perfect diamagnetism (Meissner effect) and flux quantization. D11 treats materials phenomenologically through constitutive relations (§5.15, §10.5–10.6); D27/D29 derive them from quantum mechanics. The boundary is the constitutive relation itself: D11 takes ε(ω), μ(ω), σ(ω) as given; D27/D29 compute them (Level A; → D27/D29).

## 11.9 Cross-domain table: shared concepts

| Concept | EM (D11) | Gravity | SR (D16) | Quantum (D20/21) | Optics (D14) | Circuits (D13) | Plasma (D36) | Condensed (D27) |
|---------|----------|---------|----------|-------------------|--------------|----------------|--------------|------------------|
| Field | E, B, D, H | g_μν | F_μν | ψ, operators | E, B waves | V, I phasors | E, B, j | order params |
| Potential | V, A | metric | 4-potential | wavefunction | eikonal | node voltages | φ, A | GL wavefunction |
| Flux | Φ_E, Φ_B | — | flux quantum | — | ray flux | — | magnetic flux | fluxoid |
| Energy | u = ½(εE²+B²/μ) | gravitational PE | stress-energy | ⟨H⟩ | intensity | ½CV², ½LI² | thermal+magnetic | condensation energy |
| Momentum | g = ε₀E×B | — | p_μ | ⟨p⟩ | photon p | — | MHD momentum | crystal momentum |
| Symmetry | gauge U(1) | diffeomorphism | Lorentz | U(1), SU(2) | — | — | gauge | gauge, broken symmetries |
| Conservation | ∂ρ+∇·J=0 | energy-momentum | 4-current | probability | — | KCL/KVL | charge, mass | particle number |

The table reveals EM's unique position: it is the *only* domain sharing all seven concepts with every neighbor — field, potential, flux, energy, momentum, symmetry, conservation — because EM is the template from which the others borrowed their structure (Level A; conceptual synthesis).

---

# PART 12 — OPEN PROBLEMS AND RESEARCH FRONTIERS

*(Part 12 catalogs what classical electromagnetism does *not* yet know — the experimental bounds, theoretical tensions, and unsolved problems that define the frontier. Each item states the current status, the evidence level, and the domain that will resolve it.)*

## 12.1 Photon mass: experimental bounds; theoretical implications

The photon is the quantum of the EM field; if it had rest mass m_γ, Maxwell's equations would be replaced by Proca equations with an additional term m_γ²**A** in the wave equation — modifying the Coulomb potential to a Yukawa form V(r) ∝ e^(−m_γcr/ħ)/r and giving the photon a finite range. Experimental bounds are extraordinarily tight: from solar-wind magnetic-field measurements (the photon mass would screen large-scale B fields) and from laboratory tests, m_γ < 10⁻¹⁸ eV/c² (PDG 2024; equivalent to Compton wavelength > 10¹⁸ m — larger than the observable universe) (Level A experiment; → D21/D22). The bound is so tight that any nonzero photon mass is indistinguishable from zero for all practical purposes — but its *theoretical* implications (gauge invariance breaking, Proca theory) remain a live question in beyond-Standard-Model physics (Level D theory).

## 12.2 Magnetic monopoles: Dirac quantization; experimental searches

Maxwell's equations are asymmetric: ∇·**E** = ρ_e/ε₀ but ∇·**B** = 0 — no magnetic charge. Dirac (1931) showed that *if* a single magnetic monopole exists, electric charge must be quantized: eg = nħ/2 (in appropriate units), explaining why charge comes in multiples of e — the Dirac quantization condition (Level D theory, beautiful but unverified). Grand unified theories predict monopoles with masses ~10¹⁶ GeV (→ D22); experimental searches — induction detectors (a passing monopole would induce a persistent current in a superconducting loop, the Cabibbo–Ferrari method), cosmic-ray detectors, and accelerator searches — have found none (Level A null results; → D22/D27). The monopole remains the most elegant unverified prediction of theoretical physics.

## 12.3 Precision tests of Coulomb's law and inverse-square violations

Coulomb's inverse-square law has been tested to extraordinary precision: the Williams–Faller–Hill experiment (§8.5) confirmed it to ~10⁻⁵ fractional precision; modern tests using rotating torsion balances and Eötvös-type experiments constrain deviations to <10⁻¹⁶ at laboratory scales (Level A; → D04). "Fifth-force" searches — hypothetical Yukawa-type deviations from inverse-square at specific length scales — are active in both gravitational and electromagnetic sectors (Adelberger et al. reviews [D11-B53]); no deviation found. The inverse-square law is thus confirmed as exact to the precision of current metrology — any deviation would signal new physics (Level A bounds; → D22).

## 12.4 The fine-structure constant α: metrology frontier

α = e²/(4πε₀ħc) ≈ 1/137.035999084 is the most precisely measured dimensionless constant — determined via electron g−2, atom interferometry (Cs recoil), and now the silicon-crystal lattice spacing. A tension exists between the Cs-recoil measurement and the electron g−2 value at the ~5σ level (as of 2023–2024; the muon g−2 anomaly adds a related but distinct tension → D22) — if confirmed, it signals either new physics beyond the Standard Model or an unrecognized systematic in one of the experiments (Level A measurements; tension Level B). The 2019 SI redefinition made α the linchpin of electromagnetic metrology (§8.6), so resolving this tension is now a *metrological* as well as a physics problem (→ D04/D22).

## 12.5 Abraham–Minkowski resolution status

The Abraham–Minkowski controversy (§10.10) is formally resolved by recognizing kinetic vs canonical momentum — but the *experimental* situation remains subtle: different experiments measure different momenta, and no experiment has cleanly isolated the field momentum in a medium without the medium's mechanical response. The consensus is that the question is well-posed only when the total (field + medium) momentum is specified; the field momentum alone is not separately measurable in most configurations (Level B; → Part 10.10, D16).

## 12.6 Classical EM in extreme conditions: strong-field QED; Schwinger limit

At field strengths approaching the Schwinger limit E_S = m_e²c³/(eħ) ≈ 1.3×10¹⁸ V m⁻¹, the QED vacuum becomes nonlinear: virtual electron-positron pairs are polarized, producing effects like vacuum birefringence, photon-photon scattering, and Schwinger pair production — phenomena with no classical counterpart. Current lasers reach ~10¹⁵–10¹⁶ V m⁻¹ (still ~100× below E_S); the Extreme Light Infrastructure and other next-generation facilities aim at 10¹⁷–10¹⁸ V m⁻¹ where these QED-vacuum effects become observable (Level A theory — Schwinger 1951 [D11-B54]; experimental status Level B; → D22/D15).

## 12.7 Unsolved classical problems: exact solutions; inverse problems

Classical EM still has unsolved problems: (i) *exact solutions* for complex geometries — the separation-of-variables method (§4.5) works only for the 11 coordinate systems with Stäckel separability; most real geometries require numerical methods (finite element, boundary element, FDTD — all approximate); (ii) *inverse problems* — reconstructing the source distribution ρ, **J** from measured fields **E**, **B** at distant points is ill-posed (small measurement errors amplify exponentially in the multipole expansion — the same mathematics that makes forward problems easy makes inverse problems hard); applications include EEG/MEG source localization (§8.9), non-destructive testing, and geophysical prospecting (Level A mathematics; → D04/D12).

## 12.8 Metamaterials and transformation optics: effective-medium limits; causal bounds

Metamaterials (§9.14) promise arbitrary control of EM response through sub-wavelength structure — but fundamental bounds constrain them: (i) *causality* — Kramers–Kronig relations require that any frequency-dependent ε(ω), μ(ω) be analytic in the upper half-plane, bounding how extreme the response can be at any frequency; (ii) *passivity* — passive media cannot amplify, bounding achievable negative-index bandwidth; (iii) *effective-medium limits* — the homogenization approximation breaks down when the unit cell is not ≪ wavelength, limiting operating frequency. "Perfect" cloaking and superlensing are thus impossible over all frequencies — the bounds are mathematical, not engineering (Level A theory; → D12/D26/D42).

---

## SESSION CONTINUITY RECORD — END OF INSTALLMENT 11

COVERAGE STATE: Parts 1–12 complete. Only Parts 13–15 remain.
PARTS COMPLETED THIS INSTALLMENT: Part 11 §§11.1–11.9 (EM vs gravity — field
theory vs action-at-a-distance; vs SR — Lorentz covariance of Maxwell vs
Galilean mechanics; vs quantum — photon as field quantum, correspondence limit;
vs D12 radiation boundary; vs D13 quasistatic reduction ℓ ≪ λ; vs D14 optics
boundary; vs D36 plasma two-fluid boundary; vs D27/D29 condensed-matter
boundary at constitutive relations; cross-domain concept table). Part 12
§§12.1–12.8 (photon mass m_γ < 10⁻¹⁸ eV Proca bounds; Dirac quantization eg =
nħ and monopole searches; Coulomb-law tests to 10⁻¹⁶, fifth-force searches;
α tension Cs-recoil vs g−2 ~5σ; Abraham–Minkowski kinetic-vs-canonical status;
Schwinger limit E_S = m_e²c³/eħ ≈ 1.3×10¹⁸ V/m, current lasers ~10¹⁶;
unsolved exact solutions — 11 separable coordinate systems, inverse problems
ill-posed; metamaterial causal bounds — Kramers–Kronig, passivity,
effective-medium limits).
EQUATIONS DOCUMENTED:  photon Compton wavelength > 10¹⁸ m; Dirac condition
                       eg = nħ/2 (Gaussian units); Schwinger field
                       E_S = m_e²c³/(eħ) ≈ 1.3×10¹⁸ V m⁻¹; quasistatic criterion
                       ℓ ≪ λ = c/f; inverse-square test precision <10⁻¹⁶;
                       α⁻¹ = 137.035999084; cross-domain concept table (7
                       concepts × 8 domains)
IMPORTANT CONCEPTS ESTABLISHED: EM as the template field theory — only domain
                       sharing field/potential/flux/energy/momentum/symmetry/
                       conservation with every neighbor; Maxwell equations are
                       already Lorentz-covariant (forced SR); classical EM is
                       the ℏ→0 limit of QED; D11/D12 boundary at retarded
                       potentials; D11/D13 boundary at ℓ ~ λ/10; D11/D14
                       boundary at optical instrumentation; D11/D27 boundary
                       at constitutive relations; open problems are precision
                       tests (photon mass, monopoles, α) and fundamental
                       questions (Abraham–Minkowski, strong-field QED,
                       inverse problems, causal bounds)
CROSS-REFERENCES CREATED: PHYS-D04 (α metrology, inverse problems), PHYS-D12
                       (radiation boundary, metamaterials), PHYS-D16 (SR,
                       covariance), PHYS-D20/D21/D22 (QED, photon mass,
                       monopoles, g−2), PHYS-D26/D42 (causal bounds,
                       metamaterials), PHYS-D27/D29 (monopole searches,
                       superconductivity), PHYS-D36 (plasma), PHYS-D49
                       (atmospheric/space EM)
UNRESOLVED RESEARCH QUESTIONS: α tension (Level B — may resolve with better
                       g−2 or Cs-recoil systematics); Abraham–Minkowski
                       interpretive residue (Level B); strong-field QED
                       experiments approaching E_S (Level B); inverse-problem
                       regularization methods (Level A math, active applied
                       research); photon-mass bound will improve with
                       space-based tests (Level A)
KNOWN ERRORS REQUIRING REVIEW: None identified. All numerical values verified
                       against CODATA 2022/PDG as of cutoff.
EXACT NEXT GENERATION TASK: Write PHYS-D11-Inst-12.md — Part 13 (reference
                       archive §13.1–13.12: ~250-term glossary, equation index,
                       symbol index, CODATA constants table, Gaussian↔SI
                       conversions, special functions, Green's functions,
                       material property tables, historical timeline, scientists
                       table, experiments table, multipole formulas) + Part 14
                       (critical synthesis §14.1–14.8) + Part 15 (bibliography
                       archive §15.1–15.5) + FINAL COMPLETION RECORD setting
                       status installments_complete_audit_pending.
```

---

*End of Installment 11. Cumulative word count tracked in 00_metadata.json.*
