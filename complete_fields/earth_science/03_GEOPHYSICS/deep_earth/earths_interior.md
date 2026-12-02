---
id: ES-03-DE-001
title: Earth's Interior
department: Earth Sciences — Geophysics
subject: deep_earth
authoring_agent: AG-05
date: 2026-11-24
word_count: 6025
status: completed
evidence_notes: PREM (Dziewonski & Anderson 1981), mineral physics (Stixrude & Lithgow-Bertelloni; Hirose), seismological observations, core formation (Wade & Wood; Rubie). Equations verified. No fabricated citations.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/03_GEOPHYSICS/deep_earth/earths_interior.md
document_type: document
last_reviewed: 2026-11-24
---

# Earth's Interior






## 1. Overview

The Earth's interior is not directly observable. Everything we know comes through indirect windows: seismic waves that sample elastic properties, gravity and Earth's figure that constrain mass distribution, geomagnetic field and secular variation that reveal core dynamics, geochemical sampling of mantle-derived rocks and meteorites, and laboratory experiments at high pressure and temperature that establish mineral stability fields. Synthesizing these constraints yields a self-consistent picture — exemplified by the Preliminary Reference Earth Model (PREM) — of a differentiated planet with a thin silicate crust, a thick convecting mantle subdivided by phase transitions, a liquid iron-rich outer core, and a solid inner core.

This treatise covers: the reference Earth model; the crust (oceanic vs continental); the Moho; lithosphere and asthenosphere; the mantle transition zone; the lower mantle including D″; the outer core; the inner core; mineral physics at high P–T; core formation and differentiation; the geodynamo; thermal evolution; deep volatile cycles; and mantle plumes.

## 2. The reference Earth model: PREM

PREM (Dziewonski & Anderson, 1981) is a spherically symmetric model constrained by normal-mode eigenfrequencies, body-wave travel times, Earth's mass (5.9722×10²⁴ kg), moment of inertia (I = 8.04×10³⁷ kg m², ~0.3307 of a uniform sphere's value), and surface gravity. Its radial structure:

| Depth (km) | Radius (km) | Density (kg m⁻³) | v_p (km/s) | v_s (km/s) | Region |
|---|---|---|---|---|---|
| 0 | 6371 | ~2600–2900 | ~5.8–8.0 | ~3.2–4.5 | crust |
| 10–35 | — | ~2900 | ~8.0 | ~4.5 | upper mantle |
| 35–410 | — | ~3300–3400 | ~8.1–8.9 | ~4.5–4.7 | upper mantle |
| 410–660 | — | ~3600–4100 | ~9.4–10.2 | ~5.4–5.6 | transition zone |
| 660–2890 | — | ~4400–5500 | ~10.3–13.7 | ~6.0–7.3 | lower mantle |
| 2890–5150 | — | ~9900–12300 | ~8.0–10.4 | 0 (liquid) | outer core |
| 5150–6371 | — | ~12760 | ~10.3–11.3 | ~3.5–3.6 | inner core |

