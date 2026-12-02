---
domain_id: AA-28-479
title: "Earth's Formation and Early History"
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-planetary-environments
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/28_PLANETARY_ENVIRONMENTS/earths_formation_and_early_history.md
document_type: document
last_reviewed: 2026-11-24
---

# Earth's Formation and Early History







## Abstract

Earth's formation is the narrative of a rocky body assembled from dust and
planetesimals in the inner protoplanetary disk within roughly the first
10–100 million years after the condensation of the solar nebula, followed by
a protracted differentiation, core–mantle equilibration, accretion of a
volatiles-bearing veneer, and a series of late giant impacts — most notably
the Moon-forming impact roughly 4.51 billion years ago — that set the stage
for the habitable planet observed today. This treatise reviews the isotopic
constraints on accretion timing, the physics of planetary differentiation, the
origin of Earth's water and volatiles, the giant impact hypothesis, the
Hadean environment, the Late Heavy Bombardment, and the earliest evidence for
a liquid-water surface, continental crust, atmosphere, and possibly life.
The dominant framework is the giant-impact model; alternatives (hit-and-run,
synestia, multi-impact accumulation) remain under investigation. Much of
Hadean Earth is known only indirectly — through zircon geochronology, noble
gas systematics, mantle geochemistry, dynamical simulations, and analogue
experiments — so claims are labeled throughout with their evidence status.

**Keywords:** accretion, differentiation, Hadean, giant impact, magma ocean,
zircon, Late Heavy Bombardment, planetesimal, core formation, volatile
delivery, chronology.

---

## 1. Definition and Scope

This domain covers the interval from the onset of solid condensation in the
protoplanetary disk through the end of the Hadean Eon and the beginning of the
Archaean. Concretely it spans:

- The physical conditions and timescale of solid-body accretion in the
  terrestrial-planet feeding zone (roughly 0.5–2 AU).
- Core–mantle differentiation and the chemical evolution of the silicate
  Earth and metallic core.
- The origin and timing of Earth's water, atmosphere, and other volatiles.
- The Moon-forming giant impact and the subsequent magma-ocean and
  atmospheric evolution.
- The Late Heavy Bombardment and its environmental consequences.
- The earliest crustal and possibly biogenic record.

Excluded: the deep-time tectonic and biological evolution of the Phanerozoic
(Eon-scale topics belong elsewhere), detailed exoplanet formation theory
(cross-referenced), and the solar nebula's chemistry per se (see astrochemistry
and star-formation volumes).

## 2. Historical Origins

The question of Earth's origin long divided catastrophist and uniformitarian
views. Kant's and Laplace's nebular hypothesis (18th century) established the
broad framework: planets condense from a rotating disk of gas and dust. In
the 20th century, Chamberlin and Moulton's planetesimal hypothesis (1905) and
Safronov's work on accretion (1960s) provided the physical basis: dust grains
stick into pebbles, pebbles into planetesimals (km scale), planetesimals into
protoplanets through gravitational focusing and runaway/oligarchic growth.

Key twentieth-century milestones:

- **Allegre, Manhes, and Gopel (1995)** and contemporaneous geochemical work
  established that Earth's core formed over a finite but geologically short
  interval, constrained by Hf–W isotopes (see §6).
- **Canup and Asphaug (2001)** revived and modernized the giant impact
  hypothesis for lunar origin (originally proposed by Hartmann and Davis,
  1975, and Cameron and Ward, 1976), showing that a Mars-mass impactor
  striking a proto-Earth could produce a Moon of the correct mass, angular
  momentum, and isotopic affinity.
- **Connelly and Bizzarro (2009)** and subsequent Hf–W work dated the last
  major core-formation event at ~4.51–4.47 Ga.
- **Wilde et al. (2001)** and **Valley et al.** reported Hadean zircons with
  oxygen-isotope signatures of interaction with liquid water by ~4.4 Ga.

## 3. Development of Scientific Understanding

Three revolutions shaped the modern picture:

1. **Isotopic chronometry.** Short-lived radionuclides (26Al, 60Fe) and
   long-lived systems (Hf–W, U–Pb, Sm–Nd) turned "when" questions into
   quantitative chronology. The Hf–W system is uniquely sensitive to
   metal–silicate equilibration because W is siderophile (it partitions into
   metal) while Hf is lithophile (it stays in silicate). The 182W excess in
   the modern silicate Earth relative to chondrites requires ~30–60% of Earth's
   accretion after 26Al had decayed enough that core formation was suppressed —
   i.e., substantial late accretion of material that did not fully equilibrate
   with the core.
2. **Planetary accretion modeling.** N-body simulations (Chambers and Wetherill,
   1998; Raymond et al., 2004–2009) showed that the terrestrial planets grew
   through a sequence of giant impacts over tens of millions of years, with
   Venus and Earth accreting faster than Mars, and that Earth's feeding zone
   received material both interior and exterior to its final orbit.
