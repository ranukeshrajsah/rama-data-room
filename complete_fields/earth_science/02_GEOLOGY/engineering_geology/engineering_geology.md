---
id: eng-geo-001
title: "Engineering Geology"
department: "Geology"
subject: "Engineering Geology & Geotechnical Earth Science"
authoring_agent: AG-15
date: 2026-11-24
word_count: 5226
status: draft-complete
evidence_notes: "Standard soil/rock mechanics, classification, and geotechnical practice. Specific code references (e.g., Eurocode, IBC) are general; project-specific standards vary by jurisdiction."
corpus_id: earth_science
corpus_path: complete_fields/earth_science/02_GEOLOGY/engineering_geology/engineering_geology.md
document_type: document
last_reviewed: 2026-11-24
---

# Engineering Geology






## 1. Scope and intellectual position

Engineering geology is the application of geological knowledge and methods to engineering practice. It studies the geological materials, structures, and processes that affect the design, construction, operation, and performance of engineered works—foundations, dams, tunnels, slopes, roads, bridges, pipelines, and buildings—and conversely how engineering works interact with geological hazards and resources. It occupies the interface between geology and geotechnical engineering: geologists characterize the ground and identify geological hazards; engineers analyze and design the response.

The discipline's central insight is that **ground is not a material you can specify in a catalog**. It is a heterogeneous, often anisotropic, stress-history-dependent natural system whose properties vary over meters or less. Site characterization—understanding what the ground actually is, in three dimensions, at the scale of the structure—is therefore the defining activity of engineering geology. No amount of laboratory testing or numerical modeling compensates for a poorly characterized site.

Engineering geology draws on engineering geology proper (site characterization, engineering geomorphology, applied structural geology, applied sedimentology), geotechnical engineering (soil and rock mechanics, foundation and earthwork design), rock mechanics, hydrogeology, and increasingly on remote sensing, geophysics, and numerical modeling.

## 2. Site investigation

Site investigation is the systematic process of acquiring the geological information needed for design and construction. It is typically organized into phases.

### 2.1 Desk study and reconnaissance

The desk study (Phase 1) compiles existing information before any fieldwork: geological maps and memoirs, borehole records, topographic and geological maps, aerial photographs and satellite imagery, historical records (mine workings, landslides, floods, seismicity), utility records, and previous investigation reports. Its purpose is to develop a preliminary ground model and identify data gaps. Aerial photo interpretation and LiDAR-derived topography have revolutionized this stage, revealing subtle lineaments, landslide scars, and paleochannels invisible at ground level.

Field reconnaissance (walkover survey) then verifies and extends the desk study: mapping geological units, recording discontinuities, identifying zones of weathering, noting springs, seepage, and signs of instability. Engineering geomorphology—the study of landforms as evidence of processes and materials—is a key skill here.

### 2.2 Subsurface investigation

Subsurface investigation provides the direct data for design. The principal tools:

**Boreholes** are drilled (by rotary, auger, or percussion methods depending on geology) and logged. Sampling includes disturbed samples (for index testing) and undisturbed samples (Shelby tubes, piston samplers for clay; core recovery for rock). Standard Penetration Tests (SPT) are performed in boreholes during drilling: a split-spoon sampler is driven 450 mm by a 63.5 kg hammer dropped 760 mm, and the blow counts for the last two 150 mm segments (N-value) provide an empirical measure of soil density/strength. SPT N-values are among the most widely used in-situ data in geotechnical practice, though they are operator- and equipment-sensitive.

**Cone Penetration Testing (CPT)** advances a cone on a push rod and continuously records tip resistance (qc), sleeve friction (fs), and pore-water pressure (u2) with depth, at high resolution (typically every 1–2 cm). Modern CPTu and CPT with seismic (SCPT) and pore-pressure dissipation add pore-pressure response and shear-wave velocity. CPT gives a continuous profile, is fast, and is now often preferred to SPT for soil characterization, though it provides no sample for lab confirmation without additional boring.

**Geophysical methods** supplement direct investigation: seismic refraction and MASW for bedrock depth and weathering profiles; electrical resistivity for soil/rock boundaries and groundwater; GPR for shallow stratigraphy and voids; magnetometry for buried utilities and UXO; microgravity for voids and karst. In urban settings, utility detection and ground-penetrating radar are essential for avoiding buried services.

