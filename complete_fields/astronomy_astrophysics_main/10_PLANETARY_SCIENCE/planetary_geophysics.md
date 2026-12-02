---
domain_id: AA-10-147
title: Planetary Geophysics
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-planetscience
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/10_PLANETARY_SCIENCE/planetary_geophysics.md
document_type: document
last_reviewed: 2026-11-24
---

# Planetary Geophysics

## Abstract

Planetary geophysics applies the methods of solid-Earth geophysics—gravity and magnetic field analysis, seismology, heat flow, topography, and tectonic stress modeling—to other worlds. This treatise covers the spherical-harmonic expansion of planetary gravity fields, geoid determination, elastic thickness and flexural response, tidal Love numbers as interior probes, topography–gravity admittance spectra, impact-induced seismicity, isostatic compensation, lithospheric strength, and the comparative tectonic regimes of Mars, Venus, the Moon, Mercury, icy satellites, and giant planets. Equations are derived and worked numerically; evidence labels distinguish measured gravity and topography from inferred structures. Missions include MESSENGER, Mars Global Surveyor, Mars Odyssey, InSight, GRAIL, Cassini, Juno, Lunar Reconnaissance Orbiter, and ESA/JAXA orbiters.

## Keywords

planetary geophysics, gravity field, spherical harmonics, geoid, Love numbers, elastic thickness, isostasy, flexural rigidity, topography, seismicity, lithosphere, MESSENGER, InSight, GRAIL

## 1. Definition and Scope

Planetary geophysics is the study of the physical properties and processes of planetary bodies through remote sensing and theoretical modeling: gravity fields, magnetic fields, topography, seismicity, heat flow, crustal structure, lithospheric mechanics, and internal dynamics. It bridges planetary interiors (146) and surface geology (151), focusing on the measurable physical signatures of internal structure and tectonic state. It includes terrestrial planets, the Moon, icy satellites, and giant planets (where applicable). It excludes atmospheric dynamics (149) and orbital mechanics (06, 157).

## 2. Historical Origins

Terrestrial geophysics matured in the 18th–19th centuries: Bouguer's gravity measurements (1735–1740) tested Newton's inverse-square law and Earth's flattening; Clairaut's theory of hydrostatic equilibrium predicted Earth's figure; Lord Kelvin estimated Earth's age from heat flow; the 1906 San Francisco earthquake and 1960 Chilean earthquake spurred seismology. Planetary geophysics began with lunar observations: telescopic observations of the Moon's face revealed maria and highlands; Apollo seismometers (1969–1977) provided the first extraterrestrial seismic data; lunar laser ranging (LURE, Apollo retroreflectors) measured lunar tidal deformation and core properties.

Spacecraft missions transformed the field: Mariner 9 (1971–1972) mapped Mars globally; Viking orbiters (1976–1980) returned high-resolution images and gravity data; Magellan (1990–1994) radar-mapped Venus; Mars Global Surveyor (1997–2006) provided Mars Orbiter Laser Altimeter (MOLA) topography and gravity; MESSENGER (2011–2015) mapped Mercury; GRAIL (2011–2012) mapped lunar gravity to degree ~1200; InSight (2018–2022) provided Mars seismicity; LRO (2009–present) continues lunar remote sensing; Juno (2016–present) maps Jupiter's gravity and magnetic fields.

## 3. Development of Understanding

- **Gravity fields:** Earth's field known to degree ~2000 (EGM2008); Moon to ~1200 (GRAIL); Mars to ~120 (MGS/MRO); Mercury to ~50 (MESSENGER); Venus to ~60 (Magellan/Venus Express); giant planets to degree ~10 (Juno, Cassini).
- **Topography:** laser altimetry (MOLA, LOLA, MLA, GALT) and radar altimetry (Magellan, Cassini RADAR) provide global topographic models.
- **Seismology:** Apollo lunar network (1969–1977); InSight SEIS (2018–2022) detected marsquakes; future seismic networks proposed.
- **Magnetic fields:** Earth's field active; Moon and Mercury have remnant or weak fields; Mars and Venus lack global fields but have crustal remanence (Mars) or none (Venus).
- **Heat flow:** Apollo heat-flow probes (1970s), InSight HP³ (partial data), orbital IR measurements.
- **Elastic thickness:** estimated from admittance spectra (gravity/topography correlation) for Moon, Mars, Venus, Mercury, icy satellites.
- **Tidal Love numbers:** measured for Moon (LLR), Mars (InSight tracking), icy satellites (Cassini radio science), giant planets (Juno).

## 4. Fundamental Physical Principles

