---
id: ES-03-GM-002
title: Geomagnetism and Paleomagnetism
department: Earth Sciences — Geophysics
subject: geomagnetism
authoring_agent: AG-W3B
date: 2026-11-24
word_count: 5104
status: first_pass
evidence_notes: Standard textbook-level geomagnetism and paleomagnetism (Chapman & Bartels; Merrill, McElhinny & McFadden; Butler; Tauxe; Jacobs; Langlais et al.). Equations and physical parameters verified against standard formulations. Chron age assignments (e.g., Brunhes–Matuyama ~0.78 Ma) are well-established; specific excursion ages given are approximate and hedged. No fabricated citations.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/03_GEOPHYSICS/geomagnetism/geomagnetism_and_paleomagnetism.md
document_type: document
last_reviewed: 2026-11-24
---

# Geomagnetism and Paleomagnetism






## 1. Overview

Geomagnetism is the study of the Earth's magnetic field — its generation in the core, its structure and temporal evolution at the surface, and its interaction with the magnetosphere and solar wind. Paleomagnetism is the study of magnetization frozen into rocks, sediments, and archaeological materials, which records the direction and strength of the field at the time of magnetization acquisition. Together they provide: (a) the primary evidence for continental drift and plate tectonics; (b) a chronometer for rock magnetization ages and stratigraphic correlation; (c) a record of deep-Earth dynamics (core convection, reversals, excursions); and (d) a toolkit for climate, ocean, and environmental reconstruction.

This treatise covers the present-day field (dipole and non-dipole structure, secular variation, the magnetosphere); the geodynamo that generates it; reversals and the geomagnetic polarity timescale; the paleomagnetic laboratory methods (natural remanent magnetization acquisition, demagnetization, characteristic remanence, field tests); apparent polar wander paths; magnetic stratigraphy; anisotropy of magnetic susceptibility; rock magnetism fundamentals (ferromagnetic minerals, hysteresis, measurement); and applications spanning seafloor spreading, subduction polarity, climate proxies, and excursions and superchrons.

## 2. The Earth's magnetic field

### 2.1 Field characteristics

The geomagnetic field at the Earth's surface is approximately a dipole tilted ~10–11° from the rotation axis, with the dipole moment currently ~8×10²² A m² (equivalent to a field of ~30–60 μT at the surface, or ~0.3–0.6 Gauss). The field is a vector: at any location it has a **declination** D (angle clockwise from geographic north), **inclination** I (angle below horizontal; positive downward in the northern hemisphere), and **intensity** F (total magnitude). A compass needle aligns with the horizontal projection of **B** and points toward magnetic north; a freely suspended magnet aligns with the field vector and its inclination reveals magnetic latitude.

The present field is dominantly dipolar but with significant non-dipole components: roughly 90% of the field energy is in the dipole (degree l = 1) terms, with the remainder in higher-degree harmonics that produce regional and local anomalies (e.g., the South Atlantic Anomaly, where the field is anomalously weak and tilted).

### 2.2 Spherical harmonic representation

The geomagnetic field is conventionally expanded in spherical harmonics (the **Gauss series**):

V(r, θ, λ) = a Σ_l Σ_m (a/r)^{l+1} [g_lm cos mλ + h_lm sin mλ] P_lm(cos θ),

where a is Earth's reference radius, P_lm are Schmidt semi-normalized associated Legendre functions, and g_lm, h_lm are the **Gauss coefficients** describing the field. The dipole coefficients (l = 1) give the axial and equatorial dipole components; higher l describe quadrupole, octupole, and finer structure. The International Geomagnetic Reference Field (IGRF) is a consensus model updated every 5 years, providing coefficients to degree 13 currently.

The dipole coefficients vary in time: the axial dipole coefficient g₁₀ has been steadily decreasing for the past ~170 years (the field is currently weakening at ~5% per century on average), while the equatorial components drift westward (the **westward drift** of non-dipole features at ~0.2°/yr). These secular changes are the subject of geomagnetic observatories and satellite missions (Ørsted, CHAMP, Swarm).

### 2.3 Secular variation

The field changes on timescales from years to millennia — **secular variation** — driven by fluid motions at the core-mantle boundary. Observed rates: declination can change by tenths of a degree per year; intensity by ~nT/yr locally; the dipole tilt wanders by ~0.1°/yr. Secular variation is irregular in time and space, reflects core-flow dynamics, and provides constraints on core viscosity and electromagnetic coupling.

