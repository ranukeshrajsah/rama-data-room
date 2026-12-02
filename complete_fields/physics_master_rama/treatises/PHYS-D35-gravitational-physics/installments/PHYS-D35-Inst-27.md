---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-27.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE            Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      2,084 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 27 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–10 complete through §10.1 (Inst-01–26);
                        perturbation theory; numerical methods at survey level
PRIMARY SUBJECTS:       Post-Minkowskian expansion; self-force problem;
                        EOB formalism details; NR techniques and wave extraction
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D34, PHYS-D42, PHYS-D46, PHYS-D47,
                        PHYS-D48
MATHEMATICAL REQUIREMENTS: Scattering amplitudes (statement level); singular
                        perturbation theory; Hamiltonian mechanics; numerical
                        PDEs
EXPERIMENTAL REQUIREMENTS: None directly — advanced-theory survey
PRIMARY SOURCES:        Maggiore Vol. 1 (B56); Damour review (B67); Damour &
                        Nagar (B37); Buonanno–Damour (B36); Pretorius (B38);
                        Campanelli/Baker (B39); Blanchet review (B66)
SECONDARY SOURCES:      Will (B60); Poisson & Will (B59); MTW (B58);
                        CODATA (B99)
KNOWN LIMITATIONS:      Installments 28–40 pending; Parts 10–15 incomplete;
                        self-force and amplitude methods are statement-level
NEXT INSTALLMENT:       PHYS-D35-Inst-28.md (Part 10 §10.6–10.9 per TOC:
                        waveform systematics; Fisher vs Bayesian; glitches;
                        memory & soft theorems; beyond-GR waveforms — per
                        continuity record)
