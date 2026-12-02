---
id: earthsci.seismology.earthquakes
path: 03_GEOPHYSICS/seismology/earthquakes.md
title: "Earthquakes: Generation, Measurement, and Societal Impact"
department: Geophysics — Seismology
subject: Earthquake physics, instrumentation, hazard, and seismicity statistics
authoring_agent: AG-06
date: 2026-11-24
word_count: 5032
status: draft
last_reviewed: null
source_mix: "established physics + instrumental records; no fabricated citations"
notes: "Treatise companion to 13_NATURAL_HAZARDS/earthquakes; covers source physics, scales, GMPEs, site effects, secondary hazards, statistics, induced seismicity, EEW, paleoseismology, PSHA/DSHA, and instrumentation. Further Reading lists canonical references only."
corpus_id: earth_science
corpus_path: complete_fields/earth_science/03_GEOPHYSICS/seismology/earthquakes.md
document_type: document
---

# Earthquakes: Generation, Measurement, and Societal Impact






## 1. Introduction

An earthquake is the sudden release of elastic strain energy stored in the Earth's crust or upper mantle, radiated as seismic waves. Nearly all large earthquakes are responses to plate tectonic motions: tectonic plates converge, diverge, and slide past one another at rates of millimeters to centimeters per year, but the motion at plate boundaries is not smooth. Faults lock, deform elastically, and fail episodically, producing the earthquakes that are the Earth's primary natural planetary-hazard mechanism. Earthquakes also occur in intraplate settings (for example, the 1811–1812 New Madrid sequence and the 2019 Ridgecrest, California events) where residual stress, reactivated faults, or fluid pressure compensates for the absence of active boundary motion.

This treatise covers the physics of earthquake generation, the measurement of magnitude and intensity, the prediction of ground motion, secondary hazards (liquefaction, landslides, tsunamis), statistical laws of seismicity, induced seismicity, early warning, paleoseismology, seismic hazard assessment, and the networks and instrumentation on which all modern seismology depends.

## 2. Stress, Strain, and the Elastic Earth

Earthquake physics begins with continuum mechanics. Tectonic loading applies forces to fault-bounded crustal blocks; stresses accumulate until frictional strength is overcome. The relevant framework distinguishes:

- **Total stress** — the stress state in the rock mass.
- **Effective stress** — total stress minus pore-fluid pressure (σ′ = σ − p). Fluid pressure reduces frictional resistance and is central to nucleation, aftershock triggering, and induced seismicity.
- **Coulomb stress changes** — earthquake stress drops and static stress transfer, ΔCFS = Δτ + μ(Δσₙ + Δp), which explains much of aftershock clustering and dynamic triggering.