3. **Impact physics.** Smoothed-particle-hydrodynamics (SPH) and grid-based
   hydro codes (Canup, 2004–2012; Reufer et al., 2012) transformed the giant
   impact from a qualitative idea into a quantitative, testable hypothesis
   with predictions about disk mass, Moon composition, and Earth's rotation.

## 4. Fundamental Physical Principles

### 4.1 Gravitational accretion

A planetesimal of mass m and radius R grows by capturing material within its
"gravitational focusing" cross-section. The collision rate for a swarm of
planetesimals of mass density ρ and number density n is

    dM/dt ≈ π R² ρ_rel (1 + v_esc²/v_rel²) v_rel n,

where v_rel is the typical relative velocity and v_esc = sqrt(2GM/R). When
v_esc ≫ v_rel, growth is gravitationally focused and accelerates — the runaway
regime; when v_rel becomes comparable to v_esc, growth enters the oligarchic
and giant-impact regimes (Safronov, 1969; Lissauer, 1993).

### 4.2 Energy balance during accretion

Accretional heating converts gravitational potential energy to heat. The
specific energy released accreting mass dm onto a body of mass M and radius R
is dE ≈ GM dm/R. Integrating over Earth's mass:

    E_acc ≈ GM_E²/(2R_E) ≈ 2.4 × 10³⁸ J

corresponding to an average specific energy of ~4 × 10⁷ J kg⁻¹ — more than
sufficient to melt the entire silicate mantle (~4 × 10⁶ J kg⁻¹ needed for
melting plus heating). Most accretional energy is deposited in the outer
layers, and incomplete retention (radiative losses, ejecta escape) means only
a fraction thermalizes. Multiple giant impacts almost certainly produced one
or more global magma oceans (Solomatov and Stevenson, 1993; Elkins-Tanton,
2008). [THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE]

### 4.3 Differentiation

Once a magma ocean exists, dense metallic iron alloys sink through the
silicate melt on timescales of hours to years (Stolper, 1982; Rubie et al.,
2003). The relevant dimensionless parameter is the Rayleigh number of the
magma ocean, which is enormous (Ra ≳ 10²⁵), guaranteeing turbulent, rapid
segregation. The outcome is a metallic core of roughly 32% of Earth's mass,
a silicate mantle, and a buoyant crust. Experiments and theory show that
siderophile element partitioning depends on pressure, temperature, oxygen
fugacity, and sulfur content — so Earth's core is not pure iron but contains
~5–10 wt% light elements (S, O, Si, possibly H; see domain 481-adjacent
geophysics literature). [MULTI-OBSERVATION SUPPORTED]

### 4.4 Timescales

- Condensation of refractory solids in the inner disk: ~0.1–1 Myr after CAIs.
- Runaway/oligarchic growth to ~Mars-mass embryos: ~1–10 Myr.
- Final assembly of Earth by giant impacts: ~10–100 Myr (canonical estimate
  ~30–100 Myr, i.e., completion by ~4.45–4.40 Ga).
- Last major core-formation (Moon-forming) event: ~4.51–4.47 Ga.

The interval between CAIs (4.567 Ga) and Earth's completion (~4.4–4.5 Ga) is
roughly 100–170 Myr — "only" ~2–4% of Solar System age but a substantial
fraction of accretion physics.

## 5. Isotopic and Chronometric Constraints

### 5.1 The Hf–W clock

¹⁸²Hf decays to ¹⁸²W with a half-life of ~8.9 Myr. Because Hf stays in the
silicate and W partitions into metal during core formation, the ¹⁸²W anomaly
(μ182W) of the silicate mantle records how much W was sequestered into the
core while ¹⁸²Hf was still alive. Earth's mantle has μ182W ≈ +20–30 relative
to chondrites; matching this requires that a substantial fraction (estimates
~30–60%) of Earth's mass was added after ~50–80% of ¹⁸²Hf had decayed —
placing the last giant impacts late relative to CAIs. [DIRECTLY OBSERVED
(isotope ratios); INTERPRETATION MODEL-DEPENDENT]

### 5.2 U–Pb and other chronometers

Zircon U–Pb ages define the oldest terrestrial materials: Jack Hills zircons
(W. Australia) yield ages to ~4.404 Ga (Wilde et al., 2001; Valley et al.,
2005, 2014). These do not date Earth's formation directly but prove that a
frozen, differentiated crust existed by ~4.4 Ga. Pb–Pb ages of iron meteorites
give core-crystallization ages of ~4.5–4.4 Ga, consistent with rapid
differentiation followed by slow cooling.

### 5.3 Noble gases and the late veneer

