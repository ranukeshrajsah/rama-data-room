---
domain_id: AA-22-385
title: Axions and Axion-Like Particles as Dark Matter
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dark_sector_gapfill_agent
evidence_labels: [MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/22_DARK_MATTER_AND_DARK_ENERGY/axions_and_alps_dark_matter.md
document_type: document
last_reviewed: 2026-11-24
---

# Axions and Axion-Like Particles as Dark Matter

## Abstract

The QCD axion was introduced to solve the strong CP problem, but it was
soon realized that axions and axion-like particles (ALPs) could also be
dark matter. Axions are extremely light, weakly coupled pseudoscalar
bosons whose relic abundance can be set by vacuum misalignment or
topological-defect decay. They are UNCONFIRMED as dark matter, but they
remain one of the most actively searched candidates because they are
well motivated by particle physics and because their detection
signatures are distinctive. This treatise covers the Peccei–Quinn
mechanism, axion cosmology, misalignment production, the axion dark-
matter window, ALPs as a broader class, haloscope and helioscope
searches (ADMX, HAYSTAC, CAPP, DMRadio, ABRACADABRA, IAXO), astrophysical
constraints from stellar cooling and gamma-ray observations, and the
connection to fuzzy dark matter. The axion is not detected; the
parameter space is being actively explored.

**Keywords:** axion, ALP, Peccei–Quinn symmetry, strong CP problem,
misalignment, haloscope, helioscope, ADMX, HAYSTAC, CAPP, DMRadio,
ABRACADABRA, IAXO, stellar cooling.

## 1. Definition and Scope

The **QCD axion** is a pseudo-Nambu–Goldstone boson associated with a
spontaneously broken Peccei–Quinn (PQ) symmetry. It couples to gluons
and photons and acquires a small mass through QCD instanton effects.
The **axion-like particle (ALP)** is a broader class of light pseudoscalar
bosons that need not solve the strong CP problem and can have a wider
range of masses and couplings.

This file covers:

- The strong CP problem and the Peccei–Quinn mechanism;
- Axion mass and coupling relations;
- Cosmological production through misalignment and topological defects;
- The axion dark-matter window;
- ALPs as a general dark-matter or dark-energy candidate;
- Haloscope, helioscope, and astrophysical searches;
- Constraints from stellar cooling, supernovae, gamma rays, and
  laboratory experiments;
- The connection to ultralight dark matter and fuzzy dark matter.

Axions and ALPs are UNCONFIRMED. No axion dark-matter signal has been
detected, though the parameter space is being actively searched.

## 2. Historical Development

The strong CP problem was recognized in the 1970s: the QCD Lagrangian
allows a CP-violating term $\theta G\tilde{G}$, but experimental limits
on the neutron electric dipole moment require $\theta$ to be extremely
small. In 1977, Peccei and Quinn proposed a dynamical mechanism in which
a new global symmetry is spontaneously broken, making $\theta$ a
dynamical field that relaxes to zero.

Weinberg and Wilczek independently showed that the spontaneous breaking
of the Peccei–Quinn symmetry predicts a new light pseudoscalar boson,
the axion. The original "invisible axion" models had very small masses
and couplings, making them difficult to detect. Sikivie proposed the
microwave cavity haloscope in 1983, providing a practical way to search
for axion dark matter.

In the 1980s–1990s, axions were recognized as dark-matter candidates.
The misalignment mechanism could produce the observed abundance for a
range of axion masses and decay constants. Astrophysical constraints
from stellar cooling, supernovae, and gamma rays began to exclude large
regions of parameter space.

In the 2000s–present, a new generation of haloscopes and helioscopes
has dramatically improved sensitivity. ADMX, HAYSTAC, CAPP, DMRadio,
ABRACADABRA, and other experiments are searching for axions over a wide
mass range. The axion remains a leading candidate despite the absence
of a confirmed signal.

## 3. Physical Principles

### 3.1 The strong CP problem and Peccei–Quinn mechanism

The QCD Lagrangian contains a CP-violating term

\[
\mathcal{L}_{\rm CP} = \theta\frac{g_s^2}{32\pi^2}G_{\mu\nu}^a\tilde{G}^{a\mu\nu},
\]

where $\theta$ is an angle, $g_s$ is the strong coupling constant, and
$G_{\mu\nu}^a$ is the gluon field strength. The neutron electric
dipole moment limits $|\theta|\lesssim10^{-10}$, but there is no obvious
reason for $\theta$ to be so small.

Peccei and Quinn introduced a new global $U(1)_{\rm PQ}$ symmetry that
is spontaneously broken at a high energy scale $f_a$. The axion field
$a$ is the pseudo-Nambu–Goldstone boson of this symmetry. The effective
$\theta$ parameter becomes dynamical,

\[
\theta_{\rm eff} = \theta + \frac{a}{f_a},
\]

and the QCD potential drives $a$ to a value that minimizes the CP-
violating term. At the minimum, $\theta_{\rm eff}\simeq0$, solving the
strong CP problem.

### 3.2 Axion mass and couplings

The axion mass is related to the decay constant $f_a$ by

\[
m_a \simeq 5.7\,\mu\mathrm{eV}
\left(\frac{10^{12}\,\mathrm{GeV}}{f_a}\right),
\]

up to model-dependent factors. The axion couples to photons through

\[
\mathcal{L}_{a\gamma\gamma} = -\frac{g_{a\gamma}}{4}aF_{\mu\nu}\tilde{F}^{\mu\nu},
\]

where $g_{a\gamma}$ is the axion-photon coupling. The coupling is
model-dependent but is often of order

\[
g_{a\gamma} \sim \frac{\alpha}{2\pi f_a}
\left(\frac{E}{N} - \frac{2}{3}\right),
\]

where $E/N$ is the electromagnetic-to-color anomaly ratio. For the
canonical QCD axion, $g_{a\gamma}$ is tightly related to $m_a$; for
ALPs, the relation can be more general.

### 3.3 Misalignment production

Axions are produced in the early universe through the misalignment
mechanism. At high temperatures, the axion field is frozen by Hubble
friction. When the Hubble rate drops below the axion mass, the field
begins to oscillate around the minimum of its potential. These
oscillations behave like a cold, non-relativistic gas and contribute to
the dark-matter density.

The relic abundance is approximately

\[
\Omega_a h^2 \simeq 0.15\,\theta_i^2
\left(\frac{f_a}{10^{12}\,\mathrm{GeV}}\right)^{7/6},
\]

where $\theta_i$ is the initial misalignment angle. For $\theta_i\sim1$,
the observed abundance is obtained for $f_a\sim10^{12}$ GeV and
$m_a\sim10^{-5}$ eV. Smaller misalignment angles allow larger $f_a$ and
smaller $m_a$.

### 3.4 Topological defects and isocurvature

Axion production is not only through misalignment. Topological defects,
such as cosmic strings and domain walls, can decay into axions and
contribute to the relic abundance. The contribution depends on the
PQ symmetry-breaking scale and the defect network evolution. Some models
predict a significant contribution from defects, while others predict
a smaller contribution.

Axions can also generate isocurvature perturbations if the PQ symmetry
breaks during inflation. CMB observations constrain the isocurvature
fraction, which in turn constrains the inflation scale relative to $f_a$.
This is an important theoretical constraint on axion cosmology.

## 4. The Axion Dark-Matter Window

The axion dark-matter window is the region of parameter space where the
misalignment mechanism produces the observed abundance. For the canonical
QCD axion, this corresponds to

\[
m_a \sim 10^{-6}\,\mathrm{eV} \quad \text{to} \quad 10^{-3}\,\mathrm{eV},
\]

or equivalently

\[
f_a \sim 10^{9}\,\mathrm{GeV} \quad \text{to} \quad 10^{12}\,\mathrm{GeV}.
\]

This range is being searched by haloscopes. Lower masses are harder to
reach because the required cavity volume becomes very large; higher
masses are constrained by astrophysical observations.

ALPs can have a much wider mass range and need not satisfy the strict
QCD axion relation between mass and coupling. They are often treated as
a general class of light pseudoscalars with independent mass and
coupling parameters.

## 5. Detection Methods

### 5.1 Haloscopes

Haloscopes search for axion dark matter through its coupling to photons.
In a magnetic field, axions can convert into microwave photons. The
converted power is proportional to $g_{a\gamma}^2$ and the magnetic field
strength and volume.

The basic principle is the Sikivie cavity: a resonant microwave cavity in
a strong magnetic field is tuned to the axion mass. If axions are present,
they convert into photons and produce a narrow spectral peak.

Major haloscope experiments include

- **ADMX (Axion Dark Matter eXperiment):** operates at microwave
  frequencies corresponding to axion masses of order micro-eV. It has
  reached sensitivity to the canonical QCD axion in part of the
  parameter space.
- **HAYSTAC (Haloscope at Yale Sensitive to Axion CDM):** uses a
  Josephson parametric amplifier to search at higher frequencies.
- **CAPP (Center for Axion and Precision Physics):** operates multiple
  haloscopes in Korea.
- **DMRadio:** proposes to search for axions using lumped-element
  circuits at lower frequencies.
- **ABRACADABRA:** uses a toroidal magnet and SQUID readout to search
  for axions at very low masses.

### 5.2 Helioscopes

Helioscopes search for axions produced in the Sun. The Sun is a powerful
axion source because of its high temperature and density. Axions produced
in the solar core can convert into X-rays in a strong magnetic field.

The **CERN Axion Solar Telescope (CAST)** has searched for solar axions
and placed limits on the axion-photon coupling. The proposed **International
Axion Observatory (IAXO)** will have much greater sensitivity.

### 5.3 Astrophysical searches

Astrophysical observations constrain axions and ALPs through their
couplings to photons, electrons, and nucleons. Key probes include

- **Stellar cooling:** axions can carry away energy from stars,
  affecting their lifetimes and luminosities. The observed properties
  of horizontal-branch stars, red giants, and white dwarfs constrain
  axion couplings.
- **Supernovae:** axions produced in supernova cores can affect the
  neutrino signal and the explosion dynamics. SN 1987A provides strong
  constraints on axion couplings.
- **Gamma rays:** ALPs can convert into photons in astrophysical
  magnetic fields, potentially explaining or constraining gamma-ray
  observations.
- **Cosmic microwave background:** axions can affect the CMB through
  their energy density and isocurvature perturbations.

### 5.4 Laboratory searches beyond haloscopes

Other experiments search for axions through their couplings to
photons, electrons, and nucleons. These include

- **Light-shining-through-walls:** photons convert into axions in a
  magnetic field and back into photons in a second magnetic field.
- **Axion-electron coupling searches:** precision measurements of atomic
  transitions and spin precession.
- **Nucleon coupling searches:** axion wind experiments and
  comagnetometer searches.

## 6. ALPs as a Broader Class

ALPs are not required to solve the strong CP problem and can have a
wide range of masses and couplings. They appear naturally in string
theory, extra-dimensional models, and hidden-sector scenarios. ALPs can
be dark matter, dark energy, or both.

ALP dark matter can be produced by misalignment, as with the QCD axion,
or by other mechanisms. ALP couplings are model-dependent and can be
much weaker or stronger than the QCD axion coupling. This makes ALPs a
flexible but less predictive candidate class.

## 7. Constraints and Tensions

### 7.1 Stellar cooling constraints

Stellar observations provide some of the strongest constraints on
axion couplings. Horizontal-branch stars in globular clusters have
lifetimes sensitive to axion emission. The observed number of
horizontal-branch stars limits the axion-photon and axion-electron
couplings.

Red giants and white dwarfs also constrain axion couplings through
their cooling rates. These constraints are important because they are
independent of the dark-matter abundance and apply to a broad range of
axion masses.

### 7.2 Supernova constraints

SN 1987A provides strong constraints on axion couplings because axions
produced in the supernova core would carry away energy and shorten the
neutrino burst. The observed neutrino signal limits the axion-nucleon
and axion-photon couplings.

### 7.3 CMB and large-scale structure

Axions contribute to the dark-matter density and can affect structure
formation. If axions are produced by misalignment, their isocurvature
perturbations are constrained by the CMB. The axion mass also affects
the small-scale matter power spectrum through its free-streaming or
decoherence length.

## 8. Comparison with Other Candidates

Axions differ from WIMPs and other candidates in several ways:

- They are extremely light and behave as coherent fields rather than
  as individual particles;
- They are produced non-thermally through misalignment or defect decay;
- They have distinctive electromagnetic couplings that enable haloscope
  searches;
- They are motivated by the strong CP problem, not by supersymmetry or
  the weak scale;
- They can be part of a broader ALP sector with many particles.

## 9. Current Research

Current research focuses on extending haloscope sensitivity to higher
and lower axion masses, improving helioscope sensitivity, and searching
for ALPs in astrophysical data. New technologies include quantum-limited
amplifiers, superconducting qubits, and lumped-element circuits.

The next generation of experiments aims to cover the entire canonical
axion dark-matter window. If axions are the dark matter, they should be
detected within the next decade or so. If not, the constraints will push
the axion mass to very low values or require more exotic production
mechanisms.

## 10. Uncertainties and Limitations

- The axion mass and coupling are not predicted uniquely; they depend
  on the PQ scale and model-dependent factors;
- The relic abundance depends on the initial misalignment angle and the
  contribution from topological defects;
- ALPs are a broad class with many parameters, making them less
  predictive than the QCD axion;
- Astrophysical constraints depend on stellar models and supernova
  physics;
- No axion dark-matter signal has been detected;
- The axion may not be the dark matter even if it exists.

## 11. Interdisciplinary Connections

Axions connect to:

- **Particle physics:** strong CP problem, PQ symmetry, QCD;
- **Cosmology:** misalignment, topological defects, isocurvature;
- **Astrophysics:** stellar cooling, supernovae, gamma rays;
- **Experimental physics:** haloscopes, helioscopes, precision
  measurements;
- **String theory:** axion-like fields and compactifications.

## 12. Synthesis

Axions and ALPs are among the most compelling dark-matter candidates
because they are well motivated by particle physics and have distinctive
detection signatures. The QCD axion solves the strong CP problem and can
be produced by misalignment to give the observed abundance. ALPs broaden
the parameter space and connect to string theory and hidden sectors.
Despite decades of searches, no axion dark-matter signal has been
detected. The next generation of experiments aims to cover the canonical
window, but the axion remains UNCONFIRMED.

## Appendix A — Expanded Coverage (2026-11-24 depth pass)

### A1. The axion quality problem and its model-building response

The Peccei–Quinn mechanism requires an approximate global
$U(1)_{\rm PQ}$ symmetry, but quantum gravity is expected to
break all global symmetries. The resulting PQ-breaking operators
shift the axion potential minimum and generate a neutron
electric dipole moment; the experimental bound
$d_n<1.8\times10^{-26}$ e·cm translates into a constraint on the
highest allowed PQ-breaking operator dimension of order
$d\gtrsim10$ for Planck-scale suppression — a tuning of the
coefficients at the $10^{-10}$ level if the operator is present
at all (THEORETICALLY DERIVED bound; the severity is CONTESTED
because some argue the operators are absent or forbidden by
additional structure). Responses in the literature:

- **KSVZ with discrete gauge symmetries:** the PQ symmetry is
  embedded in a discrete gauge symmetry that forbids the lowest
  PQ-breaking operators, pushing the problem to higher
  dimension (THEORETICALLY DERIVED proposal; no unique
  prediction).
- **Clockwork/linear dilaton axions:** the axion is a zero mode
  of a chain of $N$ axion-like fields with exponentially
  suppressed coupling to PQ-breaking operators; the effective
  decay constant is enhanced by $e^{N}$ while the quality
  problem is solved by locality (THEORETICALLY DERIVED;
  PRELIMINARY as a dark-matter candidate because the cosmology
  depends on the full clockwork dynamics).
- **String axiverse:** string compactifications generically
  predict hundreds of axion-like fields with a spectrum of
  masses and decay constants; the QCD axion is one of them,
  and the others form a dark-matter or dark-energy component
  (SPECULATIVE as a detection prospect; THEORETICALLY DERIVED
  as a consequence of string theory, though the actual
  compactification statistics are unknown).
- **Anthropic/landscape selection:** in a multiverse picture,
  observers find themselves in a vacuum with small $\bar\theta$
  because larger values would preclude nuclei; this is widely
  regarded as abandoning the mechanism rather than solving it
  (CONTESTED as a matter of principle; logically consistent).

### A2. ALPs as dark matter

Axion-like particles (ALPs) generalize the QCD axion by dropping
the mass–coupling relation $m_a\propto1/f_a$; in string
compactifications and in effective field theory, ALPs can have
arbitrary masses and photon couplings. The misalignment
mechanism works identically: an ALP displaced from its minimum
oscillates and redshifts as matter once $H<m_a$. The relic
abundance is

$$\Omega_a h^2 \simeq 0.12
\left(\frac{m_a}{10^{-22}\,\mathrm{eV}}\right)^{-1}
\left(\frac{f_a}{10^{17}\,\mathrm{GeV}}\right)^2
\left(\frac{\theta_i}{\pi}\right)^2,$$

so for $m_a\sim10^{-22}$ eV the required decay constant is
$f_a\sim10^{17}$ GeV — near the string scale, which is why the
ultralight-ALP dark-matter scenario is often presented as a
string-theory prediction rather than a tuned model
(THEORETICALLY DERIVED formula; the identification of this
parameter point with dark matter is PRELIMINARY because the
production could be modified by self-interactions, by a
non-quadratic potential, or by early-universe dynamics).

For ALPs in the $10^{-6}$–$10^{-3}$ eV range, the misalignment
abundance requires $f_a\sim10^{12}$–$10^{13}$ GeV, overlapping
the QCD-axion window but without the strong-CP motivation; such
ALPs are constrained by the same haloscope and helioscope
searches but with a different predicted coupling, so they occupy
a distinct region of parameter space (MULTI-OBSERVATION
SUPPORTED as a distinct phenomenological class).

### A3. Photon coupling and oscillation physics

The axion–photon coupling

$$\mathcal{L}_{a\gamma} = -\frac{g_{a\gamma}}{4}aF_{\mu\nu}
\tilde F^{\mu\nu} = g_{a\gamma}a\,\mathbf{E}\cdot\mathbf{B}$$

enables $a\leftrightarrow\gamma$ conversion in magnetic fields.
The conversion probability in a transverse field $B$ over
length $L$ is, in the small-mixing limit,

$$P_{a\to\gamma} \simeq \left(\frac{g_{a\gamma}B_T L}{2}\right)^2
\left(\frac{\sin(qL/2)}{qL/2}\right)^2,\qquad
q = m_a^2/2\omega - \omega(n-1),$$

where $\omega$ is the photon energy and $n$ the refractive
index. For a haloscope with $B=8$ T, $L=1$ m, and
$g_{a\gamma}=10^{-15}$ GeV⁻¹, $P\sim10^{-20}$ — hence the need
for resonant enhancement ($Q\sim10^5$–$10^6$) or long-baseline
helioscopes (IAXO: $B=2.5$ T, $L=20$ m, $\sim$300 days of solar
exposure, projected sensitivity
$g_{a\gamma}\sim$ few ×10⁻¹² GeV⁻¹ at $m_a\lesssim0.1$ eV,
PRELIMINARY — under construction). Laboratory light-shining-
through experiments (ALPS II, OSQAR, ALPS) search for photons
that convert to axions and back in a two-magnet setup; ALPS II
will probe $g_{a\gamma}\sim2\times10^{-11}$ GeV⁻¹ for
$m_a\lesssim10^{-4}$ eV (EXPERIMENTALLY ESTABLISHED technique;
results PRELIMINARY until published).

### A4. Stellar and supernova cooling constraints

Axions and ALPs couple to photons, electrons, and nucleons;
each coupling opens a cooling channel in stars. The strongest
bounds come from:

- **Horizontal-branch (HB) stars:** axion emission via the
  Primakoff process ($\gamma+Ze\to Ze+a$) would accelerate core
  helium burning and change the ratio of HB to red-giant stars
  in globular clusters. The observed ratio bounds
  $g_{a\gamma}\lesssim0.6\times10^{-10}$ GeV⁻¹ for
  $m_a\lesssim10$ keV (MULTI-OBSERVATION SUPPORTED; the bound
  assumes the standard stellar model and is robust to ~30%
  metallicity variations).
- **Red-giant branch tip:** axion-electron coupling $g_{ae}$
  enhances helium ignition and changes the tip luminosity;
  observations of the tip in globular clusters bound
  $g_{ae}\lesssim$ few ×10⁻¹³ (MULTI-OBSERVATION SUPPORTED;
  the bound is sensitive to the treatment of convection).
- **White dwarfs:** axion emission from the degenerate core
  accelerates cooling; the observed period drift of pulsating
  white dwarfs (e.g., G117-B15A) bounds $g_{ae}$ at levels
  comparable to RGB stars (OBSERVATIONALLY INFERRED; fewer
  systems, larger systematic uncertainties).
- **SN 1987A:** axions produced in the proto-neutron-star core
  would carry away energy and shorten the neutrino burst. The
  observed ~10 s burst bounds $g_{aN}$ and $g_{ae}$ for
  $m_a\lesssim$ tens of MeV (MULTI-OBSERVATION SUPPORTED; the
  bound is model-dependent on the supernova simulation, with
  recent 3D models revising earlier estimates).
- **Neutron-star mergers:** GW170817's tidal-deformability
  measurement bounds the axion-induced modification of the
  neutron-star equation of state, though the constraint is
  weaker than the cooling bounds for the relevant couplings
  (PRELIMINARY interpretation).

These cooling bounds are important because they constrain the
*same* $g_{a\gamma}$ that haloscopes search for, but in the
meV–keV mass range where haloscopes cannot reach; a detection
of an anomalous cooling rate would be evidence for new
physics regardless of whether the particle is the dark matter
(CONTESTED for any claimed anomaly; the bounds themselves are
MULTI-OBSERVATION SUPPORTED).

### A5. Superradiance and black-hole constraints

Rotating black holes are unstable to bosonic superradiance,
as discussed for ultralight dark matter. For QCD axions, the
relevant mass range is $m_a\sim10^{-12}$–$10^{-11}$ eV for
stellar-mass black holes and $m_a\sim10^{-20}$–$10^{-18}$ eV
for supermassive ones. Non-detection of continuous
gravitational waves from the resulting boson clouds, and the
absence of near-extremal black-hole spins in the relevant
mass bands, already constrain $g_{a\gamma}$ indirectly through
the self-interaction that limits cloud growth (MULTI-
OBSERVATION SUPPORTED as null results; SPECULATIVE for the
strength of the constraint because it depends on the assumed
boson self-coupling and on the black-hole spin prior).

### A6. CMB and large-scale structure constraints

Axion dark matter produced by misalignment can generate
isocurvature perturbations if the PQ symmetry breaks during
inflation; Planck bounds on isocurvature constrain the
inflationary Hubble scale for the simplest models
(MULTI-OBSERVATION SUPPORTED). Axion dark matter also affects
structure formation through its small-scale cutoff: for
$m_a\sim10^{-22}$ eV the de Broglie wavelength is ~kpc, and
Lyman-α forest data bound $m_a\gtrsim$ a few ×10⁻²² eV for the
ultralight component (MULTI-OBSERVATION SUPPORTED; the exact
bound depends on the assumed production mechanism and on
whether the axion is all or part of the dark matter).

### A7. Current search landscape summary

The experimental program is now broad enough to cover most of
the motivated parameter space: microwave cavities (ADMX,
HAYSTAC, CAPP, ORGAN, RADES) cover $m_a\sim1$–$100\,\mu$eV;
dielectric haloscopes (MADMAX) and lumped-element circuits
(DMRadio, ABRACADABRA) extend to $m_a\sim10^{-12}$–$10^{-9}$
eV; helioscopes (CAST, IAXO) and light-shining-through
experiments (ALPS II) probe the photon coupling at higher
masses; stellar cooling and SN 1987A bound the couplings
indirectly; and black-hole superradiance plus PTA search for
ultralight axions through gravitational channels. The
remaining gaps — the "axion desert" between $10^{-9}$ and
$10^{-6}$ eV and between $10^{-3}$ and $10^{-1}$ eV — are the
target of next-generation proposals (STRONGLY SUPPORTED
INCOMPLETE as a coverage statement; the timeline for closing
the gaps is PRELIMINARY).

## Appendix B — Depth-expansion addendum: particle physics, production, and detection channels

### B1. The axion as a pseudo-Nambu–Goldstone boson

The QCD axion arises when a global Peccei–Quinn symmetry is spontaneously
broken and then explicitly broken by QCD instanton effects. The result
is a light pseudo-scalar with a mass inversely proportional to the
Peccei–Quinn decay constant $f_a$. The same mechanism that solves the
strong-CP problem therefore predicts a particle with a definite
relation between mass and coupling to photons and fermions. This is one
of the most attractive features of the axion: it is not an arbitrary
addition to the Standard Model but a consequence of a well-motivated
symmetry (THEORETICALLY DERIVED; EXPERIMENTALLY ESTABLISHED for the
strong-CP problem, PRELIMINARY for the axion itself).

Axion-like particles generalize this idea. They are pseudo-scalar fields
with similar couplings but without the QCD mass–coupling relation. ALPs
can arise from string compactifications, extra dimensions, or other
beyond-Standard-Model sectors, and their masses and couplings are
independent parameters. This makes ALPs more flexible but also harder
to search for, because the parameter space is two-dimensional rather
than one-dimensional (MULTI-OBSERVATION SUPPORTED as a model class;
SPECULATIVE for any specific UV origin).

### B2. Production mechanisms and relic abundance

The simplest production mechanism is vacuum misalignment. During
inflation, the axion field is displaced from the minimum of its
potential; when the Hubble rate falls below the axion mass, the field
begins to oscillate and its energy density redshifts like matter. The
relic abundance depends on the initial misalignment angle, the decay
constant, and possible anharmonic corrections. For QCD axions, the
abundance can match the observed dark-matter density for $f_a$ in a
specific range, but the exact value depends on the cosmological
history and the axion potential (THEORETICALLY DERIVED; PRELIMINARY
for the precise abundance in realistic models).

Alternative mechanisms include production from topological defects,
parametric resonance during reheating, and conversion from other
fields. Defects can contribute additional axions and change the momentum
distribution; parametric resonance can produce a broader spectrum of
field modes; and couplings to other sectors can enhance or suppress the
final abundance. Because the production mechanism affects the phase-
space distribution and the small-scale structure, axion dark-matter
bounds should always be quoted with the production channel specified
(MULTI-OBSERVATION SUPPORTED methodological point; SPECULATIVE for
exotic production channels).

### B3. Haloscopes and resonant conversion

Haloscopes search for the conversion of axion dark matter into photons
in a strong magnetic field. The signal is resonantly enhanced when the
cavity frequency matches the axion mass, and the power scales with
the axion–photon coupling and the local dark-matter density. ADMX and
related experiments have reached the sensitivity needed to test the
canonical QCD axion models over several micro-eV mass bands, but they
cover only a small fraction of the full allowed range. Next-generation
experiments aim to extend coverage to higher masses and lower
couplings through larger cavities, quantum-limited amplifiers, and new
detector geometries (EXPERIMENTALLY ESTABLISHED method; PRELIMINARY
for the final sensitivity of future arrays).

Dielectric haloscopes, lumped-element circuits, and dish antennas offer
alternative approaches that can cover different mass ranges more
efficiently. MADMAX uses a stack of dielectric disks to enhance the
signal at higher frequencies; DMRadio and ABRACADABRA use lumped-element
circuits to search at lower frequencies; and dish antennas can cover
broad bands with less tuning. These technologies are complementary
because they trade sensitivity against bandwidth and mass coverage
(MULTI-OBSERVATION SUPPORTED program status; PRELIMINARY for the
timeline of full coverage).

### B4. Helioscopes, light-shining-through-walls, and astrophysical bounds

Helioscopes search for axions produced in the Sun via the Primakoff
effect, where photons convert into axions in the solar magnetic field.
CAST has placed strong limits on the axion–photon coupling at higher
masses, and the proposed IAXO would improve sensitivity by orders of
magnitude. Light-shining-through-walls experiments use a magnetic field
to convert photons into axions and back, probing the coupling directly
in the laboratory. ALPS II and related experiments are sensitive to a
different combination of mass and coupling than haloscopes
(EXPERIMENTALLY ESTABLISHED method; PRELIMINARY for future sensitivity).

Astrophysical bounds come from stellar cooling, supernovae, and
compact objects. If axions couple too strongly to photons or fermions,
they would carry away energy from stars, altering their lifetimes and
luminosities. Horizontal-branch stars, red-giant branch stars, white
dwarfs, and neutron stars provide complementary constraints across a
wide mass range. SN 1987A is especially important because axions produced
in the core could carry away energy and shorten the neutrino burst;
the observed duration therefore bounds the coupling at higher masses
(MULTI-OBSERVATION SUPPORTED constraints; PRELIMINARY for the most
recent stellar-evolution and supernova calculations).

### B5. Structure formation and small-scale signatures

Axion dark matter can affect structure formation through its small-
scale cutoff and through its self-interactions. For ultralight axions
with $m_a\sim10^{-22}$ eV, the de Broglie wavelength is of order
kiloparsecs, suppressing the formation of small halos and potentially
producing soliton cores. For QCD axions with $m_a\sim10^{-5}$ eV, the
free-streaming length is much smaller and the effect on structure is
negligible. The transition between these regimes is a key target for
Lyman-$\alpha$ forest measurements and for simulations of fuzzy dark
matter (THEORETICALLY DERIVED predictions; MULTI-OBSERVATION
SUPPORTED constraints for the ultralight end).

Axion self-interactions can also produce observable effects. A quartic
self-coupling can change the soliton profile and the merger history of
halos; higher-order interactions can produce dark acoustic oscillations
or modify the equation of state. These effects are usually small for
QCD axions but can be significant for ALPs with larger self-couplings.
Because the self-coupling is independent of the photon coupling, it
opens a separate parameter space that must be constrained by structure
formation and by direct searches (MULTI-OBSERVATION SUPPORTED as a
theoretical possibility; PRELIMINARY for observational bounds).

### B6. What would constitute a convincing axion detection?

A convincing axion detection would require a signal that is consistent
with the local dark-matter density, has the correct mass and coupling,
and is reproducible across independent experiments. For a haloscope,
this means a narrow spectral peak that appears at the same frequency in
different cavities or with different tuning methods. For a helioscope
or light-shining-through-walls experiment, it means a signal that
scales correctly with magnetic field and baseline. For an astrophysical
signal, it means a morphology and spectrum consistent with the expected
dark-matter distribution (MULTI-OBSERVATION SUPPORTED as a scientific
standard; no confirmed axion detection exists).

The field is approaching a critical juncture. If the simplest QCD axion
models are excluded over the full mass range, the focus will shift to
ALPs, ultralight fields, and other dark-sector candidates. If a signal
is found, it would not only solve the dark-matter problem but also
provide a new window into physics beyond the Standard Model, potentially
connecting cosmology to string theory and quantum gravity
(STRONGLY SUPPORTED INCOMPLETE for the current status; UNKNOWN for the
ultimate particle identity).
## 13. Bibliography

### Reviews

- Sikivie, P. (2020). "Axion dark matter." *Reviews of Modern Physics*,
  93, 015004. [UNVERIFIED exact volume/pages should be checked against ADS]
- Irastorza, I. G., & Redondo, J. (2018). "New experimental approaches
  in the search for axion-like particles." *Progress in Particle and
  Nuclear Physics*, 102, 89–159.
- Marsh, D. J. E. (2016). "Axion cosmology." *Physics Reports*, 643,
  1–79.
- Ringwald, A. (2012). "Exploring the role of axions and other WISPs in
  cosmology and particle physics with lasers and microwaves." *Physics
  Reports*, 531, 1–59. [UNVERIFIED exact title should be checked against ADS]

### Original papers

- Peccei, R. D., & Quinn, H. R. (1977). "CP conservation in the presence
  of pseudoparticles." *Physical Review Letters*, 38, 1440–1443.
- Weinberg, S. (1978). "A new light boson?" *Physical Review Letters*,
  40, 223–226.
- Wilczek, F. (1978). "Problem of strong P and T invariance in the
  presence of instantons." *Physical Review Letters*, 40, 279–282.
- Sikivie, P. (1983). "Experimental tests of the 'invisible' axion."
  *Physical Review Letters*, 51, 1415–1417.
- Preskill, J., Wise, M. B., & Wilczek, F. (1983). "Cosmology of the
  invisible axion." *Physics Letters B*, 120, 127–132.
- Abbott, L. F., & Sikivie, P. (1983). "A cosmological bound on the
  invisible axion." *Physics Letters B*, 120, 133–136.
- Dine, M., & Fischler, W. (1983). "The not so harmless axion."
  *Physics Letters B*, 120, 137–141.

### Experiment resources

- ADMX Collaboration publications.
- HAYSTAC Collaboration publications.
- CAPP (Center for Axion and Precision Physics) publications.
- DMRadio and ABRACADABRA proposals.
- CERN Axion Solar Telescope (CAST) publications.
- International Axion Observatory (IAXO) proposal.

## 14. Glossary

- **Axion:** pseudo-Nambu–Goldstone boson of the Peccei–Quinn symmetry.
- **ALP:** axion-like particle.
- **Peccei–Quinn symmetry:** global $U(1)$ symmetry introduced to solve
  the strong CP problem.
- **Misalignment:** production of axions through coherent field
  oscillations.
- **Haloscope:** experiment searching for axion dark matter through
  photon conversion in a magnetic field.
- **Helioscope:** experiment searching for solar axions.
- **Decay constant ($f_a$):** energy scale of PQ symmetry breaking.
- **Axion-photon coupling ($g_{a\gamma}$):** strength of axion-photon
  interaction.
- **Isocurvature:** perturbation in the relative densities of different
  components.
- **Topological defect:** stable field configuration such as a cosmic
  string or domain wall.

## 15. Equation and Symbol Index

- $m_a$: axion mass, eV.
- $f_a$: axion decay constant, GeV.
- $\theta$: CP-violating angle.
- $a$: axion field, GeV.
- $g_s$: strong coupling constant.
- $G_{\mu\nu}^a$: gluon field strength.
- $F_{\mu\nu}$: electromagnetic field strength.
- $\tilde{F}^{\mu\nu}$: dual electromagnetic field strength.
- $g_{a\gamma}$: axion-photon coupling, GeV$^{-1}$.
- $\Omega_a$: axion density parameter.
- $\theta_i$: initial misalignment angle.
- $H$: Hubble expansion rate.
- $\rho_a$: axion energy density.
- $E/N$: electromagnetic-to-color anomaly ratio.

## 16. Suggested Further Study

- Read the companion files on dark matter particle candidates, ultralight
  dark matter, and direct detection.
- Review the ADMX, HAYSTAC, CAPP, and DMRadio experimental papers.
- Study the stellar-cooling constraints on axion couplings.
- Examine the SN 1987A constraints on axion emission.
- Compare axion cosmology with WIMP freeze-out.

---

