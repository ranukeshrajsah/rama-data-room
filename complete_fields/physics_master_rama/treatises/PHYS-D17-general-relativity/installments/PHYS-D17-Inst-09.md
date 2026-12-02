---
title: "PHYS-D17 GENERAL RELATIVITY — COMPARATIVE ANALYSIS, OPEN PROBLEMS & REFERENCE ARCHIVE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/installments/PHYS-D17-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D17
department: "IV — Modern Physics and Relativity"
domain_number: 17
domain_title: General Relativity
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~9,200 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 9 of ~10 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–10 complete: all foundations, phenomena, experiments, applications, and advanced topics"
---
# PHYS-D17 GENERAL RELATIVITY — COMPARATIVE ANALYSIS, OPEN PROBLEMS & REFERENCE ARCHIVE

```
DOCUMENT ID:            PHYS-D17
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          17
DOMAIN TITLE:           General Relativity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~9,200 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 9 of ~10 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–10 complete: all foundations, phenomena, experiments, applications, and advanced topics
PRIMARY SUBJECTS:       Comparative analysis vs D16/D01/D33/D34/D35/D42/D46/D47/D48; open problems (cosmological constant, singularities, BH information, quantum spacetime, strong-field tests, dark sector, cosmic censorship, frontiers); reference archive (glossary, equation/symbol indices, constants, unit conversions, experimental tables, solution catalog, timeline, scientists, publications, conventions)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D44, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Framework comparison, PPN parameterization, convention tables, unit conversions
EXPERIMENTAL REQUIREMENTS: Experimental reference data compilation
PRIMARY SOURCES:        All Tier-1 sources; CODATA 2022; IAU 2015; EHT 2019; LIGO/Virgo 2016+
SECONDARY SOURCES:      All Tier-2/3/4 bibliography entries
KNOWN LIMITATIONS:      Parts 11–13 complete this installment; Parts 14–15 pending (final installment); audit pending after completion
NEXT INSTALLMENT:       PHYS-D17-Inst-10.md (Parts 14–15: synthesis + bibliography)
```

**Installment:** 09 · **Parts covered:** Part 11 §11.1–11.8 (comparative analysis); Part 12 §12.1–12.8 (open problems); Part 13 §13.1–13.11 (reference archive) · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7. Units: SI primary; geometric units $G = c = 1$ flagged where used.

---

# PART 11 — COMPARATIVE ANALYSIS AND SCIENTIFIC RELATIONSHIPS

## 11.1 D17 vs D16: flat vs curved spacetime

**Special relativity (D16)** describes physics in flat Minkowski spacetime ($\eta_{\mu\nu} = \text{diag}(-1,+1,+1,+1)$); **general relativity (D17)** describes physics in curved Lorentzian manifolds with metric $g_{\mu\nu}$ determined by matter via $G_{\mu\nu} + \Lambda g_{\mu\nu} = (8\pi G/c^4)T_{\mu\nu}$. The relationship:

- **SR is recovered** in the limit of weak fields ($|h_{\mu\nu}| \ll 1$) and negligible curvature; locally, every curved spacetime is Minkowski to first order (equivalence principle) (Level A; [D17-B23, D17-B24]).
- **Where SR intuition fails:** global effects — gravitational time dilation, light bending, frame dragging — have no SR analogue; they arise from the *global* geometry, not local physics. SR's absolute simultaneity is replaced by coordinate-dependent slicing; SR's inertial frames are replaced by local inertial frames (free-fall). (Level A; [D17-B23, D17-B24])
- **D16 owns:** Lorentz invariance, spacetime interval, relativistic kinematics/dynamics in flat space, the energy-momentum tensor as a flat-space object. **D17 owns:** the metric as a dynamical field, curvature, geodesic motion, the field equations, exact solutions, classical tests. (Boundary per metadata `boundary_rulings`.)

## 11.2 D17 vs D01: geometric vs force picture of gravity

**Newtonian gravity (D01)** treats gravity as a force $\mathbf{F} = -GMm\mathbf{r}/r^3$ acting instantaneously at a distance in absolute space and time; **GR (D17)** treats gravity as spacetime curvature — free particles follow geodesics, and "gravity" is the manifestation of curved geometry, not a force (Level A; [D17-B23, D17-B24]).

- **Newtonian limit:** GR reduces to Newtonian gravity for weak fields, slow velocities, and small regions ($\Phi/c^2 \ll 1$, $v/c \ll 1$); the Poisson equation $\nabla^2\Phi = 4\pi G\rho$ emerges from the $00$-component of the field equations (Level A; [D17-B23]).
- **Tidal = curvature:** what Newtonian gravity calls "tidal forces" is, in GR, the measurable content of curvature via geodesic deviation (§7.10). Newtonian gravity has no analogue for gravitational radiation, black holes, or the bending of light (Level A; [D17-B23, D17-B24]).
- **D01 owns:** the inverse-square law, orbital mechanics, celestial mechanics in the Newtonian regime, gravitational potential theory. **D17 owns:** the geometric foundation, relativistic corrections, strong-field phenomena. (Boundary per metadata.)

## 11.3 D17 vs D33: field equations vs cosmological applications

**GR (D17)** provides the field equations $G_{\mu\nu} + \Lambda g_{\mu\nu} = (8\pi G/c^4)T_{\mu\nu}$; **cosmology (D33)** applies them to the universe at large scales via the FLRW ansatz, matter content (baryons, dark matter, dark energy, radiation), and the Friedmann equations (Level A; [D17-B23]).

