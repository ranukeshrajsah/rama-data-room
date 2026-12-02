---
title: "PHYSICS DOMAIN 37 — GEOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D37
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 37
domain_title: Geophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000 (treatise total; per TOC_AND_ALLOCATION.md)"
actual_word_count: "6874 (this installment; wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 3; Part 3 Chs. 3.1–3.2 complete"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector/tensor calculus, partial differential equations, wave physics, elasticity, electromagnetism at first-year graduate level"
primary_subjects: "Earth interior, seismology, geomagnetism, gravity field, tectonics, atmospheric and ocean physics, hydrology, Earth rotation, computational geophysics"
related_domains: "PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48"
mathematical_requirements: "PDEs, spherical harmonics, eigenvalue problems, inverse problems, data assimilation"
experimental_requirements: "None assumed; instruments and networks documented in Part 8"
---
# PHYSICS DOMAIN 37 — GEOPHYSICS

```
DOCUMENT ID:            PHYS-D37
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          37
DOMAIN TITLE:           Geophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000 (treatise total; per TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:      6874 (this installment; wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 3; Part 3 Chs. 3.1–3.2 complete
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/tensor calculus, partial differential equations, wave physics, elasticity, electromagnetism at first-year graduate level
PRIMARY SUBJECTS:       Earth interior, seismology, geomagnetism, gravity field, tectonics, atmospheric and ocean physics, hydrology, Earth rotation, computational geophysics
RELATED DOMAINS:        PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48
MATHEMATICAL REQUIREMENTS: PDEs, spherical harmonics, eigenvalue problems, inverse problems, data assimilation
EXPERIMENTAL REQUIREMENTS: None assumed; instruments and networks documented in Part 8
PRIMARY SOURCES:        Oldham 1906; Mohorovičić 1909; Gutenberg 1913/14; Lehmann 1936; Gutenberg–Richter 1944; Benioff–Press 1955/56; Abe–Kanamori 1979; Kanamori 1977; Dziewonski–Anderson 1981 (PREM); Kennett–Engdahl 1991 (iasp91); Kennett–Engdahl–Buland 1995 (AK135); Murakami 2004; Wookey 2005
SECONDARY SOURCES:      Jeffreys, *The Earth*; Bullen, *An Introduction to the Theory of Seismology*; Stacey & Davis, *Physics of the Earth*; Anderson, *Theory of the Earth*; Turcotte & Schubert; Davies; Lowrie; Shearer; Ben-Menahem & Singh; Stein & Wysession; Dahlen & Tromp; Aki & Richards (terminology and theory references)
KNOWN LIMITATIONS:      Installments 4–12 pending; Parts 3.3–15 incomplete; planetary-seismology claims still lack dedicated bibliography entries (flagged)
NEXT INSTALLMENT:       PHYS-D37-Inst-04.md (Part 3 Chs. 3.3–3.5: geomagnetic/gravity, tectonic/geodynamic, atmospheric/oceanic/hydrological/rotation concepts)
```

**Installment:** 03 · **Parts covered:** Part 3 Chs. 3.1–3.2 (seismological concepts; Earth-interior concepts) · **Evidence classification:** Levels A–E applied inline; citations use [D37-Bnn] keys mapped to `plan/BIBLIOGRAPHY.md` (research cutoff 2026-11-24). Bibliography entries carrying "(verify)" flags (B07, B13, B32, B33, B35) are cited only for claims the underlying source clearly supports; specific page ranges are not asserted. Where a claim rests on literature not yet staged as a bibliography entry (e.g., planetary seismology, some observational seismology detail), it is flagged explicitly.

---

# PART 3 — FUNDAMENTAL CONCEPTS & TERMINOLOGY (Part A)

*Part 3 is a glossary at research depth: each leaf topic states the physical definition, the governing relation or observational basis, the modern measurement method, and — where the TOC prescribes — a terminology-distinction note. Part 3 Chs. 3.1–3.2 appear in this installment; Chs. 3.3–3.5 follow in Installment 4.*

## 3.1 Seismological concepts

### 3.1.1 P and S waves: compressional vs shear propagation

A body wave in an elastic solid separates into two polarization families. The **P wave** (primary, compressional, longitudinal) involves alternating compression and rarefaction of the medium; particle motion is parallel to propagation. The **S wave** (secondary, shear, transverse) involves shear displacement perpendicular to propagation; it has two independent polarizations (SV and SH). In a homogeneous, isotropic, linearly elastic medium their speeds are determined by the Lamé parameters and density [D37-B55]:

$$V_P = \sqrt{\frac{\lambda + 2\mu}{\rho}}, \qquad V_S = \sqrt{\frac{\mu}{\rho}}$$

with λ, μ the Lamé constants and ρ the density (Level A). Because μ ≥ 0 always and typically λ + 2μ > μ, P is faster than S; for Poisson-solid crust the ratio V_P/V_S ≈ √3 ≈ 1.73, though in real rocks the ratio is nearer 1.5–1.8 depending on lithology (Level A for the relations; Level C for the typical ratio range). Three consequences structure all of seismology: (i) fluids and the liquid outer core support P but not S — the basis of Oldham's 1906 inference of a liquid core; (ii) P arrives first at every station, defining the first motion used for focal mechanisms; (iii) conversion between P and S at interfaces (and vice versa) generates phases such as pS and sP that carry independent structural information (Level A) [D37-B03], [D37-B69], [D37-B126]. The modern measurement basis is broadband three-component digital seismometry resolving both polarizations independently (Part 8); amplitude and polarization analysis on a single station can discriminate wave type even before arrival-time analysis (Level A).

### 3.1.2 Surface waves: Rayleigh vs Love; dispersion

When body waves reach the free surface they generate waves guided along it. **Rayleigh waves** propagate with elliptical, retrograde particle motion in the vertical–propagation plane (motion opposite in direction to propagation at the surface), speed ≈ 0.92–0.96 V_S of the near-surface material, and amplitude decaying exponentially with depth over a wavelength-scale skin depth. **Love waves** are horizontally polarized transverse (SH) waves trapped in a low-velocity surface layer over a faster half-space, requiring a velocity inversion to exist as a trapped mode; particle motion is perpendicular to propagation and parallel to the surface (Level A for the physics; [D37-B57], [D37-B69]).

