---
domain_id: AA-08-110
title: Reflecting Telescopes
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dept08-specialist
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/08_TELESCOPES_AND_INSTRUMENTATION/reflecting_telescopes.md
document_type: document
last_reviewed: 2026-11-24
---

# Reflecting Telescopes








## Abstract

A reflecting telescope forms its image with one or more curved mirrors
rather than a lens. The mirror removes chromatic aberration entirely
(reflection is achromatic), allows arbitrarily large apertures through
thin, actively supported substrates, and — critically — permits
segmenting the primary so that apertures of tens of metres become
possible. This treatise covers the complete design space of reflecting
systems: Newtonian, classical Cassegrain, Ritchey–Chrétien, Gregorian,
three-mirror anastigmat, Schmidt and Maksutov catadioptric cameras, and
the segmented-mirror giants (Keck, GTC, VLT, ELT, TMT, GMT, LBT) plus
active optics and adaptive secondary mirrors. It also treats mirror
materials, coatings, support structures, alignment, and the engineering
that made 8–10 m class telescopes routine and 30–40 m class telescopes
the next generation. Companion treatises: AA-08-109 (refractors),
AA-08-113 (telescope optics), AA-08-119 (adaptive optics).

**Keywords:** Cassegrain, Ritchey–Chrétien, primary mirror, segmented
mirror, Zerodur, beryllium, honeycomb, active optics, wavefront sensor,
Shack–Hartmann, mirror cell, central obstruction, three-mirror
anastigmat, off-axis, alt-azimuth mount, ELT, TMT, GMT.

## 1. Definition and Scope

A reflecting telescope uses one or more mirrors to collect and focus
light. In the narrow sense covered here, the primary light collector is
a mirror (paraboloid, hyperboloid, ellipsoid, sphere, or segmented
equivalent). We include:

- single-mirror designs (Newtonian, prime-focus, Cassegrain family);
- multi-mirror designs (Gregorian, Dall–Kirkham, Ritchey–Chrétien,
  three-mirror anastigmat, Korsch-type);
- catadioptric systems where mirrors dominate but a corrector plate
  (Schmidt) or meniscus (Maksutov) is present;
- segmented and off-axis primaries, active optics, and adaptive
  secondaries;
- the engineering of mirror substrates, coatings, support cells,
  alignment, and observatory structures.

Radio telescopes are reflectors too but have radically different physics
(AA-08-111); space telescopes add the space environment (AA-08-112).

## 2. Historical Origins

### 2.1 The invention

Isaac Newton designed the first reflecting telescope in 1668 and
demonstrated it to the Royal Society in 1672. Newton's motivation was
to eliminate chromatic aberration: a mirror reflects all wavelengths
identically, so there is no colour fringing. [THEORETICALLY DERIVED] His design used a small
flat diagonal mirror to bring the focal plane to the side of the tube —
the Newtonian — because grinding a large primary to the required figure
was far harder than the small diagonal.

### 2.2 Newtonian to Cassegrain

- **Newtonian (1668):** parabolic primary + flat secondary at 45°.
  Simple, cheap, excellent for wide fields and high resolution; the
  obstruction and off-axis tube limit its use at large apertures.
- **Gregorian (1663, James Gregory):** concave secondary re-images to a
  focus behind the primary through a hole. Upright image, no extra
  colour, but awkward mechanical layout.
- **Cassegrain (1672, Laurent Cassegrain; built by James Short in
  England, c. 1730):** convex secondary folds the beam back through a
  hole in the primary. Compact tube, accessible focus, long effective
  focal length in a short tube.
- **Ritchey–Chrétien (1910, George Willis Ritchey and Albert Chrétien,
  US Naval Observatory):** hyperboloidal primary and secondary — a
  two-mirror aplanat corrected for coma and spherical aberration across
  a usable field. It became the standard for professional telescopes
  because it delivers a flat, well-corrected field over degrees —
  essential for photography and spectroscopy. [MULTI-OBSERVATION SUPPORTED]
  The 200-inch Hale
  telescope (Palomar, 1948) was the first great RC.

### 2.3 The photographic revolution

The Cassegrain's accessible, long-focus focal plane made photography
practical. The 100-inch Hooker (1917) and 200-inch Hale (1948) reflectors
revealed the expanding universe (Hubble 1929), the structure of galaxies,
and opened extragalactic astronomy. Reflectors displaced refractors for
all serious work by mid-century.

### 2.4 The modern era: segmentation and active optics