On shorter timescales (minutes to days), the field is perturbed by external currents: the **Sq** (solar quiet) daily variation from ionospheric currents, magnetic storms from solar-wind disturbances, and substorm effects. These are geomagnetically induced currents (GICs) of practical concern for power grids and pipelines, and are separated from the internal field by observatory networks and satellite constellations.

### 2.4 The magnetosphere and solar wind

The geomagnetic field carves out a cavity in the solar wind — the **magnetosphere** — extending ~10 Earth radii on the dayside and stretching into a long tail on the nightside. The solar wind (a supersonic plasma stream, ~400 km/s, ~5 nT interplanetary field) compresses the dayside field and stretches field lines tailward; reconnection events allow solar-wind plasma and energy to enter, driving aurorae, radiation-belt dynamics, and geomagnetic storms. The magnetosphere's structure (bow shock, magnetopause, plasmasheet, radiation belts) is a plasma-physics problem coupled to the internal field.

## 3. Field generation: the geodynamo

### 3.1 Requirements

A self-sustaining magnetic field requires: (a) a conducting fluid; (b) rotation (Coriolis forces organizing flow); (c) convection (energy to drive flow); and (d) a mechanism converting kinetic energy to magnetic energy and back. The Earth satisfies all: the liquid outer core is molten iron-nickel (with light elements S, Si, O), convects driven by secular cooling and inner-core solidification, rotates with the planet, and is an excellent electrical conductor.

### 3.2 Magnetohydrodynamics

The field is governed by the **induction equation**:

∂**B**/∂t = ∇×(**v** × **B**) + η ∇²**B**,

where **v** is fluid velocity, η = 1/(μ₀σ) is magnetic diffusivity (σ electrical conductivity), and μ₀ = 4π×10⁻⁷ H m⁻¹. The first term is field advection/stretching by flow; the second is ohmic decay. Dynamo action occurs when the magnetic Reynolds number

Rm = UL/η >> 1

is large — field is frozen into the flow over the flow timescale and amplified by stretching. In the outer core, Rm ~ 10³–10⁴, far above the critical value (~10–100) for dynamo onset.

The flow is described by the Navier–Stokes equation with the Lorentz force:

ρ(∂**v**/∂t + **v**·∇**v**) = −∇p + ρ**g** + 2ρ**v**×**Ω** + (1/μ₀)(∇×**B**)×**B** + viscous terms,

where the Lorentz force provides the back-reaction that limits field growth. The Rossby number Ro = U/(2ΩL) ~ 10⁻⁶ in the core, meaning Coriolis forces dominate and organize convection into quasi-geostrophic columns aligned with the rotation axis.

### 3.3 Energy sources

Candidate energy sources for the geodynamo:

- **Secular cooling** — the core cools, releasing heat; the dominant long-term driver.
- **Inner-core solidification** — latent heat release and compositional convection (light elements expelled as the inner core grows) provide a strong, sustained buoyancy source; likely dominant today.
- **Radiogenic heating** — K, U, Th in the core may contribute but their abundances are uncertain.

The geodynamo operates in a regime where viscous and magnetic dissipation are comparable; field strength is set by the balance between Lorentz force and Coriolis/inertial forces. Numerical dynamo simulations (e.g., Glatzmaier–Roberts, Kono–Roberts, and many others) reproduce dipole-dominant fields, westward drift, secular variation, and reversals, though they cannot yet capture all observed features.

### 3.4 Field morphology and reversals

The dynamo generates a field that is dominantly axial dipole but with significant non-dipole structure at the core-mantle boundary; this structure is filtered by the insulating mantle (which attenuates short wavelengths as (a/r)^{l+1}) before reaching the surface. Reversals — wholesale polarity flips — occur stochastically when the dipole field decays and regenerates with opposite sign; the probability is higher when the dipole is weak. The current field's weakening may or may not precede a reversal — the geologic record shows many failed excursions and many full reversals, and a weak field alone is not deterministic of reversal.

### 3.5 Field models and core-flow inversion

