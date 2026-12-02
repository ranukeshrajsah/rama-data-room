---
title: "PHYS-D33 COSMOLOGY — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D33-cosmology/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D33-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "85,000 words (~10 installments)"
blueprint_slot: "Domain 33, Department VII — Astrophysics and Cosmology"
---
# PHYS-D33 COSMOLOGY — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D33-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 85,000 words (~10 installments)
**Blueprint slot:** Domain 33, Department VII — Astrophysics and Cosmology

## 1. Discipline identity

Cosmology is the physics of the universe as a single physical system: its geometry, composition, expansion history, thermal evolution, and the origin and fate of all structure within it. It applies general relativity and statistical/quantum field theory at the largest accessible scales, and it is simultaneously the most data-rich and most assumption-dependent branch of fundamental physics: nearly every cosmological inference is a chain of models, each flagged with its epistemic status.

Cosmology is the observational backbone of modern fundamental physics. It is where the Standard Model of cosmology (ΛCDM) confronts the Standard Model of particle physics (neutrino masses, baryon asymmetry, dark-matter candidates), where inflation theory meets quantum field theory, and where the two greatest empirical tensions of contemporary physics — the Hubble constant and the structure-amplitude (S₈) discrepancies — are being fought out.

## 2. Scope

**In scope:** the FLRW metric and the Friedmann equations including curvature, radiation, matter, and vacuum energy; kinematics — redshift, comoving/proper distance, luminosity/angle distances, horizons, lookback time; the thermal history of the universe (reheating boundary, Big Bang nucleosynthesis, recombination and photon decoupling, reionization); CMB physics at the level of what cosmology needs (blackbody spectrum, anisotropy sources, polarization, acoustic peaks — instrument/foreground detail deferred); linear perturbation theory and structure formation (Boltzmann hierarchy at survey level, transfer functions, halo mass functions at phenomenological level, N-body methods at conceptual level); inflation at the level of model-space overview — slow-roll, perturbation spectra, reheating — with model-space detail deferred to D48; dark energy as Λ, quintessence, and parameterizations; dark-matter evidence and candidate *overview* (model detail → D48); observational probes — CMB, BAO, Type Ia supernovae, weak lensing, Lyman-α forest, 21-cm, gravitational-wave standard sirens (GW detection science → D35); the H₀ and S₈ tensions; early-universe alternatives to inflation; the fate-of-the-universe scenarios; and a flagged Level D/E treatment of multiverse and speculative cosmology.