The 8–10 m single-mirror telescopes (Keck 1993, VLT 1998–2000, Subaru
1999, Gemini 1999–2000, LBT 2004–2008, GTC 2007, SALT 2005, HET 1997,
Magellan 2000–2002) proved that thin, actively supported monoliths and
segmented primaries could be built and operated. The 30–40 m next
generation — ELT, TMT, GMT — relies on mass production of segments,
multi-conjugate adaptive optics, and active optics with hundreds to
thousands of actuators per mirror.

## 3. Development of Scientific Understanding

The mirror-only telescope is achromatic because the law of reflection
θᵢ = θᵣ is wavelength-independent. This single fact removed the
chromatic-aberration barrier that limited refractors. The design
evolution then tracked:

1. **Aberration control.** A single mirror has spherical aberration
   unless figured aspherically. The paraboloid corrects spherical
   aberration on-axis but introduces coma off-axis (a paraboloid is
   "aplanatic" only on axis). The classical Cassegrain uses a parabolic
   primary and hyperbolic secondary — still comatic. The
   Ritchey–Chrétien figures *both* mirrors hyperbolic to cancel coma —
   a true aplanat.

2. **Field of view and obscuration.** The Cassegrain's central hole
   (for the secondary) and the secondary itself block part of the beam —
   the "central obstruction" — which degrades the PSF (raises the first
   Airy ring) and produces diffraction spikes. Designs trade obscuration
   against field quality.

3. **Support and figure.** A large mirror is thin and flexible; gravity
   deforms it as the telescope moves in elevation. Active optics — a
   set of actuators pushing on the back of the mirror plus a wavefront
   sensor measuring the resulting figure — corrects these deformations
   continuously, allowing mirrors far thinner than passive designs.

4. **Segmentation.** Beyond ~8 m, casting and transporting a monolithic
   blank becomes impractical. Segmented primaries — dozens to nearly
   800 hexagonal segments — are phased to act as one continuous
   aperture using edge sensors and wavefront control. Keck (36 segments),
   GTC (36), VLT (1 monolith per telescope but 4 telescopes), ELT
   (798), TMT (492), GMT (7 off-axis 8.4 m) represent the spectrum.

5. **Adaptive optics.** Atmospheric turbulence is the dominant error
   source for ground-based telescopes. AO systems measure the wavefront
   thousands of times per second and deform a mirror to cancel it —
   covered in AA-08-119 but inseparable from modern reflector design
   (the GMT/ELT/TMT designs assume facility AO).

## 4. Fundamental Physical Principles

### 4.1 Reflection and the mirror equation

A spherical mirror of radius of curvature R has focal length

    f = R / 2          [m]

For a conic mirror with eccentricity e, the surface sagitta z(r) is

    z(r) = c r² / (1 + √(1 − (1 + K) c² r²))

where c = 1/R is the curvature and K = −e² is the conic constant
(K = −1 paraboloid, K = 0 sphere, K < −1 hyperboloid, −1 < K < 0
ellipsoid). The paraboloid gives perfect on-axis focus; the
Ritchey–Chrétien uses two hyperboloids to cancel coma.

### 4.2 Aperture, diffraction, and resolution

- **Airy disk angular radius:** θ = 1.22 λ / D (rad). [THEORETICALLY DERIVED]
- **Rayleigh two-point:** same order; Dawes limit for visual doubles
  ≈ 4.56/D(arcsec) with D in cm for a perfect system.
- **Plate scale:** s = 206,265 / f (arcsec mm⁻¹).
- **Light grasp:** ∝ D².

### 4.3 Aberrations (summary; details in AA-08-113)

| Aberration | Cause | Corrected by |
|---|---|---|
| Spherical | sphere doesn't focus paraxial+marginal together | paraboloid/conic figure |
| Coma | off-axis beams in paraboloid | Ritchey–Chrétien (two hyperboloids) |
| Astigmatism | oblique incidence | field corrector/3rd mirror |
| Field curvature | Petzval sum | field flattener/TMA |
| Distortion | pupil/field mapping | corrector group |

### 4.4 Central obstruction

A secondary mirror of diameter d_s on a primary D produces a fractional
obstruction ε = d_s/D. The encircled energy in the Airy disk drops and
the first diffraction ring rises; for ε ~ 0.3 the Strehl penalty is
modest (~a few %) but the PSF rings matter for high-contrast imaging.
[THEORETICALLY DERIVED] Off-axis designs (GMT's seven off-axis segments; the "unobscured"
three-mirror designs) eliminate the obstruction entirely.