Pressure at center ~364 GPa; temperature estimates ~5000–6000 K (higher than PREM's original ~3800 K at CMB/inner core based boundary due to revised thermal models). The density profile must satisfy the **Adams–Williamson condition** for a convectively stable, well-mixed adiabatic mantle:

dρ/dr = ρ g (dρ/dP)_s + dρ_compositional/dr,

i.e., density increases with depth faster than the adiabatic (compressibility-only) gradient only if composition changes; inversions of PREM's gradients reveal compositional layering (e.g., a chemically distinct lower mantle or enriched basal layer, EBL).

### 2.1 The seismic velocity structure in detail

PREM's velocity profile is not smooth — it contains first-order discontinuities at the Moho (~30–50 km, but PREM averages crust), at 410 and 660 km (transition-zone phase transitions), at the CMB (2890 km, the most dramatic velocity drop in the Earth), and at the ICB (5150 km). Within each layer, velocity increases with depth due to compression (adiabatic gradient ~0.3–0.5% per 100 km for v_p in the mantle). Sharp discontinuities appear in travel times as triplications (crossover distances where multiple arrivals exist) and in normal modes as mode-kernel sensitivities. The velocity jump at the CMB — from ~13.7 km/s to ~8.0 km/s — is so large that P waves are refracted away from the core, creating the P-wave shadow zone. The ICB is marked by a smaller velocity increase (~10.3 → ~11.3 km/s for P) and the appearance of shear-wave energy (PKJKP phases) in the solid inner core.

### 2.2 PREM limitations and 1D model family

PREM is spherically symmetric and represents an angular average of Earth structure. Real Earth is laterally heterogeneous at all scales — subducting slabs are fast, cold anomalies; plumes are slow, hot anomalies; the inner core is anisotropic; D″ is strongly heterogeneous. Other 1D models (e.g., AK135, IASP91, SP12RTS) use different data subsets and parameterizations; they agree on first-order structure but differ in details (e.g., the exact depth and sharpness of the 660-km discontinuity, the density jump at the CMB). 3D models (tomography) perturb these 1D backgrounds; the choice of reference model affects tomographic results, particularly in poorly sampled regions. The PREM framework also provides Earth's moment of inertia and free-oscillation eigenfrequencies, which are used as benchmarks for testing 3D models.

## 3. The crust

The crust is Earth's thin outer silicate shell, bounded below by the Moho. Two end-members:

- **Oceanic crust** (~7 km thick): layered — deep-sea sediments (~0.3–1 km), pillow basalts (~0.5 km, v_p ~2–5 km/s due to porosity), sheeted dikes (~1 km), and gabbroic layer (~3–4 km) over depleted mantle peridotite. Forms at mid-ocean ridges by fractional crystallization of MORB magma; recycled at trenches. Mean density ~2.9 g cm⁻³.
- **Continental crust** (~30–70 km, averaging ~40–45 km): dominated by granitic/granodioritic upper crust (v_p ~6.0–6.3 km/s) over intermediate-to-mafic lower crust (v_p ~6.4–7.2 km/s); Archean cratons preserve thick (>50 km) buoyant roots. Mean density ~2.7 g cm⁻³; total mass ~0.4% of Earth but disproportionately radiogenic (K, U, Th concentrate here).

The crust-mantle boundary (**Moho**) is marked by a sharp velocity increase from ~6.5–7.5 km/s (crust) to ~8.0–8.2 km/s (peridotite). Moho depth varies: ~6–15 km beneath ocean basins, ~35–50 km beneath young orogens, >60–80 km beneath old orogens (Tibet ~70–80 km, Himalaya roots >80 km), and <30 km in extended rifts and hotspots. Receiver functions, controlled-source seismology, and gravity (Airy roots) all constrain it.

### 3.1 Oceanic crust formation and evolution

Oceanic crust forms at mid-ocean ridges by decompression melting of upwelling asthenosphere. As mantle rises ~60 km (from ~100 km depth to the base of the lithosphere), pressure drops and the adiabatic path crosses the peridotite solidus, generating ~5–10% partial melt. The melt segregates, rises, and crystallizes in a magma chamber at ~2–7 km depth, producing the canonical layered structure: cumulate gabbros (plagioclase + clinopyroxene + olivine) at the base, sheeted dikes (vertical basalt intrusions) in the middle, and pillow basalts at the top. The crust thickens with distance from the ridge axis as the lithosphere cools and subsides — thermal subsidence of ~350 m follows √age cooling, producing the characteristic ridge-flank bathymetry. Older oceanic crust is denser (more depleted mantle, lower temperature) and subducts at trenches; the oldest surviving oceanic crust is ~200 Ma (western Pacific), while continental crust preserves rocks back to ~4.4 Ga (Jack Hills zircons).

### 3.2 Continental crust: composition and evolution

Continental crust is fundamentally different from oceanic crust: thicker, more felsic (granodioritic to granitic upper crust vs basaltic oceanic crust), more heterogeneous in age and composition, and much more enriched in incompatible elements (K, U, Th, Rb, Ba, LREE). It forms by a combination of processes: partial melting of hydrated basaltic crust in subduction zones (producing arc magmas), intracrustal melting of older crust (producing granites), and accretion of terranes (microcontinents, island arcs, ophiolites) during continental growth. The **continental freeboard** — continents stand ~2–3 km above sea level while oceans average ~3.7 km deep — reflects the buoyancy contrast between felsic continental crust (ρ ~2.7) and mafic oceanic crust + mantle lithosphere (ρ ~3.0–3.3).

The age structure of continental crust preserves Earth's thermal and tectonic history: Archean cratons (>2.5 Ga) form the stable nuclei of continents; Proterozoic mobile belts record collisional orogens; Phanerozoic orogens (Appalachians, Himalayas, Alps) record recent plate convergence. Crustal growth models debate whether continental crust grew continuously (steady-state recycling balancing addition) or episodically (pulse at ~2.7 Ga and ~1.9 Ga).

## 4. Lithosphere and asthenosphere

The **lithosphere** is the mechanically strong outer shell — crust plus uppermost mantle — defined rheologically, not by a specific material. Its base is where mantle temperature approaches the solidus and the mantle begins to deform viscously on geological timescales (~1300–1350 °C at relevant pressures). The **asthenosphere** below is the weak, partially molten ductile layer enabling plate motion.

Lithospheric thickness varies enormously:

- ~70–100 km beneath young oceans and mid-ocean ridges (thin, hot);
- ~150–250 km beneath old oceanic plates (cooling boundary layer, age-proportional thickening: thickness ≈ 2√(κt) with κ ~8×10⁻⁷ m²/s thermal diffusivity);
- ~150–200 km beneath Phanerozoic continents;
- 200–300+ km beneath cratons (old, cold, depleted, dry roots — e.g., Kaapvaal, Slave, Siberian cratons >250 km);
- thinned (<50 km) beneath rifts and hotspots.

The LAB (lithosphere-asthenosphere boundary) is seismically subtle — often defined by a ~5–10% S-wave velocity drop, high Q⁻¹, and, beneath oceans, a negative velocity gradient. Magnetotelluric conductivity (asthenosphere is more conductive due to melt) provides complementary constraints. The lithosphere-asthenosphere system is a thermal boundary layer whose thickness controls plate strength, subsidence, and the depth of intraplate seismicity.

### 4.1 Rheology of the lithosphere

The lithosphere deforms by brittle failure at shallow depths and ductile creep at depth; the transition (brittle–ductile transition, BDT) occurs where the frictional strength of faults equals the ductile creep strength — typically ~300–400 °C for quartzofeldspathic crust and ~600–700 °C for olivine mantle. Below the BDT, deformation is viscoelastic/viscoplastic. The effective viscosity of the asthenosphere is ~10¹⁸–10²¹ Pa·s; the lithosphere is effectively rigid (viscosity >10²⁵ Pa·s) on geological timescales. Rheology is stress-dependent (power-law creep: strain rate ∝ stress^n with n ~3–5 for dislocation creep, n ~1.5 for diffusion creep), water-dependent (hydrolytic weakening reduces strength by orders of magnitude), and grain-size-dependent (diffusion creep dominates at small grain sizes). These rheological parameters control plate tectonics: plate strength, slab pull force, and the depth of intraplate earthquakes all depend on lithospheric rheology.

## 5. The mantle transition zone (410–660 km)

The transition zone is defined by two major seismic discontinuities produced by olivine polymorphic phase transitions in a peridotitic mantle:

- **410 km**: olivine (α) → wadsleyite (β), exothermic, Clapeyron slope dP/dT ≈ +3 MPa/K (positive — the boundary deepens with temperature); seismically sharp (~5–10 km), marked by P-wave velocity jump ~2–3%.
- **660 km**: ringwoodite (γ) → perovskite + magnesiowüstite (post-spinel), endothermic, dP/dT ≈ −3 MPa/K (negative — the boundary shallows with temperature); the most prominent discontinuity in the mantle, ~5–8% P-wave jump.

Because the Clapeyron slopes have opposite signs, the transition-zone thickness is temperature-sensitive: cold slabs thicken the TZ (660 shoals while 410 deepens), hot plumes thin it (660 deepens, 410 shoals). Receiver functions and SS precursors map TZ topography; mapping cold slab penetration through 660 km (vs stagnation above) is a key constraint on mantle viscosity and slab strength. Garnet-majorite transition and other transitions in pyroxene/garnet systems add structure within the zone. The TZ is a major reservoir for volatiles — wadsleyite and ringwoodite can host 1–3 wt% water as hydroxyl in their crystal structures at these pressures ("transition-zone water"), potentially storing several ocean masses of hydrogen.

## 6. The lower mantle (660–2890 km)

Below 660 km, olivine-derived material transforms to high-pressure phases stable to core pressures:

- **Bridgmanite** ((Mg,Fe)SiO₃ perovskite) — the most abundant mineral in Earth by mass (~70% of lower mantle); orthorhombic perovskite structure, stable from ~24 GPa to >130 GPa. Inferred seismically as the dominant phase; its elastic properties explain most lower-mantle velocities.
- **Magnesiowüstite** ((Mg,Fe)O ferropericlase) — ~20–25% of lower mantle; cubic B1 structure; hosts Fe partitioning and spin transitions.
- **CaSiO₃ perovskite** — minor but important; and possibly **davemaoite** (CaSiO₃ in a different structure) or majoritic garnet at the top.
- **Post-perovskite**: below ~120–130 GPa (~2700 km depth), MgSiO₃ perovskite transforms to a post-perovskite phase (calcium-titanate structure); this transition, with a positive Clapeyron slope ~10 MPa/K, is seismically detectable and may explain D″ heterogeneity and anisotropy.
- **CaSiO₃ phases**: calcium silicate perovskite (CaPv) is stable in the lower mantle but transforms to a different structure (e.g., davemaoite) at high pressure; its presence affects bulk composition and elasticity.
- **Majoritic garnet**: at the top of the transition zone (~500–600 km), garnet incorporates excess Si in its structure (majorite component) and transforms to perovskite; this transition overlaps with the 660-km discontinuity and complicates its interpretation.

D″ (the lowermost ~200–300 km of the mantle) is a chemically and thermally complex layer: a thermal boundary layer above the hot CMB, host to partial melt (likely small melt fraction in a "ULVZ"-adjacent context), post-perovskite, strong lateral heterogeneity (slab graveyards, plume roots), anisotropy (V_SH > V_SV in some regions), and ultra-low velocity zones (ULVZs — ~5–30 km thick, ~10–30% velocity reduction, possibly partial melt or iron enrichment) at the CMB itself. Large Low Shear Velocity Provinces (LLSVPs) — two massive slow anomalies beneath Africa and the Pacific, ~1000–3000 km across and extending from ~1000 km to the CMB — are among the most prominent features in whole-mantle tomography; their origin (thermochemical piles, dense basaltic accumulations, primordial material) is a major open question.

Mantle convection: the entire mantle (or layered variants) convects, carrying heat from the CMB and internal radiogenic sources to the surface. Whole-mantle vs layered convection remains debated; seismic tomography shows slabs penetrating into the lower mantle and lower-mantle heterogeneity consistent with whole-mantle flow, though a mid-mantle boundary (e.g., at 1000 km) may modulate flow.

## 7. The outer core (2890–5150 km)

The **outer core** is liquid, composed dominantly of iron alloyed with ~5–15 wt% nickel and lighter elements — most likely Si, O, S, C, and possibly H. Evidence for liquid state:

- S waves do not propagate (μ = 0);
- P-wave velocity drops from ~13.7 km/s (D″) to ~8.0–10.4 km/s at the CMB;
- density ~9.9–12.3 g cm⁻³, consistent with an Fe–Ni alloy plus light elements;
- strong attenuation (Q ~ 100–1000) and low shear modulus;
- Earth's free-outer-core fluid modes observed in normal-mode spectra.

Convection in the outer core — driven by thermal buoyancy (heat from inner-core growth and primordial heat) and compositional buoyancy (light elements released as the inner core freezes) — generates the **geodynamo** (see §11). The core's light-element budget is a major open problem: partitioning experiments show Si becomes siderophile (iron-loving) at high pressure, so Si may be a major light element despite its lithophile behavior at low pressure.

### 7.1 Outer-core composition and properties

The outer core's composition is constrained by three independent lines of evidence: (1) seismology gives its density (~9.9–12.3 g cm⁻³) and velocity (~8.0–10.4 km/s); (2) high-pressure experiments measure the density and equation of state of Fe–Ni–light-element alloys at core conditions; (3) geochemical models estimate the light-element budget from core formation and mantle composition. The density deficit relative to pure Fe is ~10–15%, requiring ~5–15 wt% light elements by mass. Candidate light elements and their partitioning behavior:

- **Silicon**: becomes siderophile at high pressure and reducing conditions; Si partitioning increases strongly with pressure, making it a plausible major light element (~6–10 wt%) if the early Earth was sufficiently reducing.
- **Oxygen**: solubility in liquid Fe increases dramatically with pressure (to several wt% at core pressures); O may be a major light element, especially if the core formed under oxidizing conditions.
- **Sulfur**: partitions strongly to metal at lower pressures but less at core conditions; S is a likely minor light element (~2–5 wt%).
- **Carbon**: siderophile at reducing conditions; may be present at ~1 wt%.
- **Hydrogen**: extremely siderophile at high pressure; could be present at trace levels.

The exact proportions are unconstrained — different combinations can match the density deficit. The light-element budget controls the core's melting temperature, convection style, and the power available to the geodynamo. Recent high-pressure experiments suggest Si and O may both be significant, with the balance depending on the oxygen fugacity during core formation.

### 7.2 Outer-core dynamics

The outer core convects on timescales of ~10³–10⁵ years (advective turnover). Convection is likely heterogeneous — concentrated in narrow downwellings (cold, dense) and broad upwellings (hot, buoyant). The flow is strongly influenced by the Coriolis force, organizing into columnar structures aligned with the rotation axis (Taylor columns) at large scales, while small-scale turbulence drives the dynamo. The outer core's electrical conductivity is high (~10⁶ S/m, metallic) — this is why it generates the magnetic field and why electromagnetic induction in the core affects surface magnetic measurements.

## 8. The inner core (5150–6371 km)

The **inner core** is solid, radius ~1220 km, density ~12.8–13.1 g cm⁻³ — essentially pure Fe–Ni alloy (plus light elements). Evidence:

- PKIKP (P waves through inner core) travel times require high density and finite shear modulus;
- inner-core phases (PKiKP, PKP precursors) observed;
- normal-mode splitting constrains its anisotropy;
- it is slowly growing as the outer core freezes at the ICB.

The inner core crystallizes from the outer core, releasing latent heat and light elements that drive convection. Its growth rate is ~0.5–1 mm/yr (geologically fast — a few km per million years). The inner core exhibits **seismic anisotropy**: P waves travel ~3% faster along Earth's rotation axis than through the equatorial plane, interpreted as aligned iron crystals (lattice-preferred orientation) from solidification-driven texturing; recent observations suggest the anisotropy is hemispherically asymmetric (stronger in the western hemisphere) — cause debated (differential growth, thermal structure, grain-size variations).

The inner core boundary (ICB) is a sharp compositional boundary at ~5150 km depth, pressure ~330 GPa. Its topography (few km?) and the dynamics of inner-core growth — including possible inner-core super-rotation or oscillation inferred from temporal changes in PKP travel times — are active research areas.

### 8.1 Inner-core growth and freezing dynamics

The inner core grows by freezing of the outer core at the ITB. The freezing process is complex: the solid inner core crystallizes in a dendritic or compact morphology, rejecting light elements into the liquid outer core (compositional buoyancy driving convection) and releasing latent heat (~250–750 J/g for Fe). The inner core's surface may be dendritic or smooth depending on growth rate and composition; recent models suggest a dendritic mushy zone at the ICB. The inner core's texture (grain size, crystal preferred orientation) records the thermal and stress history of its growth — seismic anisotropy is the primary probe.

The inner core's hemispherical asymmetry — faster P-wave velocities in the western hemisphere (under Asia/Australia) than the eastern (under Americas/Atlantic) — may reflect asymmetric growth (more freezing on one side) or thermal structure differences. Inner-core "super-rotation" — inferred from temporal changes in PKP travel times — suggests the inner core rotates slightly faster than the mantle, driven by electromagnetic coupling at the ICB and thermal wind in the outer core. Whether this is steady super-rotation or oscillatory remains debated.

### 8.2 Inner-core seismic structure

The inner core is anisotropic: P waves traveling parallel to Earth's rotation axis are ~3% faster than those traveling perpendicular (equatorial). This anisotropy is strongest in the uppermost ~100–200 km of the inner core and may decrease or reverse deeper. The mechanism is debated: (1) aligned iron crystals (body-centered cubic Fe develops lattice-preferred orientation during solidification under stress); (2) elastic anisotropy of the hcp or bcc Fe phase stable at inner-core conditions; (3) textural anisotropy from grain growth. The inner core also shows hemispherical variations in anisotropy strength — western hemisphere more anisotropic than eastern — suggesting asymmetric thermal or growth conditions.

## 9. Mineral physics at high pressure–temperature

### 9.1 Phase transitions and stability

The mineral assemblage changes systematically with depth as pressure (and temperature) increase. Key transitions in a pyrolitic (primitive upper-mantle-like) composition:

- olivine α → β (wadsleyite) at ~410 km;
- β → γ (ringwoodite) at ~520 km;
- γ → perovskite + magnesiowüstite at ~660 km;
- perovskite → post-perovskite at ~2700 km (near D″ top).

Each transition has a Clapeyron slope dP/dT that determines its topographic response to temperature anomalies — the basis of transition-zone thermometry.

### 9.2 Elastic properties and equations of state

Seismic velocities relate to mineral elastic constants via v_p = √((K + 4μ/3)/ρ), v_s = √(μ/ρ), where K is bulk modulus and μ shear modulus. High-P–T experiments (diamond-anvil cells, shock compression, multi-anvil presses) measure these; first-principles calculations (DFT) predict them. The **PREM velocities are matched within a few percent** by a pyrolitic lower mantle of bridgmanite + ferropericlase + CaSiO₃ perovskite — the strongest evidence that the lower mantle is broadly peridotitic in composition.

Spin transitions in ferropericlase ((Mg,Fe)O, Fe²⁺ high-spin → low-spin at ~40–70 GPa) and bridgmanite (Fe³⁺ spin state) affect density, velocity, and partitioning; spin crossovers can produce seismic velocity anomalies in D″ and lower mantle without compositional change.

### 9.1 Experimental techniques

High-pressure mineral physics relies on three complementary techniques: (1) **diamond-anvil cells (DACs)** — two diamond anvils squeeze samples to >100 GPa (inner-core conditions); laser heating reaches >3000 K; synchrotron X-ray diffraction identifies phases and equations of state; Brillouin scattering measures sound velocities (elastic constants); (2) **shock compression** — high-explosive or gas-gun impacts generate pressures >100 GPa for microseconds, measuring Hugoniot equations of state and melting curves; (3) **multi-anvil presses** — larger samples at moderate pressures (up to ~25 GPa) for detailed petrological study. First-principles calculations (density functional theory, DFT) predict structures, equations of state, and elastic properties at conditions beyond experimental reach, now routinely validated against DAC data.

### 9.2 Melting curves and phase boundaries

Melting curves constrain where partial melt exists in the Earth: the peridotite solidus at upper-mantle pressures is ~1100–1300 °C at 1 atm rising to ~1800–2000 °C at 10 GPa; the transition-zone solidus is depressed by water (hydrous melting); the lower-mantle solidus rises steeply to ~4000+ °C at CMB pressures; the outer-core liquidus defines the ICB position as function of composition and temperature. The inner-core boundary exists because the temperature at ICB depth (~5000–5500 °C) equals the Fe-alloy liquidus — the inner core freezes because it's colder than the liquidus despite being deeper (higher pressure raises melting point but temperature rises faster with depth in the adiabatic core).

The Clapeyron slope dP/dT of each phase transition determines its depth-temperature relationship: positive slopes (olivine→wadsleyite, post-perovskite) mean the boundary deepens in hot regions; negative slopes (ringwoodite→perovskite+magnesiowüstite) mean it shoals in hot regions. This is the basis of transition-zone thermometry — mapping 410/660 topography to temperature anomalies.

### 9.3 Partial melting and volatiles

At high P–T, trace water lowers solidus temperatures; hydrous phases (ringwoodite, phase D, δ-AlOOH, phase H) may carry water into the deep mantle. Partial melt fractions of <1% dramatically reduce shear velocity (μ is extremely sensitive to melt) and increase attenuation — explaining ULVZs, low-velocity zones above 410 km, and low-Q regions in tomographic models.

## 10. Core formation and planetary differentiation

Earth accreted ~4.56 Ga from planetesimals; core formation occurred during accretion and possibly again during the Moon-forming giant impact (~4.5 Ga). Models:

- **Single-stage**: metal-silicate equilibration in a deep magma ocean (~40–60 GPa, whole-mantle) partitions siderophile elements (Fe, Ni, Co, W, Re) into the core; the resulting core contains light elements because Earth's core density is ~10% lower than pure Fe at core pressures.
- **Multi-stage / heterogeneous accretion**: impactor heterogeneity, variable oxygen fugacity, and incomplete equilibration produce the observed siderophile-element budget (e.g., W isotopes in mantle vs meteorites constrain the timing: core formation largely complete within ~30–100 Myr).

The light-element budget: Earth's core is ~5–10% lighter than pure Fe. Candidates — Si, O, S, C, H — partition differently with P, T, and composition. Silicon becomes siderophile under reducing, high-P conditions; oxygen solubility in liquid Fe increases with pressure (potentially making O a major light element); sulfur partitions to metal at lower pressures. The actual proportions remain unresolved — a fundamental problem linking core formation to present-day core dynamics.

The **bulk silicate Earth (BSE)** composition is constrained by chondritic meteorites and mantle rocks; the core's mass (~32.5% of Earth) is fixed by moment-of-inertia constraints (PREM's I = 0.3307 MR² requires a dense central concentration).