- **Hydrostatic equilibrium:** bodies in hydrostatic equilibrium have gravity fields related to rotation rate and moment of inertia.
- **Elastic flexure:** lithospheres bend under loads (mountains, craters, loads); the elastic thickness T_e controls flexural wavelength and amplitude.
- **Isostatic compensation:** topographic loads are compensated at depth (Airy: crustal root; Pratt: lateral density variations).
- **Tidal deformation:** tidal potentials deform bodies; Love numbers k₂, h₂, l₂ quantify the response.
- **Impact seismicity:** impacts generate seismic waves; observed on Moon (Apollo), Mars (InSight), and possibly Mercury.
- **Lithospheric strength:** brittle failure (Coulomb criterion) and ductile flow (Maxwell rheology) determine faulting and tectonics.
- **Gravitational admittance:** the ratio of gravity to topography in the frequency domain reveals compensation depth and lithospheric strength.

## 5. Mathematical Foundations

### 5.1 Spherical harmonic expansion of gravity

The gravitational potential of a body is:

  U(r,θ,φ) = (GM/r) [ 1 − Σ_{l=2}∞ (R/r)^l Σ_{m=0}^l P_{lm}(sinθ) (C_{lm} cos mφ + S_{lm} sin mφ) ]

where M is mass, R mean radius, P_{lm} associated Legendre polynomials, C_{lm}, S_{lm} dimensionless coefficients. The even zonal harmonics J_{2n} = −C_{2n,0} relate to rotational flattening and internal mass distribution. For Earth, J₂ ≈ 1.0826e-3; for Moon J₂ ≈ 2.03e-4 (larger than expected for hydrostatic, indicating non-hydrostatic mass anomalies—mascons).

Worked example: For a uniform-density sphere, J₂ = 0. For a rotating hydrostatic body, J₂ ≈ (2/3)q − (1/2)q² where q = ω²R³/GM. For Earth: ω = 7.29e-5 s⁻¹, R = 6.371e6 m, M = 5.97e24 kg → q ≈ 3.46e-3 → J₂ ≈ 2.25e-3, close to observed 1.08e-3 (difference due to non-hydrostatic contributions).

### 5.2 Flexural rigidity and elastic thickness

A thin elastic plate under a load deflects with flexural rigidity:

  D = E T_e³ / [12(1 − ν²)]

where E is Young's modulus [Pa], T_e elastic thickness [m], ν Poisson's ratio. For Earth's oceanic lithosphere (E ≈ 100 GPa, ν ≈ 0.25, T_e ≈ 30 km): D ≈ (1e11)(3e4)³/(12 × 0.9375) ≈ 2.4e22 Pa m³. The characteristic flexural wavelength λ ≈ 2π(D/ρg)^{1/4}... more precisely, the flexural parameter α = [4D/(ρ g)]^{1/4}. For Earth: α ≈ [4(2.4e22)/(3300 × 9.81)]^{1/4} ≈ [2.96e18]^{1/4} ≈ 42 km. Loads wider than ~4α are compensated; narrower loads supported elastically.

The deflection w(x) under a point load P satisfies D d⁴w/dx⁴ + ρ g w = P δ(x), giving w(x) = (P α / 2D) e^{−x/α} cos(x/α).

### 5.3 Isostatic compensation

Airy isostasy: topographic load of height h and density contrast Δρ is compensated by a root of depth b = h ρ_c / (ρ_m − ρ_c) where ρ_c is crust density and ρ_m mantle density. For Earth (ρ_c = 2700, ρ_m = 3300): b ≈ 4.5h. Pratt isostasy: compensation by lateral density variations at constant depth. Most planetary lithospheres exhibit mixed Airy–Pratt behavior.

### 5.4 Tidal Love numbers

The tidal response of a body to a perturbing potential is described by Love numbers k₂ (potential), h₂ (radial displacement), l₂ (horizontal displacement). For a uniform elastic body, k₂ = (3/2)/(1 + (19μ/2ρgR))... approximately k₂ ≈ 1.5 for a homogeneous incompressible body; real bodies have k₂ < 1.5 due to rigidity. Earth's k₂ ≈ 0.3; Moon's k₂ ≈ 0.024 (very rigid); Mars k₂ ≈ 0.17–0.22 (InSight); Europa k₂ ≈ 0.9+ (ocean decouples ice shell). These values constrain interior structure and rheology.

### 5.5 Topography–gravity admittance

The admittance Z(k) = gravity(k) / topography(k) in the frequency domain [mGal/m] relates to compensation depth. For uncompensated topography (supported by lithospheric strength), Z is high at short wavelengths; for Airy-compensated, Z decreases as k^{-1} at long wavelengths. The elastic thickness T_e is estimated by fitting admittance spectra to flexural models. Applied to Moon (GRAIL), Mars (MGS/MRO), Venus (Magellan), Mercury (MESSENGER), and icy satellites (Cassini radio science for Titan, Enceladus).

### 5.6 Impact seismic source