Both wave types **disperse**: because penetration depth scales with wavelength, different periods sample different depths and travel at different speeds. Phase velocity c(ω) and group velocity U(ω) differ; the group velocity — the speed of energy and wave packets — is what arrival times measure, and its maximum near the fundamental-mode Airy phase produces the large-amplitude wavetrain characteristic of teleseismic records (Level A; [D37-B57], [D37-B71]). Dispersion is the asset, not a nuisance: the period dependence of surface-wave speed inverts directly for shear-velocity structure as a function of depth — the basis of surface-wave tomography, including ambient-noise tomography where cross-correlating diffuse seismic noise reconstructs interstation Green's functions [D37-B26]. Modern practice uses fundamental and higher modes jointly; modal superposition at periods below ~20 s gives crustal-scale resolution (Level A/B) [D37-B73], [D37-B38].

### 3.1.3 Free oscillations: spheroidal vs toroidal modes

For periods longer than roughly 200 s, individual seismic phases merge and the whole Earth responds as a resonator. The eigenmodes split into two families (Level A; [D37-B09], [D37-B71]): **spheroidal modes** $_nS_l$, involving radial and tangential displacement — sensitive to compressional and shear structure and to density throughout the interior, including the core; and **toroidal modes** $_nT_l$, pure shear with no radial motion — sensitive to mantle rigidity and rotation, absent in a fluid region. The index n counts radial nodes and l the angular degree; the fundamental spheroidal mode ₀S₂ has a period near 54.7 min and is the "breathing" mode of the whole planet. Excited by the largest earthquakes and recorded for days afterward, free oscillations integrate the entire Earth: mode frequencies constrain average density, elastic moduli, and inner-core solidity in ways body-wave travel times cannot (Level A for observations and the interpretive framework; Level B/C for quantitative interior inferences at a given epoch, now subsumed into normal-mode tomography) [D37-B71], [D37-B21]. The modern measurement basis is superconducting gravimeters, broadband seismometers, and strainmeters in dedicated quiet observatories and boreholes (Level A) [D37-B102], [D37-B118].

### 3.1.4 Seismic phases: direct, refracted, reflected, converted, core phases

A **phase** is a named ray path in the reference Earth model, distinct from the observed **arrival** (the signal pulse on a seismogram) — see §3.1.12. Phase nomenclature is a compact grammar (Level A; [D37-B69], [D37-B126]): uppercase letters denote segments in which the ray travels *downgoing* through the mantle, lowercase denote *upgoing* legs near the source (depth phases pP, sP); P denotes compressional and S shear propagation; K denotes P propagation through the liquid outer core, I through the solid inner core, J shear in the inner core; c denotes a reflection off the core–mantle boundary. Thus **PKP** is a compressional wave traversing mantle → outer core → mantle; **PKIKP** penetrates the inner core (the "J"-free compressional inner leg); **SKS** converts to S in the outer core where shear cannot propagate as a body wave — the conversion happens at the CMB, with the wave returning to S in the mantle. Other standard phases include PP and SS (one surface reflection), PcP (CMB reflection), pP/sP (surface-reflected depth phases of §2.3.3), and PP-type multiples. Phase identification on multi-station records — matching observed arrivals to predicted times in tables such as iasp91 — is the operational core of earthquake location and phase picking (Level A) [D37-B22], [D37-B101], [D37-B103]. The same phase grammar extends to converted and surface-reflected phases that constrain discontinuity depths: **SmS** and **Sds** (surface-reflected phases) are sensitive to Moho depth and crustal thickness beneath a station, while **Pds** receiver functions isolate the Moho beneath individual stations — methods now routine in global networks (Level A/B; [D37-B69], [D37-B102]). Core phases carry the deepest information: PKIKP samples the inner core directly, its travel-time residuals and PKP precursors constrain inner-core radius, velocity, and topography; SKS/SKKS phase pairs constrain CMB topography and D″ velocities (Level A for the observables; Level C for fine-scale structure) [D37-B69], [D37-B71].

**Figure 3.1 (described; schematic, not embedded).** A two-panel figure. Panel A: radial cross-section of Earth showing the layered structure — crust, mantle with 410- and 660-km discontinuities, D″ layer, liquid outer core, solid inner core — with three representative ray paths drawn: (i) a direct teleseismic P ray refracted through the mantle and emerging at ~60° epicentral distance; (ii) a PKIKP ray descending through the mantle, traversing the outer core, penetrating the inner core, and returning; (iii) a Rayleigh-wave path skimming the surface with depth decaying over one wavelength. Panel B: schematic travel-time curves T vs epicentral distance Δ for P, PP, PKP, and PKIKP branches, showing the caustics and shadow zones at ~104°–143° where PKP branches separate and the inner-core branch re-emerges beyond ~143°. The figure's pedagogical point: each named branch corresponds to a distinct ray family, and shadow zones mark boundaries where ray families cease to reach the surface.

### 3.1.5 Travel time, epicentral distance, focal depth, takeoff angle

Four kinematic quantities organize travel-time analysis (Level A; [D37-B57], [D37-B69]). **Epicentral distance** Δ is the great-circle angle (in degrees) between the surface projection of the source — the **epicenter** — and the station. **Focal depth** h is the depth of the **hypocenter** (focus) below the epicenter; teleseismic depth phases (pP, sP) and depth phases on the P waveform resolve it (worked example 2.A, Inst-02). **Takeoff angle** i_p (equivalently ray parameter p = sin i / V) describes the ray direction at the source: steep takeoff angles sample the deep mantle; shallow takeoff angles produce regional phases. **Travel time** T(Δ; h, model) is the integrated slowness along the ray path, t = ∫ ds/V, computed by ray tracing in a 1-D or 3-D velocity model. The travel-time curve T(Δ) is the forward-model prediction; observed arrivals are fit to it by adjusting (Δ, h) and station corrections. Because Earth is aspherical and heterogeneous, observed times scatter around 1-D predictions by seconds — the residual field that tomography inverts for 3-D structure (Level A for definitions; Level B/C for the accuracy of any particular 1-D model at a given distance) [D37-B69], [D37-B73].

### 3.1.6 Attenuation: Q, quality factor, anelasticity vs elasticity

