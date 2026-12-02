---
title: "PHYSICS DOMAIN 37 — GEOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-Inst-04.md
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
actual_word_count: "7994 (this installment; wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 4; Part 3 Chs. 3.3–3.5 complete (Part 3 COMPLETE)"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector/tensor calculus, partial differential equations, wave physics, elasticity, electromagnetism, magnetohydrodynamics at first-year graduate level"
primary_subjects: "Geomagnetism, gravity field and geodesy, tectonics and geodynamics, atmospheric and oceanic physics, hydrology, Earth rotation"
related_domains: "PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48"
mathematical_requirements: "Spherical harmonics, potential theory, MHD induction equation, inverse problems, primitive equations, Liouville equations"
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
ACTUAL WORD COUNT:      7994 (this installment; wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 4; Part 3 Chs. 3.3–3.5 complete (Part 3 COMPLETE)
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector/tensor calculus, partial differential equations, wave physics, elasticity, electromagnetism, magnetohydrodynamics at first-year graduate level
PRIMARY SUBJECTS:       Geomagnetism, gravity field and geodesy, tectonics and geodynamics, atmospheric and oceanic physics, hydrology, Earth rotation
RELATED DOMAINS:        PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48
MATHEMATICAL REQUIREMENTS: Spherical harmonics, potential theory, MHD induction equation, inverse problems, primitive equations, Liouville equations
EXPERIMENTAL REQUIREMENTS: None assumed; instruments and networks documented in Part 8
PRIMARY SOURCES:        Hadley 1735; Rossby 1939; Charney & Eady 1949; Philander 1990; Twomey 1974; Charlson et al. 1987; Molina & Rowland 1974; Rakov & Uman 2003; Cartwright & Tayler 1971; Munk & MacDonald 1960; Dehant & Mathews 2015; IERS Conventions 2010
SECONDARY SOURCES:      Jacobs; Merrill, McElhinny & McFadden; Stacey & Davis; Turcotte & Schubert; Davies; Karato; Vallis; Pedlosky; Gill; Wallace & Hobbs; Holton & Hakim; Randall; Stewart; Pond & Pickard; Wunsch; Freeze & Cherry; Todd & Mays; Fetter; Kaula; Seeber; Torge & Müller; Cazenave & Llovel; Farrell; Lambeck; Moritz & Müller
KNOWN LIMITATIONS:      Installments 5–12 pending; Parts 4–15 incomplete; planetary-seismology claims still lack dedicated bibliography entries (flagged); GRACE hydrology/tide entries B32–B33 remain "(verify)"-flagged and are cited conservatively
NEXT INSTALLMENT:       PHYS-D37-Inst-05.md (Part 4 Mathematical Foundations, Chs. 4.1–4.5)
```

**Installment:** 04 · **Parts covered:** Part 3 Chs. 3.3–3.5 (geomagnetic and gravity concepts; tectonic and geodynamic concepts; atmospheric, oceanic, hydrological, and rotation concepts) — **Part 3 complete** · **Evidence classification:** Levels A–E applied inline; citations use [D37-Bnn] keys mapped to `plan/BIBLIOGRAPHY.md` (research cutoff 2026-11-24). Bibliography entries carrying "(verify)" flags (B07, B13, B32, B33, B35) are cited only for claims the underlying source clearly supports; specific page ranges are not asserted. Where a claim rests on literature not yet staged as a bibliography entry, it is flagged explicitly.

---

# PART 3 — FUNDAMENTAL CONCEPTS & TERMINOLOGY (Part B)

*Chs. 3.3–3.5 complete Part 3. As in Part A, each leaf topic states the physical definition, the governing relation or observational basis, the modern measurement method, and — where the TOC prescribes — a terminology-distinction note.*

## 3.3 Geomagnetic and gravity concepts

### 3.3.1 Main field vs external field; core vs crustal sources

The geomagnetic field is conventionally separated by source region and timescale. The **main (internal) field** originates inside Earth — dominantly the convecting liquid outer core (the geodynamo, §3.3.2) with a smaller contribution from magnetized crustal rocks — and varies on timescales from years (secular variation, §3.3.3) to millions of years (reversals, §3.3.4). The **external field** is produced by currents in the ionosphere and magnetosphere (Sq, ring, and tail currents) and varies on timescales of minutes to days; it is screened from the core field in satellite and observatory processing but carries its own geophysical content — space-weather coupling, induction in the conducting mantle, and telluric currents in the crust (Level A for the separation; Level B/C for quantitative partitioning at any given epoch) [D37-B60], [D37-B61], [D37-B105]. Within the internal field, the core field accounts for roughly 99% of the observed variance at Earth's surface at wavelengths longer than a few hundred kilometers; crustal anomalies become dominant at wavelengths below ~200–500 km and are measured by airborne and marine surveys rather than global models (Level B) [D37-B105], [D37-B120].

### 3.3.2 Geodynamo: self-sustaining MHD process

The main field is generated by a self-sustaining magnetohydrodynamic dynamo in the liquid outer core: buoyancy-driven convection (powered primarily by secular cooling and inner-core growth, with compositional buoyancy from light-element exclusion at the inner-core boundary) shears and twists field lines, and the induction equation

$$\frac{\partial \mathbf{B}}{\partial t} = \nabla \times (\mathbf{u} \times \mathbf{B}) + \eta \nabla^2 \mathbf{B}$$

balances field advection against ohmic diffusion (η the magnetic diffusivity; Level A for the equation, which is treated formally in Part 5) [D37-B63], [D37-B56]. Key constraints on any working dynamo (Level A/B): (i) Cowling's anti-dynamo theorem forbids an axisymmetric steady field maintained by axisymmetric flow; (ii) the field must be regenerated faster than it diffuses — the magnetic Reynolds number in the outer core is very large; (iii) simulations of the geodynamo reproduce the dipole-dominated field, westward drift, and reversal statistics only in the correct parameter regime, which is not yet fully reachable computationally (Level C/D for specific simulation claims) [D37-B63], [D37-B70]. Modern observational constraints come from geomagnetic secular variation (satellite + observatory), inner-core seismology (Chapter 3.2), and mineral-physics estimates of core conductivity (Chapter 3.2.7); the partition of energy sources — thermal vs compositional vs possibly gravitational — remains an open research question (Level C/D) [D37-B36], [D37-B37].

### 3.3.3 Secular variation, jerks, westward drift

**Secular variation** (SV) is the slow, smooth change of the internal field: typical rates are tens of nT per year in field components, with the axial dipole moment decaying by roughly 5% per century over the last ~170 years — a rate whose extrapolation would erase the dipole in ~1,500–2,000 years, an argument sometimes made for an approaching reversal or excursion (Level B for the observed rates; Level C/D for predictive extrapolation, which is not a reliable forecast) [D37-B61], [D37-B105]. **Westward drift** is the systematic westward propagation of the non-dipole field at low latitudes at roughly 0.1–0.3° per year — interpreted as advection of field by core flow, though the drift is not uniform in longitude or time (Level B) [D37-B61]. **Geomagnetic jerks** are abrupt changes in the second time derivative of field components, identified around 1901, 1925, 1969, 1978, 1992, and 1999/2005 depending on the analysis; they are now understood as interference between different SV patterns rather than a single global event, and their physical origin in core dynamics is debated (Level B for occurrence; Level C/D for mechanism) [D37-B61]. Measurement basis: a worldwide network of ~100+ observatories (INTERMAGNET) plus the Swarm satellite constellation, which since 2013 provides the first continuous global vector-field coverage [D37-B120], [D37-B105].

### 3.3.4 Geomagnetic reversals vs excursions vs polarity subchrons

The polarity record distinguishes three phenomena that are routinely conflated (Level A for the distinctions; Level B for frequency statistics) [D37-B61], [D37-B138]. **Reversals** are global sign changes of the dipole field, lasting on average hundreds of thousands of years in a given polarity state; the most recent is the Brunhes–Matuyama reversal at ~781 ka, established by magnetostratigraphy of oceanic crust and marine magnetic anomalies [D37-B12], [D37-B138]. **Excursions** are large but transient deviations — field intensity drops of 50–90%, large directional swings — during which polarity does not fully reverse; the Laschamp excursion (~41 ka) and Mono Lake (~34 ka) are well documented in both marine and lava records. **Polarity subchrons** are brief (~10⁴–10⁵ yr) opposite-polarity intervals within a longer polarity chron, such as the Jaramillo and Olduvai subchrons within the Brunhes normal chron [D37-B138], [D37-B139]. The geomagnetic polarity timescale (GPTS) anchors seafloor-spreading chronology and the dating of sedimentary and volcanic archives; its resolution has improved from dated reversal ages every ~10⁵ yr to marine magnetic-anomaly correlations at ~10⁴ yr precision (Level A for the framework; Level C for exact ages of individual boundaries, which carry uncertainties of order 10⁴ yr) [D37-B138], [D37-B12].

### 3.3.5 Paleomagnetism: remanence, inclination, declination, APW paths

Paleomagnetism reads the fossil record of the geomagnetic field frozen into rocks at the time of formation. Primary remanence mechanisms — **TRM** (thermoremanent, acquired on cooling through the Curie point), **CRM** (chemical, during mineral growth), and **DRM** (detrital, alignment of grains during deposition) — are treated in Part 6; here the concept-level facts suffice (Level A) [D37-B61], [D37-B60]. The two directional parameters are **declination** D (azimuth of the horizontal field component, clockwise from geographic north) and **inclination** I (dip below the horizontal). For a geocentric axial dipole, the field inclination at magnetic latitude λ satisfies the dipole formula

$$\tan I = 2\tan\lambda$$

(Level A for the dipole relation; Level B for its application to real, non-dipole fields) [D37-B61]. Because rocks record the field direction *relative to the rock's position at the time of magnetization*, comparing paleopoles to the present geographic pole reveals either plate motion or true polar wander; the sequence of paleopoles for a continent defines its **apparent polar wander (APW) path**, which was decisive evidence in the continental-drift controversy (§2.4) [D37-B61], [D37-B131]. Modern paleomagnetism extends to marine magnetic anomalies (the Vine–Matthews record, §2.4.4), rock-magnetic mineralogy, and anisotropy-of-magnetic-susceptibility dating of deformation — all feeding plate-circuit and timing constraints used throughout Part 6 (Level A/B) [D37-B12], [D37-B138].

### 3.3.6 Gauss coefficients; spherical harmonic analysis

Because the geomagnetic field is predominantly of internal origin, it admits a scalar-potential representation **B** = −∇V with V harmonic outside the source region (∇²V = 0 in the source-free shell between core and magnetosphere). The potential expands in spherical harmonics:

$$V(r,\theta,\phi) = a\sum_{l=1}^{L}\left(\frac{a}{r}\right)^{l+1}\sum_{m=0}^{l}\left[g_{lm}\cos m\phi + s_{lm}\sin m\phi\right]P_{lm}(\cos\theta)$$

where a is a reference radius, P_lm the Schmidt semi-normalized associated Legendre functions, and g_lm, s_lm the **Gauss coefficients** in nT (Level A; Gauss's 1838/1839 formulation in Inst-01 §2.2.6) [D37-B60], [D37-B96]. The degree-1 terms (g_10, g_11, s_11) describe the dipole; g_10 dominates, with the dipole axis currently tilted ~11° from the rotation axis and drifting westward. The degree-2 terms describe quadrupole and octupole structure; the crustal field requires degrees l ≳ 13 and is mapped from satellites to l ~ 60–100+ (Level B for model specifics; Level A for the formalism) [D37-B105], [D37-B106]. IGRF (to degree 13, updated every 5 years) and WMM serve navigation; high-degree models from CHAMP/Swarm serve crustal studies [D37-B105], [D37-B106]. Note the formal parallel with gravity coefficients (§3.3.7) — the same spherical-harmonic machinery applies to both fields, a central theme of geodetic potential theory (Level A) [D37-B74], [D37-B96].

### 3.3.7 Geoid vs ellipsoid vs sea surface; geoid height vs gravity anomaly

Three reference surfaces are routinely conflated (Level A for definitions) [D37-B96], [D37-B62]. The **reference ellipsoid** (e.g., WGS84) is a mathematical equipotential of the normal gravity field, flattened at the poles with semimajor axis a ≈ 6378.137 km and flattening f ≈ 1/298.257. The **geoid** is the equipotential surface of Earth's *actual* gravity field coinciding with mean sea level; it undulates relative to the ellipsoid by **geoid heights** N of order ±100 m globally (typically ±30 m over the oceans, up to ~±100 m over continental mass anomalies like the Himalaya) [D37-B96], [D37-B31]. **Mean sea surface** differs from the geoid by the **sea-surface topography** — dynamic ocean height driven by currents, typically ±1 m — so the geoid is *not* the instantaneous sea surface (Level A) [D37-B84], [D37-B95]. A **gravity anomaly** is the difference between measured gravity and the normal field predicted on the ellipsoid; a **gravity disturbance** is measured gravity minus normal gravity at the *same point* — a subtle but operationally important distinction for satellite and airborne data reduction (§3.3.10) [D37-B74], [D37-B96].

### 3.3.8 Satellite gravimetry: GRACE, GOCE, CHAMP; time-variable gravity

Three satellite missions define modern gravity measurement (Level A for mission facts; Level B/C for science products) [D37-B30], [D37-B107], [D37-B108]. **GRACE** (2002–2017) and **GRACE-FO** (2018– ) measure the distance between two satellites in the same orbit to micron precision via microwave ranging; temporal changes in that distance map mass transport — the technique resolves monthly changes in terrestrial water storage, ice mass, and ocean bottom pressure at ~300 km resolution, with reported water-storage accuracies at the centimeter-equivalent level over large basins [D37-B30], [D37-B33]. **GOCE** (2009–2013) carried a gradiometer measuring the full gravity-gradient tensor, producing the highest-resolution static field to spherical-harmonic degree ~200 and resolving lithospheric structure and ocean trenches at ~100 km wavelength [D37-B108], [D37-B31]. **CHAMP** (2000–2010) combined GPS orbit tracking with accelerometry and magnetometry. The physics is orbit perturbation theory: mass anomalies perturb the satellite orbit, and tracking the orbit (GPS, laser ranging, or inter-satellite range-rate) inverts for the potential coefficients C_lm, S_lm of §3.3.6's gravity analog (Level A for the method; Level C for absolute accuracy claims) [D37-B74], [D37-B99].

### 3.3.9 Isostasy: Airy vs Pratt; Bouguer vs free-air anomalies

**Isostasy** is the observation that topography is compensated at depth so that, in approximate equilibrium, columns of equal cross-section have equal mass per unit area — mountains have deep roots, ocean basins have shallow anti-roots (Level A for the concept; Level C for any particular compensation model) [D37-B62], [D37-B96]. Two end-member models: **Airy** compensation, where surface elevation h is supported by a crustal root of depth h·ρ_c/(ρ_m − ρ_c) — for ρ_c ≈ 2700 kg/m³ and ρ_m ≈ 3300 kg/m³, a 5 km mountain has a ~19 km root; **Pratt** compensation, where elevation is supported by lateral density variations at constant compensation depth — hotter, less dense material underlies high terrain (Level A for the formulas and typical numbers) [D37-B62], [D37-B96]. Gravity anomalies are corrected for these effects differently: the **free-air correction** removes the effect of elevation (~0.3086 mGal per meter of height) to compare mass at the geoid; the **Bouguer correction** additionally removes the attraction of the rock slab between station and geoid (2πGρh ≈ 0.1119 mGal/m for ρ = 2670 kg/m³) — the **Bouguer anomaly** thereby highlights *density* contrasts within the compensated crust, while the **free-air anomaly** retains the isostatic signature [D37-B74], [D37-B62]. Local and regional isostatic adjustments — including **glacial isostatic adjustment (GIA)**, the ongoing rebound of Fennoscandia and Canada at ~10 mm/yr — are now measured by GRACE and GNSS (Level A/B) [D37-B30], [D37-B35].

### 3.3.10 Terminology distinctions

- **Declination vs inclination vs intensity:** declination is the azimuth (horizontal direction) of the field vector; inclination is its dip below the horizontal; intensity is the field magnitude. A compass measures only the horizontal component's azimuth — it cannot determine inclination or total intensity (Level A) [D37-B60].
- **Geoid vs geoid height vs gravity anomaly:** the geoid is a surface; geoid height N is its separation from the ellipsoid at a point; a gravity anomaly is a residual in *g*, not in height. N and anomalies are related through Stokes-type integrals but are not interchangeable (Level A) [D37-B74], [D37-B96].
- **Anomaly vs disturbance:** anomaly compares measured and normal gravity at different heights (with free-air reduction to the ellipsoid); disturbance compares them at the same point. Satellite products are typically disturbances; terrestrial surveys are typically anomalies (Level A/B) [D37-B74].
- **Main vs external field:** the main field is internal, slowly varying, and geodynamo-sourced; the external field is ionospheric/magnetospheric, rapidly varying, and screened out in most models — but it is geophysically real, not noise (Level A) [D37-B60], [D37-B105].

## 3.4 Tectonic and geodynamic concepts

### 3.4.1 Plate: rigid lithospheric block; plate boundary types

A **tectonic plate** is a section of lithosphere — crust plus rigid upper mantle — that moves coherently over the asthenosphere, deforming negligibly in its interior compared to its boundaries (Level A for the definition; Level C for the degree of internal rigidity, which is an approximation good to ~mm/yr strain rates) [D37-B63], [D37-B70]. MORVEL identifies ~12 major plates plus smaller microplates [D37-B20]. The three boundary types — divergent, convergent, transform (§3.4.2) — account for essentially all relative plate motion, though diffuse-deformation zones (e.g., the diffuse India–Eurasia boundary) and intraplate deformation complicate the idealization (Level A/B) [D37-B20], [D37-B28].

### 3.4.2 Divergent, convergent, transform margins; triple junctions

**Divergent margins** are spreading ridges where plates separate and new oceanic lithosphere forms; rates range from ~1 cm/yr (slow, e.g., Mid-Atlantic) to ~15 cm/yr (fast, e.g., equatorial East Pacific Rise), with intermediate ridges showing distinct tectonics (Level A/B) [D37-B20], [D37-B17]. **Convergent margins** are subduction zones or collision zones where plates converge (§3.4.3–3.4.4). **Transform margins** accommodate lateral slip between offset ridge segments (e.g., the San Andreas system); Wilson's 1965 recognition of transform faults completed the kinematic framework (Level A) [D37-B14], [D37-B17]. **Triple junctions**, where three plates meet, obey kinematic stability rules — the relative velocity vectors must be able to sum to zero; ridge–trench–trench (RTT) junctions are stable, ridge–ridge–ridge (RRR) junctions are not (Level A/B) [D37-B63], [D37-B70].

### 3.4.3 Subduction: slab, trench, volcanic arc, back-arc basin

**Subduction** is the descent of oceanic lithosphere into the mantle at convergent margins, marked by a **trench** at the surface, a dipping **slab** (the subducted plate), a volcanic **arc** where slab-derived fluids flux the overlying mantle wedge, and often a **back-arc basin** where the overriding plate extends (Level A) [D37-B17], [D37-B63]. Slab seismicity — Wadati–Benioff zones dipping to ~600–700 km — was the decisive evidence that oceanic lithosphere is recycled into the deep mantle (Isacks–Oliver–Sykes 1968, §2.4.9) [D37-B17]. Slab pull — the negative buoyancy of cold, dense lithosphere — is estimated to supply the majority (~70–90%) of the driving torque on plates, with ridge push and basal drag contributing the remainder, though partitioning is model-dependent (Level B/C) [D37-B63], [D37-B64]. Whether slabs stagnate at the 660-km discontinuity or penetrate into the lower mantle, and whether they reach the core–mantle boundary, is constrained by tomography and deep-focus seismicity but remains debated in detail (Level C/D) [D37-B38], [D37-B37].

### 3.4.4 Orogeny: collision, accretion, thrust belts

**Orogeny** is mountain building by crustal deformation. The dominant mechanism is **continental collision**, where two buoyant continental blocks converge and shorten because they cannot subduct — the Himalaya–Tibet system, built by India–Eurasia convergence at ~4–5 cm/yr since ~50 Ma, is the type example (Level A for the kinematics; Level C for finite-strain details) [D37-B20], [D37-B28]. **Accretionary orogens** grow by scraping off oceanic sediments and seamounts at subduction zones rather than by continent–continent collision — the western North American cordillera is the classic example (Level B) [D37-B63]. **Thrust belts** are the surface expression: thin-skinned thrusting in sedimentary wedges vs thick-skinned basement-involved deformation; critical taper theory relates wedge geometry to basal friction and surface slope (Level B/C) [D37-B63], [D37-B64]. Modern constraints come from GPS/GNSS velocity fields, InSAR strain maps, and seismic reflection/wide-angle profiles that image Moho geometry beneath orogens [D37-B28], [D37-B34], [D37-B35].

### 3.4.5 Rifting: continental vs oceanic; passive vs active margins

**Rifting** is extension of lithosphere. **Continental rifting** thins and eventually ruptures continental crust — the East African Rift, the Red Sea–Gulf of Aden system, and the failed rift of the North Sea are the spectrum from active to failed rifting (Level A/B) [D37-B63], [D37-B64]. **Oceanic rifting** is seafloor spreading itself. The **passive vs active margin** distinction is about the age of the boundary: a passive margin (e.g., eastern North America) is a rifted margin now far from the plate boundary, thermally subsiding; an active margin (e.g., western North America, or any subduction margin) is currently deforming. Rifted margins record breakup by syn-rift faulting, breakup unconformity, and post-rift thermal subsidence — the stratigraphic basis of basin analysis (Level B) [D37-B63], [D37-B64]. Hotspot-influenced rifting (e.g., Afar) illustrates the coupling between plume buoyancy and lithospheric extension, though the plume's role is debated (§3.4.6) [D37-B64].

### 3.4.6 Hotspots and mantle plumes; Wilson cycle

**Hotspots** are long-lived volcanic centers with age-progressive tracks (Hawaii–Emperor, Louisville, Reunion) that record plate motion over a quasi-fixed source in the deep mantle — the original evidence for **mantle plumes** (Morgan 1968) (Level A for the tracks; Level C/D for plume existence and depth extent as a general mechanism) [D37-B16], [D37-B64]. A **mantle plume** is a hypothesized narrow upwelling from the deep mantle or core–mantle boundary driven by thermal buoyancy; alternatives include upper-mantle processes (small-scale convection, lithospheric delamination) and melting anomalies unrelated to deep plumes — the "hotspot/plume" equivalence is an assumption, not a proven fact (Level C/D; this is an active controversy documented in the plan) [D37-B64], [D37-B141]. The **Wilson cycle** describes the repeated assembly and dispersal of supercontinents — Rodinia (~1 Ga), Gondwana/Pannotia (~600–500 Ma), Pangea (~335–175 Ma), and the ongoing dispersal — driven by changes in plate-circuit geometry; cycle period estimates are ~300–500 Myr (Level B/C) [D37-B14], [D37-B63].

### 3.4.7 Mantle convection: whole-mantle vs layered; slab/pile/plume debates

Mantle convection is the heat engine of plate tectonics, driven by internal heating (~20 TW radiogenic, mostly in the crust and mantle) plus primordial and core heat. The key debate — **whole-mantle vs layered convection** — has largely resolved toward whole-mantle circulation with a sluggish lower boundary layer, though compositional piles and phase-transition effects complicate the picture (Level B/C) [D37-B63], [D37-B64]. The **slab/pile/plume debates** concern the nature of lower-mantle heterogeneity: large low-shear-velocity provinces (LLSVPs) beneath Africa and the Pacific may be thermochemical piles, post-perovskite phase effects, or both; their relation to plumes and subduction history is unresolved (Level C/D) [D37-B38], [D37-B37], [D37-B64]. Convection style is diagnosed by tomography (subducted slabs penetrating the 660-km discontinuity — whole-mantle signature), geochemistry (mantle-wedge vs MORB source heterogeneity), and geodynamical modeling [D37-B38], [D37-B63].

### 3.4.8 Lithosphere-asthenosphere boundary: thermal vs mechanical vs compositional

The **lithosphere–asthenosphere boundary (LAB)** marks where the rigid plate transitions to the weaker, flowing mantle below. Three definitions coexist (Level C/D — carried unresolved flag from Inst-03) [D37-B63], [D37-B65]: **thermal** — the depth where temperature reaches the solidus or a critical fraction of melting; **mechanical/rheological** — where viscosity drops below ~10¹⁹–10²⁰ Pa·s and the material can flow on geological timescales; **seismic** — where velocities drop into the asthenospheric low-velocity zone. These need not coincide: beneath old cratons the LAB may be compositional (depleted, buoyant lithospheric mantle) rather than thermal, and beneath ridges the LAB is shallow and hot (Level B/C) [D37-B65], [D37-B38]. The mechanical definition is most useful for plate dynamics — it is the depth at which the lithosphere decouples from convective flow — but it is not directly observable; it is inferred from seismic attenuation, electrical conductivity, receiver functions, and petrology (Level C) [D37-B65], [D37-B73].

### 3.4.9 Plate motion: NUVEL, MORVEL, ITRF frames; absolute vs relative

Plate motions are quantified in two complementary frames (Level A for definitions; Level B for model specifics) [D37-B20], [D37-B35]. **Relative plate motions** — the motion of one plate with respect to another — are determined by seafloor-spreading rates, transform-fault slip, and earthquake slip vectors; the NUVEL-1A (1994) and MORVEL (2010) models give angular velocities for ~12–14 plates, typically 0.1–1.5°/Myr (Level A/B) [D37-B19], [D37-B20]. **Absolute plate motions** require a reference frame fixed in the mantle or deep Earth — the **hotspot frame** (plates move over quasi-fixed hotspots), the **no-net-rotation (NNR) frame** (the frame in which the net rotation of all plates is zero, approximating the mantle frame), and increasingly **geodetic frames** tied to the ITRF via GNSS [D37-B35], [D37-B75]. The **ITRF** (latest ITRF2014/ITRF2020) provides the terrestrial reference frame for all GNSS positions, accounting for plate motion, solid-Earth tides, and loading; it is a *geodetic* frame, not a *geodynamic* one — it tracks the solid surface, not the mantle (Level A for the distinction; Level B for implementation) [D37-B35], [D37-B109]. The choice of reference frame matters: hotspot-fixed vs NNR vs ITRF give different absolute velocities for the same relative motions, and the frame is a modeling choice, not a measurement (Level A) [D37-B35], [D37-B64].

### 3.4.10 Terminology distinctions

- **Plate vs plate boundary:** the plate is the rigid interior; the boundary is the narrow zone of concentrated deformation. Most plate area is undeforming interior; most deformation is at boundaries (Level A) [D37-B63].
- **Ridge vs rise:** a *ridge* is a fast-spreading center (e.g., East Pacific Rise); a *rise* is a slow-spreading center (e.g., Mid-Atlantic Ridge). Both are divergent margins; the distinction is spreading rate and morphology, not mechanism (Level A/B) [D37-B20], [D37-B63].
- **Hotspot vs plume:** a hotspot is the surface volcanic expression; a plume is the hypothesized deep-mantle source. The two are often equated but are not proven identical — some hotspots may have shallow origins (Level C/D) [D37-B64].
- **Rift vs transform:** a rift is extensional (divergent); a transform is lateral-slip (strike-slip). Both are plate boundaries; they differ in the relative motion accommodated, not in their role as boundaries (Level A) [D37-B63], [D37-B14].
- **Collision vs subduction:** collision is continent–continent convergence where neither side can subduct; subduction is oceanic lithosphere descending into the mantle. Both are convergent margins but differ in which lithosphere is consumed (Level A) [D37-B63].

## 3.5 Atmospheric, oceanic, hydrological, rotation concepts

### 3.5.1 Hadley cells, Ferrel cells, polar cells; jet streams

The **general circulation** of the atmosphere is organized into three cells per hemisphere (Level A for the structure; Level C for exact boundaries, which shift seasonally) [D37-B42], [D37-B76]. The **Hadley cell** is the tropical overturning: warm air rises near the equator, moves poleward aloft, descends near ~30° latitude, and returns equatorward at the surface — producing the trade winds and the subtropical deserts. The **Ferrel cell** is a thermally indirect mid-latitude cell, driven by eddy momentum fluxes rather than direct heating. The **polar cell** is a weak direct cell near the poles. **Jet streams** are narrow, fast (20–50 m/s typical, up to ~100 m/s) westerly air currents at the tropopause (~10–16 km altitude), located near the boundaries between cells — the polar jet at ~50–60° and the subtropical jet at ~30° — and are the steering currents for weather systems (Level A for existence and basic structure; Level B for quantitative climatology) [D37-B42], [D37-B81], [D37-B82].

### 3.5.2 Rossby waves; baroclinic instability; barotropic vs baroclinic

**Rossby waves** are large-scale meanders of the westerly flow arising from the latitudinal variation of the Coriolis parameter — the β-effect — with characteristic wavelengths of thousands of kilometers and periods of days to weeks; they are the weather-determining waves of mid-latitudes (Level A) [D37-B43], [D37-B76]. **Baroclinic instability** is the mechanism that converts available potential energy (stored in horizontal temperature gradients) into kinetic energy of eddies; the Charney–Eady model (1949) gives growth rates of order 1/(2 days) for mid-latitude baroclinic waves, explaining the ubiquity of cyclones and the poleward heat transport that maintains the general circulation (Level A for the mechanism; Level B for quantitative growth rates) [D37-B44], [D37-B76]. **Barotropic** flow is depth-independent (same velocity at all depths); **baroclinic** flow varies with depth, driven by horizontal density gradients — most real atmospheric and oceanic flow is baroclinic, and barotropic models are the zero-order approximation (Level A for definitions) [D37-B76], [D37-B77].

### 3.5.3 ENSO: El Niño, La Niña, Southern Oscillation; teleconnections

The **El Niño–Southern Oscillation (ENSO)** is the dominant interannual mode of climate variability, a coupled ocean–atmosphere oscillation in the tropical Pacific with periods of ~2–7 years (Level A) [D37-B45]. During **El Niño**, the eastern equatorial Pacific warms by ~1–3 °C, the Walker circulation weakens, the thermocline flattens, and rainfall shifts eastward; during **La Niña**, the reverse occurs with enhanced upwelling and cooling in the east. The **Southern Oscillation** is the atmospheric pressure-seesaw between the eastern and western Pacific that completes the coupled system. Mechanisms proposed include the **recharge oscillator** (heat content recharge/discharge) and the **delayed oscillator** (wave reflection off boundaries); both are supported by observations and models, and the truth likely involves both (Level B/C) [D37-B45]. ENSO **teleconnections** — remote climate impacts via atmospheric wave propagation — affect rainfall and temperature on every inhabited continent, making ENSO prediction a major applied problem; skillful forecasts extend ~6–12 months, limited by the spring predictability barrier (Level B/C) [D37-B45], [D37-B112].

### 3.5.4 Monsoons; ITCZ; tropical convection

The **Intertropical Convergence Zone (ITCZ)** is the belt of deep tropical convection where the trade winds of the two hemispheres converge, following the seasonal migration of the solar maximum between ~10°N and ~10°S (Level A) [D37-B81], [D37-B82]. **Monsoons** are seasonal reversals of wind and rainfall driven by the differential heating of land and ocean — the Indian monsoon, the East Asian monsoon, and the West African monsoon are the major systems, delivering ~70% of annual rainfall to billions of people (Level A for existence and importance; Level C for quantitative dynamics, which involve coupled land–atmosphere–ocean processes) [D37-B81], [D37-B82]. Tropical convection — cumulus towers reaching the tropopause — is the heat engine that drives the general circulation and transports energy poleward; its organization into clusters and its interaction with the ITCZ and monsoons are active research areas (Level B/C) [D37-B82], [D37-B112].

### 3.5.5 Aerosols: direct vs indirect radiative effects; cloud condensation nuclei

**Aerosols** are suspended solid and liquid particles in the atmosphere. Their **direct radiative effect** is scattering and absorption of sunlight — sulfate aerosols scatter (cooling), black carbon absorbs (warming) — with a net anthropogenic cooling of order −1 W/m², the largest uncertainty in climate forcing (Level A/B; IPCC AR6) [D37-B112]. Their **indirect effects** operate through clouds: aerosols act as **cloud condensation nuclei (CCN)**, increasing cloud droplet number, decreasing droplet size, and increasing cloud albedo (the **Twomey effect**, Level A for the mechanism) [D37-B46]. The **CLAW hypothesis** — that marine phytoplankton produce dimethyl sulfide (DMS), which oxidizes to sulfate aerosols that seed clouds that cool the ocean and regulate phytoplankton — proposes a biogeochemical climate feedback; it remains a hypothesis with partial evidence (Level D) [D37-B47]. Aerosol–cloud interactions are the largest source of uncertainty in climate projections (Level B/C; IPCC AR6) [D37-B112].

### 3.5.6 Ozone: stratospheric vs tropospheric; Chapman cycle

**Ozone (O₃)** exists in two distinct reservoirs with opposite radiative roles (Level A for the distinction) [D37-B113]. **Stratospheric ozone** (~90% of atmospheric O₃) absorbs harmful UV-B and UV-C, warming the stratosphere; it is produced by the **Chapman cycle** — photolysis of O₂ by UV producing O atoms that combine with O₂ — and destroyed by catalytic cycles involving NOₓ, ClOₓ, and BrOₓ. **Tropospheric ozone** is a harmful pollutant and greenhouse gas, produced by photochemistry of NOₓ and volatile organic compounds in polluted air. **Ozone depletion** by anthropogenic chlorofluorocarbons (CFCs) was predicted by Molina & Rowland (1974) and confirmed by the Antarctic ozone hole (discovered 1985); the Montreal Protocol (1987) mandated CFC phase-out, and the ozone layer is now recovering, though slowly (Level A for the science and policy; Level B for recovery rates) [D37-B48], [D37-B113].

### 3.5.7 Lightning: stepped leader, return stroke, sprites, blue jets

**Lightning** is the rapid discharge of electrical charge built up in thunderstorms. The discharge process: charge separation in the cloud creates a strong electric field; a **stepped leader** — a channel of ionized air advancing in discrete ~50 m steps — propagates downward; when it reaches ground or an upward streamer, the **return stroke** — a bright, fast (~10⁸ m/s) current pulse of ~10–100 kA — travels upward, producing the visible flash and the thunderclap (Level A for the mechanism; Level B for quantitative details) [D37-B49]. Global lightning frequency is ~100–200 strikes per second, concentrated in the tropics; the US alone records ~20–25 million strikes per year (Level B; counts depend on detection network) [D37-B49]. **Sprites**, **blue jets**, and **elves** are transient luminous events above thunderstorms, discovered in the 1990s, involving mesospheric electrical breakdown — their physics is an active research area (Level C/D) [D37-B49]. Lightning also fixes nitrogen (natural fertilizer), ignites wildfires, and produces NOₓ that affects atmospheric chemistry (Level A/B) [D37-B49], [D37-B81].

### 3.5.8 Ocean circulation: thermohaline, wind-driven, western boundary currents

Ocean circulation has two components (Level A for the framework; Level C for quantitative fluxes, which remain uncertain) [D37-B84], [D37-B87]. **Wind-driven circulation** is the gyres — the North Atlantic, North Pacific, South Atlantic, South Pacific, and Indian Ocean gyres — driven by wind stress and shaped by the Coriolis force and continental boundaries; western boundary currents (Gulf Stream, Kuroshio, Brazil, Agulhas, East Australia) are narrow, fast (~1–2 m/s), and deep-reaching; eastern boundary currents are broad, slow, and shallow (Level A) [D37-B84], [D37-B77]. **Thermohaline circulation** is driven by density differences from temperature and salinity — cold, salty water sinks in the North Atlantic and Southern Ocean, forming deep water that returns poleward at depth, completing the global overturning; the **Atlantic Meridional Overturning Circulation (AMOC)** carries ~15–20 Sv (1 Sv = 10⁶ m³/s) northward at the surface, though its stability under climate change is debated (Level B/C) [D37-B84], [D37-B87]. The two circulations interact: wind-driven upwelling brings deep water to the surface where it can be transformed into deep water, linking the surface and deep ocean (Level B) [D37-B84], [D37-B77].

### 3.5.9 Ekman transport; geostrophic balance; upwelling

**Ekman transport** is the net movement of water (or air) to the right of the wind in the Northern Hemisphere (left in the Southern), at 90° to the wind direction, caused by Coriolis deflection varying with depth in the frictional boundary layer (Level A) [D37-B77], [D37-B84]. The transport per unit length of coast is

$$M_E = \frac{\tau}{\rho f}$$

where τ is wind stress (N/m²), ρ is water density (kg/m³), and f = 2Ω sin φ is the Coriolis parameter (s⁻¹); M_E has units of m²/s — a volume transport per unit width (Level A for the relation; worked example 3.D below). **Geostrophic balance** is the steady-state balance between the pressure-gradient force and the Coriolis force: f **k** × **u** = −∇Φ/ρ — flow is parallel to isobars, not down them, and the **thermal wind relation** connects vertical wind shear to horizontal temperature gradients (Level A) [D37-B76], [D37-B77]. **Upwelling** is the rising of cold, nutrient-rich deep water to the surface, driven by wind-driven divergence — Ekman transport away from the coast — and is the basis of the world's most productive fisheries (e.g., the Peru, California, and Benguela upwelling systems) (Level A) [D37-B77], [D37-B84].

### 3.5.10 Tides: equilibrium vs dynamic theory; semidiurnal vs diurnal

**Tides** are the periodic rise and fall of sea level driven by the gravitational attraction of the Moon and Sun (Level A) [D37-B50], [D37-B100]. **Equilibrium tide theory** treats the ocean as a frictionless layer in equilibrium with the tidal potential — it predicts two high tides per day for the lunar tide (semidiurnal, period ~12.42 h for the dominant M2 constituent) and one for the diurnal constituents (~24 h), but fails to predict real tides because oceans have continents, depth variations, and friction (Level A for the theory; Level C for its failure as a predictive model) [D37-B50], [D37-B86]. **Dynamic tide theory** accounts for ocean depth, basin geometry, resonance, and friction — the real tide is a superposition of many harmonic constituents (M2, S2, K1, O1, ...) with amplitudes and phases determined by the basin's response to the forcing potential (Level A for the framework; Level B for specific constituents) [D37-B50], [D37-B86]. Tidal amplitudes range from ~0.5 m in the open ocean to ~16 m in the Bay of Fundy — dynamic amplification in resonant basins — and tidal energy dissipation (~3.5 TW) is a major sink in the Earth–Moon system's angular momentum budget, driving lunar recession at ~3.8 cm/yr (Level A/B) [D37-B50], [D37-B51], [D37-B100].

### 3.5.11 Internal waves; ocean mixed layer; thermocline

**Internal waves** are gravity waves propagating within the density-stratified ocean interior, at the interface between water layers of different density — typically the thermocline or halocline. They have wavelengths of meters to kilometers, amplitudes of meters to tens of meters, and periods from minutes to hours; they are generated by tidal flow over topography, wind, and internal tides, and they transport energy and momentum through the ocean interior, contributing to mixing (Level A for existence and importance; Level C for quantitative energy fluxes) [D37-B77], [D37-B84]. The **mixed layer** is the near-surface layer of nearly uniform temperature and salinity, mixed by wind and convection, typically 10–200 m deep depending on season and location; below it lies the **thermocline**, where temperature decreases rapidly with depth (~0.01–0.1 °C/m), isolating the warm surface from the cold deep ocean (Level A) [D37-B84], [D37-B87]. The mixed-layer depth controls air–sea exchange of heat, momentum, and gases, and is a key variable in climate models (Level B) [D37-B87], [D37-B112].

### 3.5.12 Groundwater: aquifer, porosity, permeability, Darcy flux, recharge

**Groundwater** is water stored and flowing in the pores and fractures of rocks and sediments (Level A) [D37-B88], [D37-B89]. An **aquifer** is a permeable geological formation that yields usable water; **porosity** n is the fraction of bulk volume occupied by pores (typical values 0.1–0.4 for sediments, <0.01 for crystalline rock); **permeability** k (or hydraulic conductivity K) measures the ease of flow — sand and gravel aquifers have K ~ 10⁻⁵–10⁻³ m/s, clays ~10⁻¹⁰–10⁻¹² m/s (Level A for definitions and ranges; Level C for site-specific values) [D37-B88], [D37-B90]. The **Darcy flux** (specific discharge) is

$$q = -K\frac{dh}{dl}$$

where h is hydraulic head and dh/dl the hydraulic gradient; typical groundwater velocities are mm/day to m/day — orders of magnitude slower than surface water (Level A) [D37-B88]. **Recharge** is the replenishment of groundwater by infiltration of precipitation — globally ~100,000 km³/yr, roughly 30% of land precipitation — and **baseflow** is groundwater discharge to rivers and springs; GRACE measures total water storage changes but cannot separate groundwater from soil moisture without modeling (Level A for the hydrological cycle; Level C for GRACE partitioning, given the "(verify)" flag on B33) [D37-B33], [D37-B88].

### 3.5.13 Earth rotation: precession, nutation, polar motion, Chandler wobble, LOD

Earth's rotation is not uniform or fixed in direction; it exhibits a hierarchy of motions (Level A for the framework; Level B for amplitudes) [D37-B51], [D37-B52], [D37-B53]. **Precession** is the slow (~25,771 yr) cone-like motion of the rotation axis in space, caused by the torque of the Sun and Moon on Earth's equatorial bulge; **nutation** is the shorter-period (~18.6 yr dominant) nodding of the axis, also driven by lunar and solar torques (Level A) [D37-B52], [D37-B54]. **Polar motion** is the wander of the rotation pole relative to the crust, comprising a forced annual wobble and the **Chandler wobble** — a free oscillation of the non-rigid Earth with period ~433 days, excited by geophysical fluids (atmosphere, oceans, groundwater) (Level A for the Chandler wobble; Level C for excitation partitioning) [D37-B51], [D37-B53], [D37-B109]. **Length of day (LOD)** variations — milliseconds to tens of milliseconds on interannual to decadal timescales — reflect angular momentum exchange between the solid Earth and fluid envelopes; the long-term tidal braking increases the day by ~2 ms/century and drives lunar recession (Level A/B) [D37-B51], [D37-B94]. These motions are measured by VLBI, SLR, and GNSS and are modeled by the IERS Conventions [D37-B54], [D37-B109].

### 3.5.14 Common misconceptions catalog

- **"The Coriolis effect makes water drain backward in sinks."** False: at sink scales the Rossby number is large; Coriolis deflection is negligible. The effect requires basin-scale flows (Level A) [D37-B77].
- **"Weather is caused by the Sun's heating alone."** Partly true but incomplete: the general circulation requires the temperature gradient *and* Earth's rotation; without rotation there would be no jet streams or cyclones (Level A) [D37-B76].
- **"Tides are caused only by the Moon."** The Sun contributes ~46% of the lunar tidal amplitude; spring tides occur at syzygy when both align (Level A) [D37-B50].
- **"The geoid is the shape of the ocean surface."** No — the geoid is an equipotential; the ocean surface deviates by sea-surface topography (~±1 m) due to currents (Level A) [D37-B95], [D37-B84].
- **"Plates float on magma."** No — plates move over the solid but weak asthenosphere; there is no global magma ocean (Level A) [D37-B63].
- **"Hotspots prove deep plumes."** Hotspots prove long-lived mantle melting anomalies; the plume interpretation is a hypothesis, not a fact (Level C/D) [D37-B64].
- **"The magnetic poles are where the field points vertically."** The magnetic poles are where the field is vertical; they wander independently of the geographic poles and are not antipodal (Level A) [D37-B60].
- **"Ocean currents are driven only by wind."** Thermohaline circulation is density-driven; wind and density forcing are both essential (Level A) [D37-B84].
- **"Groundwater flows like rivers."** Darcy flow is laminar through pores at mm/day speeds — vastly slower than open-channel flow (Level A) [D37-B88].
- **"The Earth's magnetic field is static."** It varies on all timescales from seconds (pulsations) to millions of years (reversals) (Level A) [D37-B60], [D37-B61].

**Worked example 3.C — geomagnetic dipole moment from g₁₀.** The axial dipole coefficient g₁₀ relates to the geocentric axial dipole moment m by m = (4π/μ₀) g₁₀ a³, where a ≈ 6371 km is Earth's radius and μ₀ = 4π×10⁻⁷ H/m (Level A for the relation; Level B for current values). For IGRF-2020, g₁₀ ≈ −29,431 nT = −2.9431×10⁻⁵ T (Level B). Then

$$m = \frac{4\pi}{\mu_0} |g_{10}| a^3 = \frac{4\pi}{4\pi\times10^{-7}} \times 2.9431\times10^{-5}\ \text{T} \times (6.371\times10^6\ \text{m})^3$$

$$= 10^7 \times 2.9431\times10^{-5} \times 2.586\times10^{20} = 7.61\times10^{22}\ \text{A·m²}$$

Unit check: (H/m)⁻¹ × T × m³ = (T·m/A)⁻¹... more directly, the dipole moment of a current loop is I·A in A·m², and g₁₀ in tesla times a³ in m³ divided by μ₀ in T·m/A gives A·m² — consistent. The result ~7.6–8.0×10²² A·m² matches the accepted present-day axial dipole moment (Level A for the order of magnitude; Level B for the specific IGRF value) [D37-B105], [D37-B61]. The surface field at the magnetic equator for a dipole is B_eq = μ₀m/(4πa³) = |g₁₀| ≈ 29,431 nT ≈ 29.4 μT — consistent with the observed ~25,000–30,000 nT equatorial field intensity (Level A) [D37-B60].

**Worked example 3.D — Ekman transport in the Peru upwelling system.** Take a coastal wind stress τ = 0.15 N/m² (typical of strong upwelling-favorable winds), seawater density ρ = 1025 kg/m³, at latitude φ = 15°S where f = 2Ω sin φ = 2 × 7.292×10⁻⁵ × sin(−15°) = −3.78×10⁻⁵ s⁻¹. The Ekman transport per unit length of coast is

$$M_E = \frac{\tau}{\rho f} = \frac{0.15}{1025 \times 3.78\times10^{-5}} = \frac{0.15}{0.0387} \approx 3.87\ \text{m²/s}$$

Unit check: (N/m²) / (kg/m³ · s⁻¹) = (kg/(m·s²)) / (kg/(m³·s)) = m²/s — consistent. Over a 1000-km stretch of Peruvian coast, the offshore Ekman transport is 3.87 m²/s × 10⁶ m = 3.87×10⁶ m³/s ≈ 3.9 Sv — this offshore surface transport must be replaced by upwelling of cold, nutrient-rich deep water from below, sustaining one of the world's most productive fisheries (Level A for the physics; Level C for the specific stress and transport values, which vary with season and wind events) [D37-B77], [D37-B84]. The geostrophic return flow at depth, driven by the coastal sea-surface slope set up by the wind, completes the upwelling cell (Level A) [D37-B77].

**Figure 3.2 (described; schematic, not embedded).** A three-panel figure. Panel A: a meridional cross-section of the atmosphere showing the three-cell circulation — Hadley cell (0–30°), Ferrel cell (30–60°), polar cell (60–90°) — with rising motion at the equator and ~60°, sinking at ~30° and the poles, and the jet streams marked at the cell boundaries (~200–300 km/h at ~10–16 km altitude). Panel B: an ocean cross-section showing wind-driven Ekman transport offshore (90° to the right of the wind in NH), coastal upwelling of cold deep water, and the geostrophic return flow at depth; the thermocline is marked at ~100–500 m. Panel C: a time series of the NINO3.4 sea-surface temperature anomaly showing alternating El Niño (warm, positive) and La Niña (cold, negative) events with ~2–7 yr periodicity, annotated with the recharge/discharge oscillator phases. The figure's pedagogical point: atmospheric and oceanic circulation are both driven by the same physics — solar heating, rotation, and density gradients — but operate on different timescales and spatial scales.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D37
INSTALLMENT:            04
DATE:                   2026-11-24
STATUS:                 COMPLETE — Part 3 Chs. 3.3–3.5 finished; Part 3 COMPLETE
WORDS THIS INSTALLMENT: 7994 (wc -w 2026-11-24)
CUMULATIVE WORDS:       28837 (Inst-01..04; recorded in 00_metadata.json)

COVERAGE THIS INSTALLMENT:
  Part 3 Ch. 3.3 — Geomagnetic and gravity concepts (3.3.1–3.3.10):
    main vs external field, core vs crustal sources; geodynamo MHD;
    secular variation, jerks, westward drift; reversals vs excursions
    vs subchrons; paleomagnetism (remanence, inclination, declination,
    APW paths); Gauss coefficients and spherical harmonic analysis;
    geoid vs ellipsoid vs sea surface; satellite gravimetry
    (GRACE/GOCE/CHAMP); isostasy (Airy/Pratt, Bouguer/free-air);
    terminology distinctions (declination/inclination/intensity;
    geoid/geoid height/anomaly; anomaly/disturbance; main/external)
  Part 3 Ch. 3.4 — Tectonic and geodynamic concepts (3.4.1–3.4.10):
    plates and boundary types; divergent/convergent/transform
    margins and triple junctions; subduction (slab, trench, arc,
    back-arc); orogeny (collision, accretion, thrust belts); rifting
    (continental/oceanic, passive/active); hotspots/plumes/Wilson
    cycle; mantle convection (whole-mantle vs layered, slab/pile/
    plume debates); LAB physical definitions (thermal/mechanical/
    compositional); plate-motion frames (NUVEL, MORVEL, ITRF,
    absolute vs relative); terminology distinctions (plate/boundary,
    ridge/rise, hotspot/plume, rift/transform, collision/subduction)
  Part 3 Ch. 3.5 — Atmospheric, oceanic, hydrological, rotation
    concepts (3.5.1–3.5.14):
    Hadley/Ferrel/polar cells and jet streams; Rossby waves,
    baroclinic instability, barotropic vs baroclinic; ENSO
    (El Niño/La Niña/Southern Oscillation, teleconnections); monsoons,
    ITCZ, tropical convection; aerosols (direct/indirect effects, CCN,
    CLAW hypothesis); ozone (stratospheric vs tropospheric, Chapman
    cycle, CFC depletion); lightning (stepped leader, return stroke,
    sprites/blue jets); ocean circulation (thermohaline, wind-driven,
    western boundary currents); Ekman transport, geostrophic balance,
    upwelling; tides (equilibrium vs dynamic, semidiurnal/diurnal);
    internal waves, mixed layer, thermocline; groundwater (aquifer,
    porosity, permeability, Darcy flux, recharge); Earth rotation
    (precession, nutation, polar motion, Chandler wobble, LOD);
    common misconceptions catalog

WORKED EXAMPLES ADDED:
  3.C — Geomagnetic dipole moment from g₁₀: g₁₀ = −29,431 nT
        (IGRF-2020) → m = (4π/μ₀)|g₁₀|a³ ≈ 7.6×10²² A·m²;
        B_eq = |g₁₀| ≈ 29.4 μT (unit-checked)
  3.D — Ekman transport in Peru upwelling: τ = 0.15 N/m²,
        ρ = 1025 kg/m³, f = −3.78×10⁻⁵ s⁻¹ (15°S) →
        M_E ≈ 3.87 m²/s; over 1000 km coast ≈ 3.9 Sv offshore
        transport (unit-checked)

FIGURES ADDED:
  Figure 3.2 — three-panel schematic: atmospheric three-cell
               circulation + jet streams; ocean Ekman/upwelling
               cross-section; NINO3.4 SST anomaly time series

NEW BIBLIOGRAPHY KEYS FIRST CITED IN THIS INSTALLMENT:
  B42 (Hadley 1735), B43 (Rossby 1939), B44 (Charney–Eady 1949),
  B45 (Philander ENSO), B46 (Twomey 1974), B47 (Charlson CLAW),
  B48 (Molina–Rowland 1974), B49 (Rakov–Uman lightning),
  B50 (Cartwright–Tayler tides), B51 (Munk–MacDonald rotation),
  B52 (Dehant–Matrices precession/nutation), B53 (Moritz–Müller
  rotation), B54 (IERS Conventions), B74 (Kaula satellite geodesy),
  B75 (Hofmann-Wellenhof GNSS), B76 (Vallis GFD), B77 (Pedlosky GFD),
  B78 (Gill atmosphere-ocean), B79 (Peixoto–Oort climate),
  B80 (Goody–Yung radiation), B81 (Wallace–Hobbs atmosphere),
  B82 (Holton–Hakim dynamics), B83 (Randall atmospheric physics),
  B84 (Stewart physical oceanography), B85 (Knauss oceanography),
  B86 (Pond–Pickard ocean dynamics), B87 (Wunsch ocean inversion),
  B88 (Freeze–Cherry groundwater), B89 (Todd–Mays hydrology),
  B90 (Fetter hydrogeology), B92 (Kalnay data assimilation),
  B94 (Lambeck rotation), B95 (Cazenave sea level), B96 (Torge–Müller
  geodesy), B97 (Vaníček–Krakiwsky geodesy), B98 (Seeber satellite
  geodesy), B99 (Montenbruck–Gill orbits), B100 (Farrell deformable
  Earth), B105 (IGRF), B106 (WMM), B107 (GRACE Tellus),
  B108 (GOCE), B109 (IERS EOP), B111 (USGS NSHM), B112 (IPCC AR6),
  B113 (WMO ozone), B114 (GAIA-CLIMATE/ESA), B115 (NASA JPL),
  B116 (NSF EarthScope), B117 (FDSN), B118 (IASPEI manual),
  B119 (IUGG), B120 (BGS geomagnetic), B121 (NOAA NCEI),
  B122 (C3S/CAMS), B123 (Argo), B124 (GRACE-FO), B125 (PBO/EUREF/NGL),
  B131 (Oreskes drift rejection), B132 (Le Grand drift),
  B133 (Hallam controversies), B134 (Brinkmann Wegener),
  B135 (Menard plate tectonics), B136 (Brush–Napier history),
  B137 (Frankel drift controversy), B138 (Cox reversals),
  B139 (Glen Jaramillo), B141 (Lamont plume debate), B143 (IAGA)

CROSS-REFERENCES CREATED: D08 (fluid dynamics), D09 (elasticity/
rheology), D10 (wave physics), D11 (electromagnetism), D14 (radiation),
D17/D35 (rotation/GR), D36 (space plasma/ionosphere), D39 (atmospheric
chemistry), D42 (data assimilation/inversion), D44 (instruments),
D48 (climate), D49 (nonlinear dynamics/Rossby waves), D50 (complex
systems/ENSO)

UNRESOLVED RESEARCH QUESTIONS (carried + new):
  LAB definition remains contested (thermal vs mechanical vs
  compositional); inner-core anisotropy mechanism unresolved; ULVZ
  origin unresolved; core light-element budget unresolved; D″
  structure debated; Q values uncertain at factor-of-two level;
  "(verify)" flags on B07, B13, B32, B33, B35 remain — B32/B33 cited
  only for general GRACE water-storage capability, not specific
  numbers; B35 cited only for ITRF existence/role; planetary-
  seismology bibliography gap still flagged; geodynamo energy-source
  partition (thermal vs compositional vs gravitational) unresolved;
  plume existence/depth extent debated; AMOC stability under climate
  change debated; ENSO predictability barrier unresolved; aerosol
  indirect-effect magnitude remains largest climate-forcing
  uncertainty; Chandler wobble excitation partitioning uncertain;
  true polar wander vs plate-motion reference-frame ambiguity

KNOWN ERRORS REQUIRING REVIEW: none

EXACT NEXT GENERATION TASK: Write PHYS-D37-Inst-05.md — Part 4
  Mathematical Foundations (~9,500 words planned; Chs. 4.1–4.5, 34
  leaf topics). Ch. 4.1: vector/tensor/coordinate calculus (4.1.1–
  4.1.5: spherical/spheroidal coordinates, metric factors, vector
  identities for wave propagation, stress/strain/moment-tensor/
  anisotropy tensors, spherical harmonics definition/addition
  theorem/normalization, Legendre functions). Ch. 4.2: PDEs (4.2.1–
  4.2.6: wave equation in Cartesian/spherical/anisotropic media,
  P-SV/SH decoupling, Poisson equation for gravity/magnetism,
  advection-diffusion, Navier-Stokes in rotating frame/geostrophic,
  boundary conditions free surface/solid-solid/fluid-solid). Ch. 4.3:
  transform methods (4.3.1–4.3.5: Fourier, Laplace, Radon
  transform, WKB, ray theory/eikonal). Ch. 4.4: eigenvalue and
  inverse problems (4.4.1–4.4.5: normal modes, least squares/
  regularization, Gauss-Newton/adjoint, Bayesian UQ, resolution
  kernels). Ch. 4.5: numerical methods (4.5.1–4.5.5: finite
  difference, FEM/SEM, spectral methods, Monte Carlo/bootstrap,
  data assimilation Kalman/4D-Var/EnKF). Each section must state
  the mathematical structure, physical interpretation, notation,
  key derivations, assumptions, limitations, and applications —
  per Master Directive Part 4 requirements. Include worked examples
  with real numbers and unit checks, figure descriptions where
  warranted, and cite only keys in plan/BIBLIOGRAPHY.md (Level A–E
  inline). NOTE: Part 4 is the heaviest mathematical chapter;
  consider whether ~9,500 words suffices or whether the chapter
  needs splitting across Inst-05 and Inst-06 (TOC table allocated
  ~9,500 for Part 4; if content requires more, adjust allocation
  and document deviation).
```