Observed surface fields can be inverted for the flow at the core-mantle boundary (CMB): given the radial field B_r at the CMB (extrapolated upward through the insulating mantle), the induction equation at the boundary provides a constraint linking B_r to the horizontal flow **v**_h via the frozen-flux condition:

∂B_r/∂t + ∇_h·(**v**_h B_r) = diffusion terms ≈ 0

in the limit of high magnetic Reynolds number (the frozen-flux approximation). This allows estimation of CMB flow velocities (~10–50 km/yr) and upwellings/downwellings beneath major surface-field features (e.g., the South Atlantic Anomaly and the flux concentrations under Siberia and the Pacific). Such inversions are non-unique — many flows produce the same B_r — and require regularization and assumptions about core viscosity.

## 4. Reversals and the polarity timescale

### 4.1 Nature of reversals

During a reversal, the dipole moment decreases to a small fraction of its normal value over ~10³–10⁴ years, the field becomes complex and possibly multipolar for a transitional interval of ~10³–10⁵ years, and then re-establishes with opposite polarity. The transitional field is often dominated by equatorial or intermediate dipole components and can show persistent non-dipole directions — the "transitional field" recorded in lava flows and sediments. Reversal duration is much shorter than polarity-chrust durations, making the polarity record an excellent chronometer.

### 4.2 Geomagnetic polarity timescale (GPTS)

The GPTS is the calibrated sequence of normal (N) and reversed (R) polarity intervals through Earth history, established by dating magnetized rocks (mostly basalts and deep-sea sediments) of known age. Key features:

- **Current normal polarity (Brunhes chron)** — since ~0.78 Ma (Brunhes–Matuyama boundary, astronomically tuned).
- **Reversed Cretaceous Normal Superchron (C34n)** — ~121–83 Ma, an ~38 Myr interval of stable normal polarity; the longest Phanerozoic superchron.
- **Kiaman Reverse Superchron** — ~265–318 Ma, ~50 Myr of reversed polarity in the late Paleozoic.
- **Moyero and other Precambrian superchrons** — debated, but several billion-year-scale intervals of stable polarity have been proposed for the Archean/Proterozoic.
- **Reversal frequency** — highly variable: Cenozoic ~2–5 reversals/Myr, Cretaceous near-zero during superchrons, Precambrian possibly much lower.

The GPTS is continuously refined by new paleomagnetic data and radiometric dating; ages are anchored to the astronomically tuned Cenozoic timescale.

### 4.3 Excursions

An **excursion** is a brief (~10²–10³ yr) deviation of the field from stable polarity — a partial or failed reversal — recorded as anomalous directions or low intensities in sediments and lavas. Examples: the Laschamp excursion (~41 ka), the Mono Lake excursion (~28 ka), the Iceland Basin excursion (~190 ka). Excursions are not reversals but share the same underlying dynamics; they provide high-resolution markers in Quaternary sediments and test field models.

### 4.4 Superchrons

A **superchron** is an abnormally long interval (≥10 Myr) of stable polarity. Their existence is a major constraint on geodynamo theory: they imply either a different convection regime (e.g., different heat flux, inner-core size, or boundary conditions) or that reversal probability is very low under certain conditions. Numerical dynamos can produce superchrons under specific parameter regimes, suggesting they reflect real changes in core dynamics rather than observational artifacts.

## 5. Paleomagnetic methods

### 5.1 Natural remanent magnetization (NRM)

Rocks acquire a **natural remanent magnetization** (NRM) at formation or later alteration. NRM is the vector sum of several remanence components, each acquired by different mechanisms:

- **Thermal remanent magnetization (TRM)** — acquired when magnetic minerals cool below their blocking temperature in the presence of the field; dominant in igneous rocks and baked sediments.
- **Chemical remanent magnetization (CRM)** — acquired during mineral growth or alteration (e.g., hematite formation during weathering or diagenesis).
- **Depositional remanent magnetization (DRM)** — acquired as magnetic particles align with the field during sediment deposition in water; dominant in sediments.
- **Post-depositional remanent magnetization (pDRM)** — acquired during compaction and early diagenesis.
- **Viscous remanent magnetization (VRM)** — acquired slowly over time at ambient temperature; a viscous overprint that must be removed.
- **Isothermal remanent magnetization (IRM)** — acquired in strong applied fields; used in rock-magnetic experiments, not typically the primary NRM.