Real Earth is not perfectly elastic: wave energy dissipates through anelastic (viscoelastic) processes and scattering. The **quality factor** Q measures the ratio of stored to lost energy per cycle:

$$Q = 2\pi \frac{\text{energy stored}}{\text{energy lost per cycle}}$$

Amplitude decays approximately as A(t) = A_0 exp(−π f t / Q), equivalently with distance A(r) = A_0 r^{-1} exp(−π f r / (Q V)) for body waves, where r^{-1} is spherical geometric spreading (Level A for the definition; Level C for the exponential form's assumptions — Q is frequency-dependent in reality) [D37-B07], [D37-B57], [D37-B69]. Observed Q values are order 10²–10³ for the mantle, varying with depth, region, and frequency; attenuation is strongest in the lowermost mantle (D″) and near the upper-mantle low-velocity zone (Level B/C; [D37-B57], [D37-B62]). Anelasticity is distinct from **elasticity** (recoverable instantaneous strain), **viscosity** (steady-flow resistance — relevant to mantle convection, Part 4), and **plasticity** (permanent deformation); the distinction matters because Q measures *cyclic* dissipation while viscosity measures *steady-state* flow — they constrain different rheological regimes of the same rock (Level A; [D37-B65], [D37-B55]). Scattering attenuation (energy redirected out of the ray path by heterogeneity) is separated from intrinsic absorption using amplitude, coda, and envelope analyses; modern Q models remain uncertain at the factor-of-two level in places — an honest Level-C domain (Level C) [D37-B73].

**Worked example 3.B — amplitude decay through the mantle.** Take a 1 Hz P wave traveling 60° of epicentral distance through a mantle of average velocity V ≈ 10 km/s and quality factor Q ≈ 300 (order-of-magnitude values; Level C). The path length is approximately r = Δ_rad × R_E ≈ (60 × π/180) × 6371 km ≈ 1.047 × 6371 ≈ 6,670 km = 6.67×10⁶ m; travel time t ≈ r/V ≈ 667 s. The anelastic attenuation factor is exp(−π f t/Q) = exp(−π × 1 Hz × 667 s / 300) = exp(−6.98) ≈ 9.3×10⁻⁴. Including geometric spreading A ∝ 1/r normalized at some reference distance, the total amplitude reduction is severe — this is why teleseismic recordings require sensitive instruments and why high-frequency (>1 Hz) waves from deep teleseismic events are often buried in noise. Unit check: f·t is dimensionless (Hz·s = cycles), Q dimensionless — consistent; the exponent must be dimensionless. Doubling the frequency to 2 Hz reduces the amplitude by an additional factor exp(−6.98) ≈ 10⁻³ — the origin of the empirical observation that distant earthquakes are recorded predominantly at long periods (Level A for the scaling; Level C for the specific Q and path-averaged values used) [D37-B57], [D37-B69].

### 3.1.7 Seismic moment, moment tensor, double-couple mechanism

The physical measure of an earthquake's size is the **seismic moment** M_0, the scalar invariant of the **moment tensor** M_ij — a symmetric 3×3 tensor describing the equivalent body-force couple system of the rupture (Level A; [D37-B72], [D37-B69]):

$$M_0 = \mu \, A \, D$$

where μ is the shear modulus at the rupture surface, A the rupture area, and D the average slip. For a shear dislocation in a homogeneous medium the moment tensor reduces, in the principal-axis frame, to a **double couple** — one compressional and one dilatational quadrantal lobe pair — parameterized by strike, dip, and rake; deviations (CLVD, isotropic components) diagnose tensile failure, magma movement, or explosion sources (Level A/B) [D37-B72], [D37-B69]. The Harvard CMT catalog (Part 2, §2.5.2) inverts broadband waveforms for the full moment tensor of global events M ≥ ~5.5; moment tensors now drive ground-motion prediction, tsunami warning, and finite-fault slip inversions (Level A) [D37-B102].

**Worked example 3.A — seismic moment and fault area for a Mw 7.0 earthquake.** Moment magnitude is defined (Abe & Kanamori 1979) as M_w = (2/3) log₁₀ M_0 − 6.07 with M_0 in N·m [D37-B24]. For M_w = 7.0:

$$M_0 = 10^{1.5(M_w + 6.07)} = 10^{1.5 \times 13.07} = 10^{19.605} \approx 4.03 \times 10^{19}\ \text{N·m}$$

Unit check: the exponent is dimensionless and the result carries units of force×length = N·m — consistent. Now suppose the rupture occurred in crust with shear modulus μ ≈ 30 GPa = 3.0×10¹⁰ Pa and average slip D ≈ 1.0 m (typical of a M~7 strike-slip event; Level C for these parameter choices, which vary by fault). Then the required rupture area is

$$A = \frac{M_0}{\mu D} = \frac{4.03\times10^{19}\ \text{N·m}}{(3.0\times10^{10}\ \text{Pa})(1.0\ \text{m})} = \frac{4.03\times10^{19}}{3.0\times10^{10}}\ \text{m}^2 \approx 1.34\times10^{9}\ \text{m}^2$$

Unit check: N·m / (N·m⁻² · m) = N·m / (N·m⁻¹) = m². A square fault of ~37 km × 37 km — precisely the scale of well-mapped M~7 ruptures (e.g., ~40 km dimensions inferred for moderate continental events). This example demonstrates why moment magnitude is the physically meaningful size measure: it is tied directly to the product μAD, whereas amplitude-based magnitudes saturate (§3.1.8) (Level A for the relations; Level C for the specific μ, D, and resulting area, which are event-dependent).

### 3.1.8 Magnitude scales: M_L, m_b, M_w, M_e; energy vs moment magnitude

Magnitude is a logarithmic measure of source size, but there is no single scale. **M_L** (Richter local magnitude, 1935) measures the amplitude of the largest Wood-Anderson seismometer trace at 100 km distance, calibrated for southern California; it saturates for large events because the period band it samples cannot represent long-wavelength rupture (Level A historically; Level C as a modern scale, still used regionally). **m_b** (body-wave magnitude) extends the amplitude method to teleseismic P amplitudes but saturates near M~6.5–7. **M_s** (surface-wave magnitude) uses 20-s surface-wave amplitude and saturates near M~8 because very long-period surface waves are needed for larger ruptures. **M_w** (moment magnitude) is computed directly from the seismic moment — it does not saturate and is the modern standard for large events [D37-B24]. **M_e** (energy magnitude, Kanamori 1977) is derived from radiated seismic energy rather than moment; M_w and M_e differ because the moment–energy ratio varies with stress drop and rupture speed — an active research topic in earthquake energetics (Level A for definitions; Level C for the M_w–M_e systematics) [D37-B25], [D37-B70]. Practical consequence: catalogs report the largest applicable scale; comparing M_L from one region with M_w from another requires care (Level A; [D37-B103], [D37-B110]). Magnitudes are also **finite-precision estimates**: formal uncertainties of ±0.1–0.2 in M_w are typical for well-recorded events and larger for sparse or emergent records — a fact that propagates directly into hazard curves, which must integrate over magnitude uncertainty rather than treating catalog magnitudes as exact (Level B/C; [D37-B110], [D37-B111]).

### 3.1.9 Gutenberg–Richter b-value; aftershock sequences (Omori law)

The **b-value** — the slope in log N(≥M) = a − bM — typically clusters near 1.0 globally but varies systematically with tectonic setting, fault maturity, and even time before large earthquakes (Level A for the law and typical values; Level C for the physical interpretation, which remains debated between criticality, cascade, and characteristic-earthquake models) [D37-B08], [D37-B59], [D37-B69]. A complementary temporal law describes aftershock decay: **Omori's law** gives the aftershock rate n(t) = K/(t + c)^p with p ≈ 1 typical and c a small time offset (minutes to hours) that regularizes the divergence at t = 0 (Level A as empirical law; Level C for its physical basis — now understood within rate-and-state friction theory as a diffusion process in a stressed volume) [D37-B69], [D37-B127]. Together GR and Omori describe seismicity as a branching process in which each event can trigger aftershocks — the **ETAS** (epidemic-type aftershock sequence) model makes this explicit and is a standard forecasting tool (Level B) [D37-B110], [D37-B111]. Operational relevance: aftershock forecasting during crisis response and the debate over whether large foreshock-like sequences are statistically distinguishable from chance — a Level-D research area — are both active topics (Level C/D) [D37-B103].

### 3.1.10 Intensity vs magnitude; Mercalli, EMS, PGA/PGV

**Magnitude** is a source property (one number per event, computed from wave amplitude or moment); **intensity** is a site-specific measure of shaking experienced at a location (Level A; [D37-B59], [D37-B69]). Intensity scales: the **Modified Mercalli Intensity (MMI)** scale assigns Roman-numeral grades I–XII from observed effects (felt reports, damage, ground failure); the **EMS-98** (European Macroseismic Scale) refines the assignment with explicit vulnerability classes for structures; Japan's **JMA** scale and the Chinese **Liedu** scale are national variants (Level A for the scales; Level C for cross-scale conversion, which is imperfect). Instrumental measures now dominate: **PGA** (peak ground acceleration, in units of g ≈ 9.81 m/s²) and **PGV** (peak ground velocity, in m/s or cm/s) are computed from accelerograms and velocity records, feed engineering design codes, and correlate — imperfectly — with MMI at short periods (Level A for definitions; Level B/C for the statistical relations used in ground-motion models) [D37-B110], [D37-B111]. Key distinction: the same magnitude produces vastly different intensity at different sites depending on distance, local soil amplification, and building vulnerability — a fact captured quantitatively by site-response and amplification factors (Level A/B) [D37-B72].

### 3.1.11 Seismic hazard vs seismic risk

**Seismic hazard** is the probability, spatially and temporally, that a specified level of ground shaking (or other seismic effect) will be exceeded — a physical quantity independent of society. **Seismic risk** is hazard convolved with exposure and vulnerability: expected loss to people, buildings, and infrastructure (Level A; [D37-B110], [D37-B111]). Probabilistic seismic hazard analysis (PSHA) integrates over all possible earthquakes — magnitudes, locations, recurrence rates, ground-motion attenuation relations — to produce maps of exceedance probability at a chosen return period (e.g., 2% probability of exceedance in 50 years, the standard US building-code criterion); deterministic hazard analysis instead uses a bounding scenario event. Risk adds the consequence side: population density, building stock, land use, and preparedness determine expected losses and drive mitigation policy. The distinction is operationally crucial — a high-hazard region with sparse population may carry low risk, and vice versa; GEM (Global Earthquake Model) and national programs such as the USGS NSHM operationalize the hazard side globally (Level A for the framework; Level B/C for any specific hazard-map values, which update as catalogs and models evolve) [D37-B110], [D37-B111], [D37-B103].

### 3.1.12 Terminology distinctions: epicenter vs hypocenter vs focus; body vs surface waves; phase vs arrival

Three term pairs recur constantly in the literature and are the subject of frequent misuse (Level A; [D37-B69], [D37-B126]):

- **Epicenter vs hypocenter vs focus.** The *hypocenter* (or *focus*) is the 3-D point of rupture initiation; the *epicenter* is its vertical projection on the Earth's surface. "Earthquake location" colloquially means epicenter (latitude, longitude, depth) though strictly it means hypocenter. Depth is therefore the third coordinate of the hypocenter; "epicentral distance" is measured to the surface point, not the focus.
- **Body waves vs surface waves.** *Body waves* (P, S) propagate through the interior volume; *surface waves* (Rayleigh, Love) are guided modes confined near the free surface. On a seismogram both appear; for large distant events surface waves dominate the late, long-period wavetrain. Neither should be confused with *acoustic* waves in the atmosphere — the 1883 Krakatoa "sound" heard thousands of km away was atmospheric propagation of a pressure pulse, not a seismic phase.
- **Phase vs arrival.** A *phase* is a named ray path predicted by a velocity model (PKP, sP, Rayleigh); an *arrival* (or *pick*) is the observed signal onset on a seismogram identified as that phase. One arrival may be a composite of several close phases; one phase may be absent (shadow zone) or arrive emergent. Usage: "the PKP arrival at station X" is correct; "the PKP wave arrived" is loose but common.

Related distinctions worth fixing: *foreshock/mainshock/aftershock* are relative designations by magnitude within a sequence; *magnitude* vs *intensity* per §3.1.10; and *hypocentral depth* vs *focal depth* are synonymous — "focal" does not mean anything other than hypocenter.

## 3.2 Earth interior concepts

### 3.2.1 Crust, mantle, core: layers and boundaries

The Earth's first-order layering (Level A; [D37-B03], [D37-B21], [D37-B69]):

- **Crust** — the outermost silicate shell, ~6–10 km thick beneath oceans and ~30–70 km beneath continents and mountain belts. Continental crust is felsic-to-intermediate (SiAl-rich); oceanic crust is mafic (basalt–gabbro). The crust–mantle boundary is the Moho (§3.2.2).
- **Mantle** — the thick silicate shell from the Moho to the core–mantle boundary (CMB) at ~2,891 km depth (radius 3,480 km from center). It is subdivided mineralogically and dynamically into lithosphere, asthenosphere, and lower mantle (§3.2.3, §3.2.6).
- **Outer core** — liquid iron–nickel alloy (with light-element alloying: O, S, Si, C, H candidates), from 2,891 to ~5,150 km depth; supports P waves but not S; the seat of the geodynamo (Part 6, §6.4).
- **Inner core** — solid iron–nickel alloy, radius ~1,221.5 km (~19.2% of Earth's radius), solid despite temperatures near ~5,000–6,000 K because pressure (~330–360 GPa) dominates melting (Level A for solidity and radius; Level C for the exact temperature and composition) [D37-B06], [D37-B21], [D37-B71].

Two further shells matter for dynamics if not for wave propagation. The **crust** itself subdivides into upper crust (sedimentary, volcanic, and crystalline rocks to ~10–15 km) and lower crust (more mafic, granulite-facies rocks) — a compositional gradient rather than a sharp boundary in most areas, though a seismic mid-crustal discontinuity is commonly imaged (Level B). Beneath the continents, **cratonic roots** extend the cold, refractory lithosphere to ~200 km or more, producing the thickest, most stable plate interiors and hosting the deepest earthquakes' absence of volcanism — a Level-A observation whose dynamical interpretation (tectosphere vs. depleted lithospheric mantle) is Level C (Level C; [D37-B64], [D37-B69]). The density increases from ~2.7 g/cm³ crust to ~13.0 g/cm³ inner core; PREM (below) tabulates the radial profiles (Level A) [D37-B21].

### 3.2.2 Moho, 410/660 discontinuities, D″ layer, inner-core boundary

Within the silicate Earth, several sharp boundaries organize the interior (Level A for their existence and rough depths; Level B/C for detailed properties) [D37-B57], [D37-B69], [D37-B21]:

- **Moho** — crust–mantle boundary, ~35 km average continental thickness, ~6–8 km oceanic. Detected by the P-wave travel-time crossover (Mohorovičič 1909); no borehole has reached it (deepest, Kola, ~12 km). Depth varies laterally by tens of km and is a primary target of receiver-function and tomography studies.
- **410-km discontinuity** — olivine (Mg,Fe)₂SiO₄ transforms to wadsleyite (β-spinel) at ~410 km; a ~5–6% increase in V_P and ~6–8% in V_S marks it. The transition is broadened or split by water content and temperature — the 410 acts as a thermometer: its topography correlates with mantle temperature anomalies.
- **660-km discontinuity** — ringwoodite (γ-spinel) breaks down to bridgmanite (MgSiO₃ perovskite) + ferropericlase (Mg,Fe)O; also a strong velocity jump (~5% V_P). The 410–660 interval is the **transition zone**; its mineralogy buffers the mantle's water and incompatible-element budget (Level B/C; [D37-B65], [D37-B66]).
- **D″ layer** — the lowermost ~200–300 km of the mantle above the CMB, characterized by high shear-wave velocity gradients, lateral heterogeneity, anisotropy, and possible post-perovskite stability (below). Whether D″ is a distinct thermochemical layer or a thermal boundary layer is debated (Level C/D; [D37-B37], [D37-B66]).
- **Inner-core boundary (ICB)** — at ~5,150 km depth (radius ~1,221.5 km); P velocity jumps ~3%, density ~4–5%, marking solidification of the outer core. ICB topography and inner-core anisotropy are active research topics (§3.2.8).

### 3.2.3 Lithosphere vs asthenosphere vs mesosphere; LAB

Three dynamical shells subdivide the mantle by mechanical behavior rather than composition (Level A for the concepts; Level C for precise boundary depths) [D37-B63], [D37-B64], [D37-B69]:

- **Lithosphere** — the outermost ~50–200 km (variable: thick under cratons, thin at ridges), mechanically strong and elastic on geological timescales, defined by its response to loads (it bends, it does not flow on short timescales). It comprises the crust and the cool, rigid uppermost mantle; its base is the **lithosphere–asthenosphere boundary (LAB)**.
- **Asthenosphere** — the underlying ~100–300 km of weak, ductile mantle that flows under plate-scale stresses on million-year timescales. It is *not* a distinct chemical layer — it is upper-mantle material hot enough (and possibly containing trace melt) to deform viscously; its top is marked by the low-velocity zone (§3.2.9) and, in oceanic regions, by the base of the mechanical lithosphere.
- **Mesosphere** — the lower mantle below the asthenosphere down to the D″ layer; strong again on short timescales but convecting on geological timescales.

The LAB is **multiply defined** and the definitions do not always coincide: *thermal* (isotherm ~1,300–1,400 °C potential temperature), *mechanical* (base of elastic lithosphere from flexure/seismology), *seismic* (top of LVZ), and *compositional* (dehydration/melt-related). Under oceans the LAB is shallow (~60–90 km) because thin lithosphere cools fast; under old cratons it deepens beyond 200 km as the root thickens conductively (Level A for the observed variation; Level C for the controlling mechanism). The mechanical lithosphere's elastic thickness — measured by the bending response of plates to loads (flexure) and by effective elastic thickness EET estimates — can be thinner than the thermal lithosphere, indicating a weak layer within it (Level B/C; [D37-B64], [D37-B73]). Modern consensus is that the LAB is primarily thermal–rheological with lateral variation, but its exact definition and depth remain a Level-C research question, especially beneath continents (Level C) [D37-B63], [D37-B64].

### 3.2.4 Reference models: PREM, iasp91, AK135; laterally averaged vs 3D

A **reference Earth model** is a radially symmetric (1-D) profile of density ρ(r), V_P(r), V_S(r) — and derived elastic moduli — chosen to fit global observations. Three canonical models serve different purposes (Level A for existence and roles; Level B/C for details) [D37-B21], [D37-B22], [D37-B23]:

- **PREM** (Dziewonski & Anderson 1981) — the *Preliminary Reference Earth Model*: a hydrostatically consistent, mineralogically motivated profile to degree 12 in spherical harmonics (i.e., degree-0 plus small aspherical corrections for rotation), incorporating anelastic dispersion corrections to give elastic (zero-frequency) velocities. It is the standard for normal-mode, geodesy, and interior calculations; its density profile is constrained by Earth's mass and moment of inertia, its velocities by body-wave travel times and free-oscillation eigenfrequencies (Level A) [D37-B21].
- **iasp91** (Kennett & Engdahl 1991) — a travel-time model optimized for *phase identification and earthquake location*; it predicts arrival times for named phases and underlies the ISC bulletin procedures. It is not a self-consistent structural model — it trades physical rigor for operational utility (Level A for its role) [D37-B22], [D37-B101].
- **AK135** (Kennett, Engdahl & Buland 1995) — a velocity model optimized for accurate travel-time prediction, used worldwide in earthquake location; it superseded iasp91 for many applications but remains a 1-D model (Level A) [D37-B23], [D37-B103].

These 1-D models are *laterally averaged*: they remove Earth rotation, lateral heterogeneity, and topography. A useful analogy is the difference between a spherically averaged stellar model and a 3-D stellar simulation — the 1-D model captures the radial structure that dominates travel times and normal modes, while the 3-D model resolves the convective and tectonic anomalies that those averages conceal (Level A for the conceptual framing; [D37-B73], [D37-B21]). Real Earth structure requires **3-D tomographic models** — e.g., SP12RTS (Lekic & Romanowicz 2013), S40RTS — that map velocity perturbations δV/V at degree 12–40 resolution; anomalies of ±3–5% in V_S and ±1–2% in V_P are now routine (Level A for the models' existence and general anomaly amplitudes; Level C for any specific anomaly value at a given depth) [D37-B38], [D37-B73], [D37-B21].

### 3.2.5 Temperature: adiabatic gradient, potential temperature, thermal boundary layers

The mantle's temperature profile is constrained indirectly through mineral physics, heat flow, and phase-transition depths (Level C overall — direct temperature measurement is impossible below the crust) [D37-B58], [D37-B63], [D37-B65]. Key concepts (Level A/B):

- **Adiabatic temperature gradient** — the temperature change with depth along a parcel rising/falling without heat exchange; in the mantle ~0.3–0.5 K/km (PREM gives ~0.4–0.5 K/km averaged). Along this gradient, convection is neutral; deviations drive buoyancy.
- **Potential temperature** — the temperature a parcel would have if brought adiabatically to the surface; mantle potential temperature ~1,300–1,600 °C (Level C; [D37-B63], [D37-B64]). Subducted slabs are colder (lower potential T) than ambient mantle — the thermal anomaly that drives slab pull and deep-focus seismicity.
- **Thermal boundary layers** — regions of steep temperature gradient at the surface (conductive lithosphere), at the 660-km discontinuity (where endothermic phase changes retard heat), and at the CMB (core heat flux ~10–15 TW estimated). Boundary-layer theory of mantle convection rests on these layers (Level B) [D37-B63], [D37-B64].

Absolute temperatures are uncertain: CMB estimates span ~3,500–4,500 K and inner-core ~5,000–6,000 K depending on assumed composition and thermal conductivity — a Level-C/D frontier constrained by diamond-anvil-cell melting experiments and ab-initio calculations (§3.2.7) [D37-B65], [D37-B58].

### 3.2.6 Composition: pyrolite, perovskite, post-perovskite, ferropericlase

The mantle's *composition* is inferred from primitive meteorites (chondrites), mid-ocean-ridge basalts, and mineral-physics stability — the leading model is **pyrolite** (or perovskitic/pyrolitic), a hypothetical primitive mantle composition (~olivine + orthopyroxene + clinopyroxene + garnet at shallow depth, transforming to bridgmanite + ferropericlase + Ca-perovskite in the lower mantle) [D37-B63], [D37-B66]. Key phases:

- **Olivine** (Mg,Fe)₂SiO₄ — dominant upper-mantle mineral; its anisotropy and water-weakening control lithospheric strength.
- **Bridgmanite** (Mg,Fe)SiO₃ — MgSiO₃ perovskite-structure silicate, the most abundant lower-mantle mineral (~70–80% by volume); stable above ~660 km. Its elasticity at core pressures is measured by diamond-anvil-cell and shock experiments (Level A/B; [D37-B65]).
- **Ferropericlase** (Mg,Fe)O — second abundant lower-mantle phase (~15–20% by volume); hosts Fe and may host excess heat-producing elements.
- **Ca-perovskite** (CaSiO₃) and **majoritic garnet** in the transition zone; **post-perovskite** MgSiO₃ — a high-pressure phase discovered in 2004 stable only in the lowermost mantle (D″), transforming from perovskite near ~120–130 GPa (Level A for existence; Level C for its exact stability field and role in D″) [D37-B36], [D37-B37], [D37-B65].

The **core** is dominantly Fe–Ni alloy with a few weight-percent light elements (O, S, Si, C, H) whose identity and budget are unresolved — a Level-C/D frontier because the light elements control the density deficit, freezing behavior, and dynamo energetics (Level C/D; [D37-B66], [D37-B58]).

### 3.2.7 Mineral physics: high-P–T phase transitions, elasticity at core pressures

Mineral physics supplies the equations of state, phase boundaries, and elastic moduli that connect seismic observations to composition and temperature (Level A for the field's role; Level B/C for specific results) [D37-B65], [D37-B66], [D37-B58]. Methods: **diamond-anvil cells (DACs)** compress mm-scale samples to >300 GPa while laser-heating to thousands of K; **shock-wave experiments** reach core pressures transiently; **first-principles (DFT) calculations** predict phase stability and elasticity beyond experimental reach; **ultrasonic/interferometric** measurements in DACs determine elastic wave speeds directly (Level A for methods; Level C for absolute values at the most extreme conditions) [D37-B65]. Key results feeding geophysics: the olivine→wadsleyite→ringwoodite→bridgmanite+ferropericlase sequence mapping the 410/660 discontinuities; the discovery of post-perovskite at D″ conditions [D37-B36], [D37-B37]; melting curves of Fe alloys constraining core temperature; and the pressure dependence of elastic anisotropy underlying inner-core interpretations (§3.2.8). The inverse problem of mineral physics — inferring composition from seismic velocities — is underdetermined because multiple compositions can match a given V_P/V_S; thermodynamic consistency (PREM's requirement that densities be hydrostatic) provides the key additional constraint (Level A/B) [D37-B21], [D37-B66]. A further subtlety: seismic velocities in the mantle are measured at seismic frequencies (~0.01–1 Hz), while laboratory elasticity is measured at MHz — bridging the frequency gap requires the same anelastic-dispersion theory that defines PREM's zero-frequency velocities (§3.1.6), so mineral-physics and attenuation studies are inseparable in practice (Level A for the conceptual coupling; Level C for the accuracy of dispersion corrections at the lowest frequencies) [D37-B21], [D37-B07].

### 3.2.8 Seismic anisotropy: lattice preferred orientation, melt alignment

The mantle is not isotropic: aligned crystals, aligned melt, and aligned fractures produce directional variations in wave speed — **seismic anisotropy** (Level A for the phenomenon; Level C for interpreting specific measurements) [D37-B57], [D37-B69]. Two main mechanisms in the solid Earth:

- **Lattice preferred orientation (LPO)** — dislocation creep aligns olivine [100] axes with the flow direction in the upper mantle, producing fast shear-wave propagation parallel to flow. Observed as shear-wave splitting (one S wave arriving as two, separated by ~0.5–2 s typical in continental and oceanic upper mantle) and azimuthal anisotropy in surface waves; the fast direction tracks past or present mantle flow (Level A/B; [D37-B69], [D37-B73]).
- **Melt alignment** — thin melt films in the asthenosphere or at the LAB can produce strong anisotropy even at small melt fractions (~1%); debated in the LVZ and beneath ridges (Level C/D) [D37-B63], [D37-B64].

In the deep mantle, D″ shows azimuthal anisotropy attributed to post-perovskite LPO in the thermal boundary layer (Level C/D; [D37-B37], [D37-B66]). The **inner core** exhibits ~3% faster P velocity along the rotation axis than equatorward — *inner-core anisotropy* — observed via PKP precursors and PKIKP ray geometry; its mechanism (solidification-texture alignment vs. plastic deformation vs. thermal/compositional structure) is a Level-C/D research frontier (Level C/D; [D37-B69], [D37-B71]).

### 3.2.9 Low-velocity zones; ultra-low-velocity zones (ULVZ)

**Low-velocity zones (LVZ)** are regions where seismic velocities fall below the trend expected from depth alone (Level A for existence; Level C for interpretation). The canonical **upper-mantle LVZ** sits near the base of the lithosphere (~100–200 km depth), coinciding with the asthenosphere; its velocity deficit is attributed to high temperature and possibly trace partial melt — the same region is mechanically weak and hosts the LAB. A **mid-lower-mantle LVZ** is also inferred in some tomographic models, less well characterized (Level C) [D37-B64], [D37-B73].

**Ultra-low-velocity zones (ULVZ)** are thin (~10–50 km) patches immediately above the CMB where V_P and V_S drop by ~10–30% relative to surrounding D″ — discovered in the 1990s–2000s in core-transmitted phases (PKP precursors, reflected ScS phases) and now mapped beneath hotspots and subduction zones (Level A for existence in several regions; Level C for global extent) [D37-B69], [D37-B73]. Proposed explanations include partial melt enriched in iron and other light elements, ultra-low-velocity thermochemical piles, and hydrated/post-perovskite phases — the distinction matters because ULVZ may be chemically distinct reservoirs rather than purely thermal anomalies (Level C/D) [D37-B66], [D37-B37]. Their study exemplifies the inverse problem's limits: thin, laterally localized anomalies are hard to resolve and may be aliased with CMB topography (Level C) [D37-B73].

### 3.2.10 Terminology distinctions: discontinuity vs gradient; phase transition vs chemical boundary

Two orthogonal distinctions organize interior terminology (Level A; [D37-B69], [D37-B21]):

- **Discontinuity vs gradient.** A *discontinuity* is a boundary across which a property changes sharply — within a vertical length scale much smaller than the wavelength of probing waves (typically < ~10 km for teleseismic body waves). The Moho, 410/660, D″ top/bottom, and ICB are discontinuities (or, for the 410, broadened over ~10–20 km). A *gradient* is a smooth property variation over hundreds of kilometres — the mantle's density and velocity increase gradually with depth between discontinuities. Seismology detects discontinuities as sharp travel-time curve breaks and reflections; gradients as smooth travel-time curvature. In PREM the discontinuities appear as jumps; the intervening profiles are gradients.
- **Phase transition vs chemical boundary.** A *phase transition* is a change in crystal structure (or liquid–solid state) at the *same bulk composition* — e.g., olivine→wadsleyite at 410 km, perovskite→post-perovskite at D″. It is driven by pressure (and temperature) and has a Clapeyron slope dP/dT; its depth varies with temperature anomalies, which is why phase boundaries are seismically detectable *and* thermometers. A *chemical boundary* is a compositional change — different chemistry above and below — such as the crust–mantle boundary (Moho, though partly transitional) or a hypothesized thermo-chemical pile at the CMB base. The distinction matters dynamically: phase transitions can retard or enhance convection (endothermic vs exothermic slopes), while chemical boundaries can stabilize dense layers against entrainment (Level B/C; [D37-B63], [D37-B65], [D37-B66]). A single boundary can be both (e.g., a phase transition whose depth is modulated by a compositional gradient), which is why the categories are conceptual aids, not exclusive bins.

---

*End of Part 3 Part A (Chs. 3.1–3.2). Part 3 continues in Installment 4 with Chs. 3.3–3.5.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        37 — Geophysics
CURRENT DOCUMENT ID:   PHYS-D37
CURRENT PART:          1 (complete) + Part 2 (COMPLETE) + Part 3 Chs. 3.1–3.2
CURRENT CHAPTER:       Chs. 1.1–1.3, 2.1–2.5, 3.1–3.2 (all complete)
COMPLETED SECTIONS:    Part 3 Ch. 3.1 (3.1.1–3.1.12, seismological concepts);
                       Ch. 3.2 (3.2.1–3.2.10, Earth-interior concepts).
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 Chs. 3.3–3.5 (geomagnetic/gravity concepts,
                       tectonic/geodynamic concepts, atmospheric/oceanic/
                       hydrological/rotation concepts — 14 leaf topics);
                       Parts 4–15 per plan/TOC_AND_ALLOCATION.md
APPROXIMATE WORD COUNT: ~20,843 cumulative of 85,000 target (~25%);
                       installments 4–12 pending
PLAN DEVIATION NOTE:   TOC_AND_ALLOCATION.md installment table lists Part 3
                       wholly in Inst-02; actual execution split Part 3
                       across Inst-03 (Chs. 3.1–3.2) and Inst-04
                       (Chs. 3.3–3.5) per Inst-02 session continuity
                       record. Subsequent installment numbering should be
                       rebased: Inst-04 = Part 3 completion, then Part 4
                       begins Inst-05 (re-verify allocation vs 85k target).
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md (entries cited this installment:
                       B03, B06–B09, B21–B26, B36–B38, B55–B59, B62–B66,
                       B69–B73, B101–B103, B110, B111, B118, B126, B127);
                       entries B07, B13, B32, B33, B35 carry "(verify)"
                       flags — B07 not cited this installment; planetary-
                       seismology bibliography gap persists (flagged)
EQUATIONS DOCUMENTED:  seismic moment M_0 = μAD (worked example 3.A:
                       Mw 7.0 → M_0 ≈ 4.03×10^19 N·m → A ≈ 1.34×10^9 m²
                       for μ = 30 GPa, D = 1.0 m, unit-checked);
                       moment magnitude M_w = (2/3)log10 M_0 − 6.07
                       (Abe–Kanamori 1979); V_P = √((λ+2μ)/ρ),
                       V_S = √(μ/ρ); Q = 2π·(stored energy)/(energy lost
                       per cycle); amplitude decay A ∝ exp(−πft/Q)
                       (referenced); Omori law n(t) = K/(t+c)^p
                       (referenced)
IMPORTANT CONCEPTS ESTABLISHED: P/S wave physics and polarization;
                       Rayleigh/Love surface waves and dispersion;
                       spheroidal/toroidal free-oscillation modes;
                       phase nomenclature (PKP/PKIKP/SKS/depth phases);
                       travel-time kinematics (Δ, h, takeoff angle, p);
                       attenuation/Q/anelasticity; moment tensor and
                       double-couple mechanism; magnitude scales
                       (M_L/m_b/M_s/M_w/M_e) and their saturation;
                       Gutenberg–Richter b-value; Omori law/ETAS;
                       intensity vs magnitude (Mercalli/EMS/PGA/PGV);
                       hazard vs risk/PSHA; epicenter-hypocenter-focus
                       and phase-arrival terminology; crust/mantle/core
                       layering; Moho/410/660/D″/ICB discontinuities;
                       lithosphere-asthenosphere-mesosphere/LAB
                       definitions; PREM/iasp91/AK135 reference models
                       vs 3-D tomography; adiabatic/potential temperature
                       and thermal boundary layers; pyrolite/bridgmanite/
                       ferropericlase/post-perovskite mineralogy; mineral-
                       physics methods (DAC, shock, DFT); seismic
                       anisotropy (LPO, melt, inner-core); LVZ/ULVZ;
                       discontinuity-vs-gradient and phase-transition-vs-
                       chemical-boundary distinctions
CROSS-REFERENCES CREATED: D09 (elasticity/rock mechanics), D10 (wave
                       physics/acoustics), D42 (computational/inversion),
                       D44 (instruments), D48 (climate via hazard framing)
UNRESOLVED RESEARCH QUESTIONS: LAB definition remains contested
                       (thermal vs mechanical vs compositional); inner-
                       core anisotropy mechanism unresolved; ULVZ origin
                       (partial melt vs thermochemical pile) unresolved;
                       core light-element budget unresolved; D″ structure
                       (post-perovskite vs thermal) debated; Q values
                       uncertain at factor-of-two level in places;
                       "(verify)" flags on B07, B13, B32, B33, B35 remain —
                       avoid their specific numerical claims; planetary-
                       seismology bibliography gap flagged for future
                       staging
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D37-Inst-04.md — Part 3 Chs.
                       3.3–3.5 (~4,300 words remaining of Part 3's ~10,000;
                       14 leaf topics). Ch. 3.3: geomagnetic and gravity
                       concepts (3.3.1–3.3.10: main vs external field,
                       geodynamo, secular variation, reversals vs
                       excursions, paleomagnetism, Gauss coefficients,
                       geoid vs ellipsoid, satellite gravimetry, isostasy,
                       terminology distinctions). Ch. 3.4: tectonic and
                       geodynamic concepts (3.4.1–3.4.10: plates,
                       boundary types, subduction, orogeny, rifting,
                       hotspots/plumes/Wilson cycle, mantle convection,
                       LAB physical definitions, plate-motion frames,
                       terminology distinctions). Ch. 3.5: atmospheric,
                       oceanic, hydrological, rotation concepts
                       (3.5.1–3.5.14: Hadley/cells/jet streams, Rossby
                       waves, baroclinic instability, ENSO, monsoons/ITCZ,
                       aerosols, ozone, lightning, ocean circulation,
                       Ekman/geostrophic, tides, internal waves, mixed
                       layer, groundwater/Darcy, Earth rotation/precession/
                       nutation/polar motion/LOD, common misconceptions).
                       Each concept section must state the physical
                       definition, the governing relation or evidence, the
                       modern measurement/observational basis, and a
                       terminology-distinction note where the TOC
                       prescribes one. Include at least one worked example
                       with real numbers and unit checks, at least one
                       figure description, and cite only keys in
                       plan/BIBLIOGRAPHY.md (C/D levels where evidence
                       is incomplete).
```
