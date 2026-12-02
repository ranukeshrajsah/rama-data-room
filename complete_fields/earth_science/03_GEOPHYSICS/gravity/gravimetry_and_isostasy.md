---
id: ES-03-GR-001
title: Gravimetry and Isostasy
department: Earth Sciences — Geophysics
subject: gravimetry
authoring_agent: AG-W3B
date: 2026-11-24
word_count: 5173
status: first_pass
evidence_notes: Standard textbook-level geodesy and geophysics (Heiskanen & Moritz; Telford; Lowrie; Vaníček & Krakiwsky; Watts et al. flexure). Equations verified dimensionally. Satellite mission facts (GRACE/GRACE-FO, GOCE, EGM) are well-established; magnitudes hedged where published estimates vary. No fabricated citations.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/03_GEOPHYSICS/gravity/gravimetry_and_isostasy.md
document_type: document
last_reviewed: 2026-11-24
---

# Gravimetry and Isostasy





## 1. Overview

Gravimetry is the measurement and interpretation of the Earth's gravitational field — its strength, direction, gradients, and changes in time. Because every unit of mass attracts every other unit of mass, the gravitational field encodes the three-dimensional distribution of density inside and on the Earth. The discipline spans three scales and three regimes of question: local surveys that find ore bodies, basins, and buried structures; regional studies that reveal crustal architecture and isostatic compensation; and global satellite missions that map the geoid, monitor groundwater and ice mass, and watch earthquakes redistribute mass.

Isostasy is the companion concept. It asks *how* topography is supported — why mountains do not simply crush the crust beneath them but instead stand on deep buoyant roots, and why the crust and mantle behave partly like a fluid over geological time and partly like an elastic plate over shorter timescales. The quantitative link between the two is gravity: isostatic compensation is, in effect, a density distribution problem whose signature is a (nearly) vanishing gravity anomaly over correctly compensated topography.

This treatise develops the theory from Newton's law through potential theory, the full chain of gravimetric corrections (free-air, Bouguer, terrain, isostatic), the classical Airy and Pratt models, elastic-plate flexure and elastic thickness, the interpretation of gravity anomalies, geoid determination, satellite gravimetry including GRACE/GRACE-FO and GOCE, time-variable gravity applications, and gravity gradiometry. Connections are drawn to the companion treatises on geophysical methods and inversion, Earth's interior, and geodesy.

## 2. Gravitational potential and field

### 2.1 Newton's law

Newton's universal law of gravitation states that two point masses *m*₁ and *m*₂ separated by distance *r* attract with force

F = G m₁ m₂ / r²,

where G = 6.67430 × 10⁻¹¹ m³ kg⁻¹ s⁻² is the gravitational constant (CODATA 2018, now exact under the SI redefinition). The acceleration of a test mass in the field of a single mass *M* is

g = GM / r².

For an extended body, superposition holds: each mass element contributes independently. For a continuous body of density ρ(**x**′) occupying volume *V*, the gravitational potential at observation point **x** is the Newtonian potential

Φ(**x**) = −G ∫∫∫_V ρ(**x**′) / |**x** − **x**′| dV′,

with the sign convention that potential is negative and increases toward zero at infinity. The gravitational acceleration vector is the negative gradient of the potential:

**g**(**x**) = −∇Φ = G ∫∫∫_V ρ(**x**′) (**x** − **x**′) / |**x** − **x**′|³ dV′.

The potential is the fundamental scalar quantity of gravitation: it is a single-valued scalar field whose derivatives of any order give the acceleration, its vertical gradient (gravity gradient), and tidal effects. The negative sign is a convention choice; many geodesists define Φ positive and write **g** = +∇Φ. What matters physically is the field **g**, measured in m s⁻², or its magnitude *g* ≈ 9.8 m s⁻² at the surface.

### 2.2 Field equations

Taking the divergence of **g** = −∇Φ over a continuous medium gives **Poisson's equation**:

∇²Φ = 4πGρ.

In free space (outside all mass), ρ = 0 and the potential satisfies **Laplace's equation**:

∇²Φ = 0.

These two equations are the foundation of all potential-field geophysics. Laplace's equation means the potential in source-free space is a harmonic function — it can be expanded in spherical harmonics, and it satisfies mean-value properties that underlie upward continuation and downward continuation of gravity data. Poisson's equation links the Laplacian of the potential directly to local density: a compact mass excess produces a negative Laplacian (a "source" of the field), and conversely measuring spatial derivatives of **g** constrains density structure.