### 4.5 Segmented mirror phasing

Each segment is a hexagonal off-axis paraboloid/hyperboloid. To act as
one aperture:

- **Piston** (axial displacement), **tip**, and **tilt** of each
  segment must be controlled to a fraction of a wavelength.
- **Edge sensors** (capacitive, inductive, or optical) measure relative
  segment alignment continuously.
- A **wavefront sensor** (typically Shack–Hartmann) measures the
  global figure; a control system drives segment actuators to null the
  error.
- **Phasing** brings segments into coherence; **co-phasing** keeps them
  there against thermal and gravitational drift.

The Keck system uses 36 hexagonal segments (1.8 m corner-to-corner,
~10 cm thick Zerodur) with edge sensors and a Shack–Hartmann phasing
camera. ELT scales to 798 segments (1.4 m flat-to-flat).

## 5. Mathematical Foundations

- **Mirror focal length:** f = R/2 (sphere); conic modifies only off-axis
  aberrations, not paraxial focus.
- **Effective focal length of Cassegrain:**
  F_eff = f_primary × M, where M = secondary magnification =
  f_secondary/(f_primary − d) with d the primary–secondary separation.
  Typical M ~ 10–25 for professional RCs, giving F_eff ~ 20–80 m for an
  f/1.5–f/2 primary.
- **Focal ratio:** N = F_eff/D.
- **Diffraction limit:** θ = 1.22λ/D; for D = 10 m at λ = 500 nm,
  θ ≈ 0.0126 arcsec = 12.6 mas — far below typical seeing.
- **Mirror deflection under gravity:** for a thin meniscus, the
  wavefront error scales as ∝ ρ g h³ / (E t³)-ish; thin mirrors need
  active support. The "whiffletree" distributes load at ~36–180 points.
- **Thermal equilibrium:** mirror time constant τ ∝ ρ C_p h² / k;
  large Zerodur mirrors take many hours to equilibrate, driving dome
  thermal control and mirror cooling strategies.

### Worked example: Keck primary

Keck primary: D = 10 m, 36 hexagonal Zerodur segments, each ~1.8 m
corner-to-corner, ~75 mm thick. f/1.75 primary → F_eff ≈ 17.5 m
primary focus; Cassegrain secondary magnification M ≈ 15 →
F_eff ≈ 260 m → f/26 beam. Diffraction limit at 500 nm ≈ 0.0126″.
Seeing-limited resolution at Mauna Kea ~0.4–0.8″ — hence AO is
mandatory for diffraction-limited work. [DIRECTLY OBSERVED] Segment edge sensors maintain
piston/tip/tilt to ~nm precision; the wavefront control loop runs at
~tens of Hz for phasing, faster for AO.

## 6. Governing Equations — Reference

| Quantity | Equation | Status |
|---|---|---|
| Mirror power | f = R/2 | exact (paraxial) |
| Conic sag | z = cr²/(1+√(1−(1+K)c²r²)) | exact |
| Airy radius | θ = 1.22λ/D | derived |
| Plate scale | s = 206,265/F_eff | derived |
| Cassegrain F_eff | F = f_p · M | derived |
| Obscuration penalty | Strehl ≈ 1 − ε² (approx, small ε) | approximation |
| Mirror self-weight sag | δ ∝ ρ g R_m⁴ / (E t³) | scaling law |
| Thermal time | τ ∝ ρ C_p h² / k | scaling law |

## 7. Physical Mechanisms

### 7.1 Why mirrors scale

- **No chromatic aberration:** reflection is achromatic.
- **Thin substrate:** a mirror needs only enough thickness to be stiff;
  active support lets thickness ∝ small fraction of diameter. A 10-m
  Zerodur mirror is ~10–15 cm thick at centre vs. a lens of metres.
- **Segmentation:** hexagonal segments can be mass-produced and
  individually figured/tested; piston/tip/tilt are controlled by
  actuators. No single monolith needed.
- **Back-side support:** actuators push on the back; the reflecting
  surface stays clean.

### 7.2 Mirror materials

- **Zerodur** (Schott glass-ceramic, ~zero CTE) — VLT monoliths,
  Keck segments, many others. CTE ~0±0.1 ppb/K. [DIRECTLY OBSERVED]
- **ULE** (Corning fused silica, ultra-low expansion) — Hubble primary,
  some segments.
- **Borosilicate honeycomb** (Schott) — light, stiff; some mirrors.
- **Beryllium** — JWST primary (low mass, high stiffness, but high CTE
  → requires cryogenic active control).