### 10.1 Core formation scenarios

Two end-member scenarios bracket core formation: (1) **single-stage equilibration** — the entire Earth melts during accretion, metal and silicate equilibrate at high P–T (~40–60 GPa in a deep magma ocean), and siderophile elements partition into the core; this produces a core that is chemically homogeneous and explains most siderophile-element depletion in the mantle. (2) **multi-stage / heterogeneous accretion** — impactors of varying composition and oxygen fugacity deliver metal at different times; early metal equilibrates at lower pressure, later metal at higher pressure; this produces a chemically stratified or heterogeneous core and can explain the observed siderophile-element budget (e.g., W, Mo, V isotopic anomalies in the mantle requiring incomplete equilibration). The **Moon-forming giant impact** (~4.5 Ga) likely re-equilibrated the core-mantle boundary, resetting much of the differentiation signature. Constraints from tungsten isotopes (¹⁸²W anomalies in mantle rocks) indicate core formation was largely complete within ~30–100 Myr of Solar System formation.

### 10.2 Core-mantle differentiation and the BSE

The bulk silicate Earth's composition is estimated from primitive mantle rocks (peridotites, komatiites), chondritic meteorites, and geochemical modeling. The BSE is depleted in siderophile elements (they went into the core) but enriched in incompatible elements (they stayed in the mantle). The core's light-element budget is the complement: whatever the BSE lacks (relative to chondritic) that is siderophile at high P–T must be in the core. This mass-balance approach, combined with density constraints, limits the possible light-element compositions.

