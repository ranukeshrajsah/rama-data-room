---
domain_id: AA-LSS-328
title: "Galaxy Bias"
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-lss
keywords: ["galaxy bias", "halo occupation", "clustering", "power spectrum", "large-scale structure"]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, OBSERVATIONALLY INFERRED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/19_LARGE_SCALE_STRUCTURE/galaxy_bias.md
document_type: document
last_reviewed: 2026-11-24
---

# Galaxy Bias

## Abstract

Galaxy bias is the difference between the clustering of galaxies and
the clustering of the underlying dark matter. Galaxies are not
perfect tracers of the mass field — they form in the densest regions
of dark matter haloes, so they cluster more strongly than the matter
distribution. Understanding bias is essential for using galaxy
surveys to constrain cosmology: the observed galaxy power spectrum
P_gg(k) is related to the matter power spectrum P_mm(k) through the
bias, and different galaxy populations have different biases. This
treatise reviews the theory of galaxy bias — from the linear bias
parameter to the halo occupation distribution and assembly bias —
including its physical origin, its scale and redshift dependence,
and its role in cosmological inference.

**Keywords:** galaxy bias, halo occupation distribution, clustering,
power spectrum, linear bias, scale-dependent bias, assembly bias,
galaxy formation, large-scale structure

## 1. Definition and Scope

Galaxy bias is the relation between the spatial distribution of
galaxies and the spatial distribution of dark matter. It is defined
in several ways:

- **Linear bias:** on large scales, the galaxy overdensity δ_g is a
  constant multiple of the matter overdensity δ_m: δ_g = b δ_m, with
  b the linear bias parameter.
- **Power spectrum bias:** P_gg(k) = b² P_mm(k) on large scales.
- **Correlation function bias:** ξ_gg(r) = b² ξ_mm(r) on large
  scales.
- **Halo bias:** the bias of dark matter haloes relative to the
  matter field — galaxies inherit bias from their host haloes [OBSERVATIONALLY INFERRED].
- **Scale-dependent bias:** on small scales, bias is not constant
  but depends on k or r.
- **Stochastic bias:** the galaxy field is not a deterministic
  function of the matter field — there is scatter.
- **Nonlocal bias:** galaxy formation depends on the environment
  over a range of scales, not just the local density.

Bias is the key systematic in using galaxy surveys to constrain
cosmology: without understanding bias, we cannot infer the matter
power spectrum from the galaxy power spectrum.

## 2. Historical Origins

- **1970s:** Peebles and others developed the statistical theory of
  clustering; the concept of bias emerged as a way to relate galaxy
  clustering to matter clustering.
- **1980s:** the cold dark matter paradigm predicted that galaxies
  form in dark matter haloes — the physical origin of bias.
- **1990s:** N-body simulations showed that haloes are biased
  tracers of the matter field; the halo model was developed to
  describe this.
- **2000s:** the halo occupation distribution (HOD) formalism was
  developed to connect haloes to galaxies statistically.
- **2010s–present:** precision measurements of bias from galaxy
  surveys, weak lensing, and simulations constrain galaxy formation
  and cosmology.

## 3. Development of Scientific Understanding

### 3.1 The physical origin of bias

Galaxies form in dark matter haloes, which are biased tracers of the
matter field. The bias arises because:

1. **Halo bias:** haloes form preferentially in overdense regions
   (the peak-background split), so they cluster more strongly than
   the matter field.
2. **Galaxy formation:** galaxies form only in haloes above a
   minimum mass, so they inherit the bias of their host haloes [THEORETICALLY DERIVED].
3. **Assembly bias:** haloes of the same mass can cluster
   differently depending on their formation history and environment.
4. **Stochasticity:** galaxy formation is not deterministic — there
   is scatter in the galaxy–halo relation.

### 3.2 The halo model and HOD

The modern description of galaxy bias is the halo model: galaxies
reside in dark matter haloes, and the galaxy power spectrum is
computed by summing contributions from galaxies within the same
halo (1-halo term) and from distinct haloes (2-halo term). The halo
occupation distribution (HOD) specifies the probability P(N|M) that
a halo of mass M hosts N galaxies of a given type.

### 3.3 Scale and redshift dependence

Bias is not constant:

- **Scale-dependent:** on small scales (k ≳ 0.1 h Mpc⁻¹), bias is
  not constant; the 1-halo term dominates and the effective bias
  depends on k.
- **Redshift-dependent:** bias increases with redshift because
  galaxies are more biased tracers at early times when structure
  was still forming.