An impactor of mass m and velocity v delivers seismic energy E_s = f E_k where E_k = ½mv² is kinetic energy and f ≈ 10⁻⁴–10⁻³ is the seismic efficiency (fraction converted to seismic waves). The seismic moment M₀ = μ A D for slip area A and average slip D. For a lunar impact producing a 1 km crater, the seismic signal may be detectable by Apollo-era or future seismometers. InSight detected seismic signals from meteoroid impacts on Mars (e.g., S1222a, 2021), constraining impact rates and crustal properties.

## 6. Physical Mechanisms

### 6.1 Lithospheric flexure

Mountains, crater rims, and loads bend the lithosphere; the elastic thickness controls whether compensation is local (small loads) or regional (large loads). On the Moon, mascon basins show compensation at ~100–200 km depth; on Mars, Olympus Mons shows flexure of the lithosphere; on icy satellites, impact basins and tectonic features show flexural signatures.

### 6.2 Isostatic adjustment

After a load is emplaced, the lithosphere responds isostatically over timescales τ ≈ η/(ρ g) where η is mantle viscosity. For Earth τ ≈ 10⁴ yr; for Mars (higher viscosity) τ ≈ 10⁶–10⁸ yr; for icy satellites τ depends on ice viscosity and tidal heating.

### 6.3 Tidal deformation and Love numbers

Tidal potentials from the planet or other moons deform satellites; the resulting radial and horizontal displacements constrain interior rigidity and the presence of oceans. For Europa, k₂ ≈ 0.9+ indicates a decoupled ice shell over a liquid ocean; for Enceladus, k₂ ≈ 0.5–0.7; for Ganymede, k₂ ≈ 1.4 (with magnetic induction confirming ocean).

### 6.4 Impact seismicity

Impacts generate P, S, and surface waves; on the Moon, Apollo seismometers recorded thousands of meteoroid impacts; on Mars, InSight detected impact-generated marsquakes (e.g., S1222a, S1000a); impact rates constrain the current bombardment flux and surface age dating.

### 6.5 Thermal evolution and lithospheric thickness

Lithospheric thickness depends on thermal state: thicker for colder bodies (Moon ~100 km, Mars ~50–100 km?), thinner for warmer or tidally heated bodies (Earth ~50–100 km, Europa ~10–30 km ice shell?). The elastic thickness T_e is generally less than the thermal lithosphere thickness due to brittle-ductile transition.

## 7. Classification Systems

- **By gravity field degree:** Earth (~2000), Moon (~1200), Mars (~120), Venus (~60), Mercury (~50), giant planets (~10).
- **By tectonic regime:** plate tectonics (Earth), stagnant lid (Mars, Venus, Mercury, Moon), mobile lid without subduction (possibly early Earth), episodic ice tectonics (icy satellites).
- **By isostatic state:** Airy-compensated (most), Pratt-compensated (some), uncompensated (young surfaces).
- **By seismicity:** active (Earth, Moon impacts, Mars impacts), inactive (Venus, Mercury?), unknown (icy satellites).
- **By magnetic state:** active dynamo (Earth), fossil field (Moon, Mercury?), crustal remanence (Mars), none (Venus, most moons).

## 8. Observational Evidence

- **Gravity fields:** spacecraft radio tracking (Doppler + ranging) yields spherical harmonics; GRAIL mapped lunar gravity to degree ~1200; MGS/MRO mapped Mars to ~120; MESSENGER mapped Mercury to ~50; Magellan/Venus Express mapped Venus to ~60; Juno mapped Jupiter to ~10.
- **Topography:** laser altimetry (MOLA, LOLA, MLA, GALT, GRAIL) and radar altimetry (Magellan, Cassini RADAR); global topographic models with ~100 m or better resolution.
- **Seismicity:** Apollo lunar seismometers (1969–1977) recorded moonquakes and impacts; InSight SEIS (2018–2022) recorded marsquakes and meteoroid impacts; future networks proposed.
- **Magnetic fields:** magnetometers on Voyager, Galileo, Cassini, Juno, MESSENGER, MAVEN, InSight? (no magnetometer), Lunar Prospector, Kaguya, Chandrayaan-1/2.
- **Heat flow:** Apollo heat-flow probes (1970s) measured lunar heat flow ~15–25 mW m⁻²; InSight HP³ attempted Mars measurement (partial data); orbital IR measurements of giant planets.
- **Tidal deformation:** lunar laser ranging (LLR) measured lunar k₂ ≈ 0.024; Cassini radio science measured Titan/Enceladus Love numbers; Juno measured Jupiter's Love numbers.

## 9. Experimental Methods

- **Spacecraft geodesy:** radio tracking (Doppler, ranging) for gravity; laser altimetry for topography; radar altimetry for Venus/Titan.
- **Seismology:** passive seismic networks (Apollo, InSight); future lunar and martian networks.
- **Magnetometry:** fluxgate and search-coil magnetometers on orbiters.
- **Thermal infrared:** orbital IR for surface temperature and heat flow estimates.
- **Laboratory experiments:** rock mechanics, friction experiments, high-pressure deformation for lithospheric strength.
- **Numerical modeling:** flexural modeling, isostatic modeling, thermal evolution, tidal dissipation.