```

**Contents of this installment:** §10.2 PM (§10.2.1 expansion and methods; §10.2.2 multipole moments and soft theorems) · §10.3 self-force (§10.3.1 problem and Detweiler–Whiting; §10.3.2 EMRI modeling) · §10.4 EOB (§10.4.1 formalism and calibration; §10.4.2 ringdown) · §10.5 NR techniques (§10.5.1 3+1 decomposition; §10.5.2 wave extraction).

**Installment:** 27 · **Parts covered:** Part 10 §10.2–10.5 · **Evidence classification:** as Installments 1–26 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS (continued)

This installment covers the advanced theoretical machinery: post-Minkowskian methods (§10.2), the self-force problem (§10.3), EOB details (§10.4), and NR techniques (§10.5). These are the tools that connect the perturbative frameworks to the exact strong-field solution.

## 10.2 Post-Minkowskian expansion

### 10.2.1 PM expansion and modern amplitude methods

The **post-Minkowskian (PM) expansion** (§6.3.2) expands the gravitational interaction in powers of $G$ at fixed velocity — the gravitational analog of the post-Coulomb expansion [Level B; B66]. The PM framework is more general than PN (no slow-motion assumption) and is the natural language for high-energy scattering and for connecting GR to quantum field theory [Level B]. Modern **amplitude methods** — on-shell scattering amplitudes, effective field theory (EFT), and the double-copy construction — have revolutionized the computation of PM and PN coefficients: what once required years of tensor algebra now takes weeks with amplitude techniques [Level B; B66]. The PM–PN dictionary (§6.3.2) translates between the two frameworks; the conservative PN coefficients through 4PN were computed efficiently using PM methods [Level B; B66, B67].

### 10.2.2 Multipole moments, soft theorems, and infrared structure

The PM framework also organizes the **multipole expansion** of the gravitational field — the mass and current multipole moments that source the radiation (§4.4) — and the **soft theorems** that constrain the infrared (low-energy) behavior of graviton scattering [Level B; B56, B66]. The soft theorems relate the amplitude for emitting a soft (low-energy) graviton to the amplitude without it, with the soft factor determined by the source's total energy and angular momentum — a universal result that connects to the GW memory effect (§7.5.3) [Level B; B56]. The infrared structure of gravity — the fact that the S-matrix is not well-defined without accounting for soft gravitons — is a deep feature that connects classical GR to quantum field theory [Level B; B56]. These topics are statement-level here; the detailed amplitude methods belong to the quantum-gravity literature (D46/D47) [Level B].

## 10.3 The self-force problem

### 10.3.1 Gravitational self-force and Detweiler–Whiting

The **self-force problem** concerns the motion of a small body in the curved spacetime of a large mass — the extreme mass-ratio limit $q = m_1/m_2 \ll 1$ relevant to EMRIs (§7.11) [Level B; B56]. The small body's own gravitational field perturbs the background, and the back-reaction on its motion is the **self-force** — the gravitational analog of the electromagnetic radiation-reaction force [Level B]. The challenge is that the field diverges at the particle's location; the **Detweiler–Whiting decomposition** resolves this by splitting the field into a singular (Coulomb-like) part that exerts no force on the particle and a regular part that does — making the self-force well-defined [Level B; B56]. The self-force has conservative (time-symmetric) and dissipative (radiation-reaction) components, analogous to the conservative/dissipative split in PN theory [Level B]. Computing the self-force to the accuracy needed for LISA EMRI waveforms is a major open problem (§12) [Level B].

### 10.3.2 EMRI waveform modeling

EMRI waveform models must combine: (i) the adiabatic inspiral (orbit-averaged self-force); (ii) the conservative self-force (for accurate phasing); (iii) the spin of the central black hole (Kerr); and (iv) the transient resonances and eccentricity/inclination evolution [Level B; B56, B87]. Current models are "kludge" approximations — analytic or numerical-relativity-inspired waveforms that are not yet accurate enough for LISA data analysis [Level B]. The self-force program aims to provide the systematic expansion needed; completing it is a major theoretical challenge [Level B; B56]. The EOB approach (§10.4) offers a complementary resummation that may bridge the gap [Level B; B67].

## 10.4 Effective one body: details

### 10.4.1 EOB formalism and calibration

The **EOB formalism** (§6.4.1) maps the two-body problem onto an effective one-body problem: a test particle of mass $\mu = m_1m_2/M$ moving in an effective metric that is a resummation of the PN expansion [Level B; B36, B67]. The effective metric is a deformed Schwarzschild (or Kerr for spinning binaries) metric whose deformation parameters are calibrated to NR; the dynamics is governed by a Hamiltonian that resums many PN terms into a closed form [Level B]. The EOB Hamiltonian includes: (i) the conservative dynamics (resummed PN); (ii) the radiation-reaction force (from the energy flux); (iii) the spin couplings; and (iv) the tidal effects for neutron stars [Level B; B36, B37]. The calibration to NR determines the free parameters in the effective metric — typically a handful of coefficients fit to a few dozen NR simulations [Level B; B37].

### 10.4.2 Ringdown in EOB/NR

The EOB formalism attaches a **ringdown** — a sum of quasinormal modes — at the light ring (the last stable orbit) to model the merger and ringdown [Level B; B67]. The QNM frequencies and damping times are determined by the final black hole's mass and spin (the no-hair theorem); the excitation amplitudes depend on the plunge dynamics [Level B; B34–D34]. The **overtone debate** concerns whether the ringdown is dominated by the fundamental QNM or requires overtones (higher damped modes) for an accurate fit — recent analyses suggest overtones may be needed for loud events but the interpretation is debated [Level B; B67]. The ringdown is the boundary between the inspiral (PN/EOB) and the final black hole (perturbation theory) — the interface where waveform systematics are largest [Level B; B67].

## 10.5 Numerical relativity: techniques

### 10.5.1 3+1 decomposition and constraint damping

NR formulates the Einstein equations as a Cauchy problem: spacetime is sliced into spacelike hypersurfaces $\Sigma_t$, and the metric is decomposed into lapse $N$, shift $N^i$, and 3-metric $\gamma_{ij}$ [Level B; B38]. The Einstein equations split into **constraint equations** (Hamiltonian and momentum constraints, which the initial data must satisfy) and **evolution equations** (which determine how $\gamma_{ij}$ and extrinsic curvature $K_{ij}$ evolve) [Level B]. The constraints are preserved by the evolution equations in the continuum, but numerical errors can violate them — addressed by **constraint-damping** formulations (e.g., the Z4c, CCZ4, or BSSNOK formulations) that add damping terms to the evolution equations [Level B; B38]. Initial data for binary black holes is constructed by solving the constraint equations for two punctures or excised regions [Level B; B38].

### 10.5.2 Wave extraction

The GW waveform is extracted at large radius from the Weyl scalar $\psi_4$ (or the metric perturbation $h_{ij}$) [Level B; B38, B39]. **Cauchy-characteristic extraction** matches the interior 3+1 evolution to an exterior characteristic (null-infinity) evolution, avoiding the gauge ambiguities and $1/r$ extrapolation errors of finite-radius extraction [Level B]. The extracted waveform is decomposed into spin-weighted spherical harmonics $_{-2}Y_{\ell m}$, with the $(\ell, m) = (2, \pm2)$ modes dominant for quasi-circular binaries [Level B]. The NR waveform is the "ground truth" against which PN, EOB, and phenomenological models are calibrated (§4.9) [Level B; B38, B39].

## Part 10 — interim synthesis

Part 10's second installment has covered the advanced machinery: PM expansion and amplitude methods (§10.2), the self-force problem (§10.3), EOB details and ringdown (§10.4), and NR techniques (§10.5). These are the tools that connect the perturbative frameworks to the exact strong-field solution — the bridge between analytic approximation and numerical simulation. The next installments cover waveform systematics and inference (§10.6–10.7), memory and soft theorems (§10.8), beyond-GR waveforms (§10.9), quantum signatures (§10.10), alternative cosmologies (§10.11), data pipelines (§10.12), multi-band astronomy (§10.13), EMRI science (§10.14), cosmological backgrounds (§10.15), and space/atom-interferometer detector physics (§10.16).

## Worked Example 10.2 — EOB resummation vs raw PN near merger

*Purpose:* illustrate why EOB resummation is needed where PN diverges.

*Given:* a binary approaching merger, $\varepsilon = GM/c^2r \to 0.3$–$0.5$ [Level B; B56].

*Analysis:* the raw PN expansion is a series in $\varepsilon$; at $\varepsilon \sim 0.3$, the 3PN correction is $\sim 0.3^3 = 0.027$ (2.7%) and the 4PN correction $\sim 0.008$ (0.8%) — the series is still converging but slowly; at $\varepsilon \sim 0.5$, the corrections are $\sim 12\%$ and $\sim 6\%$ — the expansion is breaking down [Level B; B56]. EOB resummation reorganizes the series — mapping the two-body problem onto an effective one-body in a deformed metric — which effectively sums many PN terms into a closed form that remains finite through the plunge [Level B; B36, B67]. The EOB waveform is calibrated to NR in the merger regime, providing a controlled extrapolation where raw PN fails [Level B; B37].

*Unit checks:* $\varepsilon$ dimensionless ✓; correction fractions dimensionless ✓.

*Interpretation:* EOB is the bridge between the controlled PN inspiral and the exact NR merger — the resummation is what makes analytic waveform models viable through the late inspiral and plunge [Level B; B67].

## WORKED EXAMPLE status note

One worked example appears in this installment: **10.2** (EOB resummation vs raw PN near merger — $\varepsilon$-expansion breakdown and resummation; Level B). EOB formalism follows B36, B37, B67.

## FIGURE descriptions (to be rendered)

- **Figure 10.2 (to be rendered):** (a) PM vs PN expansion — the $G$-expansion at fixed $v$ vs the $\varepsilon$-expansion; (b) self-force problem — small body in Kerr spacetime with the Detweiler–Whiting decomposition; (c) EOB effective metric — deformed Schwarzschild with calibration to NR; (d) NR 3+1 slicing — lapse, shift, 3-metric, constraint damping. Caption: "PM methods compute PN coefficients efficiently; self-force is needed for EMRIs; EOB resums PN into a strong-field form; NR solves the full Einstein equations (§10.2–10.5)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 10 §10.2.1 (PM expansion — $G$-expansion at fixed $v$, amplitude methods, PM–PN dictionary), §10.2.2 (multipole moments, soft theorems, infrared structure — statement level), §10.3.1 (self-force — Detweiler–Whiting decomposition, conservative/dissipative split), §10.3.2 (EMRI waveform modeling — adiabatic inspiral, conservative self-force, Kerr spin, kludge models), §10.4.1 (EOB formalism — effective metric, Hamiltonian, calibration to NR, spin/tidal terms), §10.4.2 (ringdown — QNM attachment, overtone debate), §10.5.1 (NR 3+1 decomposition — lapse/shift/3-metric, constraint equations, constraint damping, initial data), §10.5.2 (wave extraction — $\psi_4$, Cauchy-characteristic extraction, spin-weighted harmonics). One worked example (10.2 EOB resummation), one figure description, one worked-example status note.

**Exact next scope:** Installment 28 = Part 10 §10.6–10.9 per TOC (10c allocation):
- §10.6.1 waveform systematics: PN truncation, NR resolution, calibration uncertainties; impact on inference;
- §10.6.2 surrogate/emulator models: NRSurrogate, Gaussian-process fits; speed vs accuracy;
- §10.7.1 Fisher vs Bayesian inference: when each applies; systematic-vs-statistical error budget;
- §10.7.2 glitches & non-Gaussian noise: glitch classes, mitigation, catalog impact;
- §10.8.1 GW memory: linear (Zel'dovich–Polnarev), nonlinear (Christodoulou); detectability;
- §10.8.2 soft graviton theorems & infrared structure; connection to memory (Level D);
- §10.9.1 beyond-GR waveforms: scalar dipole radiation, extra polarizations, modified dispersion;
- §10.9.2 ppE framework: parameterized deviations; current bounds.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 cited; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-27 adopted standard advanced-theory conventions consistent with B36/B37/B38/B39/B56/B66/B67.

**Cumulative word count (this installment):** 2,084 words per `wc -w` · **Cumulative treatise:** 86,254 words of 100,000 target (through Inst-26: 84,170 + this installment).

---
*End of PHYS-D35-Inst-27.md*