- **Mass-dependent:** more massive haloes host more massive,
  more biased galaxies.
- **Type-dependent:** different galaxy populations (red vs. blue,
  star-forming vs. quiescent, luminous vs. faint) have different
  biases.

## 4. Fundamental Physical Principles

### 4.1 The peak-background split

The peak-background split explains halo bias: haloes form
preferentially in regions where the large-scale density is above
average. This is because the collapse threshold δ_c is more easily
exceeded in overdense regions. The result is that haloes are biased
tracers of the matter field.

### 4.2 The halo model

The halo model describes the galaxy power spectrum as

  P_gg(k) = P_1h(k) + P_2h(k),

where the 1-halo term sums galaxy pairs within the same halo and the
2-halo term is the clustering of distinct haloes weighted by the halo
mass function and halo bias. This connects linear theory (2-halo) to
the nonlinear regime (1-halo).

### 4.3 The halo occupation distribution

The HOD specifies P(N|M) — the probability that a halo of mass M
hosts N galaxies of a given type. It is typically split into:
- **Central galaxies:** one per halo, with occupation probability
  ⟨N_cen(M)⟩.
- **Satellite galaxies:** distributed as a Poisson with mean
  ⟨N_sat(M)⟩.

### 4.4 Assembly bias

Halos of the same mass can cluster differently depending on their
formation history and environment — a phenomenon called assembly
bias. This challenges the simple picture that halo mass alone
determines halo properties.

## 5. Mathematical Foundations

### 5.1 Linear bias

On large scales, the galaxy overdensity is a constant multiple of
the matter overdensity:

  δ_g = b δ_m.

The linear bias b is related to the power spectra by
P_gg = b² P_mm and to the correlation functions by ξ_gg = b² ξ_mm [MULTI-OBSERVATION SUPPORTED].

### 5.2 The halo model power spectrum

The galaxy power spectrum is

  P_gg(k) = P_1h(k) + P_2h(k),

where the 1-halo term is

  P_1h(k) = ∫ dM (dn/dM) ⟨N(N−1)|M⟩ |u(k|M)|² / n̄_g²,

and the 2-halo term is

  P_2h(k) = [∫ dM (dn/dM) b(M) ⟨N|M⟩ u(k|M) / n̄_g]² P_mm(k).

### 5.3 The HOD

The HOD is typically parameterized as

  ⟨N_cen(M)⟩ = (1/2)[1 + erf((log M − log M_min)/σ_logM)],

  ⟨N_sat(M)⟩ = [(M − M_0)/M_1]^α for M > M_0.

### 5.4 Halo bias

The halo bias is described by the peak-background split:

  b(M) = 1 + (ν² − 1)/δ_c,

where ν = δ_c/σ(M) is the peak height. More massive haloes (higher ν)
are more biased.

### 5.5 Worked numerical example: bias of a Milky Way-mass halo

For a halo of mass M = 10¹² M_sun, σ(M) ≈ 1.0 (rms fluctuation on
this scale), so ν = δ_c/σ ≈ 1.686/1.0 ≈ 1.69. The bias is

  b ≈ 1 + (ν² − 1)/δ_c ≈ 1 + (2.86 − 1)/1.686 ≈ 2.1.

So a Milky Way-mass halo is biased by ~2 — it clusters about twice
as strongly as the matter field. For a cluster-mass halo (M = 10¹⁵
M_sun), σ(M) ≈ 0.3, ν ≈ 5.6, and b ≈ 1 + (31.4 − 1)/1.686 ≈ 19 —
clusters are strongly biased tracers.

## 6. Physical Mechanisms

1. **Halo bias:** haloes form preferentially in overdense regions
   (peak-background split).
2. **Galaxy formation:** galaxies form only in haloes above a
   minimum mass.
3. **Assembly bias:** haloes of the same mass cluster differently
   depending on formation history.
4. **Stochasticity:** galaxy formation is not deterministic.
5. **Nonlocal bias:** galaxy formation depends on the environment
   over a range of scales.
6. **Redshift evolution:** bias increases with redshift as structure
   forms.

## 7. Classification Systems

- **By scale:** linear (large-scale) vs. nonlinear (small-scale).
- **By type:** linear, nonlinear, stochastic, nonlocal, assembly
  bias.
- **By galaxy type:** red vs. blue, star-forming vs. quiescent,
  luminous vs. faint.
- **By redshift:** high-z (high bias) to low-z (low bias).
- **By halo mass:** low-mass (low bias) to high-mass (high bias).

## 8. Observational Evidence

