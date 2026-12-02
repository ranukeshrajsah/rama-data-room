---
title: "PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D48-dark-sector/installments/PHYS-D48-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D48
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 48
domain_title: Dark Matter and Dark Energy Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000"
actual_word_count: "6,938 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 10 planned"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Newtonian mechanics and gravitation; basic cosmology (FLRW, distances) at D33 level;"
---
# PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS

```
DOCUMENT ID:            PHYS-D48
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          48
DOMAIN TITLE:           Dark Matter and Dark Energy Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000
ACTUAL WORD COUNT:      6,938 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 10 planned
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation; basic cosmology (FLRW, distances) at D33 level;
                        particle-physics vocabulary at D22 level; classical field theory at D21 level
PRIMARY SUBJECTS:       Dark matter evidence and candidates; detection strategies; dark energy; modified gravity;
                        cosmological tensions; dark-sector surveys
RELATED DOMAINS:        PHYS-D17 (GR), PHYS-D21 (QFT), PHYS-D22 (Particle Physics), PHYS-D26/27 (Condensed
                        Matter), PHYS-D33 (Cosmology), PHYS-D34 (BH Physics), PHYS-D35 (GW Physics),
                        PHYS-D41/42/44/45 (Experimental/Computational/AMO/Accelerator), PHYS-D46/47 (QG/String)
MATHEMATICAL REQUIREMENTS: Classical mechanics; basic QFT cross sections; Boltzmann equation (stated);
                           FLRW distances (stated); statistics and inference (D42 cross-ref)
EXPERIMENTAL REQUIREMENTS: None assumed for reading; experimental methods documented in Part 8
PRIMARY SOURCES:        Zwicky 1933; Rubin & Ford 1970; Ostriker–Peebles–Yahil 1974; Einasto 1965;
                        Lee–Weinberg 1977; Peccei–Quinn 1977/79; Planck 2018; DESI 2024; collaboration
                        papers per plan/BIBLIOGRAPHY.md (entries [D48-B01]–[D48-B249])
SECONDARY SOURCES:      Bertone–Hooper–Silk 2005; Jungman–Kamionkowski–Griest 1996; Feng 2010; Profumo 2017;
                        Dodelson–Schmidt 2020; Weinberg 2008; Sanders 2010; McGaugh 2020; Amendola–Tsujikawa 2010
KNOWN LIMITATIONS:      Installments 02–10 pending; Parts 3–15 incomplete; Part 2 history continues in Inst-02
NEXT INSTALLMENT:       PHYS-D48-Inst-02.md (Part 2 §§2.6 remainder–2.14: particle turn completion,
                        survey era, tensions era, controversies)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete, Ch. 1.1–1.6); Part 2 Part A — Ch. 2.1–2.6 through
c. 1980 · **Evidence classification:** Level A–E tags inline per STANDARDS_ADDENDUM S2; citations use
`[D48-Bnn]` keys resolving to `plan/BIBLIOGRAPHY.md`.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D48 Dark Matter and Dark Energy Physics: Spin-independent WIMP-nucleon σ vs mass (schematic exclusion)](assets/plots/dm_exclusion.png) <!-- asset:PHYS-D48-dm_exclusion.png -->
## 1.1 Formal definition

**Dark matter and dark energy physics** is the discipline that investigates the two gravitationally inferred
components of the universe whose microscopic nature is not described by the Standard Model of particle physics
and whose electromagnetic signatures are absent or undetected at the level needed to account for the observed
gravitational effects. Formally, the domain studies (i) the non-luminous gravitating mass whose dynamical and
lens­ing signatures exceed what the known baryonic content can supply; (ii) the late-time accelerating expansion
of the universe, whether attributed to a smooth energy component with negative pressure or to a modification of
gravity itself; and (iii) every observational and theoretical strategy — particle candidates, direct and indirect
detection, collider searches, gravitational probes, and cosmological surveys — that constrains or identifies
either component.

### 1.1.1 What "dark" means

"Dark" in this domain is a statement about *electromagnetic interaction strength*, not about the total
interaction strength or about detectability. Dark matter is defined operationally as mass that reveals itself
through gravity (and possibly through weak or feeble non-gravitational couplings) while producing no
significant electromagnetic radiation, absorption, or scattering at wavelengths where ordinary matter would be
visible. It does **not** mean non-interacting: self-interacting dark matter, dark photons, and dark-sector
couplings are all active research hypotheses. It does not mean invisible to all probes: weakly interacting
massive particles (WIMPs) and axion-like particles are, in principle, directly detectable by their tiny
non-gravitational couplings even though they emit no light. The epistemic trap — "dark = undetectable" — is
treated in §1.6 and cataloged as a misconception in Part 3.

### 1.1.2 The ~95% budget statement and its evidential basis

The standard cosmological model, ΛCDM (Λ cold dark matter), infers from fits to the cosmic microwave
background (CMB) anisotropies, baryon acoustic oscillations, supernova distances, and weak gravitational lensing
that the present-day energy budget of the universe is approximately 5% ordinary (baryonic) matter, 26% dark
matter, and 69% dark energy — i.e., the dark sector is roughly 95% of the total energy density (Level A for the
inference within ΛCDM; [D48-B21]). The precise values quoted in this treatise, Ω_m ≈ 0.315, Ω_b h² ≈ 0.0224,
Ω_Λ ≈ 0.685, come from the Planck 2018 cosmological-parameter release [D48-B21]. Two cautions are mandatory
and will recur throughout the treatise: (a) these are *model-dependent inferences* — they are the parameters of
ΛCDM, and alternative dark-sector or modified-gravity frameworks redistribute the budget; and (b) the budget is
an energy-density statement, not a statement about particle number, mass, or interaction strength. The
evidential basis itself — CMB acoustic peaks, BAO, SNe Ia — is treated as owned by D33; this domain owns the
*dark-sector interpretation* and the detection phenomenology layered on top of it.

It is worth stating precisely *how* the budget is measured, because the chain of inference is the domain's
intellectual signature. The CMB temperature and polarization anisotropies fix the physical baryon density
Ω_b h² ≈ 0.0224 essentially independently of dark-sector assumptions (Level A; [D48-B21]), through the heights
of the acoustic peaks and the damping tail — baryons enhance the odd peaks and suppress small-scale power.
The *total* matter density Ω_m h² ≈ 0.143 is fixed by the same peaks' positions and by the growth of structure
traced by galaxy surveys and lensing. The difference, Ω_DM h² = (Ω_m − Ω_b) h² ≈ 0.12, is therefore not a
direct particle detection but an *arithmetic residue* of two much better-measured quantities — which is
exactly why the dark-matter problem is so robust: even if some dark-sector candidate is wrong, the
non-baryonic gravitationally clustering component is essentially forced by the data. Dark energy enters
differently: Ω_Λ is fixed mainly by the CMB-inferred geometry (the angular size of the sound horizon) combined
with the low-redshift distance measures from supernovae and BAO [D48-B16–B21]. The reader should carry this
asymmetry forward: the *existence* of the dark sector is Level A; the *identity* of either component is not.

### 1.1.3 The distinction between the dark-matter and dark-energy problems

It is essential — and commonly blurred in popular accounts — to separate two logically distinct inference
chains that happen to share the word "dark":

- **Dark matter** is a *matter-sector* problem. The evidence is the excess gravitating mass in galaxies,
  clusters, and the early universe: flat rotation curves, cluster virial and lensing masses, CMB acoustic-peak
  heights, and large-scale-structure growth all require non-baryonic gravitating matter. Its signature is
  attractive gravity at small scales and structure formation.
- **Dark energy** is an *energy-sector* problem. Its primary evidence is the observed late-time acceleration
  of the cosmic expansion — first from Type Ia supernovae in 1998 — supported by BAO distance measures and CMB
  geometry. Its signature is repulsive (negative-pressure) gravity at cosmological scales.

The two components are observationally separable: dark matter clusters and sources gravitational lensing;
dark energy is smooth on sub-horizon scales and dominates only at late times. Whether they are physically
related — unified dark-sector models, coupled quintessence, Chaplygin-type unifications — is an open research
question treated in Parts 6 and 10. The remainder of this installment's Part 1 treats them together only
because they share the disciplinary framing of "inferred but unidentified gravitational content."

## 1.2 Objects of study

The objects of the discipline fall into four classes:

1. **Matter candidates.** The taxonomy includes thermal relics (WIMPs and their generalizations), axions and
   axion-like particles (ALPs), sterile neutrinos, primordial black holes, MACHOs and other baryonic remnants,
   warm and fuzzy (ultralight bosonic) dark matter, self-interacting dark matter, asymmetric and SIMP-type
   candidates, decaying and annihilating variants, and dark-sector composites (dark photons, dark Higgs,
   milli-charged particles). Each is defined by mass, coupling, production mechanism, relic abundance,
   self-interaction strength, and lifetime. The full taxonomy is developed in Part 3 (concepts) and Part 6
   (frameworks); detection strategies for it occupy Parts 7–8.
2. **Energy components.** The cosmological constant Λ; dynamical dark energy (quintessence, phantom, k-essence,
   coupled models, Chaplygin gas, holographic and entropic constructions); and the effective description
   w(z) = p/ρ and its parametrizations (CPL w₀, w_a).
3. **Detection strategies.** Direct detection (nuclear and electron recoils), indirect detection (γ-rays,
   cosmic-ray antimatter, neutrinos, radio and X-ray signatures), collider searches (missing energy, mono-X,
   long-lived particles, beam dumps), and gravitational probes (lensing, stellar streams, black-hole
   superradiance, standard sirens).
4. **Surveys and observatories.** CMB experiments (Planck legacy; CMB-S4, Simons Observatory, PIXIE in
   prospect); galaxy surveys (DES, KiDS, HSC, DESI, Euclid, Vera Rubin/LSST, Roman); neutrino telescopes
   (IceCube, ANTARES, KM3NeT, future P-ONE/Gen2); pulsar-timing arrays (NANOGrav, EPTA, PPTA, IPTA); and
   gravitational-wave facilities (LIGO/Virgo/KAGRA, LISA) insofar as they serve dark-sector science.

## 1.3 Central questions

The discipline is organized around three questions of descending generality:

1. **What is dark matter made of?** Equivalently: which of the candidate classes — or which alternative
   explanation (modified gravity, unmodeled baryons, systematic error) — accounts for the full body of
   gravitational evidence? This is the dominant question of the field as of the research cutoff (2026-11).
2. **Why does the expansion of the universe accelerate, and what is the dark-energy component?** Is it a
   cosmological constant with its notorious fine-tuning problem, a dynamical field, an artifact of modified
   gravity or inhomogeneity, or a signature of new early-universe physics? (Level B for the acceleration
   itself [D48-B16–B18]; Level D–E for all specific microphysical explanations [D48-B57, D48-B59, D48-B60].)
3. **Do the cosmological tensions — H₀, S₈, and growth — signal new dark-sector physics?** The ~5σ Hubble
   tension between local distance-ladder and CMB-inferred values, and the milder S₈/growth discrepancies,
   are actively contested between systematics and new physics (Level D–E for new-physics readings;
   [D48-B31–B41]).

## 1.4 Boundaries of the discipline

D48 is a *synthesis and interpretation* domain. It owns the dark-sector reading of results produced
elsewhere, and it does not re-derive the underlying machinery:

- **FLRW cosmology, distance measures, CMB anisotropy formation, inflation, BBN, and LSS formation theory**
  → **D33**. D48 states these results and cites them.
- **Einstein field equations, exact solutions, classical tests of GR** → **D17**. D48 owns modified-gravity
  *cosmological phenomenology* (screening, μ/Σ parametrization, PPN limits) but deeper field-theoretic
  construction defers to D46/D47 where it becomes a fundamental-theory question.
- **Gravitational-wave detection science, waveform modeling, standard-siren methodology, PTA analysis** →
  **D35**. D48 cites standard sirens and PTA dark-energy probes only as applications.
- **Standard Model, supersymmetry, neutrino oscillations, accelerator physics proper** → **D22/D21**. D48 owns
  DM-specific candidates, their cosmological production, and DM searches at colliders and beam dumps.
- **Ensembles and the Boltzmann equation as formalism** → **D07**. D48 derives freeze-out as an application.
- **Stellar/galaxy/gas physics proper** → **D31/D32**. D48 owns only the dark-matter inferences drawn from
  astrophysical systems.
- **Black-hole physics, evaporation, thermodynamics** → **D34**. D48 owns only PBH-as-dark-matter formation
  windows and density constraints.
- **Detector fundamentals, radiopurity techniques, accelerator and AMO methods** → **D41/D44/D45**. D48 owns
  the dark-sector-specific designs and analyses.
- **Simulation methodology** (N-body/hydro codes) → **D42**; D48 cites simulation *results* as evidence.

Where a boundary topic genuinely straddles two domains, the authoritative-home rule of BLUEPRINT §4 applies:
material lives in exactly one treatise and is cross-referenced elsewhere. A reader approaching from D33 should
note the division of labor explicitly: D33 derives the FLRW metric, the Friedmann equations, the sound horizon,
the acoustic-peak physics, and the distance ladder; this treatise *consumes* those results and asks only what
they imply about the dark sector — which components are required, which candidates satisfy the requirements,
and which observations could distinguish among them.

## 1.5 Neighboring-fields map and the triangulation epistemology

The dark sector is the most cross-disciplinary problem in physics: its evidence base draws on Galactic
astrophysics (D31), cosmology (D33), particle physics (D22), gravitation (D17, D35), condensed-matter detector
technology (D26/D27), and statistical inference (D42). The discipline's distinctive epistemic structure is
**convergent triangulation**: no single observation establishes the dark sector, and no single null result
excludes it. Flat rotation curves alone admit modified-gravity explanations; cluster lensing alone admits
exotic baryonic explanations; CMB peaks alone admit early-universe modifications. What gives the dark-matter
hypothesis its Level-A status for the *gravitational inference* is the *simultaneous* satisfaction of
independent probes — dynamical masses, lensing masses, and CMB/LSS abundances that agree on the same Ω_DM to
within a few percent (Level A for the concordance; [D48-B21, D48-B09]). This triangulation logic — and its
failure modes, where probes share a systematic or a modeling assumption — is the analytical spine of the
entire treatise and will be revisited in Part 14's critical synthesis.

## 1.6 Branches overview and contemporary relevance

Following the reconnaissance map (plan/RECONNAISSANCE.md §3), the domain has fourteen branches: (1) history;
(2) gravitational evidence; (3) candidate taxonomy; (4) production mechanisms and relic abundances;
(5) direct detection; (6) detector technologies; (7) indirect detection; (8) collider searches;
(9) dark-energy phenomenology; (10) modified gravity; (11) cosmological tensions; (12) survey and
observatory programs; (13) statistical inference and systematics; (14) future prospects.

Contemporary relevance as of the 2026 research cutoff is unusually high: the field is in a *precision-squeeze*
regime. Canonical WIMP parameter space has been largely excluded by LZ, XENONnT, PandaX-4T, and PICO-class
results [D48-B101–B105]; next-generation axion haloscopes (ADMX, ABRACADABRA, ORGAN, MADMAX, IAXO) are
probing QCD-axion parameter space directly [D48-B136]; DESI's 2024 BAO release produced a contested mild
preference for w < −1 [D48-B26]; Euclid's first cosmology results and Rubin/LSST's first light have just begun
to land [D48-B27, D48-B29]; and the H₀ tension has hardened to ~5σ [D48-B31, D48-B34]. The 2020s are therefore
a transitional decade: either a detection lands, or the field completes its pivot from "what is the dark
matter?" to "which of the surviving candidates, if any, survives the Stage-IV surveys?" — a question this
treatise addresses head-on in Parts 6, 10, and 12.

A further contemporary feature deserves emphasis because it shapes the treatise's organization: the field's
*maturity inversion*. In most of physics, theory leads and experiment follows; in the dark sector, the
experimental program (underground detectors, space telescopes, survey observatories, collider searches) has
outpaced the theory — the parameter space of plausible candidates is now so thoroughly mapped that the
binding constraint is increasingly *observational sensitivity* rather than model-building ingenuity. This is
the opposite of the situation in, say, supersymmetry proper, and it explains why Parts 7–8 (phenomena and
experimental foundations) carry unusually heavy weight in this treatise relative to the 15-part template's
default allocation.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Part A in this installment: §§2.1–2.6 through c. 1980. Part B — the particle-theory completion, the
detection eras, the dark-energy discovery, the survey era, the tensions era, and the controversies —
continues in Installment 2.)*

## 2.1 Prehistory: ambient mass-discrepancy intuition (1900–1932)

The first inklings of missing mass predate the term "dark matter" by more than a decade, and they arose in
three distinct contexts.

**Kapteyn's stellar dynamics (1922).** Jacobus Kapteyn, working with proper-motion data for nearby stars,
estimated the total mass of the Galaxy from the virial theorem applied to the solar neighborhood and found a
density of gravitating matter exceeding what luminous stars could supply — a "dark matter" of unresolved faint
stars [Level C; historical narrative; src: [D48-B70]]. Kapteyn's problem was later recognized as partly a
measurement artifact of his era's proper-motion data, but it established the *method* — using stellar kinematics
to weigh invisible matter — that would become the template for all subsequent dark-matter inferences.

**Oort's vertical disk dynamics (1932–1937).** Jan Oort applied the same logic to the vertical motions of stars
above and below the Galactic plane, deriving a local dynamical mass density of roughly twice the density
attributable to known stars and gas — the first evidence for unseen matter *within* the disk, later understood
as a mix of faint stars, gas, and (in retrospect) the local dark-matter halo contribution [Level B for the
kinematic method; the interpretation evolved; src: [D48-B70, D48-B196]]. Oort's result is historically crucial
because it demonstrated the discrepancy in *our own* Galaxy, not only in external nebulae — a point often lost
in retellings that start at Zwicky.

**Charlier's infinite-universe speculation and ambient alternatives.** The Swedish astronomer Carl Charlier had
earlier argued that an infinite, hierarchically clustered universe could evade Olbers' paradox without a
dark-matter hypothesis; conversely, some contemporaries proposed that the "missing mass" might be supplied by
diffuse gas or unresolved stars rather than a new component [Level C; historical; src: [D48-B70]]. These
alternatives framed — and still frame — the central methodological question of the field: when a gravitational
inference exceeds the luminous inventory, is the resolution new matter, new physics, or new accounting?
A related thread is the "missing mass" debate inside the Milky Way's disk itself: Oort's vertical-oscillation
measurements repeatedly suggested a local density of gravitating matter exceeding the known stellar inventory,
and the interpretation oscillated for decades between faint stars, unobserved gas, and genuinely dark
components [Level B; src: [D48-B70, D48-B196]]. It is a salutary historical fact that the *local* dark-matter
density ρ_⊙ ≈ 0.3–0.4 GeV/cm³ used throughout direct-detection rate calculations (§5, Part 5) descends
directly from this Oort-lineage of measurements, and that its value remains convention-dependent at the
~20–30% level — a systematic that propagates into every exclusion limit quoted in Part 8.

By the early 1930s the ingredients existed — stellar dynamics, the virial theorem, photographic spectroscopy of
external nebulae — but the decisive extragalactic demonstration awaited Fritz Zwicky.

## 2.2 Zwicky 1933: the Coma cluster virial analysis and the coinage of "dunkle Materie"

The intellectual context matters: by 1933, extragalactic nebulae were established as external galaxies
(Hubble 1924–26), their recession velocities measurable (Slipher, Humason), and clusters of galaxies
recognized as physical associations. What was missing was a reliable *mass* estimator for a system too distant
to resolve into stars. Zwicky's insight was to use the galaxies themselves as test particles — their line-of-sight
velocity dispersion traces the cluster's gravitational potential exactly as stellar velocities trace a
galaxy's. In 1933 Fritz Zwicky published "Die Rotverschiebung von extragalaktischen Nebeln" (*Helvetical Physica Acta*
6, 110–127), a paper whose title advertises spectroscopy but whose lasting contribution is dynamical [D48-B01].
Analyzing radial velocities of galaxies in the Coma cluster, Zwicky applied the virial theorem to infer the
total gravitating mass and compared it with the mass implied by the cluster's luminosity. He found a
mass-to-light ratio of order 100–400 in solar units (the precise value depends on adopted radius and
dispersion; modern reanalyses give M/L_V ≈ 200–300 within the virial radius) — far exceeding the ~1–10 typical
of stellar populations — and concluded that the cluster must contain a large amount of unseen matter. He called
it *dunkle Materie*: dark matter.

The modern assessment of this episode is nuanced and instructive:

- **Zwicky was directionally right but quantitatively uncertain.** His velocity sample was small (~tens of
  galaxies), his cluster membership criteria loose, and his mass estimator crude by modern standards. The
  famous "factor of ~100" was not the clean measurement it is often portrayed as; later work (Bahcall &
  Soneira 1980 [D48-B05]; X-ray and lensing analyses) revised the numbers while confirming the qualitative
  conclusion.
- **He was largely ignored for ~40 years.** The paper was in German, appeared in a Swiss journal, and its
  conclusion was so far outside the then-plausible inventory of matter that it was treated as an anomaly of
  Coma rather than a universal problem. The historiography here — how a correct inference can be correct and
  still lost — is itself a case study in scientific reception (see Sanders 2010 [D48-B70]).
- **His skepticism was partly methodological.** Zwicky himself distrusted virial analyses of unrelaxed
  clusters; he applied the test to Coma partly *because* it was the best-studied system, not because he was
  certain of the result. This caution was vindicated — Coma is indeed dynamically complex — but the
  mass discrepancy he found survived every subsequent refinement.
- **The method he used is worth reconstructing.** For a self-gravitating system in equilibrium, the scalar
  virial theorem states 2K + U = 0, where K is the total kinetic energy and U the gravitational potential
  energy. For a cluster of N galaxies with observed line-of-sight velocity dispersion σ_v and characteristic
  radius R, K ≈ (3/2) M σ_v² (isotropic velocities) and U ≈ −α G M²/R with α an order-unity structure
  constant (~3/5 for a uniform sphere, larger for concentrated profiles). Eliminating U gives
  M ≈ (3/α) σ_v² R / G — a *mass estimator requiring only kinematics*, with no assumption about what the mass
  is made of. Zwicky's Coma velocities (σ_v ~ 1000 km/s over R ~ 1–3 Mpc depending on adopted membership) gave
  M ~ 10¹⁵ M_☉ within the virial region, versus a luminous mass of order 10¹³–10¹⁴ M_☉ [Level B for modern
  values; Zwicky's own numbers were cruder; src: [D48-B01, D48-B05, D48-B07]]. The M/L ≈ 100+ followed
  immediately, and the inference "unseen gravitating mass" is exactly as forced today as it was in 1933 —
  only the error bars have shrunk.

Level A for the historical event and the qualitative conclusion (cluster M/L ≫ stellar M/L); Level B for the
modern quantitative values [D48-B05, D48-B07].

## 2.3 1930–1960: cluster mass budgets, Babcock's M31 curve, and the contested interpretation

The interwar decades produced a second, independent line of evidence — in *galaxies* rather than clusters —
but it was contested from the start.

**Horace Babcock's M31 rotation curve (1939).** Using optical spectroscopy of Hα and other emission lines
across the Andromeda Nebula, Babcock measured rotation velocities out to large galactocentric radii and found
they remained high (~200–250 km/s) far beyond the visible disk — where Keplerian falloff v ∝ r^(−1/2) would
predict a decline [Level B; historical; the interpretation was contested then and now; src: [D48-B12, D48-B70]].
Babcock himself attributed the discrepancy partly to *extinction and uncertain mass-to-light ratios*, and the
result did not immediately launch a dark-matter program; it was absorbed into the "mass models of galaxies"
literature alongside radial-orbit analyses.

**Cluster mass-to-light work.** Throughout the 1950s–60s, the growing body of cluster velocity data (notably
from Humason, Mayall, and the Mt. Wilson programs) repeatedly produced M/L ~ tens to ~100+ in solar units —
values uncomfortable for purely stellar populations but often attributed to faint stars, gas, or to
unrecognized cluster membership errors [Level C; src: [D48-B05, D48-B70]]. The X-ray detection of hot intracluster
gas (Cavaliere & Fusco-Femiano; early 1970s) added a second, independent mass probe — hydrostatic equilibrium
of the X-ray-emitting plasma — that agreed with the virial/lensing masses [Level B; src: [D48-B150, D48-B151]].

**Oort's disk dark matter and the "missing mass in the plane" debate.** As noted in §2.1, Oort's vertical-
dynamics result kept the local discrepancy alive; its interpretation oscillated between faint stars, gas, and
non-baryonic matter across the decades [Level B; src: [D48-B70, D48-B196]].

**de Vaucouleurs' mass models.** Gérard de Vaucouleurs' systematic photometry and mass models of galaxies
(providing the r^(1/4) profile and luminosity–diameter–velocity relations later feeding the Tully–Fisher law)
made quantitative mass budgets possible but did not by themselves resolve the missing-mass question
[Level B; src: [D48-B13, D48-B70]]. His catalog of nearby galaxies and the luminosity classification that
became the standard reference frame for mass-to-light work meant that by the late 1960s an astronomer could
compute, for any bright galaxy, the luminous mass implied by its light and compare it with the dynamical mass
implied by its velocities — the comparison that would become routine with the Tully–Fisher relation.

**The X-ray cluster gas as a second mass probe.** A crucial methodological advance of this era was the
recognition that rich clusters contain a hot (kT ~ 5–10 keV), X-ray-emitting intracluster medium whose
emission measure traces its density. If the gas is in hydrostatic equilibrium in the cluster potential, its
emission-weighted temperature and density profile yield the total gravitating mass independently of galaxy
kinematics — the first genuinely *independent* confirmation that cluster M/L is dominated by unseen matter
[Level B; the method and its systematics are treated in Part 7; src: [D48-B150, D48-B151, D48-B152]]. The
convergence of three different mass estimators — galaxy velocity dispersion, X-ray hydrostatic equilibrium,
and (from the 1980s) gravitational lensing — is the modern cluster mass budget, and it is already implicit in
the 1970s work even though the lensing leg had not yet matured.

The characteristic feature of 1930–1960 is that *both* the evidence and the skepticism were correct: the mass
discrepancies were real, but the community lacked (a) a demonstrated non-baryonic candidate, (b) a decisive
independent probe, and (c) the theoretical machinery (particle cosmology, precision CMB) to make the inference
compelling. The problem festered as "missing mass" rather than "dark matter."

## 2.4 1965–1979: halos become explicit — Einasto, Ostriker–Peebles–Yahil, and Bahcall

The decisive shift from "anomalous mass" to "extended dark halo" occurred in the late 1960s and 1970s, driven
by three converging developments.

**Einasto's composite mass models (1965).** Jaan Einasto, modeling the Galaxy's rotation curve and stellar
kinematics, showed that no reasonable distribution of *luminous* mass reproduces the flat outer rotation curve
and the vertical disk dynamics simultaneously; he proposed an extended, massive, roughly spherical **dark
halo** with a density profile declining more slowly than the luminous disk [Level B; historical; src:
[D48-B04, D48-B70]]. Einasto's halo — a near-isothermal, extended, dark component — is the direct ancestor of
the modern NFW-like halo models used throughout this treatise. His 1965 paper in *Trudy Inst. Astrofiz.
Alma-Ata* was in Russian-language literature and long under-cited; the modern literature restored his
priority. Einasto's deeper contribution was conceptual: he treated the dark halo not as an ad-hoc fix for one
curve but as a *structural component of the Galaxy* with its own density law, scale radius, and total mass —
the same composite-model philosophy (luminous disk + bulge + dark halo) that underlies every modern galaxy
mass model. The modern NFW profile ρ ∝ r^(−1)(r+r_s)^(−2) [D48-B137 discussion in Part 7] is a descendant of
this program.

**Ostriker–Peebles–Yahil (1974).** In "The Size and Mass of Galaxies, and the Mass of the Universe,"
Ostriker, Peebles, and Yahil combined galaxy velocity dispersions, sizes, and the growing cluster data to
argue that galaxies are embedded in massive dark halos and that the *universe's* mass density far exceeds the
luminous inventory [Level A for the historical claim; src: [D48-B03]]. This paper is the hinge between the
"galactic missing mass" problem and the "cosmological missing mass" problem — the latter feeding directly
into the Ω_m < 1 debate that would culminate in the dark-energy discovery. Their argument had two prongs:
galaxies' measured velocity dispersions and sizes implied M/L far above stellar values *for typical
field galaxies*, and the abundance of such galaxies, integrated over the luminosity function, implied a cosmic
mass density Ω ~ 0.2–1 in units of the critical density — comfortably above the baryonic density Ω_b ≲ 0.1
that nucleosynthesis already constrained. The paper thus made "missing mass" a *cosmological* problem, not
merely a galactic one.

**Bahcall's mass-to-light program (1979–80).** Neville Bahcall and collaborators systematized cluster
mass-to-light ratios and luminosity functions (Bahcall & Soneira 1980 [D48-B05]), establishing that rich
clusters have M/L ~ 100–300 h in solar units — a value that, combined with the luminosity density of the
universe, implied Ω_m ≪ 1 if clusters were representative, and that became a canonical input to the
"missing mass" cosmology of the 1980s. Bahcall's school also supplied early strong-lensing analyses of
clusters [Level B; src: [D48-B05, D48-B09]].

By 1979–80 the situation was qualitatively clear to a growing minority: galaxies sit in dark halos; clusters
are dominated by dark matter; and the total gravitating density of the universe exceeds the luminous density
by a large factor. What remained missing was (i) the decisive *rotation-curve* demonstration at modern
precision, (ii) the first viable *particle* candidates, and (iii) a name and a research program. The first two
arrived essentially simultaneously in the late 1970s.

## 2.5 Rubin & Ford 1970 and the flat-rotation-curve era; the 21-cm confirmation

**Vera Rubin and Kent Ford's Andromeda survey (1970).** Using the new image-tube spectrograph at Kitt Peak (the
technology that made faint Hα spectroscopy routine — an electronic image intensifier that multiplied photon
efficiency by an order of magnitude over photographic plates), Rubin and Ford measured rotation velocities
across M31 and published "Rotation of the Andromeda Nebula from a Spectroscopic Survey of Emission Regions"
(*ApJ* 159, 379–403) [D48-B02]. The survey's power was statistical: dozens of HII regions at many radii,
each with a measured Doppler shift, tracing the circular velocity from the nucleus to the last measurable
point. Their result — rotation curves that remain approximately flat to the largest measured
radii — became the iconic evidence for dark matter, and the Rubin–Ford curve is reproduced in essentially
every modern review [D48-B12, D48-B61, D48-B63]. Rubin's subsequent programs extended the same technique to
dozens of spiral galaxies and established the *universality* of the flat-curve phenomenon — it was not an M31
quirk but a property of essentially all disk galaxies — which is what elevated the result from an anomaly to a
structural law of galaxy dynamics.

Two qualifications matter for accuracy. First, flat rotation curves were *not* discovered by Rubin and Ford —
Babcock had seen the M31 anomaly in 1939, and Rogstad & Shostak's 21-cm work on external galaxies in the early
1970s had already shown flat HI curves [Level B; src: [D48-B12, D48-B70]]. What Rubin and Ford supplied was
*systematic optical spectroscopy of many HII regions across many radii*, turning a scattered anomaly into a
universal pattern — the difference between an observation and a law. Second, the flat-curve claim applies to
the *shape* of the curve at intermediate-to-large radii, not literally v = const everywhere; the inner rise and
the outermost decline are real and well understood.

**The 21-cm confirmation and universality.** Neutral-hydrogen 21-cm synthesis (Rogstad & Shostak; later Bosma,
Begeman, and the Westerbork/Very Large Array programs) extended rotation curves beyond the optical disk and
confirmed flatness in dozens of spirals [Level B; src: [D48-B12]]. The 21-cm line was decisive for two
reasons: HI extends roughly twice as far as the stellar disk, probing the halo at radii where the discrepancy
is largest; and its narrow intrinsic linewidth makes velocity measurement cleaner than optical emission-line
work. The result was soon systematized: the
Tully–Fisher relation (luminosity L ∝ v_max^α, α ≈ 4) [Level A for the empirical law; the physical
interpretation via halo abundance matching is Level B/C; src: [D48-B13]] showed that rotation velocity traces
halo mass, and Persic–Salucci–Stel's "universal rotation curve" showed the curve shapes form a one-parameter
family governed by luminosity [D48-B13]. By the mid-1980s the dark-halo interpretation of spiral-galaxy dynamics
was the consensus view, though still not a *demonstrated* one — the alternative that the visible mass had been
miscounted (e.g., by wrong M/L ratios) was only fully closed by the later X-ray, lensing, and CMB arguments.

The Tully–Fisher relation deserves a quantitative note because it is the first place the dark sector touched
*precision* cosmology. L ∝ v^4 with scatter ≲ 0.5 mag implies, through the virial relation M ∝ v²R and the
disk scaling R ∝ L^(1/2)-ish, a nearly constant M/L across five decades of luminosity — a striking regularity
that pure-stellar models struggle to produce but that falls out naturally if every galaxy sits in a halo whose
mass correlates tightly with its luminous content [Level B; src: [D48-B13, D48-B70]]. Its modern use as a
distance indicator (the "Tully–Fisher distance ladder") is a D33 topic; here it matters as evidence that the
dark halo is not a random add-on but a *correlated* component of galaxy formation — a constraint that any
successful dark-matter model must reproduce, and one that the small-scale-structure anomalies of Part 7
(core–cusp, too-big-to-fail) will later complicate.

**Worked example — enclosed mass from a flat rotation curve (unit-checked).**
Take a representative spiral (cf. M31 as measured by Rubin & Ford [D48-B02] and extended by 21-cm data
[D48-B12]): a flat circular velocity v_c ≈ 250 km/s out to r ≈ 30 kpc. For a test particle on a circular orbit,
centripetal balance gives M(< r) = v_c² r / G. Substituting v_c = 2.50 × 10⁵ m s⁻¹ and
r = 30 kpc = 30 × 3.086 × 10¹⁹ m = 9.26 × 10²⁰ m:

M(< 30 kpc) = (2.50 × 10⁵)² × 9.26 × 10²⁰ / (6.674 × 10⁻¹¹)
            = (6.25 × 10¹⁰) × (9.26 × 10²⁰) / (6.674 × 10⁻¹¹)
            = 8.68 × 10⁴¹ kg ≈ 4.4 × 10¹¹ M_☉.

The visible disk+bulge of such a galaxy has M/L_V ~ 3–10 and luminosity ~1–3 × 10¹⁰ L_☉, i.e., a stellar mass
of only ~10¹¹ M_☉ — so the dynamical mass exceeds the stellar mass by a factor of several within 30 kpc, and the
discrepancy *grows* with radius because v stays flat while the Keplerian expectation v ∝ r^(−1/2) would
require M(< r) to stop growing [Level A for the mechanics; Level B for the specific galaxy values; src:
[D48-B02, D48-B12, D48-B13]]. This is the cleanest possible statement of the missing-mass problem: the same
G that works in the solar system demands ~10¹¹–10¹² M_☉ of gravitating matter where only ~10¹¹ M_☉ of stars
are seen.

**Figure description (Fig. D48-2.1).** *Rotation-curve diagnostic.* A schematic plot of circular velocity v(r)
versus galactocentric radius r (log–log axes). Two curves are drawn: (a) the Keplerian expectation v ∝ r^(−1/2)
for a point mass of the visible luminosity, declining steeply beyond the optical edge r_opt; (b) the observed
approximately flat curve v ≈ v_max extending well beyond r_opt. The shaded region between the two curves is
labeled "dynamically required but unseen mass"; the enclosed-mass integral M(< r) = v²r/G is indicated at two
radii to show that flat v implies M ∝ r, i.e., an extended halo whose density ρ ∝ r^(−2). Data points
schematically reproduce the M31-style flatness of Rubin & Ford [D48-B02] and the 21-cm extension of Rogstad &
Shostak [D48-B12]. (Textual description per BLUEPRINT §11; figure to be rendered in Part 13 archive.)

## 2.6 The particle-DM turn begins (1977–1980): thermal relics, axions, and primordial black holes

The late 1970s saw the missing-mass problem acquire its first *microscopic* candidates — a development that
transformed "dark matter" from an astronomical bookkeeping anomaly into a particle-physics problem. This
installment covers the pre-1980 portion of this turn; its completion (SUSY neutralinos, sterile neutrinos,
microlensing MACHOs, SIDM/WDM/FDM) is deferred to Installment 2.

**The Lee–Weinberg bound (1977).** Benjamin Lee and Steven Weinberg asked the converse question: if heavy
particles existed in the early universe with weak-scale annihilation cross sections, how abundant would they be
today? Their answer — that a stable particle with mass ~GeV and annihilation cross section ~weak scale
naturally yields a relic density comparable to the observed cosmological mass density — is the **WIMP miracle**
[Level A for the calculation; Level C for its interpretation as a detection guarantee; src: [D48-B42]].
The parametric result, developed fully in Part 5, is Ω_χ h² ≈ 3 × 10⁻²⁷ cm³ s⁻¹ / ⟨σv⟩ — a particle physics
cross section maps directly onto a cosmological abundance. **Numerical check (unit-consistent):** the
"WIMP miracle" value ⟨σv⟩ ≈ 3 × 10⁻²⁶ cm³ s⁻¹ (the canonical weak-scale annihilation rate for a ~100 GeV
particle with electroweak couplings) inserted into the Lee–Weinberg scaling gives Ω_χ h² ≈
3 × 10⁻²⁷ / 3 × 10⁻²⁶ ≈ 0.1 — i.e., a relic density of order the *total* matter density, within a factor of a
few of the observed Ω_m h² ≈ 0.143 [D48-B21]. The coincidence is real but should not be oversold: it holds
only for particles near the weak scale with weak-scale couplings, it says nothing about the particle's
identity, and — as Parts 6–8 document — much of that canonical parameter space has since been excluded by
direct, indirect, and collider searches. The miracle is that the required cross section is *not* fine-tuned;
the failure is that nature appears not to have chosen it. This single equation is the reason "dark matter"
and "particle physics beyond the Standard Model" became inseparable concepts; it also explains why the
subsequent 40 years of accelerator and direct-detection searches were organized around the weak scale.

**The Peccei–Quinn mechanism and the axion (1977–1979).** Independently of the missing-mass problem,
particle theorists had a strong-CP problem: QCD permits a CP-violating θ-term that is constrained to
θ ≲ 10⁻¹⁰ by the neutron electric-dipole-moment limit. Peccei and Quinn proposed a spontaneously broken global
U(1) symmetry whose pseudo-Nambu–Goldstone boson — the axion — dynamically relaxes θ to zero [Level A for the
papers' existence and mechanism; Level B for the axion as DM candidate; src: [D48-B43, D48-B44]]. Weinberg and
Wilczek named and analyzed the particle in 1978 [D48-B45, D48-B46]. Crucially, the axion turned out to be an
excellent dark-matter candidate through the **misalignment mechanism**: a coherent oscillating classical field
produced in the early universe redshifts as matter, with abundance set by the symmetry-breaking scale f_a
(Part 5 derives Ω_a h² ∝ f_a^{7/6} m_a^{−1/2}). The axion mass is inversely proportional to f_a,
m_a ≈ 6 μeV (10¹² GeV / f_a) for the canonical QCD axion — so the cosmologically interesting window
f_a ~ 10¹¹–10¹² GeV corresponds to m_a ~ 6–60 μeV, an *ultralight* particle utterly unlike a WIMP
[Level B; src: [D48-B43–B46, D48-B63]]. The axion thus gave the field its second great candidate
class — ultralight, feebly coupled, and requiring entirely different detection strategies (haloscopes,
telescopes, helioscopes) than WIMPs. It also introduced the concept of *coherent field* dark matter — a
classical oscillating scalar rather than a gas of particles — whose wave-dynamical consequences (solitons,
granulation, interference) occupy Part 10.

**Primordial black holes (Hawking 1971; Carr–Hawking 1974).** Stephen Hawking's 1971 analysis of
gravitationally collapsed objects of very low mass showed that small black holes evaporate via quantum
particle emission, setting a minimum mass for black holes surviving to the present [D48-B51]. Carr & Hawking's
1974 paper "Black Holes in the Early Universe" established that black holes formed in the early universe
could plausibly contribute to the cosmological density and derived the first mass-window constraints from
big-bang nucleosynthesis and the observed γ-ray background [D48-B52]. The evaporation physics matters
directly for the DM question: a PBH of mass M emits Hawking radiation with lifetime
τ ≈ (M / 10¹² kg)³ × 10¹⁰ yr (order-of-magnitude; precise coefficients in Part 6), so PBHs lighter than
~10¹⁵ g have evaporated by today and cannot be the dark matter, while heavier ones survive. This made PBHs
the third classical dark-matter candidate — and, unlike particles, made of nothing but gravity. Its modern
constraints (microlensing surveys, evaporation γ-ray limits, dynamical friction, LIGO/Virgo merger rates,
CMB accretion limits) and surviving windows are treated in Part 6; the point for
the history is that by 1980 three distinct dark-matter hypotheses already existed: particle (WIMP, axion) and
compact-object (PBH), alongside the purely gravitational alternatives (modified gravity, unseen baryons) that
were never fully excluded.

**Where the field stood in 1980 — a summary.** The gravitational evidence was mature and multiply confirmed
(rotation curves, cluster virial/X-ray/lensing masses, rising cosmological Ω_m); the candidate physics had just
begun (thermal relics, axions, PBHs); the detection era had not started (the first cryogenic direct-detection
experiments were a decade away); and the dark-energy problem did not yet exist as such — the cosmological
constant was a known fine-tuning puzzle [Weinberg 1989's framing postdates this; the problem itself was
recognized earlier; Level C; src: [D48-B60]] but the accelerating expansion would not be discovered for another
18 years. Equally important, the *methodological* template was set: the field would proceed by triangulation —
each new probe (lensing in the 1980s–90s, CMB in the 2000s, precision surveys in the 2010s–20s) either
strengthening the dark-sector inference or exposing a shared systematic — and the history of the next four
decades is largely the history of that triangulation being tested, refined, and occasionally contested.

---

*Installment 1 ends at §2.6 (through c. 1980). Installment 2 completes Part 2: the remainder of §2.6 (SUSY
neutralinos, sterile neutrinos, microlensing surveys), §2.7 (SIDM/WDM/FDM diversification), §2.8 (direct
detection era), §2.9 (indirect era), §2.10 (colliders), §2.11 (dark-energy discovery), §2.12 (survey era),
§2.13 (tensions era), and §2.14 (controversies and corrections).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        48 — Dark Matter and Dark Energy Physics
CURRENT DOCUMENT ID:   PHYS-D48
CURRENT PART:          1 complete; Part 2 Part A complete through §2.6 (c. 1980)
CURRENT CHAPTER:       Ch. 1.1–1.6; Ch. 2.1–2.6 (partial, through 1980)
COMPLETED SECTIONS:    Part 1 (all six TOC chapters); Part 2 §§2.1–2.5 and §2.6 pre-1980 portion
                       (prehistory, Zwicky 1933, 1930s–60s, Einasto/OPY/Bahcall, Rubin–Ford/21-cm,
                       Lee–Weinberg, Peccei–Quinn/axion, Hawking/Carr–Hawking PBH)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 remainder: §2.6 completion (SUSY neutralino; Dodelson–Widrow 1994; Shi–Fuller;
                       MACHO/EROS/OGLE microlensing), §2.7 (SIDM Spergel–Steinhardt 2000; WDM; FDM/ULA
                       Hu–Barkana–Gruzinov 2000; SIMP/ELDER), §2.8 (direct detection: CDMS, DAMA/LIBRA,
                       XENON/LUX/PandaX, PICO/COUPP, DRIFT), §2.9 (indirect: EGRET→Fermi-LAT, dSph, GC excess,
                       AMS-02, PAMELA, DAMPE/CALET, IceCube), §2.10 (colliders: LEP, LHC mono-X, NA64/E137,
                       LSND/MiniBooNE), §2.11 (DE discovery: SNe Ia 1998, WMAP, Planck), §2.12 (surveys:
                       DES, DESI 2024, Euclid, Rubin/LSST, Roman, CMB-S4/SO/PIXIE, SKA, LISA/IPTA),
                       §2.13 (tensions: SH0ES, KiDS/HSC S8, eDE, DESI w hints), §2.14 (controversies);
                       then Parts 3–15 per TOC
APPROXIMATE WORD COUNT: 6,938 (wc -w) of 85,000 target (~8.2%)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md; plan/BIBLIOGRAPHY.md;
                       MASTER_DIRECTIVE.md; BLUEPRINT.md; standards/STANDARDS_ADDENDUM.md;
                       exemplar PHYS-D01-Inst-01.md
EQUATIONS DOCUMENTED:  none formally yet (Part 5 pending); previewed verbally: Ω_χh² ≈ 3×10⁻²⁷ cm³/s/⟨σv⟩
                       (Lee–Weinberg), M(<r) = v²r/G (worked example §2.5), Ω_a h² ∝ f_a^{7/6} m_a^{−1/2}
                       (misalignment, previewed)
IMPORTANT CONCEPTS ESTABLISHED: dark vs non-interacting distinction; DM vs DE inference separation;
                       triangulation epistemology; ~95% budget as model-dependent inference; Zwicky virial
                       analysis; Einasto halo; flat rotation curves; Tully–Fisher; universal rotation curve;
                       WIMP miracle / thermal relic; axion misalignment; PBH windows; domain boundaries
CROSS-REFERENCES CREATED: D17 (GR), D21 (QFT), D22 (particles), D26/27 (detector materials), D33 (cosmology —
                       owns FLRW/CMB/LSS formalism), D34 (PBH physics), D35 (GW sirens/PTA), D41/44/45
                       (experimental/AMO/accelerator fundamentals), D42 (inference/simulations), D46/47 (QG/string)
UNRESOLVED RESEARCH QUESTIONS: none blocking generation; bibliography entries for Kapteyn 1922 and Oort
                       1932–37 are not in plan/BIBLIOGRAPHY.md — covered via Sanders 2010 [D48-B70] historical
                       synthesis; consider adding primary entries at Part 15
KNOWN ERRORS REQUIRING REVIEW: none identified
EXACT NEXT GENERATION TASK: Write PHYS-D48-Inst-02.md — complete Part 2 (Part B, "1980–present"):
                       finish §2.6 (SUSY neutralinos, Dodelson–Widrow sterile ν 1994, Shi–Fuller resonant
                       production, MACHO/EROS/OGLE microlensing era); then §2.7 through §2.14 in full per
                       TOC_AND_ALLOCATION (target ~8,000 words). Do NOT begin Part 3 — Inst-03 owns Parts
                       3–4 jointly per TOC.
```
