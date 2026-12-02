---
domain_id: AA-20-351
title: Dark Energy Cosmology
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [MULTI-OBSERVATION SUPPORTED, OBSERVATIONALLY INFERRED, CONTESTED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/dark_energy_cosmology.md
document_type: document
last_reviewed: 2026-11-24
---

# 351. Dark Energy Cosmology

## Abstract

Dark energy is the component driving the accelerated expansion of the
universe, constituting ~68% of the total energy density
(Ω_Λ = 0.685 ± 0.007, Planck 2018). In the standard ΛCDM model it is
a cosmological constant with equation of state w = −1 exactly; in
alternative models it may be a dynamical scalar field (quintessence)
with w(a) ≠ −1, or a manifestation of modified gravity. Evidence
comes from type Ia supernovae (1998), CMB, BAO, and large-scale
structure. Recent DESI BAO measurements (2024–2025) hint at evolving
dark energy (w₀w_a ≠ (−1, 0)) at ~2–3σ — a PRELIMINARY result pending
confirmation. This treatise covers the evidence, the cosmological
constant, scalar-field models, modified gravity, and observational
constraints. Evidence labels follow corpus standards.

## Keywords

dark energy, cosmological constant, Lambda, quintessence, phantom, w parameter, DESI, accelerated expansion

---

## 1. Definition and Scope

**Dark energy** is the name for the component causing accelerated
expansion. In FLRW, the acceleration equation is:

    ä/a = −(4πG/3)(ρ + 3p/c²)

Acceleration (ä > 0) requires ρ + 3p/c² < 0 — i.e., negative pressure
with |p| > ρc²/3. The simplest example is the cosmological constant Λ,
which has p = −ρc² (w = −1).

**Equation of state**: w ≡ p/(ρc²). For Λ, w = −1; for quintessence,
−1 < w < −1/3; for phantom, w < −1.

Scope: the evidence for dark energy, the cosmological constant, scalar
field models, modified gravity, and observational constraints.

## 2. Historical Origins

- **Einstein (1917)**: introduced Λ for static universe; called it
  "the biggest blunder" after Hubble's discovery.
- **Zel'dovich (1968)**: proposed vacuum energy with w = −1.
- **Peebles (1980s)**: revived Λ as dark energy candidate.
- **Perlmutter, Schmidt, Riess (1998–99)**: discovered acceleration
  via SNe Ia — Nobel Prize 2011.
- **Planck (2013+)**: confirmed Ω_Λ ≈ 0.68.
- **DESI (2024–25)**: hints of evolving dark energy.

## 3. Development of Understanding

1. **1917–1960s**: Λ introduced then abandoned.
2. **1980s–1998**: Λ revived; acceleration discovered.
3. **1998–2010s**: ΛCDM established; w ≈ −1 confirmed.
4. **2010s–present**: precision constraints; hints of w evolution.

## 4. Fundamental Physical Principles

### 4.1 The cosmological constant

Λ is a constant energy density of the vacuum:

    ρ_Λ = Λc²/(8πG) = const
    p_Λ = −ρ_Λ c²   (w = −1)

It appears in the Friedmann equations as an effective repulsive term.

### 4.2 Equation of state and acceleration

Acceleration requires:

    w < −1/3   (for constant w)

For w = −1 (Λ): marginal case — exactly sufficient for acceleration
today. For w < −1/3: stronger acceleration. For w < −1 (phantom):
ρ grows with expansion — "Big Rip" scenario (SPECULATIVE).

### 4.3 Scalar field models

Quintessence: a scalar field φ with potential V(φ) rolling slowly:

    ρ_φ = (1/2)φ̇² + V(φ)
    p_φ = (1/2)φ̇² − V(φ)

For slow roll (φ̇² << V): w ≈ −1 + (2/3)(V′/V)² — close to −1 but
not exactly.

### 4.4 Modified gravity

f(R) gravity, scalar-tensor theories, DGP braneworld — modify the
acceleration equation without dark energy. Constrained by growth +
expansion data but not fully excluded.

## 5. Mathematical Foundations

### 5.1 Friedmann equation with dark energy

    H² = H₀² [ Ω_m (1+z)³ + Ω_r (1+z)⁴ + Ω_k (1+z)² + Ω_DE f(z) ]

For constant w:

    f(z) = (1+z)^{3(1+w)}

For Λ (w = −1): f(z) = 1 — constant density.

### 5.2 CPL parametrization

The Chevallier–Polarski–Linder (CPL) parametrization:

    w(a) = w₀ + w_a(1−a) = w₀ + w_a z/(1+z)

- w₀: present-day equation of state.
- w_a: evolution rate.
- ΛCDM: w₀ = −1, w_a = 0.

DESI 2024–25 hints: w₀ ≈ −0.7, w_a ≈ −0.9 (2–3σ from ΛCDM) —
PRELIMINARY/CONTESTED.

### 5.3 Density parameter

For flat ΛCDM (Planck 2018):

    Ω_Λ = 0.685 ± 0.007
    Ω_m = 0.315 ± 0.007

The dark energy density:

    ρ_Λ = Ω_Λ × ρ_crit ≈ 0.685 × 8.5×10⁻²⁷ kg/m³ ≈ 5.8×10⁻²⁷ kg/m³

In energy units: ρ_Λ c² ≈ 5.2×10⁻¹⁰ J/m³.

### 5.4 Worked example: acceleration condition

For w = −1: p = −ρc². The acceleration equation:

    ä/a = −(4πG/3)(ρ_m + ρ_Λ + 3p_Λ/c²)
         = −(4πG/3)(ρ_m + ρ_Λ − 3ρ_Λ)
         = −(4πG/3)(ρ_m − 2ρ_Λ)

For Ω_Λ > Ω_m/2 (true today, 0.685 > 0.157): ä > 0 — acceleration.

## 6. Observational Evidence

### 6.1 Supernovae Ia

The original discovery: high-z SNe Ia are fainter than expected in a
matter-only universe → acceleration. Modern samples (Pantheon+,
~1700 SNe) extend to z ~ 2.3, constraining w to ~5%.

### 6.2 CMB

Planck measures Ω_Λ = 0.685 ± 0.007; the CMB alone requires dark
energy for flatness + acceleration.

### 6.3 BAO

Baryon acoustic oscillations at z = 0.1–2.4 measure H(z) and d_A(z)
— constraining dark energy evolution. DESI 2024–25 hints at w ≠ −1.

### 6.4 Large-scale structure

Growth of structure (fσ₈) is slower than expected in some measurements
— possible tension with ΛCDM (S₈ tension, CONTESTED).

### 6.5 Weak lensing

Cosmic shear maps trace dark matter + dark energy through geometry.

## 7. Major Contributors

- **Einstein**: Λ.
- **Zel'dovich**: vacuum energy.
- **Peebles**: dark energy revival.
- **Perlmutter, Schmidt, Riess**: acceleration discovery (Nobel 2011).
- **Planck Collaboration**: precision Ω_Λ.
- **DESI Collaboration**: evolving dark energy hints.

## 8. Competing Models

- **Λ (cosmological constant)**: simplest, w = −1 exactly.
- **Quintessence**: scalar field, −1 < w < −1/3.
- **Phantom**: w < −1, Big Rip.
- **K-essence**: non-canonical kinetic term.
- **Modified gravity**: f(R), scalar-tensor, DGP.
- **Interacting dark energy**: coupling to dark matter.
- **Early dark energy**: brief episode at z ~ 3000 — Hubble tension
  solution (SPECULATIVE).

## 9. Uncertainties and Unsolved Problems

- **Nature of dark energy**: UNKNOWN — Λ, scalar field, or modified
  gravity.
- **DESI hints**: evolving w — PRELIMINARY, needs confirmation.
- **Coincidence problem**: why Ω_Λ ~ Ω_m today?
- **Fine-tuning problem**: ρ_Λ ~ 10⁻¹²³ in Planck units — huge
  discrepancy with quantum field theory predictions.
- **S₈ tension**: weak lensing lower than Planck prediction.

## 10. Interdisciplinary Relationships

General relativity, quantum field theory (vacuum energy), particle
physics (scalar fields), observational cosmology (SNe, BAO, CMB), and
statistical physics (phase transitions).

## 11. Comprehensive Synthesis

Dark energy is the dominant energy component of the universe — ~68%
of the budget — driving accelerated expansion discovered in 1998. The
cosmological constant Λ is the simplest model (w = −1), consistent
with all current data at ~1% precision. However, the "why now"
coincidence problem, the fine-tuning problem, and recent DESI hints
of evolving w keep alternatives alive. The nature of dark energy is
the central unsolved problem in cosmology. Evidence: the existence
of dark energy is MULTI-OBSERVATION SUPPORTED; its nature is
UNKNOWN/CONTESTED.

## Depth-Expansion Addendum (2026-11-24)

### A1. The dark energy problem in detail

Two distinct problems are conflated under "dark energy":

**The coincidence problem**: why is Ω_Λ ~ Ω_m today? In ΛCDM both
scale very differently — matter as a^{−3}, Λ constant — so their
equality occurs at a specific epoch z_Λ ≈ 0.3. There is no dynamical
reason the crossover should happen near the present; it is a
~1-in-10^{110} coincidence if Λ is a random vacuum energy scale.
Tracker quintessence models were invented partly to address this
("why now" problem) by making dark energy track matter until recently.

**The fine-tuning problem**: the observed vacuum energy density
ρ_Λ ≈ 10^{−47} GeV⁴ (or ~6×10^{−30} g/cm³) is ~10^{120} times smaller
than naive QCD-scale vacuum estimates, and ~10^{60} times smaller than
electroweak-scale estimates. No known symmetry explains the
cancellation. Supersymmetry could cancel boson/fermion zero-point
energies exactly if unbroken — but SUSY breaking at ~TeV reintroduces
ρ_vac ~ (TeV)⁴, still 60 orders too large. This remains the deepest
unresolved problem in fundamental physics (label: UNKNOWN for the
mechanism; the value itself is MULTI-OBSERVATION SUPPORTED).

### A2. Equations of state and dynamics

The equation of state w = p/ρc² parameterizes dark energy:

- **Cosmological constant**: w = −1 exactly, ρ constant, p = −ρc².
  Conservation equation dρ/dt = −3H(ρ + p/c²) = 0 is trivially
  satisfied. The negative pressure is what drives acceleration:
  ä/a = −(4πG/3)(ρ + 3p/c²) + ... = (8πG/3)ρ_Λ > 0.
- **Quintessence**: a scalar field φ with potential V(φ),
  w = (½φ̇² − V)/(½φ̇² + V) ∈ [−1, 1]. Slow-roll (kinetic ≪ potential)
  gives w ≈ −1 today. Tracker solutions: w tracks background
  (w ≈ 0 matter era, w ≈ 1/3 radiation era) then transitions to
  w ≈ −1 — solving the coincidence problem at the cost of fine-tuned
  potential parameters.
- **k-essence**: scalar field with non-canonical kinetic term
  L = f(φ)X − V, X = ½∂μφ∂^μφ; w can cross −1 (phantom crossing)
  without instabilities in some models.
- **Phantom**: w < −1 requires negative kinetic energy — violates
  null energy condition; quantum instability arguments make it
  problematic (label: SPECULATIVE). Big Rip singularity in finite
  future if w stays < −1.
- **Chaplygin gas**: p = −A/ρ unified dark matter+energy model;
  w → 0 at early times, w → −1 late; ruled out by structure
  formation (oscillations, excessive clustering) at high significance.
- **Interacting dark energy**: energy exchange Q between dark
  sectors; can shift w(z) and growth rate fσ₈; DESI hints of
  evolving w remain PRELIMINARY (label: CONTESTED).

### A3. Observational constraints on w(z)

Current constraints (Planck 2018 + Pantheon+ + BAO + DESI 2024):

- Constant w: w = −1.03 ± 0.03 (68% CL) — consistent with Λ.
- CPL parameterization w(a) = w₀ + w_a(1−a): w₀ = −0.7 to −0.9,
  w_a = −0.5 to −1.5 depending on dataset combination; DESI 2024
  BAO + CMB + SNe gives mild preference for w₀ > −1, w_a < 0
  (label: PRELIMINARY, ~2–3σ, not yet decisive; the "DESI hint"
  for evolving dark energy).
- The distance measures constrain the INTEGRAL ∫dz/H(z); w(z)
  degeneracies mean different w(z) histories can produce nearly
  identical distances — breaking them requires growth-rate
  (fσ₈, RSD) and lensing data.

### A4. Scalar field models in detail

**Canonical quintessence**: action S = ∫d⁴x√−g [½∂μφ∂^μφ − V(φ)].
Field equation: φ̈ + 3Hφ̇ + dV/dφ = 0. Slow-roll conditions:
ε_V = (M_Pl²/2)(V'/V)² ≪ 1, η_V = M_Pl² V''/V ≪ 1. Common potentials:

- Exponential V = V₀ e^{−λφ/M_Pl}: tracker solution
  w = −1 + λ²/3 for λ² < 3; λ² ≥ 3 gives scaling w = 0 (no
  acceleration). λ ≈ 0.5–1 required — mild tuning.
- Inverse power-law V = M^{4+α}/φ^α (Ratra–Peebles): tracker,
  w → −α/(α+2) asymptotically; α ~ 2–6 viable.
- SUGRA-inspired V = M⁴ (φ/M_Pl)^{−α} e^{φ²/2M_Pl²}: same tracker
  at small φ, steepening at large φ.
- Albrecht–Skordis: polynomial+Gaussian features enabling w to
  cross phantom divide without ghost instabilities.

Observational status: all quintessence models reduce to w ≈ −1
today within errors; distinguishing them requires percent-level
w(z) measurements — the goal of DESI, Euclid, Roman, Rubin/LSST.

### A5. Modified gravity as dark energy alternative

Rather than new energy, modify gravity:

- **f(R) gravity**: replace Ricci scalar R with f(R) in the
  Einstein–Hilbert action; introduces scalar degree of freedom
  ("scalaron") that can mimic dark energy. Viable models:
  Hu–Sawicki f(R) = R − m²c₁(R/m²)^n/(1+c₂(R/m²)^n),
  Starobinsky f(R) = R + λR₀[(1+R²/R₀²)^{−n}−1]. Constraints:
  must pass Solar System tests (Chameleon screening), produce
  correct expansion history, and match growth rate fσ₈ — the
  growth-rate test is the key discriminator vs. smooth dark energy.
- **DGP braneworld**: gravity leaks into extra dimension at large
  scales; self-accelerating branch gives effective w_eff < −1/3
  without dark energy; ruled out by combined SN+BAO+CMB data
  (would need Ω_m ~ 0.2, inconsistent).
- **Galileon / Horndeski**: scalar-tensor theories with Vainshtein
  screening; the cubic Galileon was ruled out by gravitational
  wave speed measurement (GW170817: c_g = c to ~10⁻¹⁵, killing
  many modified-gravity dark energy models — a landmark result).
- **Big Bang Nucleosynthesis and CMB** constrain any modification
  of expansion at z > 1000 — most viable models must reduce to GR
  early ("designer" or screening mechanisms).

### A6. Early dark energy

A component with w ~ −1 at z ~ 3000 that dilutes before recombination
can raise the physical sound horizon... actually LOWER r_d while
raising H₀ — one of the leading proposed resolutions of the Hubble
tension. Constraints: it must contribute ≲ a few % of total density
around z ~ 3000–5000 and redilute faster than matter before
recombination to preserve CMB fit (label: PRELIMINARY, active
research; recent analyses find tension between EDE and S₈).

### A7. Quantum vacuum energy and the cosmological constant

If dark energy IS vacuum energy: ρ_vac = ⟨0|T_μν|0⟩/c²... the
zero-point energy of quantum fields. The problem: summing
½ℏω over modes to Planck cutoff gives ρ ~ M_Pl⁴ ~ 10^{76} GeV⁴ —
10^{123} times observed. Even cutting at QCD scale gives ~10^{45}
GeV⁴. No known mechanism cancels this to 10^{−47} GeV⁴ without
also cancelling the observed value. Weinberg's 1989 anthropic
argument: only universes with |ρ_vac| ≲ 10^{−123} M_Pl⁴ produce
galaxies — combined with eternal inflation/multiverse, this is
the leading "explanation," though untestable (label: SPECULATIVE
for the anthropic reasoning; the value is DIRECTLY OBSERVED).

### A8. Dark energy and structure growth

Dark energy affects structure formation through:

1. **Expansion rate**: faster late expansion → less time for
   gravitational collapse → suppressed growth at low z.
2. **Perturbation equation**: δ̈ + 2Hδ̇ = 4πGρ_m δ (in matter era);
   H includes dark energy, so w(z) affects growth history.
   The growth index γ ≈ 0.55 for ΛCDM (f ≈ Ω_m(z)^γ); modified
   gravity predicts different γ.
3. **Clustering**: if dark energy clusters (w > −1 with sound
   speed c_s < c), it can enhance or suppress power on large
   scales — detectable via ISW effect and lensing.

The S₈ tension (σ₈√(Ω_m/0.3) ~ 0.77–0.79 from weak lensing vs.
~0.83 from CMB) may hint at suppressed late growth — possibly
interacting dark energy or modified gravity (label: CONTESTED,
~2–3σ).

### A9. Future probes

- **DESI** (2024–): BAO to z ~ 3.5 with ~50M galaxies; w₀w_a
  constraints approaching the "figure of merit" needed to
  distinguish Λ from evolving w at >3σ.
- **Euclid** (2023–): weak lensing + BAO + RSD; ~1% w(z) bins.
- **Vera Rubin/LSST** (2025–): ~20,000 deg², ~10⁷ SNe Ia to
  z ~ 1.2; dark energy figure of merit ~10× current.
- **Roman Space Telescope** (2027–): high-latitude survey,
  supernova + weak lensing + BAO.
- **SKA** (radio): 21-cm intensity mapping BAO to z ~ 3.
- **CMB-S4 / Simons Observatory**: CMB lensing + polarization,
  cross-correlation with LSS.
- **Standard sirens**: O4 LIGO + Einstein Telescope will provide
  ~100 events with host-galaxy redshifts by ~2030.

### A10. Theoretical avenues beyond scalar fields

- **String landscape**: 10^{500} vacua with different ρ_vac;
  anthropic selection predicts ρ_vac within ~10–100× observed —
  the only semi-quantitative "prediction" of the landscape.
- **Holographic dark energy**: ρ_DE ~ 3c²M_Pl²/L² where L is
  horizon scale; c ~ 0.8 fits data; physically motivated by
  holographic principle but lacks microscopic derivation.
- **Running vacuum**: ρ_Λ(t) varies with cosmic time (QFT in
  curved spacetime suggests ρ_Λ ∝ H²); can produce w_eff ≠ −1
  without fundamental scalar field (label: PRELIMINARY).
- **Emergent dark energy / entropic gravity**: proposals linking
  acceleration to thermodynamic/holographic arguments —
  highly speculative (label: SPECULATIVE).
- **Axion dark energy / ultralight fields**: m ~ 10^{−33} eV
  scalar with w oscillating around −1; distinguishable via
  oscillations in expansion history ("axion dark energy" searches
  in BAO/CMB data — null so far).

### A11. Summary

Dark energy is observationally secure — the universe is
accelerating, w ≈ −1 within ~3% — but theoretically mysterious.
The cosmological constant is the simplest fit but raises the
deepest fine-tuning problem in physics. Scalar-field models
(quintessence, k-essence) offer dynamics at the cost of
unjustified potential parameters. Modified gravity shifts the
problem to why GR should fail precisely at cosmic scales.
The DESI-era data will decide whether w(z) evolves; either
answer reshapes fundamental physics.

### A12. Dark energy in the expansion history — quantitative detail

The Friedmann equation with dark energy:

    H²(z)/H₀² = Ω_r(1+z)⁴ + Ω_m(1+z)³ + Ω_k(1+z)² + Ω_DE f_DE(z)

where f_DE(z) = exp[3∫₀^z (1+w(z'))/(1+z') dz']. For constant w:
f_DE = (1+z)^{3(1+w)}; for Λ (w=−1): f_DE = 1.

Deceleration parameter:

    q(z) = (1/2)Σ_i Ω_i(z)(1+3w_i)

with Ω_i(z) = Ω_i f_i(z)/E²(z). Today q₀ ≈ −0.55. The transition
q(z) = 0 occurred at z_t ≈ 0.65–0.75 (when dark energy's repulsion
began dominating over matter's deceleration), determined by SNe Ia.

Age of universe with dark energy: t₀ ≈ 13.8 Gyr vs. 9.3 Gyr EdS —
the extra ~4.5 Gyr comes from Λ making the late expansion faster,
so more time elapsed for the same redshift integral... more
precisely, Λ reduces H(z) at low z relative to matter-only at
fixed Ω_m,0, increasing ∫dz/[(1+z)H].

### A13. Distance measures and dark energy

Dark energy affects ALL distance measures through H(z):

- D_L(z): SNe Ia constrain the integral of 1/H; w(z) degeneracies
  mean SNe alone cannot distinguish Λ from evolving w without
  external calibration.
- D_A(z): BAO and lensing probe the same integral; combining
  D_L and D_A breaks degeneracies.
- H(z) directly: cosmic chronometers and BAO radial mode measure
  H(z) = H₀E(z) without distance integration — the cleanest probe.
- Growth: fσ₈(z) and RSD probe the OTHER side of the equation —
  perturbation growth depends on Ω_m(z) and w(z) differently than
  distances do; combining distances + growth is the standard
  dark-energy figure of merit.

### A14. Specific model constraints

**wCDM** (constant w ≠ −1): Planck+Pantheon+ gives w = −1.03±0.03;
adding DESI BAO shifts to w ≈ −0.9 to −0.95 with w_a ~ −0.5.

**CPL** w(a) = w₀ + w_a(1−a): DESI 2024 finds w₀ ≈ −0.8, w_a ≈ −1
(2–3σ preference over Λ). If confirmed, implies w was less negative
in past (w(z=1) ≈ −0.4) — "freezing" quintessence-like behavior.

**Early dark energy**: allowed fraction f_EDE ≲ 10% at z ~ 3500;
can raise H₀ to ~70–71 while keeping CMB fit; tension with S₈
grows (label: PRELIMINARY, CONTESTED).

**Interacting dark energy** (Q ∝ Hρ_c): energy transfer DM→DE or
reverse can mimic w(z) evolution; constrained by CMB+SNe+RSD;
some parameter space remains viable (label: PRELIMINARY).

**Modified gravity f(R)**: Hu–Sawicki with |f_R0| ≲ 10^{−6}
passes Solar System tests; predicts γ ≈ 0.42 vs. 0.55 GR —
detectable with Stage-IV surveys; current data mildly prefer γ
closer to GR (label: STRONGLY SUPPORTED INCOMPLETE).

### A15. The cosmological constant as vacuum energy — derivation sketch

In QFT, vacuum has zero-point energy ½ℏω per mode. Summing over
all modes up to cutoff Λ_UV:

    ρ_vac = (1/2)∫ d³k/(2π)³ ℏ√(k²c² + m²c⁴)/ℏ ... ≈ Λ_UV⁴/(16π²)

For Λ_UV = M_Pl ≈ 1.2×10^{19} GeV: ρ ≈ 10^{76} GeV⁴.
Observed: ρ_Λ ≈ 10^{−47} GeV⁴. Ratio ~10^{123}.

For Λ_UV = 1 TeV (electroweak): ρ ≈ 10^{60} GeV⁴ — still 10^{107}
times too large. Even Λ_UV = Λ_QCD ≈ 0.2 GeV gives ~10^{44}
GeV⁴ — 10^{91} too large.

The observed value corresponds to an energy scale
ρ_Λ^{1/4} ≈ 2×10^{−3} eV ≈ 10^{−12} GeV — absurdly small compared
to any known physics scale. This is why "just set Λ to the
observed value" feels like giving up: it works phenomenologically
but explains nothing.

Weinberg's anthropic bound: structure formation requires
|ρ_vac| ≲ 10^{−120} M_Pl⁴ (else universe recollapses or expands
too fast for galaxies). In a multiverse with ρ_vac scanning over
the landscape, observers find themselves in a rare habitable
vacuum — the only self-consistent "prediction" of string theory
to date (label: SPECULATIVE).

### A16. Dark energy and the early universe

Could dark energy have been important early? Constraints:

- **BBN** (z ~ 10⁸–10⁹): expansion rate must match observed light
  elements; any dark-energy fraction >~10% at BBN ruled out.
- **CMB** (z ~ 1100): early dark energy shifts acoustic peaks;
  fraction ≲ few % allowed if it redilutes before recombination.
- **Inflation**: dark energy could BE the inflaton — same scalar
  field dynamics, different potential regime; observationally
  indistinguishable from Λ today (label: SPECULATIVE unification).

### A17. Observational anomalies possibly related to dark energy

- **Hubble tension**: local H₀ = 73 vs. CMB 67.4 — could indicate
  evolving dark energy (w_a ≠ 0) modifying post-recombination
  expansion, or early dark energy modifying pre-recombination.
- **S₈ tension**: lower σ₈√Ω_m than CMB predicts — could indicate
  suppressed growth from interacting dark energy or modified
  gravity (label: CONTESTED).
- **BAO anomalies**: DESI 2024 hints of oscillatory features in
  BAO residuals; could be systematics or new physics (PRELIMINARY).
- **ISW anomaly**: integrated Sachs–Wolfe effect slightly stronger
  than ΛCDM predicts in some analyses — could hint at evolving w
  or modified gravity (label: CONTESTED).

### A18. Bottom line

Dark energy is the dominant component of the universe (69%) and
its nature is the single biggest open question in cosmology.
Observations increasingly favor w ≈ −1 but allow evolution at
the few-percent level; the next decade of Stage-IV surveys will
either confirm ΛCDM to unprecedented precision or reveal the
first crack in the standard model. Either outcome is profound.

### A19. Comparison of dark-energy frameworks

| Framework | w today | Free params | Key test | Status |
|---|---|---|---|---|
| Λ (vacuum) | −1 exact | 0 (ρ_Λ) | all | best fit, fine-tuning |
| Quintessence | −1 to −1/3 | V(φ) shape | w(z), γ | viable, degenerate |
| Phantom | < −1 | phantom field | w < −1, Rip | unstable, disfavored |
| k-essence | crosses −1 | kinetic f(φ) | perturbations | viable, tuned |
| f(R) gravity | effective −1 | f_R0 | γ ≠ 0.55 | constrained |
| DGP | effective | crossover scale | growth+dist | ruled out |
| EDE | −1 early, 0 late | f_EDE, z_c | H₀, CMB | PRELIMINARY |
| Interacting | apparent w(z) | Q coupling | RSD+ISW | PRELIMINARY |

### A20. Dark energy and the multiverse

If dark energy is vacuum energy on the string landscape, its
smallness is anthropically selected: only vacua with
ρ_Λ ≲ 10^{−120} M_Pl⁴ produce galaxies and observers. This is
consistent with but not proof of the landscape picture — it
predicts a distribution of ρ_Λ across pocket universes peaked
near the anthropic boundary, which is roughly what we observe
(label: SPECULATIVE but self-consistent).

The alternative — dynamical dark energy — requires new light
fields beyond the Standard Model, potentially detectable via
fifth-force searches or cosmological w(z) evolution.

### A21. Extended discussion: why w ≈ −1 is special

The value w = −1 is special in three distinct ways:

1. **Geometric**: w = −1 makes ρ constant, so the dark-energy
   density does not dilute as the universe expands. This is what
   allows it to eventually dominate over matter (ρ_m ∝ a^{−3}).
   Any w > −1 dilutes eventually; only w < −1 grows (phantom).

2. **Dynamical**: w = −1 corresponds to p = −ρ, the equation of
   state of a cosmological constant in Einstein's equations. It
   is the unique value for which the stress-energy tensor is
   proportional to the metric: T_μν = −ρ_Λ g_μν, i.e., Lorentz
   invariant vacuum.

3. **Observational**: w = −1 fits all current data within ~3%;
   deviations would require either evolving scalar fields or
   modified gravity. The proximity to −1 is itself a clue: either
   nature chose the simplest option, or we're seeing a slowly
   evolving field that happens to be near −1 today.

### A22. The "why now" problem revisited

In ΛCDM, dark energy becomes dominant at z ~ 0.3 — roughly when
observers appear. Coincidence? Tracker quintessence models
address this by having the field track the dominant background
component: during radiation era w ≈ 1/3, during matter era w ≈ 0,
then transitions to w ≈ −1 when the field's energy density
becomes comparable to matter's. This "tracking" solution makes
the transition epoch less coincidental but requires specific
potential shapes (exponential, inverse power-law) that themselves
need explanation.

The anthropic explanation: observers can only exist in universes
where structure forms — which requires a long matter-dominated
era followed by a not-too-rapid late expansion. Universes with
ρ_Λ too large expand too fast for galaxies; too small recollapse
before observers evolve. We necessarily find ourselves near the
boundary — the "why now" is answered by selection, not dynamics.

### A23. What would falsify ΛCDM dark energy?

Definitive evidence against a cosmological constant would be:

- **w(z) evolution** measured at >5σ by DESI/Euclid/Roman.
- **Phantom crossing** w < −1 detected.
- **Clustering of dark energy** detected via ISW or lensing.
- **Modified gravity signatures**: γ ≠ 0.55, fifth forces,
  GW speed ≠ c (already ruled out for many models by GW170817).
- **Big Rip precursor**: sudden change in expansion rate.

Conversely, ΛCDM dark energy would be strongly confirmed by:

- w = −1 to <1% across 0 < z < 2.
- No clustering, no fifth force, standard growth index γ ≈ 0.55.
- Consistent distances from all probes (SNe, BAO, lensing, GWs).

The dark-energy problem thus sits at the intersection of
observational precision cosmology and fundamental theory: the
data are excellent, the model is simple, and the explanation —
if any exists beyond "that's just what vacuum energy is" —
remains one of the deepest mysteries in all of physics.

### A24. Cross-references

Related treatises: AA-20-354 (ΛCDM), AA-20-355 (alternative
cosmological models), AA-20-357 (Hubble tension), AA-20-359
(cosmic fate — phantom energy leads to Big Rip), AA-22 (dark
matter and dark energy particle physics), AA-44 (unsolved
problems — dark energy is UP entry).

### A25. Historical development of the dark energy concept

The cosmological constant was introduced by Einstein in 1917 to
allow a static universe — he later called it his "biggest
blunder" after Hubble's discovery of expansion. Lemaitre
(1934) reinterpreted it as vacuum energy with negative pressure.
The modern revival came from two directions: (1) quantum field
theory predicted vacuum energy should exist but with absurdly
large magnitude; (2) the 1998 supernova results showed the
universe accelerating — requiring negative-pressure component.
Peebles & Ratra (1988) and Wetterich (1988) independently
proposed scalar-field dark energy (quintessence) before the
acceleration discovery, motivated by the cosmological constant
problem. The term "dark energy" was coined by Turner (1998)
to encompass any mechanism producing accelerated expansion.
Since then the field has bifurcated into "explain the value"
(vacuum energy, anthropic) and "explain the dynamics" (scalar
fields, modified gravity) research programs.
## 12. Bibliography

**Books**
- Amendola & Tsujikawa, *Dark Energy*, Cambridge UP, 2010.
- Weinberg, *Cosmology*, 2008.

**Original papers**
- Perlmutter et al. (1999), *ApJ* 517, 565.
- Riess et al. (1998), *AJ* 116, 1009.
- Planck Collaboration (2020), *A&A* 641, A6.
- DESI Collaboration (2024), arXiv:2404.03002 (BAO).

**Reviews**
- Frieman, Turner & Huterer (2008), *ARA&A* 46, 385.
- Trodden & Carroll (2024), *Rep. Prog. Phys.* 87, 086901.

## 13. Glossary

- **Dark energy**: component causing acceleration.
- **Cosmological constant Λ**: vacuum energy, w = −1.
- **Equation of state w**: p = wρc².
- **Quintessence**: scalar-field dark energy.
- **Phantom**: w < −1, Big Rip.
- **CPL parametrization**: w(a) = w₀ + w_a(1−a).
- **DESI**: Dark Energy Spectroscopic Instrument.

## 14. Equation Index

| Equation | Content |
|---|---|
| w = p/(ρc²) | Equation of state |
| w < −1/3 | Acceleration condition |
| H² = H₀²ΣΩ_i f_i(z) | Friedmann with DE |
| f(z) = (1+z)^{3(1+w)} | Constant-w evolution |
| w(a) = w₀ + w_a(1−a) | CPL parametrization |
| ρ_Λ = Λc²/(8πG) | Vacuum energy density |

## 15. Suggested Further Study

Domains 352 (inflation), 354 (ΛCDM), 355 (alternatives), 356
(parameter estimation), 359 (cosmic fate).


## Extended Application — Dark Energy and Cosmic Acceleration

Dark energy is the mysterious component driving the
accelerated expansion of the universe, comprising ~68% of
the total energy density. Its nature is unknown, but its
effects are measured precisely.

**The evidence** comes from Type Ia supernovae: distant
supernovae are fainter than expected in a matter-only
universe, indicating that the expansion is accelerating.
This was discovered independently by two teams in 1998
(Riess et al.; Perlmutter et al.) and confirmed by subsequent
observations.

**The cosmological constant** (Λ) is the simplest explanation:
a constant energy density with negative pressure (w = −1)
that drives acceleration. In ΛCDM, Λ is a fundamental
constant of nature, but its observed value (~10^-123 in
Planck units) is absurdly small compared to theoretical
predictions — the "cosmological constant problem."

**Dynamical dark energy** is an alternative: a scalar field
(quintessence) with time-varying density and equation of
state. Current data are consistent with w = −1 but leave
room for w ≠ −1 at the ~5% level.

**The fate of the universe** depends on the nature of dark
energy. If w = −1 (cosmological constant), the universe
expands forever with accelerating expansion. If w < −1
(phantom energy), the expansion accelerates without bound,
leading to a "Big Rip" in which all structures are torn
apart.

Dark energy is thus both the dominant component of the
universe and its greatest mystery — understanding it is the
central challenge of modern cosmology.

## Synthesis — Cosmology as an Integrated Science

These topics — alternative models, cosmic age, inflation, the
CMB, dark energy, dark matter, expansion, foundations,
homogeneity, the Hubble–Lemaître law, nucleosynthesis,
recombination, the cosmological principle, and the Hubble
tension — are not isolated subjects but components of a
unified cosmological framework. The standard model (ΛCDM)
connects the early universe (inflation, nucleosynthesis,
recombination) to the present day (expansion, structure
formation, dark energy) through a web of observational
constraints. Its successes are remarkable, but its tensions
— the Hubble tension, the σ_8 tension, the small-scale
problems — suggest that the model may be incomplete. The
future of cosmology lies in resolving these tensions through
improved observations and theoretical innovation.