- **Galaxy surveys:** 2dFGRS, SDSS, 6dFGS, 2M++ measured galaxy
  clustering — DIRECTLY OBSERVED.
- **Weak lensing:** DES, KiDS, HSC measured the matter power
  spectrum — DIRECTLY OBSERVED.
- **Cluster surveys:** Abell, Zwicky, MCXC, Planck SZ measured the
  cluster mass function — DIRECTLY OBSERVED.
- **Peculiar velocities:** Cosmicflows, 2M++ measured the velocity
  field — DIRECTLY OBSERVED.
- **Simulations:** Millennium, IllustrisTNG, EAGLE reproduce bias
  statistics — MULTI-OBSERVATION SUPPORTED.

## 9. Experimental Methods

- **Galaxy surveys:** measure the galaxy power spectrum and
  correlation function; infer bias by comparing to matter power
  spectrum (from lensing or theory).
- **Weak lensing:** cosmic shear surveys measure the matter power
  spectrum directly.
- **Cluster surveys:** measure the cluster mass function and bias.
- **HOD modeling:** fit the HOD to galaxy clustering data.
- **N-body simulations:** predict bias statistics.
- **Peculiar velocity surveys:** measure the velocity field.

## 10. Instrumentation and Measurement

Key instruments: SDSS, 2dF, 6dFGS, DESI, VLT, Subaru/HSC, Dark Energy
Camera, XMM-Newton, Chandra, eROSITA, Planck, ACT, SPT, LOFAR [OBSERVATIONALLY INFERRED].
The main challenges: bias is degenerate with cosmological parameters;
scale-dependent bias complicates inference; assembly bias challenges
the halo model; baryonic effects alter small-scale clustering [THEORETICALLY DERIVED].

## 11. Theoretical Models

- **ΛCDM:** the standard model — Gaussian initial conditions, cold
  dark matter, cosmological constant.
- **Halo model:** describes the nonlinear power spectrum and the
  relation between haloes and galaxies.
- **HOD:** specifies the relation between haloes and galaxies.
- **Peak-background split:** explains halo bias.
- **Modified gravity:** f(R), DGP, scalar-tensor theories alter bias.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  predicts different bias.
- **Massive neutrinos:** suppress small-scale power — affects bias.

## 12. Important Discoveries

1. **Galaxy clustering (1970s):** Peebles and others discovered that
   galaxies are clustered, not randomly distributed.
2. **Zeldovich approximation (1970):** first quantitative theory of
   anisotropic collapse.
3. **Press–Schechter (1974):** first analytic halo mass function.
4. **Halo bias (1980s–1990s):** N-body simulations showed that haloes
   are biased tracers.
5. **HOD formalism (2000s):** statistical connection between
   haloes and galaxies.
6. **Millennium Simulation (2005):** first simulation to reproduce
   the cosmic web.
7. **Assembly bias (2010s–present):** haloes of the same mass
   cluster differently.
8. **Weak-lensing bias measurements (2010s–present):** direct
   measurement of matter bias.

## 13. Major Scientific Contributors

- **James Peebles** — statistical theory of clustering.
- **Yakov Zeldovich** — pancake theory, anisotropic collapse.
- **William Press, Paul Schechter** — Press–Schechter mass function.
- **Nick Kaiser** — redshift-space distortions, linear bias.
- **Uroš Seljak, Martin White** — halo model, power spectrum.
- **Risa Wechsler, Andrew Hearin** — halo occupation distribution.
- **Volker Springel, Carlos Frenk, Simon White** — Millennium and
  successor simulations.
- **Noam I. Libeskind, Yehuda Hoffman** — assembly bias.

## 14. Important Objects and Systems

- **Galaxy bias:** the relation between galaxy and matter clustering.
- **Halo occupation distribution:** the statistical relation between
  haloes and galaxies.
- **The two-point correlation function:** the fundamental statistic
  of clustering.
- **The power spectrum:** the Fourier-space description of
  clustering.
- **Assembly bias:** haloes of the same mass cluster differently.
- **Stochastic bias:** the scatter in the galaxy–halo relation.
- **Nonlocal bias:** dependence on environment over a range of
  scales.

## 15. Representative Case Studies

**Case study 1 — The Sloan Great Wall.** A ~1.37 Gly long filamentary
complex in SDSS — one of the largest known structures. Its galaxy
population has a different bias than the surrounding field,
demonstrating that bias is environment-dependent.

**Case study 2 — The Coma Cluster.** One of the richest nearby
clusters, at ~100 Mpc. Its galaxies are strongly biased tracers of
the matter field, with b ~ 3–5 — a benchmark for cluster bias
studies.