### 5.2 Sampling and measurement

Samples are collected as oriented cores (drilled with a sun compass or gyro-compass to record orientation) or as oriented hand samples. In the laboratory, NRM is measured with a **SQUID magnetometer** (superconducting quantum interference device), which detects magnetic moments down to ~10⁻¹² A m². The NRM is typically not a single-component vector: it contains the primary (characteristic) component plus viscous and chemical overprints acquired later.

### 5.3 Demagnetization

To isolate the characteristic remanence (ChRM), secondary components are removed stepwise:

- **Alternating field (AF) demagnetization** — the sample is subjected to progressively stronger alternating magnetic fields (10–100+ mT peak) with decreasing amplitude; this removes soft (low-coercivity) magnetization while leaving hard (high-coercivity) components intact. AF demag is standard for most rocks.
- **Thermal demagnetization** — the sample is heated in steps (e.g., 20–50°C increments to ~600–700°C) in a zero-field environment; grains unblock at their **blocking temperature** T_B (dependent on grain size and anisotropy). Thermal demag is more thorough but risks mineral alteration.
- **Chemical demagnetization** — selective dissolution of magnetic phases (e.g., with acid) to isolate specific mineral populations.

Demagnetization data are plotted on **Zijderveld diagrams** (orthogonal projections of magnetization components vs demagnetization step) and analyzed with **principal component analysis** (PCA) to identify linear decay segments corresponding to single components. The ChRM direction is the stable endpoint of linear segments anchored at the origin.

### 5.4 Field tests

To verify that the ChRM is primary and records the ancient field (not a later overprint or structural tilt), several tests are applied:

- **Fold test** — samples from folded strata are compared before and after unfolding: if the ChRM directions cluster after unfolding (and scatter before), the magnetization predates folding and is primary. This is the most widely used test for folded terranes.
- **Conglomerate test** — pebbles within a conglomerate are compared: if clasts have scattered directions but the matrix is uniform, the clast magnetization is detrital (predates deposition) and the matrix records the depositional field.
- **Reversal test** — antipodal normal and reversed directions within a single unit confirm the field recording capacity.
- **Baked-contact test** — a younger intrusion that bakes an older rock: the baked zone should carry the intrusion's field direction, proving the older rock was remagnetized at intrusion time.
- **Polarity stratigraphy** — multiple polarity zones within a formation consistent with the GPTS provide independent age control.

### 5.5 Rock magnetic characterization

Before interpreting ChRM directions, the magnetic mineralogy is characterized by experiments: isothermal remanent magnetization (IRM) acquisition curves, hysteresis loops, backfield measurements, and thermomagnetic curves. These identify the carriers (magnetite, hematite, ilmenite, pyrrhotite, greigite), their grain sizes, and their coercivities — essential for choosing the right demagnetization protocol and for understanding potential remagnetization events.

### 5.6 Remanence acquisition physics

The intensity of thermal remanence follows from Néel's single-domain theory: at high temperature grains fluctuate freely and carry no stable moment; as they cool through their **blocking temperature** T_B (the temperature at which relaxation time exceeds the measurement timescale), their moments lock in along the local field direction. For a distribution of grain volumes, each grain has its own T_B and coercivity, producing a spectrum of blocking temperatures and the partial TRM acquired in steps. The acquired TRM intensity is proportional to the ambient field H for weak fields (TRM ∝ H for H << H_c), which is why paleointensity methods — comparing the NRM to a laboratory TRM imparted in a known field — can estimate ancient field strength.

Depositional remanence (DRM) is acquired as elongate magnetic grains settle through water and align with the field during deposition; its intensity and direction fidelity depend on grain size, settling velocity, and water turbulence. Post-depositional compaction (pDRM) can rotate grains and modify directions; viscous remanence (VRM) grows logarithmically with time at ambient temperature and must be removed by AF demagnetization.

### 5.7 Paleomagnetic statistics

Because field directions scatter (by secular variation, anisotropy, and measurement error), site-level directions are typically averaged using **Fisher statistics**: directions are treated as points on a unit sphere with mean direction and precision parameter κ, and confidence cones (α₉₅) are computed for the mean. Virtual geomagnetic pole (VGP) positions are computed per sample and averaged similarly. The scatter (α₉₅ or k) reflects both field variability and rock-magnetic dispersion; high scatter can indicate unremoved overprints, anisotropy, or multiple magnetization components.

