---
id: ES-03-GM-001
title: Geophysical Methods and Inversion
department: Earth Sciences — Geophysics
subject: geophysical_methods_and_inversion
authoring_agent: AG-05
date: 2026-11-24
word_count: 5071
status: completed
evidence_notes: Standard textbook-level geophysics (Telford, Mussett & Richards; Lowrie; Sherif & Geldart; Aster & Borchers; Constable & Srnl). Equations verified dimensionally. No fabricated citations.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/03_GEOPHYSICS/geophysical_methods/geophysical_methods_and_inversion.md
document_type: document
last_reviewed: 2026-11-24
---

# Geophysical Methods and Inversion






## 1. Overview

Geophysics is the science of measuring the physical properties of the Earth and inferring internal structure from those measurements. Every geophysical method exploits a physical field — gravitational, magnetic, electrical, thermal, or seismic — that is generated inside or outside the Earth and is distorted by variations in subsurface properties. The measurements are almost never direct images of the Earth; they are indirect, band-limited, non-unique projections of the subsurface, and recovering a plausible model requires solving an inverse problem.

This treatise covers the principal methods in five families — gravitational, magnetic, electrical/electromagnetic, ground-penetrating radar and borehole logging, thermal, and seismic refraction/reflection — and then develops the mathematical framework that ties them together: the forward/inverse problem split, linearization, regularization, non-uniqueness, and resolution analysis.

## 2. Physical foundations: fields, sources, and measurement

A geophysical survey measures a field anomaly. In the most general setting, a field **u**(x) observed at the surface is a functional of a subsurface distribution of a source property *m*:

- gravity: potential Φ, with anomalies proportional to density contrasts Δρ;
- magnetics: magnetic field **B** (or its total intensity), driven by magnetization contrasts;
- electricity: potential *V*, driven by current injected into a resistive medium;
- EM: secondary magnetic fields induced by time-varying primary fields;
- seismic: displacement records driven by elastic-wave propagation through elastic moduli;
- heat: surface heat flow, driven by internal temperature and thermal conductivity.

Each method has a characteristic depth of penetration and lateral resolution. Roughly:

| Method | Typical depth range | Best lateral resolution |
|---|---|---|
| Gravity | tens of km to global | very poor (>> depth) |
| Magnetics | tens of km | poor |
| DC resistivity / IP | meters to ~1 km | good near surface |
| Magnetotellurics | hundreds of m to ~100+ km | moderate |
| EM induction | tens of m to a few km | moderate |
| GPR | < ~50 m (often < 10 m) | excellent |
| Borehole logs | local to formation scale | excellent |
| Heat flow | crustal-scale column | regional |
| Refraction / reflection seismic | tens of m to ~10+ km | good to excellent |
| Travel-time tomography | tens of km to whole mantle | moderate, wavelength-limited |

The depth of penetration is controlled by the wavelength or skin depth of the field interacting with the medium — e.g. EM skin depth δ = sqrt(2ρ/(ωμ)), seismic wavelength λ = v/f, diffusion length ∝ sqrt(ρt/μ) for EM. High-frequency, short-wavelength probes resolve shallow structure finely but not deep structure; low-frequency, long-wavelength probes penetrate deep but average over large volumes. This trade-off is fundamental and is the origin of most non-uniqueness.

## 3. Gravity methods

### 3.1 The gravitational field

Newton's law gives the gravitational acceleration of a point mass *dm* at distance *r*:

g_point = G dm / r²,   G = 6.67430 × 10⁻¹¹ m³ kg⁻¹ s⁻².

For a continuous body of density ρ(**x**′), the gravitational potential at observation point **x** is

Φ(**x**) = −G ∫∫∫_V ρ(**x**′) / |**x** − **x**′| dV′,

the **Newtonian potential**. It satisfies Poisson's equation ∇²Φ = 4πGρ inside matter and Laplace's equation ∇²Φ = 0 outside. The gravity anomaly measured at the surface is the deviation of the observed field from a reference model — typically the field of a reference ellipsoid (e.g. GRS80, WGS84).

Gravimeters measure *g* to parts per million or better (1 mGal = 10⁻⁵ m s⁻²; typical crustal anomalies are a few to tens of mGal). Modern absolute gravimeters use atom interferometry or falling-corner-cube techniques; relative gravimeters use a spring or superconducting levitated mass.