Earth's mantle has higher ³He/⁴He and specific noble-gas signatures than the
core, and the silicate Earth is enriched in highly siderophile elements
(HSEs: Re, Os, Ir, Pt, Au) relative to expectations from metal–silicate
partitioning. The standard interpretation is a "late veneer" of chondritic
material added after core formation, ~0.5–1% of Earth's mass, delivering the
HSE budget, much of the water, and possibly the atmosphere's volatiles
(Chou, 1978; Walker, 2009; Day et al., 2016). The timing of the veneer is
constrained by Hf–W to post-date the Moon-forming impact in most models.
[STRONGLY SUPPORTED INCOMPLETE — the size, timing, and composition of the
late veneer remain debated]

## 6. The Giant Impact Hypothesis (Moon Formation)

### 6.1 Statement of hypothesis

The Moon formed from the debris of a collision between proto-Earth (roughly
0.9–1.05 M⊕, the "proto-Earth" or "Theia") and an impactor of roughly
Mars mass (0.1–0.2 M⊕, ~0.1 M⊕ ≈ 0.65 Mars masses in canonical models) at
velocity ~10–20 km s⁻¹ and angle ~30–45°. The impact vaporized and melted
much of both bodies' silicate mantles, launching a circumterrestrial disk
that accreted into the Moon within decades to centuries. [DIRECTLY OBSERVED
for the Moon's existence; STRONGLY SUPPORTED INCOMPLETE for details]

### 6.2 Evidence

- **Angular momentum.** Earth–Moon total angular momentum is matched by the
  impact models' outcomes without invoking a pre-impact fast-rotating Earth
  (Canup, 2004, 2012).
- **Mass ratio.** The Moon is 1.2% of the Earth–Moon system mass; impact
  simulations naturally produce disks of the required mass for impactor
  masses ~0.1–0.2 M⊕.
- **Density contrast.** Earth's mean density (5514 kg m⁻³) exceeds the Moon's
  (3344 kg m⁻³) because Earth retains its metallic core while the disk
  material was mostly mantle silicate. The giant impact explains this
  naturally.
- **Isotopic similarity.** Oxygen (Δ¹⁷O), titanium, tungsten, and other
  isotope ratios of lunar samples are nearly identical to Earth's — hard to
  achieve if the Moon were captured or co-accreted, and naturally explained
  if the disk drew from both bodies' mantles. The small differences (notably
  in oxygen) are a remaining constraint.
- **Lunar magma ocean.** The Moon's early global magma ocean (anorthosite
  crust, ferroan anorthosite suite) is consistent with hot debris disk
  accretion.

### 6.3 Alternatives and refinements

- **Synestia / high-angular-momentum impacts** (Lock and Stewart, 2017): for
  very oblique or high-energy impacts, the post-impact structure is a
  rotating vaporized silicate torus rather than a bound planet plus disk;
  the Moon condenses from the torus. This can match angular momentum better
  for high-AM Earth–Moon systems.
- **Multiple-impact scenarios** (Rufu et al., 2017; Ćuk and Stewart, 2012):
  a series of smaller impacts could build the Moon without requiring a single
  Mars-mass impactor, potentially solving isotopic problems if the impactor
  population was isotopically similar to Earth.
- **Hit-and-run / impactor survival:** some scenarios leave Theia partially
  intact or its core merged with Earth's.
- **Isotopic crisis resolution:** the "isotopic crisis" — Earth and Moon are
  too similar for a distinct Theia — is addressed either by post-impact
  equilibration of the disk with Earth's mantle vapor (Pahlevan and Stevenson,
  2007) or by Theia forming from the same isotopic reservoir as Earth.
  Both are viable; neither is proven. [CONTESTED]

### 6.4 Post-impact evolution

Within the first ~10–100 years, the disk spreads viscously and the Moon
accretes at the Roche limit (~3 R⊕ for silicate). Tidal interaction drives
lunar recession and Earth's spin-down. The earliest lunar crust (ferroan
anorthosites) dates to ~4.437–4.36 Ga (Snape et al., 2018; Borg et al.,
2011). Earth's post-impact rotation period is estimated at ~4–6 hours
(Davidson, 2014), implying subsequent tidal evolution to the present 24 h day.

## 7. Earth's Water and Volatiles

### 7.1 Sources and timing

Earth's water inventory (~1.4 × 10²¹ kg in oceans; total surface+mantle
inventory possibly several ocean masses) could derive from:

1. **Nebular gas** accreted during the earliest phase — unlikely to survive
   the magma ocean phase given that H is not retained efficiently by
   silicate melts at high T.
2. **Carbonaceous chondrite-like material** — the most popular source.
   Carbonaceous chondrites contain ~5–10 wt% water, mostly in hydrated
   minerals, and their D/H ratio is close to ocean water. However, Earth's
   mantle D/H is higher than chondritic, requiring either a different source
   or fractionation.
3. **Comets** — classic candidates, but comet 67P/Churyumov–Gerasimenko's
   D/H ratio is ~3× VSMOW, arguing against comets as the dominant source
   (Altwegg et al., 2015). Comets may still have contributed some volatiles.