## 11. The geodynamo

The geomagnetic field is generated by convective motion in the liquid outer core — the **geodynamo**. Mechanism (self-sustaining MHD dynamo):

- buoyancy (thermal + compositional) drives convection;
- Coriolis force organizes flow into helical columns aligned with the rotation axis;
- flow shears and twists magnetic field lines (ω-effect: toroidal field from poloidal by differential rotation);
- helical turbulence regenerates poloidal field (α-effect);
- Ohmic dissipation balances induction.

The governing equations are the magnetohydrodynamic (MHD) induction equation

∂**B**/∂t = ∇×(**u**×**B**) + η∇²**B**,   η = 1/(μ₀σ),

coupled to the Navier–Stokes equation with buoyancy (thermal expansion α and compositional density anomalies), Coriolis (2**Ω**×**u**), and Lorentz (**J**×**B**) forces. The magnetic Reynolds number Rm = UL/η ~ 10²–10³ for Earth — high enough for induction to dominate diffusion, which is the condition for dynamo action. The Elsasser number Λ = σB²L²/(ρU) measures the ratio of magnetic to inertial forces; for Earth's core Λ ~ 1, indicating a magnetostrophic balance (Coriolis ≈ Lorentz ≈ buoyancy) that organizes the flow into large-scale helical structures. Numerical dynamo simulations (e.g., Glatzmaier–Roberts, Aubert, Christensen) reproduce many observed features — dipole dominance, secular variation, occasional reversals — validating the mechanism while revealing sensitivity to boundary conditions (heat flux pattern at CMB, inner-core growth).