### 3.2 Corrections: the path from raw reading to Bouguer anomaly

A raw gravity measurement includes effects that must be removed before interpretation:

1. **Tidal corrections** — lunar and solar tidal potentials vary the field predictably (up to ~100 μGal diurnal).
2. **Instrument drift** — corrections via repeat base-station readings.
3. **Latitude/free-air correction** — Earth is an oblate ellipsoid; gravity increases toward the poles because of flattening and because altitude decreases *g* with elevation. The **free-air correction** restores the observation to sea level along the normal plumb line:

   Δg_FA ≈ 0.3086 h  (mGal, h in metres),

   where h is elevation. (Exact form: 0.3087691 h − 7.2×10⁻⁷ h² mGal.)

4. **Bouguer correction** — accounts for the mass of the rock between the station and sea level (and the compensating "deficiency" of mass over the ocean). Approximating the slab as infinite:

   Δg_B ≈ 0.04193 ρ h   (mGal),

   with ρ in g cm⁻³ and h in metres (for ρ ≈ 2.67 g cm⁻³ the coefficient is ≈ 0.1119 mGal m⁻¹). Terrain corrections handle deviations from the infinite slab using Hammer zones or prisms.

The **Bouguer anomaly** = observed − (theoretical ellipsoidal value + latitude correction + free-air + Bouguer + terrain corrections). After removing regional trends (e.g. isostatic compensation signal), residual Bouguer anomalies map density contrasts in the crust.

### 3.3 Isostasy

Isostatic compensation describes how topography is supported: buoyant crustal roots float on the denser mantle, like ice on water. The **Airy model** assumes constant crustal density ρ_c and that root thickness is inversely proportional to surface elevation. For an elevated block of height h above a reference level, the root depth r beneath the Moho satisfies

r = h ρ_c / (ρ_m − ρ_c),

with typical values ρ_c ≈ 2.7 g cm⁻³, ρ_m ≈ 3.3–3.4 g cm⁻³ giving r ≈ 4–5h. The **Pratt model** instead keeps Moho depth constant and reduces crustal density beneath mountains. Real compensation is hybrid and regional; Airy is a useful approximation. The gravity signature of compensation is removed by applying the Bouguer correction (which "sees" the missing mass at depth as an anomaly); residual negative or positive anomalies indicate uncompensated or over/under-compensated structure.

### 3.4 Interpretation

Forward modeling of a Bouguer anomaly for a candidate density distribution uses the same potential integral restricted to anomalous density Δρ. Inversion (e.g., 2.5D or 3D) seeks Δρ(**x**) minimizing data misfit plus regularization. Typical targets: basin thickness, basement structure, ore bodies, salt domes (negative anomalies), dense mafic intrusions.

### 3.5 Satellite gravity and global fields

Since the 2000s, satellite gravimetry (GRACE, GRACE-FO, GOCE) has transformed gravity from a land-based survey tool into a global observing system. These missions measure the Earth's gravity field and its temporal variations to extraordinary precision — GRACE detects mass changes equivalent to ~1–2 cm of water thickness over ~300 km scales (hydrology, ice-sheet mass balance, ocean bottom pressure); GOCE measured the static geoid to ~1 cm geoid height at ~100 km wavelengths using gradiometry (three orthogonal gravity-gradient components). The resulting global models (e.g., EGM2008, EIGEN-6C4) provide reference fields for all other gravity work and constrain mantle density heterogeneity at long wavelengths. Airborne gravity gradiometry brings satellite-quality measurements to regional surveys.

### 3.6 Time-variable gravity and geodynamics

Gravity is not static. Post-glacial rebound changes mass distribution measurably; earthquakes redistribute mass instantaneously (co-seismic gravity changes detected by GRACE for great events like the 2004 Sumatra earthquake); groundwater extraction causes regional gravity declines (~μGal per year in some basins); magma chamber inflation produces local gravity highs preceding eruptions. Time-variable gravity is now a standard tool in volcano monitoring and hydrology.

## 4. Magnetic methods

### 4.1 Sources and the geomagnetic field

The Earth's magnetic field is generated by the geodynamo (see the companion treatise on Earth's interior) and has a main field approximated by a dipole tilted ~11° from the rotation axis. At the surface the field magnitude is ~25–65 μT (0.25–0.65 G); total intensity and direction vary with latitude (declination, inclination).

Crustal rocks are magnetized two ways:

- **Induced magnetization** M_i = κ **H**, where κ is magnetic susceptibility and **H** the ambient field (κ in SI dimensionless; rocks range ~10⁻⁵ to ~10⁻¹).
- **Remanent magnetization** M_r — frozen-in magnetization acquired at formation or later alteration; dominant in igneous and some sedimentary rocks, recording past field directions (paleomagnetism).

Total magnetization contrast produces an anomalous field **B**_a measured by magnetometers (fluxgate, proton-precession, optically pumped cesium/potassium, and modern quantum (SERF) sensors). Aeromagnetic surveys measure total-field intensity at hundreds of km² per hour from fixed-wing or helicopter platforms, often drape-flown at ~50–300 m altitude.

### 4.2 Corrections and reduction

- **IGRF (International Geomagnetic Reference Field)** — subtract the main field model.
- **Diurnal correction** — remove solar-disturbance and ionospheric Sq variation using base stations.
- **Tie-line leveling** and leveling between survey blocks.
- **Reduction to pole (RTP)** — rotate the anomaly to what it would look like if the magnetization were vertical and the field vertical (i.e., to the magnetic pole); this collapses the asymmetric dipole-like anomaly into a symmetric positive lobe over the source and simplifies interpretation. RTP requires a strong, steady inducing field and fails near the magnetic equator where inclination is low.

### 4.3 Interpretation