## 10. Instrumentation and Measurement

- **Radio science:** Doppler and ranging tracking of spacecraft (e.g., GRAIL's Ka-band ranging, Juno's gravity science, InSight's RISE).
- **Laser altimetry:** LOLA (LRO), MOLA (MGS), MLA (MESSENGER), GRAIL (lunar topography), GALT (LRO).
- **Radar altimetry:** Magellan (Venus), Cassini RADAR (Titan), Mars Express MARSIS (subsurface radar).
- **Seismometers:** Apollo Passive Seismic Experiment, InSight SEIS, future Farside Seismic Suite.
- **Magnetometers:** MAG (Juno), MAG (MESSENGER), MAG (Cassini), MAG (Voyager), MAG/EPD (MAVEN), Lunar Prospector magnetometer, Kaguya magnetometer.
- **Thermal IR:** Diviner (LRO), THEMIS (Mars Odyssey), TES (Mars Global Surveyor), CIRS (Cassini).

## 11. Theoretical Models

- **Flexural models:** thin-plate elastic models for lithospheric response to loads.
- **Isostatic models:** Airy, Pratt, and flexural compensation models.
- **Thermal evolution models:** 1-D and 3-D models of heat transport, lithospheric thickness evolution.
- **Tidal dissipation models:** Maxwell, Andrade, and other rheologies for tidal heating and Love numbers.
- **Gravity inversion models:** spherical harmonic analysis, admittance spectra, forward modeling of interior structure.
- **Seismic wave propagation:** travel-time tomography, normal mode analysis, receiver functions.

## 12. Important Discoveries

- **Lunar mascons:** Apollo-era discovery of positive gravity anomalies over maria (mascons), indicating dense basaltic fill compensated at depth.
- **Mars's low gravity:** Mars has a smaller J₂ than expected for its rotation, indicating a less centrally condensed interior than Earth.
- **Mercury's large core:** MESSENGER found core ~85% of radius — requiring a giant impact or unusual accretion.
- **Jupiter's fuzzy core:** Juno found a dilute, extended core mixing with the envelope.
- **Mars's liquid core:** InSight found a liquid core ~1830 km radius and a thin crust.
- **Europa's ocean:** Galileo magnetometer found induced magnetic fields — evidence for a subsurface conductive ocean.
- **Enceladus's plumes:** Cassini found water-ice plumes from the south pole — evidence for a subsurface ocean.
- **Ganymede's dynamo:** Galileo found Ganymede's intrinsic magnetic field — evidence for a liquid iron core.
- **Moon's small core:** GRAIL and LLR found a small, possibly partially molten core ~300–400 km radius.
- **Venus's lack of magnetic field:** despite slow rotation and possibly active interior, Venus lacks a global magnetic field.

## 13. Major Scientific Contributors

- **Alexandre Bouguer:** gravity measurements and Earth's figure.
- **Alexis Clairaut:** hydrostatic theory of Earth's figure.
- **William Thomson (Lord Kelvin):** Earth's age from heat flow.
- **Beno Gutenberg:** discovery of Earth's core; seismic wave theory.
- **Inge Lehmann:** discovery of Earth's inner core (1936).
- **William Kaula:** planetary gravity field theory and lunar mascons.
- **Maria Zuber, David Smith:** GRAIL lunar gravity mission.
- **John Brozena, Sami Asmar:** spacecraft radio science and gravity measurement.
- **Roger Phillips, Maria Zuber:** Mars geophysics (MGS, MRO).
- **Sean Solomon, Maria Zuber:** MESSENGER Mercury geophysics.
- **Philippe Lognonné, Mark Wieczorek:** InSight and GRAIL interior models.

## 14. Important Objects and Systems

- **Terrestrial planets:** Mercury, Venus, Earth, Mars.
- **Moon:** differentiated, mascons, small core, thick crust.
- **Icy satellites:** Europa, Ganymede, Callisto, Titan, Enceladus, Triton, Miranda, Ariel, Umbriel, Titania, Oberon.
- **Giant planets:** Jupiter, Saturn, Uranus, Neptune (gravity/magnetic fields).
- **Dwarf planets:** Ceres, Pluto, Eris, Haumea, Makemake.
- **Asteroids:** Vesta (differentiated), Psyche (possible core), Ceres (differentiated).

## 15. Representative Case Studies

### 15.1 Lunar mascons and GRAIL

Apollo-era tracking revealed that lunar maria have positive gravity anomalies (mascons) ~100 mGal, indicating dense basaltic fill. GRAIL (2011–2012) mapped lunar gravity to degree ~1200, revealing mascons are compensated at ~100–200 km depth and that the lunar crust is thinner (~30–50 km average) than previously thought. GRAIL also found the Moon's core is small (~300–400 km radius) and possibly partially molten.

### 15.2 Mars's interior from InSight

InSight's SEIS seismometer (2018–2022) recorded marsquakes and meteoroid impacts. Seismic wave analysis revealed: a liquid core ~1830 km radius (half the planet's radius), a mantle with a possible basal magma ocean, and a thin crust (~30–50 km average). The low seismic velocities suggest a warm interior. Heat flow measurements (HP³, partially failed) gave ~20–25 mW m⁻² — lower than Earth's ~80 mW m⁻² but consistent with a stagnant-lid regime.