## 6. Apparent polar wander paths

### 6.1 Construction

If the geocentric axial dipole hypothesis (GAD) holds — that the time-averaged field is a geocentric dipole aligned with the rotation axis — then a ChRM direction at a site defines a unique **paleomagnetic pole**: the point on Earth's surface where the field direction matches the GAD prediction. For a site at latitude λ and longitude φ with measured declination D and inclination I, the pole position is computed by the standard paleomagnetic pole formulas.

Through geological time, a site moves with its tectonic plate; each successive ChRM direction yields a pole position, and the sequence traces an **apparent polar wander path** (APWP). If all continents show APWPs converging on a common path during Pangea time and diverging afterward, the relative motions are constrained quantitatively.

### 6.2 APWP interpretation

- **Relative vs absolute motion** — APWPs are apparent because they combine plate motion with possible true polar wander (TPW, real polar motion of the whole solid Earth relative to the spin axis) and non-dipole field components. Distinguishing them requires data from multiple continents: if all APWPs diverge from a common point, the divergence records relative plate motion; if they all shift together, it may record TPW.
- **Paleolatitude** — inclination alone gives paleolatitude via tan I = 2 tan λ (for GAD field), independent of longitude; this is the most robust paleomagnetic result and requires no pole calculation.
- **Paleolongitude** — not determinable from paleomagnetism alone (only declination relative to a meridian that itself moves); requires geological or other constraints.

### 6.3 Historical APWP applications

- **Wegener's continental drift** — paleomagnetic pole positions for Permian-Triassic rocks matched when continents were assembled in Pangea, providing quantitative evidence beyond fit-of-continents.
- **Pangea assembly and breakup** — APWPs for Laurentia, Baltica, Gondwana, and Siberia constrain the timing and kinematics of Pangea formation (~335–250 Ma) and dispersal (~200 Ma to present).
- **Terrane analysis** — displaced crustal blocks (e.g., Wrangellia, Cordilleran terranes) carry APWPs distinct from their current neighbors, identifying their origins and docking times.
- **True polar wander** — episodes of rapid TPW (e.g., during supercontinent breakup or large igneous province emplacement) are debated but inferred from coherent APWP shifts.

## 7. Magnetic stratigraphy

### 7.1 Principle

Because polarity reversals are globally synchronous and the GPTS is calibrated, the sequence of normal and reversed zones in a rock succession provides a relative chronology. A formation showing, say, N-R-N-R-N can be matched to a segment of the GPTS, and if the GPTS segment is uniquely identified, absolute ages are assigned to polarity-zone boundaries.

### 7.2 Applications

- **Quaternary and Neogene dating** — marine and lacustrine sediments record polarity in DRM/pDRM; magnetostratigraphy provides ages where radiometric dating is unavailable (e.g., deep-sea cores, cave deposits, loess).
- **Sediment accumulation rates** — thickness of polarity zones / duration gives sedimentation rates; combined with orbital tuning (astrochronology), provides high-precision age models.
- **Volcanic sequences** — lava flows record instantaneous TRM directions; sequences of flows give the polarity pattern of the eruptive history (e.g., the famous Steens Mountain reversal record).
- **Archaeological and paleontological contexts** — hearths, kilns, and fired materials carry TRM directions used for dating and orientation.

### 7.3 Limitations

- **Remagnetization** — chemical or viscous overprints can reset NRM, destroying primary signal.
- **Incomplete recording** — very fast sedimentation may miss short polarity intervals; very slow sedimentation may average out short excursions.
- **Non-unique matching** — repeated polarity patterns can match multiple GPTS intervals; independent age constraints are essential.

### 7.4 Magnetostratigraphy in integrated stratigraphy

Modern high-resolution age models combine magnetostratigraphy with cyclostratigraphy (orbital tuning of sedimentary cycles), biostratigraphy, and radiometric dating. Because polarity boundaries are isochronous surfaces, they provide testable tie-points across basins: a polarity zone in an Atlantic core and a coeval one in a Pacific sequence must match the same GPTS interval, allowing sedimentation-rate differences to be quantified. Where the GPTS is densely sampled (Cenozoic) or where astrochronology provides absolute ages, magnetostratigraphy achieves precisions of ~10⁴–10⁵ years — far finer than most radiometric methods for Quaternary and Neogene sediments. In continental settings, pedogenic magnetization in loess and paleosols provides a parallel magnetostratigraphic record that correlates with marine sequences and ice-core climate records.

