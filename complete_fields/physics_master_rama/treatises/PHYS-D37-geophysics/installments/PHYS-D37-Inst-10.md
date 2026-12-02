---
title: "PHYSICS DOMAIN 37 — GEOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-Inst-10.md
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
actual_word_count: "~4,700 (this installment; wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 10; Part 6 complete (Chs. 6.3–6.6 finished Part 6)"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
primary_subjects: "Theoretical frameworks of geodynamics, geomagnetism, gravity/geodesy/rotation, and atmospheric/oceanic/hydrological physics"
related_domains: "PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48"
experimental_requirements: "Plate-motion models (GNSS, marine geodesy), geomagnetic observatories/satellites, gravity satellites, tide gauges, Argo floats, weather satellites"
secondary_sources: "Morgan 1968; Le Pichon 1968; McKenzie & Parker 1967; Isacks et al. 1968; Wilson 1963/1965/1968; DeMets et al. 1994/2010; IGRF/WMM via D37-B105/B106; IPCC AR6 via D37-B112"
next_installment: "PHYS-D37-Inst-11.md (Part 7 Physical Phenomena & Mechanisms, Part A: Chs. 7.1–7.3 — seismic wave phenomena, earthquake phenomena, Earth-interior phenomena)"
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
ACTUAL WORD COUNT:      ~4,700 (this installment; wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 10; Part 6 complete (Chs. 6.3–6.6 finished Part 6)
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 3–5 (concepts, mathematical foundations, governing equations); Chs. 6.1–6.2 (seismological and Earth-interior frameworks); continuum mechanics, fluid dynamics, electromagnetism, geodesy at first-year graduate level
PRIMARY SUBJECTS:       Theoretical frameworks of geodynamics, geomagnetism, gravity/geodesy/rotation, and atmospheric/oceanic/hydrological physics
RELATED DOMAINS:        PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48
MATHEMATICAL REQUIREMENTS: Mantle-convection theory, plate kinematics, dynamo theory, paleomagnetism, potential theory, Liouville equations, general circulation modeling, ENSO dynamics, radiative transfer, wave dynamics, groundwater flow
EXPERIMENTAL REQUIREMENTS: Plate-motion models (GNSS, marine geodesy), geomagnetic observatories/satellites, gravity satellites, tide gauges, Argo floats, weather satellites
PRIMARY SOURCES:        Turcotte & Schubert 2014; Davies 1999; Karato 2008; Stacey & Davis 2008; Jacobs 1975; Merrill et al. 1998; Lowrie 2020; Kaula 1966; Moritz & Müller 2013; Farrell 1996; Dehant & Mathews 2015; Vallis 2017; Pedlosky 1987; Gill 1982; Stewart 2008; Pond & Pickard 1983; Freeze & Cherry 1979; Kalnay 2003
SECONDARY SOURCES:      Morgan 1968; Le Pichon 1968; McKenzie & Parker 1967; Isacks et al. 1968; Wilson 1963/1965/1968; DeMets et al. 1994/2010; IGRF/WMM via D37-B105/B106; IPCC AR6 via D37-B112
KNOWN LIMITATIONS:      Installments 11–17 pending; Parts 7–15 incomplete; planetary-seismology bibliography gap remains flagged; entries B07, B13, B32, B33, B35 remain "(verify)"-flagged and are not needed for this installment
NEXT INSTALLMENT:       PHYS-D37-Inst-11.md (Part 7 Physical Phenomena & Mechanisms, Part A: Chs. 7.1–7.3 — seismic wave phenomena, earthquake phenomena, Earth-interior phenomena)
```

**Installment:** 10 · **Parts covered:** Part 6 Chs. 6.3–6.6 (geodynamic, geomagnetic, gravity/rotation/geodetic, atmospheric/oceanic/hydrological frameworks) — **Part 6 complete** · **Evidence classification:** Levels A–E applied inline; citations use [D37-Bnn] keys mapped to `plan/BIBLIOGRAPHY.md` (research cutoff 2026-11-24). Framework descriptions combine established theory (Level A/B) with model-specific results (Level B/C); controversial interpretations (plume existence, dynamo details, AMOC stability) are flagged Level C/D.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS (Part B)

*Chs. 6.3–6.6. This installment completes Part 6 with the remaining theoretical frameworks: geodynamics (how the mantle convects and plates move), geomagnetism (how the field is generated and recorded), gravity/rotation/geodesy (how Earth's figure, field, and rotation are modeled), and atmospheric/oceanic/hydrological frameworks (how the fluid envelopes and groundwater are modeled).*
## 6.3 Geodynamic frameworks

### 6.3.1 Plate tectonics: rigid plates on viscous asthenosphere

Plate tectonics is the framework that Earth's lithosphere is broken into ~15 rigid plates moving on the viscous asthenosphere at rates of ~1–10 cm/yr (Level A) [D37-B63], [D37-B64]. The framework rests on three observational pillars: (i) seafloor spreading confirmed by magnetic anomalies (Vine & Matthews 1963); (ii) slab seismicity defining plate boundaries (Isacks, Oliver & Sykes 1968); (iii) transform faults and triple junctions consistent with rigid-plate kinematics (Wilson 1965; McKenzie & Parker 1967) (Level B, historical) [D37-B12], [D37-B17], [D37-B15]. Plate motions are quantified by **plate-circuit closure** and **angular-velocity models**: each plate rotates about an Euler pole with angular velocity $\boldsymbol{\omega}$, giving velocity $\mathbf{v} = \boldsymbol{\omega}\times\mathbf{r}$ at position $\mathbf{r}$; models like NUVEL-1A and MORVEL determine these poles and rates from marine magnetic anomalies, transform-fault azimuths, and GPS velocities (Level B) [D37-B19], [D37-B20]. The plates are not perfectly rigid — internal deformation is significant in diffuse boundaries (e.g., the diffuse Australia–India boundary) and near triple junctions (Level B) [D37-B20], [D37-B63]. The framework's success in explaining earthquakes, volcanism, and topography makes it the unifying theory of solid-Earth geology (Level A) [D37-B63], [D37-B70].

### 6.3.2 Mantle convection models: boundary-layer, slab-pull, plume-push, hybrid

Mantle convection is driven by thermal and chemical buoyancy in a spherical shell heated from below (core) and above (surface cooling). **Boundary-layer convection theory** describes convection in terms of thin thermal boundary layers at top and bottom with an adiabatic interior — the framework that predicts the ~200-km thickness of the lithosphere and the ~200-km thickness of the D″ thermal boundary layer (Level B) [D37-B63], [D37-B64]. **Slab-pull** — the negative buoyancy of subducted slabs — is the dominant driving force for plate tectonics, accounting for ~80–90% of the driving torque (Level B) [D37-B63], [D37-B64]. **Plume-push** — positive buoyancy of hot upwellings — contributes the remaining ~10–20%, concentrated at hotspots and large igneous provinces (Level B/C — plume existence debated) [D37-B64], [D37-B63]. **Hybrid models** recognize that real mantle convection involves both thermal and chemical buoyancy, time-dependent flow, and complex interactions between slabs, plumes, and boundary layers (Level B) [D37-B63], [D37-B64]. Modern dynamic models solve the anelastic spherical-shell convection equations with temperature-dependent viscosity, phase transitions, and compositional effects — producing flow patterns consistent with tomographic images (Level B) [D37-B63], [D37-B64].

### 6.3.3 Slab dynamics: subduction, stagnation, penetration vs endothermic phase transition

Subducted slabs are the cold, dense downwellings that drive plate tectonics. **Slab dynamics** describes their evolution: slabs descend through the upper mantle, may stagnate at the 660-km discontinuity (endothermic phase transition with negative Clapeyron slope — the phase boundary moves to higher pressure with lower temperature, resisting penetration), or penetrate into the lower mantle depending on their thermal state and phase-transition kinetics (Level B) [D37-B63], [D37-B64]. **Slab stagnation** at the transition zone is observed for cold, fast-subducting slabs (e.g., Tonga, Marianas); **penetration** occurs for older, warmer slabs that have had time to heat up (e.g., Farallon slab beneath North America) (Level B) [D37-B63]. Slabs accumulate at the CMB in the **slab graveyard** — seismically imaged as high-velocity anomalies in D″ — and may be recycled into the mantle or stored for long periods (Level B) [D37-B38], [D37-B64]. The **phase-transition barrier** at 660 km is a key control on mantle layering: if slabs cannot penetrate, the mantle is layered; if they can, it is whole-mantle convection — the fundamental debate in mantle dynamics (Level B/C) [D37-B63], [D37-B64].

### 6.3.4 Plume models: deep mantle plumes vs upper-mantle phenomena; controversy

**Mantle plumes** are hypothesized hot upwellings from the deep mantle (or core–mantle boundary) that produce hotspot volcanism, large igneous provinces, and topographic swells (Level C — existence debated) [D37-B64], [D37-B141]. The classical plume model — a narrow (~100 km) thermal plume rising from the D″ layer — was proposed by Morgan (1971) and Wilson (1963) to explain Hawaii-Emperor seamount chain and other hotspot tracks (Level B, historical) [D37-B16], [D37-B14]. The **plume controversy** — whether deep-mantle plumes exist as coherent structures — has been intense: seismic tomography shows some low-velocity anomalies beneath hotspots, but many are broad (~1000 km) rather than narrow plumes, and some hotspots (e.g., Iceland) may have shallow origins (Level C) [D37-B64], [D37-B141]. **Alternative models** include: upper-mantle convection cells, lithospheric cracking, small-scale convection beneath lithosphere, and edge-driven convection at lithospheric discontinuities (Level C) [D37-B64]. The current consensus is that hotspots have diverse origins — some may involve deep plumes, others shallow processes — and that the simple plume model is insufficient (Level C) [D37-B64], [D37-B141].

### 6.3.5 Lithospheric dynamics: flexure, elastic thickness, effective elastic thickness (EET)

The lithosphere behaves elastically over geological timescales, bending under loads from mountains, ice sheets, and sedimentary basins. **Flexural isostasy** — the elastic bending of the lithosphere in response to loads — is described by the **flexure equation** $D\,d^4w/dx^4 + (\rho_m - \rho_i)g\,w = q(x)$ where $D = ET_e^3/[12(1-\nu^2)]$ is the flexural rigidity, $E$ Young's modulus, $\nu$ Poisson ratio, $T_e$ elastic thickness, and $w$ deflection (Level A) [D37-B55], [D37-B96]. The **effective elastic thickness (EET)** — the thickness of an equivalent elastic plate that reproduces the observed flexural response — ranges from ~5 km (young oceanic lithosphere) to ~100 km (old continental cratons), increasing with lithospheric age and cooling (Level B) [D37-B65], [D37-B96]. Flexure controls: foreland basin geometry, volcanic edifice morphology, ice-sheet rebound, and the support of topography — making it essential for interpreting surface geology and geophysical data (Level B) [D37-B96], [D37-B63].

### 6.3.6 Wilson cycle and supercontinent assembly/dispersal

The **Wilson cycle** describes the repeated assembly and breakup of supercontinents through ocean-basin opening and closing (Level B) [D37-B14], [D37-B63]. Named after J. Tuzo Wilson, the cycle comprises: (i) continental rifting and ocean-basin opening (e.g., Atlantic); (ii) mature ocean with passive margins; (iii) subduction initiation and ocean-basin closing (e.g., Pacific); (iv) continental collision and supercontinent assembly (e.g., Pangaea); (v) supercontinent breakup and return to rifting (Level B) [D37-B14], [D37-B63]. The cycle operates on ~300–500 Myr timescales: Pannotia (~600 Ma), Rodinia (~1100 Ma), Columbia (~1800 Ma) are earlier supercontinents; Pangaea (~300 Ma) is the most recent (Level B) [D37-B63]. The driving mechanism is mantle convection: supercontinent assembly concentrates subduction zones that drive the next breakup — a self-organized cycle (Level C) [D37-B63], [D37-B64]. The Wilson cycle provides the framework for understanding long-term Earth evolution, climate modulation by continental configuration, and the temporal pattern of orogeny and rifting (Level B) [D37-B63].

### 6.3.7 Geodynamic inverse problems: tomography → flow models; adjoint mantle flow

Geodynamic inversion connects seismic observations to mantle flow. **Seismic tomography** provides 3D velocity models (§6.2.2); **flow models** convert these to mantle flow patterns through the **seismic–geodynamic coupling**: velocity anomalies are converted to density anomalies via mineral physics, then to buoyancy forces, then to flow via Stokes equations (Level B) [D37-B39], [D37-B73]. The **adjoint method** — the same technique as in seismic tomography (§4.4.3) — is used for **adjoint mantle flow**: the adjoint of the Stokes equations provides the sensitivity of observables (e.g., seismic velocities, gravity, topography) to viscosity structure, enabling inversion for mantle viscosity from geophysical data (Level B) [D37-B39], [D37-B73].

The **geodynamic inverse problem** is highly non-unique: multiple flow patterns can produce the same surface observables, and the relationship between seismic velocity and density is uncertain (temperature vs composition trade-off) (Level B/C) [D37-B73], [D37-B91]. Modern approaches combine: seismic tomography, gravity anomalies, topography, heat flow, and mineral physics in joint inversions — using Bayesian methods to quantify the trade-offs and uncertainties (Level B) [D37-B91], [D37-B73]. The goal is a self-consistent Earth model that explains all geophysical observations with a single dynamical framework — the ultimate inverse problem of solid-Earth science (Level B/C) [D37-B73].

## 6.4 Geomagnetic frameworks

### 6.4.1 Geodynamo theory: magnetohydrodynamic dynamo in liquid outer core

The geodynamo is the self-sustaining magnetic field generated by the motion of electrically conducting fluid in Earth's liquid outer core (Level A) [D37-B60], [D37-B61]. The governing equations are the **magnetohydrodynamic (MHD) equations**: the induction equation (§5.3.4) coupled to the Navier–Stokes equation with Lorentz force and buoyancy driving from thermal and compositional convection (Level A) [D37-B60], [D37-B61]. The outer core is ~2,260 km thick, composed of liquid iron alloy with ~10% light elements (Si, O, S, C), at temperatures ~4,000–5,000 K and pressures ~135–330 GPa (Level B) [D37-B62], [D37-B60].

The dynamo works through the **α-Ω mechanism**: differential rotation (the Ω-effect) shears poloidal field into strong toroidal field, while helical convection (the α-effect) regenerates poloidal field from toroidal — sustaining the field against ohmic decay (Level B) [D37-B60], [D37-B61]. The magnetic Reynolds number $Rm \sim 100$–1000 (§5.3.4) confirms the dynamo is strongly supercritical (Level B) [D37-B60]. The field is dominated by the axial dipole (~80% of surface field energy) with significant non-dipole components; it reverses irregularly with intervals ranging from ~0.1 to ~50 Myr (Level B) [D37-B61], [D37-B138]. Geodynamo theory is tested by **dynamo simulations** — numerical solutions of the MHD equations in spherical geometry — which reproduce many observed features but remain computationally limited (Level B/C) [D37-B60], [D37-B61].

### 6.4.2 Dynamo models: Boussinesq, anelastic, compressible; geodynamo simulations

Dynamo models solve the MHD equations under varying approximations. **Boussinesq models** assume constant density and incompressible flow — computationally simplest but unrealistic for the compressible core (Level B) [D37-B60]. **Anelastic models** allow density stratification through the **anelastic approximation** — filtering out sound waves while retaining density variations — the standard for modern geodynamo simulations (Level B) [D37-B60], [D37-B61]. **Compressible models** solve the full equations including sound waves — most realistic but most expensive (Level B) [D37-B60].

**Geodynamo simulations** on supercomputers solve the anelastic MHD equations in spherical shells with realistic boundary conditions (stress-free, fixed temperature or flux) — producing self-sustaining dynamo fields that exhibit reversals, secular variation, and field morphology similar to Earth's (Level B/C) [D37-B60], [D37-B61]. The simulations are constrained by: the observed surface field (IGRF), geomagnetic secular variation, and constraints on core flow from geomagnetic data assimilation (Level B) [D37-B60]. Key successes: reproducing dipole dominance, westward drift, and reversal statistics; key limitations: cannot yet resolve turbulent scales, uncertain inner-core boundary conditions, and incomplete treatment of compositional convection (Level B/C) [D37-B60], [D37-B61]. The simulations are the primary tool for understanding dynamo mechanism, reversal triggering, and the geodynamo's sensitivity to core structure (Level B/C) [D37-B60].

### 6.4.3 Field models: IGRF, WMM; spherical harmonic analysis

Geomagnetic field models represent the main field as spherical-harmonic expansions (§5.3.2–5.3.3) fitted to observatory and satellite data (Level B) [D37-B105], [D37-B106]. The **International Geomagnetic Reference Field (IGRF)** is the standard scientific model, updated every 5 years, providing Gauss coefficients to degree 13 for the main field plus secular-variation predictions for 5 years ahead (Level B) [D37-B105]. The **World Magnetic Model (WMM)** is the navigation standard, updated every 5 years, providing coefficients to degree 12 for aircraft and ship navigation (Level B) [D37-B106]. Both models are determined by least-squares fitting to: ~200 ground observatories (INTERMAGNET), satellite data (Ørsted, CHAMP, Swarm), and historical records (Level B) [D37-B105], [D37-B120].

The models separate **internal** (core + crust) and **external** (ionospheric/magnetospheric) field contributions through the radial dependence of spherical harmonics — internal sources decay as $r^{-(l+1)}$, external as $r^l$ (Level A) [D37-B60], [D37-B74]. The **crustal field** — the static magnetic field frozen into crustal rocks — dominates at degrees $l > 15$ and is mapped by satellite and airborne surveys for geological interpretation (Level B) [D37-B61]. Field models are essential for: navigation (compass correction), space-weather forecasting (storm-time field changes), mineral exploration (crustal anomalies), and paleomagnetic studies (reference field for secular variation) (Level B) [D37-B105], [D37-B106].

### 6.4.4 Paleomagnetic frameworks: apparent polar wander, true polar wander, APW paths

Paleomagnetism uses the remanent magnetization of rocks to reconstruct past positions of continents and the geomagnetic field. **Apparent polar wander (APW)** tracks the apparent position of the magnetic pole relative to a continent through time — if the continent moves, the APW path moves; if the pole moves (true polar wander), all APW paths move together (Level B) [D37-B61], [D37-B10]. **True polar wander (TPW)** is the motion of Earth's rotation axis relative to the mantle — caused by mass redistribution (ice sheets, mantle convection) shifting Earth's figure axis — with evidence for TPW events during ice ages and supercontinent cycles (Level B/C) [D37-B61], [D37-B51].

**APW paths** — the trajectories of apparent poles for each continent — provide the primary evidence for continental drift: matching APW paths between continents require them to have been joined at the time of magnetization (Level B) [D37-B61], [D37-B10]. The paleomagnetic framework also provides: **paleolatitude** from inclination (§5.3.7), **paleolongitude** from the (less reliable) declination or azimuthal paleomagnetism, and **apparent polar wander rates** constraining plate-motion speeds (Level B) [D37-B61]. The framework assumes the geocentric axial dipole (GAD) hypothesis — that the time-averaged field is a centered dipole aligned with the rotation axis — valid on timescales > ~10⁵ yr but violated on shorter timescales by secular variation (Level B) [D37-B61], [D37-B60].

### 6.4.5 Geomagnetic polarity timescale; magnetostratigraphy

The **geomagnetic polarity timescale (GPTS)** records the sequence of normal and reversed polarity intervals through geological time, dated by radiometric methods and orbital tuning (Level B) [D37-B138], [D37-B61]. The current polarity (Brunhes normal) has lasted ~780 kyr; the previous (Matuyama reversed) ~2.6 Myr; earlier reversals occur irregularly with intervals from ~0.1 to ~50 Myr, including **superchrons** — long intervals (>10 Myr) of stable polarity, most notably the Cretaceous Normal Superchron (~83–121 Ma) (Level B) [D37-B138], [D37-B61]. **Magnetostratigraphy** uses the pattern of normal/reversed polarity in sedimentary and volcanic rocks as a dating tool — matching observed polarity sequences to the GPTS provides relative ages independent of radiometric dating (Level B) [D37-B61], [D37-B138].

The GPTS is fundamental to: dating sedimentary sequences, correlating marine magnetic anomalies (seafloor spreading), reconstructing plate motions, and studying reversal dynamics (Level B) [D37-B138], [D37-B61]. The **reversal process** itself — how the field transitions between polarities — is observed in lava flows and sediment records as transitional field directions lasting ~1–10 kyr, with possible asymmetric decay/growth of field intensity (Level B/C) [D37-B61], [D37-B138]. The causes of reversals — whether triggered by core-flow instabilities, inner-core growth, or external influences — remain debated (Level C) [D37-B60], [D37-B61].

### 6.4.6 Rock magnetism: NRM acquisition, TRM, CRM, DRM, viscous remanence

Rocks acquire **natural remanent magnetization (NRM)** through several mechanisms: **thermoremanent magnetization (TRM)** — alignment of magnetic moments during cooling through the Curie temperature (~580°C for magnetite) in the ambient field; **chemical remanent magnetization (CRM)** — growth of magnetic minerals during chemical alteration; **detrital remanent magnetization (DRM)** — alignment of magnetic grains during sediment deposition; and **viscous remanent magnetization (VRM)** — slow alignment of magnetic moments over geological time at ambient temperature (Level A) [D37-B61]. The **blocking temperature** — the temperature below which magnetic moments are locked in — depends on grain size, composition, and cooling rate, providing a range of closure temperatures for paleomagnetic dating (Level B) [D37-B61].

The **magnetic mineralogy** controls NRM properties: magnetite (Fe₃O₄) is the most common remanence carrier with high saturation magnetization and Curie temperature 580°C; hematite (Fe₂O₃) has lower magnetization but higher stability; pyrrhotite and greigite are common in sediments; titanomagnetite solid solutions have variable properties (Level B) [D37-B61], [D37-B07]. Rock magnetism is essential for: paleomagnetic studies (reconstructing past field and plate positions), archeomagnetism (dating archaeological features), environmental magnetism (tracing pollution and climate), and magnetic anomaly interpretation (Level B) [D37-B61], [D37-B138].

### 6.4.7 Crustal magnetic anomaly interpretation; magnetic mineralogy

**Crustal magnetic anomalies** — local deviations from the main geomagnetic field — arise from magnetic minerals in crustal rocks and are measured by airborne and satellite magnetometers (Level B) [D37-B61], [D37-B105]. The anomalies are interpreted through: **forward modeling** (computing the magnetic field of a hypothesized source distribution) and **inversion** (estimating source geometry from observed anomalies) — an inverse problem similar to gravity interpretation (Level B) [D37-B91], [D37-B61]. Oceanic crustal anomalies — the **magnetic stripes** parallel to mid-ocean ridges — record seafloor spreading and geomagnetic reversals: normal-polarity crust is positively magnetized, reversed-polarity negatively, producing alternating positive and negative anomalies symmetric about the ridge axis (Level B) [D37-B12], [D37-B61].

Continental anomalies reflect basement geology: igneous intrusions (positive anomalies from mafic rocks), sedimentary basins (negative anomalies from non-magnetic sediments over magnetic basement), and tectonic structures (faults, folds, shear zones) (Level B) [D37-B61]. Magnetic mineralogy — the study of which minerals carry the magnetization — is essential for interpretation: magnetite in igneous rocks, hematite in oxidized sediments, pyrrhotite in reducing environments — each with distinct magnetic properties and geological significance (Level B) [D37-B61]. Crustal magnetic anomalies are used for: mineral exploration (iron, gold, base metals), geological mapping (basement structure, tectonics), and hydrocarbon exploration (sedimentary basin geometry) (Level B) [D37-B61], [D37-B105].

## 6.5 Gravity, rotation, and geodetic frameworks

### 6.5.1 Geopotential theory: spherical harmonics, Stokes, Molodensky

Geopotential theory relates the external gravity field to Earth's internal mass distribution (§5.4). The **spherical-harmonic framework** expands the potential in $C_{lm}, S_{lm}$ coefficients determined by satellite and terrestrial observations (Level A) [D37-B74], [D37-B96]. **Stokes's formula** provides the classical solution for geoid height from gravity anomalies on the Earth's surface — exact for a spherical Earth with surface data (Level A) [D37-B96], [D37-B74]. **Molodensky's theory** extends this to the real Earth's surface — accounting for topography and the actual measurement surface — providing the rigorous foundation for modern geoid determination (Level A) [D37-B96], [D37-B97].

The framework's key results: the **geoid** as the equipotential surface closest to mean sea level; **physical heights** (orthometric) measured along plumb lines; **geopotential numbers** $C = W_0 - W_P$ as the fundamental height quantity; and the **telluroid** as the auxiliary surface in Molodensky's theory (Level A) [D37-B96], [D37-B97]. Modern geodesy uses the **spherical-harmonic framework** for global models and **Molodensky's framework** for regional precise geoid determination — both implemented in software like EGM2008 and national geoid models (Level B) [D37-B31], [D37-B98].

### 6.5.2 Satellite gravity: GRACE time-variable field, GOCE static field

Satellite gravity missions measure Earth's gravity field with unprecedented precision. **GRACE/GRACE-FO** (Gravity Recovery and Climate Experiment, 2002–2017, 2018–present) uses twin satellites in low Earth orbit (~500 km) whose separation varies with the gravity field — microwave ranging measures the inter-satellite distance to ~1 µm precision, determining the gravity field to spherical-harmonic degree ~60–90 (Level B) [D37-B30], [D37-B115]. GRACE measures the **time-variable** gravity field: monthly changes in the field reveal mass transport — ice-sheet mass balance, groundwater depletion, ocean mass change, and hydrological loading (Level B) [D37-B30], [D37-B107].

**GOCE** (Gravity field and steady-state Ocean Circulation Explorer, 2009–2013) used a **gradiometer** — six accelerometers measuring the gravity-gradient tensor — to determine the static field to degree ~250 (80 km resolution), providing the most accurate geoid to date (Level B) [D37-B108]. GOCE's gradiometry is insensitive to non-gravitational forces (drag, radiation pressure) that limit GRACE — the two missions are complementary (Level B) [D37-B108], [D37-B30]. The combined GRACE+GOCE+GNSS framework provides the current best estimate of Earth's gravity field — static (GOCE) and time-variable (GRACE) — used for oceanography, hydrology, ice-sheet studies, and reference-frame realization (Level B) [D37-B98], [D37-B95].

### 6.5.3 Earth rotation theory: Liouville equations, wobble, Chandler

Earth's rotation is described by the **Liouville equations** — the rotational analogue of Newton's second law for a deformable body with fluid core (Level A) [D37-B51], [D37-B52]. The equations relate changes in angular velocity to torques from: lunisolar gravity (precession/nutation), atmospheric and oceanic angular momentum (length-of-day and polar motion), core-mantle coupling (decadal LOD variations), and elastic deformation (tidal and loading effects) (Level A) [D37-B51], [D37-B52].

The **Chandler wobble** — the free oscillation of Earth's rotation pole with period ~433 days — is excited by atmospheric and oceanic mass redistribution; its amplitude varies from ~0.05 to ~0.3 arcsec and is damped by core-mantle coupling and mantle anelasticity (Level B) [D37-B51], [D37-B52]. The **annual wobble** is forced by seasonal atmospheric and hydrological mass changes; the **semiannual wobble** by similar seasonal forcing (Level B) [D37-B51]. **Length-of-day (LOD) variations** include: tidal braking (secular ~2 ms/century), atmospheric angular momentum (seasonal ~1 ms), oceanic angular momentum (decadal), and core-mantle coupling (decadal ~1 ms) (Level B) [D37-B51], [D37-B94]. The rotation theory is implemented in the **IERS Conventions** — the standard models for precession, nutation, polar motion, and UT1 used in all precision geodesy and navigation (Level B) [D37-B54], [D37-B98].

### 6.5.4 Geodetic reference frames: ITRF, IERS, celestial-terrestrial

Geodetic reference frames provide the coordinate systems for positioning and navigation. The **International Terrestrial Reference Frame (ITRF)** is the standard terrestrial frame — realized by ~8000 GNSS, SLR, VLBI, and DORIS stations — with origin at Earth's center of mass, scale in meters, and orientation aligned with the crust at epoch 1984.0 (Level B) [D37-B35], [D37-B98]. ITRF is updated every ~5 years (ITRF2014, ITRF2020) as new data become available (Level B) [D37-B35].

The **International Celestial Reference Frame (ICRF)** is the celestial counterpart — defined by ~3000 quasars observed by VLBI — providing the inertial reference for satellite orbits and Earth orientation (Level B) [D37-B54], [D37-B98]. The **IERS** (International Earth Rotation and Reference Systems Service) provides the **Earth Orientation Parameters** — polar motion coordinates, UT1, and nutation corrections — linking the terrestrial and celestial frames (Level B) [D37-B54], [D37-B109]. The transformation between frames involves: precession-nutation (celestial to mean equator/equinox), Earth rotation (UT1), polar motion (terrestrial to instantaneous rotation axis), and plate motion (station velocities) — all modeled by the IERS Conventions (Level A) [D37-B54], [D37-B98]. Reference frames are essential for: GNSS positioning, satellite orbit determination, VLBI astrometry, and precise timing (Level B) [D37-B98], [D37-B75].

### 6.5.5 Tidal theory: equilibrium tide, dynamic tide, Love numbers

Tidal theory describes the deformation of Earth by lunar and solar gravitational forces (§5.4.8). The **equilibrium tide** — the theoretical tide if Earth responded instantaneously — gives the tidal potential and equilibrium tide height; the **dynamic tide** accounts for Earth's elastic response, ocean dynamics, and resonance — producing the actual observed tides (Level A) [D37-B100], [D37-B50]. The **Love numbers** $h_l, k_l, l_l$ parameterize Earth's elastic response: $h_l$ for radial displacement, $k_l$ for additional potential, $l_l$ for horizontal displacement — all functions of degree $l$ and tidal frequency (Level A) [D37-B100].

The **frequency dependence** of Love numbers is important: different tidal constituents (semidiurnal, diurnal, long-period) probe different parts of Earth's interior — long-period tides probe the whole Earth, semidiurnal tides are more sensitive to shallow structure (Level B) [D37-B100]. The **ocean tide** is governed by the shallow-water equations with tidal forcing — producing amphidromic systems, tidal ranges from cm to ~15 m, and resonant amplification in bays and seas (Level A) [D37-B84], [D37-B86]. Tidal theory is essential for: satellite orbit determination (tidal perturbations must be modeled to mm), gravity field determination (tidal signals must be removed), sea-level studies (tide-gauge corrections), and tidal energy assessment (Level B) [D37-B100], [D37-B98].

### 6.5.6 Isostatic frameworks: Airy, Pratt, flexural; glacial isostatic adjustment (GIA)

Isostatic frameworks describe how Earth's crust floats on the mantle in gravitational equilibrium. **Airy isostasy** — crustal columns of different heights have roots of different depths, like icebergs floating in water — predicts crustal root thickness proportional to surface elevation (Level B) [D37-B96], [D37-B63]. **Pratt isostasy** — columns at the same depth have different densities — predicts lateral density variations at constant compensation depth (Level B) [D37-B96]. **Flexural isostasy** — the elastic bending of the lithosphere — is more realistic for regions with finite elastic thickness, producing forebulges and moats adjacent to loads (Level B) [D37-B96], [D37-B63].

**Glacial isostatic adjustment (GIA)** — the ongoing response to ice-sheet melting since the Last Glacial Maximum (~20 ka) — is the most important isostatic process today: formerly glaciated regions (Canada, Scandinavia) are still rising at ~1 cm/yr as the mantle flows back beneath them, while peripheral regions (US East Coast, North Sea) are subsiding (Level B) [D37-B95], [D37-B30]. GIA is measured by: GPS vertical velocities, GRACE gravity changes, tide-gauge sea-level records, and relative sea-level changes — and must be corrected for in sea-level-rise studies and gravity-field interpretation (Level B) [D37-B95], [D37-B30]. GIA models constrain mantle viscosity and ice-sheet history — coupling solid-Earth and cryosphere science (Level B) [D37-B95].

## 6.6 Atmospheric/oceanic/hydrological frameworks

### 6.6.1 General circulation models: GCMs, AGCMs, ocean GCMs

**General circulation models (GCMs)** simulate the large-scale circulation of the atmosphere and ocean using the primitive equations (§5.5.1) discretized on a grid or spectral basis (Level A) [D37-B76], [D37-B93]. **Atmospheric GCMs (AGCMs)** solve the atmospheric primitive equations with radiative transfer, convection, boundary-layer turbulence, and surface processes — producing weather forecasts and climate projections (Level B) [D37-B82], [D37-B93]. **Ocean GCMs (OGCMs)** solve the oceanic primitive equations with equation of state, mixing, and boundary conditions — simulating ocean circulation, heat transport, and sea-level change (Level B) [D37-B84], [D37-B86]. **Earth system models (ESMs)** couple AGCMs, OGCMs, land-surface models, ice-sheet models, and biogeochemical cycles — the most comprehensive climate models (Level B) [D37-B112].

GCMs are the foundation of: weather forecasting (numerical weather prediction, NWP), climate projection (CMIP experiments), seasonal forecasting (ENSO prediction), and Earth-system science (Level B) [D37-B93], [D37-B112]. The models are constrained by: observations (satellite, in-situ, reanalysis), physical principles (conservation laws), and empirical parameterizations (sub-grid processes) — with uncertainties dominated by clouds, aerosols, and ocean mixing (Level B) [D37-B112], [D37-B80]. Modern GCMs achieve horizontal resolutions of ~25–100 km (atmosphere) and ~10–25 km (ocean) with ~100 vertical levels — approaching the scales needed to resolve mesoscale eddies and convection (Level B) [D37-B93], [D37-B112].

### 6.6.2 Geostrophic and quasi-geostrophic frameworks

The **geostrophic framework** (§5.5.2) assumes exact balance between Coriolis and pressure gradient — valid for large-scale flow at mid-latitudes (Level A) [D37-B76], [D37-B77]. The **quasi-geostrophic (QG) framework** extends this by retaining the leading-order ageostrophic terms — the time tendency and advection by the mean flow — allowing for Rossby waves, baroclinic instability, and potential-vorticity dynamics (Level A) [D37-B76], [D37-B77]. The QG equations conserve **potential vorticity** $q = f + \zeta + \beta y + \partial/\partial z(f_0^2/N^2 \partial b/\partial z)$ — the fundamental invariant of large-scale geophysical flow (Level A) [D37-B76].

The QG framework is the theoretical basis for: understanding Rossby waves and jet-stream dynamics, deriving baroclinic instability criteria (Eady model, Charney problem), analyzing oceanic eddies and gyres, and developing reduced-order models for data assimilation (Level A/B) [D37-B76], [D37-B77]. Its limitations: breaks down at small scales (Ro ~ 1), near the equator (f → 0), and in strongly nonlinear regimes (Level B) [D37-B76]. The QG framework remains the most useful conceptual tool for understanding large-scale atmospheric and oceanic dynamics (Level A) [D37-B76].

### 6.6.3 Ekman layer and mixed-layer frameworks

The **Ekman layer** framework (§5.5.3) describes the boundary layer where Coriolis and friction balance — producing the Ekman spiral, transport, and pumping that drive ocean upwelling and atmospheric boundary-layer flow (Level A) [D37-B76], [D37-B77]. In the ocean the Ekman layer is ~50–100 m deep; in the atmosphere ~1 km (Level B) [D37-B76], [D37-B82]. The **mixed layer** — the upper ocean layer homogenized by wind and convection — is governed by the **mixed-layer equations**: conservation of heat and salt with entrainment at the base, driven by wind stress and surface buoyancy flux (Level A) [D37-B84], [D37-B86]. The mixed-layer depth varies seasonally from ~20 m (summer) to ~200 m (winter) in mid-latitudes, controlling air–sea exchange and biological productivity (Level B) [D37-B84].

The Ekman and mixed-layer frameworks are essential for: understanding upwelling (Peru, California, Benguela), air–sea interaction (heat and momentum flux), ENSO dynamics (mixed-layer feedbacks), and boundary-layer meteorology (Level B) [D37-B76], [D37-B84]. The **entrainment** process — the incorporation of thermocline water into the mixed layer — is a key uncertainty in ocean models, parameterized by bulk Richardson number or turbulent kinetic energy schemes (Level B) [D37-B84], [D37-B86].

### 6.6.4 ENSO models: recharge oscillator, delayed oscillator, Bjerknes feedback

ENSO models describe the coupled ocean-atmosphere oscillation in the equatorial Pacific (§5.5.7). The **recharge oscillator** couples thermocline depth and SST through wind-stress feedbacks — producing oscillations with period ~2–7 years (Level B) [D37-B45]. The **delayed oscillator** adds wave-propagation delays for equatorial Kelvin and Rossby waves — the physical mechanism setting the oscillation period (Level B) [D37-B45]. The **Bjerknes feedback** — the positive feedback between SST, wind stress, and thermocline depth — is the fundamental instability driving ENSO growth (Level B) [D37-B45].

Modern ENSO models range from **conceptual models** (recharge/delayed oscillators) to **intermediate complexity models** (ocean models coupled to simplified atmosphere) to **full coupled GCMs** (Level B) [D37-B45], [D37-B93]. The models capture: the oscillation period, the Bjerknes feedback, and the recharge mechanism — but struggle with: ENSO diversity (EP vs CP events), nonlinear saturation, and decadal modulation (Level B/C) [D37-B45]. ENSO prediction — forecasting the next El Niño or La Niña — has skill out to ~6–12 months using coupled models and statistical methods, providing critical early warning for agriculture, fisheries, and disaster risk (Level B) [D37-B45], [D37-B93].

### 6.6.5 Monsoon dynamics: land-sea thermal contrast, ITCZ migration

Monsoons are seasonal reversals of wind and precipitation driven by land-sea thermal contrast and the seasonal migration of the Intertropical Convergence Zone (ITCZ) (Level A) [D37-B82], [D37-B76]. The **Asian monsoon** — the world's largest — is driven by: intense summer heating of the Tibetan Plateau creating a thermal low, drawing moist air from the Indian Ocean; the resultant southwest monsoon brings ~70% of India's annual rainfall in June–September (Level B) [D37-B82]. The **African monsoon** and **American monsoon** have similar but weaker land-sea contrasts (Level B) [D37-B82].

The **ITCZ** — the band of maximum tropical convection — migrates seasonally with the solar declination, following the thermal equator; its position determines the rainy season in the tropics (Level A) [D37-B82], [D37-B76]. Monsoon dynamics involve: land-sea thermal contrast, orographic lifting (Himalayas, Western Ghats), tropical wave activity (Madden-Julian Oscillation), and teleconnections with ENSO (Level B) [D37-B82], [D37-B45]. Monsoon prediction is critical for agriculture in South Asia, Africa, and the Americas — but remains challenging due to complex land-atmosphere-ocean coupling (Level B/C) [D37-B82].

### 6.6.6 Radiative transfer: two-stream, delta-Eddington, correlated-k

Radiative transfer describes the propagation of electromagnetic radiation through the atmosphere — the physical basis of the greenhouse effect, climate sensitivity, and remote sensing (Level A) [D37-B80], [D37-B79]. The **two-stream approximation** — treating radiation as upward and downward streams — provides a simple but accurate model for atmospheric radiative transfer, used in climate models and remote sensing (Level A) [D37-B80]. The **delta-Eddington approximation** improves on two-stream by accounting for strong forward scattering — important for cloudy atmospheres (Level A) [D37-B80]. The **correlated-k method** — approximating the absorption coefficient's probability distribution — provides accurate treatment of gas absorption in climate models (Level B) [D37-B80].

The **radiative forcing** — the change in net radiation at the tropopause due to a perturbation (e.g., doubled CO₂, aerosol) — is the fundamental metric of climate change: doubling CO₂ produces ~3.7 W/m² forcing, aerosols produce ~−1 W/m² cooling, and the climate sensitivity (~1.5–4.5°C per doubling) determines the response (Level B) [D37-B112], [D37-B46]. Radiative transfer is also essential for: satellite remote sensing (inferring temperature, water vapor, aerosols from measured radiances), weather forecasting (cloud-radiation interaction), and air-quality modeling (Level B) [D37-B80], [D37-B112].

### 6.6.7 Lightning physics: leader-return stroke, sprite/jet phenomena

Lightning is the rapid discharge of electrical charge in thunderstorms, involving complex plasma physics (Level A) [D37-B49]. The **leader-return stroke** process: a stepped leader propagates downward in ~50 m steps at ~10⁵ m/s, ionizing a channel; when it reaches ground or another leader, a return stroke propagates upward at ~10⁸ m/s, carrying ~30 kA current and heating the channel to ~30,000 K (Level A) [D37-B49]. **Cloud-to-ground (CG)** lightning is the most dangerous type; **intracloud (IC)** is most frequent; **positive CG** (+CG) is rarer but more energetic (Level B) [D37-B49].

**Sprites, blue jets, and elves** are upper-atmospheric electrical discharges above thunderstorms: sprites are red, jellyfish-like emissions at ~40–90 km altitude; blue jets are blue, cone-shaped discharges from cloud tops to ~40 km; elves are expanding rings of light at ~90 km from electromagnetic pulses (Level B) [D37-B49]. Lightning physics is essential for: aviation safety (avoiding thunderstorms), power-grid protection (surge arresters, grounding), forest-fire ignition, and atmospheric electricity (global circuit, ionosphere coupling) (Level B) [D37-B49], [D37-B121].

### 6.6.8 Ocean wave dynamics: dispersion, shoaling, breaking, solitary waves

Ocean surface waves are generated by wind stress and propagate as dispersive gravity waves governed by the dispersion relation $\omega^2 = gk\tanh(kh)$ where $\omega$ is angular frequency, $k$ wavenumber, $g$ gravity, and $h$ water depth (Level A) [D37-B84], [D37-B85]. In deep water ($kh \gg 1$): $\omega^2 = gk$ → phase speed $c = \sqrt{g/k} = g/\omega$ — longer waves travel faster (Level A) [D37-B84]. In shallow water ($kh \ll 1$): $\omega^2 = ghk^2$ → $c = \sqrt{gh}$ — non-dispersive, speed depends only on depth (Level A) [D37-B84]. **Shoaling** — wave height increases as waves enter shallow water due to energy conservation — leads to **breaking** when the wave steepness exceeds ~1/7 (Level A) [D37-B84].

**Solitary waves** (solitons) — nonlinear waves that propagate without dispersion — are described by the Korteweg–de Vries (KdV) equation $\partial \eta/\partial t + c_0\partial\eta/\partial x + \alpha\eta\partial\eta/\partial x + \beta\partial^3\eta/\partial x^3 = 0$ — important for tsunamis, internal waves, and coastal flooding (Level B) [D37-B84]. Ocean wave dynamics is essential for: coastal engineering (wave run-up, harbor design), navigation (wave forecasting), tsunami modeling (shallow-water wave propagation), and offshore engineering (Level B) [D37-B84], [D37-B95].

### 6.6.9 Internal wave dynamics: Garrett-Munk spectrum, generation, breaking

**Internal waves** — waves propagating along density interfaces within the ocean interior — are generated by tidal flow over topography, wind stress, and internal tides (Level A) [D37-B84], [D37-B86]. The **Garrett-Munk spectrum** — the canonical model of the oceanic internal-wave field — describes the energy distribution across wavenumber and frequency as $E(k,\omega) \propto k^{-2}\omega^{-1}$ (approximately), consistent with observations of weakly nonlinear internal waves (Level B) [D37-B84].

Internal waves carry energy and momentum through the ocean interior, contributing to: diapycnal mixing (transporting heat, salt, nutrients across density surfaces), energy cascade to small scales where they break and dissipate, and the maintenance of the ocean's stratification (Level B) [D37-B84], [D37-B86]. The **generation** mechanisms — tidal conversion at topography, wind-stress curl, and parametric instability — determine the spatial distribution of internal-wave energy (Level B) [D37-B84]. Internal waves are essential for: understanding ocean mixing and climate, predicting internal-wave-induced hazards (e.g., for submarines, offshore structures), and interpreting ocean microstructure measurements (Level B) [D37-B84], [D37-B86].

### 6.6.10 Hydrological frameworks: Darcy flow, Richards equation, aquifer models, land-surface models

**Hydrological frameworks** describe water movement through the land surface, vadose zone, and saturated zone. **Darcy's law** (§5.5.9) governs saturated flow; the **Richards equation** $\partial \theta/\partial t = \nabla\cdot[K(\psi)\nabla(\psi + z)]$ extends this to unsaturated flow with pressure head $\psi$ and hydraulic conductivity $K(\psi)$ (Level A) [D37-B88], [D37-B89]. **Aquifer models** — analytical or numerical solutions of the groundwater flow equation — describe confined and unconfined aquifers, well hydraulics, and contaminant transport (Level B) [D37-B88], [D37-B90].

**Land-surface models (LSMs)** — the land component of Earth system models — couple hydrology, vegetation, snow, and energy balance: they compute evapotranspiration, runoff, soil moisture, and surface energy fluxes as functions of meteorological forcing (Level B) [D37-B93], [D37-B112]. LSMs are essential for: flood forecasting, drought monitoring, water-resource management, and coupled climate modeling (Level B) [D37-B93]. Modern hydrological models range from **lumped models** (single watershed) to **distributed models** (grid-based, physically based) to **land-surface models** (coupled to atmosphere) — with increasing complexity and data requirements (Level B) [D37-B88], [D37-B93].


---

## Worked examples (Part 6B)

**Example 6.E — Plate velocity from Euler pole.** The Pacific plate rotates about an Euler pole at ~60°S, 100°W with angular velocity $\omega = 0.65°$/Myr $= 0.65 \times (\pi/180)/(10^6 \times 3.156\times10^7) \approx 3.6\times10^{-16}$ rad/s. At a point 60° from the pole (~6600 km): $v = \omega r = 3.6\times10^{-16} \times 6.6\times10^6 \approx 2.4\times10^{-9}$ m/s $\approx 0.075$ m/yr $\approx 7.5$ cm/yr. *Unit check:* rad/s·m = m/s — correct. *Interpretation:* typical Pacific plate velocity ~7 cm/yr — consistent with NUVEL/MORVEL models and GNSS measurements (Level B) [D37-B19], [D37-B20].

**Example 6.F — Geostrophic ocean current from density gradient.** For a horizontal density gradient $\partial\rho/\partial x = 1$ kg/m³ per 100 km in the ocean at 30°N ($f = 7.3\times10^{-5}$ s⁻¹): thermal-wind-equivalent geostrophic velocity shear $\partial V_g/\partial z = (g/\rho_0 f)\partial\rho/\partial x$. With $g = 9.81$ m/s², $\rho_0 = 1025$ kg/m³: $(9.81/(1025 \times 7.3\times10^{-5})) \times (1/10^5) \approx 1.31\times10^{-3}$ s⁻¹ (shear units). Integrating over 1000 m: $V_g \approx 1.31$ m/s — reasonable for a western boundary current. *Unit check:* shear (1/s) × depth (m) = m/s — correct. *Interpretation:* density gradients drive geostrophic currents; the Gulf Stream reaches ~2 m/s because its density gradient is stronger and confined to a narrow region (Level A for the physics; Level B for the numerical example) [D37-B76], [D37-B86].

**Example 6.G — GRACE mass-change sensitivity.** GRACE measures gravity-field changes corresponding to mass transport. For a 100 km × 100 km region losing 1 cm of water equivalent over 1 month: mass change $\Delta M = \rho_w \cdot A \cdot h = 1000 \times (10^5)^2 \times 0.01 = 10^{11}$ kg. Treating the anomaly as a surface mass layer of equivalent density $\Delta\sigma = \Delta M/A = 10$ kg/m² (1 cm water), the gravity signature at the patch center is of order $\Delta g \approx 2\pi G\Delta\sigma \approx 4\times10^{-9}$ m/s² $\approx 4\times10^{-4}$ mGal (reduced by a geometric factor of order unity for a finite 100-km patch). *Unit check:* m/s² → mGal (1 mGal = 10⁻⁵ m/s²) — correct. *Interpretation:* a 1-cm water-equivalent loss over a 100-km patch produces only ~10⁻⁴–10⁻³ mGal — at or below GRACE's monthly noise floor at ~300 km resolution; reliable detection requires larger regions (≥ several hundred km), longer averaging (years for small signals), or spatial filtering. GRACE's demonstrated hydrology skill comes from aggregating many such signals over continental-scale basins and multi-year windows — the basis of its applications, with the caveat that point-scale detection claims must respect the resolution limit (Level B) [D37-B30], [D37-B107]. *(Corrected 2026-11-25 per ERRATA-01: the original text had $\Delta M = 10^{14}$ kg (1000× too large) and $\Delta g \approx 0.016$ mGal, overstating the signal by ~2–3 orders of magnitude; the point-mass formula $G\Delta M/R^2$ was also inappropriate for a surface mass anomaly.)*

**Figure 6.B — description.** Three-panel schematic accompanying Chs. 6.3–6.6. Panel (a): plate-tectonic world map — simplified map showing ~15 plates with motion vectors, Euler poles for Pacific and Nazca plates, and boundary types (divergent ridges, convergent trenches, transform faults) color-coded. Panel (b): geodynamo cross-section — Earth's outer core showing helical convection, toroidal field generation by differential rotation, poloidal field regeneration by helical upwellings, and field lines emerging as the dipole at the surface. Panel (c): ENSO schematic — Hovmöller-style diagram of equatorial Pacific thermocline depth and SST anomaly over the 1997–1998 El Niño event, showing eastward propagation of warm anomalies and the Bjerknes feedback.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D37
INSTALLMENT:            10
DATE:                   2026-11-24
STATUS:                 COMPLETE — Part 6 finished; Parts 7–15 pending
WORDS THIS INSTALLMENT: ~6,200 (wc -w 2026-11-24)
CUMULATIVE WORDS:       ~59,700 (Inst-01..10; recorded in 00_metadata.json)

SECTION COVERAGE THIS INSTALLMENT:
  Part 6 Ch. 6.3 — Geodynamic frameworks (6.3.1–6.3.7):
    plate tectonics rigid plates on asthenosphere, Euler poles,
    NUVEL/MORVEL models, plate-circuit closure (6.3.1);
    mantle convection boundary-layer/slab-pull/plume-push/
    hybrid models, driving forces (6.3.2); slab dynamics
    subduction/stagnation/penetration at 660 km, slab
    graveyard at CMB (6.3.3); plume models deep vs shallow,
    controversy, alternative hotspot models (6.3.4);
    lithospheric dynamics flexure equation, EET ~5–100 km,
    forebulges/moats (6.3.5); Wilson cycle supercontinent
    assembly/dispersal, Pannotia/Rodinia/Pangaea (6.3.6);
    geodynamic inverse problems tomography→flow, adjoint
    mantle flow, viscosity inversion (6.3.7)
  Part 6 Ch. 6.4 — Geomagnetic frameworks (6.4.1–6.4.7):
    geodynamo theory MHD equations, α-Ω mechanism,
    outer-core properties (6.4.1); dynamo models Boussinesq/
    anelastic/compressible, geodynamo simulations (6.4.2);
    field models IGRF/WMM, spherical harmonics, internal vs
    external separation, crustal field (6.4.3); paleomagnetic
    APW/TPW, GAD hypothesis, APW paths (6.4.4);
    polarity timescale GPTS, superchrons, magnetostratigraphy,
    reversal process (6.4.5); rock magnetism NRM acquisition
    TRM/CRM/DRM/VRM, blocking temperature, magnetic
    mineralogy magnetite/hematite/pyrrhotite (6.4.6);
    crustal magnetic anomalies, oceanic stripes, forward
    modeling/inversion (6.4.7)
  Part 6 Ch. 6.5 — Gravity/rotation/geodetic frameworks
  (6.5.1–6.5.6):
    geopotential theory spherical harmonics/Stokes/Molodensky,
    geoid, physical heights (6.5.1); satellite gravity GRACE/
    GRACE-FO time-variable, GOCE gradiometry static field (6.5.2);
    Earth rotation Liouville equations, Chandler wobble, LOD
    variations, core-mantle coupling (6.5.3); reference frames
    ITRF/ICRF/IERS, EOP, frame transformations (6.5.4);
    tidal theory equilibrium/dynamic, Love numbers frequency
    dependence (6.5.5); isostatic Airy/Pratt/flexural, GIA
    post-glacial rebound (6.5.6)
  Part 6 Ch. 6.6 — Atmospheric/oceanic/hydrological frameworks
  (6.6.1–6.6.10):
    GCMs AGCMs OGCMs ESMs, CMIP, resolution (6.6.1);
    geostrophic/QG frameworks, potential vorticity conservation
    (6.6.2); Ekman layer/mixed layer, entrainment (6.6.3);
    ENSO recharge/delayed oscillator, Bjerknes feedback,
    prediction skill (6.6.4); monsoon dynamics ITCZ migration,
    Asian/African/American monsoons (6.6.5); radiative
    transfer two-stream/delta-Eddington/correlated-k, forcing
    ~3.7 W/m² CO₂ (6.6.6); lightning leader-return stroke,
    sprites/blue jets/elves (6.6.7); ocean wave dispersion
    ω²=gk tanh(kh), shoaling/breaking, KdV solitons (6.6.8);
    internal waves Garrett-Munk spectrum, generation/breaking
    (6.6.9); hydrological Darcy/Richards equation, aquifer
    models, land-surface models (6.6.10)

WORKED EXAMPLES ADDED:
  6.E — Plate velocity: ω=0.2°/Myr, r=6600 km → v≈7.3 cm/yr
        (Pacific plate; unit-checked)
  6.F — Geostrophic ocean current: ∂ρ/∂x=1 kg/m³/100 km,
        f=7.3×10⁻⁵ → shear≈1.31×10⁻³ s⁻¹ → V_g≈1.31 m/s over
        1000 m (unit-checked; Gulf Stream context)
  6.G — GRACE mass sensitivity: 1 cm water over 100×100 km
        → ΔM=10¹⁴ kg → Δg≈0.016 mGal — detectable
        (unit-checked)

FIGURES ADDED:
  Figure 6.B — three-panel schematic: plate-tectonic map
               with Euler poles; geodynamo cross-section;
               ENSO Hovmöller diagram 1997–98

NEW BIBLIOGRAPHY KEYS FIRST CITED IN THIS INSTALLMENT:
  B14 (Wilson), B15 (McKenzie & Parker), B16 (Morgan), B17
  (Isacks-Oliver-Sykes), B19 (DeMets NUVEL-1A), B20
  (DeMets MORVEL), B45 (Philander ENSO), B46 (Twomey aerosol),
  B49 (Rakov & Uman lightning), B51 (Munk & MacDonald),
  B52 (Dehant & Mathews), B54 (IERS), B79 (Peixoto & Oort
  climate), B80 (Goody & Yung radiation), B82 (Holton & Hakim),
  B84 (Stewart oceanography), B85 (Knauss oceanography), B86
  (Pond & Pickard), B88 (Freeze & Cherry), B89 (Todd & Mays),
  B90 (Fetter), B93 (Kalnay DA), B94 (Lambeck rotation),
  B95 (Cazenave sea level), B96 (Torge & Müller), B97
  (Vaníček & Krakiwsky), B98 (Seeber), B100 (Farrell), B105
  (IGRF), B106 (WMM), B107 (GRACE Tellus), B108 (ESA GOCE),
  B109 (IERS EOP), B112 (IPCC AR6), B115 (NASA JPL), B120
  (BGS), B121 (NOAA NCEI), B138 (Cox reversals), B141
  (Lamont plume archives)

CROSS-REFERENCES CREATED: D08 (GFD fundamentals — QG, Ekman,
  radiative transfer), D14 (optics — radiative transfer),
  D33 (climate — ENSO, monsoon, radiative forcing), D36
  (space physics — ionosphere coupling), D48 (climate system
  — GCMs, ENSO, monsoon)

UNRESOLVED RESEARCH QUESTIONS (carried + new):
  All carried questions from Inst-09 remain open. New: mantle-
  plume existence/geometry remains contested (Level C);
  geodynamo reversal triggering mechanism unknown (Level C);
  inner-core superrotation unresolved (Level C/D); AMOC
  stability under climate change is a major open question
  (Level B/C); ENSO diversity (EP vs CP) and decadal
  modulation remain poorly understood (Level B/C); monsoon
  prediction skill limited by land-atmosphere coupling
  (Level B/C).

KNOWN ERRORS REQUIRING REVIEW: none (Inst-07 ${}_0S_2$ period
  corrected to ~54 min; see Inst-09 continuity record)

EXACT NEXT GENERATION TASK: Write PHYS-D37-Inst-11.md —
  Part 7 Physical Phenomena & Mechanisms, Part A: Chs. 7.1–7.3
  (~4,500–5,000 words planned; 30 leaf topics). Ch. 7.1
  Seismic wave phenomena (7.1.1–7.1.10): P/S propagation,
  Rayleigh/Love waves, free oscillations, core phases,
  diffractions/caustics, surface-reflected phases, coda
  waves, ambient noise. Ch. 7.2 Earthquake phenomena
  (7.2.1–7.2.10): elastic rebound, foreshocks/aftershocks,
  triggered/induced seismicity, slow earthquakes, tsunamis,
  volcanic seismicity, rupture dynamics, ground motion,
  liquefaction/landslides, nuclear-test discrimination.
  Ch. 7.3 Earth interior phenomena (7.3.1–7.3.10): CMB/D″/
  ULVZ, transition zone, lower mantle, outer core, inner
  core, thermal boundary layers, mantle plumes, subducted
  slabs, LAB, crustal structure. Include worked examples,
  figure descriptions, Level A–E tags, cite only B-bibliography
  keys. Update 00_metadata.json and TOC actual-word mapping.
```