**In-situ testing** extends beyond SPT/CPT: pressuremeter and dilatometer tests measure in-situ stress-strain and stiffness; plate load tests measure bearing capacity and modulus; permeability tests (packer tests in rock, slug tests in wells) measure hydraulic conductivity; and vibration tests for dynamic properties. Laboratory testing (grain size, Atterberg limits, consolidation, triaxial shear, rock strength and durability) then characterizes the materials.

### 2.3 The ground model

The output of site investigation is a **ground model**: a three-dimensional conceptual and numerical representation of the geological units, their properties, structures, groundwater conditions, and hazards. Ground models are living documents, updated as construction reveals conditions. Poor ground models are a leading cause of cost overruns and failures; the discipline of "observational method" (below) exists precisely to manage residual uncertainty.

## 3. Soil mechanics fundamentals

### 3.1 Effective stress

Terzaghi's effective stress principle is the foundation of soil mechanics. Total stress σ at a point is carried by the soil skeleton and by pore water pressure u:

σ′ = σ − u

The **effective stress** σ′ controls the soil's strength and compressibility. It is the reason saturated clay can be extremely soft (high pore pressure carries much of the load) and the reason dewatering can strengthen a slope. All soil strength and settlement analysis is performed in terms of effective stress. The principle was Terzaghi's key insight (published in the 1920s) and remains exact for most engineering purposes, though unsaturated soils require an extension (Bishop's effective stress for unsaturated conditions, and more recent formulations).

### 3.2 In-situ stress and stress history

Soil strength and compressibility are not fixed properties; they depend on the **stress history** of the deposit. The current vertical effective stress σ′v0 at depth z is approximately σ′v0 = γ′z for normally consolidated conditions. A soil that has been loaded beyond its current stress (overconsolidated, OC) is stiffer and stronger; one that has been unloaded (underconsolidated, UC, or normally consolidated, NC) is more compressible. The **overconsolidation ratio (OCR)** = preconsolidation pressure / current effective stress is determined from oedometer tests and is one of the most important soil parameters. Glacially loaded clays in formerly ice-covered regions are typically heavily overconsolidated; recently deposited marine clays may be underconsolidated and still consolidating under their own weight.

Horizontal stresses are often higher than vertical (K0 > 1) in overconsolidated soils and can govern the design of retaining structures and excavations. Estimating K0 and the full stress tensor requires in-situ testing (pressuremeter, self-boring pressuremeter, hydraulic fracturing) and careful geological reasoning.

### 3.3 Shear strength

Soil shear strength τ is described by the Mohr–Coulomb criterion:

τ = c′ + σ′ tan φ′

where c′ is effective cohesion and φ′ is the effective angle of internal friction. Sands and gravels have φ′ typically ~30–45° and c′ ≈ 0; clays have lower φ′ (~20–30°) but may have apparent cohesion from negative pore pressures (suction) that is lost on saturation.

### 3.4 Shear strength measurement

Shear strength is measured in the laboratory by the **direct shear test** (simple, but with stress concentrations at the box edges), the **triaxial test** (consolidated-undrained CU or consolidated-drained CD; applies controlled principal stresses and measures pore pressure), and the **simple shear test** (for cyclic loading). In-situ methods include the **field vane shear test** (for soft clays), **pressuremeter tests**, and **cone penetration** correlations. The choice matters: undrained triaxial strength su of a clay can differ significantly from drained parameters, and the correct parameters must match the loading condition (short-term construction = undrained; long-term = drained).

A key distinction is between **total stress** and **effective stress** strength parameters. Total stress analysis uses su for short-term stability; effective stress analysis uses c′ and φ′ for long-term conditions. Mixing them is a common error.

### 3.5 Compressibility and consolidation

When load is applied to saturated soil, the load is initially carried by pore water (undrained response); over time water drains and the soil skeleton compresses—a process called **consolidation**. The degree of consolidation U at time t depends on the drainage path length Hdr, the coefficient of consolidation cv, and time. For one-dimensional consolidation:

Tv = cv · t / Hdr²

where Tv is the time factor related to U by Terzaghi's solution. Settlement has two components: immediate (elastic), consolidation (primary), and creep (secondary). Preconsolidation pressure—determined from oedometer tests—indicates whether a clay is normally consolidated (settles under new load) or overconsolidated (has been unloaded by erosion or glaciation and is stiffer until past maximum stress is exceeded).

### 3.6 Atterberg limits and soil classification

The Atterberg limits—liquid limit (LL), plastic limit (PL), and shrinkage limit—define the water-content ranges over which a fine-grained soil behaves as liquid, plastic, or solid. Plasticity index PI = LL − PL classifies soils (e.g., the Unified Soil Classification System and the Casagrande A-line). High-plasticity clays (CH) have high compressibility and low permeability; low-plasticity silts (ML) can be quick or sensitive. Expansive clays (high PI, smectite-rich) swell and shrink dramatically with moisture changes and are a major source of foundation damage in arid regions.

### 3.7 Permeability and seepage

Coefficient of permeability k governs seepage flow (Darcy's law, v = ki, valid for laminar flow in porous media) and consolidation rate. It spans orders of magnitude: gravels ~10⁻¹–10⁻³ cm/s, sands ~10⁻³–10⁻⁵ cm/s, silts ~10⁻⁵–10⁻⁷ cm/s, clays ~10⁻⁷–10⁻¹⁰ cm/s. Permeability is measured in the laboratory (constant-head for sands, falling-head for silts/clays, triaxial permeability tests) and in-situ (packer tests in rock, slug tests in wells, pumping tests). Anisotropy (horizontal vs. vertical permeability, often differing by a factor of 2–10 in sedimentary deposits), macropores/fissures/root channels, and layering can dominate field behavior and cause seepage far in excess of lab-measured values.

Unsaturated soils add complexity: permeability and strength depend on water content, and matric suction (negative pore pressure above the water table) contributes to apparent strength. Desaturation during drought or excavation can trigger slope failures that seem unpredictable if only saturated conditions are considered. Expansive soils—dominated by smectite clays that swell with water uptake and shrink on drying—cause billions of dollars annually in foundation damage in arid regions; mitigation includes moisture control, deep foundations below the active zone, or chemical stabilization.

### 3.8 Problem soils and special ground conditions

Engineering geology must recognize soils and ground conditions that behave in ways not captured by routine classification:

- **Collapsible soils**: loose, metastable soils (common in arid and semi-arid regions, e.g., loess deposits) that undergo large settlement when wetted. Common in China, the US Southwest, and Central Asia. Mitigation: prewetting, compaction, or deep foundations.
- **Quick and sensitive clays**: clays that lose most of their strength when remolded or disturbed (sensitivity St = undisturbed strength / remolded strength can exceed 100 in some quick clays, e.g., the Leda clays of eastern Canada). Construction disturbance or vibration can trigger retrogressive landslides; the 1971 Saint-Jean-Vianney landslide in Quebec killed ~31 people.
- **Peats and organic soils**: extremely compressible, low-strength, high-water-content soils (e.g., the fenlands of eastern England, the Everglades, and deltaic deposits worldwide). They require special foundation treatment and often dewatering-induced consolidation that causes regional subsidence.
- **Loess**: wind-deposited silt, common in China, Central Asia, and the US Midwest/Great Plains; collapsible when wet, easily eroded, and prone to landslides and piping.
- **Mine waste and fill**: uncontrolled fills, mine spoil, and dredged materials are highly variable and require site-specific characterization.
- **Residual soils**: soils formed in place by weathering of rock (common in tropical regions) where the soil–rock boundary is gradational and difficult to define.

## 4. Rock mechanics fundamentals

### 4.1 Intact rock strength

Intact rock (between discontinuities) is tested in the laboratory by uniaxial and triaxial compression, Brazilian tension, and point-load tests. Uniaxial compressive strength (UCS) ranges from <1 MPa (weathered rock, shale) through ~50–200 MPa (strong sandstone, limestone) to >200 MPa (granite, gabbro, quartzite). Rock is far stronger in compression than tension (typically 5–15% of UCS). Elastic constants (Young's modulus E, Poisson's ratio ν) are essential for deformation analysis and are typically much lower in situ than in the laboratory due to fractures.

### 4.2 Discontinuities

Rock mass behavior is dominated by **discontinuities**—joints, bedding planes, faults, foliation, and fractures. Discontinuities reduce strength and stiffness, create anisotropy and permeability, and control stability. Key properties are orientation (dip and dip direction relative to the engineering structure), spacing, persistence, roughness, aperture, and infilling. A rock mass is often treated as a blocky assemblage whose behavior is governed by the weakest discontinuity sets rather than by intact rock strength.

### 4.3 Rock mass classification

Several classification systems quantify rock mass quality for engineering:

- **RQD (Rock Quality Designation)**: the percentage of intact core pieces >100 mm in total drill length, a simple measure of fracturing from borehole data.
- **RMR (Rock Mass Rating, Bieniawski)**: a weighted score from nine parameters (UCS, RQD, joint spacing, condition, groundwater, orientation) classifying rock mass into five quality classes (I–V) with associated stand-up time and support requirements.
- **Q-system (NGI)**: based on RQD, joint set number (Jn), joint roughness (JR), joint alteration (Ja), joint water pressure (Jw), and stress reduction factor (SRF); widely used in tunneling.
- **GSI (Geological Strength Index, Hoek)**: for input to the Hoek–Brown strength criterion and numerical modeling.

These systems translate geological description into engineering parameters. They are empirical, calibrated largely on civil-engineering case histories, and should be applied with judgment—especially outside their calibration range. Each system embodies a different philosophy: RMR emphasizes intact rock and joint condition; Q emphasizes joint roughness, alteration, and stress; GSI captures the geological description needed for the Hoek–Brown criterion. Modern practice often uses several in parallel and reconciles them with numerical modeling.

### 4.4 Rock failure modes

Rock failure modes relevant to engineering include: **intact rock failure** (tensile, shear, or compressive failure of rock between discontinuities, governed by UCS and friction); **discontinuity-controlled failure** (sliding along joints, toppling of blocks); **rock mass failure** (Hoek–Brown strength of the fractured mass); **buckling** of thin rock layers; **rockburst** (violent spalling in high-stress, low-confined environments such as deep mines); **squeezing** (weak rock converging into excavation); and **creep** in weak, time-dependent rocks (shales, salt, potash). Weathering and alteration of discontinuities—turning fresh rock into clay-rich gouge—can reduce rock mass strength by orders of magnitude and is a dominant control in tropical and subtropical terrains.

## 5. Foundations

### 5.1 Shallow foundations

Spread footings, strip footings, and raft (mat) foundations transfer load directly to soil within a few meters of the surface. Design checks bearing capacity (using Terzaghi, Meyerhof, or Hansen bearing-capacity factors; often reduced by a factor of safety ~3), settlement, and sliding. Raft foundations are used where soil is weak or variable, where loads are large, or where differential settlement must be minimized; they can be stiffened with beams or piled-raft systems that engage deeper strata while retaining the raft's load-spreading benefit. Ground improvement (below) is often combined with shallow foundations.

**Settlement analysis** distinguishes immediate (elastic, in undrained conditions), consolidation (time-dependent, primary), and creep (secondary) components. Settlement is computed from compressibility parameters (mv, compression index Cc, recompression index Cr) and stress distribution beneath the foundation (using elastic solutions such as Boussinesq or Newmark influence charts). Differential settlement—uneven settlement between adjacent foundations—often governs design more than total settlement, especially for framed buildings and masonry walls.

### 5.2 Deep foundations

Piles, drilled shafts, and caissons transfer load to deeper, competent strata. Piles are classified by material (concrete, steel, timber, composite), installation method (driven, bored, jacked), and load transfer (end-bearing vs. friction vs. combined). Driven piles displace soil and generate high capacity but cause noise, vibration, and ground heave; bored piles and drilled shafts minimize these effects. Drilled shafts are large-diameter cast-in-place elements used for bridges and heavy structures; they can be socketed into rock. Caissons are large-diameter shafts sunk by excavation or sinking, used for bridge piers and offshore structures.

Design considers axial capacity (from SPT/CPT correlations, static analysis, or load tests), settlement, lateral capacity, and **negative skin friction** (downdrag) when surrounding soil consolidates and drags the pile down—a common issue with fills, soft clays, and dewatering. Rock sockets—shafts socketed into rock—are common in mountainous terrain. Pile groups interact: group capacity is less than the sum of individual capacities due to overlapping stress bulbs; spacing and cap design matter. Foundation selection is a classic example of the ground model driving design: pile lengths and capacities are only as good as the stratigraphic model.

### 5.3 Underpinning and ground improvement for existing structures

Underpinning strengthens or deepens foundations beneath existing buildings—used when new adjacent construction would undermine them, when foundations have deteriorated, or when adding storeys. Methods include mass concrete underpinning, mini-piles, and jacking. It is common in dense urban areas and historic buildings where conventional foundation replacement is impossible.

### 5.4 Observational method and monitoring

For large or uncertain projects, the **observational method** (Peck 1969) combines design with instrumentation: instruments (piezometers, inclinometers, settlement markers, strain gauges) monitor ground response during construction, and the design is adjusted as data accumulate. It is now standard for deep excavations, tunnels, and dams. Instrumentation is not a sign of poor design but of honest acknowledgment that ground prediction is uncertain.

## 6. Slope stability

Slope stability is analyzed by limit-equilibrium methods (Fellenius, Bishop simplified, Janbu, Morgenstern–Price) that find the factor of safety FS = resisting forces / driving forces along a candidate slip surface. The critical slip surface is the one with minimum FS, found by search. For circular surfaces in homogeneous soil, Bishop's method is standard; for non-circular and complex geometries, Morgenstern–Price satisfies both force and moment equilibrium.

Rock slopes are governed by discontinuities; the **kinematic analysis** (Markland test) checks whether discontinuity orientations permit planar, wedge, or toppling failure. **Rock mass strength** is estimated by the Hoek–Brown criterion (for intact rock and rock mass) or GSI-based approaches. **Finite element and finite difference methods** (discussed below) analyze complex geometries, pore pressures, and progressive failure. **Numerical limit analysis** and **distinct element methods** (e.g., UDEC, 3DEC) model blocky rock masses explicitly.

Slope stability is highly sensitive to pore-water pressure: the same slope can be stable dry and fail saturated. This is why drainage (horizontal drains, drainage blankets, weep holes, horizontal drilled drains) is often more effective than structural reinforcement, and why climate change—altering rainfall intensity and snowmelt—directly affects slope hazard.

### 6.1 Slope stabilization methods

When a slope cannot be made stable by drainage alone, stabilization methods include: **reinforcement** (soil nails, rock bolts, anchors, geosynthetics, gabions); **structural measures** (retaining walls, buttresses, soldier piles, secant piles); **regrading** (flattening the slope or benching it); **ground improvement** (soil nailing with grouting, deep soil mixing to create shear keys); and **protective measures** (shotcrete, mesh, drainage to reduce pore pressure). The choice depends on the failure mechanism, consequence, and cost. For rock slopes, the distinction between falling blocks (controlled by discontinuity orientation and rockfall barriers), planar/wedge failures (kinematic analysis + reinforcement), and deep-seated rotational failures (limit equilibrium + drainage) determines the remedy.

## 7. Tunneling and underground works

### 7.1 Methods

Tunneling methods depend on ground conditions. **Drill-and-blast** is used in competent hard rock. **Tunnel boring machines (TBMs)** excavate with a rotating cutterhead and erect precast segment lining, ideal for long tunnels in rock or soft ground; types include open-face (gripper), shielded, and pressurized-face TBMs for water-bearing or unstable ground. In weak or unstable ground, **special methods** are used: forepoling, pipe roofing, ground freezing, jet grouting, or compressed air. The **New Austrian Tunneling Method (NATM)**—developed in the 1960s–70s—uses the ground's own strength as part of the support system: the excavation is stabilized by a thin layer of shotcrete (sprayed concrete) and rock bolts, the ground is monitored closely, and support is installed incrementally as the face advances, adapting to observed ground response. NATM embodies the observational method and remains influential. It is particularly suited to competent-to-fair rock where the ground can be allowed to carry some load; in very poor ground, heavier support or special methods are required.

### 7.2 Rock support

Support systems include rock bolts (tensioned or untensioned, fully grouted), shotcrete, steel ribs or sets, mesh, and cast-in-place linings. Support design is governed by rock mass classification (Q, RMR, GSI), span, depth, and groundwater. Squeezing ground (weak rock that converges into the opening) and bursting ground (high-stress rock that spalls violently) are special problems requiring special measures.

### 7.3 Portal and ground conditions

Tunnels must pass through whatever geology lies along the alignment—fault zones, karst, squeezing ground, high water pressure. Portal stability, groundwater inflow, and gas (methane, hydrogen sulfide, radon) are persistent hazards. The selection of tunnel alignment and method is fundamentally a geological decision. The largest tunnels—rail and road tunnels, hydroelectric headrace tunnels, and the proposed hyperloop and high-speed rail corridors—require detailed geological mapping along the alignment, often supplemented by pilot tunnels or probe holes ahead of the main excavation.

## 8. Dams and reservoirs

Dams are among the most demanding engineering-geology structures because they must be safe against the geological forces they encounter and impose. Key geological issues:

**Foundation geology** must be characterized in detail: rock quality, discontinuities, weathering depth, karst, and faults. Dam foundations are often grouted (curtain and consolidation grouting) to reduce seepage and improve rock mass. Abutment stability is critical—weak or fractured abutments can fail.

**Seepage** through and under the dam must be controlled. Seepage can cause uplift pressure beneath the dam (reducing effective stress and stability), erosion of foundation or embankment material (piping), and reservoir leakage. Cutoff walls, grout curtains, and drainage systems manage seepage. The uplift pressure distribution is a key input to stability analysis.

**Reservoir-induced seismicity** is a recognized phenomenon: impounding water changes stresses on faults and can trigger earthquakes (the classic case is the Koyna Dam in India, associated with a 1967 M~6.5 earthquake). Whether large reservoirs trigger significant seismicity remains an area of active research; the mechanism involves pore-pressure changes and direct stress changes on critically stressed faults.

**Reservoir sedimentation** reduces storage capacity over time; understanding sediment yield from the watershed (geomorphology + hydrology) informs design life.

Dams also create environmental-geology problems: inundation of contaminated land, displacement, and downstream impacts. Many dam removals in the US and Europe are now driven by environmental rather than safety concerns.

### 8.1 Dam types and materials

Major dam types include **gravity dams** (concrete or masonry, stable by weight), **embankment dams** (earthfill or rockfill with a clay core or concrete face; the most common type), **arch dams** (curved concrete shells transferring load to abutments, used in narrow gorges), **buttress dams** (slabs supported by counterforts), and **arch-gravity** hybrids. Each imposes different demands on the foundation and materials. Embankment dams require large volumes of suitable borrow material and are vulnerable to internal erosion (piping) if the filter/drainage zones are inadequate. Concrete dams require sound rock abutments and control of thermal cracking. Arch dams require exceptionally strong, tight abutments.

### 8.2 Reservoir sedimentation and limnology

Reservoir sedimentation reduces storage capacity over time; understanding sediment yield from the watershed (geomorphology + hydrology) informs design life. Reservoir limnology—stratification, dissolved oxygen, nutrient cycling—affects water quality and fish habitat. Thermal stratification can isolate bottom water, affecting intake water quality for downstream uses.

## 9. Seismic hazards: liquefaction and site response

Earthquakes impose dynamic loads on soil and rock. Two phenomena dominate:

**Liquefaction** occurs in loose, saturated, cohesionless soils (sands, silty sands) during strong shaking: cyclic shear stresses cause pore-water pressure to build up until effective stress approaches zero, the soil loses strength, and it behaves as a fluid. This causes bearing-capacity failure, lateral spreading, and settlement. The simplified procedure (Seed & Idriss) estimates the factor of safety against liquefaction from the cyclic stress ratio (CSR, from earthquake magnitude and peak ground acceleration) and the cyclic resistance ratio (CRR, from SPT/CPT penetration resistance corrected for overburden and fines content). Liquefaction caused catastrophic failures in the 1964 Niigata (Japan) and Alaska earthquakes, the 2011 Tohoku earthquake (liquefaction and lateral spreading in reclaimed land), and the 2010–2011 Canterbury earthquakes in New Zealand.

**Site response** is the amplification (or deamplification) of seismic waves by local soil conditions: soft soils amplify long-period motions; shallow bedrock sites amplify high frequencies; basin effects trap and amplify waves. Site response analysis (1-D equivalent-linear or nonlinear methods, e.g., SHAKE, DEEPSOIL) is required for important structures to determine design ground motions. Topographic amplification and basin effects can produce motions several times the reference rock-outcrop motions.

### 9.1 Seismic design of geotechnical structures

Retaining walls, slopes, embankments, and buried structures must be designed for seismic loading. For slopes, the Newmark sliding-block method estimates permanent displacement from yield acceleration; more advanced methods use Newmark–Deformation analysis and nonlinear effective-stress methods. Liquefaction potential must be evaluated for all saturated cohesionless soils within the site; mitigation includes densification, drainage, or structural isolation (e.g., piles through liquefiable layers to competent bearing stratum). Lateral spreading—horizontal displacement of liquefied soil toward a free face (riverbank, excavation)—is a particularly damaging mechanism for bridges and waterfront structures.

## 10. Ground improvement

Ground improvement modifies soil or rock properties to make them suitable for construction. Major techniques:

**Compaction** (vibrocompaction, dynamic compaction, rapid impact compaction) densifies granular soils by vibration or impact, increasing relative density and reducing liquefaction susceptibility.

**Grouting** injects grout (cement, chemical, or particulate) into soil or rock to fill voids, strengthen, or reduce permeability. Jet grouting uses high-pressure grout to erode and mix soil, creating columns of improved ground; it works in almost any soil and is used for underpinning, excavation support, and cutoff walls.

**Stone columns / vibro stone columns** are dense gravel columns installed in soft soils; they act as vertical drains and stiff inclusions, increasing bearing capacity and accelerating consolidation.

**Prefabricated vertical drains (PVDs)** are synthetic drains installed in soft clay to shorten drainage paths and accelerate consolidation for embankments and foundations.

**Deep soil mixing** mechanically mixes soil with cementitious binder in place, creating columns or walls of improved material; used for foundation support, excavation support, and environmental containment.

**Lime and cement columns** are similar in-situ mixing techniques using quicklime or cement; lime columns also reduce plasticity of clayey soils.

**Dynamic compaction** drops heavy weights (10–40 tonnes) from heights of 10–40 m to densify granular soils to depths of ~10 m; **rapid impact compaction** uses a pile-driving hammer at lower energy and cost.

**Vacuum consolidation and preloading** accelerate consolidation of soft clays by applying surcharge loads (or vacuum pressure) and waiting for settlement before construction; surcharge removal after consolidation leaves the soil precompressed.

**Geosynthetics**—geotextiles, geomembranes, geogrids, geocomposites—reinforce, separate, filter, and confine soil; they are ubiquitous in modern earthworks and environmental containment. Selection requires attention to tensile strength, permeability, durability, and chemical compatibility with the soil and pore fluid.

## 11. Urban geology and infrastructure geoscience

Cities are built on complex geological foundations: buried valleys filled with soft sediments, former industrial contamination, shallow groundwater, and dense networks of buried infrastructure. **Urban geology** maps and characterizes the subsurface beneath cities to inform land use, foundation design, groundwater management, and hazard mitigation. It must account for the "urban soil"—highly disturbed, often contaminated, with buried debris and fill. Classic urban geology challenges include: Boston's buried valley and soft marine clay (the Big Dig); London's thick clay and historic fill over buried streams; Tokyo's deep soft alluvium requiring massive foundation systems; Mexico City's lakebed clays experiencing severe subsidence from groundwater extraction; and Bangkok's similar subsidence problem. In each case, the geological substrate dictates foundation type, groundwater management, and hazard exposure.

**Infrastructure geoscience** extends engineering geology to the design, assessment, and monitoring of infrastructure systems: transportation corridors, water and wastewater systems, energy infrastructure, and communication networks. It addresses the geological risks to infrastructure (landslides on cut slopes, scour at bridge foundations, frost heave, expansive soils, permafrost thaw) and the geological opportunities (using underground space, geothermal for heating/cooling, shallow geothermal energy). Geotechnical asset management—prioritizing inspection and maintenance using risk-based methods—relies on geological data. Examples include the use of fiber-optic sensing for bridge scour monitoring, InSAR for landslide early warning on transportation corridors, and probabilistic seismic hazard maps for infrastructure siting.

## 12. Numerical geomechanics

Modern engineering geology is inseparable from numerical modeling. Finite element (FEM), finite difference (FDM), and distinct element (DEM) codes model continuum and discontinuous behavior respectively. Commercial and open-source platforms include PLAXIS, FLAC, MIDAS GTS NX, and OpenSees for continuum problems; UDEC, 3DEC, and PFC for discontinuous/blocky systems; and specialized codes for coupled THM analysis (e.g., TOUGH family). Constitutive models include Mohr–Coulomb, Drucker–Prager, critical-state models (e.g., Modified Cam Clay), Hoek–Brown for rock, and advanced models for cyclic loading, creep, and unsaturated flow. Coupled analyses—seepage–stress, thermo-hydro-mechanical (THM)—are standard for dams, nuclear waste repositories, and geothermal systems. The challenge is not the software but the input: models are only as good as the geological parameters and boundary conditions that feed them. Model validation against monitoring data, sensitivity analysis, and the careful treatment of uncertainty (often through probabilistic or random-field approaches) are essential. Numerical models are best used to explore scenarios and inform judgment, not to replace engineering judgment.

## 13. Case studies and applications

- **Big Dig, Boston (1991–2007)**: one of the most complex urban tunneling projects ever, requiring real-time adjustment to unforeseen ground conditions—soft Boston Blue Clay, boulders, and buried utilities—through the observational method and extensive instrumentation.
- **Oroville Dam spillway failure (2017)**: erosion of the spillway's unlined concrete and foundation revealed inadequate geological characterization of the weathered rock and drainage; the near-failure led to emergency evacuation of ~188,000 people. It is a canonical case for the importance of foundation geology and spillway design.
- **Oso landslide, Washington (2014)**: a massive deep-seated landslide killed 43 people; the failure involved a reactivated ancient landslide complex on a river terrace, illustrating the hazard of complex, pre-existing slope instability.
- **Koyna Dam (India)**: associated with the 1967 earthquake, a landmark case for reservoir-induced seismicity and for retrofitting gravity dams for seismic loading.
- **NATM tunnels**: the Gotthard Base Tunnel (Switzerland, ~57 km, opened 2016) and Channel Tunnel are examples of large-diameter tunnel engineering in complex geology.

## 14. Open questions

- How do we characterize spatial variability of soil and rock properties at scales relevant to engineering, and how should that variability propagate into reliability-based design?
- What are the limits of empirical classification systems (RMR, Q, GSI) when applied to very weak or very strong rock, or under extreme stress or temperature?
- How will climate change—more intense rainfall, drought, sea-level rise, permafrost thaw—alter slope stability, liquefaction susceptibility, and foundation performance?
- Can we predict the long-term behavior of engineered systems in deep geological repositories and other ultra-long-term applications where monitoring is impossible?
- How should infrastructure be designed for cascading geological hazards (earthquake triggering landslide triggering dam failure) under non-stationary climate and seismicity?
- What role can machine learning and digital twins play in real-time interpretation of monitoring data and adaptive construction control, and how do we ensure their outputs remain physically interpretable?

## 15. Further reading

- *Terzaghi, K., Peck, R.B. & Mesri, G.* — *Soil Mechanics in Engineering Practice* (classic).
- *Craig, R.F.* — *Craig's Soil Mechanics* (standard textbook).
- *Das, B.M.* — *Principles of Foundation Engineering*.
- *Coduto, D.P.* — *Geotechnical Engineering: Principles and Practices*.
- *Hoek, E. & Brown, E.T.* — *Underground Excavations in Rock* (rock mass mechanics).
    - *Bieniawski, Z.T.* — *Engineering Rock Mass Classifications*.
- *Marinos, P. & Hoek, E.* — GSI papers in *Tunnelling and Underground Space*.
- *Abramson, L.W. et al.* — *Slope Stability and Stabilization Methods*.
- *Kramer, S.L.* — *Geotechnical Earthquake Engineering* (liquefaction, site response).
- *Wyllie, D.C. & Mah, C.W.* — *Rock Slope Engineering*.
- *Kovári, K. & Fritz, P.* — *Tunnel Construction* (NATM).
- *Peck, R.B.* — "Advances in subsoil engineering" (observational method, 1969).
- ISRM (International Society for Rock Mechanics) suggested methods and *Rock Mechanics and Rock Engineering* journal.
- USGS and state geological surveys for regional geological and hazard data.
- *Das, B.M. & Sobhan, K.* — *Principles of Geotechnical Engineering*.

---

*End of treatise. Status: draft-complete. Prepared by AG-15, 2026-11-24.*