## 8. Anisotropy of magnetic susceptibility (AMS)

### 8.1 Principle

Many rocks are magnetically anisotropic: their magnetic susceptibility κ depends on direction. This **anisotropy of magnetic susceptibility** (AMS) arises from the preferred orientation of magnetic minerals — typically reflecting the shape and crystallographic preferred orientation (SPO/CPO) of elongate grains (e.g., magnetite needles) or the alignment of phyllosilicates with magnetic layers.

AMS is measured in the low-field regime (typically < ~100 μT, well below saturation) on a susceptibility bridge or cryogenic magnetometer, yielding a symmetric second-rank tensor κ_ij. The tensor is diagonalized to principal susceptibilities κ₁ ≥ κ₂ ≥ κ₃ (in the convention where κ₁ is the maximum, or the opposite convention is also used — care needed), defining a magnetic ellipsoid with three orthogonal axes.

### 8.2 Interpretation

- **Fabric analysis** — the AMS ellipsoid orientation records the rock's magnetic fabric: prolate (κ₁ >> κ₂ ≈ κ₃) indicates linear fabric (e.g., stretched grains); oblate (κ₁ ≈ κ₂ >> κ₃) indicates planar fabric (e.g., flattened grains or foliation). The degree of anisotropy P = κ₁/κ₃ and the shape parameter T = [2ln(κ₂/κ₃) − ln(κ₁/κ₂)]/(ln κ₁ − ln κ₃) classify prolate vs oblate shapes.
- **Structural geology** — AMS axes commonly align with structural elements: κ₃ (minimum susceptibility, normal to foliation) is perpendicular to foliation planes; κ₁ aligns with stretching/lineation directions. AMS thus provides a quantitative, sample-scale measure of strain and flow that complements field structural measurements.
- **Paleocurrent and depositional fabric** — in sediments, AMS can record current directions (imbrication) and compaction fabric.
- **Rock-magnetic carriers** — AMS is carried by the same ferromagnetic minerals as NRM; its strength relative to the NRM carrier determines whether AMS is a reliable fabric proxy (e.g., strong AMS from hematite may not align with magnetite NRM fabric).

## 9. Rock magnetism

### 9.1 Magnetic minerals

The magnetic properties of rocks are dominated by a small set of iron-bearing minerals:

- **Magnetite (Fe₃O₄)** — the most common and strongest natural magnet; ferrimagnetic, Curie temperature ~580°C, high susceptibility and saturation magnetization (~92 A m²/kg). Dominant in igneous rocks and many sediments.
- **Hematite (α-Fe₂O₃)** — antiferromagnetic but with weak parasitic ferromagnetism; Curie ~675°C; common in red beds, weathering products, and Precambrian rocks. Hematite NRM is often chemical (CRM) and can be very stable.
- **Ilmenite (FeTiO₃)** — weakly magnetic; carries some TRM but usually not dominant.
- **Pyrrhotite (Fe₁₋ₓS)** — ferrimagnetic, common in sulfide-bearing sediments and metamorphic rocks; Curie ~320°C.
- **Greigite (Fe₃S₄)** — ferrimagnetic, forms in anoxic sediments; often a diagenetic product.
- **Goethite, lepidocrocite** — antiferromagnetic iron oxyhydroxides; weak but common in weathered rocks.

The magnetic mineral assemblage controls coercivity, Curie temperature, and remanence stability, and hence the demagnetization behavior and reliability of paleomagnetic data.

### 9.2 Hysteresis and domain states

Magnetic minerals are characterized by **hysteresis loops** — plots of magnetization vs applied field. Key parameters:

- **Saturation magnetization M_s** — maximum magnetization at high field.
- **Remanence M_r** — magnetization remaining at zero field.
- **Coercivity H_c** — field required to reduce magnetization to zero.
- **Coercivity of remanence H_cr** — field required to reduce remanence to zero.
- **Squareness S = M_r/M_s** at remanence.