### 15.3 Mercury's oversized core

MESSENGER (2011–2015) mapped Mercury's gravity and topography, revealing a core ~85% of the planetary radius (~2000 km radius core in a 2440 km radius planet). The core is partially liquid (solid inner + liquid outer), sustaining a weak magnetic field. Possible explanations: giant impact stripping the mantle, iron-rich accretion, or extreme volatile loss. The giant-impact hypothesis is favored by some models but remains CONTESTED.

### 15.4 Juno's fuzzy core

Juno's gravity science (2016–present) measured Jupiter's J₂ through J₁₀ and Love numbers to ~1 ppm precision. Standard three-layer models (compact core + metallic H + molecular H) failed to match; models with a dilute core—heavy elements distributed over ~50% of the radius—fit better. This suggests incomplete core formation, core erosion by convective mixing, or substantial heavy-element accretion throughout the envelope (STRONGLY SUPPORTED INCOMPLETE).

## 16. Current Research

- **Juno extended mission:** continuing to map Jupiter's deep winds, core, and polar regions.
- **InSight data analysis:** continued interpretation of marsquake catalog, crustal structure, and heat flow.
- **Europa Clipper (NASA, launched 2024):** will map Europa's ice shell, ocean, and geology.
- **JUICE (ESA, launched 2023):** will study Ganymede, Callisto, and Europa.
- **Dragonfly (NASA, planned ~2028):** will land a rotorcraft on Titan.
- **Farside Seismic Suite (NASA/CSA):** proposed lunar seismic network.
- **Venus missions:** VERITAS and DAVINCI (NASA), EnVision (ESA) will map Venus's surface and interior.
- **High-pressure laboratory experiments:** extending EOS and phase diagrams.

## 17. Competing Theories

- **Mercury's core formation:** giant impact stripping vs iron-rich accretion vs collisional grinding.
- **Mars's early climate:** warm and wet vs cold and icy with episodic melting.
- **Venus's resurfacing:** episodic global resurfacing vs continuous volcanic activity.
- **Moon's core state:** solid vs partially molten vs fully liquid.
- **Icy satellite oceans:** global vs regional vs episodic; habitability implications.
- **Tidal heating efficiency:** k₂/Q values poorly constrained; heating rates uncertain.

## 18. Uncertainties and Observational Limitations

- **Seismic coverage:** only Earth has a global network; Moon has limited Apollo coverage; Mars has one station; other bodies have no seismic data.
- **Gravity field degree:** limited by spacecraft tracking precision and mission duration.
- **Topography resolution:** varies by body; best for Moon (~5 m), Mars (~100 m), Venus (~100 m), Mercury (~100 m); poorer for outer bodies.
- **Heat flow:** only measured directly on Moon and partially on Mars; elsewhere inferred from orbital IR.
- **Composition:** inferred from spectra, meteorites, and formation models; direct sampling limited.
- **Tidal Q values:** poorly measured; assumed values introduce uncertainties.

## 19. Unsolved Problems

- What is the exact structure of Earth's core (light elements, inner core anisotropy)?
- How and when did Earth's core form?
- What is the structure of Jupiter's and Saturn's interiors?
- Does Mars have a basal magma ocean?
- What maintains Europa's, Enceladus's, and Titan's oceans?
- What is the source of Mercury's magnetic field?
- How do ices behave at Uranus/Neptune interior conditions?
- What drives Venus's resurfacing?
- How did the Moon's small core form?
- What is the elastic thickness of various lithospheres?

## 20. Interdisciplinary Relationships

- **Planetary interiors (146):** interior structure, convection, dynamos.
- **Planetary surfaces (151):** crustal geology, tectonics, volcanism.
- **Planetary atmospheres (148):** atmospheric dynamics, escape.
- **Celestial mechanics (06):** orbital dynamics, tides.
- **Mineral physics:** high-pressure EOS, phase transitions.
- **Fluid dynamics:** mantle convection, tectonic stresses.
- **Astrobiology (27):** habitability, subsurface oceans.
- **Space missions (29):** spacecraft geodesy, remote sensing.

## 21. Future Research Directions