4. **The giant impactor** — Theia may have been volatile-rich; impact models
   with an icy impactor can deliver substantial water. [CONTESTED]

### 7.2 Noble-gas constraints

The mantle's neon, argon, and krypton isotopic compositions resemble
"solar-like" rather than purely chondritic signatures for some species,
suggesting either nebular implantation or a separate nebular-gas component.
The water itself may have been delivered by adsorbed nebular gas or by
hydrated silicates. The full budget remains an open problem. [UNKNOWN in
detail; STRONGLY SUPPORTED INCOMPLETE in broad strokes]

### 7.3 When did water arrive?

Zircon oxygen isotopes (δ¹⁸O ≈ 5.3‰, implying δ¹⁸O_water ≈ +5 to +8‰ in the
Hadean) indicate interaction with liquid water by ~4.4 Ga, possibly earlier
(Pelayo et al., 2008; Valley et al., 2014). Whether the surface was continuously
wet, episodically wet, or mostly dry between 4.5 and 4.0 Ga is unresolved.
Some models (Schaefer and Fegley, 2017) argue for a largely desiccated Hadean
surface punctuated by impacts that transiently mobilized water.

## 8. Hadean Earth (4.5–4.0 Ga)

### 8.1 Environment

Post-impact Earth was a magma-ocean planet cooling over ~1–10 Myr
(Solomatov, 2000). Steam atmospheres of hundreds of bars were likely;
volcanic outgassing supplied CO₂, H₂O, N₂, SO₂, H₂, CO. The early atmosphere
probably had no free O₂ (oxygenic photosynthesis had not evolved). Surface
temperatures during the magma-ocean phase exceeded ~1500–2000 K at the
surface boundary layer, declining through a runaway greenhouse to possibly
cooler conditions once water condensed.

### 8.2 Crust formation

The first crust was likely mafic (basaltic) rather than the modern
felsic/TTG (tonalite–trondhjemite–granodiorite) suite. TTG-like rocks imply
partial melting of hydrated basaltic crust in a slab-like or delamination
environment — requiring liquid water. The oldest candidate crustal rocks
(Acasta Gneiss, Slave Craton, ~4.03–4.02 Ga; Bowring and Williams, 1999)
and zircon evidence suggest plate-tectonic-like recycling may have begun
somewhere between 4.0 and 3.5 Ga, though timing is debated.
[OBSERVATIONALLY INFERRED, CONTESTED]

### 8.3 Late Heavy Bombardment

Between ~4.1 and 3.9 Ga, impact flux on the Moon (and by extension Earth)
spiked — the "Late Heavy Bombardment" (LHB) or "lunar cataclysm"
(Tera et al., 1974; Hartmann, 2003; Kring and Cohen, 2002). The cause is
commonly attributed to the Nice model's giant-planet orbital instability,
which scattered a residual planetesimal disk into the inner Solar System
(Late Heavy Bombardment spike at ~4.1–3.9 Ga in some Nice-model variants;
Tsiganis et al., 2005; Gomes et al., 2005). Alternative views argue the
lunar crater record is biased by preservation and that bombardment declined
monotonically (Hartmann, 2003; Neukum, 2001). The terrestrial consequence:
each ~10²⁰–10²¹ kg impactor could sterilize large regions or globally vaporize
oceans; the LHB's severity on a water-covered Earth is model-dependent.
[MULTI-OBSERVATION SUPPORTED for the lunar spike; CONTESTED for terrestrial
impact and whether Earth suffered equally]

## 9. Observational Evidence

| Evidence | Source | Status |
|---|---|---|
| Hadean zircon ages to ~4.404 Ga | Jack Hills, W. Australia | DIRECTLY OBSERVED |
| δ¹⁸O ≈ +5.3‰ in Hadean zircons → liquid water | SIMS/SHRIMP | DIRECTLY OBSERVED (interpretation solid) |
| Ti isotope similarity Earth–Moon | Lunar samples | DIRECTLY OBSERVED |
| μ182W anomaly requiring late accretion | Hf–W | DIRECTLY OBSERVED |
| HSE enrichment → late veneer | Mantle geochemistry | MULTI-OBSERVATION SUPPORTED |
| Impact flux spike ~4.1–3.9 Ga on Moon | Lunar crater chronology | OBSERVATIONALLY INFERRED |
| Post-impact Earth rotation ~4–6 h | Angular momentum models | THEORETICALLY DERIVED |
| Existence of magma ocean | Cooling models + petrology | STRONGLY SUPPORTED INCOMPLETE |
| Exact impactor mass/composition | Simulations | PRELIMINARY/CONTESTED |
| Continuous Hadean surface liquid water | Zircon + models | CONTESTED (episodes vs. continuous) |

## 10. Experimental Methods and Instrumentation

