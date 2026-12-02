---
domain_id: AA-09-134
title: Sunspots
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: solar-physics-agent
keywords: [sunspots, solar cycle, magnetic fields, Zeeman effect, umbra, penumbra, solar activity]
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/09_SOLAR_PHYSICS/sunspots.md
document_type: document
last_reviewed: 2026-11-24
---

# Sunspots

## Abstract

Sunspots are dark, cool regions on the solar photosphere where intense
magnetic fields (~3000 G) suppress convection, lowering the local
temperature to ~4000 K and making the spot appear dark against the
5800 K surroundings. They are the most visible manifestation of solar
magnetic activity and the primary tracer of the ~11-year solar cycle.
Composed of a central umbra and surrounding penumbra, sunspots form in
active regions where magnetic flux tubes emerge from the interior
dynamo. This treatise covers sunspot structure, physics, formation,
evolution, the solar cycle, and their role as diagnostics of the solar
dynamo and space weather.

## 1. Definition and scope

This domain covers sunspots: dark, cool magnetic concentrations on the
photosphere, including their structure (umbra, penumbra), physics
(convection suppression, magnetic fields), formation and evolution,
the solar cycle, and their relationship to other solar activity
(flares, CMEs, faculae). It does not cover the broader magnetic field
system (`solar_magnetic_fields.md`) or the dynamo mechanism
(`solar_activity_cycles.md`), but treats sunspots as its primary
observational manifestation.

## 2. Historical origins

- **Ancient observations**: Chinese records of sunspots date to at
  least the 1st century BCE (e.g., "dark spots on the Sun" in *Book of
  Han*). European observations were rare until the telescope era.
- **Galileo (1610)**: first telescopic observations of sunspots; showed
  they are on the Sun (not planets passing in front), and used their
  motion to demonstrate solar rotation.
- **Scheiner and Fabricius (1611–1612)**: independent confirmation of
  sunspots; debate over whether they were on the Sun or in front of
  it.
- **Hale (1908)**: Zeeman effect in sunspot spectra — discovered the
  intense magnetic fields (~3000 G).
- **Hale (1919)**: discovered the 22-year magnetic cycle (Hale cycle);
  sunspot pairs have opposite polarities in each hemisphere that
  reverse every ~11 years.
- **Babcock (1961)**: developed the solar dynamo model explaining the
  cycle.
- **SOHO/MDI, SDO/HMI (1995–present)**: continuous high-resolution
  sunspot monitoring; space-based magnetograms.

## 3. Development of understanding

Sunspots were initially seen as anomalies or planets in transit.
Galileo's observations established them as solar features. The
realization that they are magnetic came with Hale's Zeeman
measurements. The discovery of the solar cycle (Wolf, 1849) and its
magnetic nature (Hale, 1919) connected sunspots to the dynamo. Modern
observations (space-based magnetograms, helioseismology) reveal
sunspots as the surface signature of deep-seated magnetic flux tubes.

## 4. Fundamental physical principles

1. **Magnetic pressure.** Sunspots have B ~ 3000 G = 0.3 T; magnetic
   pressure B²/2μ₀ ~ 3.6×10⁴ Pa (~0.36 bar) — comparable to photospheric
   gas pressure, suppressing convection.
2. **Convection suppression.** The strong magnetic field inhibits
   convective heat transport; the spot is cooler (T ~ 4000 K vs.
   5800 K) and darker.
3. **Flux tubes.** Sunspots are the visible tops of magnetic flux
   tubes that rise from the tachocline through the convection zone.
   The tube is buoyant due to its magnetic field and lower density.
4. **Wilson effect.** Sunspots appear depressed because we see deeper
   (cooler) layers where the magnetic field is stronger; the depression
   is ~1000–2000 km.
5. **Zeeman effect.** Spectral lines split in the magnetic field;
   splitting measures field strength and direction.
6. **Evershed flow.** Horizontal outflow of plasma in the penumbra
   (~1–2 km s⁻¹); upward flow in umbra.

## 5. Mathematical foundations

### 5.1 Magnetic pressure

$$p_{\rm mag} = \frac{B^2}{2\mu_0}$$
For B = 3000 G = 0.3 T: p_mag = 0.09/(2×1.257×10⁻⁶) ≈ 3.6×10⁴ Pa.
Photospheric gas pressure p_gas ~ 10⁴–10⁵ Pa — comparable, so magnetic
pressure can significantly modify the local structure.