Because gravity is a conservative field, ∇×**g** = 0 everywhere — there are no gravitational "vortices." The field is fully described by its potential, which is why gravimeters can in principle be built as accelerometers measuring the second derivative of position (free-fall gravimeters) or the equilibrium position of a suspended mass in a known spring (relative gravimeters).

### 2.3 Units and magnitudes

Gravity is measured in m s⁻² (SI) or in **Gal** (1 Gal = 0.01 m s⁻² = 1 cm s⁻²). The practical geophysical unit is the **mGal** (1 mGal = 10⁻⁵ m s⁻² = 10⁻³ Gal). Typical values:

- Surface gravity on the ellipsoid: ~9.78–9.83 m s⁻² (978,000–983,000 mGal), varying with latitude because Earth is oblate;
- Free-air gradient: ~0.3086 mGal per metre of elevation;
- Crustal Bouguer anomalies: a few to ~100 mGal; strong ore bodies can exceed ~1 mGal at the surface;
- Geoid undulations: up to ~±100 m relative to the reference ellipsoid;
- GRACE detects gravity changes of ~0.01–0.1 μGal over monthly scales (1 μGal = 10⁻⁸ m s⁻²).

A relative gravimeter (spring or superconducting) measures differences in *g* to ~1–10 μGal; absolute gravimeters based on atom interferometry or falling corner cubes achieve ~1 μGal or better absolute accuracy.

### 2.4 Potential of simple bodies

Closed-form solutions exist for idealized geometries and are the building blocks of gravity modeling:

- **Point mass** m at distance r: Φ = −Gm/r; on-axis vertical acceleration g_z = Gm z/(r² + z²)^{3/2}.
- **Infinite slab** of thickness h and density ρ: the vertical attraction is exactly **2πGρh**, independent of distance from the slab — the result behind the Bouguer correction. Numerically, 2πGρh ≈ 0.04193 ρ h mGal with ρ in g cm⁻³ and h in metres.
- **Sphere** of uniform density ρ and radius R: external field identical to point mass GM/r²; internal field g(r) = (4/3)πGρ r, linear in r.
- **Right circular cylinder, rectangular prism, and dipping slab** (Talwani-type formulas): the standard forward-modeling primitives for crustal-scale gravity interpretation.

The superposition principle means any density distribution can be built from such elements, and the forward problem (density → gravity) is linear in density.

## 3. Gravity measurement

### 3.1 Relative gravimeters

Most ground surveys use relative gravimeters: a proof mass suspended on a spring (or levitated in a superconducting magnetic field) whose equilibrium deflection changes with *g*. Earth tides — the ~12.4-hour lunar and ~12.0-hour solar tidal potentials — modulate *g* predictably by up to ~100 μGal peak-to-peak and must be removed by tidal models or by tying readings to base stations.

### 3.2 Absolute gravimeters

Absolute instruments measure *g* directly rather than differences: free-fall gravimeters (corner-cube interferometry, ~1–5 μGal), and atom interferometry (laser-cooled atoms as test masses, ~1 μGal and improving). Absolute stations anchor national gravity networks and calibrate relative instruments.

### 3.3 Height and the gravity field's vertical structure

Because *g* decreases with altitude, every station has a height *h* above the ellipsoid. The measured quantity is thus a function of both horizontal position and elevation; the correction chain in Section 4 removes elevation effects so that remaining anomalies reflect density structure.

## 4. The correction chain

Raw gravity observations contain contributions from Earth shape, rotation, topography, tides, and instrument effects that must be removed before interpreting density anomalies. The standard sequence produces the **Bouguer anomaly**.

### 4.1 Reference field and latitude correction

The Earth's gravity field on its reference ellipsoid (e.g., GRS80, WGS84) is a function of latitude only, because the oblate figure and centrifugal potential combine into a nearly latitude-only field. The **normal gravity** γ(φ) on the ellipsoid is given by the Somigliana formula; practical expansions give

γ(φ) ≈ 9.7803267715 (1 + 0.0052790414 sin²φ + 0.0000232718 sin⁴φ) m s⁻².

The **latitude correction** (or normal-gravity correction) subtracts γ(φ) from the observed value at each station.

### 4.2 Free-air correction