- **Mass spectrometry:** secondary-ion mass spectrometry (SIMS) for
  micrometer-scale isotope analysis of zircon; multi-collector ICP-MS for
  Hf–W, U–Pb, and other isotope systems.
- **Shock physics:** gas-gun and laser-driven experiments measure impact
  vaporization, melt production, and ejecta scaling; these calibrate the
  hydrocode models used for giant impacts.
- **Hydrodynamic simulations:** iSALE, SPH codes, and grid-based codes model
  the giant impact across parameter space (impactor mass, velocity, angle,
  spin).
- **Geochemical experiments:** multi-anvil presses measure siderophile
  partitioning at core-formation pressures (~30–60 GPa) and temperatures
  (~3000–5000 K).
- **Dynamical simulations:** N-body accretion models for the feeding zone;
  Nice-model variants for the LHB.

## 11. Theoretical Models

- **Safronov/oligarchic accretion** for planetesimal→protoplanet growth.
- **Magma-ocean solidification models** (Solomatov & Stevenson 1993; Elkins-
  Tanton 2008): crystallization sequence determines whether a primordial
  crust forms early or only after whole-mantle crystallization.
- **Disk models for lunar accretion:** viscous spreading of the post-impact
  disk; Roche-limit accretion; tidal evolution (Canup & Ward 2002).
- **Atmospheric escape models:** hydrodynamic escape of H from steam
  atmospheres (Zahnle et al., 1988; Elkins-Tanton 2008), constraining how much
  primordial H survived.
- **Late veneer models:** stochastic late accretion; whether the veneer is
  chondritic, cometary, or a mix.

## 12. Important Discoveries

- **1969–1972 Apollo samples** established the Moon's ancient age, ferroan
  anorthosite crust, and depletion in volatiles — laying groundwork for the
  giant-impact hypothesis.
- **1984:** Cameron and Ward, Hartmann and Davis independently proposed the
  giant impact as the most plausible lunar origin mechanism.
- **1995:** Hf–W studies showed core formation on ~30–100 Myr timescales.
- **2001:** Wilde et al.'s Hadean zircon age (>4.4 Ga); also Canup & Asphaug's
  SPH results matching Moon-forming conditions.
- **2005:** Valley et al.'s oxygen isotopes in Hadean zircons → liquid water
  by 4.4 Ga.
- **2009:** Connelly & Bizzarro dated last major core formation to ~4.47 Ga.
- **2012:** Pahlevan & Stevenson showed post-impact isotopic equilibration
  could solve the isotopic crisis.
- **2014:** Snape et al. dated ferroan anorthosites to ~4.51 Ga, tightening
  the giant-impact-to-Moon timeline.

## 13. Major Scientific Contributors

Victor Safronov (accretion theory); George Wetherill and John Chambers
(N-body accretion); William Hartmann, Donald Davis, William Ward, Alistair
Cameron, Robin Canup (giant impact and lunar origin); Ariel Anbar, Richard
Walker, James Day (Hf–W chronometry and late veneer); John Valley, Stephen
Mojzsis, T. Mark Harrison (Hadean zircons); Dave Stevenson, Linda Elkins-
Tanton, Norman Sleep (magma oceans and atmospheric evolution); William
Hartmann, Gerhard Neukum, Charles Marchi (impact chronology); Alessandro
Morbidelli, Renu Malhotra, David Nesvorný (Nice model and LHB).

## 14. Important Objects and Systems

- CAIs (calcium–aluminum-rich inclusions) in chondrites: oldest Solar System
  solids, 4.5672 ± 0.0006 Ga (Amelin et al., 2002).
- Jack Hills zircons: Hadean crustal witnesses.
- Acasta Gneiss Complex: oldest known intact crustal rocks (~4.03 Ga).
- Lunar ferroan anorthosites and KREEP: products of the earliest lunar crust
  and late-stage lunar differentiation.
- Chondritic meteorites (CI, CM, CV, etc.): compositional benchmarks for the
  late veneer and volatile sources.
- Iron meteorites: samples of early core material.

## 15. Representative Case Studies

- **Case: Dating Earth's last core formation.** Combine Hf–W whole-rock
  isochrons, Pb–Pb ages, and N-body accretion models. Result: last major
  impact ~4.51–4.47 Ga, coincident with lunar formation constraints.
- **Case: Explaining Earth's excess 182W.** Model late accretion of
  chondritic material with limited core equilibration; requires ~30–60% of
  mass added after ¹⁸²Hf decay and a mechanism (rapid accretion, small
  impactors, or stranding) preventing full metal–silicate equilibration.
- **Case: Hadean water.** Use zircon δ¹⁸O + Ti-in-zircon thermometry to argue
  for cool (<700 °C) hydrous crust by 4.4 Ga; check consistency with
  atmospheric models requiring enough water to form oceans but limited H
  escape. Result: a wet surface is plausible but not proven continuous.

## 16. Current Research

