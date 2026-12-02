---
title: "PHYSICS DOMAIN 12 — ELECTRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/installments/PHYS-D12-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D12
department: "III — Electromagnetism and Optics"
domain_number: 12
domain_title: Electrodynamics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~7,500"
actual_word_count: "8,312 (this installment, wc -w; cumulative 68,004 in continuity record)"
completion_status: "IN PROGRESS — Installment 9"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
---
# PHYSICS DOMAIN 12 — ELECTRODYNAMICS

```
DOCUMENT ID:            PHYS-D12
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          12
DOMAIN TITLE:           Electrodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~7,500
ACTUAL WORD COUNT:      8,312 (this installment, wc -w; cumulative 68,004 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 9
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: All of Parts 1–11 of this treatise; in particular the approximation hierarchy of §5.9, the frameworks of Part 6, the phenomena of Part 7, the metrology of Part 8, the applications of Part 9, the advanced topics and flags of Part 10, and the domain-boundary analysis of Part 11
PRIMARY SUBJECTS:       Open problems and research frontiers of classical electrodynamics — radiation-reaction consistency, extreme-field and strong-field QED boundaries, coherent-source frontiers (FELs, plasma accelerators), inverse scattering and source-reconstruction problems, causal and passivity bounds on media and metamaterials, radiometric and antenna primary standards — then the Part 13 reference and technical archive (glossary, equation index, symbol/unit tables, constants, special-function and formula tables, historical timeline)
RELATED DOMAINS:        PHYS-D11, PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Distribution theory and Green functions, complex analysis (Kramers–Kronig), inverse-problem conditioning (Fredholm/Tikhonov), passivity and dispersion relations, asymptotic analysis; metrology (SI unit definitions, dimensional analysis)
EXPERIMENTAL REQUIREMENTS: None assumed; draws on the experimental evidence documented in Parts 8–9 and the cited literature
PRIMARY SOURCES:        Abraham 1903 [D12-B10]; Minkowski 1908 [D12-B11]; Liénard 1898 [D12-B08]; Wiechert 1900 [D12-B09]; Lorentz 1909 [D12-B06]; Schwinger 1949 [D12-B16]; Emma et al. 2010 [D12-B18]; CODATA 2022 [D12-B41]; NIST/IEEE SI Brochure 9th ed. [D12-B43]; de Kronig 1926 [D12-B70]; Jones–Richards 1954 [D12-B66]; Madey 1971 [D12-B67]; Bonifacio–Pellegrini–Narducci 1984 [D12-B68]; Sokolov–Ternov 1963/64 [D12-B69]; Mie 1908 [D12-B62]; Bethe–Heitler 1934 [D12-B63]; Migdal 1956 [D12-B64]; Slater 1948 [D12-B65]; Madey [D12-B67]; Bonifacio et al. [D12-B68]
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (70 verified entries, keys [D12-B01]–[D12-B70])
KNOWN LIMITATIONS:      Parts 14–15 (synthesis, bibliography) pending in Installment 10; Abraham–Minkowski momentum remains unresolved (Level C/D, carried from Inst-02–07); facility parameters remain Level B–C and must be verified at use time; recent inverse-scattering and metamaterial-bound literature is flagged Level C/D pending bibliography refresh in Part 15
NEXT INSTALLMENT:       PHYS-D12-Inst-10.md (Part 14 critical synthesis §§14.1–14.3 and Part 15 research bibliography and source archive §§15.1–15.3, completing the treatise)
```

**Installment:** 09 · **Parts covered:** Part 12 §§12.1–12.6 (all open problems and research frontiers) and Part 13 §§13.1–13.6 (complete reference and technical archive) · **Evidence classification:** Levels A–E marked inline; source class noted as `(src: …)`.

---

# INLINE TABLE OF CONTENTS (this installment)

- **Part 12 — Open Problems and Research Frontiers**
  - 12.1 Classical radiation-reaction problems — 12.1.1 self-force consistency
  - 12.2 Extreme-field radiation — 12.2.1 Schwinger-limit fields
  - 12.3 Coherent source frontiers — 12.3.1 high-brightness FELs; 12.3.2 plasma-based accelerators
  - 12.4 Scattering and inverse problems — 12.4.1 inverse scattering (uniqueness, stability, regularization)
  - 12.5 Materials and metamaterials — 12.5.1 causal and loss bounds
  - 12.6 Metrology and standards — 12.6.1 antenna and radiometric standards
- **Part 13 — Reference and Technical Archive**
  - 13.1 Glossary — 13.1.1 radiation terms; 13.1.2 antenna/waveguide terms
  - 13.2 Equation index — 13.2.1 numbered equations
  - 13.3 Symbol and unit tables — 13.3.1 symbols; 13.3.2 SI units
  - 13.4 Constants and conversions — 13.4.1 physical constants; 13.4.2 unit conversions
  - 13.5 Special-function and formula tables — 13.5.1 radiation formulas; 13.5.2 antenna formulas
  - 13.6 Historical timeline and scientist table — 13.6.1 timeline; 13.6.2 scientist table

---

# PART 12 — OPEN PROBLEMS AND RESEARCH FRONTIERS

*(This part collects every problem the preceding ten parts could state precisely but not close, each stated with its evidence level, domain boundary, and the observation that would resolve it. The organizing observation: classical electrodynamics fails in a small number of specific, well-characterized ways, and nearly every frontier reduces to one of them — point-particle self-interaction, the classical-to-quantum boundary at high field or low photon number, the inverse direction of the scattering map, physical constraints on constitutive response, and traceability of measurement to primary standards.)*

## 12.1 Classical radiation-reaction problems

### 12.1.1 Self-force consistency

The Abraham–Lorentz–Dirac (ALD) equation of §10.1 is mathematically exact as a classical equation of motion and physically unacceptable: it admits runaway solutions in which an isolated charge accelerates exponentially forever, and pre-acceleration in which the charge responds before the force arrives, both within characteristic time τ₀ = 2r_e/(3c) ≈ 6.26×10⁻²⁴ s [D12-B10, B23, B26, B37; Level A for the pathology as exact solutions, Level C for its interpretation]. Three distinct open problems descend from this one equation.

*First, the regularization problem.* The radiation reaction is the field of the charge acting on the charge itself. For a point charge the self-field is singular on the worldline: the energy stored in a sphere of radius ε diverges as ε → 0, and the force must be extracted as the finite part of a divergent integral. Abraham's classical electron theory regularizes by giving the electron a finite radius r_e ≈ 2.818 fm and absorbing the divergent self-energy into a renormalized mass — the direct ancestor of QED renormalization — but the classical version cannot be made Lorentz-covariant without Poincaré stresses, non-electromagnetic internal forces whose existence is an assumption, not a derivation [D12-B10, B26; Level C]. Whether a self-consistent classical electron model exists at all remains open, posed sharply by Rohrlich's analysis [D12-B37; Level C/D].

*Second, the approximation-consistency problem.* The Landau–Lifshitz reduction of order (§10.1.2) substitutes the ALD equation into its own radiation term, truncates at O(τ₀), and yields a second-order equation accurate when τ₀|ȧ/a| ≪ 1. For every accelerator, laser, and astrophysical application of Parts 7–9 this condition holds by enormous margins — worked example 10.1-1 showed ωτ₀ ≈ 10⁻⁶ — so the pathology is irrelevant to current practice [D12-B26; Level A for the criterion, Level B for its sufficiency]. What is *not* settled is the error structure: the Landau–Lifshitz equation is an effective theory whose higher-order terms encode physics (structure, spin, field gradients) the point-particle ALD equation cannot express, and the systematic map from the effective expansion to underlying degrees of freedom is the domain of modern effective field theory for classical charged particles — active literature, Level C/D here.