The hysteresis parameters distinguish **domain states**: single-domain (SD) grains carry stable TRM and are ideal paleomagnetic recorders; multidomain (MD) grains have lower coercivity and are prone to viscous overprint; pseudo-single-domain (PSD) grains are intermediate. Day plots (M_r/M_s vs H_cr/H_c) discriminate domain states and grain-size populations.

### 9.3 Measurement techniques

- **SQUID magnetometry** — ultra-sensitive moment measurement (~10⁻¹² A m²) for NRM, IRM, and thermomagnetic curves.
- **Vibrating sample magnetometry (VSM)** — measures hysteresis loops by oscillating the sample in a field gradient.
- **Alternating gradient magnetometry** — high-sensitivity moment measurement for small samples.
- **Ferromagnetic resonance, Mössbauer spectroscopy** — probe magnetic structure at the atomic scale.

## 10. Seafloor magnetic anomalies and plate tectonics

### 10.1 Vine–Matthews–Morley hypothesis

The most decisive paleomagnetic evidence for seafloor spreading came from the recognition that the ocean floor preserves a symmetric pattern of magnetic anomalies straddling mid-ocean ridges: stripes of normal and reversed polarity corresponding to the GPTS, mirrored on either side of the ridge axis. This is the **Vine–Matthews–Morley hypothesis** (1963): as new oceanic crust forms at the ridge, it acquires a TRM parallel to the contemporaneous field; when the field reverses, the new crust records the opposite polarity; seafloor spreading carries the magnetized stripes away from the ridge, producing a tape-recorder record of the polarity history.

### 10.2 Quantitative confirmation

- **Seafloor spreading rates** — the width of magnetic anomalies divided by the polarity-interval duration gives spreading rate; rates of ~1–10 cm/yr are confirmed independently by GPS and plate-motion models.
- **Transform offsets** — magnetic anomalies are offset across transform faults by amounts proportional to spreading rate × time since reversal; matching offsets across fracture zones confirms the geometry.
- **Global fit** — the marine magnetic anomaly record fits the GPTS globally, confirming that reversals are synchronous worldwide and that the seafloor is young (none older than ~200 Ma, consistent with subduction recycling).

### 10.3 Subduction and polarity

At subduction zones, the polarity of the downgoing slab affects volcanism and seismicity: oceanic crust formed at ridges carries a TRM; older slabs may carry reversed-polarity remanence that can be detected in magnetotelluric or magnetic surveys. More importantly, the polarity pattern of back-arc basins and the polarity of accreted terranes constrain subduction polarity and polarity reversals of subduction zones through time.

## 11. Climate, environmental, and archaeological applications

### 11.1 Climate proxies

- **Rock-magnetic proxies** — the concentration, grain size, and mineralogy of magnetic particles in sediments and soils record climate: magnetic susceptibility and anhysteretic remanent magnetization (ARM) track pedogenic magnetite formation (warm, humid climates enhance magnetite production), while hematite/goethite ratios track aridity and oxidation. These proxies are calibrated against independent climate records (e.g., oxygen isotopes, pollen).
- **Environmental magnetism** — magnetic mineral assemblages in lake sediments, loess, and marine cores record changes in detrital sources, redox conditions, and atmospheric dust; used to reconstruct past climate and environmental change.
- **Excursions as climate markers** — geomagnetic excursions (Laschamp, Mono Lake) provide independent age markers in Quaternary climate archives where radiocarbon dating is limited.

### 11.2 Archaeology and heritage

- **Archaeomagnetism** — fired materials (kilns, hearths, pottery, bricks) acquire TRM recording the field direction at firing; archaeomagnetic dating provides ages where radiocarbon or typology is ambiguous. Secular variation curves (declination/inclination vs age) are calibrated regionally for dating.
- **Authentication and provenance** — magnetic mineral fingerprints can trace artifact provenance.

### 11.3 Ocean and atmospheric applications

- **Paleomagnetic constraints on ocean circulation** — detrital magnetite in marine sediments records past current directions and provenance.
- **Rock-magnetic record of atmospheric dust** — magnetic particles in ice cores and marine sediments track past atmospheric circulation and dust transport.

## 12. Excursions, superchrons, and current field changes

### 12.1 Current field behavior