### 5.2 Plasma beta

$$\beta = \frac{p_{\rm gas}}{p_{\rm mag}} = \frac{2\mu_0 p}{B^2}$$
In sunspot umbrae, β ~ 0.1–1; in penumbrae, β ~ 1–10; in quiet Sun,
β ~ 10–100. Sunspots are the most magnetically dominated photospheric
features.

### 5.3 Zeeman splitting

$$\Delta\lambda = \frac{e\lambda^2 B}{4\pi m_e c^2} g_{\rm eff}$$
For Fe I 5250 Å, g_eff ≈ 3, B = 3000 G = 0.3 T:
Δλ ≈ 47 mÅ — easily measured.

### 5.4 Sunspot number and cycle

The Wolf sunspot number:
$$R = k(10g + s)$$
where g is the number of spot groups, s is the number of individual
spots, and k is a correction factor (~1 for modern observations).
The sunspot number varies from ~0 (solar minimum) to ~200 (maximum)
over the ~11-year cycle.

### 5.5 Sunspot area and latitude

Sunspots appear in two latitude bands (~5°–30° N and S) that drift
toward the equator over the cycle (Spörer's law). Spot areas range
from ~10⁻⁶ to ~10⁻³ of the solar hemisphere.

### 5.6 Flux tube rise time

The rise time of a flux tube from the tachocline to the surface:
$$\tau_{\rm rise} \sim \frac{R_\odot - r_{\rm tach}}{v_{\rm rise}}$$
where v_rise ~ 1–2 km s⁻¹; τ_rise ~ 1–3 months — consistent with
observed emergence times.

## 6. Physical mechanisms

### 6.1 Structure

- **Umbra**: central dark core; T ~ 4000–4500 K; B ~ 2500–3500 G;
  convection suppressed; vertical field.
- **Penumbra**: surrounding filamentary structure; T ~ 5000–5500 K;
  B ~ 1000–2000 G; inclined field; partial convection; Evershed flow.
- **Light bridge**: bright structure crossing umbra; may indicate
  convective intrusion.
- **Pores**: small spots without penumbra; B ~ 1000–2000 G.

### 6.2 Formation

- Magnetic flux tubes generated by the dynamo at the tachocline.
- Buoyant rise through the convection zone (~1–3 months).
- Emergence through the photosphere; formation of sunspot pairs
  (bipoles) with leading and following spots of opposite polarity.
- The leading spot (in direction of rotation) is typically larger
  and closer to the equator.

### 6.3 Evolution

- Sunspots grow over days–weeks, then decay over weeks–months.
- Decay involves fragmentation, flux dispersal, and cancellation
  with opposite polarity.
- Large spots may produce flares and CMEs.
- Spot groups follow Spörer's law (latitudinal drift) and Hale's
  polarity law (magnetic polarity reversal).

### 6.4 Solar cycle

- ~11-year cycle in sunspot number, area, and activity.
- 22-year magnetic cycle (Hale cycle): polarity reverses every
  ~11 years.
- Cycle amplitude varies (e.g., Maunder minimum 1645–1715; modern
  cycles ~100–200 sunspot number).
- Cycle prediction: precursor methods (polar field, geomagnetic
  indices) with moderate success.

## 7. Classification systems

- By size: pores (<10⁻⁵ hemisphere), small spots, large spots,
  sunspot groups.
- By structure: simple (single spot), complex (multiple spots),
  delta spots (complex magnetic topology).
- By activity: quiet Sun, network, plage, active regions, sunspot
  groups.
- By cycle phase: rising, maximum, declining, minimum.
- By magnetic complexity: simple bipolar, complex multipolar,
  delta configuration.

## 8. Observational evidence

- **White-light imaging**: sunspots directly visible as dark regions.
  DIRECTLY OBSERVED.
- **Magnetograms**: HMI/MDI measure magnetic field; sunspots show
  strong fields. DIRECTLY OBSERVED.
- **Spectroscopy**: Zeeman splitting measures field strength.
  DIRECTLY OBSERVED.
- **Sunspot number**: historical and modern records; 400-year
  database. DIRECTLY OBSERVED.
- **Helioseismology**: sunspots perturb acoustic waves; local
  helioseismology probes subsurface structure. DIRECTLY OBSERVED.
- **Solar cycle**: periodic variation in spot number and activity.
  DIRECTLY OBSERVED.

## 9. Experimental methods

- **White-light imaging**: full-disk and high-resolution imaging.
- **Spectropolarimetry**: Zeeman and Hanle effects for magnetic fields.
- **Helioseismology**: Doppler velocity measurements of acoustic waves.
- **Magnetography**: full-disk magnetic field mapping.
- **3D MHD simulations**: flux tube emergence, sunspot formation.
- **Statistical analysis**: sunspot number, area, latitude
  distributions.

## 10. Instrumentation and measurement

- **SDO/HMI**: full-disk magnetic field and Doppler velocity;
  1 arcsec resolution.
- **SOHO/MDI**: predecessor to HMI.
- **Hinode/SOT**: high-resolution photospheric imaging and
  spectropolarimetry.
- **DKIST**: 4-m solar telescope for high-resolution sunspot
  observations.
- **Ground-based**: GONG, BBSO, Kislovodsk; sunspot patrol networks.
- **Historical**: sunspot drawings and records since Galileo.

## 11. Theoretical models

- **Flux tube emergence**: magnetic flux tubes rise from tachocline;
  simulations reproduce emergence patterns.
- **Sunspot formation**: flux tube emergence creates sunspot pairs;
  simulations show formation of umbra and penumbra.
- **Dynamo models**: Babcock-Leighton dynamo generates the cycle;
  flux transport dynamo models.
- **Sunspot decay**: turbulent erosion, flux dispersal, cancellation.
- **Cycle prediction**: precursor methods, dynamo models.

## 12. Important discoveries

- **Sunspots on the Sun**: Galileo's 1610 observations; not planets
  or atmospheric phenomena.
- **Solar rotation**: sunspot motion revealed solar rotation period
  (~25 days at equator, ~35 days at poles).
- **Zeeman effect in sunspots**: Hale's 1908 discovery of strong
  magnetic fields.
- **Hale cycle**: 22-year magnetic cycle; polarity reverses every
  ~11 years.
- **Spörer's law**: latitudinal drift of sunspots toward equator.
- **Joy's law**: tilt of sunspot pairs proportional to latitude.
- **Sunspot cycle**: 11-year periodicity; discovered by Wolf (1849).
- **Sunspots and flares/CMEs**: large complex spots produce the most
  energetic events.

## 13. Major scientific contributors

Galileo (first telescopic observations), Scheiner & Fabricius
(confirmation), Wolf (sunspot number), Carrington (first flare
observation, 1859), Hale (Zeeman effect, Hale cycle), Babcock
(dynamo model), Stenflo (small-scale fields), Solanki (sunspot
review), Rempel & Schlichenmaier (sunspot simulations), Cheung
(flux emergence simulations).

## 14. Important objects and systems

- Sunspots: magnetic concentrations on photosphere.
- Active regions: magnetic flux emergence sites.
- Solar cycle: periodic variation in magnetic activity.
- Sunspot groups: clusters of spots; flare/CME sources.
- Delta spots: complex magnetic topology; most flare-productive.

## 15. Representative case studies

- **The Maunder minimum (1645–1715)**: prolonged period of few
  sunspots; coincided with Little Ice Age; demonstrates solar
  variability.
- **Carrington event (1859)**: largest recorded solar flare; caused
  telegraph disruptions; benchmark for space weather.
- **Hale cycle**: 22-year magnetic cycle; polarity reverses every
  ~11 years.
- **Large sunspot groups**: e.g., NOAA 11158 (2011) produced X-class
  flares; NOAA 12192 (2014) largest sunspot in 24 years.
- **Sunspot simulations**: 3D MHD simulations reproduce umbra,
  penumbra, and light bridges.

## 16. Current research

- Sunspot formation and stability: how do flux tubes emerge and form
  stable spots?
- Small-scale magnetic fields below resolution limits.
- Sunspot decay and flux dispersal.
- Connection between sunspots and flares/CMEs.
- Solar cycle prediction improvements.
- Helioseismic probing of sunspot subsurface structure.

## 17. Competing theories / unresolved tensions

- **Sunspot formation**: flux tube emergence vs. local dynamo vs.
  turbulent concentration — mechanisms debated.
- **Penumbra formation**: how does the penumbra form and maintain
  itself?
- **Sunspot decay**: turbulent erosion vs. flux cancellation vs.
  emergence of new flux.
- **Cycle prediction**: precursor methods vs. dynamo models — which
  is more reliable?

## 18. Uncertainties and observational limitations

- Sunspots are resolved; but small-scale fields below resolution
  limits.
- Magnetic field measurements depend on spectral line formation;
  systematic uncertainties.
- Subsurface structure inferred from helioseismology; limited
  resolution.
- The dynamo mechanism is not fully understood.
- Cycle prediction has limited skill; nonlinear dynamo behavior
  may limit predictability.

## 19. Unsolved problems

1. How do magnetic flux tubes emerge and form stable sunspots?
2. What determines sunspot size, structure, and lifetime?
3. How does the solar cycle amplitude and period vary?
4. Can we predict solar cycle amplitude and timing accurately?
5. What is the relationship between sunspots and flares/CMEs?

## 20. Interdisciplinary relationships

- Stellar astrophysics: starspots on other stars.
- Plasma physics: magnetic flux tubes, MHD.
- Fluid dynamics: convection, turbulence.
- Dynamo theory: magnetic field generation.
- Heliophysics: solar activity and space weather.
- Climate science: solar influence on climate (via irradiance and
  cosmic rays).

## 21. Future research directions

- DKIST high-resolution sunspot observations.
- Next-generation helioseismology of subsurface structure.
- Improved 3D MHD simulations of sunspot formation.
- Better solar cycle prediction methods.
- Connection between sunspots and space weather.
- Small-scale magnetic field measurements.

## 22. Comprehensive synthesis

Sunspots are the most visible manifestation of solar magnetic activity
and the primary tracer of the ~11-year solar cycle. They are cool,
dark regions where strong magnetic fields suppress convection. Their
formation, evolution, and cyclic behavior provide a window into the
solar dynamo and connect to flares, CMEs, and space weather. Modern
observations (SDO/HMI, DKIST) and simulations provide unprecedented
detail, while helioseismology probes their subsurface structure.
Sunspots remain one of the best-studied magnetic phenomena in
astrophysics and a key to understanding solar variability.

## 23. Extended physical treatment

### 23.1 Detailed sunspot structure

A mature sunspot consists of several distinct regions:

**Umbra** (central core):
- Diameter ~10,000–30,000 km; area ~10⁸–10⁹ km²
- Temperature ~4000–4500 K; 1500–1800 K cooler than quiet Sun
- Magnetic field ~2500–3500 G; nearly vertical
- Convection suppressed; dark umbral dots show residual convection
- Sometimes contains light bridges (bright intrusions)

**Penumbra** (surrounding annulus):
- Radial extent ~5,000–15,000 km; filamentary structure
- Temperature ~5000–5500 K; intermediate brightness
- Magnetic field ~1000–2000 G; inclined (more horizontal at edge)
- Evershed flow: horizontal outflow ~1–2 km s⁻¹ at surface,
  returning flow below
- Penumbral filaments are convective rolls aligned with field

**Light bridges**: bright structures crossing the umbra; may
indicate convective intrusion or flux emergence; associated
with flares.

**Pores**: small dark regions without penumbra; B ~ 1000–2000 G;
may be precursors to full sunspots or decay products.

The Wilson effect: sunspots appear depressed ~1000–2000 km because
the strong magnetic field lowers the photosphere; we see deeper,
cooler layers near spot center.

### 23.2 Detailed magnetic structure

Sunspots are the visible tops of magnetic flux tubes that rise from
the tachocline (~0.71 R⊙) through the convection zone:

- **Flux tube**: diameter ~10⁵ km at base; field ~10⁵ G at tachocline
  weakening to ~3000 G at surface due to expansion.
- **Buoyancy**: magnetic pressure makes tube less dense; rises at
  ~1–2 km s⁻¹; rise time ~1–3 months.
- **Emergence**: tube breaks through photosphere; forms bipolar
  region with leading and following spots of opposite polarity.
- **Twist**: tube carries twist; may form flux rope; contributes
  to stability.

The leading spot (in direction of solar rotation) is typically
larger, closer to equator, and has the polarity predicted by Hale's
law; the following spot is smaller, poleward, opposite polarity.

### 23.3 Detailed sunspot energetics

Sunspot energy budget:

- **Magnetic energy**: B ~ 3000 G → u_B = B²/2μ₀ ~ 3.6×10⁴ J m⁻³;
  over umbra volume ~10²⁰ m³ → E_B ~ 10²⁴ J.
- **Thermal deficit**: spot is cooler; missing flux ~10²⁰–10²¹ W;
  compensated by surrounding bright faculae (net effect on TSI is
  positive at cycle maximum).
- **Convective suppression**: magnetic field inhibits convection;
  heat transport reduced by factor ~10–100.

### 23.4 Detailed sunspot evolution

**Formation**: flux emergence over ~1–2 weeks; rapid growth of
leading spot; penumbra forms when spot is large enough.

**Decay**: fragmentation, flux dispersal by supergranulation,
cancellation with opposite polarity; lifetime ~weeks to months;
large spots can last several rotations.

**Spörer's law**: sunspot latitudes drift from ~30° toward equator
over the cycle.

**Joy's law**: tilt of sunspot pair axis is proportional to
latitude; key input to Babcock-Leighton dynamo.

### 23.5 Detailed solar cycle connection

Sunspots are the primary tracer of the solar cycle:

- **Cycle period**: ~11 years (range 9–14); defined by sunspot
  number maxima.
- **Hale cycle**: 22 years; magnetic polarity reverses each ~11-year
  cycle.
- **Amplitude**: varies from ~0 (grand minima) to ~200+ (strong
  maxima); cycle 24 was weak (~half of cycle 23).
- **Hemispheric asymmetry**: sunspot numbers often asymmetric;
  varies over cycle.
- **Grand minima**: Maunder minimum (1645–1715), Spörer minimum
  (~1460–1550), Dalton minimum (~1790–1830).

### 23.6 Detailed sunspot diagnostics

- **White-light**: dark regions; area, position.
- **Magnetograms**: field strength, polarity; flux emergence.
- **Spectroscopy**: Zeeman splitting; field strength.
- **Helioseismology**: subsurface structure; local flows.
- **EUV/X-ray**: overlying atmosphere; flares.
- **Sunspot number**: daily counts; Wolf number R = k(10g + s).

### 23.7 Detailed sunspot-climate connection

Sunspots affect climate via:

- **TSI variation**: ~0.1% over cycle; faculae dominate at maximum.
- **Cosmic ray modulation**: solar wind blocks cosmic rays;
  ¹⁴C, ¹⁰Be record solar activity.
- **Grand minima**: possible climate influence (e.g., Maunder
  minimum and Little Ice Age); debated.

### 23.8 Detailed sunspot simulations

3D MHD simulations (Rempel, Cheung, Fan) reproduce:

- Flux tube emergence and sunspot formation
- Umbra/penumbra structure
- Light bridges
- Sunspot decay
- Subsurface structure

Challenges: resolving small scales, capturing full emergence
process, long-term evolution.

### 23.9 Detailed sunspot observations

- **White-light**: full-disk imaging; sunspot number, area.
- **Magnetograms**: field strength, polarity; vector field.
- **Spectroscopy**: Zeeman splitting; field strength.
- **Helioseismology**: subsurface structure; local flows.
- **EUV/X-ray**: overlying atmosphere; flares.

### 23.10 Detailed sunspot models

- **Flux tube emergence**: simulations reproduce emergence.
- **Sunspot formation**: flux tube breaks through; bipolar region.
- **Sunspot decay**: turbulent erosion, flux dispersal.
- **Dynamo models**: Babcock-Leighton; flux transport.

### 23.11 Detailed sunspot energetics

- **Magnetic energy**: B ~ 3000 G → u_B ~ 3.6×10⁴ J m⁻³.
- **Thermal deficit**: spot cooler; missing flux ~10²⁰–10²¹ W.
- **Compensation**: surrounding faculae brighten; net TSI positive.

### 23.12 Detailed sunspot-climate connection

- **TSI variation**: ~0.1% over cycle; faculae dominate at maximum.
- **Cosmic ray modulation**: solar wind blocks cosmic rays.
- **Grand minima**: possible climate influence; debated.

### 23.13 Detailed sunspot statistics

- **Number**: R = k(10g + s); range ~0–300.
- **Area**: ~10⁻⁶ to 10⁻³ of hemisphere.
- **Latitude**: Spörer's law; drift toward equator.
- **Tilt**: Joy's law; proportional to latitude.
- **Lifetime**: weeks to months; large spots multiple rotations.

### 23.14 Detailed sunspot research frontiers

- Sunspot formation mechanism
- Penumbra formation and stability
- Sunspot decay process
- Subsurface structure via helioseismology
- Small-scale magnetic fields
- Connection to flares/CMEs

## 27. Spot structure in detail: umbra, penumbra, and fine structure

A mature sunspot is not a monolithic dark patch but a structured
magnetic feature with at least three resolved components. The
**umbra** — the central dark core — has effective temperatures of
roughly 3800–4500 K, about 1000–2000 K cooler than the surrounding
photosphere, and magnetic field strengths measured by Zeeman
splitting of 2000–4000 G, with extreme umbrae reaching ~4000 G.
The **penumbra** — the surrounding filamentary region — is cooler
than the photosphere (~5000–5500 K) but hotter than the umbra,
with field strengths of ~1000–2000 G that are inclined ~30–60° to
the vertical. The **photosphere outside the spot** is the normal
~5800 K granulation pattern. High-resolution observations from
SST (Swedish 1-m Solar Telescope), GST (Goode Solar Telescope),
and DKIST reveal fine structure: **umbral dots** — small bright
features within the umbra interpreted as convective plumes that
bring hot gas upward through the strong field; **light bridges** —
bright intrusions across the umbra that mark regions where the
field is weaker and convection resumes; **penumbral filaments** —
radial dark/bright striations aligned with the magnetic field,
interpreted as convective rolls or magnetoconvection cells; and
the **moat flow** — a radial outflow of plasma surrounding mature
spots, carrying magnetic flux outward and contributing to flux
transport. The **Evershed flow** — the horizontal outflow in the
penumbra — has a characteristic reversal near the umbral boundary
and is driven by magnetoconvection; its velocity (~1–2 km/s)
decreases with height and height, and its existence was the first
indirect evidence for strong magnetic fields in spots.

## 28. Spot classification and morphology

The Zurich classification (or Waldmeier classification) assigns
sunspot groups to classes A–J based on their morphology and
evolution: **A** — small pores or single spots without penumbra;
**B** — groups of pores without penumbra; **C** — bipolar groups
with penumbra on one spot; **D** — bipolar groups with penumbra on
both spots, length < 10° heliographic; **E** — bipolar groups with
penumbra on both spots, length 10–15°; **F** — large bipolar groups
with penumbra, length > 15°; **G** — groups with a large spot
without a clear bipolar structure; **H** — single large spots with
penumbra; **I** — irregular spots; **J** — groups seen at the
limb with large longitudinal extent. The classification tracks
the group's evolution from simple pores (A–B) through developed
bipolar groups (C–G) to decay (H–J), and it correlates with flare
productivity: classes D–F are the most flare-productive, while
simple pores and single spots are relatively quiet. The
classification is now largely superseded by magnetic classification
(based on field complexity and polarity separation) but remains
the standard for historical and operational catalogs.

## 29. Spot lifecycle and emergence

Sunspots form when magnetic flux tubes rise from the tachocline
to the photosphere. The emergence process — **flux emergence** —
begins with the buoyant rise of a toroidal flux tube through the
convection zone, taking ~weeks to months; the tube emerges as a
bipolar active region with opposite polarities at its two ends
(Joy's law: the leading polarity is closer to the equator and
the tilt is ~7° from east-west). The initial emergence produces
**pores** — small dark spots without penumbra — which evolve into
penumbral spots over ~days to weeks as the magnetic field
strengthens and organizes. The **growth phase** lasts ~days to
weeks, during which new flux continues to emerge and the group
expands; the **mature phase** lasts ~weeks to months, during which
the group maintains its structure and produces flares; the
**decay phase** lasts ~weeks to months, during which the spots
fragment, the field weakens, and the group disperses into the
magnetic carpet. The total lifetime of a large spot group is
~weeks to months, while small pores may live only hours to days.
The **spot number** counts individual spots, while the **spot
group number** counts distinct groups; both are used in cycle
indices, with group number being more stable for long-term
records.

## 30. Zeeman measurements and magnetic field strength

The Zeeman effect — the splitting of spectral lines in a magnetic
field — is the primary diagnostic of sunspot magnetic fields.
In the strong-field regime of sunspot umbrae, the Zeeman
splitting is large and the lines are heavily broadened; the
separation between σ components gives the longitudinal field
strength, while the polarization state gives the field orientation.
Measurements from Fe I lines (e.g., 5250 Å, 6173 Å) and
Mg I b lines yield umbral fields of ~2000–4000 G and penumbral
fields of ~1000–2000 G, with the field strength generally
increasing with spot size and decreasing with spot age. The
**Zeeman-Doppler imaging** technique combines Zeeman splitting
with Doppler shifts to map the vector magnetic field across the
solar disk; instruments like HMI/SDO and the ground-based SOLIS
and GONG networks provide routine vector magnetograms. The
magnetic field in sunspots is strong enough to suppress
convection, which is why spots are cool and dark; the field
channels the convective energy flux around the spot, creating
the Wilson depression — a depression of the photosphere
surface by ~500–1000 km within the spot where the gas pressure
is lower due to magnetic pressure.

## 31. Spot statistics and cycle relations

Sunspot statistics over the cycle reveal several regularities.
The **Spörer's law** — the equatorward drift of spot emergence
latitudes from ~30° to ~7° over each cycle — is the butterfly
diagram's basis and is a direct constraint on dynamo models.
The **Hale's law** — that the leading and following polarities
of bipolar groups are reversed between hemispheres and alternate
between cycles — reveals the 22-year magnetic cycle beneath the
11-year spot cycle. The **Joy's law** — that the tilt of bipolar
regions increases with latitude — is a consequence of the
Corolis force acting on rising flux tubes and provides a key
test of dynamo theory. The **spot area** — the total projected
area of all spots — varies with the cycle and correlates with
sunspot number but with a different weighting: large spots
dominate area, while many small pores inflate the number count.
The **spot distribution** — the number of spots per latitude
band — peaks at ~±15–20° latitude during maximum and migrates
equatorward; the high-latitude cutoff at ~35° marks the edge
of the activity belt. Historical spot records — from Galileo's
drawings to the Greenwich Photoheliographic Results (1874–1976)
to modern space-based observations — provide a century-scale
database that constrains cycle variability and long-term trends.

## 32. Small-scale magnetic fields and the quiet Sun

Sunspots are the most visible manifestation of solar magnetism,
but they are not the only one. The **quiet Sun** — the regions
outside active regions — is permeated by small-scale magnetic
fields that are below the resolution of most instruments but
collectively carry significant magnetic energy. The **magnetic
carpet** — the ever-present small-scale flux at the photospheric
surface — is maintained by continuous flux emergence and
cancellation, with a flux emergence rate balanced by a cancellation
rate on timescales of minutes to hours. High-resolution
observations from Sunrise, SST, and GST reveal **internetwork
fields** — weak, mixed-polarity flux in the quiet photosphere —
and **network fields** — stronger flux concentrated at the
boundaries of supergranular cells. These small-scale fields
are thought to contribute to coronal heating through magnetic
reconnection and wave dissipation, and their total energy may
be comparable to that of active regions despite their small
spatial scale. The quiet-Sun magnetic field also varies with
the solar cycle: during maximum, the network fields are stronger
and more organized, while during minimum, the internetwork fields
dominate. Understanding the small-scale fields is essential
for a complete picture of solar magnetism and its role in
coronal heating and space weather.

## 33. Historical discoveries and modern observations

Sunspots have been observed for millennia — Chinese astronomers
recorded them as early as the Han dynasty (~200 BCE), and
Galileo's telescopic observations in 1610–11 provided the first
detailed drawings and the first evidence that they are on the
Sun's surface, not transiting objects. Scheiner's systematic
observations and Carrington's discovery of solar flares in 1859
established the connection between spots and solar activity. The
**Greenwich Photoheliographic Results** (1874–1976) provided
the first systematic photographic record of spot positions and
areas; the **Debrecen** and **Huancayo** observatories continue
this record. Modern observations from **SOHO/MDI**, **SDO/HMI**,
**Hinode/SOT**, and **Parker Solar Probe** provide vector
magnetograms, high-resolution imaging, and in-situ measurements
that have revolutionized our understanding of spot structure
and evolution. The combination of historical and modern records
allows us to study sunspots over timescales from hours to
centuries and to connect their behavior to the solar cycle,
the dynamo, and space weather.

## 34. Sunspots and space weather

Sunspots are not just passive tracers of magnetic activity; they
are the sites of the most energetic solar phenomena. The magnetic
fields that suppress convection and create dark spots also store
the energy that powers flares and CMEs. The complexity of the
magnetic field — measured by parameters like the magnetic shear,
the free magnetic energy, and the twist of field lines — determines
the flare productivity of a spot group. Large, complex spots
(classes D–F in the Zurich classification) are the most likely
to produce major flares and CMEs, while simple pores and single
spots are relatively quiet. The relationship between spot
morphology and space-weather impact is therefore direct: the
same magnetic structures that appear as dark spots in white-light
images are the sources of the eruptions that drive space weather.
Understanding spot physics — their formation, evolution, and
decay — is essential for predicting solar activity and its
terrestrial effects.

They are the visible tip of the Sun's magnetic iceberg.

They are the most direct evidence we have of the Sun's internal
dynamo and its connection to the heliosphere.

Every sunspot is a window into the Sun's magnetic heart.

They are the Sun's most prominent and most studied magnetic features.

And they remain one of the most important objects of study in
solar physics.

Their study continues today.

It is a field still evolving.
## 24. Bibliography

### Books
- Stix, M., *The Sun: An Introduction* (Springer, 2nd ed. 2002).
- Priest, E., *Solar Magnetohydrodynamics* (Dordrecht, 1982).
- Solanki, S. K., "Sunspots: an overview," ARA&A 41, 207 (2003).
- Rempel, M., & Schlichenmaier, R., "Magnetohydrodynamic simulations
  of sunspots," ApJ 691, 640 (2009).

### Review articles
- Solanki, S. K., "Sunspots: an overview," ARA&A 41, 207 (2003).
- Rempel, M., "Numerical simulations of sunspots," Living Rev. Sol.
  Phys. 9, 2 (2012).
- Cheung, M. C. M., & Isobe, H., "Flux emergence: new twist on solar
  dynamo action," ApJ 707, 1367 (2009).
- Babcock, H. W., "The topology of the sun's magnetic field, and the
  22-year cycle," ApJ 133, 572 (1961).

### Original papers
- Galileo Galilei, *Istoria e dimostrazioni intorno alle macchie
  solari* (1613).
- Hale, G. E., "On the probable existence of a magnetic field in
  sun-spots," ApJ 28, 315 (1908).
- Hale, G. E., "The magnetic polarity of sun-spots," ApJ 49, 153
  (1919).
- Babcock, H. W., "The topology of the sun's magnetic field, and the
  22-year cycle," ApJ 133, 572 (1961).
- Duvall, T. L. Jr., et al., "Measurements of the rotation rate of the
  Sun with sunspots," Nature 321, 500 (1986).
- Rempel, M., & Schlichenmaier, R., "Magnetohydrodynamic simulations
  of sunspots," ApJ 691, 640 (2009).
- Cheung, M. C. M., et al., "Flux emergence: new twist on solar
  dynamo action," ApJ 707, 1367 (2009).

### Mission documents / data releases
- SDO/HMI data via JSOC.
- SOHO/MDI data archive.
- Hinode/SOT data via JAXA/NAOJ.
- DKIST data via NSO.
- Historical sunspot records (e.g., Royal Observatory Greenwich).

### Web resources
- Living Reviews in Solar Physics; NSO DKIST science pages;
  SILSO sunspot number.

## 24. Glossary

- **Sunspot**: dark cool magnetic region on photosphere.
- **Umbra**: central dark core of sunspot; B ~ 3000 G.
- **Penumbra**: surrounding filamentary structure; B ~ 1000–2000 G.
- **Pore**: small spot without penumbra.
- **Light bridge**: bright structure crossing umbra.
- **Evershed flow**: horizontal outflow in penumbra.
- **Wilson effect**: sunspot depression; see deeper cooler layers.
- **Spörer's law**: latitudinal drift of sunspots toward equator.
- **Joy's law**: tilt of sunspot pairs proportional to latitude.
- **Hale cycle**: 22-year magnetic cycle.
- **Wolf number**: sunspot number R = k(10g + s).

## 25. Equation and symbol index

- p_mag = B²/(2μ₀) — magnetic pressure
- β = 2μ₀p/B² — plasma beta
- Δλ = eλ²Bg_eff/(4πm_ec²) — Zeeman splitting
- R = k(10g + s) — Wolf sunspot number
- τ_rise ~ (R⊙ − r_tach)/v_rise — flux tube rise time
- σT⁴ = L/(4πR²) — effective temperature

Symbols: B (magnetic field, T), μ₀ (permeability of free space),
p (pressure, Pa), β (plasma beta), λ (wavelength), g_eff (Landé
factor), R (sunspot number), g (spot groups), s (individual spots),
k (correction factor), v_rise (rise velocity), r_tach (tachocline
radius).

## 26. Suggested further study

- Stix (2002) for general solar physics.
- Solanki (2003) for sunspot review.
- Rempel (2012) for simulations.
- Priest (1982) for MHD.
- SILSO sunspot number database.

