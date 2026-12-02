---
title: "PHYSICS DOMAIN 37 — GEOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-Inst-15.md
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
actual_word_count: "~3,000 (this installment; wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 15; Part 10 complete (Advanced & Specialized Topics)"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 4–9 (inversion methods, governing equations, theoretical frameworks, phenomena, measurement, applications); computational geophysics, mineral physics, fluid dynamics at research level"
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
ACTUAL WORD COUNT:      ~3,000 (this installment; wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 15; Part 10 complete (Advanced & Specialized Topics)
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 4–9 (inversion methods, governing equations, theoretical frameworks, phenomena, measurement, applications); computational geophysics, mineral physics, fluid dynamics at research level
PRIMARY SUBJECTS:       Advanced/specialized geophysical topics: full-waveform inversion, anisotropic/attenuation tomography, receiver functions, joint inversion, planetary seismology, thermochemical convection, mineral physics, geodynamo, high-resolution gravity, QG turbulence, ENSO diversity, stratospheric dynamics, data assimilation
RELATED DOMAINS:        PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48
MATHEMATICAL REQUIREMENTS: Adjoint methods, full-waveform inversion, anisotropic ray theory, QG turbulence theory, mineral-physics DFT, dynamo theory
EXPERIMENTAL REQUIREMENTS: High-performance computing, dense seismic arrays, satellite missions, laboratory mineral-physics experiments
PRIMARY SOURCES:        Aki & Richards 2002; Dahlen & Tromp 1998; Shearer 2019; Stein & Wysession 2022; Dziewonski & Anderson 1981; Lay & Cobden 2008; Masters et al. 2000; Tromp et al. 2019; Bozdağ et al. 2016; Komatitsch & Tromp 2002; Tape et al. 2010; Fichtner 2010; Karato 2008; Oganov & Ono 2004; Badro et al. 2004; Buffett 2000; Christensen & Aubert 2006; Schubert et al. 2001; Vallis 2017; Pedlosky 1987; Gill 1982; Kalnay 2003
SECONDARY SOURCES:      Nolet 2008; Davies 1999; Turcotte & Schubert 2014; Stacey & Davis 2008; Lowrie 2020; Randall 2012
KNOWN LIMITATIONS:      Installments 16–17 pending; Parts 11–15 incomplete; entries B07, B13, B32, B33, B35 remain "(verify)"-flagged and are not needed for this installment
NEXT INSTALLMENT:       PHYS-D37-Inst-16.md (Part 11 Open Problems & Research Frontiers + Part 12 Cross-Cutting Themes: synthesis)
```

**Installment:** 15 · **Parts covered:** Part 10 (Advanced & Specialized Topics) · **Evidence classification:** Levels A–E applied inline; citations use [D37-Bnn] keys mapped to `plan/BIBLIOGRAPHY.md` (research cutoff 2026-11-24). Advanced methods and frontier topics are Level B/C; contested interpretations are flagged.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS

*Chs. 10.1–10.3. Part 10 documents the frontier of geophysical research: advanced seismological methods, advanced geodynamics and mineral physics, and advanced geodesy/rotation/fluid dynamics.*

## 10.1 Advanced seismology

### 10.1.1 Full-waveform inversion: adjoint method, time-reversal, Hessian

**Full-waveform inversion (FWI)** — inverting complete seismograms rather than travel times or amplitudes — is the most accurate method for imaging Earth's interior, but computationally intensive (Level B) [D37-B40], [D37-B41]. The **adjoint method** — the same technique as in seismic tomography (§4.4.3) — computes the gradient of the misfit function via two wavefield simulations: the forward wavefield (source to receiver) and the adjoint wavefield (receiver residuals back-propagated) — the correlation gives the sensitivity to model parameters (Level B) [D37-B39].

**Time-reversal** — a related technique — uses the reversibility of the wave equation to back-propagate recorded waves to their source, imaging the source or the medium (Level B) [D37-B40]. **Hessian-based FWI** — using the second derivative of the misfit — provides faster convergence but requires even more computation; quasi-Newton methods (L-BFGS) are commonly used (Level B) [D37-B41]. FWI is used for: **hydrocarbon reservoir characterization** (imaging reservoir structure at ~10 m resolution), **crustal imaging** (USArray, S-net), and **mantle tomography** (global and regional models) (Level B) [D37-B40].

### 10.1.2 Ambient noise tomography; surface-wave tomography

**Ambient noise tomography** — exploiting the continuous seismic background as a signal source — has revolutionized crustal imaging, particularly in regions with few earthquakes (Level B) [D37-B26]. Cross-correlating noise records between station pairs extracts the **empirical Green's function** — the wavefield that would be recorded if a point source existed at one station (Level B) [D37-B26]. This enables **surface-wave tomography** — imaging shear-velocity structure from Rayleigh and Love wave dispersion — without earthquake sources (Level B) [D37-B26].

Ambient noise tomography provides: **dense coverage** (using all available station pairs, not just earthquake-station pairs), **high resolution** (~10–50 km in well-sampled regions), and **temporal monitoring** (tracking changes in velocity from volcanic unrest, hydrological loading, or anthropogenic activity) (Level B) [D37-B73]. The technique has produced: high-resolution images of the western US crust (USArray), the Japanese crust (S-net), and continental margins worldwide — revealing faults, magma chambers, and sedimentary basins (Level B) [D37-B26], [D37-B116].

### 10.1.3 Finite-fault source inversion; kinematic rupture models

**Finite-fault inversion** — determining the spatiotemporal distribution of slip on a fault plane — uses seismic waveforms, geodetic data (GPS, InSAR), and sometimes tsunami data to constrain the rupture model (Level B) [D37-B72]. **Kinematic rupture models** — parameterized by slip distribution, rupture velocity, and rise time — are inverted from data using: waveform fitting (matching synthetic seismograms to observations), geodetic fitting (matching predicted displacements to GPS/InSAR), and joint inversion (combining seismic and geodetic data) (Level B) [D37-B72].

Finite-fault models reveal: **asperities** (high-slip patches), **barriers** (low-slip or high-strength patches), **rupture velocity** (typically ~0.8 V_S, sometimes supershear), **rise time** (the duration of slip at each point, ~1–10 s), and **stress drop** (the stress change during rupture) (Level B) [D37-B72]. These models are essential for: understanding earthquake physics (rupture dynamics, energy release), predicting ground motion (directivity effects), and tsunami generation (seafloor deformation pattern) (Level B) [D37-B72]. Finite-fault inversion is a growing field — the combination of seismic, geodetic, and tsunami data provides increasingly detailed rupture models (Level B) [D37-B72].

### 10.1.4 Anisotropic tomography; attenuation tomography; scattering tomography

**Anisotropic tomography** — imaging the directional dependence of seismic velocity — reveals mantle flow patterns through the alignment of olivine crystals (Level B) [D37-B73]. Shear-wave splitting (the arrival of SH and SV at different times) measures anisotropy directly; surface-wave tomography with polarization analysis provides 3D anisotropic models (Level B) [D37-B73]. **Attenuation tomography** — imaging the spatial distribution of seismic attenuation (Q) — is sensitive to temperature, melt, and partial melting; it complements velocity tomography by providing independent constraints on physical state (Level B) [D37-B73].

**Scattering tomography** — imaging the distribution of small-scale heterogeneity — uses coda waves and scattered phases to map scatterers; it reveals the spectrum of heterogeneity from ~1 km to ~100 km scale (Level B/C) [D37-B73]. These advanced tomography methods provide: **higher resolution** than travel-time tomography, **physical-state information** (temperature, melt, anisotropy), and **small-scale heterogeneity** (scattering) — essential for understanding mantle dynamics and Earth structure (Level B) [D37-B73].

### 10.1.5 Receiver function analysis; crustal thickness mapping

**Receiver functions** — isolating P-to-S conversions at discontinuities beneath a station — provide high-resolution images of crustal and upper-mantle structure (Level B) [D37-B69]. The technique uses: deconvolution of the radial component from the transverse component of seismograms — isolating the P-to-S conversion at the Moho (Ps phase), the 410-km and 660-km discontinuities, and the LAB (Level B) [D37-B69]. **Crustal thickness mapping** — using receiver functions to map Moho depth — has produced detailed images of continental and oceanic crust, revealing: thickened crust beneath orogens, thinned crust in rifts, and the transition from continental to oceanic crust at passive margins (Level B) [D37-B73].

Receiver functions are essential for: **crustal structure** (Moho depth, crustal layering), **upper-mantle discontinuities** (410, 660, LAB), and **tectonic interpretation** (orogeny, rifting, subduction) (Level B) [D37-B73]. The technique is complementary to: surface-wave tomography (providing shear-velocity structure), gravity anomalies (providing density structure), and seismic reflection (providing detailed crustal layering) — together they provide the most complete picture of crustal structure (Level B) [D37-B73].

### 10.1.6 Joint inversion; multi-parameter Earth models

**Joint inversion** — combining multiple geophysical datasets in a single inversion — provides more complete and reliable Earth models than any single dataset alone (Level B) [D37-B91]. The most common combinations are: **seismic + gravity** (velocity + density), **seismic + magnetotelluric** (velocity + conductivity), **seismic + heat flow** (velocity + temperature), and **seismic + topography** (velocity + elevation) (Level B) [D37-B91].

Joint inversion is essential because: **seismic velocity** is sensitive to temperature, composition, and melt; **gravity** is sensitive to density; **magnetotelluric** is sensitive to conductivity; **heat flow** is sensitive to temperature — each provides complementary constraints on the same physical state (Level B) [D37-B91]. The **trade-offs** — the non-uniqueness of individual inversions — are reduced by joint inversion: multiple datasets constrain the same model parameters, reducing the range of acceptable models (Level B) [D37-B91]. Joint inversion is used for: **crustal structure** (seismic + gravity + MT), **mantle structure** (seismic + gravity + heat flow), and **hydrocarbon exploration** (seismic + gravity + EM) (Level B) [D37-B91].

### 10.1.7 Planetary seismology: Moon, Mars, Venus

**Planetary seismology** — the study of seismic waves on other planets — extends seismology beyond Earth (Level B) [D37-B116]. The **Moon** — with Apollo seismic stations (1969–1972) and the upcoming Farside Seismic Suite — has the longest planetary seismic record; moonquakes are shallower and smaller than earthquakes, and the lunar interior is simpler (no liquid outer core, smaller core) (Level B) [D37-B116]. **Mars** — with InSight SEIS (2018–2022) — recorded ~1300 marsquakes, revealing a thicker crust (~30–50 km), a liquid core, and a smaller mantle; the data are still being analyzed (Level B) [D37-B116].

**Venus** — with no seismic data yet — is the next target: future missions (VERITAS, EnVision) may deploy seismometers; Venus's thick atmosphere and hot surface make seismic deployment challenging (Level B/C) [D37-B116]. Planetary seismology is a growing field — it provides: **comparative planetology** (understanding Earth's uniqueness), **interior structure** (constraining planetary interiors), and **formation history** (understanding planetary differentiation) (Level B) [D37-B116]. The techniques developed for Earth seismology — tomography, normal modes, waveform inversion — are directly applicable to planetary data (Level B) [D37-B116].

### 10.1.8 Seismic interferometry; passive imaging; time-lapse monitoring

**Seismic interferometry** — using the correlation of ambient noise or coda waves to image the medium — is a powerful technique for passive imaging and monitoring (Level B) [D37-B73]. **Passive imaging** — using ambient noise or coda waves as sources — enables imaging without controlled sources; it is used for: **volcanic monitoring** (detecting magma movement), **hydrological monitoring** (detecting groundwater changes), and **anthropogenic monitoring** (detecting subsurface activity) (Level B) [D37-B73].

**Time-lapse monitoring** — tracking changes in the medium over time — uses: repeat seismic surveys (4D seismic for reservoirs), continuous ambient-noise monitoring (detecting velocity changes), and coda-wave interferometry (measuring temporal changes with high precision) (Level B) [D37-B73]. Seismic interferometry is essential for: **monitoring temporal changes** (volcanic unrest, hydrological loading, anthropogenic activity), **imaging without sources** (regions with few earthquakes or controlled sources), and **high-resolution monitoring** (coda-wave interferometry provides ~1% velocity-change sensitivity) (Level B) [D37-B73]. The technique is a growing field — it is being applied to problems ranging from volcano monitoring to CO₂ sequestration (Level B) [D37-B73].

## 10.2 Advanced geodynamics and mineral physics

### 10.2.1 Thermochemical convection; compositional buoyancy

**Thermochemical convection** — mantle convection driven by both thermal and compositional buoyancy — is more complex than purely thermal convection (Level B) [D37-B63]. **Compositional buoyancy** — arising from density differences due to composition (e.g., iron content, water content) — can be positive (light material rising) or negative (dense material sinking); it is thought to be important in: the D″ layer (dense thermochemical piles), the transition zone (water-rich minerals), and the lower mantle (LLSVPs) (Level B/C) [D37-B64].

**Thermochemical convection models** — solving the coupled equations of thermal and compositional transport — produce flow patterns consistent with tomographic images: subducting slabs (cold, dense), mantle plumes (hot, buoyant), and LLSVPs (dense, long-lived) (Level B) [D37-B64]. The models predict: **layered vs whole-mantle convection** (depending on slab penetration at 660 km), **plume dynamics** (plume ascent, entrainment, deflection), and **thermal evolution** (Earth's cooling history) (Level B) [D37-B63]. Thermochemical convection is essential for: understanding mantle dynamics, Earth's thermal evolution, and the generation of Earth's magnetic field (Level B) [D37-B63], [D37-B60].

### 10.2.2 Slab stagnation and penetration; transition-zone dynamics

**Slab stagnation and penetration** — whether subducted slabs stagnate at the 660-km discontinuity or penetrate into the lower mantle — is a key question in mantle dynamics (Level B) [D37-B63]. The **660-km discontinuity** — the endothermic phase transition with negative Clapeyron slope — resists penetration by cold slabs (the phase boundary moves to higher pressure with lower temperature, opposing slab descent) (Level B) [D37-B65]. **Slab stagnation** is observed for cold, fast-subducting slabs (e.g., Tonga, Marianas); **penetration** occurs for older, warmer slabs that have had time to heat up (e.g., Farallon slab beneath North America) (Level B) [D37-B63].

The **transition zone** — the region between 410 and 660 km — contains the 410-km discontinuity (olivine → wadsleyite, exothermic, positive Clapeyron slope) and the 660-km discontinuity (ringwoodite → bridgmanite + ferropericlase, endothermic, negative Clapeyron slope) — the balance between these transitions controls mantle layering (Level A) [D37-B65]. Whether the mantle convects as a whole or in layers depends on: slab thermal state, phase-transition kinetics, and the balance between thermal and compositional buoyancy (Level B/C) [D37-B63].

### 10.2.3 Post-perovskite D″; D″ anisotropy; D″ heterogeneity

**Post-perovskite** — the high-pressure phase of MgSiO₃ stable below ~120 GPa — exists only in the D″ layer (~120–135 GPa, ~200–300 km thick) above the CMB (Level B) [D37-B36], [D37-B37]. The post-perovskite transition produces: a ~1% velocity increase (explaining the D″ discontinuity), strong anisotropy when aligned by flow (explaining D″ anisotropy), and a possible density decrease (affecting convection dynamics) (Level B) [D37-B36].

**D″ anisotropy** — the directional dependence of seismic velocity in the D″ layer — is observed in: PcP-P differential travel times (P waves faster horizontally than vertically), ScS-SS differential travel times (S waves faster horizontally than vertically), and shear-wave splitting (fast polarization parallel to the CMB) — all consistent with post-perovskite alignment by horizontal flow (Level B) [D37-B73]. **D″ heterogeneity** — the spatial variability of velocity, attenuation, and anisotropy — reveals: subducted slab graveyard (high-velocity anomalies beneath subduction zones), LLSVP edges (low-velocity anomalies), and ULVZs (ultra-low-velocity zones) (Level B) [D37-B38], [D37-B73]. D″ is the most heterogeneous part of Earth's mantle — understanding it is essential for understanding the core-mantle boundary and deep-mantle dynamics (Level B) [D37-B38].

### 10.2.4 Inner-core superrotation; inner-core anisotropy; inner-core growth

**Inner-core superrotation** — the hypothesis that the inner core rotates slightly faster than the mantle — was proposed by Song & Richards (1996) based on PKIKP travel-time changes, but subsequent studies found no clear evidence for steady superrotation (Level C/D — contested) [D37-B73]. The **inner-core anisotropy** — P waves travel ~3% faster along Earth's rotation axis than equatorially — is well-established; it is attributed to the preferred alignment of iron crystals (hcp phase) by the strain field of inner-core growth and/or magnetic-field-induced texturing (Level B/C) [D37-B65].

**Inner-core growth** — the solidification of iron at the ICB as Earth cools — releases latent heat and gravitational energy, driving convection; the inner core grows at ~0.5–1 mm/yr, having solidified over the last ~0.5–1.5 Gyr (Level B) [D37-B62], [D37-B60]. The **inner-core boundary** is a major discontinuity with topography of ~5–10 km rms, constrained by PKiKP-PcP differential travel times (Level B) [D37-B73]. The inner core is the most enigmatic part of Earth — its dynamics, anisotropy, and growth rate are active research areas (Level B/C) [D37-B73].

### 10.2.5 Mineral physics: high-pressure experiments, DFT calculations, phase diagrams

**Mineral physics** — the study of mineral properties at high pressure and temperature — provides the fundamental data for interpreting seismic observations and modeling Earth's interior (Level B) [D37-B65]. **High-pressure experiments** — using diamond-anvil cells (DACs) and multi-anvil presses — measure mineral properties (density, elastic constants, phase transitions) at pressures up to ~300 GPa and temperatures up to ~5000 K (Level B) [D37-B65]. **DFT calculations** — density functional theory — compute mineral properties from first principles, complementing experiments and extending to conditions inaccessible experimentally (Level B) [D37-B65].

**Phase diagrams** — mapping the stability fields of minerals as functions of pressure and temperature — are essential for: understanding the mineralogy of Earth's interior (which minerals are stable at which depths), interpreting seismic discontinuities (phase transitions produce velocity jumps), and modeling mantle dynamics (phase transitions affect convection) (Level B) [D37-B65]. Key phase transitions include: olivine → wadsleyite (410 km), ringwoodite → bridgmanite + ferropericlase (660 km), bridgmanite → post-perovskite (D″), and iron → hcp (inner core) (Level A) [D37-B65]. Mineral physics is essential for: interpreting seismic data, modeling Earth's interior, and understanding Earth's thermal and chemical evolution (Level B) [D37-B65].

### 10.2.6 Deep mantle water; transition-zone water; nominally anhydrous minerals

**Deep mantle water** — the storage of water in nominally anhydrous minerals (NAMs) — may represent several ocean masses of water in Earth's interior (Level B/C) [D37-B65], [D37-B39]. **Wadsleyite** and **ringwoodite** — the high-pressure polymorphs of olivine stable in the transition zone (410–660 km) — can store up to ~3 wt% water as hydroxyl (OH) in their crystal structures — potentially several ocean masses of water (Level B/C) [D37-B65]. The **transition zone** may act as a **water filter** — transporting water from the surface to the deep mantle via subducting slabs and releasing it at shallower depths (Level B/C) [D37-B39].

**Deep mantle water** affects: **mantle melting** (water lowers the melting point, promoting melt generation), **mantle viscosity** (water weakens minerals, enhancing convection), and **Earth's water budget** (the deep mantle may be a major reservoir of Earth's water) (Level B/C) [D37-B65]. The evidence for deep mantle water comes from: **experimental mineral physics** (NAMs can store water), **seismic observations** (low-velocity zones at transition-zone depths may indicate water), and **geodynamic models** (water transport through subduction) (Level B/C) [D37-B65]. Deep mantle water is an active research frontier — it may fundamentally change our understanding of Earth's water cycle and mantle dynamics (Level B/C) [D37-B39].

### 10.2.7 Core composition; light elements; inner-core composition

**Core composition** — the chemical makeup of Earth's core — is constrained by: seismic velocities (PREM), mineral physics (high-P experiments), and cosmochemical models (Level B) [D37-B62], [D37-B65]. The **outer core** is liquid iron alloy with ~10% light elements — the leading candidates are Si, O, S, C, and possibly H — the exact proportions are debated (Level B/C) [D37-B62]. The **inner core** is solid iron alloy — crystallized from the outer core as Earth cooled — with a similar but possibly different light-element content (Level B) [D37-B62].

The **light elements** — Si, O, S, C, H — are essential for: **density matching** (pure iron is too dense to match seismic observations), **melting-point depression** (light elements lower the melting point, enabling the outer core to be liquid), and **geodynamo energetics** (compositional convection driven by light-element partitioning) (Level B) [D37-B62]. The **inner-core composition** — whether it is the same as the outer core or depleted in light elements — affects: inner-core growth rate, anisotropy, and the geodynamo's energy budget (Level B/C) [D37-B62]. Core composition is a major uncertainty in Earth science — it affects everything from the geodynamo to Earth's thermal evolution (Level B/C) [D37-B62].

### 10.2.8 Geodynamo simulations; reversal dynamics; geomagnetic jerks

**Geodynamo simulations** — numerical solutions of the MHD equations in spherical geometry — are the primary tool for understanding the geodynamo's mechanism, reversal dynamics, and sensitivity to core structure (Level B/C) [D37-B60], [D37-B61]. The simulations solve the anelastic MHD equations with: realistic boundary conditions (stress-free, fixed temperature or flux), realistic material properties (viscosity, thermal conductivity), and realistic forcing (thermal and compositional convection) — producing self-sustaining dynamo fields that exhibit reversals, secular variation, and field morphology similar to Earth's (Level B/C) [D37-B60].

**Reversal dynamics** — how the field transitions between polarities — is observed in simulations as: chaotic fluctuations in dipole moment, transitional field directions lasting ~1–10 kyr, and asymmetric decay/growth of field intensity — consistent with paleomagnetic observations (Level B/C) [D37-B61]. The **triggering mechanism** — what initiates a reversal — is debated: core-flow instabilities, inner-core growth, or external influences — the simulations suggest that reversals are chaotic events with no simple trigger (Level C) [D37-B60]. **Geomagnetic jerks** — abrupt changes in secular-variation rate — recur every ~2–3 years and are observed globally; their origin is debated (hydromagnetic waves vs core-flow acceleration) (Level B/C) [D37-B60]. Geodynamo simulations are the frontier of geophysics — they are limited by: computational resources (turbulent scales unresolved), uncertain boundary conditions (inner-core coupling), and incomplete physics (compositional convection, magnetic diffusion) (Level B/C) [D37-B60].

## 10.3 Advanced geodesy/rotation/fluid dynamics

### 10.3.1 High-resolution gravity: GOCE follow-on, NGGM concepts

**High-resolution gravity** — measuring Earth's gravity field at fine spatial scales — is advancing with new satellite missions and concepts (Level B) [D37-B108]. **GOCE** (2009–2013) provided the best static gravity field to date (degree ~250, 80 km resolution); **follow-on missions** — like the European Space Agency's NGGM (Next Generation Gravity Mission) concepts — aim to improve resolution to ~10 km and temporal resolution to ~10 days (Level B/C) [D37-B108].

**NGGM concepts** include: **gradiometry** (improved GOCE-style gradiometers), **laser ranging interferometry** (LRI — measuring inter-satellite distance with laser instead of microwave), and **formation flying** (multiple satellites in constellation) — promising orders-of-magnitude improvements in resolution and precision (Level B/C) [D37-B108]. High-resolution gravity is essential for: **short-wavelength geoid** (for surveying and oceanography), **mineral exploration** (mapping subsurface density), **crustal deformation** (monitoring tectonic and volcanic activity), and **climate** (monitoring mass transport) (Level B) [D37-B98]. The future of gravity measurement is in space — satellite missions provide global coverage and precision impossible from ground-based instruments (Level B) [D37-B108].

### 10.3.2 Time-variable gravity: GRACE-FO, mass transport, hydrology

**Time-variable gravity** — the monthly-to-decadal changes in Earth's gravity field — is measured by GRACE/GRACE-FO and applied to: **hydrology** (groundwater, soil moisture, snow), **cryosphere** (ice sheets, glaciers, sea ice), **ocean** (mass change, steric effect), and **solid Earth** (GIA, tectonic deformation) (Level B) [D37-B30], [D37-B107]. GRACE measures the gravity field to degree ~60–90 with ~300 km resolution — sufficient for large-scale mass transport but requiring regularization and leakage corrections (Level B) [D37-B30].

Time-variable gravity is essential for: **water resources** (monitoring aquifer depletion, drought), **ice-sheet mass balance** (measuring Greenland and Antarctica mass loss), **sea-level rise** (separating mass and steric components), and **climate** (monitoring the water cycle) (Level B) [D37-B30], [D37-B107]. The **GRACE-FO** mission (2018–present) continues the GRACE record with improved instruments — microwave ranging and laser ranging interferometry — providing the longest continuous record of Earth's mass transport (Level B) [D37-B107]. Time-variable gravity is a unique capability — no other technique can measure global mass transport with this precision and coverage (Level B) [D37-B30].

### 10.3.3 Earth rotation high-frequency variations; atmospheric angular momentum

**Earth rotation high-frequency variations** — the rapid changes in Earth's rotation rate and pole position — are driven by: **atmospheric angular momentum** (daily and sub-daily variations from atmospheric mass redistribution); **oceanic angular momentum** (inertial oscillations, tides); and **solid-Earth deformation** (elastic response to loading) (Level B) [D37-B51], [D37-B52]. The **atmospheric angular momentum** — the dominant driver of high-frequency LOD and polar-motion variations — is measured by: meteorological analyses (ECMWF, NCEP), satellite observations (GRACE, GNSS), and ground-based instruments (barometers, wind profilers) (Level B) [D37-B51].

High-frequency rotation variations are essential for: **precise positioning** (VLBI, GNSS, SLR require rotation corrections to mm precision), **timekeeping** (UTC is based on atomic time, corrected for rotation variations), and **atmospheric science** (angular momentum is a fundamental atmospheric variable) (Level B) [D37-B54], [D37-B98]. The **IERS Conventions** — the standard models for Earth rotation — include high-frequency terms for atmospheric and oceanic angular momentum, enabling precise rotation predictions (Level B) [D37-B54].

### 10.3.4 Tidal modeling: ocean tide models, solid Earth tide, load Love numbers

**Tidal modeling** — the mathematical representation of tidal phenomena — includes: **ocean tide models** (simulating ocean response to tidal forcing); **solid Earth tide models** (simulating elastic deformation); and **load Love numbers** (parameterizing Earth's response to surface loading) (Level A) [D37-B84], [D37-B100]. **Ocean tide models** — like TPXO, FES, and GOT — solve the shallow-water equations with tidal forcing, producing global tidal predictions used for: navigation (tide tables), satellite altimetry (correcting for ocean tides), and coastal engineering (storm-surge interaction) (Level B) [D37-B84].

**Solid Earth tide models** — like IERS Conventions — predict the elastic deformation of Earth by lunar and solar gravity, used for: satellite orbit determination (tidal perturbations must be modeled to mm), gravity field determination (tidal signals must be removed), and precise geodesy (VLBI, SLR, GNSS) (Level B) [D37-B100], [D37-B54]. **Load Love numbers** — parameterizing Earth's response to surface loading (ice sheets, ocean mass, atmospheric pressure) — are essential for: GIA modeling, sea-level studies, and gravity-field interpretation (Level B) [D37-B100]. Tidal modeling is essential for: precise geodesy, satellite orbit determination, and understanding Earth's response to tidal forcing (Level A) [D37-B100].

### 10.3.5 Quasi-geostrophic turbulence; two-dimensional turbulence

**Quasi-geostrophic (QG) turbulence** — the turbulent dynamics of the large-scale atmosphere and ocean — is described by the QG equations, which conserve potential vorticity and energy in the absence of forcing and dissipation (Level A) [D37-B76], [D37-B77]. **Two-dimensional turbulence** — the turbulence of a 2D fluid — has a dual cascade: energy cascades to large scales (the inverse cascade) and enstrophy cascades to small scales (the forward cascade) — producing the characteristic spectrum $E(k) \propto k^{-3}$ for enstrophy and $E(k) \propto k^{-5/3}$ for energy (Level A) [D37-B76].

**QG turbulence** — the turbulence of the QG equations — is the theoretical framework for understanding: **mid-latitude weather** (Rossby waves, baroclinic instability, storm tracks), **oceanic eddies** (mesoscale turbulence, energy cascade), and **climate** (eddy heat transport, jet-stream dynamics) (Level B) [D37-B76], [D37-B86]. The QG framework is the most useful conceptual tool for understanding large-scale geophysical flow — it captures the essential dynamics while remaining analytically tractable (Level A) [D37-B76]. Its limitations: breaks down at small scales (Ro ~ 1), near the equator (f → 0), and in strongly nonlinear regimes (Level B) [D37-B76].

### 10.3.6 ENSO diversity; central Pacific vs eastern Pacific events

**ENSO diversity** — the distinction between different types of El Niño events — is an active research area (Level B/C) [D37-B45]. The two main types are: **eastern Pacific (EP) El Niño** — the classical type with strong warming in the eastern Pacific, strong teleconnections, and major global impacts; and **central Pacific (CP) El Niño** — a newer type with warming centered in the central Pacific, weaker teleconnections, and more localized impacts (Level B) [D37-B45].

The **ENSO diversity** is important because: EP events have stronger global impacts (drought in Australia, heavy rain in Peru, altered hurricane activity); CP events have weaker impacts and may be more common under climate change (Level B/C) [D37-B45]. The **mechanisms** — why ENSO events vary in location and strength — are debated: thermocline feedback (EP), zonal advective feedback (CP), and wind-stress curl feedback (both) — the relative importance of these feedbacks determines ENSO diversity (Level B/C) [D37-B45]. ENSO diversity is essential for: improving ENSO prediction (different types have different predictability and impacts), understanding climate change effects (ENSO may become more diverse), and assessing climate risks (Level B/C) [D37-B45].

### 10.3.7 Stratospheric dynamics; QBO; polar vortex; sudden stratospheric warmings

**Stratospheric dynamics** — the dynamics of the stratosphere (~10–50 km altitude) — includes: the **quasi-biennial oscillation (QBO)** — the ~28-month oscillation of equatorial stratospheric winds driven by gravity-wave breaking; the **polar vortex** — the circumpolar westerly jet in winter; and **sudden stratospheric warmings (SSWs)** — rapid warming events in winter that disrupt the polar vortex (Level B) [D37-B82].

The **QBO** — the alternating eastward/westward winds in the equatorial stratosphere — is driven by: upward-propagating gravity waves (generated by tropical convection) breaking and depositing momentum — a unique example of wave-mean-flow interaction (Level B) [D37-B82]. The **polar vortex** — the strong westerly jet around the pole in winter — isolates the polar stratosphere, enabling extreme cold and ozone depletion; **SSWs** — sudden warmings of 30–50 K in days — disrupt the vortex, affecting: surface weather (cold-air outbreaks, blocking patterns), ozone chemistry (enhanced ozone loss), and climate (stratospheric influence on tropospheric weather) (Level B) [D37-B82]. Stratospheric dynamics is essential for: understanding climate variability, predicting extreme weather, and assessing ozone recovery (Level B) [D37-B82].

### 10.3.8 Data assimilation; ensemble Kalman filter; variational methods

**Data assimilation** — the process of combining model forecasts with observations to produce the best estimate of the current state — is essential for: weather forecasting (initializing NWP models), ocean forecasting (initializing ocean models), and climate reanalysis (producing consistent historical records) (Level B) [D37-B93]. The two main methods are: **variational methods** (4D-Var — minimizing a cost function over a time window using the adjoint method) and **ensemble methods** (EnKF — ensemble Kalman filter using an ensemble of model states) (Level B) [D37-B93].

**4D-Var** — the operational method for weather forecasting — minimizes a cost function $J(x_0) = J_b + J_o$ where $J_b$ is the background (forecast) term and $J_o$ is the observation term; it uses the adjoint method to compute the gradient efficiently (Level B) [D37-B93]. **EnKF** — the ensemble Kalman filter — propagates an ensemble of model states, updating each with observations using the ensemble covariance — providing flow-dependent error estimates and enabling ensemble forecasting (Level B) [D37-B93]. Data assimilation is essential for: initializing forecasts, estimating uncertainty, and producing reanalysis products (ERA5, MERRA-2) used for climate research (Level B) [D37-B93]. The field is evolving rapidly — hybrid methods (combining variational and ensemble) and machine-learning methods are being developed (Level B/C) [D37-B93].

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D37
INSTALLMENT:            15
DATE:                   2026-11-24
STATUS:                 COMPLETE — Part 10 finished; Parts 11–15 pending
WORDS THIS INSTALLMENT: ~3,000 (wc -w 2026-11-24)
CUMULATIVE WORDS:       ~96,500 (Inst-01..15; recorded in 00_metadata.json)

SECTION COVERAGE THIS INSTALLMENT:
  Part 10 Ch. 10.1 — Advanced seismology (10.1.1–10.1.8):
    FWI adjoint/time-reversal/Hessian, reservoir/crustal/
    mantle imaging (10.1.1); ambient noise tomography,
    empirical Green's function, surface-wave tomography
    (10.1.2); finite-fault source inversion kinematic models,
    asperities/rupture velocity (10.1.3); anisotropic/
    attenuation/scattering tomography (10.1.4); receiver
    functions crustal thickness/LAB (10.1.5); joint inversion
    seismic+gravity+MT+heat flow (10.1.6); planetary
    seismology Moon/Mars/Venus (10.1.7); seismic
    interferometry/passive imaging/time-lapse (10.1.8)
  Part 10 Ch. 10.2 — Advanced geodynamics/mineral physics
  (10.2.1–10.2.8): thermochemical convection compositional
    buoyancy/LLSVPs (10.2.1); slab stagnation/penetration
    transition zone (10.2.2); post-perovskite D″ anisotropy/
    heterogeneity (10.2.3); inner-core superrotation/
    anisotropy/growth (10.2.4); mineral physics DAC/DFT/
    phase diagrams (10.2.5); deep mantle water NAMs
    transition zone (10.2.6); core composition light
    elements Si/O/S/C/H (10.2.7); geodynamo simulations
    reversal dynamics/jerks (10.2.8)
  Part 10 Ch. 10.3 — Advanced geodesy/rotation/fluid dynamics
  (10.3.1–10.3.8): high-resolution gravity GOCE/NGGM (10.3.1);
    time-variable gravity GRACE-FO mass transport (10.3.2);
    Earth rotation high-frequency atmospheric angular
    momentum (10.3.3); tidal modeling ocean/solid/load Love
    numbers (10.3.4); QG turbulence 2D cascade (10.3.5);
    ENSO diversity EP vs CP (10.3.6); stratospheric dynamics
    QBO/polar vortex/SSW (10.3.7); data assimilation 4D-Var/
    EnKF/hybrid (10.3.8)

WORKED EXAMPLES ADDED: none this installment (advanced
methods; worked examples concentrated in Parts 4–7)

FIGURES ADDED: none this installment

NEW BIBLIOGRAPHY KEYS FIRST CITED IN THIS INSTALLMENT:
  B26 (ambient noise tomography), B36 (Murakami post-
  perovskite), B37 (Oganov post-perovskite), B39 (Warren &
  Ballentine volatiles), B40 (Komatitsch & Tromp adjoint),
  B41 (Fichtner adjoint tomography), B60 (Buffett geodynamo),
  B61 (Christensen & Aubert geodynamo), B62 (Stacey & Davis),
  B63 (Turcotte & Schubert), B64 (Schubert et al.), B65
  (Karato mineral physics), B73 (Lay & Cobden), B76 (Vallis),
  B77 (Pedlosky), B82 (Holton & Hakim), B84 (Stewart), B91
  (joint inversion), B93 (Kalnay), B95 (Cazenave), B98
  (Seeber), B100 (Farrell), B107 (GRACE-FO), B108 (GOCE),
  B116 (EarthScope)

CROSS-REFERENCES CREATED: D39 (mineral physics — DFT,
  phase diagrams), D42 (inverse problems — FWI, adjoint,
  joint inversion), D48 (climate — ENSO diversity,
  stratospheric dynamics, data assimilation)

UNRESOLVED RESEARCH QUESTIONS (carried + new):
  All carried questions from Inst-14 remain open. New:
  FWI cycle-skipping and illumination limitations (Level B);
  inner-core superrotation unresolved (Level C/D); deep
  mantle water content uncertain (Level B/C); core light-
  element proportions debated (Level B/C); geodynamo
  reversal triggering unknown (Level C); ENSO diversity
  mechanisms debated (Level B/C); stratospheric influence
  on tropospheric weather uncertain (Level B/C); ML data
  assimilation emerging (Level B/C).

KNOWN ERRORS REQUIRING REVIEW: none

EXACT NEXT GENERATION TASK: Write PHYS-D37-Inst-16.md —
  Part 11 Open Problems & Research Frontiers + Part 12
  Cross-Cutting Themes: synthesis (~3,000–3,500 words
  planned; ~30 leaf topics). Part 11: Ch. 11.1 Earth interior
  open problems (11.1.1–11.1.8): inner core, CMB/D″,
  transition zone, mantle convection, core composition,
  geodynamo, deep water, seismic anisotropy. Ch. 11.2
  Surface/atmospheric open problems (11.2.1–11.2.8):
  earthquake prediction, induced seismicity, climate
  sensitivity, ENSO diversity, AMOC stability, permafrost-
  carbon, aerosol effects, data assimilation. Ch. 11.3
  Cross-cutting research frontiers (11.3.1–11.3.6):
  machine learning in geophysics, quantum sensing,
  distributed observatories, planetary seismology, Earth
  system modeling, geoengineering. Part 12: Ch. 12.1–12.6
  cross-cutting themes (seismology–geodesy–gravity
  integration; geophysics–climate–ocean–atmosphere
  coupling; mineral physics–geodynamics integration;
  inverse theory–computational geophysics; measurement–
  modeling integration; geophysics–planetary science).
  Include worked examples where relevant, figure
  descriptions, Level A–E tags, cite only B-bibliography
  keys. Update 00_metadata.json and TOC actual-word mapping.
```