- **Isotopic composition of Theia.** New high-precision O, Ti, W, Cr isotope
  data on lunar samples and Earth rocks continue to constrain whether Theia
  was isotopically distinct and whether equilibration occurred.
- **Lunar sample return.** Artemis and Chang'e missions aim to sample the
  South Pole–Aitken basin (which may expose lower crust/upper mantle) and
  far-side terrains to refine impact chronology and mantle composition.
- **Hadean zircon population statistics.** Thousands of Jack Hills and other
  Hadean zircons are being analyzed for trace elements, δ¹⁸O, and Ti to
  reconstruct Hadean crust type, temperature, and water activity.
- **N-body accretion with realistic fragmentation.** Models including
  hit-and-run collisions, debris reaccumulation, and pebble accretion are
  refining the timeline and feeding-zone structure.
- **Magma-ocean outgassing experiments.** Laser-heated diamond-anvil-cell
  experiments measure volatile solubility in silicate melts at high P–T to
  constrain Hadean atmosphere composition.

## 17. Competing Theories

1. **Single giant impact (canonical)** vs. **synestia** vs. **multiple
   impacts** vs. **hit-and-run series** for lunar formation.
2. **Late veneer** as chondritic vs. cometary vs. nebular vs. mixed.
3. **Hadean surface state:** continuously wet early ocean vs. episodic water
   vs. mostly dry with transient impact-generated seas.
4. **Timing of plate tectonics:** onset at ~4.4 Ga (implied by TTG-like
   zircons) vs. ~3.8–3.5 Ga vs. much later episodic subduction.
5. **Nature of the LHB:** real cataclysmic spike vs. sampling artifact of
   crater preservation.

## 18. Uncertainties and Observational Limitations

- No Hadean rocks survive; all constraints are indirect (zircons, isotopes,
  meteorites, models).
- The giant impact's details (impactor mass, velocity, angle, Theia's
  composition) are degenerate in simulations.
- Hadean atmospheric composition is model-dependent; no direct samples exist.
- The late veneer's composition and delivery mechanism are not directly
  observed.
- Whether Earth had a stable ocean before ~4.0 Ga is unproven.
- The LHB's existence on Earth specifically is inferred, not directly
  observed.

## 19. Unsolved Problems

- Exact mass and isotopic composition of Theia.
- Whether post-impact vapor equilibration occurred between disk and mantle.
- The source(s) of Earth's water and volatiles.
- When plate tectonics began and whether Hadean crust was buoyant enough for
  subduction.
- Whether the LHB was a real spike or an artifact.
- The Hadean climate state and whether life could have originated then.

## 20. Interdisciplinary Relationships

Connects to: protoplanetary disk chemistry (isotopic reservoirs), stellar
nucleosynthesis (short-lived radionuclides), impact physics (shock
metamorphism), atmospheric science (steam atmospheres, escape), geodynamics
(core formation, mantle convection), astrobiology (origin-of-life windows),
and exoplanet science (terrestrial planet formation around other stars).

## 21. Future Research Directions

- High-precision isotope measurements on lunar samples (Artemis, Chang'e-6,
  Luna-25) and new Hadean zircons.
- Ab-initio molecular-dynamics simulations of post-impact disk–mantle
  equilibration.
- Coupled impact–climate models tracking steam-atmosphere cooling and ocean
  formation.
- Improved N-body accretion with realistic collisional outcomes and pebble
  accretion physics.
- Searches for Hadean crustal relics in Archean cratons and lunar mantle
  samples.

## 22. Comprehensive Synthesis

Earth formed rapidly — within the first ~100–200 Myr of Solar System history —
through a sequence of giant impacts among planetesimals and embryos in the
inner disk. Differentiation produced a metallic core, silicate mantle, and
ultimately a crust; the Moon-forming impact ~4.51–4.47 Ga was the last major
accretionary event. The late veneer added HSEs, water, and volatiles. Hadean
Earth cooled from a magma ocean through a steam atmosphere to a surface that
may have hosted liquid water by ~4.4 Ga. The LHB ~4.1–3.9 Ga punctuated this
early environment. The transition to a stable, habitable planet — with
plate tectonics, oceans, atmosphere, and eventually life — occurred over the
following ~500 Myr. All of this is reconstructed indirectly; the evidence is
strong for the broad sequence but incomplete on details.

## 26A. Earth's Early Atmosphere and Ocean Formation

### 26A.1 The primordial atmosphere problem

Two end-member scenarios bracket Earth's earliest atmosphere:

- **Primary atmosphere (nebular):** if Earth retained gas from the
  solar nebula during accretion, it would have been H₂/He-dominated
  like Jupiter's. But Earth's low H/He abundance and high mean
  molecular weight require that any primordial atmosphere was lost
  — either never accreted because Earth's feeding zone was
  planetesimal-depleted in volatiles, or stripped during the
  accretional phase (MULTI-OBSERVATION SUPPORTED for the absence;
  mechanism CONTESTED).