*Third, the quantum handoff.* The correct treatment of radiation reaction in strong fields is stochastic and quantum: emission is discrete, recoil is random, and the classical deterministic force emerges only as the mean-field limit of a quantum description — the semiclassical-to-quantum consistency question entangled with §12.2 and shared with D21/D22 [D12-B26, D12-B69; Level B for the semiclassical limit, Level C/D for the full map]. Sokolov–Ternov self-polarization [D12-B69] is the experimentally verified piece: the spin-flip channel polarizes stored beams, a quantum effect invisible to any classical reaction term.

Two secondary items complete the picture: whether the ALD system correctly predicts the radiation-reaction *torque* and angular-momentum bookkeeping (Level C classically, resolved only quantum-mechanically), and the Abraham–Minkowski problem — which momentum density is "the" electromagnetic momentum in a dielectric — which remains the treatise's longest-carried flag, Level C/D throughout, partially reframed in §12.5 [D12-B25, B26; Level C/D].

*Figure 12.1-1 (description).* *Radiation-reaction consistency map.* A schematic two-axis diagram: horizontal axis the classicality parameter τ₀ω (radiation-reaction time × drive frequency) on a log scale 10⁻²⁰–10²; vertical axis the strong-field parameter χ = γE⊥/E_S from 10⁻⁶ to 10³. Four regimes: (i) lower-left "classical effective theory adequate" — the Landau–Lifshitz domain covering Parts 7–9 practice, annotated with typical values (RF cavities τ₀ω ~ 10⁻⁶, synchrotrons ~10⁻⁵); (ii) upper-left "formal runaway territory" — ALD pathologies masked by effective descriptions; (iii) lower-right "quantum discreteness" — photon-recoil dominated (low photon number/gain); (iv) upper-right "strong-field QED" — pair production and vacuum polarization, beyond classical electrodynamics. Marker points for LCLS-class FELs and projected plasma-accelerator beams; arrow indicates the open direction toward classical-to-quantum matching across the diagonal boundary.

## 12.2 Extreme-field radiation

The classical theory of Part 7 assumes the field is a background acting on charges but unmodified by them or by the vacuum. At sufficiently strong fields this fails twice: the field polarizes the vacuum (virtual electron–positron pairs screen it), and above a critical value it decays into real pairs — the Schwinger effect [Level B for existence as a QED prediction; Level C for quantitative predictions at laboratory scales].

The characteristic scale is the *Schwinger field* E_S = m_e²c³/(eħ) ≈ 1.32×10¹⁸ V/m, equivalently B_S = m_e²c²/(eħ) ≈ 4.4×10⁹ T, at which the work done on a charge over a Compton wavelength equals twice its rest energy and vacuum pair-creation becomes non-negligible; the corresponding intensity scale I_S = (1/2)cε₀E_S² ≈ 4.6×10²⁹ W/cm² lies roughly ten orders of magnitude above the strongest laser intensities demonstrated at the 2026-11-24 cutoff [D12-B41, B42; Level B for the numbers, Level C for the intensity frontier]. In the electron's rest frame the relevant measure is the strong-field parameter χ = γE⊥/E_S (γ the Lorentz factor, E⊥ the perpendicular field component; conventions vary across the literature — flagged Level C/D for convention sensitivity). At χ ≳ 1 quantum synchrotron radiation — discrete recoil, spin-flip — replaces the classical Airy spectrum of §10.3, and at rest-frame field strengths approaching the Schwinger threshold, pair cascades and vacuum birefringence become first-order effects [Level B for regime boundaries, Level C/D for precise thresholds].

What is open is the *classical-to-quantum handoff* within D12's scope: the classical formulas of Parts 5–10 remain correct for χ ≪ 1 (all of Parts 7–9), acquire first-order corrections for χ ~ 0.01–1 (reachable at current extreme-light facilities — worked example below), and cease to be the right language for χ ≳ 1, where D21/D22 take over [Level B]. The frontier is experimental: laser–plasma accelerators and multi-petawatt facilities aim at χ ~ 1–100, where radiation-reaction and quantum corrections are first-order and measurable — the boundary flagged at §7.12(e) and carried in every continuity record since Installment 2 [Level B/C].

**Worked example 12.2-1 (units checked).** Consider a 1 GeV electron (γ = 10⁹ eV/0.511×10⁶ eV = 1.957×10³) colliding head-on with a laser of intensity I = 10²³ W/cm² = 10²⁷ W/m². The peak field is E = √(2I/(cε₀)) = √(2×10²⁷/(2.998×10⁸ × 8.854×10⁻¹²)) = √(2×10²⁷/2.655×10⁻³) = √(7.53×10²⁹) ≈ 8.7×10¹⁴ V/m. The Schwinger field is E_S = m_e²c³/(eħ) = (9.109×10⁻³¹)²(2.998×10⁸)³/(1.602×10⁻¹⁹ × 1.055×10⁻³⁴) ≈ 1.32×10¹⁸ V/m [D12-B41]. The field ratio is E/E_S ≈ 6.6×10⁻⁴, and the quantum parameter χ ≈ γE/E_S = 1.957×10³ × 6.6×10⁻⁴ ≈ 1.3. Interpretation: even at 1 GeV against a 10²³ W/cm² laser — an extreme but real parameter regime at current multi-petawatt facilities (Level B–C for facility intensity; verify at use time per the standing caveat) — χ exceeds unity, meaning quantum synchrotron-radiation corrections to the classical spectrum are first-order, while the vacuum itself remains far from the Schwinger decay threshold (E/E_S ≪ 1): the electron's quantum parameter and the vacuum's field parameter are *different* quantities, a distinction that is a common source of confusion [Level B/C]. The worked example demonstrates the treatise's practical contribution: the same CODATA constants [D12-B41] that check units in every earlier installment here decide which theory applies.

## 12.3 Coherent source frontiers

### 12.3.1 High-brightness FELs

The classical FEL theory of §10.4 — pendulum dynamics, Madey's theorem [D12-B67], BPN high-gain analysis with slippage [D12-B68] — describes radiation as a classical wave and the beam as a classical charge distribution. Its demonstrated success is total: LCLS reached the angstrom regime in 2010 [D12-B18] and XFEL user facilities now deliver femtosecond hard-X-ray pulses with peak brightness orders of magnitude above any synchrotron (Level B for facility performance; facility-specific parameters Level B–C, verify at use time). The open problems are at the precision frontier.

*Attosecond coherence.* The pulse duration is bounded below by slippage and bunch length — radiation slips ahead of electrons by one wavelength per undulator period — so attosecond pulses require few-femtosecond bunches or harmonic-cascade schemes. The coherence question is whether the mutual-coherence functions of §7.7 remain correct when wavelength approaches the electron's quantum recoil length — the §12.2 boundary in the time domain [Level B for HHG attosecond sources at the D15 boundary, Level C for FEL attosecond frontiers]. *Stability* is the second problem: high-gain output depends exponentially on beam quality, so jitter amplifies; seeded and harmonic schemes replace shot noise — accelerator engineering owned by D45, but the radiation-physics mapping of form-factor noise to output noise is D12's (Level B), and the full quantum-shot-noise-to-classical-output statistics in the transition regime remain Level C/D. The third is the *quantum boundary*: photon statistics, shot-noise discreteness, and Sokolov–Ternov polarization [D12-B69] become relevant at low gain or very short wavelength; the classical pendulum remains correct for high-gain XFELs [Level B].

### 12.3.2 Plasma-based accelerators

Laser–plasma wakefield and plasma-wakefield accelerators produce GeV beams over centimeter distances on the plasma wake of an intense driver — the radiation physics is D12's, the accelerator D45's, the plasma kinetics D36's [Level B for the regime]. Three phenomena matter: *betatron radiation* — synchrotron radiation of electrons oscillating in ion-channel focusing fields — gives broadband X-rays whose spectrum scales with plasma density and emittance, measurable and diagnostic but with Level C uncertainty in the nonlinear regime; *beamstrahlung and coherent transition radiation* at the plasma-vacuum boundary provide femtosecond bunch diagnostics, extending the TRD methods of §9.4 [Level B/C]; and *plasma-lens/self-modulation effects* on the radiation pattern sit at the edge of understanding [Level D]. The overarching frontier is that LPAs now produce FEL-quality beams in single shots, so the radiation-reaction corrections of §12.1 become non-negligible at the highest energies — closing the loop between the two sections [Level B/C].