- **Segmented-mirror substrates by facility:** TMT's 492 primary
  segments are ULE (ultra-low expansion) glass; GMT's seven 8.4-m
  monoliths are borosilicate glass honeycomb (lightweight and stiff);
  ELT's 798 M1 segments are Zerodur (Schott) [DIRECTLY OBSERVED as
  facility specifications].
- **Silicon carbide (SiC)** — used for some smaller mirrors and space
  applications; the GTC primary is Zerodur segments.
- **Aluminum / metal mirrors** — some radio and IR telescopes; lighter
  but harder to polish.

### 7.3 Coatings

- **Bare aluminum + SiO₂ overcoat** — standard optical/IR, ~90% at
  500 nm, good to ~1 µm; "enhanced aluminium" multilayer pushes >95%
  in visible/NIR. [DIRECTLY OBSERVED]
- **Protected silver** — >95% visible but poor blue/UV.
- **Gold** — JWST and mid-IR telescopes (e.g., >2 µm, ~98% in IR).
- **Dielectric multilayers** — optimized bands (e.g., narrowband for
  specific instruments).
- Recoating every few years on ground telescopes (parabolic coating
  baths, ion-assisted deposition).

### 7.4 Support structures

- **Mirror cell:** whiffletree of lever arms distributing the mirror's
  weight over many support points (~18–270 depending on size).
- **Active optics actuators:** axial pushers (piezo or hydraulic) behind
  the mirror correct figure and gravity/thermal deformation in real
  time; side supports constrain lateral motion.
- **Mirror seeing:** the boundary layer of air at the mirror surface is
  warmer than ambient → local turbulence; mitigated by mirror cooling,
  ventilation, and dome thermal control (AA-08-124).

### 7.5 Mounts

- **Alt-azimuth** dominates large telescopes (compact, stiff, better
  wind/aerodynamic loads); field rotation is handled by instruments
  (derotators) or accepted for most observations.
- **Equatorial** retains a fixed orientation of the focal plane (no
  derotation needed) — used on smaller telescopes and some historic
  instruments; large modern telescopes are all alt-az.
- **English yoke** and **cross-axis** mounts historically; modern
  alt-az on pier or wheel-and-track.

## 8. Classification Systems

- **By configuration:** Newtonian, prime focus, Cassegrain (classical,
  Ritchey–Chrétien, Dall–Kirkham), Gregorian, three-mirror anastigmat,
  Korsch, off-axis.
- **By aperture:** monolithic (<8 m), segmented (8–40 m).
- **By mount:** alt-az, equatorial.
- **By waveband:** optical, IR (larger secondary obscuration trade-offs,
  different coatings), UV (needs special coatings/facilities).
- **By support:** passive, active optics, adaptive (deformable) optics.

## 9. Observational Evidence and Representative Instruments

### 9.1 Historical milestones

- **Newtown's reflector (1668)** — first demonstration; ~3 cm aperture.
- **Herschel's 40-ft (1789)** — 1.26 m speculum-metal primary, the
  largest for 50 years; discovered Uranus (1781) and catalogued nebulae.
- **Leviathan of Parsonstown (1845)** — 1.83 m speculum reflector,
  Lord Rosse; first to resolve spiral structure in M51 (1845).
- **100-inch Hooker (1917)** — established extragalactic distance scale.
- **200-inch Hale (1948)** — first telescope to approach diffraction
  limit under good seeing; Palomar.

### 9.2 Modern monolithic 8–10 m class

| Telescope | Aperture | Segments/monolith | Site | Year |
|---|---|---|---|---|
| Keck I/II | 10 m | 36 hex | Mauna Kea | 1993/1996 |
| VLT UT1–4 | 4×8.2 m | monolith Zerodur | Paranal | 1998–2000 |
| Subaru | 8.2 m | monolith | Mauna Kea | 1999 |
| Gemini N/S | 8.1 m | monolith | Mauna Kea/Cerro Pachón | 1999/2000 |
| LBT | 2×8.4 m | monolith | Mt Graham | 2004–2008 |
| GTC | 10.4 m | 36 hex segments | La Palma | 2007 |
| SALT | 10 m | segmented spherical | Sutherland | 2005 |
| HET/HETDEX | 9.2 m | segmented spherical | McDonald | 1997 |
| Magellan I/II | 6.5 m | monolith | Las Campanas | 2000/2002 |

All are DIRECTLY OBSERVED operational facilities; specifications are
published.

### 9.3 Segmented next generation (status as of late 2026)