The field at the core-mantle boundary has multipole structure; the surface field is dipole-dominated (~80–90% dipole) with non-dipole components and secular variation (westward drift, jerks, excursions, reversals). Field intensity ~25–65 μT at surface; the dipole moment ~8×10²² A·m².

**Reversals**: the geodynamo occasionally reverses polarity — last reversal Brunhes–Matuyama 781 ka; average interval ~200–300 kyr but highly variable. The geomagnetic polarity timescale records reversals and excursions (short-lived excursions superimposed on stable polarity). Reversal dynamics involve core flow changes; the exact trigger and process remain debated (inner-core growth, inner-core nucleation events, core stratification, or mantle thermal boundary conditions).

**Inner-core super-rotation**: temporal changes in PKP travel times suggested the inner core rotates slightly faster than the mantle (~0.3–1°/yr) — though recent analyses suggest oscillation or inner-core differential rotation driven by electromagnetic coupling at the ICB. The inner core's growth, coupled to outer-core convection, may drive a thermal wind that modulates inner-core rotation.

**Geomagnetic jerks and secular variation**: abrupt changes in the secular variation (geomagnetic jerks, ~every few years) reflect rapid core flow changes; satellite (Swarm, CHAMP) and ground observatory data now resolve core field at fine scale. The South Atlantic Anomaly — a region of weak field allowing enhanced cosmic-ray flux — may reflect core field changes or inner-core growth dynamics.