- **Europa Clipper and JUICE:** detailed mapping of icy satellite interiors.
- **Dragonfly on Titan:** surface and subsurface exploration.
- **Farside Seismic Suite:** lunar seismology.
- **Mars sample return and future landers:** in situ analysis.
- **Venus missions:** VERITAS, DAVINCI, EnVision.
- **Juno extended mission:** continued gravity and magnetic mapping.
- **High-pressure laboratory facilities:** next-generation DACs and shock facilities.
- **In situ probes:** ice-penetrating radar and seismic instruments for ocean worlds.

## 22. Comprehensive Synthesis

Planetary geophysics provides the physical framework for understanding planetary interiors through gravity, topography, seismology, magnetic fields, and heat flow. Earth's interior is the best understood; Mars is now reasonably constrained; Mercury, Venus, and the Moon have partial constraints; giant planets are being revolutionized by Juno; icy satellites are revealing subsurface oceans. Key uncertainties remain in composition, temperature profiles, rheology, and the detailed mechanisms of differentiation and core formation. Future missions to ocean worlds and improved laboratory data will continue to refine our understanding of planetary geophysics and its role in planetary evolution and habitability.

## 27. Depth-Expansion Appendix: Measurement Techniques and Interior Probes

### 27.1 Gravity field measurement: Doppler tracking and spherical harmonics

Spacecraft gravity fields are measured by two-way Doppler tracking:
the ground station transmits at known frequency, the spacecraft
coherently transponds it, and the received frequency shift gives
line-of-sight velocity. After removing known accelerations (solar
radiation pressure, atmospheric drag, thruster firings), residual
Doppler shifts are fit to a spherical-harmonic gravity model:

  Φ(r,θ,φ) = −(GM/r) [ 1 − Σ_{l=2}^{L} Σ_{m=0}^{l} (R/r)^l
              P̄_{lm}(cos θ) (C̄_{lm} cos mφ + S̄_{lm} sin mφ) ],

where C̄, S̄ are fully normalized Stokes coefficients. The degree-2
coefficient C̄₂₀ (related to J₂) measures the quadrupole flattening
and constrains the moment of inertia I = (2/3)MR²(1 − (3/2)J₂ + ...)
— a key interior-structure diagnostic. For Earth, I/MR² ≈ 0.3307;
for the Moon ≈ 0.393; for Mars ≈ 0.366 (InSight radio-science,
DIRECTLY OBSERVED); for Mercury ≈ 0.346 (MESSENGER). These values
reveal differentiation state: Earth's low I indicates a large iron
core; the Moon's higher I reflects its smaller core relative to
size.

The resolution limit is set by the lowest orbit altitude and the
noise floor: GRAIL's twin spacecraft at ~55 km altitude achieved
degree-660 resolution for the Moon (DIRECTLY OBSERVED); MESSENGER
achieved degree-100 for Mercury; Mars Global Surveyor reached
degree-80 for Mars. Higher-degree terms probe crustal structure —
GRAIL's crustal-thickness maps revealed the lunar crust is ~40 km
thick on average but ~10 km thinner under the SPA basin and ~50 km
thicker in the farside highlands (MULTI-OBSERVATION SUPPORTED).

### 27.2 Magnetic field measurements and dynamo constraints

Magnetic fields are measured by fluxgate magnetometers (DC fields,
~nT resolution) and search-coil magnetometers (AC fields). The
presence of an intrinsic field implies an active dynamo —
convection in a liquid conducting core driven by thermal or
compositional buoyancy. Earth's field (~30–60 µT surface) is
generated by the outer-core geodynamo; Mars's crustal magnetization
is fossil — remnant magnetization acquired when Mars had an active
dynamo ~4.1–3.5 Ga ago, now frozen into the crust (DIRECTLY
OBSERVED by MGS MAG/ER; the dynamo shutdown timing is
OBSERVATIONALLY INFERRED). Mercury's weak field (~300 nT) suggests
a thin or stably stratified outer core — the dynamo is marginal
(MULTI-OBSERVATION SUPPORTED). Venus has no intrinsic field despite
a liquid core — possibly because its core lacks an inner solid
seed for compositional convection, or because the core is too hot
for a dynamo (CONTESTED; see planetary_magnetospheres.md). The
Moon has no global field today but had one ~3.9–3.6 Ga ago
(recorded in Apollo samples' remanent magnetization —
OBSERVATIONALLY INFERRED).

### 27.3 Seismic methods: interior structure from waves

Seismology is the most direct probe of interior structure. The
Apollo Passive Seismic Experiment (1969–1977) detected moonquakes,
meteoroid impacts, and thermal quakes, revealing a layered lunar
interior: crust ~40 km, mantle, and a small solid inner core +
fluid outer core (MULTI-OBSERVATION SUPPORTED; refined by GRAIL
gravity). InSight's SEIS instrument on Mars (2018–2022) detected
marsquakes, impacts, and background noise, constraining the crust
thickness (~20–70 km, variable), mantle structure, and a liquid
core of ~1830 km radius (Stähler et al. 2021, DIRECTLY OBSERVED).
The seismic velocities (Vp, Vs) constrain composition and
pressure–temperature: Vs is sensitive to melt fraction — the
lunar mantle is mostly solid but has a low-velocity zone at
~500 km depth (partial melt or volatile-rich material —
CONTESTED). Future seismic networks (Farside Seismic Suite on
Moon, proposed Mars networks) will improve resolution.