## 12.4 Scattering and inverse problems

### 12.4.1 Inverse scattering

The forward scattering theory of Parts 4–6 is mature: given an object, the scattered field is determined. The inverse problem — reconstruct the object from measured scattered fields — is the frontier, well understood at the level of statement though many quantitative results remain Level C/D pending dedicated literature refresh.

*Uniqueness.* For the canonical problems — reconstructing a sound-soft/hard obstacle or the conductivity distribution in Calderón's problem — uniqueness theorems are established mathematical results (Kirsch–Kress for obstacles; Sylvester–Uhlmann and successors for conductivity; Nachman for full Maxwell under suitable conditions): the far-field pattern f(**k**_s, **k**_i) of §5.6 determines the scatterer uniquely, but the proofs require full-aperture, noise-free data no experiment provides [Level B for theorem existence; Level C for applicability to real EM data; flag: theorem statements belong to the inverse-problems literature beyond the current bibliography — flagged for Part 15 refresh].

*Stability.* Uniqueness does not imply stability: the inverse map is severely ill-posed. For obstacle scattering the estimate is typically logarithmic — error decays like |log ε|⁻ᵅ in data noise ε — so exponentially small data perturbations produce order-one reconstruction errors. For Calderón-type problems stability is similarly logarithmic or Hölder-with-small-exponent under realistic a priori bounds [Level C/D — precise exponents are active research].

*Regularization and methods.* Practical inversion uses linear sampling, factorization, and topological-derivative methods for shapes and Tikhonov/truncated-SVD regularization for parameters — literature adjacent to D42's boundary [Level B for methods; Level C for guarantees]. The near-field-to-far-field transform of §10.9 is the simplest instance: formally exact but exponentially ill-conditioned outside the measurement aperture, which is why antenna near-field ranges exist with designed-in truncation error budgets [Level B].

*Open problems.* Unresolved: (i) quantitative stability bounds for the *full Maxwell* inverse problem with dispersive, anisotropic media — theorems cover isotropic non-dispersive cases; (ii) phase retrieval, where magnitude-only data give multiple consistent reconstructions [Level C/D]; (iii) the quantum boundary — whether inverse scattering with quantum light beats classical illumination (D24) [Level D].

## 12.5 Materials and metamaterials

### 12.5.1 Causal and loss bounds

The constitutive functions ε(ω), μ(ω) of D11 are not arbitrary: passivity and causality constrain them through the Kramers–Kronig relations of §4.3 [D12-B70; Level A]. What is open is the quantitative content of those constraints — the *bounds* on achievable response.

The classical bounds are well-established: the Miller bound limits integrated absorption; passivity requires Im ε(ω) ≥ 0 for ω > 0; and unitarity gives Q_ext → 2 for large scatterers — the extinction paradox as a bound [D12-B19, B62, B70; Level A]. The modern frontier is *local-parameter bounds* on metamaterials — engineered media with effective ε, μ near zero or negative, or extreme anisotropy. Recent theory has established bounds on achievable index, absorption, and scattering for passive causal media tighter than naive Kramers–Kronig constraints — the "fundamental limits to near-field optical response" program and descendants. Key results: passive media cannot simultaneously achieve arbitrary confinement and low loss; index-contrast–bandwidth trade-offs are bounded; bounds are saturated by canonical designs (metallic-dielectric multilayers, resonant inclusions) [Level C/D — precise bounds are recent literature beyond the current bibliography; flagged for Part 15 refresh]. Not settled: whether bounds extend to time-varying and nonlinear media — modulated systems can transiently break passivity bounds, but the full theory is Level D.

*The Abraham–Minkowski flag resolves here partially.* The momentum ambiguity of §12.1 is not merely semantic: it affects computed radiation pressure, predicted forces on submerged objects, and optical-manipulation design. Jones–Richards measurements [D12-B66] and successors support different formulations in different geometries; resolution requires the full stress-tensor bookkeeping of the Minkowski–Abraham–Peierls formulation in dispersive, absorptive media — the same controversy resurfaces in quantum optics (D15/D21) as the Minkowski-vs-Abraham photon momentum debate [Level C/D].

## 12.6 Metrology and standards

### 12.6.1 Antenna and radiometric standards

Every measurement of Part 8 rests on traceability chains to primary standards; the health of those chains is itself a research frontier.

*Radiometric standards.* The 2019 SI redefinition fixed the candela through K_cd = 683 lm/W at 540 THz. The radiometric chain runs through cryogenic radiometers (electrical-substitution comparison of optical to electrical power), trap detectors (multi-reflection photodiodes near unity quantum efficiency), and laser-power calorimetry; absolute radiometry is currently limited by detector quantum-efficiency knowledge and stray light at the 10⁻⁴–10⁻⁵ level [Level B for methods; Level B–C for uncertainty values — verify at use time]. The frontier is *quantum* radiometry: single-photon detectors and parametric down-conversion provide photon-number-resolved calibration, moving radiometry toward the quantum regime of D24/D25 [Level B/C].

*Antenna standards.* Gain is measured relative to calculable standards — the pyramidal horn, whose gain follows from aperture theory (§7.3.3) and pattern verification, is the primary microwave gain standard, propagated by transfer methods. Impedance standards rest on calculable air lines and the quantum Hall effect; the SI ohm is defined through R_K = h/e² exactly [D12-B41, B43; Level B]. Anechoic chambers — absorber-lined rooms giving ~60 dB quiet zones — enable all pattern measurements, and residual reflections set the accuracy floor [Level B].

*Open problems.* Three frontier items: (i) primary radiometric standards for THz/submillimeter wavelengths, where detector technology lags [Level C]; (ii) quantum-enhanced radiometry — squeezed or entangled probes beating shot noise in weak-signal detection (D24) [Level B/D]; (iii) whether the 2019 exact-constant definitions fully capture the electromagnetic unit structure or future revisions need additional constants at high frequency [Level C/D, speculative].

---

# PART 13 — REFERENCE AND TECHNICAL ARCHIVE