- **ELT (Extremely Large Telescope, ESO):** 39.3 m aperture, M1 = 798
  hexagonal Zerodur segments (1.4 m flat-to-flat, ~50 mm thick), M2 =
  4.0 m adaptive secondary, M3 = 4.0 m tertiary, M4 = 2.4 m adaptive
  mirror (~5,000+ actuators), M5 = 2.7 m flat. Five-mirror design,
  diffraction-limited over wide field with MAORY MCAO. Site: Cerro
  Armazones, Chile (3,046 m). First light planned for the late 2020s
  (commonly quoted ~2028–2029; PRELIMINARY/schedule-dependent).
- **TMT (Thirty Meter Telescope):** 30 m, M1 = 492 hexagonal ULE
  segments (~1.44 m), M2 = 3.5 m adaptive secondary, M3 = 3 m tertiary,
  NFIRAOS facility AO. Site contested between Mauna Kea and La Palma;
  as of 2026 the project is in a funding/political pause — status
  PRELIMINARY/uncertain. First light timelines repeatedly slipped.
- **GMT (Giant Magellan Telescope):** seven 8.4 m off-axis circular
  primaries (borosilicate honeycomb) arranged in a flower pattern,
  24.5 m effective aperture, Gregorian focus, no central obstruction.
  Site: Las Campanas, Chile. First light planned ~2029 (schedule-
  dependent, PRELIMINARY). Mirror #1 was completed and tested at the
  Richard F. Caris Mirror Lab (University of Arizona) and shipped;
  commissioning ongoing.

### 9.4 Space reflectors (context; detail in AA-08-112)

- **Hubble (1990):** 2.4 m ULE primary, Ritchey–Chrétien, diffraction-
  limited ~0.05″ in visible.
- **JWST (2021):** 6.5 m segmented beryllium primary (18 hex segments),
  deployed at L2; gold-coated for mid-IR; diffraction limit ~0.03″ at
  2 µm, diffraction-limited at ~0.6 µm in best cases. [DIRECTLY OBSERVED]
- **Roman (planned ~2027):** 2.4 m monolith, L2, wide-field survey +
  coronagraph.
- **HWO (proposed):** ~6 m class flagship for direct exoplanet imaging.

## 10. Experimental and Manufacturing Methods

- **Blank fabrication:** fusion casting of Zerodur/ULE; honeycomb
  casting for lightweight substrates; ribbed back structures.
- **Figuring:** stressed-lap polishing (University of Arizona Mirror
  Lab — used for Hubble, Keck, many large mirrors), ion-beam figuring,
  computer-controlled polishing; interferometric testing to ~nm P-V.
- **Segment production:** mass-production lines for ELT (798) and TMT
  (492) segments — automated grinding/polishing + interferometry.
- **Coating:** ion-beam sputtering / evaporative coating; witness
  samples for reflectance/UV testing.
- **Testing:** Fizeau interferometry, Hartmann tests, star testing,
  on-sky PSF measurement; phasing cameras for segments.
- **Assembly:** clean-room integration, laser trackers, photogrammetry,
  gravity-release measurements.

## 11. Instrumentation and Measurement

The telescope is the light collector; instruments at the focal plane do
the science. Key interfaces:

- **Focal stations:** prime focus (fast beam, wide field, heavy
  instruments — historically used on 4–8 m telescopes), Cassegrain
  (most common), Nasmyth (two ports, derotated for large instruments —
  VLT, Gemini, Subaru), and for the ELT a folded five-mirror design with
  two Nasmyth platforms.
- **Instrument rotators/derotators:** compensate field rotation in
  alt-az mounts.
- **Guiding:** off-axis guide cameras or laser guide star for AO.
- **Focus:** hexapod or pneumatic actuators on secondary for focus and
  tilt ("active optics" for alignment too).

## 12. Theoretical Models

- Third-order aberration theory (Seidel) and exact ray tracing for
  conic mirrors (see AA-08-113).
- Physical-optics PSF models including central obstruction and spider
  diffraction (e.g., HCIPy, POPPY simulators).
- Active-optics control model: wavefront sensor → influence matrix →
  actuator commands; integral control loop at ~Hz–kHz.
- Segmented-mirror phasing model: edge sensors + global WFS; piston
  ambiguity (2π) resolved by multi-wavelength or phase-diversity
  methods.

## 13. Important Discoveries Enabled by Reflectors