**Case study 3 — Void galaxies.** Galaxies in voids have lower bias
than wall galaxies — they are less clustered because they form in
lower-density regions. This demonstrates that bias depends on
environment.

**Case study 4 — Assembly bias.** N-body simulations and observations
show that haloes of the same mass cluster differently depending on
their formation history — early-forming haloes are more clustered
than late-forming ones. This challenges the simple halo model [THEORETICALLY DERIVED].

## 16. Current Research

- **Stage-IV surveys:** DESI, Euclid, Rubin/LSST will measure bias
  at z ~ 0–2 with unprecedented precision.
- **Weak-lensing bias:** cosmic shear surveys will measure the
  matter power spectrum directly.
- **HOD modeling:** precision measurements of the HOD constrain
  galaxy formation.
- **Assembly bias:** understanding the physical origin of assembly
  bias.
- **Stochastic bias:** characterizing the scatter in the
  galaxy–halo relation.
- **Nonlocal bias:** understanding the scale-dependence of bias.
- **Neutrino mass:** bias is affected by neutrino free-streaming —
  constrains Σ m_ν.
- **Machine learning:** neural-network emulators of N-body
  simulations enable Bayesian inference.

## 17. Competing Theories

The ΛCDM paradigm is strongly supported. Alternatives:

- **Modified gravity:** f(R), DGP, scalar-tensor theories alter bias
  — constrained but not excluded.
- **Warm/hot dark matter:** free-streaming erases small-scale power —
  predicts different bias.
- **Massive neutrinos:** suppress small-scale power — affects bias.
- **Dynamical dark energy:** evolves with time — affects the growth
  rate and bias.
- **Non-Gaussian initial conditions:** would alter the bias
  statistics — observations are consistent with Gaussian.
- **Assembly bias:** challenges the simple halo model — being
  actively researched.

No serious alternative to ΛCDM currently reproduces the full bias
phenomenology as well.

## 18. Uncertainties and Observational Limitations

- **Bias degeneracy:** bias is degenerate with cosmological
  parameters; separating them requires multiple probes.
- **Scale-dependent bias:** complicates inference on small scales.
- **Assembly bias:** the physical origin is unclear.
- **Stochastic bias:** the scatter in the galaxy–halo relation is
  poorly understood.
- **Nonlocal bias:** the scale-dependence of bias is complex.
- **Baryonic effects:** feedback alters small-scale clustering.
- **Cosmic variance:** the observable Universe is one realization;
  statistics on the largest scales are limited.

## 19. Unsolved Problems

- **The nature of bias:** the physical origin of scale-dependent,
  stochastic, and nonlocal bias.
- **Assembly bias:** the physical origin of assembly bias.
- **The galaxy–halo connection:** how galaxies form in haloes and
  how their properties depend on halo properties.
- **The missing satellites problem:** the discrepancy between the
  predicted and observed number of dwarf galaxies.
- **The cusp-core problem:** the discrepancy between predicted and
  observed inner halo profiles.
- **The too-big-to-fail problem:** the discrepancy between predicted
  and observed dwarf galaxy properties.
- **Neutrino mass:** the absolute mass scale and hierarchy.

## 20. Interdisciplinary Relationships

Galaxy bias connects to: cosmology (dark energy, neutrinos,
inflation), galaxy formation (halo occupation, feedback), plasma
physics (21-cm, magnetic fields), statistics (random fields, point
processes), computer science (N-body algorithms, machine learning),
and philosophy of science (the emergence of structure from simple
initial conditions).

## 21. Future Research Directions

- **Stage-IV surveys:** DESI, Euclid, Rubin/LSST will measure bias
  at z ~ 0–2 with unprecedented precision.
- **Weak-lensing bias:** cosmic shear surveys will measure the
  matter power spectrum directly.
- **HOD modeling:** precision measurements of the HOD will
  constrain galaxy formation.
- **Assembly bias:** understanding the physical origin of assembly
  bias.
- **Stochastic bias:** characterizing the scatter in the
  galaxy–halo relation.
- **Nonlocal bias:** understanding the scale-dependence of bias.
- **Neutrino mass:** bias will constrain Σ m_ν.
- **Machine learning:** neural-network emulators will enable
  Bayesian inference.

## 21a. Galaxy Bias in Depth

### 21a.1 The physical origin of bias

Galaxy bias arises because galaxies are not randomly distributed
in the matter field — they form in the densest regions of dark
matter haloes. The bias has several physical origins:

- **Halo bias:** haloes form preferentially in overdense regions
  (the peak-background split). A region with a higher large-scale
  density is more likely to have collapsed, so haloes are biased
  tracers of the matter field.
- **Galaxy formation:** galaxies form only in haloes above a
  minimum mass (~10¹⁰–10¹¹ M_sun for typical galaxies). This
  threshold introduces additional bias — low-mass haloes that
  don't host galaxies don't contribute to the galaxy field.
- **Assembly bias:** haloes of the same mass can cluster
  differently depending on their formation history and
  environment. Early-forming haloes are more concentrated and
  more clustered than late-forming ones.
- **Stochasticity:** galaxy formation is not deterministic —
  there is scatter in the galaxy–halo relation. This produces
  stochastic bias.
- **Nonlocal bias:** galaxy formation depends on the environment
  over a range of scales, not just the local density. This
  produces nonlocal bias.

### 21a.2 The halo model and HOD

The halo model describes the galaxy power spectrum as

  P_gg(k) = P_1h(k) + P_2h(k),

where the 1-halo term sums galaxy pairs within the same halo and
the 2-halo term is the clustering of distinct haloes. The halo
occupation distribution (HOD) specifies P(N|M) — the probability
that a halo of mass M hosts N galaxies of a given type.

The HOD is typically split into:

- **Central galaxies:** one per halo, with occupation probability
  ⟨N_cen(M)⟩ that rises from 0 to 1 at the minimum halo mass.
- **Satellite galaxies:** distributed as a Poisson with mean
  ⟨N_sat(M)⟩ that rises as a power law with halo mass.

The HOD is constrained by galaxy clustering, galaxy–galaxy
lensing, and group catalogs — it is the key link between haloes
and galaxies.

### 21a.3 Scale-dependent bias

On large scales (k ≲ 0.1 h Mpc⁻¹), bias is approximately constant
— the linear bias b. On small scales (k ≳ 0.1 h Mpc⁻¹), bias is
scale-dependent: the 1-halo term dominates and the effective bias
depends on k. The transition scale is set by the typical size of
haloes — ~1–5 h⁻¹ Mpc.

Scale-dependent bias is described by the halo model and by
perturbation theory (the "local bias" expansion). It is a leading
systematic in using galaxy surveys to constrain cosmology.

### 21a.4 Redshift-dependent bias

Bias increases with redshift because galaxies are more biased
tracers at early times when structure was still forming. At z ~ 1,
typical galaxies have b ~ 1.5–2; at z ~ 2, b ~ 2–3; at z ~ 0, b ~
1–1.5. This evolution is predicted by the halo model and is
observed in high-redshift galaxy surveys.

### 21a.5 Assembly bias

Assembly bias is the dependence of halo clustering on formation
history at fixed halo mass. Early-forming haloes are more
concentrated and more clustered than late-forming haloes of the
same mass. This is observed in N-body simulations and in galaxy
clustering — it challenges the simple picture that halo mass
alone determines halo properties.

The physical origin of assembly bias is debated: it may be due to
the large-scale environment (haloes in dense regions form earlier
and are more clustered) or to the internal structure (early-
forming haloes are more concentrated).

### 21a.6 Stochastic and nonlocal bias

Stochastic bias is the scatter in the galaxy–halo relation —
galaxies of the same halo mass can have different clustering.
Nonlocal bias is the dependence of galaxy formation on the
environment over a range of scales. Both are being studied
through simulations and observations — they are leading
systematics in precision cosmology.

### 21a.7 The connection to cosmology

Galaxy bias is the key systematic in using galaxy surveys to
constrain cosmology. Without understanding bias, we cannot infer
the matter power spectrum from the galaxy power spectrum. Bias is
constrained by:

- **Galaxy clustering:** the galaxy power spectrum and correlation
  function.
- **Weak lensing:** the matter power spectrum from cosmic shear.
- **Galaxy–galaxy lensing:** the halo masses from lensing.
- **Peculiar velocities:** the velocity field, independent of bias.
- **Cluster counts:** the cluster mass function.

Combining these probes breaks the degeneracy between bias and
cosmological parameters.

## 21b. Galaxy Bias and Cosmology

### 21b.1 The halo model

The halo model describes the galaxy power spectrum as

  P_gg(k) = P_1h(k) + P_2h(k),

where the 1-halo term sums galaxy pairs within the same halo and
the 2-halo term is the clustering of distinct haloes. The 1-halo
term dominates on small scales (k ≳ 0.1 h Mpc⁻¹) and describes the
internal structure of haloes; the 2-halo term dominates on large
scales and reduces to the linear-theory prediction.