**Out of scope (deferred):**
- The Einstein field equations, Riemannian geometry, exact solutions, Newtonian limit, classical GR tests → **D17** (authoritative). D33 assumes the FLRW metric and Friedmann equations as derived in D17 and cites them.
- Special-relativistic kinematics and dynamics → **D16**. Cosmological redshift is treated as a GR/Doppler-scale phenomenon owned here.
- Stellar physics, stellar nucleosynthesis detail, supernova physics (progenitors, explosions) → **D32**; galaxy formation detail and ISM physics → **D31**. D33 uses their *outputs* (metals, feedback, baryon budgets) as inputs.
- Black hole physics (formation channels, horizons, thermodynamics, AGN engines) → **D34**; supermassive black holes enter only as cosmological probes/constraints.
- Gravitational-wave detection, waveform science, interferometry, post-Newtonian theory, alternative-gravity tests → **D35**. D33 uses standard sirens and the CMB-in-GW background only as cosmological probes.
- Inflationary model space (specific potentials, eternal inflation, swampland, reheating mechanisms, axion/curvaton dynamics), dark-matter particle candidates and detection methods, dark-energy microphysics and modified-gravity theories → **D48** (authoritative home for the dark sector). D33 owns the *cosmological consequences* and parameter constraints; D48 owns the particle/field-theory machinery.
- Quantum field theory formalism (canonical quantization, path integrals, renormalization) → **D21**; cosmological perturbation theory uses QFT at statement level.
- Quantum gravity and the Planck-era completion (bounce models beyond survey level, loop quantum cosmology detail) → **D46**; string-theory cosmology → **D47**.
- Astrophysical observations of individual objects (galaxy surveys' astrophysics, cluster physics detail, reionization sources) → **D31**.

## 3. Branch/subdiscipline map

1. Foundations: FLRW metric, Friedmann equations, cosmological parameters (Ω_m, Ω_Λ, H₀, n_s, A_s)
2. Kinematics: redshift, distances, horizons, age, lookback
3. Thermal history: radiation era, matter era, Λ era; BBN; recombination; reionization
4. CMB: spectrum, anisotropies, polarization, acoustic physics, foregrounds (conceptual)
5. Primordial perturbations: quantum origin, power spectra, transfer functions
6. Structure formation: linear growth, halo mass function, N-body simulations, baryonic feedback
7. Inflation: slow-roll, observables, reheating — model space → D48
8. Dark energy: Λ, quintessence, parameterizations (w₀wₐ), modified-gravity pointers → D48
9. Dark matter: evidence chain, candidates overview (detail → D48)
10. Observational probes: CMB experiments, BAO, SNe Ia, weak lensing, Lyman-α, 21-cm, standard sirens, CMB lensing
11. Tensions: H₀ (SH0ES vs Planck), S₈, other emerging discrepancies
12. Alternatives: bouncing/ekpyrotic, string gas, varying constants, MOND-cosmology pointers → D48/D49
13. Fate of the universe: Big Freeze, Big Rip, Big Crunch, vacuum decay
14. Speculative frontier: multiverse, anthropic reasoning — Level D/E
15. Numerical/computational infrastructure: Boltzmann codes (CLASS/CAMB), N-body codes, emulators

## 4. Mathematical prerequisites (as consumed)

From prerequisites (per Blueprint §5, §8): **D01** supplies Newtonian gravity (spherical collapse, Jeans analysis, virial theorem) and celestial mechanics; **D03** supplies PDE/ODE theory, special functions (spherical Bessel, hypergeometric, Gamma functions), asymptotics, Green's functions; **D07** supplies statistical mechanics, kinetic theory, Boltzmann equation formalism; **D16** supplies special relativity and relativistic thermodynamics of radiation; **D17** supplies the Einstein field equations, FLRW metric, and Friedmann equations (the starting point of this treatise); **D20/D21** supply quantum fluctuations and QFT machinery at statement level; **D31** supplies the astrophysical inputs (stellar yields, reionization sources, cluster physics); **D32** supplies nucleosynthesis and stellar physics; **D35** supplies GW-standard-siren methodology; **D42** supplies numerical methods for Boltzmann/N-body integration.

## 5. Notation conventions (fixed for this treatise)

- Spacetime metric signature (−,+,+,+) inherited from D17. FLRW line element: ds² = −c²dt² + a²(t)[dr²/(1−kr²) + r²dΩ²]; conformal time η with dt = a dη used where perturbation theory requires it.
- Units: c = 1 in equations unless restored; distances in Mpc (not h⁻¹ Mpc) with h = H₀/100 km s⁻¹ Mpc⁻¹ stated per result; masses in M⊙ or Mpc in geometrized units where flagged.
- Critical density ρ_c = 3H²/8πG; density parameters Ω_i ≡ ρ_i/ρ_c; equation-of-state w ≡ p/ρ.
- Hubble parameter H(t) = ȧ/a; present value H₀ (Hubble constant) vs H(z) (Hubble parameter).
- Redshift 1+z = a₀/a; scale factor normalized a₀ = 1.
- Power spectra P(k) with primordial curvature spectrum P_R(k) = A_s(k/k_*)^(n_s−1); scalar index n_s, tensor-to-scalar r.
- Comoving coordinates flagged with subscript or explicit statement; angular diameter distance d_A, luminosity distance d_L = (1+z)²d_A.
- Epistemic tags: Level A (established/observed), B (strongly supported), C (partial), D (speculative theory), E (highly speculative); source class per STANDARDS_ADDENDUM S2.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D16 Special Relativity | Owns Lorentz kinematics and SR radiation thermodynamics; D33 cites. Cosmological redshift and relativistic Boltzmann at FRW level are owned here. |
| D17 General Relativity | Owns field equations, geometry, exact solutions incl. FLRW metric derivation and Friedmann first integrals; D33 owns all cosmological *applications* — dynamics, perturbations, thermal history, observations. |
| D31 Astrophysics | Owns galaxies, ISM, AGN, multi-messenger astronomy; D33 consumes their baryonic outputs and treats them as cosmological probes/tracers only at the level needed for parameter inference. |
| D32 Stellar Physics | Owns stellar structure/evolution/nucleosynthesis; D33 owns Big Bang nucleosynthesis and Population-III/reionization *context* — stellar yields are inputs. |
| D34 Black Holes | Owns BH physics; D33 notes BH seeds and early-BH constraints as cosmological inputs only. |
| D35 Gravitational Physics & GW | Owns GW detection science, waveform modeling, standard-siren method detail; D33 owns the cosmological inference from standard sirens and the stochastic GW background as a probe. |
| D46 Quantum Gravity | Owns Planck-scale completion; D33 notes bounce/LQC programs at survey level (Level D) and defers. |
| D47 String Theory | Owns string cosmology, brane-world models detail; D33 surveys landscape/multiverse implications at Level D/E only. |
| D48 Dark Sector | Owns DM particle candidates/detection and DE microphysics/modified gravity; D33 owns the cosmological evidence chain and parameter constraints that motivate them. **The sharpest boundary in the corpus** — see §7. |
| D49 Nonlinear Dynamics | Owns chaos theory; D33 notes structure-formation nonlinearity only phenomenologically. |
| D42 Computational Physics | Owns numerical method foundations; D33 documents the cosmology-specific codes (CAMB/CLASS, Gadget, 21cmFAST) as infrastructure. |

## 7. The D33–D48 boundary (critical)

D33 and D48 share a frontier: dark matter and dark energy are *both* cosmological phenomena (D33) and *particle/field-theory problems* (D48). Ruling:

- **D33 owns:** the evidence for non-baryonic dark matter (rotation curves → D31 input, CMB acoustic physics, structure formation requirements, BBN baryon budget); the evidence for dark energy (acceleration, distance–redshift, growth suppression); all ΛCDM parameter constraints; phenomenological parameterizations (w(z), Σm_ν, N_eff); tensions (H₀, S₈) as cosmological discrepancies.
- **D48 owns:** particle candidates (WIMPs, axions, sterile neutrinos, primordial black holes, self-interacting DM), detection methods (direct/indirect/production), dark-energy microphysics (quintessence potentials, phantom, k-essence, coupled DE), modified-gravity theories (f(R), DGP, scalar-tensor, MOND-cosmology), swampland constraints on inflation/de Sitter.
- **Cross-referencing rule:** D33 Part on inflation gives slow-roll and observable spectra; D48 owns the potential/model space. D33 Part on dark energy gives the background/perturbation phenomenology and parameterizations; D48 owns field theories and gravity modifications.

## 8. Historical spine (verified anchors)

- 1917: Einstein's static cosmology with Λ (*Sitzungsberichte* 1917).
- 1922–24: Friedmann's expanding solutions (initially rejected by Einstein; corrected 1923); Lemaître's 1927 primeval-atom paper (English translation 1931, MNRAS 91, 483–490).
- 1929: Hubble's distance–redshift relation (PNAS 15, 168–173); Slipher's redshifts (1912–1917); earlier velocity–distance hints (de Sitter 1917, Wirtz 1918, Lundmark 1924).
- 1931: Lemaître's "hypothesis of the primeval atom"; Tolman's thermodynamic cosmology.
- 1948: Alpher–Bethe–Gamow BBN paper (Phys. Rev. 73, 803); Gamow's neutron-capture chain; Hayashi/Penzias role in CMB prediction (Alpher & Herman 1948/1950; Dicke et al. 1965 prediction).
- 1965: Penzias & Wilson CMB detection (ApJ 142, 419–421); Dicke, Peebles, Roll & Wilkinson interpretation (ApJ 142, 414–419).
- 1967: Peebles & Yu, Sunyaev & Zeldovich — CMB anisotropy predictions; Sachs–Wolfe (1967).
- 1970s: Weinberg's graviton-free BBN precision; Peierls; Zel'dovich pancakes; Press–Schechter (1974); cosmic string structure formation (Vilenkin).
- 1980–83: Guth's inflation (Phys. Rev. D 23, 347, 1981); Linde chaotic inflation (1983); Albrecht & Steinhardt new inflation (1982); Starobinsky (1980).
- 1992: COBE DMR anisotropy detection (Smoot et al., ApJ 396, L1–L5) — Level A landmark.
- 1998: Supernova Cosmology Project (Riess et al., AJ 116, 1009; Perlmutter et al., ApJ 517, 565) + High-z Team (Schmidt et al.) — accelerating expansion, 2011 Nobel (Perlmutter, Schmidt, Riess).
- 2000s: WMAP (2001–2013) precision cosmology; SDSS/BOSS BAO; Planck (2009–2018) definitive CMB.
- 2010s: DES, KiDS, HSC weak lensing; eBOSS Lyα BAO; LIGO standard sirens (GW170817, 2017); Pantheon+ SNe; SH0ES H₀ measurements (Riess et al. 2016–2022).
- 2019–2026: Planck legacy; ACT/SPT ground CMB; Simons Observatory, CMB-S4, LiteBIRD, Euclid, Rubin/LSST, Roman — the Stage-IV survey era.

## 9. Landmark evidence (D33-owned)

- COBE DMR temperature anisotropy (ΔT/T ~ 10⁻⁵) — Level A, 1992.
- CMB acoustic peak structure → Ω_b h², Ω_m h², n_s, τ precision — Planck 2018 — Level A.
- SNe Ia dimming → Ω_Λ ≈ 0.7 — Level A, 1998–present.
- BAO standard-ruler measurements across z ~ 0.1–2.4 — Level A.
- Weak-lensing cosmic shear (DES, KiDS, HSC, DES Y3) — Level A measurements; S₈ tension — Level B for the discrepancy itself.
- BBN light-element abundances → Ω_b h² ≈ 0.022 — Level A.
- Lyman-α forest BAO and flux power → small-scale structure — Level A/B.
- 21-cm: EDGES absorption feature (2018) — contested, Level C/D; cosmic dawn program ongoing.
- GW170817 standard siren → H₀ ≈ 70 km/s/Mpc (wide error) — Level B.
- H₀ tension: Planck 67.4 ± 0.5 vs SH0ES 73.0–73.4 ± ~1 — Level A for both measurements, Level B for the discrepancy significance (>5σ claimed, systematics debated).

## 10. Open problems (seed list for Part 12)

- Nature of dark energy: Λ vs dynamical field vs modified gravity — is w ≠ −1 at any redshift?
- Nature of dark matter: particle vs primordial black holes vs modified gravity — no direct detection after decades.
- Hubble tension: new physics (early dark energy, extra relativistic species) vs unrecognized systematics.
- S₈/σ₈ tension: baryonic feedback vs modified gravity vs systematics.
- Hubble-flow distance-ladder calibration; SNe Ia standardization systematics.
- Inflationary model selection: single-field plateau vs alternatives; B-mode polarization non-detection constrains r.
- Reionization history and sources; 21-cm anomalies.
- Baryon asymmetry of the universe (baryogenesis/leptogenesis — connects D22/D48).
- Neutrino mass and N_eff constraints; sterile neutrinos.
- The cosmological constant problem proper (→ D17/D48; stated here as motivation).
- Cosmic variance and fundamental limits of cosmology (how much of ΛCDM is measurable in principle?).

## 11. Known pitfalls to avoid

- **Conflation errors:** "dark energy" ≠ "dark matter"; Ω_m includes baryons+DM; Ω_Λ ≠ Ω_k; h-dependence of quoted parameters (h⁻¹ Mpc vs Mpc).
- **Distance errors:** d_L = (1+z)²d_A in FLRW; Etherington relation; K-corrections for SNe.
- **BBN:** neutron-proton freeze-out ~1 MeV; D/H and ⁴He are the cleanest baryometers; lithium problem (Spite plateau, factor ~3 discrepancy — Level A observation, unresolved).
- **CMB:** acoustic peaks are *not* simply density maxima; peak positions encode geometry; polarization E/B decomposition; foregrounds (dust, synchrotron) dominate at small scales.
- **Structure formation:** Press–Schechter is a fitting form with known biases; halo mass function calibration (Tinker, Sheth–Tormen) vs simulation; baryonic feedback can mimic S₈ shifts.
- **Inflation:** "predictions" of inflation are model-dependent; eternal inflation/measure problem unresolved (Level D); trans-Planckian problem.
- **Tensions:** do not declare H₀ resolved or crisis prematurely; both measurement chains have been stress-tested; present statistical and systematic cases fairly.
- **Redshift:** cosmological redshift is metric expansion, not a Doppler shift in the SR sense; peculiar velocities add a Doppler component at low z.
- **Age/H₀ degeneracy:** lookback-time and distance measurements are model-dependent; quote assumptions.
- **Neutrinos:** massive neutrinos suppress small-scale power and shift parameter inferences; cannot be ignored in Stage-IV analyses.
- **Multiverse/anthropic:** must be flagged Level D/E explicitly; never presented as established physics.
- **Sign conventions:** deceleration parameter q₀ sign; w = p/ρ with ρ including rest mass; "dark radiation" ΔN_eff conventions.

## 12. Epistemic classification of core claims

- Level A: FLRW metric & Friedmann equations (as GR solutions); Hubble expansion; CMB blackbody + acoustic peaks; BBN abundances; SNe Ia dimming; BAO; weak lensing detections; ΛCDM as best-fit model; H₀ and S₈ measurements (as measurements).
- Level B: ΛCDM parameter values (model-dependent); inflation as paradigm (strong but not unique); dark matter particle hypothesis; dark energy as smooth component; standard-siren H₀.
- Level C: specific inflation models; specific DM candidates; baryonic-feedback explanations of S₈; early-dark-energy H₀ solutions; EDGES detection interpretation.
- Level D: multiverse, anthropic selection, cyclic/ekpyrotic models, string-gas cosmology, varying constants, bounce models.
- Level E: speculative teleological or metaphysical cosmologies; flagged or excluded.

## 13. Completion criteria

All 15 parts developed at ~85,000 words; ~10 installments; `audit/PHYS-D33_AUDIT.md` executed per STANDARDS_ADDENDUM S4 before status COMPLETE; bibliography entries verified against real sources (no fabricated identifiers); boundary table (Part 11) complete against D16/D17/D31/D32/D34/D35/D46/D47/D48; Level D/E sections explicitly flagged.