- Spiral nebulae / galaxies (Rosse 1845, 1.8 m Leviathan).
- Expansion of the universe (Hubble 1929, 100-inch).
- Quasars and active galactic nuclei (early Schmidt plates, then
  large reflectors).
- Dark matter evidence in galaxies (rotation curves; Rubin & Ford 1970
  used reflectors).
- Exoplanet imaging (direct imaging of young giant planets; e.g.,
  HR 8799 planets imaged with Keck/Gemini AO; see AA-12-*).
- First light of the ELT-class AO and high-contrast instruments (SPHERE
  on VLT, GPI on Gemini, SCExAO on Subaru — operational).

## 14. Major Contributors

- Isaac Newton (first reflector, 1668).
- James Gregory (Gregorian design, 1663).
- Laurent Cassegrain (Cassegrain design, 1672).
- William Herschel (large speculum reflectors; Uranus).
- Lord Rosse (Leviathan, 1845).
- George Ellery Hale (200-inch, 1948; pushed aperture frontier).
- Ritchey & Chrétien (RC design, 1910).
- Jerry Nelson (Keck segmented mirror, active optics — the enabling
  concept for all ELTs).
- Roger Angel / Arizona Mirror Lab (stressed-lap, GMT mirrors, adaptive
  secondary concepts).
- ESO, Keck Observatory, GMT/TMT project teams.

## 15. Important Objects and Systems

All instruments listed in §9; plus the mirror cells, AO systems
(SPHERE/SAXO, Keck AO, GPI, SCExAO, VLT AOF), and the ELT/TMT/GMT
ensembles under construction.

## 16. Representative Case Studies

1. **Keck segmented primary (1993).** The first large segmented
   telescope: 36 Zerodur hexagons, active optics with edge sensors,
   proved that apertures >8 m were feasible. Directly enabled the ELT/
   TMT/GMT generation. [EXPERIMENTALLY ESTABLISHED]

2. **Hubble's mirror flaw (1990). ** The 2.4 m primary was figured to
   the wrong prescription — spherical aberration ~2 µm P-V — discovered
   after launch; COSTAR corrective optics (1993) and later SM4
   (2009) internal fix restored performance. A landmark lesson in
   metrology and redundancy.

3. **VLT four-UT interferometer.** Four 8.2 m monoliths on one platform,
   combinable as an interferometer with baselines up to 130 m (VLTI),
   delivered the first direct image of an exoplanet's orbit (Beta
   Pictoris b, 2008/2009 with NaCo+AMBER) — a reflector-as-interferometer
   triumph (see AA-08-118).

4. **GMT off-axis design.** Seven circular off-axis primaries in a
   flower pattern produce an unobscured 24.5 m aperture — eliminating
   the secondary obstruction that degrades high-contrast PSFs. The
   first 8.4 m mirror was cast and figured at the Mirror Lab and is the
   largest off-axis segment ever made.

## 17. Current Research and Applications

- **Extremely large telescopes:** ELT (first light late 2020s), GMT
  (~2029), TMT (funding-dependent). All assume facility AO delivering
  diffraction-limited images.
- **Active and adaptive optics:** MAORY (ELT MCAO), HARMONI LTAO,
  GMT's AO plan, TMT NFIRAOS.
- **High-contrast imaging:** SPHERE, GPI-2.0, SCExAO, MagAO-X — direct
  imaging of exoplanets and disks.
- **Interferometry:** VLTI/GRAVITY, CHARA, LBTI — see AA-08-118.
- **Segment phasing R&D:** ELT segment production and phasing
  algorithms; TMT/GMT segment fabrication lines.

## 18. Competing and Alternative Designs

- **Monolith vs segmented:** monoliths (VLT, Subaru, Gemini) deliver
  simpler phasing but cap at ~8–10 m; segmented (Keck, ELT, TMT, GMT)
  scale beyond but require complex phasing and edge sensing.
- **On-axis vs off-axis:** on-axis Cassegrain (most telescopes) has a
  central obstruction; off-axis (GMT, some three-mirror designs)
  eliminates it at the cost of asymmetric optics.
- **Alt-az vs equatorial:** alt-az is mechanically superior for large
  apertures; equatorial avoids derotation.
- **Adaptive secondary vs adaptive tertiary/quaternary:** ELT puts the
  first adaptive mirror at M4 (a flat-ish mirror before focus); GMT
  plans adaptive secondaries; different trade-offs in conjugate
  altitude and stroke.

## 19. Uncertainties and Limitations