### 21b.2 The halo occupation distribution

The HOD specifies P(N|M) — the probability that a halo of mass M
hosts N galaxies of a given type. It is typically split into:

- **Central galaxies:** one per halo, with occupation probability
  ⟨N_cen(M)⟩ that rises from 0 to 1 at the minimum halo mass.
- **Satellite galaxies:** distributed as a Poisson with mean
  ⟨N_sat(M)⟩ that rises as a power law with halo mass.

The HOD is constrained by galaxy clustering, galaxy–galaxy
lensing, and group catalogs — it is the key link between haloes
and galaxies.

### 21b.3 Scale-dependent bias

On large scales (k ≲ 0.1 h Mpc⁻¹), bias is approximately constant
— the linear bias b. On small scales (k ≳ 0.1 h Mpc⁻¹), bias is
scale-dependent: the 1-halo term dominates and the effective bias
depends on k. The transition scale is set by the typical size of
haloes — ~1–5 h⁻¹ Mpc.

### 21b.4 Redshift-dependent bias

Bias increases with redshift because galaxies are more biased
tracers at early times when structure was still forming. At z ~ 1,
typical galaxies have b ~ 1.5–2; at z ~ 2, b ~ 2–3; at z ~ 0, b ~
1–1.5. This evolution is predicted by the halo model and is
observed in high-redshift galaxy surveys.

### 21b.5 Assembly bias

Assembly bias is the dependence of halo clustering on formation
history at fixed halo mass. Early-forming haloes are more
concentrated and more clustered than late-forming haloes of the
same mass. This is observed in N-body simulations and in galaxy
clustering — it challenges the simple picture that halo mass
alone determines halo properties.

## 21c. Galaxy Bias Cosmology

### 21c.1 The halo model

The halo model describes the galaxy power spectrum as
P_gg(k) = P_1h(k) + P_2h(k), connecting the linear regime (2-halo)
to the nonlinear regime (1-halo). It is the bridge between the
cosmic web and the internal structure of haloes.

### 21c.2 The halo occupation distribution

The HOD specifies P(N|M) — the probability that a halo of mass M
hosts N galaxies. It is typically split into central galaxies
(one per halo) and satellite galaxies (Poisson distributed). The
HOD is constrained by galaxy clustering, galaxy–galaxy lensing,
and group catalogs.

### 21c.3 Scale-dependent bias

On large scales, bias is approximately constant — the linear bias
b. On small scales, bias is scale-dependent: the 1-halo term
dominates and the effective bias depends on k.

### 21c.4 Redshift-dependent bias

Bias increases with redshift because galaxies are more biased
tracers at early times when structure was still forming.

### 21c.5 Assembly bias

Assembly bias is the dependence of halo clustering on formation
history at fixed halo mass. Early-forming haloes are more
concentrated and more clustered than late-forming haloes of the
same mass.

## 21d. Galaxy Bias and Galaxy Formation

### 21d.1 The galaxy–halo connection

Galaxies form at the centers of dark matter haloes. The properties
of haloes (mass, spin, formation history, environment) determine
the properties of the galaxies they host — stellar mass, star
formation rate, morphology, gas content, and metallicity all
correlate with halo mass and environment.

### 21d.2 The missing satellites problem

ΛCDM predicts far more low-mass haloes than observed dwarf
galaxies — the "missing satellites problem." Possible solutions
include feedback (supernova feedback prevents star formation in
low-mass haloes), reionization (the UV background prevents gas
accretion), warm dark matter (free-streaming erases small-scale
power), and observational incompleteness (dwarf galaxies are faint
and difficult to detect).

### 21d.3 The cusp-core problem

ΛCDM predicts that dark matter haloes have a central cusp — the
NFW profile. However, observations of dwarf galaxies suggest a
shallower inner profile (a "core"). Possible solutions include
baryonic feedback, self-interacting dark matter, warm dark matter,
and observational systematics.

### 21d.4 The too-big-to-fail problem

ΛCDM predicts that the most massive subhaloes of the Milky Way
should host luminous satellite galaxies — but the observed
satellites are fainter than predicted. This is the "too-big-to-
fail problem." Possible solutions include feedback, reionization,
and modified dark matter.

## 21e. Galaxy Bias and Cosmological Parameters

### 21e.1 The halo model

The halo model describes the galaxy power spectrum as
P_gg(k) = P_1h(k) + P_2h(k), connecting the linear regime (2-halo)
to the nonlinear regime (1-halo). It is the bridge between the
cosmic web and the internal structure of haloes.

