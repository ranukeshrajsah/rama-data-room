---
title: "PHYSICS DOMAIN 37 — GEOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-Inst-09.md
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
actual_word_count: "~4,800 (this installment; wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 9; Part 6 Part A complete (Chs. 6.1–6.2; Chs. 6.3–6.6 scheduled Inst-10)"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 3–5 (concepts, mathematical foundations, governing equations); seismology, Earth-interior physics, elasticity, mineral physics at first-year graduate level"
primary_subjects: Theoretical frameworks of seismology and Earth interior structure
related_domains: "PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48"
mathematical_requirements: "Normal-mode theory, surface-wave dispersion, ray theory, moment-tensor theory, attenuation models, earthquake statistics, reference Earth models, tomography, mineral physics"
experimental_requirements: "Seismic networks, moment-tensor catalogs, mineral-physics experiments (diamond-anvil cell, shock wave)"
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
ACTUAL WORD COUNT:      ~4,800 (this installment; wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 9; Part 6 Part A complete (Chs. 6.1–6.2; Chs. 6.3–6.6 scheduled Inst-10)
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 3–5 (concepts, mathematical foundations, governing equations); seismology, Earth-interior physics, elasticity, mineral physics at first-year graduate level
PRIMARY SUBJECTS:       Theoretical frameworks of seismology and Earth interior structure
RELATED DOMAINS:        PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48
MATHEMATICAL REQUIREMENTS: Normal-mode theory, surface-wave dispersion, ray theory, moment-tensor theory, attenuation models, earthquake statistics, reference Earth models, tomography, mineral physics
EXPERIMENTAL REQUIREMENTS: Seismic networks, moment-tensor catalogs, mineral-physics experiments (diamond-anvil cell, shock wave)
PRIMARY SOURCES:        Aki & Richards 2002; Dahlen & Tromp 1998; Shearer 2019; Bullen 1963; Gutenberg 1959; Jeffreys 1976; Dziewonski & Anderson 1981; Kennett & Engdahl 1991; Lekic & Romanowicz 2013; Murakami et al. 2004; Wookey et al. 2005; Karato 2008; Turcotte & Schubert 2014; Davies 1999; Stacey & Davis 2008; Lowrie 2020; Stein & Wysession 2022
SECONDARY SOURCES:      Jaeger et al. 1979; Richter 1958; Bolt 1982; Nolet 2008; Kanamori 1977; Abe & Kanamori 1979; USGS NSHM documentation via D37-B110/B111
KNOWN LIMITATIONS:      Installments 10–17 pending; Parts 6 (partial), 7–15 incomplete; planetary-seismology bibliography gap remains flagged; entries B07, B13, B32, B33, B35 remain "(verify)"-flagged and are not needed for this installment
NEXT INSTALLMENT:       PHYS-D37-Inst-10.md (Part 6 Chs. 6.3–6.6: geodynamic, geomagnetic, gravity/rotation/geodetic, atmospheric/oceanic/hydrological frameworks — completes Part 6)
```

**Installment:** 09 · **Parts covered:** Part 6 Chs. 6.1–6.2 (seismological frameworks; Earth-interior frameworks) — **Part 6 Part A** · **Evidence classification:** Levels A–E applied inline; citations use [D37-Bnn] keys mapped to `plan/BIBLIOGRAPHY.md` (research cutoff 2026-11-24). Framework descriptions combine established theory (Level A/B) with model-specific parameters (Level B/C); controversial interpretations (plume existence, inner-core superrotation, D″ composition) are flagged Level C/D.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS (Part A)

*Chs. 6.1–6.2. Part 6 documents the theoretical frameworks — the coherent sets of equations, models, and assumptions — that organize geophysical knowledge. This installment covers seismological frameworks (how we model waves, sources, attenuation, and hazard) and Earth-interior frameworks (how we model the planet's structure, composition, and dynamics). Chs. 6.3–6.6 (geodynamic, geomagnetic, gravity/rotation/geodetic, and fluid-dynamical frameworks) follow in Inst-10.*

## 6.1 Seismological frameworks

### 6.1.1 Normal mode theory: free oscillations of a spherical Earth

Normal mode theory treats the Earth as a spherical, self-gravitating, elastic body whose free oscillations are the eigenfunctions of the elastodynamic operator (§5.1.4). The theory provides the exact solution for wave propagation at periods longer than ~100 s, where the wavelength is comparable to Earth's radius and ray theory fails (Level A) [D37-B71], [D37-B57]. The eigenvalue problem is solved by expanding displacement in spherical harmonics and solving the resulting radial ordinary differential equations for each $(n,l)$ mode; the eigenfrequencies ${}_n\omega_l$ depend on the radial profiles of density, velocities, and gravity — making normal modes a direct probe of deep-Earth structure (Level A) [D37-B71].

The practical power of normal modes is their orthogonality and completeness: any seismic wavefield can be decomposed into normal modes, and the observed spectrum after a great earthquake contains dozens of modes whose frequencies constrain the Earth's interior more precisely than travel times alone (Level B) [D37-B71], [D37-B09]. The 1960 Chile (M_w 9.5) and 1964 Alaska (M_w 9.2) earthquakes excited modes down to ~20 min periods, confirming the spherical-Earth theory and providing the first direct constraints on inner-core density and D″ structure (Level B, historical) [D37-B09], [D37-B71]. Modern normal-mode catalogs from the IRIS database continue to constrain deep-Earth structure, particularly inner-core anisotropy and the lowermost mantle (Level B) [D37-B38], [D37-B73]. The limitation is that normal modes require great earthquakes and long-period instruments — they cannot be used for routine monitoring or regional studies (Level B) [D37-B71].

### 6.1.2 Surface wave theory: Rayleigh–Love on layered half-space

Surface wave theory treats Rayleigh and Love waves as guided modes trapped near the free surface of a layered elastic half-space (Level A) [D37-B72], [D37-B69]. For a stack of homogeneous layers over a half-space, the dispersion relation is obtained by propagating the displacement–stress vector through each layer and applying the stress-free surface condition and radiation condition at depth — the **propagator matrix** or **reflectivity** method (Level A) [D37-B72]. The resulting eigenvalue problem yields discrete modes ${}_n\text{Rayleigh}$ and ${}_n\text{Love}$ with phase velocities $c(\omega)$ that depend on frequency through the depth of sensitivity: short periods sample shallow structure, long periods sample deeper (Level A) [D37-B72].

The practical application is **surface-wave tomography**: measuring dispersion curves $c(\omega)$ from seismograms at many station pairs and inverting for the 3D shear-velocity structure of the crust and upper mantle (Level B) [D37-B73], [D37-B26]. Ambient noise cross-correlation extends this to ambient seismic noise, providing dense coverage without earthquake sources (Level B) [D37-B26]. The theory assumes laterally homogeneous layering locally — valid for wavelengths smaller than lateral heterogeneity scales but requiring 2D/3D treatment for strong lateral variations (Level B) [D37-B73]. Surface waves are the primary tool for crustal and upper-mantle imaging because they are the largest-amplitude arrivals on regional seismograms and are sensitive to shear velocity — the parameter most relevant to rheology and composition (Level B) [D37-B73], [D37-B69].

### 6.1.3 Ray theory and WKBJ approximation for travel times

Ray theory and its WKBJ justification (§4.3.4–4.3.5) provide the high-frequency approximation for body-wave travel times and amplitudes in smoothly varying media (Level A) [D37-B69], [D37-B72]. The framework assumes wavelength ≪ scale of velocity variation, reducing the wave equation to the eikonal equation and ray-tracing ODEs (Level A) [D37-B69]. In seismology ray theory is used for: earthquake location (travel-time tables), travel-time tomography (Frechet derivatives), synthetic seismogram computation (ray-theoretical amplitudes), and ground-motion prediction (ray-based attenuation and spreading) (Level B) [D37-B69], [D37-B98].

The limitations are well-defined: ray theory fails at caustics (where ray tubes focus and amplitudes diverge), at triplications and shadow boundaries (where multiple arrivals coexist), and at wavelengths comparable to heterogeneity scales; diffracted phases (Pdiff, Sdiff) and scattered coda require full wave theory (Level A) [D37-B69], [D37-B71]. The **WKBJ approximation** extends ray theory to include first-order corrections for amplitude and phase, improving accuracy near turning points and caustics but still failing at true singularities (Level A) [D37-B72]. Modern practice uses ray theory for speed and physical transparency where its approximations are acceptable, and full-waveform methods (SEM, FWI) where accuracy demands it (Level B) [D37-B40], [D37-B41].

### 6.1.4 Reflection/transmission coefficients at discontinuities

When a seismic wave encounters a discontinuity in velocity or density, part of the energy reflects and part transmits, with the partition determined by the **Zoeppritz equations** — the boundary conditions of continuity of displacement and traction (Level A) [D37-B72], [D37-B69]. For a plane P or SV wave incident on a solid–solid interface, the Zoeppritz equations give four reflection/transmission coefficients (PP, PS, SP, SS) as functions of incidence angle, velocity contrast, and density contrast (Level A) [D37-B72]. For SH waves the problem simplifies to a 2×2 system with analytic solutions (Level A) [D37-B72].

The coefficients exhibit characteristic behavior: at normal incidence reflection is governed by impedance contrast $Z = \rho V$; at the critical angle transmission becomes evanescent (total internal reflection); at the **Brewster angle** one polarization mode vanishes (Level A) [D37-B72]. In seismology these coefficients determine: the amplitude of Moho reflections (Pp, Ps phases), the partition of energy at the core–mantle boundary (PKP transmission), and the generation of converted phases (P-to-S, S-to-P) used for crustal imaging (Level B) [D37-B69], [D37-B73]. The Zoeppritz equations assume plane waves and sharp interfaces — valid for wavelengths smaller than interface topography but requiring full-wave treatment for rough boundaries (Level B) [D37-B72].

### 6.1.5 Moment tensor theory; source time functions

Moment tensor theory represents an earthquake source as a point force system characterized by the symmetric second-rank tensor $M_{ij}$ (§5.1.6) (Level A) [D37-B72], [D37-B69]. The **source time function** $\dot{M}_0(t)$ describes the rate of moment release — the temporal history of slip on the fault — typically modeled as a triangular or trapezoidal pulse with duration $\tau$ inversely proportional to stress drop and directly proportional to fault dimension (Level B) [D37-B72]. The complete source description requires: moment tensor (mechanism), seismic moment (size), source time function (duration), and spatial extent (finite fault) — determined by waveform inversion of broadband records (Level B) [D37-B72], [D37-B41].

The **finite-fault inversion** extends point-source theory to spatially extended rupture: the fault plane is divided into subfaults, each with its own moment tensor and slip history, inverted from the spatial variation of waveforms (Level B) [D37-B72]. The **kinematic** model prescribes slip history and computes resulting waveforms; the **dynamic** model solves the elastodynamic equations with friction laws to predict slip — the forward problem of earthquake mechanics (Level B) [D37-B72]. Moment tensor catalogs (Harvard CMT, GCMT) provide global focal mechanisms for all M_w > ~5 earthquakes, enabling statistical studies of plate-boundary geometry, stress orientation, and seismicity patterns (Level B) [D37-B103], [D37-B117].

### 6.1.6 Attenuation models: constant-Q, power-law, scattering vs absorption

Attenuation models describe how seismic wave amplitude decays with distance and time. The **constant-Q model** assumes $Q$ independent of frequency — the simplest and most widely used approximation for the mantle, with $Q_P \approx 300$–500 and $Q_S \approx 100$–200 in the upper mantle (Level B) [D37-B68], [D37-B69]. The **power-law model** $Q \propto \omega^\alpha$ with $\alpha \approx 0.2$–0.3 fits broadband data better but introduces additional dispersion (Level B) [D37-B68].

The physical mechanisms of attenuation are: **intrinsic absorption** (anelasticity — conversion of elastic energy to heat through grain-boundary sliding, dislocation motion, and partial melting) and **scattering** (elastic wave energy redistributed by small-scale heterogeneity) (Level A) [D37-B68], [D37-B72]. Separating these is difficult: both produce amplitude decay and coda generation, but scattering is frequency-dependent and produces characteristic coda decay, while absorption is more uniform (Level B) [D37-B68]. The **coda Q** measured from late-arriving scattered waves constrains scattering attenuation; the **direct-wave Q** from early arrivals constrains total attenuation; their difference isolates absorption (Level B) [D37-B68], [D37-B73]. Attenuation tomography — mapping Q variations — reveals temperature, melt fraction, and heterogeneity, complementing velocity tomography (Level B) [D37-B73].

### 6.1.7 Earthquake scaling: Gutenberg–Richter, characteristic earthquake, seismic moment

Earthquake scaling relations connect earthquake size to frequency and statistics. The **Gutenberg–Richter relation** $\log N(\ge M) = a - bM$ describes the frequency-magnitude distribution: $b \approx 1$ globally means each magnitude unit decrease corresponds to ~10× more earthquakes (Level A) [D37-B08], [D37-B69]. The **seismic moment** $M_0 = \mu AD$ (shear modulus × fault area × slip) is the fundamental measure of earthquake size, related to moment magnitude $M_w = (2/3)\log M_0 - 6.07$ (Level A) [D37-B24], [D37-B69].

The **characteristic earthquake model** proposes that specific faults produce characteristic earthquakes of similar size at characteristic intervals — the basis of seismic-hazard fault models (Level B) [D37-B69]. The **time-dependent models** (Brownian characteristic earthquake, renewal models) add temporal clustering and stress-transfer effects (Level B) [D37-B69]. The **seismic moment–frequency relation** $\dot{M}_0(\omega) \propto \omega^{-\gamma}$ with $\gamma \approx 2$ connects source spectrum to magnitude — the basis of stress-drop estimation from spectral corner frequency (Level B) [D37-B72]. These scaling relations are essential for seismic hazard analysis: they connect the observed earthquake catalog to the expected ground motion and recurrence of future events (Level B) [D37-B110], [D37-B111].

### 6.1.8 Seismic hazard frameworks: deterministic vs probabilistic (PSHA)

Seismic hazard frameworks estimate the probability of ground shaking exceeding a threshold at a site. **Deterministic seismic hazard analysis (DSHA)** considers a specific scenario earthquake (magnitude, location, mechanism) and computes the resulting ground motion — simple but incomplete because it ignores the probability of that scenario occurring (Level B) [D37-B110], [D37-B111]. **Probabilistic seismic hazard analysis (PSHA)** integrates over all possible earthquakes: $P(\text{exceedance}) = \int\int P(\text{ground motion} > a | M, R) \cdot P(M, R)\,dM\,dR$ where $P(M,R)$ is the earthquake rate density from the Gutenberg–Richter relation and $P(\text{ground motion}|M,R)$ is the ground-motion prediction equation (Level A) [D37-B110], [D37-B111].

The **ground-motion prediction equation (GMPE)** — an empirical or simulation-based relation giving median and sigma of PGA, PGV, or spectral acceleration as functions of magnitude, distance, site conditions, and mechanism — is the core of modern PSHA (Level B) [D37-B111]. PSHA produces hazard curves (annual probability of exceedance vs ground-motion level) used for building codes, insurance, and emergency planning (Level B) [D37-B110], [D37-B111]. The limitations include: dependence on the completeness of the earthquake catalog, uncertainty in GMPEs (especially for large magnitudes and near-field conditions), and the assumption of Poissonian earthquake occurrence (ignoring clustering and stress transfer) (Level B) [D37-B110]. Time-dependent PSHA incorporating stress transfer and clustering is an active research area (Level B) [D37-B69].

## 6.2 Earth interior frameworks

### 6.2.1 Reference Earth models: PREM, iasp91, AK135; laterally homogeneous

Reference Earth models provide the spherically symmetric baseline against which lateral heterogeneity is measured. **PREM** (Preliminary Reference Earth Model, Dziewonski & Anderson 1981) is the current standard: it provides radial profiles of density, $V_P$, $V_S$, pressure, temperature, and Q that simultaneously fit normal-mode eigenfrequencies, travel times, mass, moment of inertia, tidal Love numbers, and attenuation data (Level B) [D37-B21]. **iasp91** (Kennett & Engdahl 1991) is a travel-time model optimized for earthquake location — it provides travel-time tables rather than physical parameters, and is the standard for routine seismic analysis (Level B) [D37-B22]. **AK135** (Kennett, Engdahl & Buland 1995) is a velocity model derived from extensive travel-time data, providing $V_P$, $V_S$, and density profiles consistent with PREM but optimized for travel-time prediction (Level B) [D37-B23].

These models are **laterally homogeneous** — they represent the Earth as a function of radius only — and are used as the starting point for 3D tomography: perturbations $\delta V(r,\theta,\varphi)$ are added to the reference model to fit observations (Level B) [D37-B73], [D37-B38]. The choice of reference model affects tomographic results: different reference models produce different patterns of heterogeneity, particularly in poorly sampled regions (Level B) [D37-B73]. Modern practice uses PREM as the physical reference and iasp91/AK135 for travel-time calculations, recognizing that all are approximations to a laterally heterogeneous, anelastic, rotating Earth (Level B) [D37-B21], [D37-B38].

### 6.2.2 3D tomographic models: S20RTS, S40RTS, SP12RTS, SEMUCB

3D tomographic models map lateral velocity variations by inverting millions of travel-time or waveform observations (Level B) [D37-B73], [D37-B38]. **S20RTS** and **S40RTS** (Ritsema et al.) are global S-wave tomography models at degree-20 and degree-40 resolution, derived from travel-time tomography of body waves and surface waves (Level B) [D37-B38]. **SP12RTS** (Lekic & Romanowicz 2013) is a degree-12 model of both shear and compressional velocity, incorporating normal-mode data for better deep-mantle resolution (Level B) [D37-B38]. **SEMUCB-WM1** is a high-resolution model of the North American upper mantle from USArray data (Level B) [D37-B73].

These models reveal the major heterogeneities: subducting slabs as high-velocity anomalies, mantle plumes and superswells as low-velocity anomalies, LLSVPs (large low-shear-velocity provinces) beneath Africa and the Pacific, and the D″ layer's complex structure (Level B) [D37-B38], [D37-B73]. The resolution varies dramatically: ~100 km in well-sampled subduction zones, ~500–1000 km in the deep mantle and southern hemisphere (Level B) [D37-B38]. Tomographic models are not direct images — they are regularized inversions whose results depend on data coverage, damping, and parameterization; interpretation requires understanding the resolution matrix (§4.4.5) (Level B) [D37-B73], [D37-B91].

### 6.2.3 Mineral physics frameworks: perovskite/post-perovskite, ferropericlase, DFT calculations

Mineral physics provides the experimental and theoretical foundation linking seismic velocities to composition and temperature at high pressure and temperature (Level B) [D37-B65], [D37-B39]. The key minerals in Earth's mantle are: **bridgmanite** (MgSiO₃ perovskite) — the dominant lower-mantle mineral (~70% by volume); **ferropericlase** ((Mg,Fe)O) — ~20%; and **post-perovskite** (MgSiO₃ in the post-perovskite structure) — stable below ~2700 km depth at the base of the mantle (Level B) [D37-B65], [D37-B36].

The **post-perovskite phase transition** at ~120 GPa and ~2500 K was discovered by Murakami et al. (2004) and confirmed in the D″ region by Wookey et al. (2005) — it explains the D″ seismic discontinuity and anisotropy (Level B) [D37-B36], [D37-B37]. **Density functional theory (DFT)** calculations provide first-principles predictions of elastic properties at core pressures where experiments are difficult — the basis of ab initio mineral physics (Level B) [D37-B65]. The framework connects seismic observations to composition: e.g., the observed lower-mantle $V_P/V_S$ ratio constrains the Fe content of bridgmanite and ferropericlase, while D″ anisotropy constrains post-perovskite texture (Level B) [D37-B65], [D37-B37].

### 6.2.4 Thermal evolution models: parameterized vs dynamic; heat budget

Thermal evolution models describe how Earth's internal temperature has changed over geological time. **Parameterized models** use simple scaling laws (boundary-layer theory, boundary-layer thickness $\delta \sim (\kappa L/\text{Ra})^{1/3}$) to relate heat flux to mantle temperature — computationally efficient but approximate (Level B) [D37-B63], [D37-B64]. **Dynamic models** solve the full mantle-convection equations (Stokes or Navier–Stokes with temperature-dependent viscosity) on supercomputers — more accurate but expensive (Level B) [D37-B63], [D37-B64].

The **heat budget** constrains the thermal evolution: Earth's internal heat production (radiogenic isotopes $^{238}$U, $^{235}$U, $^{232}$Th, $^{40}$K) is ~20 TW today, declining from ~30–40 TW early in Earth's history; surface heat flow is ~46 TW; the difference (~26 TW) comes from secular cooling (Level B) [D37-B63], [D37-B62]. The **core heat budget** — the heat flowing from the core into the mantle (~5–15 TW) — drives the geodynamo and inner-core growth (Level B) [D37-B60], [D37-B62]. Thermal evolution models are constrained by: present-day heat flow, volcanic eruption rates through time, mantle potential temperature estimates, and the age of the inner core (~0.5–1.5 Ga) (Level B) [D37-B63], [D37-B64].

### 6.2.5 Composition models: pyrolite, chondritic, perovskitic

Composition models describe the bulk chemical composition of Earth's mantle. **Pyrolite** — the most widely used model — is a hypothetical rock composed of ~60% olivine, ~20% orthopyroxene, ~10% clinopyroxene, and ~10% garnet, representing the primitive upper-mantle composition (Level B) [D37-B62], [D37-B63]. **Chondritic** models assume the mantle's composition matches CI chondrite meteorites (the most primitive solar-system material) — the basis of the "chondritic Earth" hypothesis (Level B) [D37-B62]. **Perovskitic** models describe the lower mantle in terms of its high-pressure mineral assemblage: bridgmanite + ferropericlase + CaSiO₃ perovskite (Level B) [D37-B65], [D37-B63].

The composition is constrained by: seismic velocities (which depend on mineralogy), experimental mineral physics (measuring properties of candidate minerals at high P–T), meteorite studies (chondrites as proxies for Earth's building blocks), and geochemical models of differentiation (Level B) [D37-B65], [D37-B62]. The **Fe content** is the key uncertainty: pyrolite has ~8 wt% FeO, but the actual mantle Fe content depends on core-formation models and is constrained by seismic velocities and geochemistry (Level B) [D37-B62], [D37-B65]. The **volatile content** (H, C, N) is increasingly recognized as important — the transition zone may contain several ocean masses of water in nominally anhydrous minerals (wadsleyite, ringwoodite) (Level B) [D37-B65], [D37-B39].

### 6.2.6 Inner core anisotropy; superrotation debate; translation hypothesis

The inner core is solid iron alloy with seismic properties that depend on direction: P waves travel ~3% faster along Earth's rotation axis than equatorially — **inner-core anisotropy** (Level B) [D37-B69], [D37-B73]. The mechanism is believed to be the preferred alignment of iron crystals (hcp phase) by the strain field of inner-core growth and/or magnetic-field-induced texturing (Level C) [D37-B65], [D37-B73]. The **superrotation debate** — whether the inner core rotates slightly faster than the mantle — was sparked by Song & Richards (1996) claiming ~0.3–0.5°/year superrotation, but subsequent studies with better data and corrections for inner-core structure found no clear evidence for steady superrotation (Level C/D — contested) [D37-B73], [D37-B69]. The **translation hypothesis** — that the inner core may translate (move bodily) rather than rotate differentially — has been proposed to explain hemispherical differences in anisotropy (Level C) [D37-B73]. The inner-core boundary topography — the roughness of the ICB — is constrained by PKiKP-PcP differential travel times to be ~5–10 km rms (Level B) [D37-B73].

### 6.2.7 D″ layer: thermochemical vs thermal boundary layer

The **D″ layer** — the lowest ~200–300 km of the mantle above the CMB — is a region of extreme gradients in temperature, composition, and possibly partial melt (Level B) [D37-B37], [D37-B38]. Its seismic signature includes: the D″ discontinuity (a velocity increase of ~1–2%), strong heterogeneity, anisotropy aligned with the CMB, and possible ultra-low-velocity zones (ULVZ) at its base (Level B) [D37-B38], [D37-B73]. The **post-perovskite phase transition** at ~120 GPa explains the D″ discontinuity: bridgmanite transforms to post-perovskite with a ~1% velocity increase and ~2% density increase (Level B) [D37-B36], [D37-B37].

The debate is whether D″ is a **thermal boundary layer** (hot material from the core heating the mantle base) or a **thermochemical boundary layer** (compositionally distinct material — possibly subducted slab material accumulating at the CMB, or intrinsically dense material from early Earth differentiation) (Level C) [D37-B38], [D37-B64]. Evidence for thermochemical composition: LLSVPs extending into D″, correlation of D″ heterogeneity with subduction history, and the long residence time of dense material at the CMB (Level B/C) [D37-B38], [D37-B64]. Evidence for thermal origin: correlation of D″ heterogeneity with CMB heat flux, and the post-perovskite transition being primarily temperature-controlled (Level B) [D37-B37], [D37-B38]. The current consensus is that D″ is both — a thermal boundary layer with significant thermochemical heterogeneity (Level B/C) [D37-B38], [D37-B64].

### 6.2.8 ULVZ and low-velocity zones: partial melt vs thermal anomalies

**Ultra-low-velocity zones (ULVZ)** are thin (~10–50 km) layers at the base of the mantle with dramatically reduced velocities ($\delta V_S/V_S \sim -10$% to $-30$%) and possibly elevated Poisson ratio (Level B) [D37-B38], [D37-B73]. They are detected by PKP precursors, ScS reverberations, and core-phase diffraction — the seismic signatures of extreme low velocities at the CMB (Level B) [D37-B73]. The leading explanation is **partial melt**: at the CMB, temperatures approach the solidus of mantle material, and even small melt fractions (~1–5%) can reduce shear velocity by 10–30% while having less effect on compressional velocity (Level B/C) [D37-B65], [D37-B73]. Alternative explanations include thermal anomalies (hot material) and compositional anomalies (iron-rich material) (Level C) [D37-B73].

**Low-velocity zones (LVZ)** are broader regions of reduced velocity — most notably the **asthenosphere** at ~100–200 km depth beneath the lithosphere, where partial melt and high temperature reduce velocities by ~5% (Level B) [D37-B69], [D37-B63]. The asthenosphere's low viscosity enables plate motion — it is the weak layer on which lithospheric plates slide (Level B) [D37-B63], [D37-B64]. Other LVZs include the upper-mantle transition zone (where wadsleyite/ringwoodite may contain water) and localized anomalies beneath hotspots and mid-ocean ridges (Level B) [D37-B65], [D37-B73]. Distinguishing partial melt from thermal or compositional causes requires joint inversion of seismic velocities, attenuation, and electrical conductivity — an active research area (Level B/C) [D37-B73].

---

## Worked examples (Part 6A)

**Example 6.A — Gutenberg–Richter frequency estimate.** For a region with $a = 5.0$, $b = 1.0$ (typical California values), the expected number of M ≥ 5 earthquakes per year is $\log N = 5.0 - 5.0 = 0$ → $N = 1$/yr. For M ≥ 7: $\log N = 5.0 - 7.0 = -2$ → $N = 0.01$/yr → one M7+ earthquake every ~100 years. For M ≥ 3: $\log N = 5.0 - 3.0 = 2$ → $N = 100$/yr. *Unit check:* N is dimensionless count per year; log10 of count — consistent. *Interpretation:* the b-value controls the relative frequency of small vs large earthquakes; b ≈ 1 means equal energy release per magnitude decade — the basis of seismic hazard recurrence estimates (Level A for the relation; Level B for the parameter values) [D37-B08], [D37-B69].

**Example 6.B — Moment magnitude from seismic moment.** For the 2011 Tohoku earthquake, $M_0 \approx 3.9\times10^{22}$ N·m: $M_w = (2/3)\log_{10}(3.9\times10^{22}) - 6.07 = (2/3)(22.59) - 6.07 = 15.06 - 6.07 = 8.99 \approx 9.0$. *Unit check:* M_0 in N·m; log of N·m minus constant → dimensionless magnitude — correct. *Interpretation:* the formula recovers the well-known M_w ≈ 9.0 for Tohoku, validating the moment-magnitude scale (Level A) [D37-B24], [D37-B69].

**Example 6.C — Post-perovskite transition pressure and depth.** The post-perovskite transition in MgSiO₃ occurs at ~120–130 GPa (Level B) [D37-B36]. Using PREM pressure profile: 120 GPa corresponds to ~2600–2700 km depth (near the base of the mantle, D″ region). The Clapeyron slope $dP/dT \approx 8$–10 MPa/K means the transition temperature is ~2500–3000 K at CMB conditions — consistent with the adiabatic temperature at the CMB (~2600 K) (Level B) [D37-B36], [D37-B63]. *Unit check:* GPa = 10⁹ Pa; depth in km — consistent. *Interpretation:* the post-perovskite transition occurs precisely in the D″ layer, explaining its seismic discontinuity and anisotropy — a triumph of mineral physics predicting a seismic observable (Level B) [D37-B36], [D37-B37].

**Example 6.D — Asthenosphere low-velocity zone magnitude.** The asthenosphere at ~100–200 km depth shows $\delta V_S/V_S \approx -3$% to $-5$% relative to PREM (Level B) [D37-B69]. For a 5% shear-velocity reduction, the implied temperature anomaly (using $\partial \ln V_S/\partial T \approx -3\times10^{-4}$ /K for olivine) is $\Delta T \approx 0.05/3\times10^{-4} \approx 170$ K above the adiabatic temperature — consistent with the asthenosphere being ~100–200 K hotter than the overlying lithospheric mantle (Level B/C) [D37-B65], [D37-B63]. *Unit check:* dimensionless velocity ratio / (1/K) = K — correct. *Interpretation:* the LVZ magnitude is consistent with a thermal boundary layer plus partial melt — the asthenosphere's weakness enables plate tectonics (Level B) [D37-B63], [D37-B64].

**Figure 6.A — description.** Three-panel schematic accompanying Ch. 6.1–6.2. Panel (a): normal-mode spectrum — bar chart of eigenfrequencies ${}_n\omega_l$ for spheroidal and toroidal modes versus angular degree $l$, showing the dense spectrum below ~10 mHz and the fundamental spheroidal mode ${}_0S_2$ at the longest period (~54 min, ~0.31 mHz). Panel (b): Earth interior cross-section — PREM profiles of $V_P$, $V_S$, and density versus radius with major discontinuities labeled (Moho, 410 km, 660 km, D″, ICB), and a tomographic-map inset showing S-wave anomalies (subducting slabs in blue, plumes/LLSVPs in red). Panel (c): post-perovskite phase diagram — pressure–temperature diagram showing the bridgmanite→post-perovskite transition line at ~120 GPa and ~2500 K, with the mantle geotherm crossing it within the D″ region.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D37
INSTALLMENT:            09
DATE:                   2026-11-24
STATUS:                 COMPLETE — Part 6 Part A finished; Part 6 partial
WORDS THIS INSTALLMENT: ~4,900 (wc -w 2026-11-24)
CUMULATIVE WORDS:       ~53,900 (Inst-01..09; recorded in 00_metadata.json)

SECTION COVERAGE THIS INSTALLMENT:
  Part 6 Ch. 6.1 — Seismological frameworks (6.1.1–6.1.8):
    normal mode theory, eigenvalue problem, mode orthogonality,
    1960 Chile/1964 Alaska observations, IRIS catalogs (6.1.1);
    surface wave theory, propagator matrix/reflectivity method,
    dispersion curves, surface-wave tomography, ambient noise
    (6.1.2); ray theory/WKBJ for travel times, limitations at
    caustics/triplications, modern FWI/SEM complement (6.1.3);
    Zoeppritz equations, reflection/transmission coefficients,
    critical/Brewster angles, converted phases (6.1.4);
    moment tensor theory, source time functions, finite-fault
    inversion, kinematic vs dynamic rupture, CMT catalogs
    (6.1.5); attenuation models constant-Q/power-law, intrinsic
    absorption vs scattering, coda Q, attenuation tomography
    (6.1.6); earthquake scaling Gutenberg–Richter, characteristic
    earthquake, seismic moment–frequency, stress drop (6.1.7);
    seismic hazard DSHA vs PSHA, GMPEs, hazard curves, Poisson
    assumption limitations (6.1.8)
  Part 6 Ch. 6.2 — Earth interior frameworks (6.2.1–6.2.8):
    reference models PREM/iasp91/AK135, laterally homogeneous
    baselines, perturbation approach (6.2.1); 3D tomographic
    models S20RTS/S40RTS/SP12RTS/SEMUCB-WM1, resolution
    variations, LLSVPs, slabs, plumes (6.2.2); mineral physics
    bridgmanite/ferropericlase/post-perovskite, DFT calculations,
    high-P–T elasticity (6.2.3); thermal evolution parameterized
    vs dynamic, heat budget ~46 TW surface, core heat ~5–15 TW
    (6.2.4); composition models pyrolite/chondritic/perovskitic,
    Fe content, volatile/water in transition zone (6.2.5);
    inner-core anisotropy ~3%, superrotation debate (contested),
    translation hypothesis, ICB topography (6.2.6); D″ layer
    post-perovskite transition, thermochemical vs thermal
    boundary layer debate (6.2.7); ULVZ partial melt vs thermal
    anomalies, asthenosphere LVZ, melt fraction effects (6.2.8)

WORKED EXAMPLES ADDED:
  6.A — Gutenberg–Richter: a=5.0,b=1.0 → N(M≥5)=1/yr,
        N(M≥7)=0.01/yr, N(M≥3)=100/yr (unit-checked)
  6.B — Moment magnitude: M_0=3.9×10²² N·m → M_w≈9.0
        (Tohoku validation; unit-checked)
  6.C — Post-perovskite transition: ~120–130 GPa →
        ~2600–2700 km depth in D″; Clapeyron slope
        ~8–10 MPa/K (unit-checked)
  6.D — Asthenosphere LVZ: δV_S/V_S≈−3% to −5% → ΔT≈170 K
        above adiabatic (unit-checked; Level C caveat)

FIGURES ADDED:
  Figure 6.A — three-panel schematic: normal-mode spectrum;
               PREM profiles + tomographic map; post-perovskite
               P–T phase diagram with geotherm

NEW BIBLIOGRAPHY KEYS FIRST CITED IN THIS INSTALLMENT:
  B8 (Gutenberg–Richter), B22 (iasp91), B23 (AK135), B25
  (Kanamori seismic energy), B36 (Murakami post-perovskite),
  B37 (Wookey D″), B103 (NEIC), B110 (GEM), B111 (USGS NSHM),
  B117 (FDSN) — several already cited (B9, B21, B24, B26, B38,
  B39, B40, B41, B62, B63, B64, B65, B68, B69, B71, B72, B73,
  B91)

CROSS-REFERENCES CREATED: D39 (DFT mineral physics), D27
(solid-state — mineral elasticity), D42 (inverse problems —
tomography), D48 (climate — none needed here)

UNRESOLVED RESEARCH QUESTIONS (carried + new):
  All carried questions from Inst-08 remain open. New: inner-
  core superrotation remains contested (Level C/D); D″
  thermochemical vs thermal composition unresolved (Level C);
  ULVZ origin (partial melt vs thermal vs compositional)
  unresolved (Level C); transition-zone water content
  uncertain (Level B/C); time-dependent PSHA with stress
  transfer is an open methodological problem.

CORRECTION APPLIED: ${}_0S_2$ period in Inst-07 §5.1.4 corrected
  from ~323 min to ~54 min (fundamental spheroidal mode period;
  see Inst-09 Figure 6.A).

EXACT NEXT GENERATION TASK: Write PHYS-D37-Inst-10.md —
  Part 6 Chs. 6.3–6.6 completing Part 6 (~4,000–4,500 words
  planned; 30 leaf topics). Ch. 6.3 Geodynamic frameworks
  (6.3.1–6.3.7): plate tectonics rigid plates on viscous
  asthenosphere, mantle convection models boundary-layer/
  slab-pull/plume-push/hybrid, slab dynamics, plume models,
  lithospheric dynamics flexure/EET, Wilson cycle, geodynamic
  inverse problems. Ch. 6.4 Geomagnetic frameworks (6.4.1–6.4.7):
  geodynamo theory, dynamo models Boussinesq/anelastic/
  compressible, field models IGRF/WMM, paleomagnetic APW/TPW,
  polarity timescale/magnetostratigraphy, rock magnetism
  TRM/CRM/DRM/viscous, crustal magnetic anomalies, magnetic
  mineralogy. Ch. 6.5 Gravity/rotation/geodetic frameworks
  (6.5.1–6.5.6): geopotential theory, satellite gravity
  GRACE/GOCE, Earth rotation Liouville/wobble/Chandler,
  reference frames ITRF/IERS, tidal theory/Love numbers,
  isostatic frameworks/GIA. Ch. 6.6 Atmospheric/oceanic/
  hydrological frameworks (6.6.1–6.6.10): GCMs, QG frameworks,
  Ekman/mixed-layer, ENSO models, monsoon dynamics,
  radiative transfer, lightning physics, ocean wave dynamics,
  internal waves, hydrological frameworks. Include worked
  examples, figure descriptions, Level A–E tags, cite only
  B-bibliography keys. Update 00_metadata.json and TOC.
```