- ELT/TMT/GMT first-light dates are schedule estimates and have
  slipped repeatedly; funding for TMT remains uncertain (as of 2026 the
  US project is in a holding pattern after the site controversy).
  [PRELIMINARY; CONTESTED]
- Segment phasing in the presence of wind shake and thermal gradients
  is an ongoing engineering challenge; on-sky phasing performance is
  still being characterized.
- Mirror coatings degrade (oxidation, contamination) and require
  recoating every ~2–5 years on ground telescopes — a maintenance
  cost and downtime factor.
- Central obstruction in on-axis designs is an irreducible PSF penalty
  for the highest-contrast work; only off-axis or unobscured designs
  avoid it.

## 20. Unsolved Problems / Open Questions

- Scaling AO to ELT apertures: tomographic MCAO over wide fields,
  photon-starved laser guide star operation, and real-time control at
  ~10⁴ actuators.
- Segment edge-sensor longevity and calibration drift over years.
- Predicting and controlling dome seeing and mirror seeing at the
  30–40 m scale.
- Achieving and maintaining diffraction-limited performance in the
  visible from the ground (requires extreme AO and excellent sites).
- Space-based alternatives (starshades, external occulters) vs.
  ground-based ELTs for the faintest exoplanet signals.

## 21. Interdisciplinary Relationships

- Precision optics and optical fabrication (Mirror Lab, Zeiss, Sagem,
  Safran).
- Materials science (Zerodur, ULE, beryllium, SiC, honeycomb glass).
- Control engineering (active optics, AO real-time control).
- Structural engineering (mounts, domes, wind/earthquake loads).
- Astronomy: all wavebands — reflectors are the universal light
  collector.

## 22. Future Directions

- Completion of ELT, GMT, and (if funded) TMT in the late 2020s–2030s.
- Facility AO: MAORY MCAO on ELT, GMT AO, NFIRAOS on TMT.
- Extremely large telescope interferometry (ELT as part of an optical
  interferometric array; VLTI upgrades; proposed next-gen interferometers).
- Active optics evolution toward "adaptive optics on the primary" and
  freeform correctors.
- Potential 50–100 m class concepts beyond ELT (e.g., the "Overwhelmingly
  Large Telescope" OLT concept studied in the 1990s–2000s; no funded
  project as of 2026).

## 23. Comprehensive Synthesis

The reflecting telescope is the engine of modern astronomy. By
eliminating chromatic aberration and allowing thin, actively supported,
segmented primaries, it broke the one-metre ceiling that confined
refractors and opened the universe from the 100-inch to the 40-metre
aperture. The Ritchey–Chrétien design, perfected a century ago, remains
the optical template for professional telescopes from 1 m to 40 m.
Active optics — actuators that bend the mirror to cancel gravity and
thermal deformation — is what made the thin 8–10 m monoliths and the
hundreds of segments of the ELTs possible. The next decade will see the
first light of the ELT, GMT, and possibly TMT, transforming angular
resolution and sensitivity by an order of magnitude over current
facilities. The reflector is no longer a single mirror in a tube; it
is a precision opto-mechanical system — segments, actuators, wavefront
sensors, adaptive optics, and control software — integrated into an
observatory that is as much an engineering marvel as a scientific
instrument.

## 24. Bibliography

**Books**
- Schröder, D. J. (2000). *Astronomical Optics*. Academic Press.
- Rutten, H. G. J., & van Venrooij, M. A. M. (1988). *Telescope
  Optics*. Willmann-Bell.
- Wilson, R. N. (1996). *Reflecting Telescope Optics I & II*. Springer.
- Pedretti, E., et al. (eds.). (2019). *Adaptive Optics for Extremely
  Large Telescopes*. SPIE Press.
- Gilmozzi, R., & Spyromilio, J. (eds.). (2007). *The Messenger* —
  ELT design series. [UNVERIFIED citation format]

**Review articles**
- Nelson, J. E., Mast, T. S., & Faber, S. M. (1985). "The design of the
  Keck Observatory and Telescope." *Keck Technical Report* 1.
- Angel, R. (1999). "Ground-based telescopes: support systems,
  enclosure, building and site." *ARA&A* 37, 407–437.
- Gilmozzi, R. et al. (2012). "The European Extremely Large Telescope:
  current status." *Messenger* 147, 25–32.
- Sanders, G. H. (2013). "GMT: the Giant Magellan Telescope." *SPIE
  Proc.* 8864. [UNVERIFIED pagination]