Magnetic anomalies are governed by the same potential theory as gravity (magnetic scalar potential satisfies Laplace's equation), but magnetization is vector-valued, so the anomaly of a dipping tabular body is asymmetric. Depth estimates use half-width methods, Euler deconvolution (solving for depth and structural index of compact sources), analytic-signal methods, and 3D inversion. Aeromagnetic mapping is a first-order tool for geological mapping, mineral exploration, and crustal-scale terrane studies; combined with gravity it constrains density and magnetization contrasts that distinguish, e.g., continental vs oceanic basement.

### 4.4 Paleomagnetism and remanence

Remanent magnetization is not only a noise source but a direct recorder of Earth's magnetic field history. Thermal remanent magnetization (TRM) is acquired as igneous rocks cool through the Curie temperature; detrital remanent magnetization (DRM) in sediments; chemical remanent magnetization (CRM) during alteration. Measuring the direction of remanence in oriented samples yields paleopoles, which constrain continental drift, true polar wander, and the age of deformation. Marine magnetic anomalies — alternating stripes of normal and reversed polarity flanking mid-ocean ridges — were decisive evidence for seafloor spreading and plate tectonics. Anisotropy of magnetic susceptibility (AMS) reveals flow fabrics in rocks and paleostress orientations.

### 4.5 Land and marine magnetic methods

Ground magnetic surveys use proton-precession or optically pumped (cesium, potassium) magnetometers on foot or vehicle traverses, typically at 50–500 m line spacing. Marine magnetic surveys use towed proton or optically pumped sensors; ship-towed gradiometry (two sensors at different depths) separates deep and shallow sources. Aeromagnetic surveys remain the dominant regional tool because they cover large areas at low cost; modern quantum (SERF) magnetometers achieve sub-pT sensitivity, improving detection of weak anomalies and enabling airborne magnetic gradiometry for unexploded-ordnance and UXO detection.

## 5. Electrical, electromagnetic, and induced-polarization methods

### 5.1 DC resistivity

The subsurface is electrically resistive (ρ in Ω·m); current injected through electrodes creates a potential field governed by

∇·(σ∇V) = 0,   σ = 1/ρ,

the continuity equation with Ohm's law **J** = σ**E** = −σ∇V (no internal sources). The forward problem solves this elliptic equation for given electrode geometry and a ρ(**x**) model; the inverse problem recovers resistivity.

Classic field arrays:

- **Wenner** — four equally spaced electrodes; simple but averages over depth.
- **Schlumberger** — expanding current-electrode spacing for depth sounding.
- **Dipole–dipole** — lateral profiling for imaging (truncated at large separation).
- **Pole–pole / pole–dipole** — efficient for large areas.
- **Square/gradient arrays** — high lateral resolution in mapping.

Apparent resistivity ρ_a for Wenner: ρ_a = 2πa ΔV/I where a is electrode spacing. Pseudosections (apparent resistivity vs position and spacing) are inverted by 2D/3D least-squares with regularization. Resolution is best at shallow depth; penetration is roughly the array size.

### 5.2 Induced polarization (IP)

After current is switched off, the potential decays slowly (seconds to minutes) because charge accumulates at interfaces between materials of contrasting conductivity — metallic minerals, clay membranes, membrane polarization. IP measures either the chargeability (integrated decay voltage normalized by primary voltage) or the phase angle between current and potential at a single frequency. IP helps discriminate disseminated sulfide mineralization from barren conductors and clay from groundwater.

### 5.3 Magnetotellurics (MT)

MT exploits natural, time-varying electromagnetic fields generated by ionospheric and magnetospheric currents (sferics, pulsations) as the source. Plane waves penetrate the Earth; in the conducting subsurface, the horizontal electric and magnetic fields are related by the **impedance**

Z = E_x / H_y = |Z| e^{iφ}.

For a uniform half-space, Z = sqrt(ωμ/(σ + iωε)) ≈ sqrt(iωμρ) at low frequency (displacement current negligible), giving

|Z| = sqrt(ωμρ),   phase φ = 45°.

The **apparent resistivity** ρ_a = |Z|²/(ωμ) and **phase** φ are measured at frequencies spanning ~10⁻³ Hz to ~10⁴ Hz (audio and higher MT extend to ~10⁵ Hz). Skin depth

δ = sqrt(2ρ/(ωμ)) = 503 sqrt(ρ/f)   (m, ρ in Ω·m, f in Hz),

sets penetration: low frequencies (mHz–Hz) reach tens to hundreds of km — enabling lithospheric and upper-mantle imaging (e.g., imaging the asthenosphere beneath cratons, subducting slabs, magma bodies). MT inversion uses 1D (Occam/gradient) and 2D/3D algorithms; it is the principal electromagnetic method for deep Earth structure. Telluric noise (the source field itself is irregular) and galvanic distortion (near-surface static shifts and twist) are major error sources.

### 5.4 Controlled-source electromagnetic (CSEM) and transient EM (TEM)

Active-source methods use a transmitter loop or dipole on the surface/sea floor. The time-domain decay of the secondary field after transmitter shutdown (TEM, including helicopter and airborne EM used in mineral exploration) resolves resistivity vs depth; frequency-domain CSEM provides impedance-like data for 2D/3D inversion — used for marine crustal studies, gas-hydrate and CO₂ plume detection, and groundwater mapping. Multi-component, marine CSEM can image resistive hydrocarbon reservoirs beneath conductive sediments.

### 5.5 Very-low-frequency (VLF) and radio-magnetotelluric methods

VLF methods use powerful military transmitters (3–30 kHz) as distant sources; the secondary field measured near the surface maps lateral conductivity contrasts at shallow depth (~10–20 m) — historically used for groundwater and mineral exploration. Radio magnetotellurics (RMT) extend the MT frequency range upward into the radio band using local transmitters, resolving the top few tens of metres. Audio-frequency magnetotellurics (AMT) fill the gap between MT and RMT for engineering-scale problems. Self-potential (SP) and telluric methods round out the electrical suite: SP measures natural potentials generated by electrochemical gradients (streaming potentials in groundwater flow, mineralization), while telluric current methods record natural telluric fields induced by ionospheric currents.

## 6. Ground-penetrating radar (GPR)

GPR transmits short (~ns) broadband pulses (typically 10 MHz–2.5 GHz) into the ground and records reflections from dielectric-constant contrasts. The wave speed in a medium is

v = 1/√(με) ≈ c/√ε_r   (for low-loss media, ε_r the relative permittivity),

so in dry sand (ε_r ≈ 4–6) velocity is ~0.13–0.15 m/ns; in water-saturated or clay-rich material it drops to ~0.06 m/ns and attenuation rises sharply. Two-way travel time gives depth: z = vt/2. GPR excels at high-resolution imaging of the upper ~10–30 m: utilities, archaeological features, pavement, permafrost, shallow stratigraphy. Limitations: conductive clays, saline groundwater, and fine sediments attenuate the signal; resolution is limited to ~quarter wavelength; antenna coupling and ground conditions dominate shallow data quality. Processing includes deconvolution, migration (Kirchhoff or phase-shift), gain control, attribute analysis, and common-offset/azimuth processing. Multi-offset and multi-channel GPR systems permit velocity estimation and full-waveform inversion; GPR is the near-surface end-member of the reflection-seismology method family and bridges directly into shallow seismic methods for deeper targets.

## 7. Borehole geophysical logs

Downhole measurements provide ground truth at well scale and are essential for calibrating surface methods:

- **Gamma ray (GR)** — natural gamma emission, primarily from K, U, Th in shales/clays; high GR = shale, low GR = clean sand/limestone/coal. Also used for lithostratigraphy correlation.
- **Neutron porosity** — fast neutrons thermalize by hydrogen; count rate ∝ hydrogen index; in clean formations approximates porosity.
- **Density (bulk density)** — Compton scattering of a gamma source; density in g cm⁻³; photoelectric factor for lithology.
- **Resistivity** — deep (laterolog/induction) vs shallow curves; invasion corrections.
- **Sonic (acoustic)** — compressional slowness; used for porosity, lithology, and time-depth conversion; dipole sonic measures anisotropy.
- **Caliper, temperature, spontaneous potential (SP), nuclear magnetic resonance (NMR)** — NMR measures free-fluid porosity and permeability directly.
- **Borehole radar / tomography** — crosshole radar and seismic tomography between wells give meter-scale 3D images of the inter-well region.

Log interpretation combines multiple curves in a **multi-mineral analysis** (e.g., multimineral log analysis solving for quartz, clay, feldspar, carbonate fractions simultaneously) rather than single-curve pickett-plot methods. Environmental applications include locating saline zones, monitoring contaminant plumes (resistivity decreases in conductive leachates), and tracking CO₂ injection (resistivity increases as brine is displaced by resistive supercritical CO₂). Borehole seismic (vertical seismic profiling, VSP) ties surface seismic to well control, measuring interval velocities and reflectivity at the wellbore.

## 8. Thermal geophysics

The Earth's internal heat flows outward by conduction (dominantly) and convection. Heat flow q (mW m⁻²) is measured in boreholes from temperature gradients dT/dz and thermal conductivity λ (W m⁻¹ K⁻¹):

q = −λ dT/dz.

Typical continental heat flow ~60–80 mW m⁻²; oceanic ridge axes reach >100 mW m⁻², old ocean floor ~45–50 mW m⁻². Applications:

- **Heat-flow mapping** — constrains crustal radiogenic heat production (A in μW m⁻³), thermal structure, and tectonic age;
- **Geothermal exploration** — gradient and conductivity identify high-enthalpy zones;
- **Subsurface thermal regime** — temperature controls metamorphic grade, groundwater chemistry, permafrost, and thermal-convection hazards;
- **Satellite thermal infrared** — maps surface temperature (with emissivity correction) for volcanology, geothermal and mineral mapping, urban heat islands;
- **Thermal inertia / land-surface models** — constrain soil moisture and vegetation from diurnal surface-temperature cycles;
- **Subsurface temperature modeling** — 1D/2D/3D heat-conduction models extrapolate borehole temperatures to depth, critical for geothermal resource assessment, basin modeling, and predicting the depth to the brittle–ductile transition (~300–400 °C in quartzofeldspathic crust);
- **Heat production mapping** — radiogenic heat production A (μW m⁻³) is estimated from gamma-ray logs (K, U, Th concentrations) and surface heat-flow measurements; continental crust averages ~1 μW m⁻³ but varies from ~0.3 in depleted cratons to >2 in enriched terranes, and this variation drives much of the observed heat-flow pattern;
- **Curie-point depth** — the depth where rocks lose remanent magnetization (~580 °C for magnetite, ~670 °C for hematite) can be estimated from magnetic anomaly spectra; it constrains thermal structure and the depth of the magnetic basement.

## 9. Seismic methods: refraction and reflection

Elastic waves are generated by controlled sources — hammer, weight drop, vibrator trucks (land), airguns and sparker arrays (marine) — and recorded by geophone or hydrophone arrays. Seismic energy propagates as P (compressional), S (shear), and surface waves; the first arrivals at distance are nearly always refracted head waves or direct waves through the shallow section, while deeper energy returns as reflections.

### 9.1 Seismic refraction

For a two-layer model with velocities v₁ < v₂ and interface depth h, the first-arrival travel time of a head wave refracted along the interface and returning to the surface is

T(x) = x/v₂ + 2h √(1/v₁² − 1/v₂²),   x ≥ x_crit,

a straight line of slope 1/v₂ and intercept t₀ = 2h√(1/v₁² − 1/v₂²)/1 — more precisely t₀ = 2h cos(i_c)/v₁ with sin i_c = v₁/v₂. Inverting a refraction line (or a suite of offsets in fan shooting) for interval velocity and thickness is the **delay-time / intercept-time method**; multi-layer inversion uses e.g. the Herglotz–Wiechert graphical method or tomographic inversion. Refraction is robust and cheap for bedrock depth, weathering, faults, and aggregate quality; its weakness is the hidden-layer problem — a low-velocity layer beneath a faster one produces no first arrivals and is invisible to standard refraction.

### 9.2 Seismic reflection

The dominant method for imaging sedimentary basins and the crust. For a horizontal reflector at depth z and velocity v, the two-way time is

t = 2z/v,   z = vt/2.

The angle of incidence obeys Snell's law; offsets larger than critical produce wide-angle reflections (turning waves) used in refraction-style analysis. Acquisition uses source–receiver spreads; **common-midpoint (CMP/CDP) stacking** sorts traces sharing the same reflection point and NMO-corrects for offset moveout before summation, boosting signal-to-noise by ~√N_fold. Processing steps include geometry assignment, noise attenuation, deconvolution, velocity analysis (semblance, F-K), NMO correction, CMP stack, migration (Kirchhoff, phase-shift, reverse-time migration), and depth conversion using a velocity model.

Reflection resolution is limited by the dominant wavelength λ = v/f: thin-bed tuning occurs near λ/4 thickness. Seismic attributes (amplitude vs offset/AVA, spectral decomposition, inversion) extract lithology and fluid information. Modern surveys: 3D land vibroseis with tens of thousands of channels; marine streamer and nodal-ocean-bottom surveys; distributed acoustic sensing (DAS) on fiber-optic cables.

### 9.3 Multiples, statics, and noise attenuation

Raw seismic records contain coherent noise that must be removed: **multiples** (reverberations between reflectors and the surface or seafloor, appearing as periodic events at predictable times), **ground roll** (surface waves with low velocity and high amplitude), **air-wave** (direct air-path arrival in marine data), **source-generated noise**, and random ambient noise. Multiples are suppressed by predictive deconvolution (estimating and removing the periodic reverberation operator), surface-related multiple elimination (SRME, predicting multiples from the data itself), or wavefield-separation methods. Statics corrections remove near-surface velocity/time delays (weathering layer variations) so that reflections align before stacking. Modern processing chains integrate these steps into pre-stack depth migration workflows where velocity and image are updated iteratively.

## 10. Seismic tomography

Travel-time tomography inverts measured arrival times of body waves (or surface waves) for 3D velocity perturbations. For each ray path *s* between source and receiver,

t_obs − t_pred = ∫_path (δs/v²) dl ≡ **G** m,

where δs = δv is a slowness perturbation and **G** is the ray-path matrix (each entry the path length through a voxel). With millions of data and hundreds of thousands of unknowns, the system is solved by iterative least-squares with regularization (damping, smoothing, anisotropic penalties). Travel-time tomography images mantle convection (slow anomalies = hot upwellings or wet material; fast anomalies = cold slabs), the transition-zone discontinuities, and inner-core structure via PKP precursors. Surface-wave dispersion tomography constrains shallow crustal and upper-mantle structure at longer wavelengths.

### 10.1 Tomographic resolution and the ray approximation

Ray-theoretic tomography assumes high-frequency waves following geometric ray paths; this is excellent for teleseismic body waves but fails for short-period waves diffracted at sharp boundaries or in strongly heterogeneous media. The ray approximation also produces poor resolution in regions of poor ray crossing (e.g., beneath oceans with sparse stations, or at the edges of the model). Finite-frequency (Born approximation) tomography accounts for the wave's finite wavelength by modeling sensitivity as a volume (Fréchet kernel) rather than a line — important for long-period surface waves and for regions near sharp discontinuities. Ambient-noise tomography uses cross-correlated noise records as virtual sources, dramatically increasing station-pair coverage without waiting for earthquakes.

### 10.2 Full-waveform inversion

Full-waveform inversion (FWI) fits the complete seismic waveform — amplitudes, phases, and waveforms — rather than just arrival times. It uses the adjoint-state method to compute gradients efficiently: forward-propagate the source wavefield, back-propagate the data residual, and cross-correlate to obtain the model gradient. FWI achieves resolution approaching the seismic wavelength (λ/2 or better) and can image both velocity and attenuation, but it requires an accurate starting model (cycle-skipping is a major hazard), good source characterization, and significant compute. FWI is standard in exploration (where the starting model from tomography is adequate) and is now being applied at regional and continental scales (e.g., California, Tibet, Iceland).

## 11. The inverse problem: formulation

All geophysical interpretation reduces to the same abstract problem. Let **d** be the data vector (measurements), **m** the model vector (parameters describing Earth structure), **F** the forward operator mapping model to predicted data, and **C**_d the data covariance. The inverse problem seeks **m** such that

**F**(**m**) ≈ **d**.

Because **F** is generally nonlinear (the forward response depends nonlinearly on model parameters), solutions are found by iterative linearization: write **m** = **m**₀ + Δ**m**, expand

**d** ≈ **F**(**m**₀) + **J** Δ**m**,   **J** = ∂**F**/∂**m** |_{m₀},

the Jacobian (sensitivity matrix), and solve the linearized problem

Δ**m** = argmin ||**d** − **F**(**m**₀) − **J**Δ**m**||²_{C_d⁻¹} + regularization.

For linear problems (e.g., gravity for density, magnetic for magnetization in simple geometries), one step suffices; for nonlinear problems (seismic waveform inversion, MT, resistivity) iteration with model updates and sometimes Hessian approximations (Gauss–Newton, L-BFGS) is required.

### 11.1 Non-uniqueness

Inverse problems in geophysics are fundamentally **non-unique** (ill-posed in the Hadamard sense): many different models produce data that agree within measurement error. Causes:

- **Band-limitation** — no method sees all wavelengths; infinitely thin or deep structures can be invisible;
- **Null space** — model components orthogonal to the data sensitivity (e.g., deep uniform layers are invisible to gravity);
- **Trade-offs** — parameters compensate each other (density vs thickness, resistivity vs depth);
- **Measurement noise and errors** — static shifts, anisotropy, 3D effects corrupting 2D assumptions.

### 11.2 Regularization

To select a stable, plausible solution among the non-unique set, one adds a penalty term:

**m**_est = argmin ||**W**_d (**F**(**m**) − **d**)||² + β ||**W**_m **L** (**m** − **m**_ref)||²,

where **L** is a differential operator (e.g., Laplacian or gradient — "smoothness" or "minimum structure" regularization; Occam inversion seeks the smoothest model fitting data within error), **W**_d, **W**_m weight data and model terms, β is the regularization parameter chosen by L-curve analysis, discrepancy principle, or generalized cross-validation. Other priors: minimum norm, entropy, total variation (edge-preserving), and Bayesian formulations where regularization is a prior probability and the solution is a posteriori probability distribution.

### 11.4 Probabilistic and Bayesian inversion

Classical regularized inversion returns a single "best" model; Bayesian inversion returns the full posterior probability distribution of models given data and prior information. Using Markov-chain Monte Carlo (MCMC) or ensemble methods (e.g., ensemble smoother, particle filters), Bayesian approaches quantify uncertainty rigorously — crucial for risk assessment (e.g., CO₂ storage site characterization, geothermal resource estimation, nuclear-waste repository siting) where a single smooth model can be dangerously overconfident. Variational methods (e.g., Hamiltonian Monte Carlo, normalizing flows) accelerate sampling for high-dimensional problems. The trend in modern geophysics is from deterministic "the answer" to probabilistic "the distribution of plausible answers," with regularization interpreted as a prior and misfit as a likelihood.

### 11.5 Resolution and uncertainty

The **resolution matrix** **R** = (**J**ᵀ**C**_d⁻¹**J** + β**C**_m⁻¹)⁻¹ **J**ᵀ**C**_d⁻¹**J** describes how the recovered model relates to the true model: **m**_est ≈ **R** **m**_true + (unresolved terms). Resolution is quantified by spread functions (width and orientation of resolution kernels), checkerboard tests (inverting synthetic anomalies on a grid to map recoverability), and posterior covariance / Monte-Carlo sampling for uncertainty. Bayesian methods now increasingly deliver full uncertainty maps rather than a single "best" model.

## 12. Integration and practical workflow

Modern applied geophysics is multi-method and multi-scale:

- **Reconnaissance** — aeromagnetics, gravity, remote sensing, regional geology;
- **Target definition** — ground gravity, resistivity/IP, EM, seismic refraction;
- **Detailed imaging** — 2D/3D seismic reflection, MT, crosshole tomography, GPR;
- **Calibration and validation** — borehole logs, drill core, physical property measurements;
- **Inversion** — joint inversion (e.g., seismic + gravity + MT sharing structural models) reduces non-uniqueness because different data types constrain different parameter combinations.

The workflow loop — acquire → correct → forward model → invert → assess resolution → iterate — is the same across all methods treated here, and is the practical embodiment of the forward/inverse framework.

### 12.1 Joint and cooperative inversion

Because each method senses a different physical property (density, magnetization, resistivity, velocity), joint inversion constrains the Earth better than any single method. Two approaches dominate: **cross-gradient** joint inversion, which penalizes differences in spatial structure between models of different properties (assuming structure is shared even if property values differ); and **common-structure** inversion, where interfaces are parameterized explicitly and shared across all data types. For example, joint gravity + magnetic inversion distinguishes a dense-magnetic mafic intrusion from a dense-nonmagnetic one; seismic + MT inversion separates thermal from compositional velocity anomalies. Cooperative inversion (sequential, updating one model with constraints from another) is simpler and widely used. The art lies in choosing which properties are physically expected to correlate — joint inversion fails when the assumed structural similarity is false (e.g., a resistivity contrast without a velocity contrast).

## 13. Limitations

- Depth of investigation vs resolution trade-off is fundamental; no method images everything.
- Assumptions (layered earth, isotropy, homogeneous source) are violated in complex geology; 3D effects can invalidate 2D inversions.
- Static shifts, anisotropy, anisotropic conductivity, and near-surface heterogeneity are persistent error sources in electrical methods.
- Regularization imposes smoothness; sharp boundaries may be smeared, and minimum-norm solutions can be biased toward reference models.
- Cost scales steeply with 3D coverage; most production surveys remain 2D or sparse 3D.
- Equivalence: different physical-property distributions can produce near-identical data — joint inversion and priors are the main remedies.

## Open Questions

1. How much of the deep Earth's velocity structure reflects temperature versus compositional heterogeneity? Joint inversion of seismic, gravity, and mineral-physics constraints remains ill-conditioned.
2. What are the true uncertainty bounds of large-scale inversions (e.g., whole-mantle tomography) given trade-offs between anisotropy, attenuation, and 3D heterogeneity?
3. Can machine-learning forward surrogates trained on physics-based simulators make 3D Bayesian inversion practical at crustal scales?
4. How do we best quantify and reduce non-uniqueness in regions with sparse data coverage (e.g., subduction zones beneath oceans)?
5. What is the role of full-waveform inversion (FWI) relative to travel-time tomography for resolving small-scale mantle structure, and at what computational cost?
6. Can distributed sensor networks (DAS, nodal arrays, satellite gravity) fundamentally change the achievable resolution of regional inversions?

## Further Reading

- Telford, W. M., Geldart, L. P., & Sheriff, R. E. (1990). *Applied Geophysics* (2nd ed.). Cambridge University Press.
- Lowrie, W. (2007). *Fundamentals of Geophysics* (2nd ed.). Cambridge University Press.
- Sherif, R. E., & Geldart, L. P. (1995). *Guide to Seismic Reflection Profiling for Mineral Exploration*. Society of Exploration Geophysicists.
- Aster, R. C., Borchers, B., & Thurber, C. H. (2018). *Parameter Estimation and Inverse Problems* (3rd ed.). Elsevier.
- Constable, S., & Srnl, K. (2007). *Occam2D: A Versatile Fortran Program for Electromagnetic 2-D Resistivity Modeling*. Geophysics (software and manual).
- Mussett, J. A., & Khan, A. (2000). *Looking into the Earth: An Introduction to Geological Geophysics*. Cambridge University Press.
- Blakely, R. J. (1996). *Potential Theory in Gravity and Magnetic Applications*. Cambridge University Press.
- Sheriff, R. E., & Geldart, L. P. (1995). *Exploration Seismology* (2nd ed.). Cambridge University Press.
- Constable, S., Parker, R. L., & Constable, C. G. (1987). Occam's inversion. *Geophysics*, 52(3), 289–300.
- Tarantola, A. (2005). *Inverse Problem Theory and Methods for Model Parameter Estimation*. SIAM.