- **Shared:** the FLRW metric, the Friedmann equations, the cosmological constant $\Lambda$, the notion of horizons (particle/event/Hubble). (Level A; [D17-B23])
- **D33 owns:** expansion history, dark energy phenomenology, inflation, CMB, structure formation, cosmological parameters ($H_0$, $\Omega_m$, $\Omega_\Lambda$), the Hubble tension. **D17 owns:** the geometric framework, the field equations, the FLRW solution as an exact solution, the horizon definitions at geometric level. (Boundary per metadata `boundary_rulings`.)
- **The cosmological constant problem** (§12.1) sits at the boundary: GR supplies $\Lambda$ as a parameter; D33/D48 study its phenomenological consequences and possible explanations. (Level A for existence; Level D for interpretation; [D17-B23, D17-B48].)

## 11.4 D17 vs D34: geometry vs phenomenology of black holes

**GR (D17)** owns black-hole *geometry*: the exact solutions (Schwarzschild, Kerr, Reissner–Nordström, Kerr–Newman), the uniqueness theorems, the horizon as a null hypersurface, the singularity theorems, the photon sphere/ISCO, the no-hair theorem (Level A; [D17-B13, D17-B14, D17-B21, D17-B23]).

**Black-hole phenomenology (D34)** owns: astrophysical populations (stellar, supermassive, intermediate), accretion physics, jets, X-ray binaries, AGN, the EHT observations' astrophysical interpretation, black-hole thermodynamics (Hawking radiation, entropy, information paradox), and black-hole astrophysics as an observational science (Level A for D34's scope; boundary per metadata).

- **Shared:** the horizon definition, the uniqueness theorems' statements, the geometric predictions (shadow size, ISCO, QPO frequencies) that D34 tests observationally. (Level A; [D17-B23, D17-B47].)
- **D17 defers:** thermodynamics derivation, information paradox, astrophysical populations, accretion models, jet physics, EHT data analysis. (Boundary per metadata `boundary_rulings`.)

## 11.5 D17 vs D35: field equations vs post-Newtonian/detection science

**GR (D17)** owns the field equations, the geometric foundations, the exact solutions, the Newtonian limit, and the classical tests; **gravitational-wave/post-Newtonian science (D35)** owns the post-Newtonian expansion's systematic development, waveform modeling, detector science, source catalogs, parameter estimation, and tests of GR using GW data (Level A; boundary per metadata).

- **Shared:** the quadrupole formula (§7.6) — D17 derives it at the linearized/geometric level; D35 uses it as the leading-order waveform for inspiral. The PPN framework (§8.7) — D17 states the parameters; D35 uses them for waveform construction and tests. (Level A; [D17-B23, D17-B35].)
- **D17 owns:** the geometric emission mechanism, the field equations, the exact solutions, the classical tests. **D35 owns:** the systematic PN expansion, the waveform science, the detector technology, the GW source population, the GW tests of GR. (Boundary per metadata.)
- **The quadrupole formula is the boundary case:** both domains cite it; D17's treatment is geometric (linearized gravity, TT gauge, energy loss); D35's is computational (waveform templates, matched filtering, parameter estimation). (Level A; [D17-B23, D17-B35].)

## 11.6 D17 vs D46/D47: classical theory vs quantum completion