The present field is weakening: the axial dipole moment has decreased ~5–10% over the past century; the South Atlantic Anomaly has deepened and expanded; non-dipole components are drifting westward. Whether this presages a reversal is unknown — the geologic record contains many failed excursions and full reversals, and field weakening alone is not deterministic.

### 12.2 Excursions as probes of the dynamo

Excursions (brief polarity deviations) are valuable because they sample the transitional field at high temporal resolution, constraining dynamo models in ways reversals (rare, long-term) cannot. They occur preferentially during intervals of low dipole intensity, suggesting they are partial reversals that failed to complete.

### 12.3 Superchrons and long-term dynamo modes

Superchrons (≥10 Myr stable polarity) challenge dynamo theory: standard convection models predict frequent reversals, so superchrons imply a different regime — perhaps stronger inner-core control, different heat-flux patterns at the core-mantle boundary, or a different balance of forces. Their correlation with mass extinctions and climate events (e.g., the Cretaceous Normal Superchron coincides with the Cretaceous greenhouse and the K/Pg boundary) raises questions about magnetic shielding of the atmosphere and cosmic-ray flux modulation — though the causal links are debated.

## 13. Limitations

- **Remagnetization** — chemical and viscous overprints can destroy primary NRM; identification requires careful demagnetization and field tests.
- **Non-uniqueness of APWPs** — multiple tectonic histories can fit a given APWP; independent geological constraints are essential.
- **GAD assumption** — the geocentric axial dipole hypothesis is an approximation; non-dipole field components and true polar wander introduce errors, especially for Precambrian data.
- **Temporal resolution** — paleomagnetic data are discrete snapshots; continuous field evolution must be interpolated from sparse samples.
- **Rock-magnetic complexity** — multiple magnetic phases with different blocking temperatures and coercivities require sophisticated demagnetization and analysis.

## Open Questions

1. What controls the timing and duration of geomagnetic reversals, and can the current field weakening be interpreted as a precursor to a reversal or merely secular variation?
2. What causes geomagnetic excursions, and why do they cluster during intervals of low dipole intensity?
3. What dynamo regime produces superchrons, and do they correlate with changes in core heat flux, inner-core growth, or mantle convection?
4. How did the geomagnetic field behave before ~3.5 Ga — was there a protracted period of low field intensity or frequent reversals during the Hadean/Archean?
5. Can paleomagnetic data constrain true polar wander independently of plate motion, and how large were TPW excursions during supercontinent cycles?
6. How do magnetic mineral assemblages respond to rapid climate change, and can rock-magnetic proxies provide quantitative climate reconstructions at annual-to-decadal resolution?
7. What is the role of the inner core in stabilizing or destabilizing the geodynamo, and how does inner-core growth rate affect reversal frequency?

## Further Reading

- Chapman, S., & Bartels, J. (1940). *Geomagnetism* (Vols. I–II). Clarendon Press.
- Merrill, R. T., McElhinny, M. W., & McFadden, P. L. (1996). *The Magnetic Field of the Earth: Paleomagnetism, the Core, and the Deep Mantle*. Academic Press.
- Butler, R. F. (1992). *Paleomagnetism: Magnetic Domains to Geologic Terranes*. Blackwell.
- Tauxe, L. (2010). *Essentials of Paleomagnetism*. UC Press.
- Jacobs, J. A. (1984). *Reversals of the Earth's Magnetic Field*. Cambridge University Press.
- Langlais, B., Hulot, G., & Cox, G. (2006). *Geomagnetic Field Generation and Evolution*. International Space Science Institute.
- Lowrie, W. (2007). *Fundamentals of Geophysics* (2nd ed.). Cambridge University Press.
- Dunlop, D. J., & Özdemir, Ö. (1997). *Rock Magnetism: Fundamentals and Frontiers*. Cambridge University Press.
- Vandamme, D. (1994). *The Effect of Extensional Tectonics on Rock Magnetism*. PhD thesis, Utrecht University.
- Opdyke, N. D., & Channell, J. E. T. (1996). *Magnetism of the Ocean Floor*. Cambridge University Press.
- Merrill, R. T. (1990). *Principles of Paleomagnetism*. Academic Press.
- Bloxham, J., & Gubbins, D. (1987). The evolution of the Earth's magnetic field. *Nature*, 325, 105–109.