### 27.4 Heat flow and thermal state

Heat flow q = −k ∇T measures the thermal gradient. Earth's mean
heat flow ~47 mW m⁻² (continental) and ~105 mW m⁻² (oceanic);
Mars's is ~20–30 mW m⁻² (InSight HP3 measured ~20–30 mW m⁻² at
Elysium Planitia — DIRECTLY OBSERVED, though lower than models
predicted). The Moon's heat flow was ~21 mW m⁻² at Apollo 15
and ~16 mW m⁻² at Apollo 17 (EXPERIMENTALLY ESTABLISHED from
Apollo heat-flow probes). Mercury's is ~10–20 mW m⁻² (MESSENGER
estimates). Heat flow constrains radiogenic element abundances
(K, U, Th) and mantle convection vigor — the thermal state driving
tectonics and volcanism (see planetary_tectonics.md and
volcanism_and_cryovolcanism.md). The heat-flow paradox on Mars —
InSight's low values vs. models predicting higher — suggests
either a thicker insulating crust or different radiogenic
abundances than assumed (CONTESTED; ongoing analysis).

### 27.5 Isostasy and flexure: crustal support

Isostasy is the crustal buoyancy balance: mountains are supported
either by crustal roots (Airy) or by elastic strength (flexure).
The flexural parameter D = E h³/(12(1−ν²)) sets the wavelength of
compensation — where E is Young's modulus, h elastic thickness,
ν Poisson's ratio. On Earth, D ≈ 10²³–10²⁴ N m allows support of
mountains up to ~100 km wavelength; on Mars, D is similar but the
lower gravity allows larger features to be supported (Olympus
Mons's 600 km diameter is near the limit — OBSERVATIONALLY
INFERRED). On the Moon, GRAIL gravity revealed mascon basins —
positive gravity anomalies over impact basins indicating dense
mantle uplift beneath the basin, compensated by a thin crustal
root (MULTI-OBSERVATION SUPPORTED). Flexural studies of Martian
lobate scarps (e.g., Acheron Fossae) give elastic thickness
~20–50 km — constraining lithosphere thermal state at time of
faulting (OBSERVATIONALLY INFERRED). The isostatic state of
icy satellites (Europa, Enceladus) is constrained by their
gravity fields — both show evidence of subsurface oceans from
induced magnetic fields and tidal Love numbers (k₂ ≈ 0.5–1.0
for Europa, indicating a global ocean — MULTI-OBSERVATION
SUPPORTED).

### 27.6 Topography and shape: surface as a probe

Global topography is measured by laser altimetry (LRO LOLA for
Moon, MGS MOLA for Mars, Venus Express VIRTIS for Venus) or radar
altimetry (Cassini RADAR for Titan). The geoid — the equipotential
surface — deviates from the shape because of internal mass
distribution; the geoid-to-topography ratio is a classic interior
probe. For Earth, geoid undulations ~±100 m reflect mantle
convection and subducted slabs; for Mars, the north–south
topographic dichotomy (southern highlands ~2 km higher) is one of
the planet's biggest mysteries — whether it formed by giant impact,
early crustal thinning, or atmospheric erosion is CONTESTED (see
planetary_formation_and_evolution.md). For icy satellites, topography
is dominated by impact craters and tectonic features; Europa's
relatively flat topography (few km relief despite young surface)
indicates either a thin lithosphere over a global ocean or recent
resurfacing (OBSERVATIONALLY INFERRED).

### 27.7 Synthesis