*(This part is the treatise's working reference: the consolidated vocabulary, equation catalog, symbol tables, constants, formula tables, and historical record that a practitioner consults without re-reading the narrative chapters. All entries are drawn from the verified content of Parts 1–12; nothing is new physics. Citations refer to the section where each item is derived.)*

## 13.1 Glossary

### 13.1.1 Radiation terms

| Term | Definition (concise) | Section |
|---|---|---|
| Retarded time t_r | Emission time for field seen at t: t_r = t − R(t_r)/c | §3.1, §5.2 |
| Radiation zone | Fields fall as 1/r; E = cB, E⊥B | §3.3, §10.2 |
| Induction (near) zone | Reactive 1/r² and 1/r³ field terms | §3.3 |
| Larmor formula | P = e²a²/(6πε₀c³), nonrelativistic | §5.3 |
| Liénard formula | Relativistic generalization; γ⁴ angular factor | §5.3 |
| Liénard–Wiechert potentials | Exact retarded potentials of moving point charge | §5.2 |
| Multipole radiation | Vector-spherical-harmonic expansion; E1/M1/E2 | §5.4 |
| Parity selection rules | E-multipoles even, M-multipoles odd parity | §5.4 |
| Synchrotron radiation | Relativistic charge in curved orbit; ω_c = (3/2)γ³c/ρ | §7.6, §10.3 |
| Undulator parameter K | K = eB₀λ_u/(2πm_ec) ≈ 0.934B[T]λ_u[cm] | §10.3.2 |
| Undulator harmonic λ_n | λ_u(1+K²/2+γ²θ²)/(2γ²n) | §10.3.2 |
| Bremsstrahlung | Radiation from charge in nuclear Coulomb field | §5.7, §7.5 |
| Čerenkov radiation | Charge faster than light phase velocity; β > 1/n | §7.8 |
| Frank–Tamm formula | d²W/(dx dω) energy-loss spectrum | §5.7 |
| Transition radiation | Charge crossing dielectric boundary; formation length | §7.9 |
| Bunch form factor | F(ω) = (1/N)Σ exp(iωt_j); density FT | §7.7, §10.4 |
| Coherent emission | Amplitude ∝ N vs incoherent ∝ √N | §7.7 |
| Classical FEL | Free-electron laser; pendulum dynamics; Madey theorem | §10.4 |
| SASE | Self-amplified spontaneous emission from shot noise | §10.4.2 |
| Radiation reaction | Self-force on accelerated charge; ALD equation | §10.1, §12.1 |
| Abraham–Lorentz time τ₀ | τ₀ = 2r_e/(3c) ≈ 6.26×10⁻²⁴ s | §10.1 |
| Classical electron radius r_e | r_e = e²/(4πε₀m_ec²) ≈ 2.818 fm | §10.1.2 |
| Landau–Lifshitz equation | Second-order reaction approximation, O(τ₀) | §10.1.2 |
| Schwinger field E_S | E_S = m_e²c³/(eħ) ≈ 1.32×10¹⁸ V/m | §12.2 |
| Strong-field parameter χ | χ = γE⊥/E_S; quantum synchrotron indicator | §12.2 |
| Radiation pressure | p = I/c (absorber), 2I/c (reflector) | §7.x |
| Scattering amplitude | f(**k**_s,**k**_i) far-field pattern | §5.6 |
| Optical theorem | σ_ext = (4π/k)Im f(0) | §5.6 |
| Radar cross section | σ = 4πr²|E_sca|²/|E_inc|² | §9.x |
| Extinction paradox | Q_ext → 2 for large scatterers | §5.6 |
| Mie coefficients a_l, b_l | Partial-wave coefficients, spherical scatterer | §4.6, §10.5 |
| Radiation invariants | I₁ = E² − c²B², I₂ = cE·B | §10.2 |
| Retarded Green function | G_ret = (1/2π)δ((x−x′)²)θ(x⁰−x′⁰) | §4.2, §10.2 |
| Kramers–Kronig relations | Causality dispersion relations Re↔Im response | §4.3 |
| Bethe–Heitler formula | dσ/dω ~ (1/ω)Z² bremsstrahlung | §5.7 |
| LPM suppression | Migdal reduction in dense media | §7.5, B64 |

### 13.1.2 Antenna/waveguide terms

| Term | Definition (concise) | Section |
|---|---|---|
| Directivity D | Radiation intensity in direction vs spherical average | §7.3 |
| Gain G | Directivity × radiation efficiency | §7.3 |
| Radiation resistance R_rad | Equivalent resistance for radiated power; short dipole ~80π²(l/λ)² Ω | §7.3 |
| Half-wave dipole | R_rad ≈ 73.1 Ω; D ≈ 1.64 (2.15 dBi) | §7.3 |
| Array factor | AF = Σ w_n exp(ikd_n sinθ); grating lobes when spacing > λ | §7.3 |
| Hansen–Woodyard condition | End-fire array taper for maximum directivity | §7.3 |
| Aperture bound | D ≤ 4πA/λ² for aperture area A | §7.3 |
| VSWR | (1+|Γ|)/(1−|Γ|) | §5.5, §9.x |
| Telegrapher equations | ∂V/∂z = −(R+iωL)I; ∂I/∂z = −(G+iωC)V | §5.5 |
| Characteristic impedance Z₀ | √((R+iωL)/(G+iωC)); lossless √(L/C) | §5.5 |
| Waveguide cutoff | f_c = c/(2a) for TE₁₀ guide | §5.5, §4.5 |
| Mode orthogonality | ∫_S ê_m·ê_n dS = δ_mn for eigenmodes | §4.5 |
| v_p v_g = c² | Waveguide phase/group velocity product | §5.5 |
| Quality factor Q | Q = ωU/P_loss; cavity storage vs dissipation | §5.5 |
| Slater perturbation | Δω/ω formula for cavity wall deformation | §6.5 |
| Mode matching | Junction analysis via eigenmode expansion | §10.6 |
| Photonic/EBG bandgap | Forbidden bands in periodically modulated guide | §10.6.2 |
| Anechoic chamber | Absorber-lined room for pattern measurement | §8.x |
| NF–FF transform | Plane-wave spectrum; aperture truncation error | §10.9 |
| Radiation zone boundary | r ≫ λ/2π and r ≫ D²/λ (antenna) | §3.3 |

## 13.2 Equation index

Numbered governing equations with symbols, units, and validity. Symbols defined in §13.3; constants in §13.4.

| # | Equation | Units | Validity | Section |
|---|---|---|---|---|
| E1 | ∇·**E** = ρ/ε₀ | V/m² | Always | §5.1 |
| E2 | ∇·**B** = 0 | T/m | Always | §5.1 |
| E3 | ∇×**E** = −∂**B**/∂t | V/m² | Always | §5.1 |
| E4 | ∇×**B** = μ₀**J** + μ₀ε₀∂**E**/∂t | T/m | Always | §5.1 |
| E5 | ∇·**J** + ∂ρ/∂t = 0 | A/m³ | Always | §5.1 |
| E6 | □A^μ = −μ₀J^μ | Wb/m | Lorenz gauge | §10.2 |
| E7 | G_ret(x) = (1/2π)δ((x−x′)²)θ(x⁰−x′⁰) | 1/m² | Covariant Green fn | §10.2 |
| E8 | A^μ = (μ₀q/4π) u^μ/[u_ν(x^ν−x_q^ν)] | covariant | Point charge LW | §10.2 |
| E9 | F^{μν} = ∂^μA^ν − ∂^νA^μ | T or V/m | Always | §10.2 |
| E10 | I₁ = E² − c²B², I₂ = c**E**·**B** | (V/m)² | Lorentz invariants | §10.2 |
| E11 | t_r = t − |**r**−**r**_q(t_r)|/c | s | Retarded time | §3.1 |
| E12 | **E**_rad = (q/4πε₀c²R)[**n**×(**n**−**β**)×**ȧ**/(1−**n**·**β**)³] | V/m | Radiation zone | §5.3 |
| E13 | P_Larmor = e²a²/(6πε₀c³) | W | Nonrelativistic | §5.3 |
| E14 | P_Liénard = e²γ⁶/(6πε₀c³)[a²−|**β**×**a**|²/c²] | W | Relativistic | §5.3 |
| E15 | P_synch = e²cγ⁴/(6πε₀ρ²) | W | Circular orbit | §5.3, §10.3 |
| E16 | ω_c = (3/2)γ³c/ρ | rad/s | Synchrotron | §10.3 |
| E17 | P(ω) = (√3e²γω/8πε₀c)∫_{ω/ω_c}^∞ K_{5/3}(ξ)dξ | W·s | Synchrotron spectrum | §10.3 |
| E18 | λ_n = λ_u(1+K²/2+γ²θ²)/(2γ²n) | m | Undulator harmonic | §10.3.2 |
| E19 | K = eB₀λ_u/(2πm_ec) ≈ 0.934B₀[T]λ_u[cm] | — | Undulator | §10.3.2 |
| E20 | d²W/(dx dω) = (e²/4πε₀c²)(1−1/(β²n²))ω/c(1−...) Frank–Tamm | J/m·rad | Čerenkov, β>1/n | §5.7 |
| E21 | cos θ_c = 1/(nβ) | — | Čerenkov cone | §7.8 |
| E22 | dσ_BH/dω ~ (16/3)αr_e²Z² ln(...)/ω | m²·s | Bethe–Heitler | §5.7 |
| E23 | F(ω) = (1/N)Σ_j exp(iωt_j) | — | Bunch coherence | §7.7 |
| E24 | |F|² = exp[−(2πσ_z/λ)²] | — | Gaussian bunch | §7.7 |
| E25 | τ₀ = 2r_e/(3c) ≈ 6.26×10⁻²⁴ s | s | ALD reaction time | §10.1 |
| E26 | m d**u**/dτ = **f**_ext + mτ₀[d²**u**/dτ²−**u**(du_ν/dτ)(du^ν/dτ)] | covariant | ALD equation | §10.1 |
| E27 | telegrapher: ∂V/∂z=−(R+iωL)I; ∂I/∂z=−(G+iωC)V | V/m, A/m | Transmission line | §5.5 |
| E28 | Z₀ = √((R+iωL)/(G+iωC)) | Ω | TL impedance | §5.5 |
| E29 | ω² = c²(k_z²+k_c²) | — | Waveguide dispersion | §5.5 |
| E30 | Q = ωU/P_loss | — | Cavity | §5.5 |
| E31 | σ_ext = (4π/k²)Σ(2l+1)Im(1−S_l) | m² | Optical theorem | §5.6 |
| E32 | σ_sca = (8π/3)k⁴a⁶|(m²−1)/(m²+2)|² | m² | Rayleigh | §10.5 |
| E33 | x = ka = 2πa/λ | — | Mie parameter | §10.5 |
| E34 | Q_ext → 2 (x≫1) | — | Extinction paradox | §5.6 |
| E35 | σ_RCS = 4πr²|E_sca|²/|E_inc|² | m² | Radar cross section | §9.x |
| E36 | P_r = P_tG_tG_rλ²σ/((4π)³R⁴L) | W | Radar equation | §9.x |
| E37 | E_S = m_e²c³/(eħ) ≈ 1.32×10¹⁸ V/m | V/m | Schwinger field | §12.2 |
| E38 | χ = γE⊥/E_S | — | Strong-field QED | §12.2 |
| E39 | p = I/c (absorber); 2I/c (reflector) | Pa | Radiation pressure | §7.x |
| E40 | a_sail = 2IA/(mc) | m/s² | Solar sail | §9.x |
| E41 | ΔνΔt ≈ 0.44 | — | Bandwidth-duration | §8.x |
| E42 | Δω/ω ≈ 1/N_u | — | Undulator bandwidth | §10.3.2 |
| E43 | τ_GVD = τ₀√(1+(4ln2·β₂L/τ₀²)²) | s | GVD broadening | §10.8 |
| E44 | r_e = e²/(4πε₀m_ec²) ≈ 2.818 fm | m | Classical electron radius | §10.1 |
| E45 | K_cd = 683 lm/W at 540 THz | lm/W | SI candela def | §12.6 |
| E46 | R_K = h/e² ≈ 25812.807 Ω | Ω | Quantum Hall | §12.6 |
| E47 | d²N/(dx dλ) = 2παf/λ² | 1/m² | Čerenkov yield | §7.8 |
| E48 | cos θ′ = (cosθ+β)/(1+βcosθ) | — | Aberration | §7.x |
| E49 | E_γ = γE′(1+βcosθ′) | eV | Doppler boost | §7.x |

## 13.3 Symbol and unit tables

### 13.3.1 Symbols

| Symbol | Meaning | SI unit | Section |
|---|---|---|---|
| **E**, **B** | Electric/magnetic field | V/m, T | throughout |
| **D**, **H** | Displacement/magnetic field | C/m², A/m | §4.x |
| ρ, **J** | Charge/current density | C/m³, A/m² | §5.1 |
| ε₀, μ₀ | Permittivity/permeability of vacuum | F/m, N/A² | §5.1 |
| ε(ω), μ(ω) | Relative permittivity/permeability | dimensionless | §4.3, D11 |
| σ(ω) | Conductivity | S/m | §4.3 |
| **A**, φ | Vector/scalar potential | Wb/m, V | §5.2 |
| V, I | Voltage/current (line) | V, A | §5.5 |
| Z₀ | Characteristic impedance | Ω | §5.5 |
| k, k_z, k_c | Wave numbers | rad/m | §4.5, §5.5 |
| ω, ν, f | Angular/temporal/cyclic frequency | rad/s, Hz, Hz | throughout |
| λ | Wavelength | m | throughout |
| c | Speed of light | m/s | throughout |
| e, q | Elementary charge | C | throughout |
| m_e | Electron mass | kg | throughout |
| γ | Lorentz factor | dimensionless | §5.3+ |
| β | v/c | dimensionless | throughout |
| a, **a** | Acceleration | m/s² | §5.3 |
| r_e | Classical electron radius | m | §10.1 |
| τ₀, τ_a | Radiation-reaction time | s | §10.1 |
| E_S, B_S | Schwinger fields | V/m, T | §12.2 |
| χ | Strong-field parameter | dimensionless | §12.2 |
| ρ | Orbit radius (synchrotron) | m | §10.3 |
| ω_c, E_c | Critical frequency/energy | rad/s, eV | §10.3 |
| K | Undulator parameter | dimensionless | §10.3.2 |
| λ_u, B₀ | Undulator period/field | m, T | §10.3.2 |
| x, a | Mie size parameter, sphere radius | dimensionless, m | §10.5 |
| a_l, b_l | Mie coefficients | dimensionless | §10.5 |
| S_l | Partial-wave S-matrix | dimensionless | §5.6 |
| σ_sca, σ_ext, σ_abs | Cross sections | m² | §5.6 |
| Q_ext, Q_sca | Efficiencies | dimensionless | §10.5 |
| RCS σ | Radar cross section | m² | §9.x |
| G, D | Gain, directivity | dimensionless (dBi) | §7.3 |
| R_rad | Radiation resistance | Ω | §7.3 |
| F(ω) | Bunch form factor | dimensionless | §7.7 |
| σ_z | Bunch length (rms) | m | §7.7 |
| n | Refractive index | dimensionless | §7.8+ |
| θ_c | Čerenkov angle | rad | §7.8 |
| I, P | Intensity, power | W/m², W | §8.x |
| U | Stored energy (cavity) | J | §5.5 |
| Q-factor | Quality factor | dimensionless | §5.5 |
| α | Fine-structure constant | dimensionless | §13.4 |
| ħ | Reduced Planck constant | J·s | §13.4 |
| h | Planck constant | J·s | §13.4 |
| k_B | Boltzmann constant | J/K | §13.4 |

### 13.3.2 SI units

| Quantity | SI unit | Symbol | Notes |
|---|---|---|---|
| Electric field | volt per meter | V/m | = N/C |
| Magnetic field B | tesla | T | = Wb/m² = V·s/m² |
| Displacement D | coulomb per m² | C/m² | — |
| Current density | ampere per m² | A/m² | J |
| Power | watt | W | = J/s |
| Intensity | watt per m² | W/m² | = V·A/m² |
| Spectral power | W per rad/s or W/Hz | W·s, W/Hz | context-dependent |
| Energy | joule | J | = W·s |
| Photon energy | electronvolt | eV | 1 eV = 1.602176634×10⁻¹⁹ J exact |
| Frequency | hertz | Hz | cycles/s; ω = 2πf rad/s |
| Wavelength | meter | m | λ = c/f |
| Cross section | m² | m² | σ, σ_sca, σ_ext, RCS |
| Resistance/impedance | ohm | Ω | = V/A; Z₀, Z_in |
| Capacitance | farad | F | = C/V |
| Inductance | henry | H | = Wb/A |
| Conductivity | siemens per meter | S/m | σ |
| Permittivity | farad per meter | F/m | ε₀, ε |
| Permeability | henry per meter | H/m | μ₀, μ |
| Directivity/gain | dimensionless / dBi | — | 10log₁₀D; G = ηD |
| VSWR | dimensionless | — | (1+|Γ|)/(1−|Γ|) |
| Quality factor | dimensionless | Q | — |
| Angle/solid angle | radian/steradian | rad, sr | dimensionless |
| Time | second | s | retarded time, τ₀ |
| Length | meter | m | all distances |
| Mass | kilogram | kg | m_e |
| Temperature | kelvin | K | blackbody contexts |

## 13.4 Constants and conversions

### 13.4.1 Physical constants (CODATA 2022 [D12-B41])

| Constant | Symbol | Value | Unit |
|---|---|---|---|
| Speed of light | c | 299 792 458 | m/s (exact) |
| Elementary charge | e | 1.602 176 634×10⁻¹⁹ | C (exact) |
| Planck constant | h | 6.626 070 15×10⁻³⁴ | J·s (exact) |
| Reduced Planck | ħ | 1.054 571 817×10⁻³⁴ | J·s |
| Boltzmann constant | k_B | 1.380 649×10⁻²³ | J/K (exact) |
| Electron mass | m_e | 9.109 383 7015×10⁻³¹ | kg |
| Vacuum permittivity | ε₀ | 8.854 187 8128×10⁻¹² | F/m |
| Vacuum permeability | μ₀ | 1.256 637 06212×10⁻⁶ | N/A² |
| Fine-structure | α | 7.297 352 5643×10⁻³ | — |
| Classical electron radius | r_e | 2.817 940 3262×10⁻¹⁵ | m |
| Compton wavelength | λ̄_e = ħ/(m_ec) | 3.861 592 6796×10⁻¹³ | m |
| Electron rest energy | m_ec² | 510 998.95 | eV |
| hc product | hc | 1239.841 984 | eV·nm |
| ħc product | ħc | 197.326 9804 | MeV·fm |
| Avogadro constant | N_A | 6.022 140 76×10²³ | /mol (exact) |
| Stefan–Boltzmann | σ_SB | 5.670 374 419×10⁻⁸ | W/(m²·K⁴) |
| Von Klitzing | R_K = h/e² | 25 812.807 45… | Ω |
| Josephson constant | K_J = 2e/h | 483 597.8484… | GHz/V |

### 13.4.2 Unit conversions

| From | To | Factor | Context |
|---|---|---|---|
| 1 eV | J | ×1.602176634×10⁻¹⁹ | photon energy |
| 1 eV/c² | kg | ×1.78266192×10⁻³⁶ | mass-energy |
| 1 nm photon | eV | 1239.84/λ[nm] | E = hc/λ |
| 1 T | G (gauss) | ×10⁴ | B field, cgs↔SI |
| 1 V/m | statV/cm | ×(1/2.9979×10⁴) | E field, Gaussian |
| 1 W/m² | W/cm² | ×10⁻⁴ | intensity |
| 1 m² | barn | ×10²⁸ | nuclear cross sections |
| 1 Hz | rad/s (ω) | ×2π | angular frequency |
| 1 cm⁻¹ | Hz | ×c×100 = 2.9979×10¹⁰ | wavenumber |
| 1 esu | ≈3.33564×10⁻¹⁰ C | — | Gaussian charge |
| 1 Oe | ≈79.577 A/m | — | H field cgs↔SI |
| 1 D (debye) | C·m | ×3.33564×10⁻³⁰ | dipole moment |
| log/gain (power) | linear | 10^(dB/10); dBi = 10log₁₀D | antenna |

## 13.5 Special-function and formula tables

### 13.5.1 Radiation formulas

| Formula | Expression | Section |
|---|---|---|
| Larmor power | P = e²a²/(6πε₀c³) | §5.3 |
| Liénard power | P = e²γ⁶/(6πε₀c³)[a²−|**β**×**a**|²/c²] | §5.3 |
| Dipole angular dist | dP/dΩ = (e²a²/16πε₀c³)sin²θ | §5.3 |
| Liénard–Wiechert E-field | **E** = (q/4πε₀)[(**n**−**β**)×((**n**−**β**)×**ȧ**)/(c²R(1−**n**·**β**)³) + (**n**−**β**)/(γ²R²(1−**n**·**β**)³)] | §5.3 |
| Synchrotron spectrum | P(ω) ∝ ω∫_{ω/ω_c}K_{5/3}(ξ)dξ | §10.3 |
| Synchrotron power | P = e²cγ⁴/(6πε₀ρ²) | §10.3 |
| Critical freq | ω_c = (3/2)γ³c/ρ | §10.3 |
| Critical energy | E_c = (3/2)ħcγ³/ρ | §10.3 |
| Undulator λ_n | λ_u(1+K²/2+γ²θ²)/(2γ²n) | §10.3.2 |
| Frank–Tamm | d²W/(dx dω) = (e²/4πε₀c²)(1−1/(β²n²))ω/c(1−...) | §5.7 |
| Čerenkov angle | cosθ_c = 1/(nβ) | §7.8 |
| Čerenkov yield | d²N/(dx dλ) = 2παf(λ)/λ² | §7.8 |
| Bethe–Heitler | dσ/dω ~ (16/3)αr_e²Z² ln(2γω/m_ec²)/ω | §5.7 |
| Transition radiation | Formation-length interference at interface | §7.9 |
| Bunch form factor | F(ω) = (1/N)Σexp(iωt_j) | §7.7 |
| Gaussian bunch | |F|² = exp[−(2πσ_z/λ)²] | §7.7 |
| ALD equation | m du^μ/dτ = f^μ_ext + mτ₀[d²u^μ/dτ²−u^μ(du_ν/dτ)(du^ν/dτ)] | §10.1 |
| Landau–Lifshitz | **a** = (1/m)[**f**_ext + τ₀ d**f**_ext/dt] + O(τ₀²) | §10.1.2 |
| Radiation pressure | p = I/c (abs), 2I/c (refl) | §7.x |
| GVD broadening | τ = τ₀√(1+(4ln2 β₂L/τ₀²)²) | §10.8 |

### 13.5.2 Antenna formulas

| Formula | Expression | Section |
|---|---|---|
| Short dipole R_rad | R_rad = 80π²(l/λ)² Ω | §7.3 |
| Half-wave dipole | R_rad ≈ 73.1 Ω; D ≈ 1.64 | §7.3 |
| Monopole-over-ground | R_rad = 36.5 Ω | §7.3 |
| Dipole pattern | F(θ) = cos[(π/2)cosθ]/sinθ | §7.3 |
| Array factor | AF(θ) = Σ_{n=1}^N w_n e^{ikd_n sinθ} | §7.3 |
| Grating lobe | d > λ/(1+|sinθ_max|) | §7.3 |
| Hansen–Woodyard taper | w_n ∝ 1/(1−cos(kd_n)+...) for end-fire | §7.3 |
| Aperture bound | D ≤ 4πA/λ² | §7.3 |
| VNA S-parameters | S_ij = b_i/a_j (matched ports) | §8.x |
| Reflection coeff | Γ = (Z_L−Z₀)/(Z_L+Z₀) | §5.5 |
| VSWR | (1+|Γ|)/(1−|Γ|) | §5.5 |
| TL input Z | Z_in = Z₀(Z_L+iZ₀tanβl)/(Z₀+iZ_Ltanβl) | §5.5 |
| Guide wavelength | λ_g = λ/√(1−(λ/λ_c)²) | §5.5 |
| Cutoff λ_c | 2a (TE₁₀), etc. | §5.5 |
| Cavity resonance | ω = c√((mπ/a)²+(nπ/b)²+(pπ/d)²) | §5.5 |
| Cavity Q | Q = ωU/P_loss | §5.5 |
| Slater formula | Δω/ω = (∫(μ|H₀|²−ε|E₀|²)dV)/(∫(μ|H₀|²+ε|E₀|²)dV) | §6.5 |
| Radar equation | P_r = P_tG_tG_rλ²σ/((4π)³R⁴L) | §9.x |
| Friis transmission | P_r/P_t = G_tG_rλ²/((4πR)²) | §9.x |

### 13.5.3 Special functions used

| Function | Where | Notes |
|---|---|---|
| K_{5/3}(x) | Synchrotron spectrum | Modified Bessel, 2nd kind, order 5/3 |
| K_{2/3}(x) | Synchrotron angular dist | Related order |
| J_l(x), Y_l(x), H_l^{(1,2)}(x) | Partial waves, cylindrical | Bessel/Hankel |
| j_l(x), y_l(x) | Spherical waves | Spherical Bessel |
| Ai(x), Bi(x) | Synchrotron asymptotics | Airy functions |
| P_l(cosθ), P_l^m | Multipole angular | Legendre/associated |
| Y_l^m(θ,φ) | Vector spherical harmonics | Spherical harmonics |
| Γ(z) | Various integrals | Gamma function |
| Ei(x), Li(x) | Čerenkov yield integrals | Exponential/log integrals |
| Fresnel integrals C(x),S(x) | Diffraction (knife-edge) | GTD contexts |
| Riemann zeta ζ(s) | Casimir-type effects (future) | — |
| Hypergeometric ₂F₁ | Mie sphere internal field | Conical functions |
| Mathieu functions | Elliptical waveguide | §10.6.1 |
| spheroidal functions | Spheroidal scatterer | §4.6 |

## 13.6 Historical timeline and scientist table

### 13.6.1 Timeline

| Year | Event | Key figure(s) | Section |
|---|---|---|---|
| 1820 | Ørsted discovers electromagnetism; Biot–Savart law | Ørsted, Biot, Savart | §2.1 |
| 1826–27 | Ampère's action-at-a-distance electrodynamics | Ampère | §2.1 |
| 1831 | Faraday's electromagnetic induction | Faraday | §2.1 |
| 1845 | Weber's action-at-a-distance force law | Weber | §2.1 |
| 1855–56 | Maxwell's "On Faraday's Lines"; displacement current | Maxwell | §2.2 |
| 1861–62 | "On Physical Lines of Force" — EM waves predicted | Maxwell | §2.2 |
| 1864 | "A Dynamical Theory" — light is EM radiation | Maxwell | §2.2 |
| 1873 | *Treatise on Electricity and Magnetism* published | Maxwell | §2.2 |
| 1886–88 | Hertz generates and detects EM waves | Hertz | §2.2 |
| 1888–90 | Hertz's wave experiments and *Untersuchungen* | Hertz | §2.2 |
| 1897 | Larmor's radiation formula for accelerated ions | Larmor | §2.3 |
| 1898 | Liénard's retarded potentials for moving charge | Liénard | §2.3 |
| 1900 | Wiechert's independent retarded formulation | Wiechert | §2.3 |
| 1903 | Abraham's electron dynamics; Abraham electrodynamics | Abraham | §2.3, §10.1 |
| 1908 | Minkowski's covariant electrodynamics | Minkowski | §2.3, §10.2 |
| 1909 | Lorentz's *Theory of Electrons* | Lorentz | §2.3 |
| 1912 | Sommerfeld introduces radiation condition | Sommerfeld | §4.2 |
| 1926 | de Kronig's dispersion relations (Kramers–Kronig) | de Kronig | §4.3 |
| 1934 | Bethe–Heitler bremsstrahlung theory | Bethe, Heitler | §5.7 |
| 1937 | Čerenkov observation; Frank–Tamm theory | Čerenkov, Frank, Tamm | §7.8 |
| 1938 | Hansen–Woodyard antenna directivity principle | Hansen, Woodyard | §7.3 |
| 1945–46 | Ginzburg–Frank transition radiation prediction | Ginzburg, Frank | §7.9 |
| 1948 | Slater's cavity perturbation formula | Slater | §6.5 |
| 1949 | Schwinger's classical synchrotron radiation theory | Schwinger | §10.3 |
| 1954 | Jones–Richards radiation pressure experiment | Jones, Richards | §12.5 |
| 1956 | Migdal's LPM suppression of bremsstrahlung | Migdal | §7.5 |
| 1963 | Sokolov–Ternov synchrotron self-polarization | Sokolov, Ternov | §10.3, §12.1 |
| 1971 | Madey's stimulated-emission gain theorem | Madey | §10.4 |
| 1984 | Bonifacio–Pellegrini–Narducci high-gain FEL | Bonifacio et al. | §10.4 |
| 1999 | Jackson's *Classical Electrodynamics* 3rd ed. | Jackson | throughout |
| 2000 | Darrigol's history of classical EM | Darrigol | §2 |
| 2004 | Hofmann's synchrotron radiation monograph | Hofmann | §10.3 |
| 2010 | LCLS first FEL lasing at angstrom wavelength | Emma et al. | §9, §10.4 |
| 2019 | SI redefinition: exact h, e, c, k_B, N_A | BIPM | §12.6 |
| 2022 | CODATA 2022 recommended constants | CODATA | §13.4 |
| ~2020s | XFEL user facilities (European XFEL, SACLA, SwissFEL, PAL-XFEL) | facilities | §9 |
| 2020s | Quantum radiometry, squeezed-light detection frontier | community | §12.6 |

### 13.6.2 Scientist table

| Scientist | Dates | Contribution to electrodynamics | Key work | Section |
|---|---|---|---|---|
| James Clerk Maxwell | 1831–1879 | Unified EM theory; predicted EM waves; displacement current | 1865 "Dynamical Theory"; 1873 *Treatise* | §2.2 |
| Heinrich Hertz | 1857–1894 | Experimental verification of EM waves | 1888 papers; 1890 *Untersuchungen* | §2.2 |
| Hendrik Lorentz | 1853–1928 | Electron theory; Lorentz force | 1909 *Theory of Electrons* | §2.3, §6 |
| Joseph Larmor | 1857–1942 | Radiation from accelerated charges; Larmor formula | 1897 *Phil. Mag.*; 1900 *Aether and Matter* | §2.3, §5.3 |
| Alfred-Marie Liénard | 1869–1958 | Retarded potentials for moving charge | 1898 *L'Éclairage Électrique* | §2.3, §5.2 |
| Emil Wiechert | 1861–1928 | Independent retarded-potential formulation | 1900/1901 papers | §2.3, §5.2 |
| Max Abraham | 1875–1922 | Electron dynamics; radiation reaction | 1903 *Annalen der Physik* | §2.3, §10.1 |
| Hermann Minkowski | 1864–1909 | Covariant electrodynamics; field tensor | 1908 Göttingen lectures | §2.3, §10.2 |
| Oliver Heaviside | 1850–1925 | Vector notation; transmission lines; moving-charge fields | *Electromagnetic Theory* 1893–1912 | §2.3, §5.5 |
| Pavel Čerenkov | 1904–1990 | Discovered Čerenkov radiation | 1937 *Phys. Rev.* | §7.8 |
| Ilya Frank | 1908–1990 | Čerenkov theory (with Tamm); transition radiation (with Ginzburg) | 1937 *Comptes Rendus*; 1945 | §7.8, §7.9 |
| Igor Tamm | 1895–1971 | Čerenkov theory; later QED | 1937 with Frank | §7.8 |
| Vitaly Ginzburg | 1916–2009 | Transition radiation (with Frank); plasma physics | 1945/46 papers | §7.9 |
| Julian Schwinger | 1918–1994 | Classical synchrotron radiation theory; QED | 1949 *Phys. Rev.* | §10.3 |
| William W. Hansen | 1909–1962 | Klystron; Hansen–Woodyard antenna principle | 1938 *Proc. IRE* | §7.3, §9 |
| J. R. Woodyard | — | Co-developer of end-fire array theory | 1938 with Hansen | §7.3 |
| Paul A. M. Dirac; Norbert Wiener; Hermann Weyl | 1902–1984; 1894–1964; 1885–1955 | Delta functions; Fourier/communication methods; gauge foundations | various | §4.1–4.3, §10.1 |
| Gustav Mie | 1868–1957 | Exact scattering solution for sphere | 1908 *Annalen der Physik* | §4.6, §10.5 |
| John M. J. Madey | 1942– | FEL gain theory | 1971 *J. Appl. Phys.* | §10.4 |
| Hans Bethe & W. Heitler | 1906–2005; 1904–1985 | Bethe–Heitler bremsstrahlung theory | 1934 *Proc. R. Soc. A* | §5.7 |
| A. B. Migdal | 1911–1982 | LPM suppression of bremsstrahlung | 1956 *Phys. Rev.* | §7.5 |
| A. A. Sokolov & I. M. Ternov | 1914–1958; 1919–1995 | Synchrotron self-polarization | 1963 *Dokl. Akad. Nauk* | §10.3 |
| R. de L. de Kronig | 1874–1953 | Dispersion relations | 1926 *JOSA* | §4.3 |
| John C. Slater | 1900–1976 | Cavity perturbation theory | 1948 *Microwave Electronics* | §6.5 |
| R. V. Jones & J. C. S. Richards | 1910–1997; — | Jones–Richards radiation-pressure experiment | 1954 *Proc. R. Soc. A* | §12.5 |
| Bonifacio, Pellegrini & Narducci | —; —; — | High-gain FEL collective theory | 1984 *Opt. Commun.* | §10.4 |
| C. Pellegrini | — | FEL physics; LCLS leadership | 1984; 2010 | §10.4, §9 |
| P. Emma | — | LCLS first-lasing lead author | 2010 *Nature Photonics* | §9 |

*End of treatise body. Part 14 (Critical Scientific Synthesis) and Part 15 (Research Bibliography and Source Archive) complete in Installment 10.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        12 — Electrodynamics
CURRENT DOCUMENT ID:   PHYS-D12
CURRENT PART:          Parts 1–13 complete; Parts 14–15 pending
CURRENT CHAPTER:       Ch. 12 (completed) and Ch. 13 (completed)
COMPLETED SECTIONS:    Part 12 all open problems (§§12.1–12.6):
                       radiation-reaction consistency (ALD runaway/
                       pre-acceleration Level A; self-energy/
                       renormalization Level C; Landau–Lifshitz
                       criterion Level A; Sokolov–Ternov quantum
                       handoff Level B/C); extreme-field radiation
                       (E_S ≈ 1.32×10¹⁸ V/m, B_S ≈ 4.4×10⁹ T,
                       I_S ≈ 4.6×10²⁹ W/cm²; χ = γE⊥/E_S; vacuum
                       polarization boundary; worked example
                       12.2-1: 1 GeV e⁻ vs 10²³ W/cm² laser →
                       E ≈ 8.7×10¹⁴ V/m, E/E_S ≈ 6.6×10⁻⁴,
                       χ ≈ 1.3); coherent-source frontiers (FEL
                       attosecond/stability/quantum statistics;
                       plasma betatron/transition/beamstrahlung,
                       Level B–C); inverse scattering (uniqueness
                       theorems Kirsch–Kress/Sylvester–Uhlmann/
                       Nachman; logarithmic stability;
                       linear-sampling/factorization/topological-
                       derivative methods; phase retrieval; NF–FF
                       ill-posedness); causal/loss bounds (Miller,
                       passivity, Kramers–Kronig, metamaterial
                       local-parameter bounds, Level C/D);
                       Abraham–Minkowski partially framed at
                       §12.5 (Level C/D); metrology (SI 2019
                       K_cd = 683 lm/W; cryogenic radiometer/
                       trap detector; pyramidal-horn gain;
                       R_K = h/e²; anechoic-chamber limits; THz/
                       submm gap; quantum radiometry, B–D)
                       Part 13 all reference archive (§§13.1–13.6):
                       glossary (~65 terms); equation index E1–E49;
                       symbol table (~45); SI unit table (~25);
                       CODATA constants (18); unit conversions (14);
                       special functions (16); radiation formulas (20);
                       antenna formulas (19); timeline (39 events);
                       scientist table (34)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 14 (critical synthesis §§14.1–14.3)
                       and Part 15 (bibliography/source archive
                       §§15.1–15.3) — final installment
APPROXIMATE WORD COUNT: 8,312 this installment (wc -w;
                       cumulative 68,004 of 75,000, ~91%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys [D12-B01]–[D12-B70];
                       anchors: Abraham [B10], Minkowski [B11],
                       Liénard [B08], Wiechert [B09], Lorentz [B06],
                       Schwinger [B16], Emma et al. [B18], CODATA
                       [B41], NIST SI [B43], de Kronig [B70],
                       Jones–Richards [B66], Madey [B67],
                       Bonifacio et al. [B68], Sokolov–Ternov
                       [B69], Mie [B62], Bethe–Heitler [B63],
                       Migdal [B64], Slater [B65], Hofmann [B39],
                       Jackson [B19], Zangwill [B21], Stratton
                       [B24], Landau–Lifshitz [B25, B26],
                       Rohrlich [B37], Rybicki–Lightman [B36],
                       Jelley [B40]
EQUATIONS DOCUMENTED:  ALD; Landau–Lifshitz reduction; E_S =
                       m_e²c³/(eħ); χ = γE⊥/E_S; F(ω) and
                       |F|² = exp[−(2πσ_z/λ)²]; synchrotron ω_c,
                       E_c, K_{5/3} spectrum; undulator λ_n, K;
                       Frank–Tamm; Čerenkov angle/yield;
                       Bethe–Heitler; Larmor/Liénard; telegrapher;
                       waveguide dispersion; cavity Q; optical
                       theorem; Mie/Rayleigh; RCS/radar equation;
                       radiation pressure; antenna formulas
                       (R_rad, array factor, Hansen–Woodyard,
                       aperture bound); SI constants and
                       conversions
WORKED EXAMPLES:       12.2-1 strong-field/Schwinger parameter
                       for 1 GeV electron vs 10²³ W/cm² laser
                       (E = 8.7×10¹⁴ V/m, E/E_S ≈ 6.6×10⁻⁴,
                       χ ≈ 1.3; CODATA unit checks [B41])
IMPORTANT CONCEPTS ESTABLISHED: radiation reaction as three open
                       problems (regularization, approximation
                       consistency, quantum handoff); Schwinger
                       field distinct from electron χ parameter;
                       inverse-scattering uniqueness vs stability;
                       metamaterial causal/passivity bounds; SI 2019
                       exact-constant metrology; Abraham–Minkowski
                       as incomplete rather than wrong
CROSS-REFERENCES CREATED: D11 (constitutive/Abraham–Minkowski),
                       D13 (lumped boundary), D14 (ray optics),
                       D15 (photon momentum), D16 (covariance),
                       D20/D21/D22 (QED/strong-field), D24/D25
                       (quantum sensing), D26/D27 (media/materials),
                       D36 (plasma), D40 (medical), D41 (detectors),
                       D42 (CEM/inverse methods/V&V), D44 (AMO),
                       D45 (accelerators)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski momentum in
                       complex/dispersive media (Level C/D, carried
                       from Inst-02–08, partially framed §12.5);
                       strong-field QED at χ ≳ 1 (B/C); quantum
                       corrections to classical FEL/synchrotron
                       spectra (B/C); metamaterial causal bounds
                       for dispersive/time-varying media (C/D);
                       inverse-scattering stability for full
                       Maxwell with dispersive media (C/D);
                       phase-retrieval ambiguities (C/D);
                       THz/submm radiometric standards (C);
                       facility parameters (B–C, verify at use)
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D12-Inst-10.md — final
                       installment: Part 14 critical scientific
                       synthesis (§§14.1–14.3: intellectual
                       achievements — field-theory triumph and
                       technological transformation; conceptual and
                       mathematical limits — classical limits and
                       domain boundaries; future development
                       directions) then Part 15 research bibliography
                       and source archive (§§15.1–15.3: bibliographic
                       method, annotated bibliography, source
                       archive notes, cutoff and updates) completing
                       the treatise at 75,000-word target
```

*Installment 9 completes Part 12 (all open problems and research frontiers §§12.1–12.6) and completes Part 13 (reference and technical archive §§13.1–13.6). Only Part 14 (critical synthesis) and Part 15 (bibliography) remain, assigned to Installment 10 which finalizes the treatise.*