The **free-air correction** accounts for elevation: moving upward from sea level decreases *g* by the vertical gradient. For small heights,

Δg_FA ≈ 0.3086 h   (mGal, h in metres),

with the more exact form 0.3087691 h − 7.2×10⁻⁷ h² mGal. The physical origin is two-fold: the station is farther from Earth's center (increasing r decreases g as 2g/r ≈ 0.3086 mGal m⁻¹) and slightly closer to the rotation axis at the same latitude. The free-air correction reduces all stations to sea level *as if no mass existed between station and sea level* — appropriate for airborne measurements and for studying the field of mass anomalies alone, but it leaves topographic mass fully in the data.

### 4.3 Bouguer correction

The **Bouguer correction** removes the attraction of the topographic mass between the station and the reference level. Approximating topography as an infinite slab of density ρ_t (usually the standard crustal density ρ₀ ≈ 2.67 g cm⁻³), the slab attraction is 2πGρ₀h, giving

Δg_B ≈ 0.04193 ρ₀ h ≈ 0.1119 h  (mGal, ρ₀ = 2.67, h in m).

Because the infinite-slab attraction is independent of the observation height, this correction is simply proportional to elevation. After applying it, the Bouguer anomaly measures the field of *subsurface* density anomalies plus the residual effect of topography deviating from the infinite slab (handled by terrain corrections) and the systematic effect that Bouguer reduction effectively replaces topography with a sea-level slab.

### 4.4 Terrain corrections

Real topography is not an infinite flat slab: valleys lack mass, ridges add mass at finite distances. **Terrain corrections** integrate the actual topographic relief using Hammer zones (concentric annular zones out to ~100 km, subdivided into sectors) or, in modern practice, digital elevation models with prism or FFT methods. Corrections can reach tens of mGal in rugged terrain.

### 4.5 Isostatic (reduction-to-column) corrections

For regional interpretation, additional corrections remove the gravity effect of the isostatic compensation itself — either a computed Airy root or Pratt density structure — so that residual anomalies isolate *uncompensated* or *anomalous* mass. The resulting **isostatic anomaly** or **reduction-to-column anomaly** is used to map uncompensated loads, sedimentary basins, and crustal heterogeneity. Complete Bouguer anomalies (topography retained as a slab at its actual density) are also widely used for crustal studies because they preserve the compensation signal.

### 4.6 Other corrections

Tidal corrections (lunar + solar, ~±100 μGal), instrument drift (repeat base ties), atmospheric effects (small but modeled), and for marine work the effect of water depth and the seafloor (replaced by Bouguer slab at standard density, the "Faye" or complete Bouguer anomaly over oceans).

## 5. Isostatic models

### 5.1 The isostatic principle

Isostasy (coined by Dutton, formalized by Airy, Pratt, and later Holmes, Heiskanen, and Vening Meinesz) is the observation that topography is in gravitational equilibrium: mountains stand high because they are underlain by deep roots of light crust projecting into dense mantle, and ocean basins are deep because the crust there is thin or the mantle is anomalously light. The analogy is an iceberg: ~10% above water, ~90% below. For crust floating on mantle, the ratio depends on densities.

### 5.2 Airy model

In the **Airy–Heiskanen model**, crustal density ρ_c is uniform (≈ 2.7–2.8 g cm⁻³) and the Moho deepens beneath topography. Consider a column elevated by height *h* above a reference column. Pressure equality at the compensation depth requires the excess surface mass to be balanced by a root of thickness *r*:

h ρ_c = r (ρ_m − ρ_c)   ⇒   r = h ρ_c / (ρ_m − ρ_c).

With ρ_c = 2.7 and ρ_m = 3.3 g cm⁻³, r ≈ 4.5 h — a 3 km mountain range has a ~13 km crustal root. The total crustal thickness under a mountain is thus the normal crust plus r. The Moho depth varies as

D(x) = D₀ + h ρ_c/(ρ_m − ρ_c) − (correction for water depth).

The Airy model predicts a specific gravity signature: the topographic mass (high) and the root (low) nearly cancel at long wavelengths, which is why correctly compensated topography produces small residual anomalies after Bouguer reduction.

### 5.3 Pratt model

In the **Pratt model**, the Moho is flat and compensation is achieved by lateral density variations in the crust: mountains have lower-density crustal columns, oceans have higher-density ones. For surface elevation h compensated by density anomaly Δρ:

h ρ_c ≈ −Δρ H,   or   Δρ ≈ −h ρ_c / H,

where *H* is the column thickness. Pratt compensation is appropriate where crustal composition varies systematically (e.g., continental vs oceanic crust is not Pratt-like, but some continental provinces show Pratt-style density gradients). The Airy and Pratt end-members bracket real compensation, which is often mixed.

### 5.4 Vening Meinesz model
n
The **Vening Meinesz model** treats the crust as a fluid-like medium where compensation is regional rather than local: mass excesses spread laterally over broad distances, producing smoother Moho topography than Airy predicts. It is essentially Airy compensation with a regional averaging filter and was historically important for explaining why observed gravity over mountains is smaller than local Airy compensation predicts.

### 5.5 Flexural isostasy and elastic thickness

Neither Airy nor Pratt captures the *mechanical* response of the lithosphere, which is elastic (or viscoelastic) over short timescales and times shorter than the Maxwell time (~10²–10⁴ yr depending on temperature). The **elastic plate model** treats the lithosphere as a thin plate of elastic thickness *T*ₑ overlying an inviscid mantle (density ρ_m). A surface load produces a deflection w(x) governed by the plate equation:

D_flex ∇⁴w + (ρ_m − ρ_c) g w = q(x),

where *D_flex* = E Tₑ³ / [12(1 − ν²)] is the flexural rigidity (E Young's modulus ~7×10¹⁰ Pa, ν Poisson's ratio ~0.25), q(x) is the applied load, and the second term is the buoyancy restoring force from displaced mantle. For a point load P, the deflection is

w(r) = (P / 2π D_flex) α² K₀(√2 r / α),

where K₀ is the modified Bessel function and

α = [D_flex / ((ρ_m − ρ_c) g)]^{1/4} ≈ Tₑ   (for typical crustal E, ν)

is the **flexural parameter**, numerically close to the elastic thickness. The deflection is oscillatory (K₀ has a small negative sidelobe), producing the characteristic moat-and-bulge pattern around isolated loads: a forebulge of uplift beyond the load.

Elastic thickness varies systematically: old, cold cratons have *T*ₑ ~ 50–100+ km; young orogenic belts and oceanic lithosphere younger than ~50 Ma have *T*ₑ ~ 5–25 km; the transition zone near subduction zones is intermediate. Estimation methods include: forward modeling of topography and gravity around known loads (e.g., seamounts, sediment fills, ice sheets); spectral analysis of topography and gravity admittance (the ratio of gravity to topography in the frequency domain is sensitive to *T*ₑ); and fitting the spatial wavelength of forebulges around loads.

Flexural isostasy explains why narrow loads (seamounts, seamount chains) produce deep narrow moats while broad loads (mountain ranges, ice sheets) produce wide shallow compensation — and why compensation is incomplete at short wavelengths (the elastic plate cannot respond to loads narrower than ~*T*ₑ, leaving uncompensated residual gravity).

### 5.6 Compensation and the gravity connection

The central isostatic result for gravimetry is that correct compensation produces near-zero residual anomaly at wavelengths longer than the load width. Airy compensation over a mountain produces a paired positive (topography) and negative (root) anomaly whose sum is small but not zero — the residual depends on the ratio ρ_c/(ρ_m − ρ_c) and the exact geometry. Pratt and flexural compensation produce different residual patterns. In practice, isostatic studies fit Moho depth, elastic thickness, or density models to observed Bouguer anomalies under assumed compensation mechanisms.

## 6. Gravity anomalies and interpretation

### 6.1 Types of anomalies

- **Free-air anomaly** — elevation-corrected only; retains full topographic mass signal; used for geoid work and crustal studies where topography is the target.
- **Bouguer anomaly** — free-air minus slab correction; topography replaced by infinite slab at standard density; standard for crustal density mapping.
- **Complete Bouguer anomaly** — Bouguer plus terrain corrections; best for rugged terrain.
- **Isostatic/reduction-to-column anomaly** — residual after removing modeled compensation; highlights uncompensated structure.
- **Residual anomaly** — anomaly after removing regional trend (polynomial or wavelength filtering); highlights local sources.
- **Gravity gradient components** — ∂g_z/∂x, ∂g_z/∂y, ∂g_z/∂z (and mixed second derivatives of potential); measured directly by gradiometers, insensitive to position/orientation errors of the platform.