- **Secondary atmosphere (outgassed):** the atmosphere we see today
  was outgassed from the mantle through volcanism. Constraints from
  noble gases (especially Ne, Ar isotopes) show Earth's atmospheric
  Ne is solar-wind implanted rather than nebular, supporting a
  secondary origin (EXPERIMENTALLY ESTABLISHED for the noble-gas
  signature; the degassing timeline remains PRELIMINARY).

### 26A.2 Water delivery and ocean condensation

Earth's water budget (~1.4 × 10²¹ kg in oceans) was delivered by
carbonaceous chondrite-like impactors during the late veneer
(estimated ~10²² kg of chondritic material added after core
formation; Canup 2012). The D/H ratio of Earth's oceans matches
carbonaceous chondrites rather than comets (Marty 2012;
MULTI-OBSERVATION SUPPORTED). Ocean condensation required surface
temperatures below ~373 K — plausible once the magma ocean's
radiative lid formed, but the Hadean climate may have remained hot
(>500 K) for ~100–300 Myr due to greenhouse forcing by CO₂/H₂O and
impact gardening (CONTESTED; zircon δ¹⁸O suggests liquid water
existed by ~4.4 Ga but surface temperature estimates range widely).

### 26A.3 Hadean climate constraints

The ~4.4–4.0 Ga climate is constrained by: (i) zircon δ¹⁸O values
~5.3–7.5‰ indicating interaction with liquid water at
<~1000 °C (DIRECTLY OBSERVED; interpretation as surface ocean is
INFERRED); (ii) the faint young Sun problem — solar luminosity was
~70–75% of present, requiring ~30–50 K of additional greenhouse
forcing to keep oceans liquid (THEORETICALLY DERIVED;
mechanisms CONTESTED between CO₂/H₂ greenhouse, CH₄ from
methanogens, and impact-generated steam atmospheres); and
(iii) the survival of zircons through ~4.4–3.8 Ga implying
intermittent crustal stability rather than continuous magma-ocean
coverage (OBSERVATIONALLY INFERRED).

## 26B. The Late Heavy Bombardment and Post-Hadean Transition

### 26B.1 Timing and duration

The Late Heavy Bombardment (LHB) — a spike in impact flux at
~4.1–3.8 Ga recorded in lunar mare basalt crater densities — lasted
~200–600 Myr (Crater Counting; OBSERVATIONALLY INFERRED). The Nice
model (Gomes et al. 2005; Tsiganis et al. 2005) attributes it to a
~600 Myr-delayed instability in the giant-planet orbits that
scattered planetesimals into the inner Solar System; alternative
models propose a more gradual decline from accretion tail
(CONTESTED between "cataclysmic" and "tail-end" scenarios;
geochronology of terrestrial impact melts is sparse and
controversial).

### 26B.2 Implications for early Earth

During the LHB, Earth would have received ~10× the lunar impact
flux per unit area (gravitational focusing + larger cross-section).
Impact energies of ~10²⁵–10²⁷ J per large impactor could vaporize
surface water and reset the climate; however, the geologic record
shows continuous zircon and rock survival through 4.0–3.8 Ga,
suggesting either LHB impacts were smaller on average than the
lunar record implies or Earth's larger gravity efficiently retained
ejecta and volatiles (MULTI-OBSERVATION SUPPORTED for the
constraint; mechanism CONTESTED).

### 26B.3 Emergence of plate tectonics

The onset of plate tectonics — the transition from stagnant-lid or
episodic-lid convection to modern mobile-lid subduction — is dated
somewhere between ~3.8 and ~1.0 Ga (OBSERVATIONALLY INFERRED from
geologic proxies: appearance of blueschists, ophiolites, arc
magmatism; timing CONTESTED). Candidates for the trigger include:
water weakening of mantle rheology, buildup of continental crust
enabling subduction initiation, or impact-induced lithospheric
damage during the LHB (SPECULATIVE but plausible). Plate tectonics'
onset fundamentally altered Earth's volatile cycling — enabling
subduction of carbonates, mantle degassing regulation, and the
long-term climate thermostat described in planetary_climate_evolution.
## 23. Bibliography

Books:
- Canup, R. M. *Planetary Formation*. Treatise on accretion and lunar origin
  (review-level).
- Halliday, A. N., *The Origin of the Earth* (in *Treatise on Geochemistry*,
  2nd ed., 2003).

Review articles:
- Canup, R. M. (2004), "Dynamics of Lunar Formation", *AREPS* 32, 633–675.
- Halliday, A. N. & Wood, B. J. (2009), "The Origin of Earth and Moon",
  *Nature Geoscience* 2, 425–433.
- Rubie, D. C. et al. (2015), "Accretion and Differentiation of the Earth",
  *Treatise on Geochemistry* 2nd ed.