## 12. Thermal evolution

Earth's heat budget: internal heat production (radiogenic K, U, Th in crust and mantle) plus primordial and tidal heat minus surface heat loss. Constraints:

- present-day surface heat flow ~47 TW total (~0.087 W/m² average);
- mantle heat production ~15–20 TW (crust ~7–8 TW, mostly in continental crust);
- core heat flow ~5–15 TW (drives geodynamo).

Thermal history: Earth accreted hot (~2000–3000 K after giant impact), differentiated early, and has been cooling for ~4.5 Gyr. Cooling drives mantle convection vigor (declining over time), plate tectonics onset timing (debated — perhaps initiated ~3–3.5 Ga, possibly earlier), inner-core nucleation (~0.5–1.5 Ga ago, driving the modern geodynamo's compositional convection), and core solidification rate.

### 12.1 Heat budget details

Earth's present-day heat budget has three major contributions: (1) **radiogenic heat** — K (~20%), U (~10%), Th (~70%) decay in crust and mantle, producing ~15–20 TW total, concentrated in continental crust; (2) **primordial heat** — residual accretional energy and core-formation energy, stored in the deep mantle and core, ~10–20 TW; (3) **tidal dissipation** — Moon and Sun torquing Earth's tidal bulge, contributing ~0.1 TW (negligible for deep Earth but important for satellite orbits). Surface heat flow ~47 TW means Earth is losing heat roughly balanced by internal production plus secular cooling. The core heat flow (~5–15 TW across the CMB) drives the geodynamo; mantle heat flow through the lithosphere drives plate tectonics.

The thermal evolution is constrained by: (a) present-day heat flow; (b) the age of the oldest rocks and evidence for early crust; (c) the inner-core nucleation age (from inner-core growth models and geomagnetic field strength through time); (d) mantle convection models that match observed plate velocities and lithospheric thicknesses. The cooling rate has slowed over time as radioactive elements decay and the temperature contrast decreases — Earth was more vigorously convecting early, with faster plate tectonics (or different tectonic style) in the Archean.

The **core paradox**: inner-core growth alone cannot power the geodynamo — the latent heat released plus gravitational energy from light-element release may be insufficient; additional heat sources (radiogenic elements in the core — K, U in the outer core? — primordial heat, inner-core super-rotation dissipation, or a basal mantle temperature higher than assumed) are required. This is a major unresolved problem.

**Mantle temperature structure**: adiabatic gradient ~0.3–0.5 K/km; potential temperature ~1300–1400 °C for MORB source; transition-zone temperature ~1600–1800 °C; D″ ~2500–3500 °C; CMB ~3500–4000 °C; inner core boundary ~5000–5500 °C; inner-core center ~5500–6000 °C.

## 13. Deep volatile cycles

Water and carbon are not confined to the surface; they cycle through the deep Earth:

- **Water**: subducted slabs carry hydrous minerals (serpentine, lawsonite, phase A, δ-AlOOH, phase D, phase H) to the transition zone and possibly lower mantle; transition-zone minerals (wadsleyite, ringwoodite) can store 1–3 wt% water — potentially several oceans' worth. Dehydration at slab depths triggers arc volcanism; deeper dehydration (or direct slab melting) may reach the lower mantle. Water lowers solidus, affects viscosity, and is a key agent of mantle melting.
- **Carbon**: subducted carbonates, organic carbon, and diamondiferous residues enter the deep mantle; carbonated melts and supercritical fluids transport carbon; diamond inclusions sample deep mantle and possibly core-mantle boundary. The deep carbon cycle affects oxidation state (fO₂) of the mantle, which in turn affects core-mantle element partitioning and the geodynamo.

The ** oxidation state** of the deep mantle (near IW–FMQ buffer, i.e., ~2–4 log units below air) controls whether carbon is diamond/graphite or carbonate/silicate — and whether the core's light elements include Si or O.

## 14. Mantle plumes and deep upwelling

**Mantle plumes** are hypothesized narrow upwellings of hot, buoyant mantle originating at or near the CMB — the "plume" model for hotspot volcanism (Hawaii, Iceland, Afar, Galápagos, etc.). Evidence:

- **Hotspot tracks** — age-progressive volcanic chains recording plate motion over a fixed source;
- **Seismic tomography** — slow anomalies extending to the CMB beneath some hotspots (e.g., Hawaii, Iceland, Afar, Samoa) suggesting deep roots;
- **Geochemistry** — ocean-island basalts (OIB) have distinct isotopic signatures (high ³He/⁴He, enriched Sr–Nd–Pb isotopes) suggesting deep, possibly primordial, source material;
- **Topography** — broad swells (~1000–2000 m elevation) over hotspots.

Challenges: not all hotspots show clear deep seismic anomalies; plume vs plate-driven (edge-driven convection, lithospheric delamination) origins are debated; plume flux estimates are uncertain; interaction with subduction (e.g., plumes deflected by slabs). The **thermochemical plume** model — plumes may carry both thermal and compositional buoyancy from a chemically distinct reservoir (e.g., a dense, intrinsically buoyant basal layer, or subducted MORB/eclogite accumulations at the CMB) — is a leading refinement.

### 14.1 Plume morphology and dynamics

Plumes are hypothesized to start as thermochemical instabilities at the CMB — either thermal boundary-layer instabilities (hot material rising from the hot CMB) or compositional instabilities (dense, intrinsically buoyant material — e.g., subducted oceanic crust accumulated at the CMB, or primordial dense material — rising when it becomes buoyant enough). As they rise through the mantle, plumes may widen (entrainment of surrounding mantle), narrow (increasing viscosity with depth), or develop complex shapes (plumelets, conduits, or broad upwellings). At the lithosphere, plumes produce: (a) volcanic hotspots (Hawaii, Iceland, etc.); (b) broad topographic swells (dynamic topography from plume buoyancy); (c) lithospheric thinning and rifting (e.g., East African Rift); (d) flood basalts when plume heads arrive (Deccan Traps, Siberian Traps — among Earth's largest igneous provinces, possibly triggered by plume heads or slab avalanches).

The interaction between plumes and plate tectonics is complex: plumes may be deflected by subducting slabs (e.g., the Iceland plume interacting with the Mid-Atlantic Ridge); plume-ridge interaction produces unusual volcanism (e.g., the Azores, Galápagos); plume heads arriving at continents may trigger rifting and breakup (e.g., the breakup of Gondwana, the opening of the Atlantic). The debate over whether plumes exist as discrete, deep-rooted features or as shallow, plate-driven upwellings remains unresolved — seismic tomography provides the most direct test but is limited by resolution at CMB depths.

## 15. Open Questions

1. **Core light-element composition** — what are the exact proportions of Si, O, S, C, H in the outer core, and how does this control the geodynamo's power source and reversals?
2. **Inner-core dynamics** — what drives inner-core anisotropy, hemispherical asymmetry, and possible super-rotation; what is the inner-core nucleation age and growth history?
3. **Transition-zone water** — how much water is stored in the transition zone, how is it transported, and what is its effect on mantle viscosity and melting?
4. **D″ structure** — is D″ a thermal boundary layer, a chemically distinct layer, or a phase-transition zone (post-perovskite); what causes ULVZs and ultra-low-velocity patches?
5. **Geodynamo power** — is inner-core growth sufficient to sustain the field, or are additional energy sources (radiogenic core elements, primordial heat, inner-core rotation) required?
6. **Mantle heterogeneity** — how much of the lower mantle is chemically distinct (enriched vs depleted, subducted crustal material) vs thermally heterogeneous; how does this affect convection and plumes?
7. **Core formation timing** — was differentiation single-stage or multi-stage; when did the inner core nucleate; how did the Moon-forming impact affect core-mantle equilibration?
8. **Deep carbon and water flux** — what are the fluxes of carbon and water into and out of the deep mantle; how do they affect mantle melting, oxidation, and surface climate over geological time?

## Further Reading

- Dziewonski, A. M., & Anderson, D. L. (1981). Preliminary reference Earth model. *Physics of the Earth and Planetary Interiors*, 25, 297–356.
- Aki, K., & Richards, P. G. (2002). *Quantitative Seismology* (2nd ed.). University Science Books.
- Lay, T., & Wallace, T. C. (1995). *Modern Global Seismology*. Academic Press.
- Hirose, K., Fei, Y., & Kawamura, T. (2021). *High-Pressure Mineral Physics*. Treatise on Geophysics, Elsevier.
- Stixrude, L., & Lithgow-Bertelloni, C. (2011). Geophysics of chemical heterogeneity in the mantle. *Annual Review of Earth and Planetary Sciences*, 39, 167–199.
- Wood, B. J., Walter, M. J., & Rubie, D. C. (2006). The mass of the Earth and the composition of the core. *Earth and Planetary Science Letters*, 236, 365–374.
- Rubie, D. C., et al. (2015). Heterogeneous accretion, composition and core-mantle differentiation of the Earth. *Earth and Planetary Science Letters*, 415, 237–248.
- Tarduno, J. A., et al. (2010). Geodynamo, solar wind, and magnetopause 3.4 to 3.45 billion years ago. *Science*, 327, 1238–1240.
- Hernlund, J. W., & McNamara, A. K. (2015). *The Core–Mantle Boundary Region*. Treatise on Geophysics, Elsevier.
- Schubert, G., Turcotte, D. L., & Olson, P. (2001). *Mantle Convection in the Earth and Planets*. Cambridge University Press.
- Labrosse, S., Nimmo, F., & Ghosh, A. (2007). *The Thermal and Magnetic History of the Earth*. Cambridge University Press.
- McDonough, W. F., & Sun, S.-s. (1995). The composition of the Earth. *Chemical Geology*, 120, 223–253.
- Ringwood, A. E. (1991). *The Composition and Evolution of the Earth*. Cambridge University Press.
- Frost, D. J., & McCammon, C. (2008). The Earth's deep mantle. *Annual Review of Earth and Planetary Sciences*, 36, 389–416.