### 21e.2 The halo occupation distribution

The HOD specifies P(N|M) — the probability that a halo of mass M
hosts N galaxies. It is constrained by galaxy clustering,
galaxy–galaxy lensing, and group catalogs — the key link between
haloes and galaxies.

### 21e.3 Scale-dependent bias

On large scales, bias is approximately constant — the linear bias
b. On small scales, bias is scale-dependent: the 1-halo term
dominates and the effective bias depends on k.

### 21e.4 Redshift-dependent bias

Bias increases with redshift because galaxies are more biased
tracers at early times when structure was still forming.

### 21e.5 Assembly bias

Assembly bias is the dependence of halo clustering on formation
history at fixed halo mass. Early-forming haloes are more
concentrated and more clustered than late-forming haloes of the
same mass.

## 21f. Measured Galaxy Bias Values

### 21f.1 Bias by galaxy population

Different galaxy populations trace different halo masses and
therefore have different bias values:

- **2dFGRS (z ≈ 0.1)**: b ≈ 1.1 for L* galaxies; the full
  sample has b ≈ 1.0 within uncertainties.
- **SDSS MAIN (z ≈ 0.1)**: b ≈ 1.2–1.3 for r < 17.7 galaxies;
  brighter subsamples (M_r < −20) have b ≈ 1.3–1.5.
- **SDSS LRG (z ≈ 0.5)**: b ≈ 1.8–2.0, consistent with
  occupation of ~10^13–10^14 M☉/h halos.
- **BOSS LOWZ (z ≈ 0.3)**: b ≈ 1.7.
- **BOSS CMASS (z ≈ 0.6)**: b ≈ 1.9–2.0.
- **eBOSS ELG (z ≈ 0.9)**: b ≈ 1.3–1.5.
- **eBOSS quasar (z ≈ 1.5)**: b ≈ 1.2–1.9, with large
  uncertainties due to low number density.

These values follow the expected trend: rarer, more luminous
galaxies occupy more massive halos and have higher bias. The
bias–luminosity relation is approximately linear on large
scales: b ≈ 0.9 + 0.1(M_r + 20) for SDSS galaxies, though the
exact slope depends on the sample selection.

### 21f.2 Scale dependence of bias

On large scales (k ≲ 0.1 h Mpc⁻¹) the bias is approximately
constant, consistent with the linear bias model. At smaller
scales (k ≳ 0.2 h Mpc⁻¹) the bias becomes scale-dependent due
to nonlinear halo exclusion, halo profiles, and satellite
occupation. Redshift-space distortions add additional
scale-dependent modulation through the Kaiser factor and the
finger-of-god suppression at small scales.

### 21f.3 Assembly bias measurements

Assembly bias — the dependence of halo clustering on formation
history at fixed mass — has been detected at the ~5–10% level
in simulations and tentatively in observations. Halos that
assembled earlier are more strongly clustered than late-forming
halos of the same mass, with the effect strongest for low-mass
halos (M ≲ 10^12 M☉) and negligible for cluster-mass halos.
Observational searches use galaxy properties correlated with
halo age (color, concentration, star formation history) as
proxies; current constraints are consistent with simulation
predictions but limited by sample size and selection effects [THEORETICALLY DERIVED].

### 21f.4 Cross-correlation with CMB lensing

Cross-correlating galaxy density fields with CMB lensing
convergence maps (from Planck, ACT, SPT) provides a
bias-independent measurement of the galaxy–matter connection [DIRECTLY OBSERVED].
The cross-correlation amplitude measures b × σ8 × Ω_m, breaking
the degeneracy between bias and matter clustering that affects
auto-correlation measurements alone. Current measurements from
Planck × SDSS/2MASS yield bσ8 values consistent with the
clustering-inferred bias, providing an important consistency
check on the entire LSS cosmology framework.

### 21f.5 HOD parameter constraints

Modern HOD analyses fit the full shape of the galaxy power
spectrum and correlation function to constrain five parameters:
M_min (minimum halo mass for a central galaxy), σ_logM (scatter
in the mass–luminosity relation), M_0 (characteristic mass for
satellites), M_1 (mass for one satellite), and α (satellite
slope). Typical values for LRG-like samples are M_min ≈
10^12–10^13 M☉/h, M_1 ≈ 10^13–10^14 M☉/h, and α ≈ 1.0–1.3. These
parameters evolve with redshift as the galaxy population
itself evolves, providing constraints on the galaxy–halo
connection across cosmic time.