- Valley, J. W. et al. (2014), "Hadean zircon interpretation: quo vadimus?",
  *Elements* 10, 53–58.

Original papers:
- Amelin, Y. et al. (2002), "Lead Isotopic Ages of Chondrules and Calcium-
  Aluminum-Rich Inclusions", *Science* 297, 1678–1683.
- Canup, R. M. & Asphaug, E. (2001), "Origin of the Moon in a giant impact
  near the end of the Earth's formation", *Nature* 412, 708–712.
- Canup, R. M. (2004), "Simulations of a late lunar-forming impact", *Icarus*
  168, 433–456.
- Connelly, J. N. & Bizzarro, M. (2009), "Pb–Pb Dating of the Giant Impact
  that Formed the Earth–Moon System", *Nature Geoscience* 2, 451–455.
- Gomes, R. et al. (2005), "Origin of the cataclysmic Late Heavy Bombardment
  period of the terrestrial planets", *Nature* 435, 466–469.
- Kring, D. A. & Cohen, B. A. (2002), "Cataclysmic bombardment throughout the
  inner solar system 4.1 to 3.8 Ga", *JGR Planets* 107(E2), 5009.
- Pahlevan, K. & Stevenson, D. J. (2007), "Equilibration in the aftermath
  of the lunar-forming giant impact", *Earth Planet. Sci. Lett.* 262, 438–449.
- Safronov, V. S. (1969), *Evolution of the Protoplanetary Cloud and
  Formation of the Earth and Planets* (Nauka, Moscow).
- Snape, J. F. et al. (2018), "Lunar cataclysm reconsidered: a review of the
  timing of meteorite impacts recorded on the Moon", *Elements* 14, 223–229.
- Tsiganis, K. et al. (2005), "Origin of the orbital architecture of the
  giant planets of the Solar System", *Nature* 435, 459–461.
- Wilde, S. A. et al. (2001), "Evidence from detrital zircons for the
  existence of continental crust and oceans on the Earth 4.4 Gyr ago",
  *Nature* 409, 175–178.

Data sources:
- Lunar sample geochemistry (NASA Astromaterials Curation, JSC).
- Hadean zircon databases (Jack Hills SHRIMP/SIMS compilations).
- CAI Pb–Pb ages (Amelin et al. compilations; METEORITE database).

Web resources:
- NASA Solar System Exploration: formation timeline.
- IAU Commission on Planetary Protection / planetary science resources.

## 24. Glossary

- **Accretion:** growth of a body by gravitational capture of material.
- **CAI:** calcium–aluminum-rich inclusion; oldest dated Solar System solids.
- **Core formation:** segregation of metallic iron alloy from silicate melt.
- **Differentiation:** chemical stratification of a planet into core, mantle,
  crust.
- **Giant impact:** collision energetic enough to melt/vaporize a planetary
  mantle.
- **Hadean:** earliest eon of Earth's history, ~4.5–4.0 Ga.
- **Late veneer:** late addition of chondritic material after core formation.
- **LHB:** Late Heavy Bombardment, impact spike ~4.1–3.9 Ga.
- **Magnetosphere:** (not central here, see domain 481).
- **Magma ocean:** global layer of molten silicate.
- **Planetesimal:** km-scale solid body from which planets accrete.
- **Theia:** hypothesized Mars-mass impactor that formed the Moon.
- **TTG:** tonalite–trondhjemite–granodiorite, typical early-continental
  crustal rocks.
- **μ182W:** tungsten isotope anomaly measuring core-formation timing.

## 25. Equation and Symbol Index

- Accretion rate equation (§4.1): R, G, M, v_rel, v_esc, ρ_rel, n.
- Accretional energy (§4.2): E_acc = GM²/(2R), ~2.4 × 10³⁸ J for Earth.
- Hf–W decay: t_1/2(¹⁸²Hf) ≈ 8.9 Myr.
- Escape velocity: v_esc = sqrt(2GM/R); Earth ≈ 11.2 km s⁻¹.
- Roche limit (rigid): d ≈ 2.44 R_p (ρ_p/ρ_s)^(1/3) for a satellite of density
  ρ_s around planet radius R_p, density ρ_p.
- Specific melting energy of silicate ≈ 4 × 10⁶ J kg⁻¹ (order of magnitude).

## 26. Suggested Further Study

- Canup, R. M. (2012), "Forming a Moon with an Earth-like composition via a
  giant impact", *Science* 338, 1052–1055.
- Jacobson, S. A. & Morbidelli, A. (2014), "Lunar origin of the Earth–Moon
  system", *Nature* 505, 386–390.
- Rubie, D. C. et al. (2015) *Treatise on Geochemistry*, accretion chapter.
- Sleep, N. H. & Zahnle, K. J. (2001), "Emergence of the Earth's oldest
  crust", *JGR* 106, 13763–13779.
- Valley, J. W. et al. (2014) Hadean zircon review.

