---
domain_id: AA-20-355
title: Alternative Cosmological Models
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [CONTESTED, SPECULATIVE, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/alternative_cosmological_models.md
document_type: document
last_reviewed: 2026-11-24
---

# 355. Alternative Cosmological Models

## Abstract

ΛCDM is the standard cosmological model, but it is not unique.
Decades of theoretical work have produced alternative models that
either modify the contents (dynamical dark energy, warm/self-interacting
dark matter, massive neutrinos), modify gravity (f(R), DGP, scalar-
tensor theories, MOND), or replace the Big Bang paradigm entirely
(bouncing cosmologies, ekpyrotic/cyclic models, steady-state,
string gas cosmology, varying constants). Each alternative is
constrained by the same observations that support ΛCDM: the CMB,
supernovae, BAO, weak lensing, and large-scale structure. This
treatise surveys the major alternative frameworks, their
motivations, their current status against observations, and why
ΛCDM remains the default despite its unresolved problems. Most
alternatives are CONTESTED or disfavored but not definitively
excluded; some address specific tensions (Hubble, S₈) at the cost of
introducing new fine-tuning or instabilities.

## Keywords

alternative cosmology, modified gravity, dynamical dark energy,
quintessence, phantom energy, f(R) gravity, DGP, MOND, bouncing
cosmology, ekpyrotic, steady-state, varying constants, Chaplygin
gas, tachyon, warm dark matter

---

## 1. Definition and Scope

An **alternative cosmological model** is any framework that differs
from ΛCDM in its matter/energy content, gravitational theory, or
initial conditions, while attempting to reproduce (or improve upon)
the observational successes of the standard model. Alternatives fall
into three broad categories:

1. **Modified matter/energy content**: dynamical dark energy
   (quintessence, phantom, Chaplygin gas, tachyons), non-standard
   dark matter (warm, self-interacting, fuzzy, axion), extra
   relativistic species.
2. **Modified gravity**: f(R) gravity, scalar-tensor theories,
   DGP braneworld, Horndeski/Galileon theories, MOND and TeVeS.
3. **Alternative cosmogenesis**: bouncing universes, ekpyrotic
   cyclic models, steady-state/quasi-steady-state, string gas
   cosmology, varying constants (VSL, varying α).

Scope: the motivation for each class, the key equations, current
observational constraints, and why ΛCDM persists.

## 2. Why Consider Alternatives?

ΛCDM is remarkably successful but has unresolved problems:

- **The cosmological constant problem**: Λ ~ 10⁻¹² eV⁴ vs. expected
  ~10⁷¹ eV⁴ from quantum vacuum energy — a ~120-order-of-magnitude
  discrepancy.
- **The coincidence problem**: why does dark energy dominate *now*?
- **The Hubble tension**: ~5σ discrepancy between early and late H₀.
- **The S₈ tension**: ~2–3σ in weak lensing structure amplitude.
- **Small-scale problems**: missing satellites, core–cusp,
  too-big-to-fail.
- **The nature of dark matter**: no direct detection; particle
  identity unknown.

Alternatives attempt to address one or more of these. Most succeed
partially at best.

## 3. Dynamical Dark Energy

### 3.1 Quintessence

A scalar field φ rolling down a potential V(φ), with

    w_φ = (φ̇²/2 − V)/(φ̇²/2 + V),

can produce −1 < w < 0, evolving with time. Tracker solutions
(Ratra–Peebles 1988) naturally approach w ~ −0.7 today regardless of
initial conditions, addressing the coincidence problem partially.
Observational constraints: w = −1.03 ± 0.03 (Planck+Pantheon),
w₀ = −0.8 ± 0.1, w_a consistent with 0 (DESI 2024 hints of evolution
at ~2–3σ — CONTESTED). Quintessence does not solve the cosmological
constant problem (still requires fine-tuned potential).

### 3.2 Phantom energy

Fields with negative kinetic energy produce w < −1. Phantom energy
drives the universe toward a **Big Rip** (see cosmic_fate.md):
dark energy density increases with time, eventually tearing apart
galaxies, stars, and atoms. Current constraints: w > −1.1 (95%,
combined CMB+SNe+BAO). Phantom models suffer from quantum
instabilities (Ostrogradsky instability) — CONTESTED viability.

### 3.3 Chaplygin gas

A unified dark matter/energy model with equation of state

    p = −A/ρ,

interpolating between dust (early) and cosmological constant (late).
Original Chaplygin gas is ruled out by structure formation (it
clusters too much at late times); generalized Chaplygin gas
(GCG) with p = −A/ρ^α survives only for α ≈ 0 (i.e., ΛCDM) —
effectively excluded.

### 3.4 Tachyon dark energy

A tachyon field from string theory with Lagrangian
L = −V(φ)sqrt(1 − ∂φ∂φ) produces w = φ̇² − 1, ranging from −1 (early)
to 0 (late). Can fit observations but lacks a compelling particle-
physics motivation; indistinguishable from quintessence
observationally.

### 3.5 k-essence

Scalar fields with non-canonical kinetic energy L = K(φ)X − V(φ)
(X = −½∂φ∂φ) can produce w crossing −1 without instabilities.
Strongly constrained by CMB and growth data.

## 4. Modified Dark Matter

### 4.1 Warm dark matter (WDM)

Dark matter particles with masses ~keV (sterile neutrinos, thermal
relics) have larger free-streaming lengths, suppressing small-scale
power. Could address missing satellites. Constraints: Lyman-α
forest limits m_WDM ≳ 3–5 keV (depending on production); X-ray
observations constrain sterile neutrino decay. WDM does not address
the cosmological constant problem.

### 4.2 Self-interacting dark matter (SIDM)

Dark matter with elastic self-interactions (cross-section
σ/m ~ 0.1–10 cm²/g) thermalizes halo cores, addressing core–cusp
and too-big-to-fail. Constraints: Bullet Cluster and El Gordo
require σ/m ≲ 1–2 cm²/g; cluster mergers and halo shapes limit
σ/m ≲ 0.1 cm²/g at cluster scales. SIDM is viable but requires
velocity-dependent cross-sections to satisfy all constraints.

### 4.3 Fuzzy / ultralight dark matter

Axion-like particles with m ~ 10⁻²² eV have de Broglie wavelengths
~kpc, suppressing small-scale structure and producing soliton cores
in galaxies. Constraints: Lyman-α forest (m ≳ 10⁻²¹ eV), high-z
galaxies, EDGES 21-cm (which originally motivated fuzzy DM but is
now contested). Viable but tightly constrained.

### 4.4 Axion dark matter

QCD axions or axion-like particles with m ~ 10⁻⁵–10⁻³ eV produced
non-thermally via the misalignment mechanism. Excellent cold dark
matter candidate; searches (ADMX, ABRACADABRA) ongoing. Does not
address cosmological constant problem.

## 5. Modified Gravity

### 5.1 f(R) gravity

Replace the Ricci scalar R in the Einstein–Hilbert action with a
general function f(R). The simplest viable model, f(R) = R +
αR² (Starobinsky), produces inflation. For late-time acceleration,
models like f(R) = R − μ⁴/R or designer f(R) can mimic ΛCDM
background evolution while modifying structure growth. Constraints:
- Solar System tests (PPN parameters) require screening
  mechanisms (chameleon, symmetron).
- CMB + weak lensing constrain f_R₀ ≲ 10⁻⁵.
- f(R) cannot fully replace dark matter (still need CDM for
  structure formation).

### 5.2 Scalar-tensor theories

Generalizations with a scalar field coupled to gravity
(Brans–Dicke, Horndeski, Galileon). The most general healthy
second-order scalar-tensor theory is Horndeski gravity; beyond that,
DHOST theories. These can produce cosmic acceleration and modified
growth. Strongly constrained by gravitational-wave observations
(GW170817: speed of gravity = speed of light to ~10⁻¹⁵) and CMB.

### 5.3 DGP braneworld

In the Dvali–Gabadadze–Pirielli model, our 4D universe is a brane in
5D bulk gravity. Gravity "leaks" into extra dimensions at large
scales, modifying the Friedmann equation to

    H² = (8πG/3)ρ + H/r_c

where r_c is the crossover scale. The self-accelerating branch has a
ghost instability (CONTESTED viability); the normal branch requires
a cosmological constant anyway.

### 5.4 MOND and TeVeS

Modified Newtonian Dynamics (Milgrom 1983) modifies gravity at low
accelerations (a < a₀ ≈ 1.2 × 10⁻¹⁰ m/s²) to explain galaxy rotation
curves without dark matter. TeVeS (Bekenstein 2004) is a
relativistic covariant version. MOND works remarkably well for
galaxy rotation curves but fails on cluster scales, CMB, and
large-scale structure — cannot replace dark matter. Constrained by
weak lensing (mass follows light in MOND, contrary to Bullet
Cluster) and CMB acoustic peaks.

### 5.5 Massive gravity / bigravity

Giving the graviton a mass modifies gravity at large scales. Ghost
instabilities plagued early models; dRGT massive gravity (2010)
avoids them but has a no-go theorem for flat FLRW solutions. Viable
variants exist but are tightly constrained.

## 6. Alternative Cosmogenesis

### 6.1 Bouncing cosmologies

Replace the Big Bang singularity with a bounce from a prior
contracting phase. Models include:
- **Matter bounce**: matter-dominated contraction produces
  scale-invariant perturbations.
- **Ekpyrotic/cyclic** (Khoury et al. 2001): brane collisions in
  string theory; produces nearly scale-invariant spectrum but
  requires fine-tuned potentials.
- **Loop quantum cosmology**: quantum gravity effects produce a
  bounce at Planck density.
- **String gas cosmology**: thermal string fluctuations.

All face challenges: matching the detailed CMB spectrum (especially
non-Gaussianity and tensor modes), avoiding anisotropy problems in
the contracting phase, and connecting to BBN.

### 6.2 Steady-state and quasi-steady-state

The Bondi–Gold–Hoyle steady-state model (1948) proposed continuous
creation of matter to maintain constant density despite expansion.
Ruled out by CMB discovery (1965) and radio source counts. The
quasi-steady-state model (Hoyle–Narlikar) attempted revival with
mini-bangs; ruled out by CMB and abundance constraints.

### 6.3 Varying constants

- **Varying speed of light (VSL)**: c varies in early universe,
  solving horizon problem without inflation; constrained by CMB
  spectral distortions and BBN.
- **Varying fine-structure constant**: α varies with time/space;
  some quasar absorption claims (Webb et al.) are CONTESTED;
  Oklo natural reactor gives |Δα/α| < 10⁻⁷ over 2 Gyr.
- **Scalar-tensor varying-G**: Brans–Dicke theory; constrained by
  solar system tests (γ = 1 to ~10⁻⁵).

### 6.4 Cyclic / conformal models

Penrose's conformal cyclic cosmology proposes infinite cycles of
epochs; the "bang" is a smooth continuation. SPECULATIVE, not
quantitatively predictive.

## 7. Early Dark Energy

A proposed resolution to the Hubble tension (domain 357): a scalar
field contributing ~10% of the energy density briefly before
recombination, then decaying. This increases the sound horizon at
recombination, allowing a higher H₀. Models exist but require
fine-tuning and may conflict with CMB polarization data (CONTESTED).

## 8. Observational Constraints

All alternatives are tested against the same data as ΛCDM:

| Probe | What it constrains | Key bound |
|-------|-------------------|-----------|
| CMB | Background + perturbations | Ω_k < 0.005, n_s = 0.965, r < 0.036 |
| SNe Ia | Distance–redshift | w = −1.03 ± 0.03 |
| BAO | Expansion history | w_a consistent with 0 |
| Weak lensing | Growth σ₈, S₈ | S₈ ≈ 0.76–0.83 (tension) |
| Lyman-α | Small-scale power | m_WDM ≳ 3–5 keV |
| Solar system | Modified gravity | f_R₀ < 10⁻⁵, γ = 1 |
| GW170817 | Gravity speed | c_g = c to 10⁻¹⁵ |
| BBN | ω_b | ω_b = 0.022–0.024 |

No alternative currently fits all data better than ΛCDM.

## 9. Major Contributors

- **Ratra & Peebles (1988)**: tracker quintessence.
- **Caldwell, Kamionkowski & Weinberg (2003)**: phantom energy.
- **Buchert et al. (2000)**: Chaplygin gas.
- **Capozziello, Carroll, Dvali & Turner (2003)**: f(R) dark energy.
- **Dvali, Gabadadze & Piran (2000)**: DGP model.
- **Bekenstein (2004)**: TeVeS.
- **de Rham, Gabadadze & Tolley (2011)**: dRGT massive gravity.
- **Khoury, Ovrut, Steinhardt & Turok (2001)**: ekpyrotic scenario.
- **Brans & Dicke (1961)**: scalar-tensor theory.
- **Starobinsky (1980)**: R² inflation (also modified gravity).

## 10. Current Status

ΛCDM remains the default because:
1. It fits all major observations with only six parameters.
2. No alternative fits better while remaining theoretically
   consistent.
3. Many alternatives merely reparameterize ΛCDM (quintessence with
   w ≈ −1 is observationally indistinguishable from Λ).
4. Alternatives often introduce new fine-tuning or instabilities.

However, alternatives remain active research areas, especially for:
- Resolving the Hubble tension (early dark energy).
- Addressing small-scale problems (SIDM, WDM, fuzzy DM).
- UV-complete theoretical frameworks (string theory, modified
  gravity).
- Explaining the cosmological constant problem.

## 11. Uncertainties and Limitations

- The space of alternatives is vast; only a small fraction has been
  explored.
- Many alternatives are degenerate with ΛCDM at current precision.
- Screening mechanisms in modified gravity are often fine-tuned.
- Quantum consistency of many alternatives (phantom, Galileon) is
  questionable.
- The cosmological constant problem is not solved by any alternative
  — dynamical dark energy still requires a small energy scale.

## 12. Unsolved Problems

- Is there a theoretically consistent alternative to Λ that solves
  the cosmological constant problem?
- Can modified gravity explain cosmic acceleration without dark
  energy while passing all local tests?
- What dark matter model best fits all scales?
- Can any alternative resolve the Hubble tension without breaking
  CMB fits?
- Are there viable bouncing cosmologies that match CMB precision?

## 13. Interdisciplinary Relationships

- **Particle physics**: axion DM, sterile neutrinos, supersymmetry.
- **String theory**: brane cosmology, string gas, landscape.
- **Quantum gravity**: loop quantum cosmology, asymptotic safety.
- **Modified gravity**: tested by solar system, binary pulsars, GWs.
- **Observational cosmology**: all alternatives tested against same
  data as ΛCDM.

## 14. Future Directions

- **Euclid, LSST, DESI**: precision tests of w(z), growth, modified
  gravity.
- **CMB-S4, Simons Observatory**: B-modes, lensing, τ.
- **Gravitational waves**: standard sirens, modified gravity tests,
  primordial tensor modes.
- **21-cm cosmology**: high-z structure, dark ages.
- **Laboratory tests**: fifth-force searches, axion detection,
  sterile neutrino searches.
- **Theoretical**: UV-complete models, quantum consistency, screening
  mechanisms.

## 15. Comprehensive Synthesis

Alternative cosmological models represent the ongoing search for
physics beyond ΛCDM. They address specific problems — dynamical
dark energy for the coincidence problem, modified gravity for the
cosmological constant problem, non-standard dark matter for small-
scale issues, and bouncing models for the singularity — but none has
yet matched ΛCDM's comprehensive success. Most are CONTESTED or
disfavored by current data; some (quintessence, SIDM, axion DM)
remain viable but indistinguishable from ΛCDM at present precision.

The persistence of ΛCDM despite its problems reflects both its
remarkable empirical success and the difficulty of constructing
alternatives that are theoretically consistent and observationally
distinguishable. The next generation of surveys and gravitational-
wave observatories will either reveal deviations from ΛCDM or
constrain alternatives to an even smaller region of parameter space.
Until then, ΛCDM remains the standard against which all
alternatives are measured.

## 16. Detailed Model Analysis

### 16.1 Quintessence in detail

The quintessence Lagrangian is

    L = (1/2) ∂_μ φ ∂^μ φ − V(φ)

The equation of state is

    w_φ = (φ̇²/2 − V)/(φ̇²/2 + V)

which ranges from −1 (when V dominates) to +1 (when kinetic energy
dominates). For slow-roll (φ̇² ≪ V), w ≈ −1 + (2/3)ε_V where
ε_V = (M_pl²/2)(V'/V)² is the potential slow-roll parameter.

**Tracker solutions**: for potentials like V ∝ φ^{−α} or
V ∝ exp(−λφ/M_pl), the field tracks the dominant background
equation of state until recent times, then freezes at w ≈ −1.
This addresses the coincidence problem partially — the field
naturally comes to dominate at late times regardless of initial
conditions.

**Observational constraints**: Planck+Pantheon+BAO give w₀ =
−0.8 ± 0.1, w_a = −0.4 ± 0.4 (CPL parametrization). Quintessence
with w(z) evolving is allowed but not required. The simplest
quintessence models are indistinguishable from ΛCDM at current
precision.

### 16.2 f(R) gravity in detail

The f(R) action is

    S = (1/16πG) ∫ d⁴x √−g f(R) + S_m

The field equations are fourth-order in general, but can be
recast as second-order by introducing a scalar degree of freedom
f_R = df/dR. The model f(R) = R + αR² produces Starobinsky
inflation; for late-time acceleration, designer f(R) models are
constructed to reproduce a given expansion history.

**Constraints**:
- Solar System: the PPN parameter γ = 1 to ~10⁻⁵ (Cassini).
  f(R) must satisfy |f_R₀| ≲ 10⁻⁶ locally, requiring screening
  (chameleon, symmetron, Vainshtein).
- Cosmology: CMB + weak lensing constrain f_R₀ ≲ 10⁻⁵.
- Structure formation: f(R) enhances growth on small scales;
  must be consistent with RSD and weak lensing.

**Key point**: f(R) modifies gravity but does not replace dark
matter — CDM is still needed for structure formation.

### 16.3 DGP in detail

The DGP Friedmann equation on the self-accelerating branch is

    H² = (8πG/3)ρ + H/r_c

where r_c = M_pl²/(2M_5³) is the crossover scale. At high
density (early universe), the standard term dominates; at low
density (late times), the H/r_c term drives acceleration without
Λ. The model has a ghost instability on the self-accelerating
branch (CONTESTED viability). The normal branch requires Λ anyway.

### 16.4 MOND in detail

MOND modifies Newton's second law at low accelerations:

    a μ(a/a₀) = a_N,   μ(x) → 1 for x ≫ 1, μ(x) → x for x ≪ 1

where a₀ ≈ 1.2 × 10⁻¹⁰ m/s² is the critical acceleration. This
explains galaxy rotation curves without dark matter. However:
- MOND fails on cluster scales (still need dark matter).
- MOND cannot explain CMB acoustic peaks or large-scale structure.
- TeVeS (relativistic MOND) is constrained by weak lensing.
- MOND predicts a specific mass–light relation that fails for
  some galaxies.

MOND is a successful phenomenological model for galaxy scales but
cannot replace dark matter cosmologically.

### 16.5 Warm dark matter in detail

WDM particles (keV-scale) have thermal velocities that suppress
small-scale structure. The free-streaming length is

    λ_fs ≈ 0.1 Mpc (m_WDM/1 keV)^{−1}

For m_WDM ~ 3–5 keV, λ_fs ~ 0.02–0.03 Mpc — enough to suppress
satellite counts but not galaxy-scale structure. Constraints:
- Lyman-α forest: m_WDM ≳ 3–5 keV.
- X-ray observations: sterile neutrino decay limits.
- High-z galaxies: JWST may constrain further.

WDM addresses missing satellites but not the cosmological constant
problem or other tensions.

### 16.6 Self-interacting dark matter in detail

SIDM has elastic self-interactions with cross-section σ/m. The
interaction thermalizes halo cores, producing constant-density
cores instead of cusps. Constraints:
- Bullet Cluster and El Gordo: σ/m ≲ 1–2 cm²/g (cluster scales).
- Halo shapes: σ/m ≲ 0.1 cm²/g (cluster scales).
- Dwarf galaxies: σ/m ~ 0.5–10 cm²/g preferred.

Velocity-dependent cross-sections (σ/m ∝ 1/v) can satisfy all
constraints: high at dwarf galaxy velocities, low at cluster
velocities.

## 17. Theoretical Motivation for Alternatives

### 17.1 The cosmological constant problem

The observed Λ ~ 10⁻¹² eV⁴ is ~120 orders of magnitude below the
Planck-scale vacuum energy expected from quantum field theory.
This is the deepest problem in cosmology. Alternatives attempt to:
- Explain why Λ is small (e.g., anthropic selection in multiverse).
- Replace Λ with dynamical dark energy (doesn't solve fine-tuning).
- Modify gravity so that acceleration arises from geometry
  (doesn't explain why acceleration is so weak).

No alternative has solved this problem.

### 17.2 The coincidence problem

Why does dark energy dominate *now*, when the universe is ~13.8
Gyr old? In ΛCDM, this is a coincidence — Ω_Λ and Ω_m are
comparable only for a brief period. Alternatives:
- Tracker quintessence: field naturally dominates at late times.
- Coupled dark energy: interaction between DM and DE.
- Anthropic selection: we observe when DE dominates because
  structure formation requires matter domination first.

### 17.3 Small-scale problems

Missing satellites, core–cusp, too-big-to-fail motivate WDM, SIDM,
fuzzy DM, or improved baryonic physics. These are small-scale
issues; ΛCDM works well on large scales.

## Depth-Expansion Addendum (2026-11-24)

### A1. Why alternatives to ΛCDM?

ΛCDM is remarkably successful but has deep problems:

- **Dark energy nature**: what is it? (cosmological
  constant? quintessence? modified gravity?)
- **Dark matter nature**: what particle? (WIMP? axion?
  something else?)
- **Hubble tension**: H₀ local vs. CMB ~5σ.
- **S₈ tension**: σ₈√Ω_m lower than CMB predicts.
- **Fine-tuning**: why is ρ_Λ ~ 10⁻⁴⁷ GeV⁴?
- **Coincidence**: why is Ω_Λ ~ Ω_m today?
- **Initial conditions**: inflation parameters.

Alternatives attempt to address these — either by
modifying expansion (dark energy alternatives), gravity
(modified gravity), or matter content (DM alternatives).

### A2. Dark energy alternatives — detailed

**wCDM** (constant w ≠ −1):
- w = −1 is Λ; w ≠ −1 is dynamical dark energy.
- Constraints: w = −1.03 ± 0.03 — consistent with Λ.
- Simple extension; viable.

**CPL parameterization**:
- w(a) = w₀ + w_a(1−a); allows evolution.
- DESI hints: w₀ ≈ −0.8, w_a ≈ −1 — PRELIMINARY.
- If confirmed, indicates evolving dark energy.

**Quintessence** (scalar field):
- Canonical scalar field φ with potential V(φ).
- w = (½φ̇² − V)/(½φ̇² + V) ∈ [−1, 1].
- Tracker solutions: w tracks background then → −1.
- Exponential, inverse power-law, SUGRA potentials.
- Viable but degenerate with Λ observationally.

**k-essence**:
- Non-canonical kinetic term; w can cross −1.
- L = f(φ)X − V(φ), X = ½∂μφ∂^μφ.
- Viable but requires fine-tuning.

**Phantom energy** (w < −1):
- Negative kinetic energy; violates energy conditions.
- Quantum instability issues.
- Big Rip if w stays < −1.
- Disfavored but not ruled out.

**Chaplygin gas**:
- p = −A/ρ; unifies DM + DE.
- w → 0 early, w → −1 late.
- Ruled out by structure formation (excessive
  clustering, oscillations).

### A3. Modified gravity — detailed

**f(R) gravity**:
- Replace R with f(R) in Einstein–Hilbert action.
- Hu–Sawicki, Starobinsky models.
- Must pass Solar System tests (Chameleon screening).
- Predicts γ ≠ 0.55 — detectable.

**Scalar-tensor theories**:
- Brans–Dicke, Horndeski, Galileon.
- Scalar field couples to gravity.
- GW170817 ruled out many (c_g = c).

**DGP braneworld**:
- Gravity leaks into extra dimension.
- Self-accelerating branch; ruled out by data.

**MOND** (Modified Newtonian Dynamics):
- Replaces DM with modified dynamics at low a.
- Explains rotation curves but fails clusters/CMB.
- Relativistic extensions (TeVeS) partially viable.

### A4. Inhomogeneous cosmologies

**Lemaître–Tolman–Bondi (LTB)**:
- Spherically symmetric inhomogeneous.
- We could be near center of void.
- Must reduce to FLRW on large scales.
- Constrained by CMB + structure formation.

**Timescape cosmology**:
- Buchert's averaging proposal.
- Void-dominated expansion mimics Λ.
- Quantitative predictions differ from ΛCDM.
- CONTESTED — most find ~1% effects.

**Swiss-cheese models**:
- Voids + walls; apparent acceleration possible.
- Must match observations — constrained.

**Backreaction**:
- Averaging inhomogeneities affects expansion.
- Most analyses find ~1% effects — too small for Λ.

### A5. Bouncing/cyclic cosmologies

**Big Bounce**:
- Contracting → bounce → expanding.
- Avoids singularity; requires modified gravity
  or quantum effects.
- Ekpyrotic: brane collision.
- Must reproduce BBN + CMB.

**Cyclic cosmology**:
- Repeated expansion/contraction cycles.
- Entropy problem: each cycle must reset.
- Highly speculative.

**Conformal cyclic cosmology** (Penrose):
- Future infinity = past Big Bang.
- Extremely speculative; no observational tests.

### A6. Brane cosmology

**Extra dimensions**:
- Our universe is 3-brane in higher-dimensional bulk.
- Modified Friedmann equation at high energy.
- Kaluza–Klein particles, braneworld DM.

**RS models** (Randall–Sundrum):
- Warped extra dimension.
- Gravity localized on brane.
- Constraints from tabletop gravity tests.

**DGP**:
- Induced gravity on brane.
- Self-accelerating branch; ruled out.

Status: viable in principle but constrained — no
direct evidence for extra dimensions.

### A7. Emergent/unconventional models

**Emergent gravity** (Verlinde):
- Gravity as entropic force.
- DM as elastic response.
- Highly speculative; no quantitative tests.

**Superfluid DM**:
- DM as Bose–Einstein condensate.
- Phonon-mediated forces mimic MOND.
- Interesting but unproven.

**Running vacuum**:
- ρ_Λ varies with time (QFT in curved spacetime).
- Can produce w_eff ≠ −1.
- PRELIMINARY — constrained by data.

**Holographic dark energy**:
- ρ_DE ~ 3c²M_Pl²/L²; L = horizon scale.
- c ~ 0.8 fits data.
- Lacks microscopic derivation.

### A8. Comparison — observational status

| Model | w today | Key test | Status |
|---|---|---|---|
| ΛCDM | −1 | all | best fit |
| wCDM | const ≠ −1 | w(z) | viable |
| CPL | w₀+w_a(1−a) | w(z) | PRELIMINARY |
| Quintessence | −1 to −1/3 | w(z), γ | viable |
| Phantom | < −1 | w < −1 | disfavored |
| f(R) | effective −1 | γ ≠ 0.55 | constrained |
| MOND | n/a | rotation curves | fails clusters |
| LTB | n/a | isotropy | constrained |
| Bounce | n/a | BBN, CMB | speculative |

### A9. The multiverse — radical alternative

**Eternal inflation**:
- Inflation never ends; pocket universes.
- Different constants, physics in each pocket.
- Anthropic selection explains our parameters.

**String landscape**:
- 10^{500} vacua; different ρ_Λ.
- Only ~10^{-123} habitable — we live in one.

**Many-worlds**:
- Quantum branches; all outcomes occur.

Status: SPECULATIVE — no direct evidence, but
theoretically motivated; may be untestable.

### A10. Why ΛCDM remains best

Despite alternatives, ΛCDM wins because:

- **Simplicity**: 6 parameters, fits all data.
- **Predictive power**: structure formation, CMB,
  BAO, SNe all consistent.
- **No free parameters**: Λ is determined by
  observations; alternatives have more.
- **Occam's razor**: simplest model that works.

Alternatives must either match ΛCDM predictions
(effectively indistinguishable) or be ruled out.

### A11. Future discrimination

Next-generation surveys will distinguish models:

- **DESI**: w(z) to ~5%; evolving dark energy?
- **Euclid**: γ (growth index); modified gravity?
- **LSST**: SNe + lensing; dark energy evolution.
- **CMB-S4**: tighter parameters; early universe.
- **Standard sirens**: independent distance probes.

Goal: either confirm ΛCDM to unprecedented precision
or reveal deviations requiring new physics.

### A12. Summary

Alternative cosmological models explore possibilities
beyond ΛCDM — evolving dark energy (quintessence,
k-essence), modified gravity (f(R), scalar-tensor,
MOND), inhomogeneous cosmologies (LTB, timescape),
bouncing/cyclic scenarios, brane cosmology, and the
multiverse. Each attempts to address ΛCDM's problems
(dark sector nature, tensions, fine-tuning) but faces
strong observational constraints. ΛCDM remains the
best fit — alternatives must match its predictions or
be ruled out. The next decade of precision cosmology
will either confirm the standard model or reveal the
first cracks in its foundation.

## 18. Bibliography

### Review articles
- Joyce, A., Lombriser, L., & Schmidt, F. 2016, "Dark energy vs.
  modified gravity", Ann. Rev. Nucl. Part. Sci. 66, 95.
- Koyama, K. 2016, "Cosmological tests of modified gravity", Rep.
  Prog. Phys. 79, 046902.
- Bull, P., et al. 2016, "Beyond ΛCDM: problems, solutions, and the
  road ahead", Phys. Dark Univ. 12, 56.
- Capozziello, S., & De Laurentis, M. 2011, "Extended theories of
  gravity", Phys. Rep. 509, 167.

### Original papers
- Ratra, B., & Peebles, P. J. E. 1988, "Cosmological consequences of
a rolling homogeneous scalar field", Phys. Rev. D 37, 3406.
- Caldwell, R. R., Kamionkowski, M., & Weinberg, N. N. 2003,
  "Phantom energy: dark energy with w < −1 causes a cosmic doomsday",
  Phys. Rev. Lett. 91, 071301.
- Dvali, G., Gabadadze, G., & Piran, T. 2000, "4D gravity on a brane
  in 5D Minkowski space", Phys. Lett. B 485, 208.
- Bekenstein, J. D. 2004, "Relativistic gravitation theory for the
  MOND paradigm", Phys. Rev. D 70, 083509.
- de Rham, C., Gabadadze, G., & Tolley, A. J. 2011, "Resummation of
  massive gravity", Phys. Rev. Lett. 106, 231101.
- Khoury, J., Ovrut, B. A., Steinhardt, P. J., & Turok, N. 2001,
  "The ekpyrotic universe: colliding branes and the origin of the
  hot big bang", Phys. Rev. D 64, 123522.

### Data releases
- Planck Collaboration 2020, Planck 2018 results.
- Pantheon+ Collaboration 2022.
- DESI Collaboration 2024.
- LIGO/Virgo GW170817 (Abbott et al. 2017, ApJ 848, L13).

## 17. Glossary

- **Quintessence**: dynamical dark energy scalar field.
- **Phantom energy**: dark energy with w < −1, causing Big Rip.
- **Chaplygin gas**: unified DM/DE model with p = −A/ρ.
- **f(R) gravity**: modified gravity with general Ricci scalar.
- **DGP**: braneworld model with induced gravity on brane.
- **MOND**: modified Newtonian dynamics at low acceleration.
- **TeVeS**: relativistic covariant MOND.
- **Ekpyrotic**: cyclic brane-collision cosmology.
- **VSL**: varying speed of light.
- **Early dark energy**: transient DE before recombination.

## 18. Equation and Symbol Index

- w_φ = (φ̇²/2 − V)/(φ̇²/2 + V): quintessence equation of state.
- H² = (8πG/3)ρ + H/r_c: DGP Friedmann equation.
- a₀ ≈ 1.2 × 10⁻¹⁰ m/s²: MOND acceleration scale.
- f(R): modified Ricci scalar function.
- σ/m ~ 0.1–10 cm²/g: SIDM cross-section.
- m_WDM ≳ 3–5 keV: warm dark matter mass limit.
- m ~ 10⁻²² eV: fuzzy dark matter mass.
- w = −1.03 ± 0.03: dark energy equation of state (observed).
- w₀ = −0.8 ± 0.1, w_a: CPL parametrization.

## 19. Suggested Further Study

- Joyce, Lombriser & Schmidt (2016) for modified gravity review.
- Koyama (2016) for cosmological tests of modified gravity.
- Bull et al. (2016) for comprehensive alternatives review.
- DESI and Euclid papers for current constraints.


## Extended Application — Alternatives to ΛCDM

While ΛCDM is the standard cosmological model, several
alternatives have been proposed to address its tensions and
explain its mysteries. These alternatives fall into several
categories.

**Modified gravity**: f(R) gravity, scalar–tensor theories,
and MOND modify Einstein's equations to explain cosmic
acceleration without dark energy or dark matter. These models
face challenges from Solar System tests and large-scale
structure.

**Dynamical dark energy**: quintessence (a scalar field with
time-varying equation of state) and phantom energy (w < −1)
provide alternatives to the cosmological constant. Current
data are consistent with w = −1 but leave room for
variations.

**Warm dark matter**: lighter dark matter particles (sterile
neutrinos, axions) suppress small-scale structure, potentially
resolving the missing satellites and cusp-core problems.
However, they may conflict with Lyman-α forest constraints.

**Interacting dark matter–dark energy**: models in which
dark matter and dark energy interact can alter the expansion
history and structure formation, potentially resolving
multiple tensions.

**The status of alternatives**: none currently fits the data
better than ΛCDM, but the tensions suggest that the model
may be incomplete. Future observations (LSST, Euclid, Roman)
will provide decisive tests.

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