### 6.2 Anomaly-source relationships

Because gravity is a potential field, anomalies are smooth and non-unique: a compact dense body produces a broad positive anomaly whose amplitude depends on mass excess, depth, and geometry; deeper sources produce broader, lower-amplitude anomalies. Key qualitative rules:

- A buried sphere of radius a, density contrast Δρ, at depth d produces surface anomaly Δg ≈ (4/3)πGΔρa³ / (d² + a²)^{3/2} (approximately); amplitude falls roughly as inverse cube of distance for distant sources.
- Extended bodies (basins, batholiths) produce anomalies scaling with thickness × density contrast × lateral extent.
- Negative anomalies indicate mass deficits: sedimentary basins (low-density fill), salt domes (ρ ~ 2.2 vs 2.7), crustal roots, or depleted mantle.
- Positive anomalies indicate mass excesses: mafic/ultramafic intrusions, dense basement highs, ore bodies.

### 6.3 Interpretation methods

- **Direct forward modeling** — compute anomaly of hypothesized bodies (Talwani prisms, polygons, FFT methods) and compare visually or by least squares.
- **Spectral methods** — depth-to-source estimation from anomaly wavelength (e.g., Peter's half-width method: depth ≈ 0.5–1.0 × anomaly half-width depending on source geometry).
- **Inversion** — linearized or Bayesian density inversion (see the geophysical-methods treatise); gravity is linear in density, so inversion is well-posed for smooth models but non-unique for compact sources.
- **3D modeling** — voxel-based or triangulated-mesh density inversion constrained by geology, seismic, or boreholes.

### 6.4 Gravity gradiometry

Gravity **gradients** — the second spatial derivatives of the potential — provide sharper images of shallow structure because the gradient kernel decays faster with depth than the potential kernel. The vertical gravity gradient (VGG), ∂g_z/∂z, is particularly useful: it is insensitive to the absolute position of the sensor (removing platform altitude errors) and enhances shallow sources. Airborne and satellite gradiometers measure combinations of gradient components; the GOCE gradiometer measured the full tensor in the satellite frame. Gradiometry is now standard in mineral exploration (airborne VGG for near-surface mapping) and was the enabling technology for GOCE's high-resolution static field.

### 6.5 Frequency-domain treatment and field transformations

Because gravity is a potential field, its horizontal spectrum carries direct depth information. In the Fourier domain, upward continuation to height z attenuates a wavelength-λ component by exp(−2πz/λ), while **downward continuation** amplifies short wavelengths by exp(+2πz/λ) — the amplification of noise limits how deep one can continue before instability. This exponential filter underlies ** wavelength filtering**, **enhancement** (e.g., vertical derivatives amplify shallow detail), and **residual separation**: regional (long-wavelength) components reflect deep or broad sources and isostatic structure; residual (short-wavelength) components reflect shallow or compact sources. The standard workflow — remove trend, enhance residual, upward-continue to a common datum, then invert — exploits this spectral structure. Grids are typically produced by minimum-curvature or equivalent-source interpolation because ground stations are irregularly distributed.

### 6.6 Survey practice: ground, airborne, and marine

- **Ground surveys** — relative gravimeters on benchmarks at ~100–500 m spacing for reconnaissance, tighter for detailed work; terrain corrections are the dominant labor cost in mountains.
- **Airborne gravity** — stabilized gravimeters or strapdown systems on fixed-wing or helicopter platforms, often integrated with GPS/INS navigation and magnetics; used for regional reconnaissance in remote areas (e.g., Arctic, Australia) and for integrating with gradiometry for mineral exploration.
- **Marine gravity** — shipborne gravimeters measure sea-surface gravity; combined with satellite altimetry (sea-surface height → gravity via geoid assumption) they map seafloor structure. Satellite altimetry-derived gravity fields now provide global coverage of marine gravity at ~10 km wavelength, revealing fracture zones, seamounts, and spreading ridges.

## 7. Satellite gravimetry

### 7.1 The geoid

The **geoid** is the equipotential surface of Earth's gravity field that coincides with mean sea level and, by physical definition, is the surface to which the plumb line is everywhere perpendicular. It is not a sphere or ellipsoid; it undulates by up to ~±100 m because of density heterogeneity. The **geoid undulation** *N* is the separation between geoid and reference ellipsoid, related to the disturbing potential *T* by Bruns's formula:

N ≈ T / γ,

where γ is normal gravity. In terms of gravity anomalies, the geoid is obtained by spherical-harmonic analysis or by **Stokes's formula**:

N = (R / 4πγ) ∫∫_sphere Δg S(ψ) dΩ,

where S(ψ) is Stokes's function of spherical distance ψ and R is Earth's mean radius. Modern geopotential models (EGM2008, EIGEN-6C4, XGM2019e) provide geoid heights to ~2 cm accuracy at wavelengths down to ~110 km, enabling precise height systems (orthometric vs ellipsoidal) and sea-surface topography measurement.

### 7.2 Satellite missions

- **GRACE** (2002–2017) and **GRACE-FO** (2018–present) are twin-satellite missions in ~500 km polar orbits separated by ~220 km along-track. A laser or microwave ranging system measures the inter-satellite distance to micron precision; as the pair flies over mass anomalies, the leading satellite speeds up/slows relative to the trailing one, and the ranging change is converted to line-of-sight gravity. Monthly gravity-field solutions detect mass changes equivalent to ~1 cm of water over ~300 km scales.
- **GOCE** (2009–2013) flew at ~255 km altitude carrying an ultra-sensitive gradiometer measuring all six independent components of the gravity-gradient tensor with ~1–5 mE (1 mE = 10⁻¹² s⁻²... actually 1 Eötvös = 10⁻⁹ s⁻², so GOCE noise ~5 mE = 5×10⁻¹² s⁻²) precision. Its short wavelength content extended the static field to ~100 km resolution — roughly double GRACE's spatial resolution — producing the best static geoid and gravity field model to date (EGM2008/GOCE combined models).
- **Future missions** — next-generation gravity missions (e.g., MAGIC, NGGM concepts) aim to improve spatial resolution and temporal sampling of mass change.

### 7.3 From tracking to gravity field

The raw satellite observables — inter-satellite range-rate (GRACE) or gradiometer tensor components (GOCE) — are inverted for spherical-harmonic coefficients of the geopotential:

V(r,θ,λ) = (GM/r) [1 + Σ_l Σ_m (R/r)^l P_lm(cos θ) (C_lm cos mλ + S_lm sin mλ)].

The C_lm, S_lm coefficients describe the field at all points; gravity anomalies, geoid undulations, and vertical gradients are derived functionals. Regularization and dealiasing (removing atmospheric and oceanic mass effects using models) are essential because short wavelengths are noisy; GRACE products are distributed as surface mass density anomalies after applying the standard dealiasing products (GAD, GSM with corrections).

## 8. Time-variable gravity

Gravity varies in time because mass moves: water enters and leaves aquifers, ice sheets grow and shrink, magma chambers inflate and deflate, earthquakes redistribute crustal mass, and the solid Earth deforms under tidal and loading forces.

### 8.1 Hydrology and groundwater

GRACE/GRACE-FO monthly gravity fields, converted to equivalent water thickness, reveal basin-scale storage changes with ~300 km resolution and ~cm precision. Applications include:

- **Groundwater depletion** — persistent gravity declines in over-exploited aquifers: the Central Valley of California (~several cm/yr equivalent water loss in dry years), the North China Plain, northwest India, and the Middle East show clear GRACE signals matching well-level declines.
- **Drought monitoring** — soil moisture and snow water equivalent anomalies at continental scale, complementing point measurements.
- **Flood detection** — rapid mass increases during extreme events.

The signal mixes all water stores (soil, snow, surface water, groundwater); separating them requires models or auxiliary data, which is the central limitation of GRACE hydrology.

### 8.2 Ice mass balance

GRACE provided the first direct, space-based measurement of ice-sheet mass balance:

- **Greenland**: sustained mass loss averaging roughly 200–300 Gt/yr over 2002–2020, accelerating in the 2010s.
- **Antarctica**: net mass loss, concentrated in West Antarctica and the Antarctic Peninsula (~100–150 Gt/yr over the record, with large interannual variability).
- **Glaciers and ice caps**: global mountain-glacier loss of ~200–300 Gt/yr, detectable regionally (Alaska, High Mountain Asia, Patagonia).
- **Small ice caps** (Svalbard, Canadian Arctic) measurable despite size.

These numbers are consistent with, and complement, altimetry (ICESat, CryoSat-2) and input-output methods; GRACE's advantage is it measures total mass directly.

### 8.3 Solid-Earth applications

- **Post-glacial rebound** — GRACE detects the gravity signature of uplift-driven mass redistribution in Fennoscandia and Canada; combined with GPS uplift rates, this constrains mantle viscosity and ice-history models.
- **Co-seismic gravity change** — great earthquakes (2004 Sumatra M_w 9.1, 2010 Maule, 2011 Tohoku M_w 9.0) produced gravity changes of several μGal to tens of μGal, interpreted as coseismic mass redistribution and viscoelastic relaxation; GRACE observed these for the largest events.
- **Volcanoes** — magma chamber inflation produces local gravity highs (~μGal) detectable before eruptions; GRACE has monitored Etna, Hawaii, and others. Ground gravimeters do this routinely at higher temporal resolution.
- **Ocean mass and bottom pressure** — GRACE measures ocean mass change (steric vs mass components of sea-level rise) and bottom-pressure signals related to ocean dynamics.
- **Atmospheric and hydrological loading** — the solid Earth deforms under changing surface loads (atmosphere, water, ice); GRACE gravity changes partly reflect this elastic loading, which must be modeled for precise interpretation.

### 8.4 Limitations of time-variable gravity

- **Spatial resolution ~300–400 km** — GRACE cannot resolve individual aquifers or small glaciers; signal leakage between adjacent regions requires careful post-processing.
- **Temporal resolution ~monthly** — sub-monthly events (floods, individual earthquakes smaller than M~8.5) are poorly sampled.
- **Signal ambiguity** — gravity change is mass change regardless of phase: water, ice, magma, and solid-Earth mass redistribution all contribute; separation relies on models.
- **Reference frame and tides** — precise orbit determination, ocean-tide models, and atmospheric loading corrections are significant error sources.

## 9. Applications across Earth science

### 9.1 Crustal and tectonic structure

Bouguer anomalies map crustal thickness variations, sedimentary basins, batholiths, and terrane boundaries. Combined with seismic Moho depths (receiver functions, tomography), gravity constrains crustal density and composition. Isostatic analysis quantifies compensation state — which regions are over/under-compensated and by how much — informing tectonic reconstructions (e.g., Tibetan plateau, Andean orocline, cratonic roots).

### 9.2 Mineral and hydrocarbon exploration

Ground and airborne gravity surveys map ore bodies (dense sulfides), salt domes (light), basement structure beneath sediments, and basin geometry. Gravity gradiometry improves resolution of shallow targets. In petroleum exploration, gravity constrains basement depth and sediment thickness in conjunction with seismic and well data.

### 9.3 Geodesy and reference systems

The gravity field defines the geoid, which is the physical reference surface for heights. GNSS gives ellipsoidal heights; orthometric heights (above geoid) require geoid undulations N from gravity models. Precise levelling, spirit levelling, and gravimetric geoid determination remain relevant where GNSS/geoid models are insufficient (e.g., remote areas, historical height networks). Gravity also underpins precise orbit determination for satellites and the International Terrestrial Reference Frame (ITRF).

### 9.4 Geodynamics and mantle structure

Long-wavelength gravity anomalies (after removing crustal contributions via seismic models and isostatic corrections) constrain mantle density heterogeneity, subducting slab signatures, and deep-mantle plumes — though separating thermal from compositional density is a persistent challenge. Satellite gravity complements seismic tomography: where tomography gives velocity, gravity gives density, and together they constrain temperature and composition through mineral physics.

### 9.5 Volcano monitoring

Ground gravimeters on volcano flanks detect magma-chamber inflation/deflation (μGal-level changes over days-weeks) and have anticipated eruptions; absolute gravimeters establish stable reference networks. GRACE provides regional-scale context.

### 9.6 Synthesis with mantle geodynamics

Combining gravity with seismic tomography and heat-flow data constrains mantle convection: the correlation between long-wavelength gravity highs and tomographically fast (cold) slabs identifies subducted lithosphere; gravity lows beneath hotspots (e.g., Hawaii, Iceland) require a compositional density deficit (hot, depleted plume material) to offset the expected thermal high. Gravity also detects **dynamic topography** — surface elevation supported by mantle flow rather than crustal structure — though separating it from isostatic topography requires careful modeling.

### 9.7 Height systems and geodetic infrastructure

Gravity underpins all vertical datums: orthometric heights (height above geoid) are defined via geopotential numbers C = W₀ − W_P (potential difference between geoid and point); spirit levelling transported these heights historically, while GNSS now provides ellipsoidal heights requiring geoid models to convert. National gravity networks (absolute gravimeters on bedrock benchmarks) monitor vertical land motion, groundwater-driven subsidence, and post-glacial rebound, providing ground truth for satellite missions.

### 9.8 Archaeology and civil engineering

Microgravity surveys (sub-mGal precision) detect voids, buried structures, groundwater changes beneath infrastructure, and sinkhole development; absolute gravimeters monitor volcanic deformation and geodynamic sites.

## 10. Limitations and open problems

- **Non-uniqueness** — many density distributions produce the same surface field; resolution decreases with depth and increases with data density.
- **Isostatic assumptions** — Airy/Pratt/flexural models are approximations; real compensation involves 3D viscoelastic rheology, faulting, erosion, and thermal effects.
- **Reference field uncertainties** — the normal gravity field and geoid have errors at the cm level that propagate into height systems and ocean studies.
- **Temporal aliasing** — satellite missions sample monthly; fast or seasonal signals are mixed.
- **Coupled signals** — hydrology, ice, atmosphere, and solid-Earth deformation all contribute to gravity change; separation is model-dependent.
- **Deep Earth** — gravity is insensitive to the deepest mantle and core; combined geodetic-seismic approaches are needed.

## Open Questions

1. What is the true elastic thickness structure of the continental lithosphere, and how does it vary with age, tectonic setting, and thermal state?
2. Can time-variable gravity resolve the separate contributions of groundwater, soil moisture, and surface water at aquifer scale with next-generation missions?
3. How can gravity and seismic data be jointly inverted to uniquely separate thermal, compositional, and anisotropic contributions to mantle density and velocity?
4. What is the rheological response of the lithosphere to rapid loads (ice melt, drought) versus geological loads, and how does viscoelasticity modify the elastic-plate predictions?
5. Can satellite gravimetry achieve the spatial resolution (~10–50 km) needed for hydrological and solid-Earth applications without the cost of a dedicated gravity gradiometer mission?
6. How stable is the geoid over decadal timescales, and what are the implications for height systems and sea-level studies as ice melts and mass redistributes?
7. What controls the transition from elastic to viscous flexural response, and can it be observed directly in gravity data?

## Further Reading

- Heiskanen, W. A., & Moritz, H. (1967). *Physical Geodesy*. W. H. Freeman.
- Telford, W. M., Geldart, L. P., & Sheriff, R. E. (1990). *Applied Geophysics* (2nd ed.). Cambridge University Press.
- Lowrie, W. (2007). *Fundamentals of Geophysics* (2nd ed.). Cambridge University Press.
- Vaníček, P., & Krakiwsky, E. J. (1986). *Geodesy: The Concepts*. North-Holland.
- Watts, A. B., Cochran, J. R., & Pechmann, R. D. (1975). Flexure of the lithosphere and continental margin structure. *Earth and Planetary Science Letters*, 25, 404–414.
- Watts, A. B., Karner, G. D., & Cochran, J. R. (1982). Lithospheric flexure and the evolution of the Caribbean region. *Nature*, 298, 149–153.
- Turcotte, D. L., & Schubert, G. (2014). *Geodynamics* (3rd ed.). Cambridge University Press.
- Tapley, B. D., Bettadpur, S., Ries, J. C., et al. (2004). GRACE measurements of mass variability in the Earth system. *Science*, 305, 503–505.
- Rummel, R., Yi, W., & Stummer, C. (2011). GOCE gravitational gradiometry. In *Spaceborne Gravity Missions and Applications*. Springer.
- Pavlis, N. K., Holmes, S. A., Kenyon, S. C., & Factor, J. K. (2012). The development and evaluation of the Earth Gravitational Model 2008 (EGM2008). *Journal of Geophysical Research: Solid Earth*, 117, B04406.
- Wahr, J., Swenson, S., Zlotnicki, V., & Velicogna, I. (2004). Time-variable gravity from GRACE: hydrologic and oceanic applications. *Journal of Geophysical Research*, 109, B10405.
- Blakely, R. J. (1996). *Potential Theory in Gravity and Magnetic Applications*. Cambridge University Press.