## 22. Comprehensive Synthesis

Galaxy bias is the difference between the clustering of galaxies
and the clustering of the underlying dark matter — the key
systematic in using galaxy surveys to constrain cosmology. Galaxies
are biased tracers because they form in the densest regions of
dark matter haloes, which are themselves biased tracers of the
matter field. Bias is scale-dependent, redshift-dependent,
mass-dependent, and type-dependent; it is described by the halo
model and the halo occupation distribution. Assembly bias — the
dependence of halo clustering on formation history — challenges the
simple picture and is an active area of research. Understanding
bias is essential for using galaxy surveys to constrain cosmology:
without it, we cannot infer the matter power spectrum from the
galaxy power spectrum. Every major cosmological probe — galaxy
clustering, weak lensing, redshift-space distortions, peculiar
velocities — is affected by bias. Its quantitative understanding is
one of the key challenges in precision cosmology.

## 23. Bibliography

### Books and reviews
- Coles, P., & Lucchin, F. 2002, *Cosmology* (Wiley).
- Mo, H., van den Bosch, F. C., & White, S. D. M. 2010, *Galaxy
  Formation and Evolution* (Cambridge).
- Cooray, A., & Sheth, R. 2002, Phys. Rep. 372, 1 (halo model
  review).
- Seljak, U. 2000, MNRAS 318, 203 (halo model).

### Original papers
- Kaiser, N. 1984, ApJ 284, L9 (linear bias).
- Press, W. H., & Schechter, P. 1974, ApJ 187, 425.
- Sheth, R. K., & Tormen, G. 1999, MNRAS 308, 119.
- Seljak, U. 2000, MNRAS 318, 203 (halo model).
- Cooray, A., & Sheth, R. 2002, Phys. Rep. 372, 1.
- Zehavi, I., et al. 2005, ApJ 630, 1 (SDSS HOD).
- Zheng, Z., et al. 2005, ApJ 633, 791 (HOD).
-Hearin, A. P., et al. 2016, MNRAS 460, 2552 (assembly bias).
- Wechsler, R. H., & Tinker, J. L. 2018, ARA&A 56, 435 (galaxy–halo
  connection review).
- Springel, V., et al. 2005, Nature 435, 629 (Millennium).

### Catalogues / data releases
- SDSS DR17; 2dFGRS; DES Y3; KiDS-1000; HSC Y3; Planck 2018;
  eBOSS; DESI.

## 24. Glossary

- **Galaxy bias:** the relation between galaxy and matter clustering.
- **Linear bias:** δ_g = b δ_m on large scales.
- **Halo model:** description of clustering in terms of dark matter
  haloes.
- **Halo occupation distribution:** the statistical relation between
  haloes and galaxies.
- **Assembly bias:** haloes of the same mass cluster differently.
- **Stochastic bias:** the scatter in the galaxy–halo relation.
- **Nonlocal bias:** dependence on environment over a range of
  scales.
- **Peak-background split:** explanation of halo bias.
- **Central galaxy:** one per halo.
- **Satellite galaxy:** distributed as Poisson with mean ⟨N_sat⟩.

## 25. Equation and Symbol Index

- δ_g = b δ_m — linear bias.
- P_gg = b² P_mm — power spectrum bias.
- ξ_gg = b² ξ_mm — correlation function bias.
- P_gg(k) = P_1h(k) + P_2h(k) — halo model.
- P_1h(k) = ∫ dM (dn/dM)⟨N(N−1)|M⟩|u(k|M)|²/n̄_g² — 1-halo term.
- P_2h(k) = [∫ dM (dn/dM)b(M)⟨N|M⟩u(k|M)/n̄_g]² P_mm(k) — 2-halo term.
- ⟨N_cen(M)⟩ = (1/2)[1+erf((log M−log M_min)/σ_logM)] — central HOD.
- ⟨N_sat(M)⟩ = [(M−M_0)/M_1]^α — satellite HOD.
- b(M) = 1 + (ν²−1)/δ_c — halo bias.
- ν = δ_c/σ(M) — peak height.

## 26. Suggested Further Study

- Mo, van den Bosch & White, *Galaxy Formation and Evolution*.
- Cooray & Sheth (2002) for the halo model review.
- Wechsler & Tinker (2018) for the galaxy–halo connection review.
- Zehavi et al. (2005) and Zheng et al. (2005) for HOD.
- Springel et al. (2005) and Vogelsberger et al. (2014) for
  simulations.
- DESI and Euclid documentation for upcoming surveys.