Deformation in the seismogenic upper crust is predominantly elastic: strain accumulates proportional to stress (Hooke's law) and is recovered when the fault slips. At greater depth, temperature exceeds ~300–350 °C and the crust deforms plastically, setting the base of the seismogenic zone (typically 10–20 km, shallower for young hot crust, deeper for old cold cratons).

## 3. Elastic Rebound and Fault Mechanics

### 3.1 Elastic rebound theory

Harry Fielding Reid's elastic rebound hypothesis (1906, formulated after the San Francisco earthquake) remains the foundational model: plate motion drags crust on either side of a locked fault; elastic strain accumulates; when the fault breaks, the stored energy is released as seismic waves and the two sides snap back toward their unstressed positions. Geodetic measurements before and after large earthquakes — notably the 1960 Chile (Mw 9.5), 1964 Alaska (Mw 9.2), and 2011 Tohoku (Mw 9.0) events — directly confirmed elastic rebound, showing meters of co-seismic displacement.

### 3.2 Asperities and barriers

Real faults are not smooth planes. Strong, locked patches — **asperities** — bear disproportionate stress and nucleate rupture; weaker patches (barriers or creep zones) can arrest propagation. The spatial distribution of asperities controls rupture extent, slip distribution, and hence moment magnitude. Barrier models explain why some megathrust events rupture only part of a subduction zone, leaving adjacent segments locked for later events (e.g., the 2011 Tohoku rupture, which did not propagate as far south as feared).

### 3.3 Rate-and-state friction

The modern theory of fault slip is rate-and-state friction (Dieterich–Ruina; Rice). Frictional strength depends on slip velocity and a state variable representing contact time (aging). Two key behaviors follow:

- **Velocity-weakening** faults (stronger when sliding slowly) can nucleate unstable, seismogenic slip.
- **Velocity-strengthening** faults creep stably.

The transition between these regimes delineates the seismogenic zone and governs aftershock sequences: after a mainshock, a transient weakening of friction in the surrounding stress-shadowed region produces Omori-law decay.

## 4. Nucleation and Rupture Propagation

Earthquake nucleation is the unstable acceleration of slip from quasi-static creep to seismic rupture velocity. Laboratory experiments and numerical models indicate that nucleation zones are compact (tens to hundreds of meters) relative to final rupture dimensions. Once dynamic rupture initiates, it propagates at speeds typically 0.6–0.9 times the shear-wave velocity (Vs); supershear rupture (>Vs, sometimes >Vp) has been documented (e.g., portions of the 2001 Kunlun, 2002 Denali, and 2010 Yushu events).

Rupture dynamics involve:

- **Slip-weakening distance (Dc)** — slip required to reach residual friction; controls rupture energy balance.
- **Stress drop** — difference between initial and final stress, typically 1–10 MPa (sometimes up to ~30 MPa).
- **Radiated vs. total energy** — only a fraction (roughly 1–10%) of released strain energy radiates as seismic waves; the rest goes into fracture energy, heat, and plastic work.
- **Pulse-like vs. crack-like rupture** — self-healing pulses vs. sustained sliding fronts produce different slip distributions and high-frequency content.

Complex fault geometry (segmentation, bends, step-overs) creates barriers that terminate rupture — a major reason rupture lengths are bounded and why some large earthquakes are "incomplete."

## 5. Seismic Waves and Source Spectra

### 5.1 Body and surface waves

Earthquakes radiate P (compressional), S (shear), and surface waves (Rayleigh and Love). P waves travel fastest (~5–7 km/s in crust); S waves ~3–4 km/s; surface waves are dispersive and typically cause the largest long-period ground motions. Love waves involve horizontal shear; Rayleigh waves combine vertical and horizontal retrograde elliptical motion.

The wave field is governed by the elastic wave equation; in a homogeneous medium, P and S velocities relate to Lamé parameters and density (α = sqrt((λ+2μ)/ρ), β = sqrt(μ/ρ)). Real Earth structure modifies propagation through: (1) **refraction and reflection** at velocity discontinuities; (2) **ray bending** (Snell's law) producing shadow zones; (3) **dispersion** of surface waves, which carry information about crustal structure — the basis of surface-wave tomography; (4) **attenuation** by anelasticity (Q), scattering, and geometric spreading; and (5) **free-surface amplification**, where incident waves double at the Earth's surface.

Seismology exploits these waves for three purposes: (a) source characterization (location, mechanism, moment); (b) imaging Earth's interior (seismic tomography, receiver functions, normal modes); and (c) engineering hazard (strong-motion prediction). The same wavefield carries the energy budget of the event — the radiated energy E_R is related to seismic moment M₀ through stress drop and rupture dimensions, and the apparent stress (μ·E_R/M₀) typically measures 0.1–10 MPa.

### 5.2 Seismograms and focal mechanisms

A seismogram records ground displacement versus time. First-motion polarity patterns across a global network allow inversion for a **focal mechanism** (strike, dip, rake) that describes the fault orientation and slip sense — normal, reverse/thrust, strike-slip, or oblique. Moment tensor solutions generalize this, providing a complete description of the equivalent point source.

The most operationally important relative is Δσ_b = C·M₀/A^(3/2), with C ≈ 2.44 for a circular crack in a homogeneous medium (Eshelby 1957). Stress drops are not constant: small events often show higher apparent stress drops than great earthquakes, though database biases complicate the trend.

### 5.3 Source time functions and spectra

The source time function describes slip rate at the hypocenter. Its Fourier transform gives the source spectrum: typically flat at low frequencies (corner frequency fc) and decaying ~f⁻² or steeper at high frequencies (omega-squared model of Brune/Aki). Corner frequency decreases with increasing magnitude (bigger ruptures radiate lower frequencies) and with increasing stress drop. High-frequency radiation is concentrated near the rupture front and at asperities; low frequencies reflect the total moment. This spectral behavior underlies the complementarity of magnitude scales (§6) and GMPEs (§8).

## 6. Magnitude Scales

**Magnitude is a logarithmic measure of earthquake size; intensity measures shaking severity at a location.** No single scale works for all sizes and distances.

| Scale | Basis | Range / use |
|---|---|---|
| **Local magnitude M_L (Richter, 1935)** | Maximum amplitude on short-period (Wood-Anderson) seismograph, empirical distance correction | ~M2–M6; local, shallow events; saturated ~6.5 |
| **Body-wave magnitude m_b** | P-wave amplitude at ~1 s period | Teleseismic; saturates ~6.5–6.7 for large events |
| **Surface-wave magnitude M_S** | 20 s Rayleigh-wave amplitude | ~M5–8; poor for deep and great earthquakes |
| **Moment magnitude M_w** | Seismic moment M₀ = μ·A·D (shear modulus × rupture area × average slip), M_w = (2/3)(log M₀ − 9.1) with M₀ in N·m | All sizes; standard for large events; no saturation |

M_w is now the standard for events above ~M5. For the 1960 Chile earthquake, M_w ≈ 9.5; for 2004 Sumatra, M_w ≈ 9.1–9.2; for 2011 Tohoku, M_w ≈ 9.0–9.1. Saturation of m_b and M_S for great earthquakes caused early 20th-century magnitudes to be underestimated until M_w became routine.

## 7. Intensity Scales

Intensity measures observed effects and shaking at specific sites, not just instrument readings:

- **Modified Mercalli Intensity (MMI)** — 12-degree Roman-numeral scale (I imperceptible to XII total destruction), based on human perception, structural damage, and ground effects. Requires witness accounts and damage surveys; used in post-earthquake rapid assessments (e.g., Did You Feel It? crowdsourced data).
- **European Macroseismic Scale (EMS-98)** — 12-degree scale with more rigorous building-vulnerability classes, widely used in Europe.
- **Japan Meteorological Agency (JMA) scale** — 0–7 shindo scale combining instrumental and human-observed criteria.
- **Peak ground parameters** — Peak Ground Acceleration (PGA), Peak Ground Velocity (PGV), and spectral acceleration are the engineering-relevant measures.

Intensity distributions follow attenuation with distance and are strongly modulated by local site conditions (§9).

### 7.1 Intensity–magnitude relationships and attenuation

Empirical relationships (e.g., the Gutenberg–Richter intensity–magnitude relation, I₀ ≈ 1.3M − 1.3; and modern GMICEs — ground-motion-to-intensity conversion equations) convert predicted ground motion into expected macroseismic intensity for hazard communication. Attenuation of intensity with distance is roughly logarithmic; anelastic attenuation plus geometric spreading produces the characteristic rapid decay beyond ~50–100 km, though basin and sediment effects can create secondary zones of high intensity far from the epicenter.

## 8. Ground Motion Prediction Equations (GMPEs)

GMPEs (also called attenuation relations or ground motion models) predict median and variability of ground-motion parameters (PGA, PGV, 5%-damped spectral acceleration) as functions of magnitude, distance (source-to-site), fault mechanism, site class, and sometimes basin depth. Examples of widely used GMPE families include those developed by NGA-West2 (e.g., Abrahamson et al., Boore et al., Campbell & Bozorgnia), NGA-East, and the Kanno/Kamae models used for Japanese hazard maps. GMPEs are calibrated on strong-motion databases (e.g., the NGA-West2 database, KiK-net/Kyoshin-Net in Japan) and carry significant epistemic uncertainty — different published GMPEs can differ by factors of two or more in predicted motion.

Key components: magnitude scaling, geometric spreading (∝1/R or steeper near the fault), anelastic attenuation (Q), site amplification, and a random-effects (sigma) term representing aleatory variability. GMPEs feed probabilistic seismic hazard analysis (§15). Modern functional forms separate magnitude scaling from distance scaling and include explicit treatment of near-fault directivity, hanging-wall effects, and basin response. A GMPE predicts the *distribution* of possible motions, not a single deterministic value: hazard analyses propagate this distribution through probability theory to produce exceedance rates.

### 8.1 Site classification and amplification models

GMPEs typically include a site term parameterized by V_s30 or a discrete site class. Amplification is frequency-dependent: soft soils amplify long-period motions most strongly (affecting tall, flexible structures), while stiff soils amplify high frequencies (affecting short-period structures). Nonlinear degradation of soil stiffness at high strain is increasingly included via pressure-dependent or modulus-reduction models.

## 9. Site Effects and Soil Amplification

Seismic waves amplify in soft, low-velocity sediments. A soil layer over bedrock acts as a resonant filter: the fundamental frequency f₀ ≈ V_s / (4h) for a layer of shear-wave velocity V_s and thickness h (quarter-wavelength approximation). Soft soils (V_s30 < 180 m/s) can amplify motions 2–10× relative to rock, dramatically increasing damage — the 1985 Mexico City earthquake (M8.1, Michoacán) devastated the lakebed city center because the 2–3 s surface-wave period matched the ~0.5 Hz resonance of the thick lacustrine clay. The 2011 Christchurch earthquake similarly showed strong spatial variation in liquefaction and amplification.

Site-response effects also include:

- **Topographic amplification** on ridges and canyon rims.
- **Basin effects** — sedimentary basins trap and focus waves, prolonging shaking (Los Angeles basin; 2011 Tohoku basin effects in Tokyo/Sendai).
- **Directional effects** — rupture directivity can focus energy along the rupture propagation direction.
- **Nonlinear soil response** — strong shaking softens soils, sometimes reducing high-frequency amplification but increasing permanent deformation.

V_s30 (time-averaged shear-wave velocity in the top 30 m) is the standard site-class parameter in building codes (e.g., NEHRP site classes A–F).

## 10. Secondary Hazards

### 10.1 Liquefaction

Liquefaction occurs when saturated, loose, granular soils lose shear strength during cyclic loading: pore-water pressure rises toward total stress, effective stress approaches zero, and the soil behaves like a fluid. Conditions: loose sands/silts, shallow water table, strong prolonged shaking (typically M>5.5, duration matters). Surface manifestations include sand boils, lateral spreading (especially near free faces such as riverbanks and coastlines), ground settlement, and bearing-capacity failure. The 1964 Niigata (M7.5) and 2011 Christchurch earthquakes were classic liquefaction events; the 2010–2011 Canterbury sequence produced widespread lateral spreading along the Avon River/estuary.

Assessment methods are empirical: the simplified procedure (Seed–Idriss, updated by Youd et al. and Idriss & Boulanger) uses corrected Standard Penetration Test blow counts (N1,60cs) or Cone Penetration Test tip resistance (qc1N) with magnitude- and duration-scaled cyclic stress ratios (CSR) to compute a factor of safety against liquefaction. More advanced approaches use effective-stress site-response analyses that explicitly model pore-pressure generation. Susceptibility is mapped using surficial geology, depth to groundwater, and historic performance — liquefaction susceptibility maps now exist for many cities and are a standard component of microzonation.

### 10.2 Landslides

Earthquake shaking triggers landslides through inertial forces, pore-pressure generation, and strength loss. The 2008 Wenchuan earthquake (M7.9) triggered tens of thousands of landslides; the 2016 Kaikōura earthquake (M7.8, New Zealand) triggered >30,000 landslides mapped in detail, including landslide dams that created new lakes requiring monitoring. Landslide dams can fail catastrophically, producing outburst floods downstream — a cascading hazard.

Landslide susceptibility depends on pre-existing topography, geology, and hydrology: steep slopes, weathered rock, prior landslide scars, and saturated soils are most vulnerable. New Zealand maintains the most detailed coseismic landslide inventories (e.g., the Kaikōura GNS Science mapping), which feed empirical models predicting landslide density as a function of shaking intensity and slope. Debris flows triggered by post-earthquake rainfall on fresh deposits are a well-documented delayed hazard.

### 10.3 Tsunamis

Subduction-zone megathrust earthquakes displace the seafloor and generate tsunamis (see 13_NATURAL_HAZARDS/tsunamis). Notable examples: 2004 Sumatra (M9.1, ~230,000 deaths), 2010 Maule Chile (M8.8), 2011 Tohoku (M9.0, ~18,500 deaths, Fukushima Daiichi accident), and the 1755 Lisbon earthquake, whose tsunami was described by contemporary accounts. Tsunamis can also be triggered by submarine landslides and volcanic eruptions (e.g., 1883 Krakatoa).

Generation mechanisms include: (1) vertical seafloor displacement over the rupture area (dominant for megathrust events); (2) submarine landslides and slumps (localized, often larger near-field waves); (3) volcanic eruptions and caldera collapse; and (4) meteotsunamis and meteoric sources (meteorological forcing of shelf waves). A tsunami's open-ocean wavelength is tens to hundreds of km with amplitude of only tens of cm — undetectable without instruments — but shoaling amplifies it by an order of magnitude or more at coastlines, producing run-up heights measured in tens of meters in extreme cases (2011 Tohoku run-up exceeded 40 m at some locations; 1755 Lisbon reached ~6–15 m in the Tagus estuary region).

### 10.4 Other secondary effects

Fires (1906 San Francisco — mostly from broken gas mains, not shaking itself), rockfalls, ground cracking, coastal uplift/subsidence (1964 Alaska: ~11 m uplift), and seiches in enclosed water bodies.

## 11. Statistical Seismology: Aftershocks, Foreshocks, and Frequency-Magnitude

### 11.1 Gutenberg–Richter law

The number of earthquakes per year with magnitude ≥ M follows:

log₁₀ N(≥M) = a − b·M

Globally b ≈ 1: each unit increase in magnitude corresponds to ten times fewer events. The a-value reflects regional seismicity rate; b-value deviations (b ≈ 0.8–1.2 typically) carry information about stress state and fault heterogeneity. The Gutenberg–Richter law underlies recurrence estimates and maximum-magnitude reasoning.

### 11.2 Omori's law

Aftershock frequency decays with time t after a mainshock:

n(t) = K / (t + c)^p

with p typically ~1.0–1.1 (modified Omori form). Aftershock zones delineate the slipped area and illuminate asperities that did not slip coseismically. Productivity (number of aftershocks per mainshock) scales with mainshock magnitude.

### 11.3 Foreshocks and earthquake prediction

Some earthquakes are preceded by smaller foreshocks, but no reliable short-term prediction method exists: the majority of small earthquakes are not followed by larger ones, and many large earthquakes have no foreshocks. Statistical forecasts (e.g., ETAS — Epidemic Type Aftershock Sequence models) can estimate time-dependent probability of future events, which is operationally useful (e.g., post-mainshock forecasts in California, Italy, New Zealand, Japan) but is not deterministic prediction.

ETAS models treat each earthquake as a trigger of subsequent events: background seismicity plus aftershock productivity that decays by Omori's law and whose magnitude distribution follows Gutenberg–Richter statistics. Parameters (background rate μ, productivity k, Omori p, branching ratio n) are estimated by maximum likelihood from catalogs and can be used to generate daily aftershock forecasts. Branching ratios near 1 indicate near-critical triggering where each event spawns on average ~one offspring — relevant to aftershock duration. The model also captures triggered seismicity on adjacent faults and, with spatial kernels, the migration of seismicity (e.g., the 1992 Landers → 1999 Hector Mine sequence in California).

## 12. Induced and Triggered Seismicity

Human activities induce earthquakes by changing stress or pore pressure:

- **Wastewater injection** — the clearest modern example. Injection of oil-field produced water into the Arbuckle formation in Oklahoma raised seismicity from ~2 M≥3 events/year (2008) to >900/year (2015), including the 2016 M5.8 Pawnee and M5.0 Cushing events. Injection into basement or critically stressed faults is the key factor; the USGS concluded most increased Oklahoma seismicity was induced.
- **Enhanced oil recovery / hydraulic fracturing** — fracking itself induces mostly small events (typically M<3), but wastewater disposal associated with unconventional production drives the larger induced events.
- **Reservoir-induced seismicity (RIS)** — impoundment changes crustal loading and pore pressure. Classic cases: Koyna Dam, India (1967 M6.3), and Zipingpu, China (2008 Wenchuan M7.9 occurred near a reservoir; debated as trigger).
- **Geothermal energy and carbon capture/storage (CCS)** — small induced events are routine at geothermal plants (The Geysers, California); CCS injection at In Salah, Algeria was associated with surface uplift and minor seismicity.
- **Mining and nuclear tests** — deep mines trigger seismicity (e.g., South African gold mines); underground nuclear tests are themselves seismic sources used for monitoring.

The physical mechanism is poroelastic coupling: fluid injection raises pore pressure p, reducing effective stress σ′ = σ − p and thereby frictional strength τ = μσ′. Conversely, fluid withdrawal can induce seismicity by stress changes. Rate-and-state friction theory predicts that faults loaded closer to failure produce more and larger induced events — explaining why injection into critically stressed basement faults (rather than shallow sedimentary sections) is the dominant risk factor. Diffusion of pore pressure away from the injection front means induced seismicity can persist for months to years after injection stops, as pressure equilibrates.

Mitigation includes traffic-light protocols (magnitude-based injection throttling), avoiding injection into basement or known active faults, maintaining reservoir pressure below critical thresholds, and real-time seismic monitoring networks with rapid-response shutdown procedures.

## 13. Early Warning Systems

Earthquake early warning (EEW) exploits the speed difference between fast, weak P waves and destructive S/surface waves. Seismometers near the hypocenter detect P-wave onsets; algorithms (e.g., Japan's J-Alert, Mexico's SASMEX, USGS ShakeAlert on the US West Coast) estimate magnitude and location within seconds, then issue warnings for areas tens to hundreds of km away. ShakeAlert provides seconds of warning for Los Angeles from San Andreas events; Tohoku's 2011 warning was issued ~9 seconds after detection but underestimated the final magnitude (initial Mw ~8.0 vs. true ~9.0), illustrating magnitude-saturation limits of rapid estimates. EEW effectiveness is highest for large, distant events and provides minimal lead time close to the epicenter.

Detection algorithms include: the **p-wave method** (estimate magnitude from initial P-wave displacement/amplitude), **peak ground displacement (PGD) scaling** for very large events where P waves saturate, and **finite-fault rupture tracking** using dense arrays. Japan's EEW began public warnings in 2007; Mexico's SASMEX has operated since 1991; ShakeAlert went operational in California/Oregon/Washington in 2019. Warnings reach users via cell broadcasts, radio, television, and dedicated apps; automated infrastructure (rail, elevators, gas) is increasingly connected. Practical lead times range from ~5 s in epicentral regions to ~60–90 s for distant cities in large earthquakes, with diminishing reliability for M<6 events.

## 14. Paleoseismology and Fault Studies

Paleoseismology reconstructs earthquake histories from geological evidence: offset strata, liquefaction features, tsunami deposits, colluvial wedges, and trench stratigraphy. Techniques include radiocarbon dating of event horizons, optically stimulated luminescence (OSL), and cosmogenic nuclide dating of fault scarps. Paleoseismic data establish recurrence intervals, slip-per-event, and maximum magnitudes on faults with short or absent historical records — critical for faults like the San Andreas (recurrence ~100–200 years for major events), the North Anatolian Fault, and Himalayan frontal thrusts. Trench studies revealed, for example, that the 2004 Sumatra rupture had predecessors, and that the Cascadia subduction zone produces M~9 megathrust events every ~300–600 years (last: 1700, corroborated by Japanese tsunami records and tree-ring evidence).

Additional methods include: **liquefaction feature mapping** (sand blows and lateral spreads preserved in alluvium); **tsunami deposit stratigraphy** (graded sand sheets in coastal lowlands); **marine terrace uplift** (coral/reef platforms recording coseismic uplift, e.g., Sumatra and Chile); **fault-scarp morphology** (freshness, degradation, and dating); **paleolandslide and rock-avalanche deposits**; and **lacustrine seismites** (soft-sediment deformation in lakebeds). Integration with historical catalogs and geodesy produces "extended" earthquake catalogs spanning millennia — the basis for long-term hazard estimates on major plate boundaries.

## 15. Seismic Hazard Assessment: PSHA and DSHA

### 15.1 Probabilistic Seismic Hazard Analysis (PSHA)

PSHA integrates: (1) earthquake source models — fault geometry, slip rates, recurrence models (characteristic, Gutenberg–Richter, or hybrid); (2) magnitude-frequency distributions; (3) ground-motion prediction equations; (4) site conditions. The output is an annual rate of exceeding specified ground-motion levels, typically expressed as hazard curves and uniform-hazard spectra for return periods (475-year, 2475-year for codes). Modern PSHA incorporates time-dependent models where data exist (e.g., Japan, California, New Zealand) and multiple GMPEs for epistemic uncertainty. The 2023–2024 updates to US national seismic hazard models and the Global Earthquake Model (GEM) exemplify this framework.

Computationally, PSHA discretizes the problem: integrate over all sources, magnitudes, and distances; convolve each scenario's probability with the GMPE distribution; sum to obtain the hazard curve. Uncertainty is partitioned into aleatory (natural variability, irreducible) and epistemic (model uncertainty, reducible with data). Logic trees formally represent alternative source models, GMPEs, and maximum magnitudes with weights — the standard device for communicating epistemic uncertainty in hazard products. A major recent development is the shift from "uniform hazard" to "risk-targeted" and scenario-based design maps, reflecting that equal-hazard is not equal-risk across building types.

### 15.1 Conditional and time-dependent hazard

Where paleoseismic or geodetic data constrain fault recurrence, PSHA can be made time-dependent: the probability of rupture on a specific fault depends on elapsed time since its last event (e.g., Japan's long-term evaluation, California's UCERF models). Conditional PSHA — hazard given a specific scenario or given that a nearby fault has ruptured — is used in emergency response and aftershock forecasting.

### 15.2 Deterministic Seismic Hazard Analysis (DSHA)

DSHA computes ground motion from a specific scenario earthquake on a specific fault — maximum credible earthquake (MCE) or maximum considered earthquake — at a site, without probability weighting. DSHA is used for critical facilities (nuclear plants, dams) where scenario-based design dominates, and for emergency planning. The 2011 Tohoku earthquake exceeded the design basis of the Fukushima Daiichi plant, illustrating the limits of scenario assumptions (the plant was designed for ~M8.0–8.4-class events, not the M9 class that the Japan Trench could produce).

PSHA and DSHA are complementary: PSHA captures the full distribution of possible events for code-level design; DSHA bounds worst-case scenarios for specific faults.

## 16. Tectonic Setting, Fault Types, and Notable Earthquakes

Earthquake distribution maps directly onto plate boundaries and intraplate stress fields. The major seismic zones are:

- **Convergent margins** — the most energetic. Megathrust earthquakes on subduction interfaces dominate global seismic moment release: the 1960 Chile (M_w 9.5, the largest instrumentally recorded), 1964 Alaska (M_w 9.2), 2004 Sumatra-Andaman (M_w 9.1–9.2), 2010 Maule (M_w 8.8), and 2011 Tohoku (M_w 9.0–9.1) events. Subduction zones also produce intraslab earthquakes (within the descending plate) and outer-rise normal-fault events.
- **Transform boundaries** — strike-slip earthquakes on vertical faults: 1906 San Francisco (M_w ~7.9), 1989 Loma Prieta (M_w 6.9), 1995 Kobe (M_w 6.9), 1999 Chi-Chi (M_w 7.6), 2001 Kunlun (M_w ~7.8–8.1), 2016 Kaikōura (M_w 7.8, a complex multi-fault rupture involving both strike-slip and thrusting).
- **Divergent boundaries** — normal-faulting earthquakes along mid-ocean ridges (mostly submarine, detected by ocean-bottom and teleseismic networks) and continental rifts (East African Rift; 1978 Tabas, Iran, M_w ~7.4).
- **Continental collision zones** — the Himalayan frontal thrust system produces great thrust earthquakes: 1934 Bihar-Nepal (M_w ~8.2–8.4), 2005 Kashmir (M_w 7.6), 2015 Gorkha (M_w 7.8), and the 1950 Assam–Tibet earthquake (M_w ~8.6, possibly ~8.7), the largest continental thrust event of the instrumental era.
- **Intraplate settings** — stable cratons and old orogens: 1811–1812 New Madrid (estimated M_w ~7.0–7.5 for the largest events), 2001 Bhuj, India (M_w 7.7), 2011 Mineral, Virginia (M_w 5.8), and 2019 Ridgecrest, California (M_w 6.4 foreshock followed by M_w 7.1 mainshock on previously unmapped faults).

Individual landmark events also illustrate hazard diversity: the 1556 Shaanxi earthquake (~830,000 deaths, likely M~8 class, deadliest ever recorded), the 1906 San Francisco fire, the 1923 Great Kantō earthquake (M~7.9–8.2, ~105,000 deaths mostly from firestorms), the 1976 Tangshan earthquake (M_w 7.5–7.8, ~242,000–650,000 deaths, among the deadliest), the 2004 Indian Ocean tsunami earthquake, the 2010 Haiti earthquake (M_w 7.0, ~100,000–300,000 deaths — shallow depth, poor construction, and proximity to Port-au-Prince), the 2015 Nepal Gorkha sequence, the 2023 Turkey–Syria earthquakes (2023-02-06 M_w 7.8 and M_w 7.5 on the East Anatolian Fault; 2023-02-20 M_w 6.4), and the 2024 Noto Peninsula earthquake (M_w 7.5–7.6, January 1, 2024, with a major tsunami).

## 17. Engineering and Mitigation

Earthquake engineering translates seismological knowledge into building performance:

- **Seismic design codes** — codes such as ASCE 7 (US), Eurocode 8 (Europe), the Japanese Building Standards Law, and IS 1893 (India) specify design spectral shapes derived from PSHA. Base-isolation and energy-dissipation devices (dampers, yielding elements) reduce demand.
- **Performance-based design** — modern practice targets explicit performance objectives (e.g., immediate occupancy, life safety, collapse prevention) rather than a single strength check.
- **Retrofit and nonstructural mitigation** — unreinforced masonry and soft-story buildings are the dominant collapse mechanisms worldwide; anchoring utilities, securing contents, and secondary systems (fire suppression, emergency power) matter enormously.
- **Early-warning-triggered actions** — automated systems can stop elevators, open firehouse doors, slow trains, and trigger gas shutoffs (e.g., Mexico City's SASMEX-linked protocols).
- **Land-use planning** — fault-rupture avoidance zones, liquefaction hazard maps, and tsunami evacuation structures/buildings (e.g., vertical evacuation towers in Japan and Chile).

## 18. Seismic Networks and Instrumentation

### 16.1 Instruments

- **Seismometers** — inertial sensors measuring ground velocity or acceleration; broadband instruments cover periods from ~0.01 s to ~100 s.
- **Accelerometers** — strong-motion sensors for near-field, high-amplitude recording without clipping; the basis of engineering networks.
- **GNSS** — global navigation satellite systems now routinely record dynamic ground displacement, critical for great earthquakes where seismometers clip (e.g., Tohoku, Maule).
- **InSAR** — satellite radar interferometry maps coseismic and interseismic surface deformation at cm precision over wide areas.
- **Ocean-bottom seismometers and tsunameters** — DART buoys and ocean-bottom pressure gauges detect tsunamis in the open ocean.
- **High-rate GPS, tiltmeters, strainmeters, creep meters** — geodetic and borehole instruments capture slow deformation, precursory strain, and slow slip events (episodic tremor and slip, ETS, beneath Cascadia and Nankai).

### 16.2 Global and regional networks

The Global Seismographic Network (GSN, ~150 stations), IRIS/USGS data infrastructure, national networks (USGS ANSS in the US, NIED in Japan, GEOFON in Europe, Chinese networks, India NSC, Turkish KOERI), and regional arrays provide real-time earthquake detection, focal mechanisms, and tsunami warning inputs. The International Seismological Centre (ISC) maintains the authoritative global earthquake catalog.

### 16.3 Monitoring data products

Real-time products include earthquake catalogs (hypocenter, magnitude, mechanism), ShakeMaps (spatial ground-motion distributions), finite-fault rupture models, Coulomb stress transfer maps, aftershock forecasts, and tsunami bulletins. Modern systems detect and locate M>4 events globally within minutes.

## 19. Earth System Context and Open Questions

Seismology is central to understanding plate tectonics: seismic tomography images slabs and mantle plumes; GPS/geodesy measures plate motions; focal mechanisms reveal stress fields. Earthquakes also participate in the deep water cycle (serpentinization-induced seismicity at mid-ocean ridges and subduction zones) and in the thermal evolution of the lithosphere (seismicity defines the brittle-ductile transition).

Open questions include: the physics of nucleation (what triggers instability), why some locked patches fail and others creep, the predictability problem (deterministic short-term prediction remains elusive), the mechanics of slow slip events and their relationship to megathrust earthquakes, improved GMPEs for basins and near-fault effects, earthquake-triggered landslide and liquefaction susceptibility under future climates, and the long-term statistics of induced seismicity as energy transitions proceed.

## 20. Further Reading

- Stein, S., & Wysession, M. (2003). *An Introduction to Seismology, Earthquakes, and Earth Structure*. Wiley-Blackwell. — canonical textbook covering elasticity, wave propagation, focal mechanisms, magnitudes, and tectonics.
- Lay, T., & Wallace, T. C. (1995). *Modern Global Seismology*. Academic Press. — comprehensive reference on seismograph theory, source physics, and global seismology.
- Gutenberg, B., & Richter, C. F. (1954). *Seismicity of the Earth and Associated Phenomena*. Princeton University Press. — foundational compilation of frequency-magnitude statistics and tectonic seismicity.
- USGS (multiple years). *The Severity of an Earthquake* and ShakeMap documentation; USGS Earthquake Hazards Program reports. — operational GMPE and hazard references.
- Andrews, D. J. (1971). "A dynamic fault model for earthquake occurrence." *Bulletin of the Seismological Society of America* 61(3), 787–798. — radiation-damping fault model.
- Dieterich, J. H. (1979). "Modeling of rock friction: 1. Experimental results and constitutive equations." *Journal of Geophysical Research* 84(B5), 2161–2168. — rate-and-state friction foundation.
- Kanamori, H. (1977). "The energy release in great earthquakes." *Journal of Geophysical Research* 82(20), 2981–2987. — seismic energy scaling.
- ISC (International Seismological Centre). *On-line Bulletin of Earthquakes*. — authoritative global earthquake catalog.
- GEM (Global Earthquake Model). *OpenQuake Engine* documentation and hazard model publications. — global PSHA framework.