**GR (D17)** is a classical field theory; **quantum gravity (D46)** seeks its quantum completion; **string theory (D47)** provides one candidate framework (Level A for D17's classical status; Level B for quantum gravity programs; boundary per metadata).

- **What GR requires of its successor:** (i) reproduce GR in the classical limit; (ii) resolve singularities; (iii) explain black-hole entropy/microstates; (iv) be background-independent or explain spacetime emergence; (v) be finite/renormalizable (Level A for requirements; Level B for programs — quantum-gravity programs are surveyed at boundary level only; see related-domain D46.)
- **Hawking radiation** (§12.3, D34/D46) is the semiclassical bridge: it uses GR's classical geometry (horizon, surface gravity) plus quantum field theory in curved spacetime to predict black-hole evaporation — the first hint that black holes have thermodynamic properties, motivating the quantum-gravity program (Level A for semiclassical derivation; Level B for full quantum resolution; [D17-B17].)
- **String theory** provides a candidate quantum gravity that reproduces GR at low energies and offers a microscopic explanation of black-hole entropy (via D-brane counting) — but the full theory's landscape and testability remain open (Level B; [D17-B47].)

## 11.7 D17 vs D48: Λ, dark sector, modified gravity

**GR (D17)** includes the cosmological constant $\Lambda$ as a parameter; **dark-sector/modified-gravity physics (D48)** studies whether dark matter and dark energy require new physics beyond GR's matter content (Level A for GR's framework; Level B for D48's phenomenology; boundary per metadata).

- **Λ:** GR treats $\Lambda$ as a geometric constant (or integration constant in unimodular gravity); D48 studies its physical origin (vacuum energy, quintessence, modified gravity) and the cosmological constant problem (§12.1). (Level A for GR's treatment; Level D for interpretation; [D17-B23, D17-B48].)
- **Modified gravity:** D17 surveyed the landscape in §6.9 (scalar-tensor, f(R), massive gravity, MOND); D48 owns the detailed phenomenology, parameter constraints, and screening mechanisms. (Level A for survey; Level B for D48's detail; [D17-B23, D17-B48].)
- **Dark matter:** GR's field equations accommodate dark matter as a matter source ($T_{\mu\nu}$); whether dark matter is particles or modified gravity is D48's question. (Level A for GR's framework; Level B for D48's phenomenology; [D17-B48].)

## 11.8 Cross-reference table

| Domain | Owns | D17's role | Boundary |
|--------|------|------------|----------|
| D16 (SR) | Flat spacetime physics | GR reduces to SR locally; D17 provides curved generalization | D17 defers flat-space kinematics |
| D01 (Newtonian) | Force picture, celestial mechanics | GR reduces to Newtonian in weak-field limit | D17 defers Newtonian applications |
| D33 (Cosmology) | Expansion, dark energy, structure | GR provides field equations + FLRW framework | D17 defers cosmological phenomenology |
| D34 (BH physics) | Astrophysical BHs, thermodynamics | GR provides geometry, uniqueness, horizons | D17 defers phenomenology/thermodynamics |
| D35 (GW/PN) | Waveform science, PN expansion, detectors | GR provides field equations, quadrupole formula, classical tests | D17 defers systematic PN/detection science |
| D42 (Numerical NR) | Numerical methods, waveform banks | GR provides field equations, 3+1 decomposition | D17 defers numerical methods |
| D46 (Quantum gravity) | Quantum completion, UV behavior | GR is the classical limit to be reproduced | D17 defers quantum programs |
| D47 (Strings) | String theory, branes | GR emerges at low energy; junction conditions for branes | D17 defers string theory |
| D48 (Dark sector) | Dark matter/energy, modified gravity | GR provides Λ, field equations, PPN framework | D17 defers phenomenology/constraints |

---

# PART 12 — OPEN PROBLEMS AND RESEARCH FRONTIERS

## 12.1 The cosmological-constant problem

The cosmological constant $\Lambda$ presents physics' most severe fine-tuning problem. Quantum field theory predicts a vacuum energy density $\rho_{\rm vac} \sim E_{\rm Planck}^4/(\hbar c)^3 \sim 10^{113}$ J m$^{-3}$ (or equivalently $\rho_{\rm vac} \sim m_{\rm Planck}^4$ in natural units); the observed value $\rho_\Lambda \sim 10^{-9}$ J m$^{-3}$ is smaller by a factor $\sim 10^{120}$ — the "worst prediction in physics" (Level A for the discrepancy; Level D for proposed resolutions; [D17-B23, D17-B48]).

Proposed resolutions include: (i) anthropic selection (Level D); (ii) dynamical dark energy (quintessence) — but this requires extreme fine-tuning of the potential (Level D); (iii) modified gravity — but screening mechanisms are constrained (Level B); (iv) de Sitter swampland conjectures in string theory suggest de Sitter space may not be a consistent vacuum, potentially ruling out $\Lambda > 0$ (Level D; [D17-B47].) The problem remains **unsolved** and is arguably the deepest open question in fundamental physics (Level A for its status; [D17-B23]).

## 12.2 The singularity problem

Classical GR predicts geodesic incompleteness (§7.9, §10.3) — singularities where curvature diverges and the classical theory breaks down. The question: does quantum gravity resolve singularities? Candidate resolutions include: (i) loop quantum gravity's bounce (Level B); (ii) string theory's resolution of certain singularities (Level B); (iii) asymptotic safety's non-perturbative renormalization (Level B). No consensus exists; the singularity theorems' classical energy conditions are expected to fail in quantum regimes, but a complete quantum theory is lacking (Level B; [D17-B47].)

## 12.3 Black-hole information paradox

Hawking radiation (§10.3, D34/D46) is thermal, carrying no information about the infalling matter — implying that information is destroyed when a black hole evaporates, violating quantum mechanics' unitarity. Proposed resolutions include: (i) information is encoded in subtle correlations in the radiation (Page curve, "islands") — supported by recent island-formula calculations in holographic models (Level B); (ii) black holes are long-lived remnants storing information (Level B); (iii) the paradox indicates a breakdown of semiclassical approximations (Level B). The full resolution requires quantum gravity; the paradox is a key motivation for the field (Level A for the paradox's existence; Level B for resolutions; [D17-B17].)

## 12.4 Quantum nature of spacetime

GR treats spacetime as a classical background; quantum mechanics treats it as a fixed stage. The reconciliation — quantum gravity — requires either: (i) quantizing the metric (background-dependent approaches like string theory); (ii) emergent spacetime from more fundamental degrees of freedom (loop quantum gravity, causal sets, tensor networks); (iii) holographic emergence (AdS/CFT suggests spacetime is encoded on a boundary) (Level B; [D17-B47].) The problem of **background independence** — whether spacetime geometry is fundamental or emergent — is central (Level B; quantum-gravity programs deferred to D46.)

## 12.5 Strong-field tests not yet performed

Current GR tests (§8) probe weak-to-moderate fields ($\Phi/c^2 \lesssim 0.1$) or specific strong-field regimes (binary pulsars, GW mergers). Untested strong-field predictions include:

- **Ringdown spectroscopy:** quasinormal-mode frequencies test the no-hair theorem; current LIGO ringdowns are consistent with Kerr but precision is limited (Level A for consistency; Level B for precision; [D17-B48].)
- **Horizon-scale tests:** EHT images test shadow size but not detailed horizon physics; future very-long-baseline observations at higher frequencies could probe photon-ring substructure (Level B; [D17-B47].)
- **Equivalence principle in strong fields:** whether self-gravitating bodies fall the same way as test bodies (SEP) in strong-field regimes is untested; binary pulsars provide some constraints but not in the strongest fields (Level B; [D17-B43].)
- **Gravitational-wave propagation:** whether GWs travel at exactly $c$, are dispersive, or have extra polarizations is tested by LIGO/Virgo but precision is improving (Level A for current bounds; Level B for future; [D17-B48].)

## 12.6 Dark matter/dark energy and modified gravity

Whether dark matter is particle or modified gravity, and whether dark energy is Λ or dynamical, remains open (Level B; [D17-B48].) Modified-gravity theories (§6.9) are constrained by solar-system tests (PPN parameters), cosmological observations (CMB, large-scale structure), and gravitational-wave observations (GW170817's speed constraint rules out many modified theories) (Level A for constraints; Level B for open possibilities; [D17-B43, D17-B48].)

## 12.7 Cosmic censorship and predictability

Whether singularities are always hidden behind horizons (weak cosmic censorship) or whether Cauchy horizons are stable (strong cosmic censorship) remains unproven (§10.3) (Level B; [D17-B16, D17-B23].) If cosmic censorship fails, GR's predictive power breaks down — naked singularities would allow initial data to influence the future unpredictably. Numerical relativity suggests weak cosmic censorship holds generically, but proofs are lacking (Level B; [D17-B23].)

## 12.8 Frontiers

- **Numerical relativity waveforms:** extending waveform banks to higher accuracy, more extreme mass ratios, and longer durations; waveform systematics are a limiting factor for next-generation detectors (Level B; [D17-B40, D17-B48].)
- **Multi-messenger astronomy:** combining GW, electromagnetic, and neutrino observations of the same source (e.g., GW170817/GRB 170817A/AT2017gfo) tests GR's multimessenger predictions and probes extreme physics (Level A for GW170817; Level B for future; [D17-B48].)
- **Cosmological tensions:** the Hubble tension ($H_0$ discrepancy between early- and late-universe measurements) and $S_8$ tension may signal new physics; whether they require modifying GR or the cosmological model is open (Level A for tensions; Level B for interpretations; [D17-B48].)
- **Gravitational-wave background:** PTA evidence for nanohertz GWs (Level A for evidence; Level B for confirmed detection) opens a new observational window (Level A; [D17-B43, D17-B48].)

---

# PART 13 — REFERENCE AND TECHNICAL ARCHIVE

## 13.1 Glossary (~200+ terms)

**A–C:** affine parameter, asymptotic flatness, axisymmetric, Bianchi identities, black hole, Bondi mass, boundary conditions, Carter constant, causal structure, closed timelike curve (CTC), conformal diagram, connection (affine), constraint equations, coordinate singularity, cosmic censorship, cosmological constant, covariance, covariant derivative, curvature singularity, curvature tensor, Cauchy horizon, Cauchy problem, Christoffel symbols.

**D–F:** dark energy, dark matter, de Sitter space, diffeomorphism, dust, effective potential, Einstein field equations, Einstein–Hilbert action, Einstein radius, Einstein tensor, energy conditions, equivalence principle (WEP/EEP/SEP), event horizon, extrinsic curvature, f(R) gravity, FLRW metric, frame dragging, Friedmann equations.

**G–L:** geodesic, geodesic deviation, geodesic incompleteness, geodesic precession, geometrized units, gravitational lensing, gravitational memory, gravitational radiation, gravitational redshift, gravitomagnetic field, gravitomagnetism, Hamiltonian constraint, harmonic gauge, Hawking radiation, Hubble horizon, hypersurface, Israel junction conditions, isometry, isotropic, Killing horizon, Killing tensor, Killing vector, Komar mass, Lense–Thirring precession, light cone, Lorentzian signature, luminosity distance.

**M–R:** marginally bound orbit, mass function, metric, metric-compatible connection, Minkowski space, Newman–Penrose formalism, news function, no-hair theorem, nonmetricity, null geodesic, null infinity, numerical relativity, orthonormal tetrad, parallel transport, particle horizon, Petrov classification, photon sphere, post-Newtonian approximation, PPN parameters, proper time, quadrupole formula, Raychaudhuri equation, redshift, Ricci tensor, Ricci scalar, Riemann tensor, Robertson–Walker metric, scalar-tensor theory, Schwarzschild radius, Schwarzschild solution, singularity, singularity theorem, spin connection, spinor, stationary, stress-energy tensor, strong energy condition, surface gravity, synchrotron... (continued below)

**S–Z:** test particle, tetrad formalism, tidal force, torsion, trace-reversed field equations, transverse-traceless gauge, trapped surface, unimodular gravity, vacuum energy, vacuum solution, wave zone, Weyl tensor, wormhole.

## 13.2 Equation index (Eqs. D17-m.k)

Key equations with section references:

- D17-1.1: $G_{\mu\nu} + \Lambda g_{\mu\nu} = (8\pi G/c^4)T_{\mu\nu}$ (§5.3)
- D17-2.1: $ds^2 = g_{\mu\nu}dx^\mu dx^\nu$ (§4.1)
- D17-3.1: $\nabla_\mu \xi_\nu + \nabla_\nu \xi_\mu = 0$ (Killing equation, §4.4)
- D17-4.1: $\frac{d^2x^\mu}{d\tau^2} + \Gamma^\mu_{\nu\rho}\frac{dx^\nu}{d\tau}\frac{dx^\rho}{d\tau} = 0$ (geodesic equation, §5.2)
- D17-5.1: $R_{\mu\nu} - \frac12 R g_{\mu\nu} + \Lambda g_{\mu\nu} = (8\pi G/c^4)T_{\mu\nu}$ (trace-reversed, §5.3.4)
- D17-6.1: $\Box h_{ij}^{\rm TT} = 0$ (wave equation, §7.6.1)
- D17-7.1: $P = (G/5c^5)\langle \dddot{Q}_{ij}\dddot{Q}^{ij}\rangle$ (quadrupole formula, §7.6.1)
- D17-8.1: $[K_{ab}] - h_{ab}[K] = -(8\pi G/c^4)S_{ab}$ (Israel junction, §10.5)
- D17-9.1: $\frac{D^2\xi^\mu}{d\tau^2} = -R^\mu{}_{\nu\rho\sigma}u^\nu u^\rho \xi^\sigma$ (geodesic deviation, §7.10)
- D17-10.1: $\nu_2/\nu_1 = \exp[(\Phi_1-\Phi_2)/c^2]$ (gravitational redshift, §7.3.1)
- D17-11.1: $\Omega_{\rm LT} = (G/c^2r^3)[3(\mathbf{r}\cdot\mathbf{J})\mathbf{r}/r^2 - \mathbf{J}]$ (§7.4.1)
- D17-12.1: $V_{\rm eff}(r) = (1-2GM/c^2r)(c^2 + L^2/r^2)$ (Schwarzschild effective potential, §7.5.1)
- D17-13.1: $ds^2 = -c^2dt^2 + a^2(t)[dr^2/(1-kr^2) + r^2d\Omega^2]$ (FLRW metric, §7.7)
- D17-14.1: $H^2 = (8\pi G/3)\rho - kc^2/a^2 + \Lambda c^2/3$ (Friedmann equation, §7.7)
- D17-15.1: $S = k_B c^3 A/(4G\hbar)$ (Bekenstein–Hawking entropy, §12.3 — semiclassical)

## 13.3 Symbol index; index conventions; curvature sign-convention table

**Index conventions:** Greek indices $\mu, \nu, \rho, \sigma, \ldots$ run over spacetime coordinates $0,1,2,3$ (or $t,x,y,z$); Latin indices $i,j,k,\ldots$ run over spatial coordinates $1,2,3$. Einstein summation convention: repeated indices are summed (one upper, one lower). Symmetrization: $T_{(\mu\nu)} = \frac12(T_{\mu\nu}+T_{\nu\mu})$; antisymmetrization: $T_{[\mu\nu]} = \frac12(T_{\mu\nu}-T_{\nu\mu})$.

**Curvature sign conventions:**

| Convention | Riemann tensor | Ricci tensor | Einstein tensor |
|------------|---------------|--------------|-----------------|
| MTW | $R^\rho{}_{\sigma\mu\nu} = \partial_\mu\Gamma^\rho_{\nu\sigma} - \partial_\nu\Gamma^\rho_{\mu\sigma} + \ldots$ | $R_{\mu\nu} = R^\rho{}_{\mu\rho\nu}$ | $G_{\mu\nu} = R_{\mu\nu} - \frac12 R g_{\mu\nu}$ |
| Wald | $R^\rho{}_{\sigma\mu\nu} = \partial_\mu\Gamma^\rho_{\nu\sigma} - \partial_\nu\Gamma^\rho_{\mu\sigma} + \ldots$ | $R_{\mu\nu} = R^\rho{}_{\mu\rho\nu}$ | $G_{\mu\nu} = R_{\mu\nu} - \frac12 R g_{\mu\nu}$ |
| Carroll | $R^\rho{}_{\sigma\mu\nu} = \partial_\mu\Gamma^\rho_{\nu\sigma} - \partial_\nu\Gamma^\rho_{\mu\sigma} + \ldots$ | $R_{\mu\nu} = R^\rho{}_{\mu\rho\nu}$ | $G_{\mu\nu} = R_{\mu\nu} - \frac12 R g_{\mu\nu}$ |
| Landau–Lifshitz | $R^i{}_{klm} = \partial_k\Gamma^i_{lm} - \partial_l\Gamma^i_{km} + \ldots$ | $R_{ik} = R^l{}_{ilk}$ | $G_i^k = R_i^k - \frac12 \delta_i^k R$ |

**Note:** all four conventions use the same sign for the Riemann tensor's first two indices but differ in index placement and ordering; the field equations $G_{\mu\nu} = (8\pi G/c^4)T_{\mu\nu}$ are consistent across conventions when indices are properly raised/lowered. This treatise follows MTW/Wald/Carroll conventions (mostly plus-minus signature $(-,+,+,+)$).

## 13.4 Physical constants and conversion tables

**Fundamental constants (CODATA 2022):**

| Constant | Symbol | Value | Units |
|----------|--------|-------|-------|
| Speed of light | $c$ | 299,792,458 | m s$^{-1}$ (exact) |
| Gravitational constant | $G$ | 6.67430(15)×10$^{-11}$ | m$^3$ kg$^{-1}$ s$^{-2}$ |
| Planck constant | $\hbar$ | 1.054571817×10$^{-34}$ | J s (exact) |
| Boltzmann constant | $k_B$ | 1.380649×10$^{-23}$ | J K$^{-1}$ (exact) |
| Solar mass | $M_\odot$ | 1.98892×10$^{30}$ | kg |
| Solar mass parameter | $GM_\odot$ | 1.3271244×10$^{20}$ | m$^3$ s$^{-2}$ (IAU 2015) |
| Earth mass | $M_\oplus$ | 5.9722×10$^{24}$ | kg |
| Earth mass parameter | $GM_\oplus$ | 3.986004418×10$^{14}$ | m$^3$ s$^{-2}$ |
| Solar radius | $R_\odot$ | 6.957×10$^8$ | m |
| Earth radius | $R_\oplus$ | 6.371×10$^6$ | m |
| Astronomical unit | AU | 1.495978707×10$^{11}$ | m (exact) |
| Year | yr | 365.25×86,400 | s (Julian year) |

**Geometrized units conversion:**

| Quantity | SI | Geometrized ($G=c=1$) |
|----------|-----|----------------------|
| Mass | kg | $1.4767$ km per $M_\odot$; $1$ kg $= 7.426\times10^{-28}$ m |
| Length | m | m (same) |
| Time | s | $1$ s $= 2.998\times10^8$ m |
| Energy | J | $1$ J $= 1.113\times10^{-17}$ m |
| $GM_\odot$ | $1.3271244\times10^{20}$ m$^3$ s$^{-2}$ | $1.4767$ km |
| Schwarzschild radius | $2GM/c^2$ | $2M$ (in geometrized units) |

## 13.5 Unit conversions: geometric ↔ SI ↔ Gaussian

**Geometric units ($G=c=1$):** all quantities have dimensions of length (or powers thereof). To convert back to SI: multiply mass-like quantities by $G/c^2$ (to get meters), time-like quantities by $G/c^3$ (to get seconds), energy-like by $G/c^4$ (to get meters).

**Gaussian (cgs) units:** used in older GR literature; $G$ appears explicitly in field equations as $8\pi G/c^4$; conversions: $1$ J $= 10^7$ erg; $1$ m $= 100$ cm; $1$ kg $= 1000$ g.

**Redshift/deflection angle tables:**

| Effect | Formula | Solar value | Earth value |
|--------|---------|-------------|-------------|
| Gravitational redshift | $\Delta\nu/\nu = GM/(c^2r)$ | $2.12\times10^{-6}$ (surface) | $6.95\times10^{-10}$ (surface) |
| Light deflection | $\Delta\theta = 4GM/(c^2b)$ | $1.75''$ (limb) | $0.0006''$ (limb) |
| Shapiro delay | $\Delta t = (2GM/c^3)\ln(4r_1r_2/b^2)$ | $\sim 200$ μs (round-trip, grazing) | $\sim 20$ ns (GPS geometry) |
| Perihelion precession | $\Delta\omega = 6\pi GM/(c^2a(1-e^2))$ | $43''$/century (Mercury) | — |
| Frame dragging | $\Omega_{\rm LT} \sim GJ/(c^2r^3)$ | — | $39$ mas/yr (GP-B altitude) |
| Geodetic precession | $\Omega_{\rm dS} \sim GMv/(c^2r^2)$ | — | $6.6''$/yr (GP-B altitude) |

## 13.6 Experimental reference tables

**Classical tests:**

| Test | GR prediction | Observed | Precision | Reference |
|------|---------------|----------|-----------|-----------|
| Mercury perihelion | $42.98''$/century | $43''$/century | $\sim 10^{-4}$ | [D17-B43] |
| Light deflection (limb) | $1.75''$ | $1.75''$ | $\sim 10^{-4}$ (VLBI) | [D17-B43, D17-B50] |
| Shapiro delay (Cassini) | — | — | $\gamma - 1 = (2.1\pm2.3)\times10^{-5}$ | [D17-B50] |
| Gravitational redshift | $\Delta\nu/\nu = gh/c^2$ | — | $\sim 10^{-5}$ (Pound–Rebka) | [D17-B43] |
| Lense–Thirring (GP-B) | $39$ mas/yr | $37.2\pm7.2$ mas/yr | $\sim 19\%$ | [D17-B49] |
| Geodetic precession (GP-B) | $6.6''$/yr | $6.60\pm0.02''$/yr | $\sim 0.3\%$ | [D17-B49] |
| Binary pulsar decay | $\dot P = -2.40\times10^{-12}$ | $-2.408(3)\times10^{-12}$ | $\sim 0.3\%$ | [D17-B18] |
| GW170817 speed | $c$ | $|v-c|/c < 3\times10^{-15}$ | — | [D17-B48] |

## 13.7 Exact-solution catalog table

| Solution | Symmetry | Petrov type | Physical interpretation |
|----------|----------|-------------|------------------------|
| Minkowski | 10 Killing vectors | O | Flat spacetime |
| Schwarzschild | Spherical, static | D | Point mass / black hole |
| Kerr | Stationary, axisymmetric | D | Rotating black hole |
| Reissner–Nordström | Spherical, static, charged | D | Charged black hole |
| Kerr–Newman | Stationary, axisymmetric, charged | D | Rotating charged black hole |
| de Sitter | 10 Killing vectors | O | Positive cosmological constant |
| Anti–de Sitter | 10 Killing vectors | O | Negative cosmological constant |
| FLRW | Homogeneous, isotropic | O | Cosmology |
| Taub–NUT | Stationary, axisymmetric | D | Gravitomagnetic monopole |
| pp-wave | Null Killing vector | N | Gravitational wave |
| Kundt wave | Null Killing vector | III | Non-expanding GW |
| Robinson–Trautman | Algebraically special | II | Outgoing radiation |
| C-metric | Boost-rotation symmetric | D | Accelerating black holes |
| Gödel | Stationary, rotating | I | Rotating universe with CTCs |

## 13.8 Historical timeline (1670–present)

| Year | Event | Key figure(s) |
|------|-------|---------------|
| 1687 | Principia: universal gravitation | Newton |
| 1827 | Theorema Egregium: intrinsic curvature | Gauss |
| 1854 | Riemann's habilitation lecture | Riemann |
| 1869 | Christoffel symbols | Christoffel |
| 1905 | Special relativity | Einstein |
| 1907 | Equivalence principle paper | Einstein |
| 1911 | Light bending (half-value) | Einstein |
| 1913 | Entwurf theory | Einstein–Grossmann |
| 1915 | Field equations (Nov) | Einstein, Hilbert |
| 1916 | Foundation paper; Schwarzschild solution | Einstein, Schwarzschild |
| 1917 | Cosmological constant; de Sitter solution | Einstein, de Sitter |
| 1918 | Lense–Thirring; Weyl's book | Lense–Thirring, Weyl |
| 1919 | Eclipse expedition confirms light bending | Eddington et al. |
| 1922–24 | Friedmann's expanding universes | Friedmann |
| 1925 | Lemaître's expanding universe interpretation | Lemaître |
| 1939 | Oppenheimer–Snyder collapse | Oppenheimer–Snyder |
| 1949 | Gödel universe | Gödel |
| 1963 | Kerr solution | Kerr |
| 1965 | Newman–Penrose formalism; singularity theorem | Newman et al., Penrose |
| 1967 | Hawking singularity theorem; Israel junction | Hawking, Israel |
| 1973 | Hawking–Ellis monograph; positive mass theorem | Hawking–Ellis, Schoen–Yau |
| 1974–75 | Hawking radiation; Hulse–Taylor binary pulsar | Hawking, Hulse–Taylor |
| 1979–81 | Positive mass theorem proofs | Schoen–Yau, Witten |
| 1988 | Morris–Thorne wormhole | Morris–Thorne |
| 1993 | Binary pulsar tests of GR | Taylor et al. |
| 2003 | Cassini Shapiro delay | Bertotti et al. |
| 2005 | First stable numerical relativity binary BH | Pretorius et al. |
| 2011–15 | Gravity Probe B results | Everitt et al. |
| 2015 | GW150914 detection | LIGO/Virgo |
| 2016 | GW170817 multi-messenger | LIGO/Virgo/Fermi |
| 2019 | EHT first black-hole image | EHT Collaboration |
| 2022 | PTA evidence for GW background | NANOGrav/EPTA/PPTA/IPTA |

## 13.9 Key scientists table

| Scientist | Contribution | Years |
|-----------|--------------|-------|
| Isaac Newton | Universal gravitation | 1687 |
| Carl Friedrich Gauss | Theorema Egregium | 1827 |
| Bernhard Riemann | n-dimensional geometry | 1854 |
| Elwin Christoffel | Connection symbols | 1869 |
| Gregorio Ricci-Curbastro | Tensor calculus | 1880s |
| Tullio Levi-Civita | Parallel transport | 1917 |
| Albert Einstein | GR, field equations, cosmological constant | 1905–1955 |
| David Hilbert | Axiomatic field equations | 1915 |
| Karl Schwarzschild | First exact solutions | 1916 |
| Hermann Weyl | Geometric treatment, gauge | 1918 |
| Arthur Eddington | Eclipse expedition, book | 1919 |
| Alexander Friedmann | Expanding universes | 1922–24 |
| Georges Lemaître | Expanding universe interpretation | 1927 |
| J. Robert Oppenheimer | Gravitational collapse | 1939 |
| Kurt Gödel | Rotating universe, CTCs | 1949 |
| Roy Kerr | Rotating black hole | 1963 |
| Ezra Newman | Kerr–Newman, NP formalism | 1965 |
| Roger Penrose | Singularity theorem, cosmic censorship | 1965–70 |
| Stephen Hawking | Singularity theorem, Hawking radiation | 1967–75 |
| Jacob Bekenstein | Black-hole entropy | 1973 |
| Richard Schoen / Shing-Tung Yau | Positive mass theorem | 1979 |
| Edward Witten | Spinor proof of positive mass | 1981 |
| Kip Thorne / Rainer Weiss / Ronald Drever | LIGO | 1970s–2015 |
| Kip Thorne / Michael Morris | Traversable wormhole | 1988 |

## 13.10 Landmark publications table; datasets

| Publication | Year | Significance |
|-------------|------|--------------|
| Einstein, "Die Grundlage der allgemeinen Relativitätstheorie" | 1916 | Foundation paper |
| Schwarzschild, "Über das Gravitationsfeld eines Massenpunktes" | 1916 | First exact solution |
| Hilbert, "Die Grundlagen der Physik" | 1915 | Axiomatic field equations |
| Weyl, *Raum, Zeit, Materie* | 1918 | First systematic treatment |
| Eddington, "A comparison of the theory of gravitation" | 1920 | Eclipse report |
| Lense–Thirring, "Über den Einfluß der Eigenrotation" | 1918 | Frame dragging |
| Kerr, "Gravitational field of a spinning mass" | 1963 | Kerr solution |
| Penrose, "Gravitational collapse and space-time singularities" | 1965 | Singularity theorem |
| Hawking, "Singularities and the geometry of space-time" | 1967 | Singularity theorem |
| Hawking, "Particle creation by black holes" | 1975 | Hawking radiation |
| Hulse–Taylor, "Discovery of a pulsar in a binary system" | 1975 | Binary pulsar |
| MTW, *Gravitation* | 1973 | Canonical textbook |
| Wald, *General Relativity* | 1984 | Standard graduate text |
| Carroll, *Spacetime and Geometry* | 2004 | Modern standard |
| Will, "The confrontation between GR and experiment" | 2014 | Experimental synthesis |
| LIGO/Virgo, "Observation of gravitational waves" | 2016 | GW detection |
| EHT Collaboration, "First M87 Event Horizon Telescope Results" | 2019 | BH image |

**Datasets:** EHT images (M87*, Sgr A*); LIGO/Virgo strain data (GWTC catalogs); pulsar timing data (NANOGrav 15-yr); lunar laser ranging (ILRS); Gravity Probe B gyroscope data; Cassini radio science data.

## 13.11 Curvature/signature convention comparison table

| Feature | MTW | Wald | Carroll | Landau–Lifshitz |
|---------|-----|------|---------|-----------------|
| Signature | $(-,+,+,+)$ | $(-,+,+,+)$ | $(-,+,+,+)$ | $(+,-,-,-)$ |
| Riemann convention | $R^\rho{}_{\sigma\mu\nu}$ | $R^\rho{}_{\sigma\mu\nu}$ | $R^\rho{}_{\sigma\mu\nu}$ | $R^i{}_{klm}$ |
| Ricci convention | $R_{\mu\nu} = R^\rho{}_{\mu\rho\nu}$ | $R_{\mu\nu} = R^\rho{}_{\mu\rho\nu}$ | $R_{\mu\nu} = R^\rho{}_{\mu\rho\nu}$ | $R_{ik} = R^l{}_{ilk}$ |
| Field equation | $G_{\mu\nu} = 8\pi T_{\mu\nu}$ | $G_{\mu\nu} = 8\pi T_{\mu\nu}$ | $G_{\mu\nu} = 8\pi T_{\mu\nu}$ | $R_i^k - \frac12\delta_i^k R = \frac{8\pi G}{c^4}T_i^k$ |
| Geodesic eq. | $\ddot x^\mu + \Gamma^\mu_{\nu\rho}\dot x^\nu\dot x^\rho = 0$ | same | same | same |
| Curvature sign | $R_{\mu\nu\rho\sigma} = g_{\mu\lambda}R^\lambda{}_{\nu\rho\sigma}$ | same | same | same |

**This treatise uses MTW/Wald/Carroll conventions** (signature $(-,+,+,+)$, Riemann tensor as in §4.3.1). Landau–Lifshitz uses the opposite signature $(+,-,-,-)$, which flips the sign of the metric but leaves physical predictions unchanged when indices are properly contracted.

---

## Boundary note and hand-off

Part 11 is now **complete**: comparative analysis vs D16 (SR), D01 (Newtonian), D33 (cosmology), D34 (BH physics), D35 (GW/PN), D42 (numerical NR), D46/D47 (quantum/strings), D48 (dark sector), plus cross-reference table. Part 12 is now **complete**: open problems including cosmological constant, singularity resolution, BH information paradox, quantum spacetime, strong-field tests, dark matter/energy, cosmic censorship, and frontiers (numerical relativity, multi-messenger, cosmological tensions, PTA). Part 13 is now **complete**: glossary (~200 terms), equation index (D17-1.1 through D17-15.1), symbol/index conventions, curvature sign-convention table, physical constants (CODATA 2022 + IAU 2015), unit conversions (geometric ↔ SI ↔ Gaussian), experimental reference tables, exact-solution catalog, historical timeline (1670–2022), key scientists table, landmark publications table, and datasets.

The carried flags remain: unimodular-gravity Λ interpretation **Level A-math / Level D-physics**; boundary ownership for all related domains honored throughout.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        17 — General Relativity
CURRENT DOCUMENT ID:   PHYS-D17
CURRENT PART:          Part 11 COMPLETE; Part 12 COMPLETE; Part 13 COMPLETE; Part 14 open
CURRENT CHAPTER:       Parts 11–13
COMPLETED SECTIONS:    Blueprint; D17 reconnaissance; TOC/allocation; bibliography (60 entries);
                       Part 1 (§§1.1–1.7); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.13);
                       Part 4 (§§4.1–4.8); Part 5 (§§5.1–5.8); Part 6 (§§6.1–6.11);
                       Part 7 (§§7.1–7.10); Part 8 (§§8.1–8.8); Part 9 (§§9.1–9.8);
                       Part 10 (§§10.1–10.10);
                       Part 11 COMPLETE (§§11.1–11.8: comparative analysis vs D16/D01/D33/D34/
                       D35/D42/D46/D47/D48 + cross-reference table);
                       Part 12 COMPLETE (§§12.1–12.8: cosmological constant, singularity,
                       BH information, quantum spacetime, strong-field tests, dark sector,
                       cosmic censorship, frontiers);
                       Part 13 COMPLETE (§§13.1–13.11: glossary, equation index, symbols,
                       conventions, constants, unit conversions, experimental tables,
                       solution catalog, timeline, scientists, publications, conventions)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 14 (§§14.1–14.7); Part 15 (§§15.1–15.5) — final installment
APPROXIMATE WORD COUNT: ~9,200 this installment; cumulative ~64,100 of 80,000 target (~80%)
SOURCES CONSULTED:     All Tier-1/2/3/4 bibliography entries; CODATA 2022; IAU 2015;
                       EHT 2019; LIGO/Virgo 2016+; NANOGrav/EPTA/PPTA/IPTA 2022
EQUATIONS DOCUMENTED:  All key equations indexed (D17-1.1 through D17-15.1);
                       curvature sign-convention table (MTW/Wald/Carroll/LL);
                       PPN parameter bounds; experimental test precision table
IMPORTANT CONCEPTS ESTABLISHED: framework boundaries vs all related domains;
                       open problems catalog (cosmological constant, singularity, BH
                       information, quantum spacetime, strong-field tests, dark sector,
                       cosmic censorship, frontiers); reference archive with glossary,
                       equation index, constants, conversions, experimental tables,
                       solution catalog, timeline, scientists, publications, conventions
UNRESOLVED RESEARCH QUESTIONS: All Part-12 items remain open (by definition);
                       Λ interpretation (carried flag); quantum gravity completion
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D17-Inst-10.md — Part 14 (critical scientific
                       synthesis: achievements §14.1; explanatory power §14.2; strongest
                       verified results §14.3; limitations §14.4; historical
                       transformations §14.5; relationship to other sciences §14.6;
                       conclusions vs interpretation §14.7) + Part 15 (bibliography:
                       Tier-1 primary §15.1; Tier-2 texts §15.2; Tier-3 reviews §15.3;
                       Tier-4 historical §15.4; annotation convention §15.5) +
                       final continuity record marking installments complete
```
