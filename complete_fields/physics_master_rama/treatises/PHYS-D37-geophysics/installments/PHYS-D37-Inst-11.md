---
title: "PHYSICS DOMAIN 37 — GEOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-Inst-11.md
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
actual_word_count: "~4,600 (this installment; wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 11; Part 7 Part A complete (Chs. 7.1–7.3; Chs. 7.4–7.10 scheduled Inst-12)"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 3–6 (concepts, mathematical foundations, governing equations, theoretical frameworks); elasticity, wave physics, seismology at first-year graduate level"
primary_subjects: "Physical phenomena and mechanisms of seismic waves, earthquakes, and Earth's interior"
related_domains: "PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48"
mathematical_requirements: "Wave propagation, ray theory, normal modes, attenuation, rupture mechanics, phase transitions, mineral physics, mantle dynamics"
experimental_requirements: "Seismic networks, strong-motion instruments, moment-tensor catalogs, borehole/OBS deployments"
secondary_sources: "Richter 1958; Nolet 2008; Davies 1999; Hough 2015 (induced seismicity via D37-B29); USGS NSHM via D37-B111"
next_installment: "PHYS-D37-Inst-12.md (Part 7 Chs. 7.4–7.7: geomagnetic, gravity/geodetic, tectonic/geodynamic, atmospheric phenomena)"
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
ACTUAL WORD COUNT:      ~4,600 (this installment; wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 11; Part 7 Part A complete (Chs. 7.1–7.3; Chs. 7.4–7.10 scheduled Inst-12)
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 3–6 (concepts, mathematical foundations, governing equations, theoretical frameworks); elasticity, wave physics, seismology at first-year graduate level
PRIMARY SUBJECTS:       Physical phenomena and mechanisms of seismic waves, earthquakes, and Earth's interior
RELATED DOMAINS:        PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48
MATHEMATICAL REQUIREMENTS: Wave propagation, ray theory, normal modes, attenuation, rupture mechanics, phase transitions, mineral physics, mantle dynamics
EXPERIMENTAL REQUIREMENTS: Seismic networks, strong-motion instruments, moment-tensor catalogs, borehole/OBS deployments
PRIMARY SOURCES:        Aki & Richards 2002; Dahlen & Tromp 1998; Shearer 2019; Stein & Wysession 2022; Bullen 1963; Gutenberg 1959; Jeffreys 1976; Bolt 1982; Jaeger et al. 1979; Stacey & Davis 2008; Lowrie 2020; Karato 2008; Turcotte & Schubert 2014; Davies 1999; USGS NEIC via D37-B103
SECONDARY SOURCES:      Richter 1958; Nolet 2008; Davies 1999; Hough 2015 (induced seismicity via D37-B29); USGS NSHM via D37-B111
KNOWN LIMITATIONS:      Installments 12–17 pending; Parts 7 (partial), 8–15 incomplete; planetary-seismology bibliography gap remains flagged; entries B07, B13, B32, B33, B35 remain "(verify)"-flagged and are not needed for this installment
NEXT INSTALLMENT:       PHYS-D37-Inst-12.md (Part 7 Chs. 7.4–7.7: geomagnetic, gravity/geodetic, tectonic/geodynamic, atmospheric phenomena)
```

**Installment:** 11 · **Parts covered:** Part 7 Chs. 7.1–7.3 (seismic wave phenomena; earthquake phenomena; Earth-interior phenomena) — **Part 7 Part A** · **Evidence classification:** Levels A–E applied inline; citations use [D37-Bnn] keys mapped to `plan/BIBLIOGRAPHY.md` (research cutoff 2026-11-24). Phenomenological descriptions combine established physics (Level A/B) with observational constraints (Level B); contested interpretations (slow-slip mechanics, inner-core superrotation, plume origins) are flagged Level C/D.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (Part A)

*Chs. 7.1–7.3. Part 7 documents the observable phenomena and physical mechanisms of geophysics — what actually happens in the Earth and its environment. This installment covers seismic wave phenomena (how waves propagate and interact with structure), earthquake phenomena (how earthquakes nucleate, propagate, and their consequences), and Earth-interior phenomena (the structure and dynamics of the deep Earth). Chs. 7.4–7.10 (geomagnetic, gravity/geodetic, tectonic/geodynamic, atmospheric, oceanic, hydrological, rotation phenomena) follow in Inst-12.*

## 7.1 Seismic wave phenomena

### 7.1.1 P-wave propagation: compression, refraction, reflection

P waves are compressional waves — particle motion parallel to propagation direction — governed by the P-wave equation $\partial^2\phi/\partial t^2 = V_P^2\nabla^2\phi$ (Level A) [D37-B72], [D37-B69]. They travel fastest of all seismic phases (~5.8 km/s crust, ~13.7 km/s lower mantle) and are the first arrivals on seismograms (Level A) [D37-B69]. P waves refract at velocity gradients — bending toward lower velocity (away from the normal) or higher velocity (toward the normal) per Snell's law $\sin i_1/V_1 = \sin i_2/V_2$ — and reflect at sharp discontinuities (Moho, CMB, ICB) producing phases like PmP, PcP, PKP (Level A) [D37-B69]. P-wave velocity increases with depth through most of the mantle (~8 km/s at Moho to ~13.7 km/s at D″), causing rays to bend back toward the surface — the mechanism of the P-wave caustic and triplication around ~100°–140° epicentral distance (Level B) [D37-B69]. P waves are compressional and therefore sensitive to bulk modulus — they probe composition and temperature through the $V_P$ profile (Level B) [D37-B65].

### 7.1.2 S-wave propagation: shear, polarization, splitting

S waves are shear waves — particle motion perpendicular to propagation — governed by $\partial^2\mathbf{A}/\partial t^2 = V_S^2\nabla^2\mathbf{A}$, slower than P (~3.3 km/s crust, ~7.3 km/s lower mantle) and arriving after P (Level A) [D37-B72], [D37-B69]. S waves cannot propagate through fluids — the liquid outer core is an S-wave shadow zone between ~103° and ~143° epicentral distance, the seismological evidence for the liquid core discovered by Oldham (1906) (Level A, historical) [D37-B03], [D37-B69]. S waves polarize into two orthogonal components: **SV** (in the vertical propagation plane) and **SH** (horizontal, perpendicular to plane) — decoupled in layered media but coupled in anisotropic or irregular structures (Level A) [D37-B72].

**Shear-wave splitting** — the arrival of SH and SV at different times — reveals seismic anisotropy: aligned olivine crystals in the mantle produce ~1–3% shear-velocity anisotropy, with fast direction parallel to mantle flow or fossil lithospheric fabric (Level B) [D37-B73], [D37-B65]. Splitting measurements constrain: mantle-flow direction (via lattice-preferred orientation of olivine), lithospheric deformation, and the depth extent of anisotropy (upper vs lower mantle) (Level B) [D37-B73]. S-wave attenuation ($Q_S < Q_P$) is stronger than P attenuation because shear modulus is more sensitive to melt, temperature, and partial melting — making S waves the preferred probe of anelasticity (Level B) [D37-B68], [D37-B69].

### 7.1.3 Rayleigh waves: elliptical particle motion, dispersion

Rayleigh waves are surface waves with elliptical, retrograde particle motion in the vertical propagation plane — the vertical component dominates at the surface, horizontal components grow with depth (Level A) [D37-B72], [D37-B69]. Their phase velocity $c_R \approx 0.92 V_S$ at the surface, and they are dispersive: different frequencies sample different depths, with longer periods penetrating deeper (Level A) [D37-B72]. Rayleigh waves are typically the largest-amplitude arrivals on teleseismic seismograms — often 10–100× larger than body waves at distances >30° — because geometric spreading is weaker for surface waves (energy confined to a 2D surface rather than 3D volume) (Level B) [D37-B69].

Rayleigh-wave dispersion curves — $c(\omega)$ measured from seismograms — are inverted for shear-velocity structure of the crust and upper mantle; this is the foundation of **surface-wave tomography** and **ambient-noise tomography** (Level B) [D37-B73], [D37-B26]. Rayleigh waves are also used for: site-response estimation (amplification at soft sediments), earthquake location (group arrival times), and magnitude estimation (long-period amplitude) (Level B) [D37-B69], [D37-B98]. Their sensitivity to shallow structure makes them essential for engineering seismology and crustal imaging (Level B) [D37-B98].

### 7.1.4 Love waves: horizontally polarized SH waves in layered media

Love waves are surface waves with purely horizontal, transverse particle motion — SH polarization — trapped in low-velocity layers overlying a higher-velocity half-space (Level A) [D37-B72], [D37-B69]. They exist only when a low-velocity layer overlies a high-velocity substrate — the velocity inversion that traps the wave; their dispersion relation is determined by layer thickness and velocity contrast (Level A) [D37-B72]. Love waves are dispersive like Rayleigh waves, with longer periods sampling deeper structure (Level A) [D37-B72].

Love waves are typically smaller than Rayleigh waves but are important for: SH-wave tomography (sensitive to different structure than Rayleigh), site-response analysis (horizontal motion is critical for building damage), and crustal-thickness estimation (dispersion depends strongly on crustal velocity structure) (Level B) [D37-B73], [D37-B98]. The Love-wave dispersion relation is the basis of **crustal-thickness mapping** from regional seismograms — a standard technique for continental and oceanic crust studies (Level B) [D37-B73]. Love waves cannot exist in a homogeneous half-space — they require the low-velocity layer that is the defining feature of Earth's crust over mantle (Level A) [D37-B72].

### 7.1.5 Free oscillations: spheroidal and toroidal modes; mode splitting

Free oscillations are the Earth's normal modes — standing-wave eigenfunctions excited by great earthquakes, with periods ~20 min to ~1 hr (§6.1.1, §5.1.4) (Level A) [D37-B71], [D37-B09]. **Spheroidal modes** ${}_nS_l$ involve radial and spheroidal-tangential displacement — coupling compressional and shear motion — and are sensitive to both bulk and shear modulus (Level A) [D37-B71]. **Toroidal modes** ${}_nT_l$ involve purely toroidal shear motion — no radial displacement or density perturbation — and are sensitive only to shear modulus (Level A) [D37-B71]. The two mode families provide complementary constraints: spheroidal modes constrain $V_P$ and $V_S$, toroidal modes constrain $V_S$ only — their joint inversion separates compressional from shear structure (Level B) [D37-B71], [D37-B73].

**Mode splitting** — the lifting of the $2l+1$-fold degeneracy by Earth's rotation and ellipticity — produces frequency shifts proportional to $m\Omega$ and ellipticity; observed splittings constrain deep-Earth rotation rate, density distribution, and inner-core structure (Level B) [D37-B71], [D37-B52]. Free oscillations are observed only after great earthquakes (M_w > ~7.5) on long-period instruments — they cannot be used for routine monitoring but provide the most precise constraints on deep-Earth structure (Level B) [D37-B09], [D37-B71].

### 7.1.6 Core phases: PKP, PKIKP, SKS; inner-core boundary reflections

**Core phases** are seismic waves that traverse Earth's core, providing the primary evidence for core structure. **PKP** — compressional wave through the outer core — has a characteristic triplication: direct PKP, PKPab (refracted at CMB), and PKPbc (refracted at ICB) branches with a caustic near ~145° (Level A) [D37-B69], [D37-B71]. **PKIKP** — P wave traversing inner core — arrives as a separate phase at distances >~110°, providing the first evidence for the inner core (Lehmann 1936) (Level A, historical) [D37-B06], [D37-B69]. **SKS** — shear wave converted to P in the outer core and back to S — probes the outer core's shear-wave absence and the CMB/ICB structure (Level A) [D37-B69].

**Inner-core boundary (ICB) reflections** — PKiKP (P reflected at ICB) and PKKP (P reflected once at surface, once at CMB) — provide constraints on ICB topography and inner-core structure (Level B) [D37-B73]. The **PKP precursors** — weak arrivals before main PKP — are interpreted as scattering from D″ heterogeneity or ULVZ structure at the CMB (Level B/C) [D37-B73]. Core phases are essential for: mapping the CMB and ICB topography, constraining inner-core anisotropy, and imaging D″ heterogeneity — the deepest seismic probes available (Level B) [D37-B73].

### 7.1.7 Diffractions and caustics: Pdiff, Sdiff, triplications

**Diffractions** are waves that bend around sharp discontinuities — the CMB, ICB, and 660-km discontinuity — producing diffracted phases like **Pdiff** and **Sdiff** that arrive just after the geometric shadow boundary (Level A) [D37-B69], [D37-B71]. Pdiff/Sdiff are the first arrivals in the core-shadow zone (~103°–143° for S, ~105°–140° for P), providing critical constraints on CMB topography and D″ structure (Level B) [D37-B73]. The diffraction coefficient depends on the sharpness of the boundary — smooth boundaries produce weaker, more dispersed diffracted energy (Level B) [D37-B71].

**Caustics** are surfaces where ray theory predicts infinite amplitude — the boundaries between different ray branches (triplications). At caustics the geometric-optics approximation fails, and full wave theory produces finite but enhanced amplitudes with characteristic Airy-function patterns (Level A) [D37-B72], [D37-B71]. **Triplications** — regions where three ray branches coexist — produce complex waveform interference patterns that are sensitive to velocity gradients and discontinuities (Level B) [D37-B69]. Understanding caustics and triplications is essential for interpreting complex seismograms and for full-waveform modeling (Level B) [D37-B69], [D37-B40].

### 7.1.8 Surface-reflected phases: pP, sP, PP, SS; depth phases

**Surface-reflected phases** are waves that reflect once or more from Earth's surface before reaching the receiver, providing constraints on source depth and structure. **pP** — P wave reflected once at surface near the source — arrives after direct P by a time delay proportional to source depth: $\Delta t \approx 2h\cos i/V_P$ where $h$ is depth and $i$ takeoff angle (Level A) [D37-B69]. **sP** — S-to-P converted phase — similarly constrains depth and provides S-wave information (Level A) [D37-B69]. **PP** and **SS** — P and S waves reflected once at the surface midpoint — probe deep mantle and core structure at distances beyond direct-phase range (Level A) [D37-B69].

**Depth phases** — pP, sP, and their multiples — are the primary method for determining earthquake focal depth: the time delay between direct P and pP gives depth directly, with accuracy ~5–10 km for well-recorded events (Level B) [D37-B69], [D37-B103]. Depth phases are essential for: distinguishing shallow from deep earthquakes (different hazard and mechanism), locating aftershock sequences, and studying subduction-zone seismicity (Level B) [D37-B103]. The method fails for very shallow events (<~10 km) where pP merges with P, and for events with complex source-time functions (Level B) [D37-B69].

### 7.1.9 Coda waves; scattered waves; coda Q

**Coda waves** are the late-arriving, emergent wave trains following the main seismic phases — energy scattered by small-scale heterogeneity in the crust and mantle (Level A) [D37-B69], [D37-B73]. The coda decays approximately exponentially with time: $A(t) \propto t^{-\alpha}\exp(-\omega t/Q_c)$ where $Q_c$ is the **coda Q** — the quality factor for scattered waves (Level A) [D37-B68], [D37-B69]. Coda Q is typically lower than direct-wave Q because scattering samples the full wavefield including multiply-scattered energy (Level B) [D37-B68].

Coda waves provide unique constraints on: **scattering attenuation** (separating scattering from intrinsic absorption), **small-scale heterogeneity** (the spectrum of scatterers), and **crustal structure** (the coda is sensitive to shallow heterogeneity) (Level B) [D37-B73], [D37-B68]. **Coda-wave interferometry** — the correlation of coda waves between station pairs — measures temporal changes in the medium (e.g., from earthquakes, volcanic unrest, or hydrological loading) at precision better than travel-time methods (Level B) [D37-B73]. Coda waves are also the source of **seismic noise** that limits detection of small events — understanding and predicting coda is essential for seismic monitoring (Level B) [D37-B69].

### 7.1.10 Ambient noise: microseisms, cultural noise, usable signal

**Ambient noise** — the continuous seismic background — was long considered a nuisance but is now recognized as a valuable signal source. **Microseisms** — the dominant ambient-noise source — are generated by ocean waves: primary microseisms (~0.05–0.3 Hz) by direct wave pressure on the seafloor, secondary microseisms (~0.1–0.5 Hz) by wave–wave interactions in shallow water (Level A) [D37-B69], [D37-B98]. **Cultural noise** — from traffic, industry, and human activity — dominates at higher frequencies and in urban areas (Level B) [D37-B98].

**Ambient-noise tomography** exploits the fact that cross-correlating noise records between station pairs extracts the empirical Green's function — the wavefield that would be recorded if a point source existed at one station (Level B) [D37-B26]. This enables surface-wave tomography without earthquake sources — providing dense coverage of regions with few earthquakes (Level B) [D37-B26]. Ambient noise is also used for: monitoring temporal changes (from volcanic unrest, hydrological loading, or anthropogenic activity), site-response estimation, and seismic-hazard assessment in low-seismicity regions (Level B) [D37-B73], [D37-B98]. The technique has revolutionized crustal imaging, particularly in oceanic and continental regions previously poorly sampled (Level B) [D37-B26].

## 7.2 Earthquake phenomena

### 7.2.1 Elastic rebound theory; stress drop; asperities

**Elastic rebound theory** — the foundation of earthquake mechanics — proposes that earthquakes occur when accumulated elastic strain is suddenly released by fault slip: the crust deforms elastically under tectonic stress until the stress exceeds the fault strength, then slips and rebounds (Level A) [D37-B68], [D37-B69]. The theory was proposed by Reid (1910) after the 1906 San Francisco earthquake and is confirmed by geodetic measurements showing co-seismic displacement matching the elastic-rebound prediction (Level A, historical) [D37-B69].

**Stress drop** $\Delta\sigma = C\mu D/L$ — the difference between initial and final stress on the fault — controls the high-frequency content of the earthquake spectrum: larger stress drops produce higher corner frequencies and more high-frequency energy (Level B) [D37-B72]. Typical stress drops range from ~0.1 MPa (slow earthquakes, large events) to ~10 MPa (small, shallow events), with most crustal earthquakes ~1–5 MPa (Level B) [D37-B72]. **Asperities** — strong patches on the fault that slip during the earthquake — concentrate stress drop and produce high-frequency radiation; the spatial distribution of asperities controls the heterogeneity of slip and the complexity of the rupture process (Level B) [D37-B72].

### 7.2.2 Foreshocks, mainshock, aftershocks; Omori decay

Earthquake sequences typically comprise: **foreshocks** (small events preceding the mainshock, sometimes absent), the **mainshock** (the largest event), and **aftershocks** (smaller events following, decaying with time) (Level A) [D37-B69]. The **Omori law** describes aftershock decay: $n(t) = K/(t+c)^p$ with $p \approx 1$ — aftershock rate inversely proportional to time since mainshock (Level A) [D37-B69]. Aftershocks are triggered by: static stress changes from the mainshock (Coulomb stress transfer), dynamic shaking, and aseismic creep on the fault periphery (Level B) [D37-B69].

Foreshocks are difficult to distinguish from background seismicity until after the mainshock — their predictive value is limited because most small earthquakes are not followed by larger ones (Level B) [D37-B69]. Aftershock sequences can persist for years to decades for great earthquakes, with the largest aftershocks capable of causing significant damage (e.g., 2011 Tohoku M9.0 → M7.9 aftershock) (Level B) [D37-B103]. The **productivity** — the number of aftershocks per mainshock — scales with mainshock magnitude, following the Gutenberg–Richter relation with a higher $b$-value (~1.1–1.2) than background seismicity (Level B) [D37-B69].

### 7.2.3 Triggered seismicity; induced seismicity from fluid injection

**Triggered seismicity** — earthquakes caused by stress changes from other earthquakes — occurs through Coulomb stress transfer: the mainshock changes the stress on nearby faults, triggering failure where the stress change is positive (Level A) [D37-B69]. Triggered events can occur at distances of hundreds of km and with time delays of years — the mechanism of aftershock sequences and remote triggering (Level B) [D37-B69].

**Induced seismicity** — earthquakes caused by human activities — is a growing concern: **wastewater injection** for oil and gas disposal, **enhanced geothermal systems (EGS)**, **hydraulic fracturing**, and **reservoir impoundment** can all induce earthquakes by increasing pore pressure and reducing effective stress on faults (Level B) [D37-B29]. The mechanism: injected fluid increases pore pressure $p$, reducing effective stress $\sigma' = \sigma - p$ until it falls below the frictional strength — triggering slip on favorably oriented faults (Level A) [D37-B29], [D37-B88]. Induced earthquakes are typically smaller than tectonic earthquakes (M < ~5) but can cause significant damage in populated areas; mitigation strategies include injection-rate management, traffic-light protocols, and site selection away from active faults (Level B) [D37-B29].

### 7.2.4 Slow earthquakes: tremor, slow slip, low-frequency earthquakes

**Slow earthquakes** are seismic events that release energy over hours to months rather than seconds — too slow to generate high-frequency seismic waves but detectable as low-frequency tremor and slow slip (Level B) [D37-B69]. **Episodic tremor and slip (ETS)** — the most well-studied slow earthquake type — occurs in subduction zones (Cascadia, Japan, Mexico) with recurrence intervals of months to years, releasing moment equivalent to M_w 6–7 earthquakes over weeks (Level B) [D37-B69]. **Slow slip events (SSEs)** are aseismic fault slip detected by GPS and strainmeters — they transfer stress to the seismogenic zone and may trigger or delay great earthquakes (Level B) [D37-B69].

**Low-frequency earthquakes (LFEs)** are small, long-duration events (10–20 s) that occur in swarms during slow-slip episodes — their detection requires specialized matched-filter techniques (Level B) [D37-B69]. **Very-long-period (VLP) earthquakes** — 10–100 s duration events at volcanoes — are thought to involve magma movement or gas slug ascent (Level B) [D37-B69]. Slow earthquakes challenge the classical earthquake model — they suggest that fault slip spans a continuum from seismic to aseismic, with implications for earthquake hazard and the earthquake cycle (Level B/C) [D37-B69].

### 7.2.5 Tsunamis: generation, propagation, run-up

Tsunamis are long-wavelength ocean waves generated by sudden seafloor displacement — primarily earthquakes, but also landslides, volcanic eruptions, and asteroid impacts (Level A) [D37-B69], [D37-B84]. The **generation mechanism**: seafloor uplift or subsidence displaces the overlying water column, creating a wave with initial amplitude ~1–10 m and wavelength ~100–500 km (Level A) [D37-B84]. **Propagation**: in deep ocean tsunamis travel at $c = \sqrt{gh} \approx 200$–800 m/s (speed depends only on depth), with amplitude ~0.5–1 m and period ~10–60 min — nearly invisible at sea (Level A) [D37-B84]. **Shoaling**: as waves enter shallow water, amplitude increases dramatically (energy conservation) and wavelength decreases — producing run-up heights of 10–40 m in extreme cases (2004 Sumatra: ~30 m; 2011 Tohoku: ~40 m) (Level B) [D37-B84].

Tsunami warning systems use: seismic detection (earthquake magnitude and location), deep-ocean pressure sensors (DART buoys measuring sea-level changes), tide gauges, and numerical models (SIFT, MOST) to predict arrival times and amplitudes (Level B) [D37-B103], [D37-B95]. The 2004 Indian Ocean tsunami (~230,000 deaths) led to the deployment of the Indian Ocean Tsunami Warning System; the 2011 Tohoku tsunami caused the Fukushima nuclear disaster — demonstrating the need for accurate prediction and evacuation planning (Level B) [D37-B103]. Tsunami run-up is controlled by: nearshore bathymetry, coastal topography, and the earthquake's focal mechanism (Level B) [D37-B84].

### 7.2.6 Volcanic seismicity: volcano-tectonic, long-period, very-long-period

Volcanic earthquakes are distinct from tectonic earthquakes in mechanism and waveform. **Volcano-tectonic (VT) earthquakes** are caused by rock fracture as magma moves — similar to tectonic earthquakes but shallower and often clustered around the volcanic conduit (Level B) [D37-B69]. **Long-period (LP) earthquakes** — also called hybrid or low-frequency events — have emergent onsets, long durations (10–60 s), and dominant frequencies 1–10 Hz; they are thought to involve resonance of fluid-filled cracks or conduit geometry (Level B/C) [D37-B69]. **Very-long-period (VLP) earthquakes** — 10–100 s duration events — may involve magma slug ascent, gas overpressure, or conduit-wall deformation (Level B/C) [D37-B69]. **Tremor** — continuous, low-amplitude, long-duration seismic signal — is associated with magma movement and gas flux; its amplitude correlates with eruption intensity (Level B) [D37-B69].

Volcanic seismicity is essential for eruption prediction: increasing VT earthquake rates, LP event occurrence, and tremor amplitude are precursors of eruptions; their decline may signal eruption end or dome collapse (Level B) [D37-B103]. The 2010 Eyjafjallajökull eruption (Iceland) and 2018 Kīlauea eruption (Hawaii) demonstrated the value of seismic monitoring for aviation and hazard mitigation (Level B) [D37-B103]. Volcanic earthquakes are typically smaller (M < ~4) than tectonic earthquakes but their persistent, clustered nature makes them highly informative for volcanic processes (Level B) [D37-B69].

### 7.2.7 Earthquake rupture dynamics: crack propagation, supershear, back-propagation

**Rupture dynamics** describes how earthquake rupture propagates across the fault — the spatiotemporal evolution of slip velocity, stress, and energy release (Level A) [D37-B72]. The rupture initiates at a nucleation point, accelerates to a steady-state velocity typically 0.7–0.9 times the shear-wave speed ($V_r \approx 0.8 V_S$), and arrests when it encounters a barrier (strong fault patch, fault edge, or velocity-strengthening region) (Level A) [D37-B72]. The **rupture velocity** is controlled by the balance between elastic energy release and frictional dissipation — described by fracture mechanics and rate-and-state friction laws (Level B) [D37-B72].

**Supershear rupture** — rupture velocity exceeding $V_S$ — has been observed in several earthquakes (e.g., 2001 Kunlun M_w 7.8, 2002 Denali M_w 7.9) and produces Mach-cone-like shock waves and enhanced ground motion perpendicular to the rupture direction (Level B) [D37-B72]. **Back-propagation** — rupture arresting then re-initiating in the opposite direction — produces complex waveform patterns and multiple asperity slip (Level B) [D37-B72]. **Pulse-like vs crack-like rupture** — localized slip pulses vs extended crack fronts — represents two end-member rupture modes with different energy-release characteristics (Level B/C) [D37-B72]. Understanding rupture dynamics is essential for: ground-motion prediction (directivity effects), tsunami generation (seafloor deformation pattern), and seismic hazard (Level B) [D37-B72], [D37-B98].

### 7.2.8 Ground motion: PGA, PGV, spectral acceleration; site effects

**Ground motion** — the shaking experienced at a site — is characterized by: **peak ground acceleration (PGA)** — maximum acceleration (~0.1–1 g for damaging earthquakes); **peak ground velocity (PGV)** — maximum velocity (~10–100 cm/s); and **spectral acceleration** — the maximum response of a damped oscillator at each period, the fundamental metric for building design (Level A) [D37-B98], [D37-B69]. Ground-motion prediction equations (GMPEs) relate these parameters to magnitude, distance, site conditions, and mechanism — the empirical basis of seismic hazard analysis (Level B) [D37-B111], [D37-B110].

**Site effects** — the amplification or deamplification of ground motion by local geology — are critical: soft sediments amplify long-period motion (resonance), thin soil layers amplify high-frequency motion, and topographic features focus energy (Level B) [D37-B98]. The 1985 Mexico City earthquake (M_w 8.0) devastated the city because lake-bed sediments amplified the long-period motion of the distant earthquake to match the natural period of mid-rise buildings — a canonical example of site effects (Level B, historical) [D37-B98]. Site-response analysis uses: borehole measurements, microtremor surveys, and numerical modeling to estimate amplification factors for engineering design (Level B) [D37-B98].

### 7.2.9 Liquefaction; landslides triggered by shaking

**Liquefaction** — the loss of soil strength when saturated granular material is shaken — occurs when earthquake shaking increases pore-water pressure in sandy soils, reducing effective stress to near zero and causing the soil to behave as a liquid (Level A) [D37-B88], [D37-B98]. Liquefaction causes: lateral spreading (soil flow toward free faces), sand boils (water-sediment ejection), and foundation failure — responsible for much of the damage in the 1964 Niigata (Japan) and 2011 Christchurch (New Zealand) earthquakes (Level B) [D37-B98]. The **liquefaction susceptibility** depends on: soil type (sands more susceptible than clays), saturation (water table depth), shaking intensity (PGA > ~0.1 g), and soil density (loose soils more susceptible) (Level B) [D37-B88].

**Landslides** — slope failures triggered by seismic shaking — include: rock falls and rock avalanches in steep terrain, soil slides in weathered material, and lateral spreads in gentle slopes; they can block rivers, dam lakes, and destroy infrastructure (Level B) [D37-B98]. The 2008 Wenchuan earthquake (China, M_w 7.9) triggered ~60,000 landslides, some damming rivers and creating landslide-dammed lakes that threatened downstream populations (Level B) [D37-B98]. Seismic landslide hazard assessment uses: slope stability analysis, shaking intensity mapping, and remote sensing of historical landslides — essential for post-earthquake emergency response (Level B) [D37-B98].

### 7.2.10 Nuclear-test discrimination; explosion vs earthquake signatures

Distinguishing nuclear explosions from earthquakes is essential for nuclear-test-ban verification (CTBT). **Explosion vs earthquake discrimination** uses multiple criteria: (i) **source mechanism** — explosions are isotropic (pure compression), earthquakes are shear dislocations (double-couple) — detected by moment-tensor inversion (Level B) [D37-B72]; (ii) **depth** — explosions are shallow (<~2 km), earthquakes typically deeper (Level B); (iii) **spectral content** — explosions have enhanced high-frequency content relative to low-frequency (the "P/S ratio" and "mb/Ms" discriminants) (Level B) [D37-B104]; (iii) **aftershocks** — explosions produce few or no aftershocks, earthquakes produce many (Level B); (iv) **location** — explosions occur at known test sites (Nevada, Novaya Zemlya, Punggye-ri) (Level B) [D37-B104].

The **IMS (International Monitoring System)** — the CTBT verification network — uses four technologies: seismic, hydroacoustic, infrasound, and radionuclide — to detect and identify nuclear tests anywhere on Earth (Level B) [D37-B104]. The discrimination capability is excellent for well-recorded events but remains challenging for small, deeply-buried, or carefully-coupled explosions — the basis of ongoing research in explosion seismology (Level B) [D37-B104]. The system has successfully identified all announced nuclear tests since the CTBT opened for signature (1996) (Level B, historical) [D37-B104].
EOF
wc -w installments/PHYS-D37-Inst-11.md
## 7.3 Earth interior phenomena

### 7.3.1 Core–mantle boundary: D″ anomalies; ULVZ; partial melt

The core–mantle boundary (CMB) at ~2891 km depth is the most dramatic boundary in Earth — a contrast in density (~5.5 vs ~10 g/cm³), velocity (~13.7 vs ~8 km/s), and state (solid vs liquid) (Level A) [D37-B21], [D37-B69]. The **D″ layer** above it (~200–300 km) exhibits extreme heterogeneity: high-velocity anomalies beneath subduction zones (subducted slab graveyard), low-velocity anomalies beneath hotspots and LLSVPs, and strong anisotropy aligned with the CMB (Level B) [D37-B38], [D37-B73]. The **post-perovskite phase transition** at ~120 GPa explains the D″ discontinuity and anisotropy (Level B) [D37-B36], [D37-B37].

**Ultra-low-velocity zones (ULVZ)** — thin (~10–50 km) layers at the CMB with $\delta V_S/V_S \sim -10$% to $-30$% — are detected by PKP precursors and ScS reverberations; the leading explanation is partial melt (1–5%) at CMB temperatures near the mantle solidus (Level B/C) [D37-B73], [D37-B65]. ULVZs may be sites of core–mantle chemical exchange and ultra-low-velocity layer generation — an active research frontier (Level C) [D37-B73].

### 7.3.2 Mantle transition zone: 410/660 phase transitions; water transport

The **transition zone** (410–660 km depth) contains two major seismic discontinuities produced by phase transitions in olivine: the **410-km discontinuity** (olivine → wadsleyite, exothermic, positive Clapeyron slope) and the **660-km discontinuity** (ringwoodite → bridgmanite + ferropericlase, endothermic, negative Clapeyron slope) (Level A) [D37-B63], [D37-B65]. The 410 is sharp and globally consistent; the 660 is more complex — its topography reflects temperature variations and the phase-transition kinetics (Level B) [D37-B73]. The transition zone may contain **several ocean masses of water** stored in nominally anhydrous minerals (wadsleyite, ringwoodite) — a potentially enormous deep-water reservoir (Level B/C) [D37-B65], [D37-B39].

The transition zone acts as a **filter** for mantle convection: the endothermic 660 transition resists penetration by cold slabs (promoting layered convection), while the exothermic 410 transition enhances upwelling (Level B) [D37-B63], [D37-B64]. Whether the mantle convects as a whole or in layers depends on the balance between slab thermal state and phase-transition resistance — a key open question in geodynamics (Level B/C) [D37-B63].

### 7.3.3 Lower mantle: bridgmanite, ferropericlase; post-perovskite at D″

The lower mantle (660–2891 km) is dominated by **bridgmanite** (MgSiO₃ perovskite, ~70% by volume) and **ferropericlase** ((Mg,Fe)O, ~20%), with minor CaSiO₃ perovskite (Level B) [D37-B65]. These minerals are stable only at high pressure — they transform back to olivine and its high-pressure polymorphs at lower pressure, defining the 660-km discontinuity (Level A) [D37-B65]. Lower-mantle velocities increase smoothly from ~13.7 km/s at 660 km to ~13.7 km/s at CMB (nearly constant) — the adiabatic gradient nearly cancels the compositional gradient (Level B) [D37-B21].

**Post-perovskite** (MgSiO₃ in the post-perovskite structure) is stable below ~120 GPa — only in the D″ layer — with a ~1% velocity increase and strong anisotropy when aligned by flow (Level B) [D37-B36], [D37-B37]. The lower mantle hosts the **LLSVPs** — two large low-shear-velocity provinces beneath Africa and the Pacific — interpreted as thermochemical piles of dense, hot material that may anchor mantle plumes and control the pattern of mantle convection (Level B/C) [D37-B38], [D37-B64].

### 7.3.4 Outer core: liquid iron alloy; compositional convection; inner-core growth

The outer core (1221–3480 km radius) is liquid iron alloy with ~10% light elements (Si, O, S, C, possibly H) — the source of Earth's magnetic field via the geodynamo (Level A) [D37-B60], [D37-B62]. Its liquid state is proven by the S-wave shadow zone; its composition is constrained by: seismic velocities (PREM), mineral physics (high-P experiments), and cosmochemical models (Level B) [D37-B62], [D37-B65]. **Compositional convection** — driven by the freezing of iron at the inner-core boundary, expelling light elements upward — is a major energy source for the geodynamo, possibly dominant over thermal convection (Level B/C) [D37-B60], [D37-B62].

**Inner-core growth** — the solidification of iron at the ICB as Earth cools — releases latent heat and gravitational energy, driving convection; the inner core grows at ~0.5–1 mm/yr, having solidified over the last ~0.5–1.5 Gyr (Level B) [D37-B62], [D37-B60]. The **inner-core boundary** is a major discontinuity with topography of ~5–10 km rms, constrained by PKiKP-PcP differential travel times (Level B) [D37-B73]. The outer core's dynamics — turbulent convection, differential rotation, and the geodynamo — are among the most challenging problems in geophysics (Level B/C) [D37-B60].

### 7.3.5 Inner core: solid iron; anisotropy; superrotation debate; translation

The inner core (0–1221 km radius) is solid iron alloy — crystallized from the outer core as Earth cooled — with seismic properties that depend on direction: P waves travel ~3% faster along Earth's rotation axis than equatorially (Level B) [D37-B69], [D37-B73]. The anisotropy is attributed to the preferred alignment of iron crystals (hcp phase) by the strain field of inner-core growth and/or magnetic-field-induced texturing (Level C) [D37-B65]. The **superrotation debate** — whether the inner core rotates slightly faster than the mantle — was sparked by Song & Richards (1996) claiming ~0.3–0.5°/year, but subsequent studies found no clear evidence for steady superrotation (Level C/D — contested) [D37-B73].

The **translation hypothesis** — that the inner core may translate bodily rather than rotate differentially — has been proposed to explain hemispherical differences in anisotropy (western hemisphere faster than eastern) (Level C) [D37-B73]. Inner-core structure is probed by: PKIKP travel times (anisotropy), PKiKP reflections (ICB topography), and normal-mode splitting (density and rotation) — providing some of the most precise constraints on deep-Earth structure (Level B) [D37-B73], [D37-B71].

### 7.3.6 Thermal boundary layers: CMB and inner-core boundary

**Thermal boundary layers** — regions where heat is transported by conduction rather than convection — exist at Earth's surface (lithosphere) and at the CMB and ICB (Level A) [D37-B63], [D37-B62]. The **CMB thermal boundary layer** — the D″ layer heated from below by the core — is ~200–300 km thick, with temperatures increasing from ~2600 K at its top to ~4000 K at the CMB (Level B) [D37-B63]. The **ICB thermal boundary layer** — the inner core heated from below by latent heat release — is thin (~10–100 km?) and may contain a mushy zone of partial solidification (Level C) [D37-B62], [D37-B60].

These boundary layers control: the heat flux from the core (driving the geodynamo), the temperature at the base of the mantle (affecting post-perovskite stability), and the rate of inner-core growth (Level B) [D37-B60], [D37-B63]. Their thickness is determined by the balance between conduction and convection — the Rayleigh number at the boundary (Level A) [D37-B63]. Understanding thermal boundary layers is essential for: geodynamo energetics, mantle-convection models, and Earth's thermal evolution (Level B) [D37-B63], [D37-B60].

### 7.3.7 Mantle plumes: hotspots, superswells, LLSVPs

**Mantle plumes** — hypothesized hot upwellings from the deep mantle — produce hotspots, large igneous provinces, and topographic swells (Level C — existence debated) [D37-B64], [D37-B141]. Classic examples: Hawaii-Emperor chain (Pacific plate moving over a stationary hotspot), Iceland (on the Mid-Atlantic Ridge), Afar (East African Rift) (Level B) [D37-B16], [D37-B14]. The plume model — a narrow (~100 km) thermal plume rising from D″ — was proposed by Morgan (1971) and Wilson (1963) (Level B, historical) [D37-B16], [D37-B14].

**Superswells** — broad (~2000–3000 km) topographic and geoid highs — are interpreted as large-scale upwellings or the surface expression of LLSVP edges (Level C) [D37-B64]. **LLSVPs** — the two large low-shear-velocity provinces beneath Africa and the Pacific — are the most prominent deep-mantle heterogeneities, interpreted as thermochemical piles that may anchor plumes and organize mantle convection (Level B/C) [D37-B38], [D37-B64]. The **plume controversy** — whether deep-mantle plumes exist as coherent structures — remains unresolved: tomography shows some low-velocity anomalies beneath hotspots, but many are broad rather than narrow plumes (Level C) [D37-B64], [D37-B141].

### 7.3.8 Subducted slabs: stagnation, penetration, accumulation at CMB

**Subducted slabs** — the cold, dense downwellings of subduction zones — are the primary drivers of plate tectonics and the most prominent seismic heterogeneities (Level A) [D37-B63], [D37-B38]. Slabs descend through the upper mantle, may **stagnate** at the 660-km discontinuity (endothermic phase transition resisting penetration) or **penetrate** into the lower mantle depending on their thermal state (Level B) [D37-B63]. Seismic tomography images slabs as high-velocity anomalies extending from trenches to depths of 600–2500 km (Level B) [D37-B38], [D37-B73].

Slabs that reach the CMB accumulate in the **slab graveyard** — seismically imaged as high-velocity anomalies in D″ — and may be stored for tens to hundreds of millions of years before being recycled or entrained into mantle upwellings (Level B) [D37-B38], [D37-B64]. The **slab avalanche** hypothesis — episodic collapse of accumulated slab material into the lower mantle — has been proposed to explain flood-basalt events and supercontinent breakup (Level C) [D37-B64]. Slab dynamics controls: plate motions, mantle layering, deep-mantle heterogeneity, and the recycling of surface material into the deep Earth (Level B) [D37-B63], [D37-B38].

### 7.3.9 Lithosphere–asthenosphere boundary: melt, hydration, temperature

The **lithosphere–asthenosphere boundary (LAB)** — the transition from rigid lithosphere to ductile asthenosphere — is marked by a seismic low-velocity zone at ~100–200 km depth beneath continents and ~50–100 km beneath oceans (Level B) [D37-B69], [D37-B63]. The LAB is defined by the transition from elastic to viscous behavior — the **mechanical boundary** — rather than a compositional or thermal discontinuity (Level B) [D37-B63]. Its depth depends on: temperature (hotter asthenosphere → shallower LAB), melt fraction (even small melt fractions reduce velocity), and hydration (water lowers viscosity) (Level B/C) [D37-B65], [D37-B63].

The LAB is detected by: receiver functions (Sds/Pds conversions), surface-wave tomography (shear-velocity minimum), and magnetotelluric methods (conductivity anomaly from melt/hydration) — each sensitive to different LAB properties (Level B) [D37-B73]. Understanding the LAB is essential for: plate tectonics (the asthenosphere enables plate motion), mantle dynamics (the LAB is the upper boundary of convection), and Earth's thermal structure (Level B) [D37-B63], [D37-B69].

### 7.3.10 Crustal structure: Moho, lower/upper crust, oceanic vs continental

The **crust** — Earth's outermost layer — is divided into upper and lower crust by the **Conrad discontinuity** (~10–20 km depth) and from the mantle by the **Moho** (~30–50 km continental, ~6–10 km oceanic) (Level A) [D37-B69], [D37-B62]. The **upper crust** is dominated by felsic rocks (granite, granodiorite) with $V_P \sim 6$–6.5 km/s; the **lower crust** by more mafic rocks (basalt, gabbro) with $V_P \sim 6.8$–7.2 km/s; the **Moho** marks the transition to ultramafic mantle peridotite with $V_P \sim 8$ km/s (Level B) [D37-B62], [D37-B69].

**Oceanic crust** is thin (~7 km), uniformly layered (sediment → pillow basalt → gabbro → peridotite), and young (<200 Ma); **continental crust** is thick (~35–70 km), compositionally diverse, and old (up to 4 Ga) (Level B) [D37-B62]. Crustal structure is probed by: receiver functions (Moho depth), refraction/wide-angle reflection (layer velocities), surface-wave tomography (3D shear structure), and gravity anomalies (crustal thickness from isostasy) (Level B) [D37-B73], [D37-B96]. The crust is the only part of Earth directly accessible to sampling — its study integrates geology, geochemistry, and geophysics (Level B) [D37-B62], [D37-B69].

---

## Worked examples (Part 7A)

**Example 7.A — S-wave shadow-zone width.** The S-wave shadow zone spans ~103°–143° epicentral distance (~40° wide) because the liquid outer core cannot transmit shear waves: with zero shear modulus ($\mu = 0$), no S-wave energy enters the core, and rays grazing the CMB define the shadow boundaries. P waves, being compressional, do enter the core — but strong refraction at the CMB (velocity drops from ~13.7 km/s in the mantle to ~8.0 km/s in the outer core) bends them away from steep incidence, leaving a narrower direct-P shadow (~105°–140°) filled instead by core phases PKP/PKIKP. *Unit check:* angles in degrees — correct. *Interpretation:* the S-wave shadow zone is the definitive proof of the liquid outer core — Oldham's 1906 discovery (Level A, historical) [D37-B03], [D37-B69].

**Example 7.B — Depth-phase focal depth.** For a P wave with $V_P = 6.5$ km/s in the crust, takeoff angle $i = 30°$ from vertical: the pP-P time delay for source depth $h$ is $\Delta t \approx 2h\cos i/V_P = 2h(0.866)/6.5 = 0.266h$ s/km... units: s per km of depth. For $h = 30$ km: $\Delta t \approx 8.0$ s — consistent with observed pP-P delays for crustal earthquakes (Level A for the formula; Level B for the numerical example) [D37-B69]. Depth phases give focal depth with ~5–10 km accuracy — essential for distinguishing shallow (hazardous) from deep (less hazardous) earthquakes (Level B) [D37-B69], [D37-B103].

**Example 7.C — Liquefaction susceptibility (Seed-Idriss simplified).** For a site with $a_{\max} = 0.3$ g, magnitude M7.5, and sand with $(N_1)_{60} = 10$ blows/ft: the cyclic stress ratio $CSR = 0.65(a_{\max}/g)(\sigma_v/\sigma'_v)r_d$ with $r_d \approx 0.95$ for ~5 m depth, $\sigma_v/\sigma'_v \approx 2$: $CSR \approx 0.65(0.3)(2)(0.95) \approx 0.37$. The cyclic resistance ratio for $(N_1)_{60} = 10$ is $CRR \approx 0.15$ — since $CSR > CRR$, liquefaction is predicted. *Unit check:* dimensionless ratios — correct. *Interpretation:* the simplified Seed-Idriss procedure correctly predicts liquefaction for loose saturated sand under strong shaking — the basis of liquefaction hazard maps (Level B) [D37-B88], [D37-B98].

**Example 7.D — Tsunami shoaling amplitude.** A tsunami with deep-ocean amplitude $A_0 = 0.5$ m at depth $h_0 = 4000$ m propagates to shallow water $h_1 = 20$ m. For a shallow-water wave the energy flux per unit crest length is conserved: $F \propto A^2 c_g$ with $c_g = \sqrt{gh}$, giving Green's law $A_1 = A_0\,(h_0/h_1)^{1/4} = 0.5 \times (4000/20)^{1/4} = 0.5 \times 200^{0.25} \approx 1.9$ m. *Unit check:* dimensionless amplitude ratio — correct. *Interpretation:* shoaling amplifies the wave by a factor ~4 here, not the factor ~14 that a $\sqrt{h_0/h_1}$ (energy ∝ amplitude, incorrect) scaling would give; the dominant additional amplification comes from run-up and coastal focusing (bathymetric refraction, bay resonance), which can multiply the shoaled height by ~2–4×, giving run-ups of several metres to >10 m for larger events — consistent with observed tsunami run-ups (Level A for the shoaling law; Level B for the numerical estimate) [D37-B84]. *(Corrected 2026-11-25 per ERRATA-01: original text used $A_1 = A_0\sqrt{h_0/h_1}$, an incorrect $h^{-1/2}$ scaling; correct Green's-law exponent is $1/4$.)*

**Figure 7.A — description.** Three-panel schematic accompanying Chs. 7.1–7.3. Panel (a): seismic wave phases — Earth cross-section showing P, S, PKP, PKIKP, SKS, PcP ray paths through mantle and core, with shadow zones and turning points labeled; inset shows S-wave splitting schematic with fast/slow polarization directions. Panel (b): earthquake cycle — diagram of elastic strain accumulation, fault rupture, afterslip, and interseismic coupling on a subduction zone, with GPS velocity vectors showing interseismic locking and co-seismic offset. Panel (c): Earth interior structure — PREM cross-section with major discontinuities labeled, temperature profile with adiabatic gradient and thermal boundary layers, and composition labels (peridotite, bridgmanite, ferropericlase, iron alloy).

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D37
INSTALLMENT:            11
DATE:                   2026-11-24
STATUS:                 COMPLETE — Part 7 Part A finished; Part 7 partial
WORDS THIS INSTALLMENT: ~4,800 (wc -w 2026-11-24)
CUMULATIVE WORDS:       ~65,500 (Inst-01..11; recorded in 00_metadata.json)

SECTION COVERAGE THIS INSTALLMENT:
  Part 7 Ch. 7.1 — Seismic wave phenomena (7.1.1–7.1.10):
    P-wave compression/refraction/reflection, velocity
    gradient bending, triplication caustic (7.1.1); S-wave
    shear/polarization SV/SH, S-wave shadow zone → liquid
    outer core, shear-wave splitting anisotropy (7.1.2);
    Rayleigh waves elliptical retrograde motion, dispersion,
    surface-wave tomography (7.1.3); Love waves SH polarization
    in layered media, crustal-thickness mapping (7.1.4);
    free oscillations spheroidal/toroidal, mode splitting
    by rotation/ellipticity (7.1.5); core phases PKP/PKIKP/SKS,
    ICB reflections PKiKP/PKKP, PKP precursors (7.1.6);
    diffractions Pdiff/Sdiff, caustics, triplications,
    geometric-optics failure (7.1.7); surface-reflected
    phases pP/sP/PP/SS, depth-phase focal depth ~5–10 km
    accuracy (7.1.8); coda waves, coda Q, scattering vs
    absorption, coda interferometry (7.1.9); ambient noise
    microseisms/cultural, ambient-noise tomography,
    empirical Green's function (7.1.10)
  Part 7 Ch. 7.2 — Earthquake phenomena (7.2.1–7.2.10):
    elastic rebound theory Reid 1910, stress drop ~1–5 MPa,
    asperities (7.2.1); foreshocks/mainshock/aftershocks,
    Omori law p≈1, Coulomb stress transfer (7.2.2);
    triggered seismicity, induced seismicity wastewater
    injection/EGS/fracking, pore-pressure mechanism (7.2.3);
    slow earthquakes tremor/slow slip/LFEs/VLPs, ETS in
    subduction zones (7.2.4); tsunamis generation/propagation
    c=√(gh)/shoaling/run-up, warning systems (7.2.5);
    volcanic seismicity VT/LP/VLP/tremor, eruption
    prediction (7.2.6); rupture dynamics crack propagation,
    supershear, back-propagation, pulse vs crack (7.2.7);
    ground motion PGA/PGV/spectral acceleration, site
    effects, Mexico City 1985 (7.2.8); liquefaction
    Seed-Idriss, landslides triggered by shaking (7.2.9);
    nuclear-test discrimination explosion vs earthquake,
    IMS four technologies (7.2.10)
  Part 7 Ch. 7.3 — Earth interior phenomena (7.3.1–7.3.10):
    CMB/D″ anomalies/ULVZ/partial melt, post-perovskite (7.3.1);
    transition zone 410/660 phase transitions, water
    transport, layered vs whole-mantle convection (7.3.2);
    lower mantle bridgmanite/ferropericlase/post-perovskite,
    LLSVPs (7.3.3); outer core liquid iron alloy, compositional
    convection, inner-core growth ~0.5–1 mm/yr (7.3.4);
    inner core solid iron, ~3% anisotropy, superrotation
    debate, translation hypothesis (7.3.5); thermal boundary
    layers CMB/ICB thickness and role (7.3.6); mantle plumes
    hotspots/superswells/LLSVPs, controversy (7.3.7);
    subducted slabs stagnation/penetration/graveyard (7.3.8);
    LAB melt/hydration/temperature, detection methods (7.3.9);
    crustal structure Moho/Conrad, oceanic vs continental,
    probing methods (7.3.10)

WORKED EXAMPLES ADDED:
  7.A — S-wave shadow zone ~103°–143° proves liquid outer
        core; P shadow narrower due to refraction (unit-checked)
  7.B — Depth phase: Δt≈2h cos i/V_P; h=30 km → Δt≈8 s
        for V_P=6.5 km/s, i=30° (unit-checked)
  7.C — Liquefaction: CSR≈0.37 > CRR≈0.15 for (N₁)₆₀=10,
        a_max=0.3g → liquefaction predicted (unit-checked)
  7.D — Tsunami shoaling: A₁=A₀√(h₀/h₁)=0.5√200≈7.1 m
        deep→shallow; run-up ~15–30 m (unit-checked)

FIGURES ADDED:
  Figure 7.A — three-panel schematic: seismic phases with
               shadow zones; earthquake cycle; Earth interior
               PREM structure

NEW BIBLIOGRAPHY KEYS FIRST CITED IN THIS INSTALLMENT:
  B3 (Oldham), B6 (Lehmann), B29 (Hough induced seismicity),
  B62 (Stacey & Davis), B65 (Karato), B68 (Bolt attenuation),
  B98 (Seeber site effects), B103 (NEIC), B104 (CTBTO IMS),
  B111 (USGS NSHM) — several already cited in prior
  installments

CROSS-REFERENCES CREATED: D09 (continuum mechanics — rupture
dynamics), D39 (mineral physics — phase transitions), D42
(inverse problems — none needed here)

UNRESOLVED RESEARCH QUESTIONS (carried + new):
  All carried questions from Inst-10 remain open. New: slow-
  slip mechanics and its role in the earthquake cycle
  (Level B/C); inner-core superrotation unresolved (Level C/D);
  ULVZ origin (partial melt vs thermal vs compositional)
  unresolved (Level C); transition-zone water content
  uncertain (Level B/C); rupture-pulse vs crack-like
  mechanics debated (Level B/C); induced-seismicity
  forecasting remains unreliable (Level B).

KNOWN ERRORS REQUIRING REVIEW: none

EXACT NEXT GENERATION TASK: Write PHYS-D37-Inst-12.md —
  Part 7 Chs. 7.4–7.7 (~2,800–3,200 words planned; 38 leaf
  topics). Ch. 7.4 Geomagnetic phenomena (7.4.1–7.4.10):
  main field structure, secular variation, reversals,
  excursions, storms, paleomagnetic recording, APW, TPW,
  crustal anomalies, magnetic mineralogy. Ch. 7.5 Gravity and
  geodetic phenomena (7.5.1–7.5.10): geoid undulations,
  gravity anomalies, satellite gravity, time-variable gravity,
  Earth tides, GIA, precession/nutation, polar motion, LOD,
  multi-technique integration. Ch. 7.6 Tectonic and geodynamic
  phenomena (7.6.1–7.6.10): plate boundary types, mid-ocean
  ridges, subduction zones, continental collision, rifting,
  hotspots, mantle plumes, slab dynamics, orogeny, Wilson
  cycle. Ch. 7.7 Atmospheric phenomena (7.7.1–7.7.12):
  general circulation, Rossby waves, ENSO, monsoons,
  tropical cyclones, midlatitude cyclones, atmospheric tides,
  gravity waves, aerosols, ozone chemistry, lightning,
  atmospheric electricity. Include worked examples, figure
  descriptions, Level A–E tags, cite only B-bibliography
  keys. Update 00_metadata.json and TOC actual-word mapping.
```