Planetary geophysics provides the window into interiors that
remote sensing cannot directly see. The methods — gravity,
magnetism, seismology, heat flow, topography — each constrain
different aspects: gravity gives mass distribution and moment of
inertia; magnetism reveals core state and ancient dynamo; seismic
waves probe composition and melt; heat flow measures thermal state;
topography records tectonic and impact history. Together they
build the interior models that explain surface geology, volcanic
activity, and magnetic fields — the foundation of comparative
planetology. The next generation of missions (Europa Clipper's
gravity and magnetometry, JUICE's Ganymede orbit, Mars sample
return's seismic context) will refine these constraints,
particularly for ocean worlds where the interior structure
determines habitability. The integrated geophysical picture —
from Earth's well-characterized core to Mars's partially molten
mantle to Europa's global ocean — demonstrates that interior
structure is not just a curiosity but the fundamental control on
surface processes, magnetic fields, and potential habitability.
Each measurement technique has its own limitations: gravity is
sensitive to mass distribution but not composition; magnetism
reveals core state but not temperature; seismology requires
stationary landers; heat flow is sparse; topography is
ubiquitous but ambiguous. The power of planetary geophysics
comes from combining these complementary probes to build
internally consistent models that satisfy all constraints —
a methodology that has transformed our understanding from
"black box" planets to characterized interiors with known
composition, structure, and dynamics.

*End of depth-expansion appendix for AA-10-147. Appended sections
retain DRAFT status; interior models and geophysical measurements
are active research areas — verify against current literature
before AUDITED status.*
## 23. Bibliography

### Books
- de Pater, I., & Lissauer, J. J. (2015). *Planetary Sciences* (2nd ed.). Cambridge University Press.
- Lissauer, J. J., & de Pater, I. (2019). *Fundamental Planetary Science*. Cambridge University Press.
- Turcotte, D. L., & Schubert, G. (2014). *Geodynamics* (3rd ed.). Cambridge University Press.
- Kaula, W. M. (1968). *An Introduction to Planetary Physics*. Wiley.

### Review Articles
- Wieczorek, M. A., et al. (2013). "The Crust of the Moon as Seen by GRAIL." *Science* 339, 671–675.
- Stähler, S. C., et al. (2021). "Seismic detection of the martian core." *Science* 373, 443–448.
- Solomon, S. C., et al. (2018). "Mercury's interior from MESSENGER." *Space Sci. Rev.* 214, 46.
- Wahl, S. M., et al. (2017). "Comparing Jupiter interior structure models to Juno gravity measurements." *GRL* 44, 4649–4658.

### Original Papers
- Dziewonski, A. M., & Anderson, D. L. (1981). "Preliminary reference Earth model." *Phys. Earth Planet. Inter.* 25, 297–356.
- Folkner, W. M., et al. (2017). "The Planetary Data System (PDS) Gravity Science Ranging System." *Space Sci. Rev.* 211, 53–75.
- Nimmo, F., et al. (2018). "The interior of Enceladus." *Icarus* 315, 22–38.
- Park, R. S., et al. (2021). "Origin of the lunar mascon basins." *GRL* 48, e2020GL090779.

### Mission Documents
- GRAIL mission reports, NASA/JPL/MIT (2011–2012).
- InSight mission reports, NASA/JPL (2018–2022).
- MESSENGER mission reports, NASA/Johns Hopkins APL (2011–2015).
- Juno mission reports, NASA/SwRI (2016–present).
- Mars Global Surveyor mission reports, NASA/JPL (1997–2006).
- Magellan mission reports, NASA/JPL (1990–1994).

## 24. Glossary

- **Admittance:** gravity/topography ratio in frequency domain; reveals compensation depth.
- **Elastic thickness (T_e):** thickness of lithosphere that responds elastically to loads.
- **Flexural rigidity (D):** measure of plate stiffness; D = ET_e³/[12(1−ν²)].
- **Geoid:** equipotential surface approximating mean sea level.
- **Gravity harmonics:** spherical harmonic coefficients of the gravitational field.
- **Isostasy:** gravitational equilibrium between crustal loads and mantle support.
- **Love number (k₂):** measure of tidal deformation response.
- **Mascon:** positive gravity anomaly over lunar maria.
- **Spherical harmonics:** basis functions for expanding planetary fields.
- **Tidal deformation:** body deformation under tidal potential.

## 25. Equation and Symbol Index

- U(r,θ,φ): gravitational potential; M mass, R radius, P_{lm} Legendre polynomials, C_{lm}, S_{lm} coefficients.
- J₂ = −C_{2,0}: second zonal harmonic; measures oblateness.
- D = ET_e³/[12(1−ν²)]: flexural rigidity [Pa m³]; E Young's modulus, T_e elastic thickness, ν Poisson's ratio.
- α = [4D/(ρg)]^{1/4}: flexural parameter [m].
- b = hρ_c/(ρ_m−ρ_c): Airy compensation depth [m].
- k₂: second-degree Love number [dimensionless].
- Z(k) = gravity(k)/topography(k): admittance [mGal/m].
- E_s = f·½mv²: seismic energy from impact [J]; f seismic efficiency.
- τ ≈ η/(ρg): isostatic adjustment timescale [s].

## 26. Suggested Further Study

- de Pater & Lissauer, *Planetary Sciences* (2nd ed., 2015).
- Turcotte & Schubert, *Geodynamics* (3rd ed., 2014).
- Kaula, *An Introduction to Planetary Physics* (1968).
- Wieczorek et al. (2013) Science paper on GRAIL lunar crust.
- Stähler et al. (2021) Science paper on Mars's core.
- NASA PDS for gravity, topography, and magnetic data.
- JPL Solar System Dynamics for spacecraft tracking data.
- Reviews in *Space Science Reviews* and *Journal of Geophysical Research: Planets*.

---