**Mission/project documents**
- ESO ELT documentation (eso.org/public/teles-instr/elt).
- GMT Project documentation (gmto.org).
- TMT International Observatory documentation (tmt.org).
- Keck Observatory technical reports.
- Subaru, Gemini, VLT, LBT, GTC official specifications.

## 25. Glossary

- **Active optics:** low-bandwidth correction of mirror figure for
  gravity/thermal; distinct from high-bandwidth AO.
- **Alt-azimuth:** mount moving in altitude and azimuth.
- **Anastigmat:** design corrected for astigmatism and field curvature.
- **Central obstruction:** fraction of aperture blocked by secondary.
- **Conic constant (K):** describes conic mirror figure; K=−1 paraboloid.
- **Cassegrain:** two-mirror design with convex secondary.
- **Edge sensor:** measures relative piston/tip/tilt of adjacent
  segments.
- **Gregorian:** two-mirror design with concave secondary.
- **Ritchey–Chrétien:** hyperboloidal two-mirror aplanat.
- **Segmented mirror:** primary made of many hexagonal/petal segments.
- **Three-mirror anastigmat (TMA):** three-mirror design corrected for
  all third-order aberrations over a field.
- **Whiffletree:** lever-arm support distributing mirror weight.
- **Zerodur/ULE:** ultra-low-expansion glass-ceramics.

## 26. Equation and Symbol Index

- f — focal length (m); R — radius of curvature (m)
- K — conic constant (dimensionless); c = 1/R (m⁻¹)
- D — aperture (m); F_eff — effective focal length (m); N = F_eff/D
- M — secondary magnification (dimensionless)
- θ — diffraction-limited angle (rad); λ — wavelength (m)
- ε — central obstruction ratio d_s/D (dimensionless)
- σ — wavefront RMS (m); S — Strehl ratio
- ρ, C_p, k — density, specific heat, conductivity (material props)
- g — gravity (m s⁻²)

## 27. Suggested Further Study

- Wilson, *Reflecting Telescope Optics* — definitive on mirror design.
- Nelson et al., Keck technical report — segmented mirror engineering.
- ESO ELT and GMT project documents for next-generation design.
- Pedretti et al., *Adaptive Optics for Extremely Large Telescopes*.
- Companion treatises: AA-08-113 (optics), AA-08-119 (AO),
  AA-08-124 (observatory engineering), AA-08-126 (future technologies).

## Extended Application — Modern Reflecting Telescope Design

The reflecting telescope has evolved from Newton's simple
design to sophisticated systems that approach fundamental
limits. Three developments are key.

**Segmented mirrors** overcome the size limit of monolithic
mirrors. The Keck telescopes (1993, 2000) use 36 hexagonal
segments of Zerodur glass, each 1.8 m across, actively aligned
by actuators to form a 10-m primary. The Gran Telescopio
Canarias (2009) uses 36 segments for a 10.4-m aperture; the
Extremely Large Telescope (under construction) will use 798
segments for a 39-m aperture. Segmentation allows arbitrarily
large apertures but requires active optics to maintain
alignment.

**Active optics** corrects mirror shape in real time. The
VLT's four 8.2-m telescopes use active optics to adjust
mirror support forces and secondary mirror position, keeping
the primary in the correct shape despite gravity, temperature,
and wind. Adaptive optics (AO) goes further, correcting
atmospheric turbulence with deformable mirrors at ~1000 Hz —
restoring diffraction-limited performance.

**Alt-azimuth mounts** replaced equatorial mounts for large
telescopes. The altitude-azimuth mount is simpler and more
stable, but requires field rotation compensation (derotator)
for long exposures. All modern large telescopes use alt-az
mounts.

These developments have transformed reflecting telescopes
from simple light collectors into precision instruments
capable of diffraction-limited imaging and spectroscopy —
the foundation of modern observational astronomy.

## Extended Application — The Economics of Large Mirrors

The cost of telescope mirrors scales steeply with aperture,
and this drives the design choices of modern observatories.
A monolithic 8-m mirror of Zerodur costs ~$10M and requires
a massive support structure; a segmented 30-m mirror can be
built for ~$100M but requires active alignment. The
trade-off between aperture and cost is the central economic
problem of telescope design.

This is why the next generation of extremely large telescopes
(ELT, TMT, GMT) represents a $1–3 billion investment each —
the cost of the primary mirror alone is a significant
fraction of the total. The scientific return must justify
this investment, and the competition between these projects
has been intense.

Reflecting telescopes have thus evolved from simple Newtonian
designs to sophisticated systems whose cost, complexity, and
capability reflect the demands of modern observational
astronomy.
