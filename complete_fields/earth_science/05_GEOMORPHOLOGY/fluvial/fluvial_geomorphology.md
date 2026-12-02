---
id: 05-geomorphology-fluvial-fluvial-geomorphology
title: "Fluvial Geomorphology \u2014 Rivers, Drainage Basins, and Sediment Systems"
department: "05_GEOMORPHOLOGY"
authoring_agent: "AG-09"
date: 2026-11-24
status: completed
corpus_id: earth_science
corpus_path: complete_fields/earth_science/05_GEOMORPHOLOGY/fluvial/fluvial_geomorphology.md
document_type: document
last_reviewed: 2026-11-24
---

# Fluvial Geomorphology — Rivers, Drainage Basins, and Sediment Systems

- Archive ID: GEO-005-FLUV
- Authoring agent: AG-09
- Date: 2026-11-24
- Status: draft
- Scope: drainage basin hydrology, stream power and sediment transport, channel morphology, incision and aggradation, terraces, alluvial fans, deltas, floodplains, knickpoints and river capture, quantitative approaches
- Cross-references: `06_HYDROLOGY/` (catchment hydrology), `05_GEOMORPHOLOGY/coastal/`, `05_GEOMORPHOLOGY/tectonic_hillslope_karst/`






## 1. Introduction and the Fluvial System

Fluvial geomorphology is the study of how running water shapes continental landscapes. Because drainage networks drain most of Earth's non-glaciated land surface, rivers are arguably the most important landforming agents: they erode bedrock and unconsolidated sediment, transport that sediment through basins, and deposit it in alluvial valleys, fans, and deltas. The subject integrates hydrology (discharge), sedimentology (grain size, supply), fluid mechanics (shear stress, turbulence), and geology (bedrock resistance, tectonic uplift).

A fundamental organizing idea is the **fluvial system**, a hierarchy of components—sediment supply from hillslopes, transport through channels, storage in floodplains and bars, and ultimate deposition in basins or the sea (Schumm 1977). At the largest scale the system is open: water and sediment enter the basin boundary, are routed downslope, and exit to lakes or oceans. The system can be steady-state or transient; rivers respond to changes in climate (discharge, vegetation), tectonics (uplift, base-level), sediment supply, and internal feedbacks among flow, form, and sediment.

The central geologic problem is to explain, from observable channel and landscape features, the history of erosion, transport, and deposition—and to invert that record to infer rates of uplift, rock uplift exhumation, climate change, and sea-level change.

## 2. Drainage Basin Hydrology

### 2.1 Catchment water balance

Every drainage basin obeys a water balance:

```
P·A + Q_in·Δt − Q_out·Δt = ΔS
```

where P is precipitation over basin area A, Q is discharge, and ΔS is change in storage (soil moisture, groundwater, surface detention). On annual to decadal timescales, discharge approximates the water balance excess; on event timescales, hydrograph shape is dominated by hillslope routing and channel conveyance.

Key hydrologic properties of drainage basins:

- **Drainage density** D_d = ΣL / A (total channel length per area). High D_d indicates flashy response, weak infiltration, or steep terrain; low D_d indicates deep soils, high infiltration, or arid conditions. D_d scales inversely with mean channel length to drainage divide.
- **Stream order** (Strahler): headwater channels are first order; when two first-order channels join, the segment below is second order; joining of equal orders increments order. Horton/Strahler scaling laws give length, area, and discharge proportionalities: number of streams of order ω declines geometrically with ω; mean stream length increases with ω.
- **Hydrograph response**: unit hydrograph and rating curves Q = a·h^b relate discharge to stage; the curve is typically stable within a channel reach but shifts as the channel adjusts.

### 2.2 Discharge regimes and flood frequency

Discharge is a stochastic process. Flood frequency analysis (Gumbel/extreme-value or log-Pearson III distributions) relates discharge magnitude to recurrence interval. Recurrence-interval floods (e.g., the 100-year flood) are a modeling construct—the actual largest flood in a 100-year record may be larger or smaller than the estimated Q_100.

Flow duration curves and bankfull discharge are important in geomorphology because many channel-forming processes cluster near bankfull flow (Q_bf). In humid-temperate regions Q_bf is often approximated by the ~1.5- to 2-year recurrence flood; bankfull width–depth–area relations are widely used to infer paleo-discharge from paleochannels.

### 2.3 Precipitation, runoff generation, and the water year

Runoff generation—the conversion of precipitation to channel flow—controls the flood regime that shapes channels. Three dominant mechanisms are recognized:

- **Infiltration-excess (Hortonian) overland flow**: occurs when rainfall intensity exceeds the soil's infiltration capacity; typical of bare or compacted surfaces, arid lands, and intense convective storms. Produces short, intense hydrograph peaks.
- **Saturation-excess (Dunne) overland flow**: occurs when the soil is saturated to the surface; typical of humid regions with shallow soils or high antecedent moisture. Produces more sustained runoff.
- **Subsurface stormflow**: rapid lateral flow through macropores, soil pipes, and the saturated zone; dominant in forested catchments and responsible for much of the storm response in humid-temperate regions.

The **runoff coefficient** C = Q_peak / (i·A) for a design storm integrates these processes; it rises with drainage density, slope, and imperviousness, and falls with vegetation cover and soil depth. Baseflow—the slow drainage of groundwater between storms—sustains low flows and supports aquatic ecosystems; its fraction of total runoff reflects aquifer storage.

The **water year** (e.g., October–September in the northern hemisphere) is used to keep the snowmelt season within a single hydrologic year; hydrograph analysis is sensitive to how the year is defined.

### 2.4 Sediment delivery and the sediment budget

The **sediment delivery ratio** (SDR) is the fraction of eroded sediment that reaches the basin outlet or the coast. SDR decreases with basin size, floodplain storage, and residence time; large lowland basins trap most sediment, while steep, confined mountain catchments export a high fraction. The SDR concept links hillslope erosion rates (measured by cosmogenic nuclides) to river sediment flux measurements and explains why sediment yield is a non-linear function of relief, area, and lithology.

Sediment budgets partition the basin into source zones (hillslopes, landslides), transfer zones (channels), and sink zones (floodplains, fans, deltas, lakes, reservoirs). Quantifying these budgets is essential for predicting downstream effects of land-use change, dam construction, and climate-driven erosion shifts.

## 3. Sediment Transport

### 3.1 Load types

Rivers move sediment in three modes:

- **Dissolved load**: material in solution (ions, colloids). Dominant in limestone terrains and in low-relief tropical basins. Measured by specific conductance.
- **Suspended load**: fine sediment (clay, silt, fine sand) entrained in the turbulent water column. Typically dominates by mass; concentration C (kg/m³) times discharge gives suspended load flux.
- **Bedload**: coarser material (sand, gravel, cobbles) moving by rolling, sliding, and saltation near the bed. Bedload is typically 10–40% of total load by mass but controls much of channel morphology.

**Total sediment flux** Q_s (kg/s or m³/s bulk) is often expressed as specific sediment yield Y_s (t/km²/yr), which integrates erosion and transport efficiency.

### 3.2 Incipient motion and transport capacity

Particle entrainment is governed by the dimensionless shear stress (Shields parameter):

```
θ = τ* / [(ρ_s − ρ) g D]
```

where τ* = ρ u_*² is bed shear stress, u_* = √(τ/ρ) is shear velocity, ρ_s and ρ are sediment and water densities, g is gravity, and D is particle diameter. The critical Shields stress θ_c ≈ 0.03–0.06 for turbulent flow over a flat bed; it rises for very fine (cohesive) and very coarse particles and decreases with increasing Reynolds number in the transitional regime.

Sediment transport capacity—the maximum load a flow can carry—is often expressed as a **Bagnold-type** relation:

```
q_s = k · (τ* − τ*_c)^a · u_*^b · D^{-c}
```

with transport rate proportional to excess shear stress above threshold. Bagnold (1966) expressed bedload transport as a function of stream power and showed that much of the energy of flow is spent moving sediment rather than the water itself. For suspended load, the Rouse number

```
P = w_s / (κ u_*)
```

(with settling velocity w_s and von Kármán constant κ ≈ 0.41) controls the vertical concentration profile; high P (coarse, slow flow) keeps sediment near the bed, low P produces well-mixed suspensions.

### 3.3 Bedform hydraulics

Flow over a mobile bed generates bedforms—ripples, dunes, antidunes, plane beds—whose geometry depends on the Froude number Fr = U/√(gD) and the ratio of shear velocity to settling velocity. These structures dominate resistance: form drag can make total resistance several times the grain resistance, and they migrate downstream, storing and releasing sediment in pulses.

### 3.4 Grain-size distributions and sorting

River sediments are characterized by grain-size distributions measured by sieve and pipette analysis or laser diffraction. The **median grain size** D50 and the **sorting coefficient** σ = exp(½(ln D84 − ln D16)) are standard descriptors. Gravel-bed rivers have D50 > 2 mm; sand-bed rivers 0.0625–2 mm; silt–clay-bed rivers < 0.0625 mm.

Sorting is the product of selective transport: winnowing removes fines, lag deposits concentrate coarse grains, and downstream fining occurs as selective abrasion and selective transport sort the load. Downstream fining is commonly exponential: D50 ∝ exp(−x/L) where L is a characteristic length scale of grain breakdown. Abrasion rates depend on lithology; quartzite and chert are resistant, while shale and limestone break down quickly.

### 3.5 The sediment continuity equation

The governing equation for sediment transport is the **Exner equation** (sediment mass conservation):

```
∂η/∂t + (1/(1−λ_p)) · ∇·q_s = 0
```

where η is bed elevation, λ_p is bed porosity, and q_s is volumetric sediment flux per unit width. This equation couples flow hydraulics to bed evolution and underlies all morphodynamic models. For a steady uniform flow, ∇·q_s = 0 and the bed neither aggrades nor degrades; spatial variations in transport capacity drive erosion or deposition.

## 4. Stream Power and Landscape Evolution

### 4.1 Derivation and physical basis of the stream power law

Stream power is the rate of energy expenditure by flowing water per unit channel length or bed area:

```
ω = ρ g Q S        (per unit bed area, with Q unit discharge)
Ω = ρ g Q S W      (per unit channel length)
```

Only a fraction of this power is available for erosion; the rest is dissipated by boundary friction and used to transport sediment. The SPL emerges from combining:

1. **Hydraulic scaling**: discharge Q scales with drainage area A as Q ∝ A^m_h, where m_h ≈ 1 in humid regions (runoff per unit area roughly constant) but can be lower in arid or snowmelt-dominated basins.
2. **Stress scaling**: boundary shear stress τ ∝ ρ g R S (R hydraulic radius ≈ depth for wide channels), so erosion rate scales with S^n where n reflects the nonlinear dependence of detachment on stress.
3. **Erodibility**: the coefficient K integrates rock resistance, joint density, weathering state, and sediment cover.

The SPL is a **detachment-limited** form. In transport-limited settings, erosion E is replaced by the divergence of sediment flux, and incision occurs only when capacity exceeds supply. Hybrid formulations (e.g., Sklar & Dietrich 2004) compute detachment as a function of excess stress above a threshold that depends on sediment cover fraction.

### 4.2 Normalized steepness and chi-transformation

Two derived quantities are central to modern analysis:

- **Normalized steepness index**: k_sn = (A_0/A)^θ · S, where θ = m/n and A_0 is a reference area. In steady state with uniform U and K, k_sn = (U/K)^{1/n} — a constant. Spatially variable k_sn reveals variations in U, K, or transient disequilibrium.
- **Chi (χ) coordinate**: χ = ∫ (A/A_0)^{−m/n} dx along the channel, where A_0 is a reference drainage area and x is distance upstream. At steady state under uniform uplift, channel elevation decreases linearly with χ; χ itself becomes constant along the channel profile for a given base level. Deviations from linearity—abrupt changes in dz/dχ—identify knickpoints, base-level changes, or lithologic contrasts, and allow quantitative comparison of profiles across a landscape.

### 4.3 The stream power law and its end members

The foundational quantitative model of fluvial erosion is the **stream power law (SPL)** (Howard & Kerby 1983; Whipple & Tucker 1999):

```
E = K · A^m · S^n
```

where E is the long-term average vertical erosion/incision rate (m/yr), A is upstream drainage area (proxy for discharge), S is channel slope, and K, m, n are constants. The exponents relate to hydraulic geometry: m encodes how discharge scales with drainage area, n encodes how shear stress scales with slope. Typical values: m ≈ 0.3–0.7, n ≈ 1–2.

Two end-member formulations matter:

- **Detachment-limited (or "detachment-dominated")**: erosion rate is proportional to excess stream power after accounting for sediment transport capacity. Applies where bedrock is exposed or sediment cover is thin. E ∝ (ω − ω_c) with ω = ρgQS the stream power per unit bed area (Q discharge, S slope).
- **Transport-limited (or "transport-dominated")**: erosion equals transport capacity; applies where sediment supply is abundant (e.g., landslide-dominated mountain belts). Incision tracks the sediment flux required to keep the channel at capacity.

The **channel steepness index** k_s = (dA/dx)·S or A^m·S^n (normalized steepness) is widely used to map spatial variations in uplift or rock erodibility; high k_s zones mark steep channels relative to drainage area, often over resistant lithology or active faults.

### 4.4 Detachment capacity vs transport capacity

A crucial conceptual distinction (e.g., Sklar & Dietrich 2001): the bed can be eroded only when fluid stress exceeds the **detachment threshold** (rock strength, jointing, weathering) and when transport capacity exceeds the actual load (so particles can be removed). In alluvial rivers, erosion is transport-limited; in bedrock rivers, detachment-limited until a threshold of sediment cover is exceeded, after which transport limitation prevails. Sediment can thus be both a tool (abrasion) and a protective cover ("armor"), producing non-monotonic erosion–supply relations.

### 4.5 Steady-state landscapes and transient response

When uplift U is spatially uniform and constant, a landscape may reach **topographic steady state** where dE/dt averages to zero and erosion equals uplift everywhere in a time-averaged sense. In stream-power models, steady state gives:

```
U = K · A^m · S^n  →  S = (U/K)^{1/n} · A^{−m/n}
```

i.e., slope decreases downstream as a power law. Concavity of river long profiles and hillslope convexity/concavity emerge from this balance. Transient landscapes—driven by changing uplift, climate, or base level—carry knickpoints and disequilibrium profiles that propagate upstream.

## 5. Channel Morphology

### 5.1 Channel classification

Channels are classified by planform pattern and by the ratio of width to depth and of bed-material size to flow depth:

- **Single-thread channels**: one main thalweg; includes straight, meandering, and sinuous channels.
- **Braided channels**: multiple interlaced threads separated by transient bars of coarse sediment; occur where sediment supply is high relative to transport capacity, slope is moderate, and banks are erodible. Discharge is carried in shallow, wide flows with low width–depth ratio at high stage.
- **Meandering channels**: a single sinuous thread with a deep, narrow, low-gradient cross-section; point bars on inside bends, cut banks on outside bends; sinuosity S = channel length/valley length often 1.5–3.
- **Anastomosing channels**: multiple stable, cohesive-banked threads separated by vegetated islands/floodplain; occur in low-gradient, fine-grained, cohesive settings with low sediment supply and stable banks.
- **Incised (entrenched) channels**: deep, narrow channels confined by terraces; formed by incision relative to former floodplain level.

The **braided–meandering transition** is controlled primarily by the balance of bed-material load and bank cohesion/vegetation, and secondarily by slope and discharge variability. Experimental and field studies show that increasing sediment supply or decreasing bank stability promotes braiding.

### 5.2 Channel geometry and hydraulic geometry

Downstream hydraulic geometry (Leopold & Maddock 1953) describes how width W, depth D, and velocity V scale with discharge Q:

```
W = a_W Q^{b_W},   D = a_D Q^{b_D},   V = a_V Q^{b_V}
```

with b_W + b_D + b_V ≈ 1 (continuity) and b_W typically ≈ 0.5, b_D ≈ 0.3–0.4. At-a-station hydraulic geometry relates the same variables to stage within a reach. These relations are used to reconstruct paleodischarge: if a paleochannel's width and depth can be estimated and the coefficient is assumed or calibrated from modern analogs, Q can be estimated with factor-of-two uncertainty.

### 5.3 Bedforms and sediment storage

Bars, riffles, pools, and bedforms partition channel length into zones of erosion and deposition. Pool–riffle sequences have wavelengths ~5–7× channel width and are maintained by flow convergence at riffles and divergence at pools. Alternate bars in meandering channels migrate downstream; point bars accrete on inner bends. Bar migration is the dominant mechanism of lateral channel migration and floodplain construction in single-thread systems.

### 5.4 Meander mechanics

Meander migration is driven by **helicoidal flow**: near the bed, flow is directed toward the outside of bends (centrifugal effects overcome pressure gradients), while near the surface flow is directed toward the inside. This secondary circulation produces the classic pattern: erosion on the outer bank (cut bank), deposition on the inner bank (point bar). The strength of secondary flow scales with bend curvature and channel size.

The **bend theory** of Leopold and Wolman predicts that meander wavelength λ ≈ 10–14× bankfull channel width and that meander amplitude is limited by valley width; when bends impinge on valley walls or resistant features, they may be pinned or cut off. Cutoffs—breaching of narrow necks between bends—shorten the channel, increase slope locally, and produce oxbow lakes in the abandoned meander. Oxbow lakes are sediment sinks that fill with organic-rich mud and eventually become meander scars.

Meander migration rates are typically centimeters to meters per year but can exceed 100 m/yr in unconsolidated banks during floods (e.g., the Mississippi, Yellow River). Migration produces scroll bars—ridged point-bar deposits that record successive positions of the inner-bend bar and allow reconstruction of channel migration history from stratigraphy.

### 5.5 Channel pattern transitions

The braided–meandering–anastomosing spectrum is controlled by several dimensionless ratios:

- **Bank stability**: cohesive banks (clay, vegetation, roots) favor single-thread meandering; non-cohesive sandy banks favor braiding.
- **Sediment supply/transport ratio**: excess supply produces bars and braiding; deficit produces degradation and incision.
- **Slope and stream power**: steep, high-energy channels braid; low-gradient channels meander or anastomose.
- **Discharge variability**: flashy hydrographs favor braiding; stable flows favor meandering.
- **Valley confinement**: confined valleys force single-thread channels; unconfined valleys allow braiding or anastomosis.

Experimental flumes show that the transition is often abrupt (a bifurcation), and that the same discharge–slope combination can support multiple stable patterns—hysteresis again.

## 6. Incision and Aggradation

### 6.1 Drivers of incision

River incision is driven by:

- **Base-level fall**: relative sea-level drop or lake-level fall lowers the downstream boundary, transmitting incision upstream as a knickpoint or knickzone.
- **Uplift**: rock uplift steepens channels; the stream-power law predicts incision rates ∝ S^n.
- **Climate change**: increased discharge or decreased sediment supply (e.g., deglaciation exposing fresh sediment, or aridification reducing vegetation and increasing runoff) can cause incision; conversely, increased sediment supply can cause aggradation.
- **Base-level stability with increased stream power**: steepening due to downstream incision or dam removal.

### 6.2 Drivers of aggradation

Aggradation—vertical accretion of channel and floodplain sediment—occurs when sediment supply exceeds transport capacity: progradation of alluvial fans into basins, backwater effects above dams, sea-level rise drowning valley mouths, and glacial outwash deposition. Incision–aggradation cycles produce **terraces** (Section 7) and stacked alluvial fills.

### 6.3 Thresholds and feedbacks

Rivers often exhibit threshold behavior: a small increase in uplift or discharge can trigger incision that, once started, incises efficiently until slope or resistance re-equilibrates. Conversely, vegetation colonization of bars can stabilize them and shift a channel from braided to meandering. Such hysteresis means that channel pattern is a function of history, not just instantaneous forcing.

## 7. Terraces

River terraces are abandoned floodplain surfaces left when a river incises below its former level. They record the history of incision relative to sediment supply and climate.

### 7.1 Types

- **Strath terraces**: cut into bedrock; a thin veneer of alluvium overlies a strath (bedrock surface). Form by incision into bedrock followed by lateral planation; common in bedrock rivers and along glaciated valleys.
- **Fill terraces**: composed entirely of alluvial sediment; formed by aggradation followed by incision through the fill.
- **Cut terraces**: formed by lateral erosion followed by incision.
- **Paired vs unpaired**: paired terraces occur on both valley sides at similar heights and indicate synchronous incision; unpaired terraces on one side only suggest differential lateral migration or complex history.

### 7.2 Formation mechanisms

Terraces form when the balance between incision and aggradation shifts. Classic models include:

- **Climate-driven**: glacial–interglacial cycles change discharge and sediment supply. Cold periods yield high sediment supply and aggradation; warm interglacials yield high discharge relative to supply and incision. This produces a staircase of terraces correlated with marine isotope stages.
- **Tectonic**: pulsed uplift produces strath terraces as rivers incise between uplift events.
- **Base-level**: sea-level fall incises coastal plains; subsequent rise drowns the lowermost terraces.
- **Autogenic**: internal river dynamics (e.g., avulsion) can produce terraces without external forcing.

The elevation of terraces above the modern floodplain, combined with their ages (via luminescence, cosmogenic nuclides, or tephra correlation), provides a quantitative record of incision rates: terrace height ÷ terrace age ≈ average incision rate.

## 8. Floodplains and Alluvial Valleys

Floodplains are the low-gradient surfaces adjacent to channels that are inundated during floods and constructed by vertical and lateral accretion. They store sediment, buffer floods, and host rich ecosystems.

### 8.1 Floodplain construction

Two principal mechanisms:

- **Vertical accretion**: suspended sediment settles from overbank flow during floods, building fine-grained levees and backswamps. Natural levees form by repeated deposition of coarse sediment near channel margins; backswamps accumulate finer, organic-rich clay far from the channel.
- **Lateral accretion**: point bars and migrating channels deposit sediment laterally, building the floodplain surface outward from the channel. Lateral accretion dominates in meandering systems; vertical accretion dominates in braided and anastomosing systems.

Floodplain width is typically 10–100× channel width; the width–depth ratio of the valley relative to the channel controls the frequency and magnitude of overbank flow.

### 8.2 Avulsion and floodplain sediment storage

i>Avulsion—the abrupt abandonment of a channel for a new course—is the dominant mechanism by which floodplains aggrade. Avulsions occur when the channel gradient is low relative to the floodplain, when a superelevation event (e.g., a crevasse splay) raises the channel bed, or when an obstruction (logjam, beaver dam) diverts flow. The probability of avulsion increases with floodplain width and decreases with channel confinement. Avulsion nodes—sites where the channel is prone to shift—often coincide with alluvial fans, tributary mouths, or backwater zones.

### 8.3 Floodplain sediment budgets

Floodplains are significant sediment sinks: in many river systems, 50–90% of the sediment delivered from uplands is stored on floodplains and floodplain margins rather than reaching the coast on human timescales. This storage buffers downstream sediment supply and means that river sediment flux to the coast is strongly filtered by floodplain dynamics.

## 9. Alluvial Fans

Alluvial fans are cone- to fan-shaped depositional bodies formed where streams emerge from confined upland valleys onto unconfined basin floors. They are common in arid and semi-arid regions, along mountain fronts, and at the mouths of tributaries entering broad valleys.

### 9.1 Fan morphology and processes

Fans radiate from an apex at the mountain-front outlet. Slope decreases downstream (typically 1–10° at the apex to <1° at the toe). Fan surfaces are segmented into **proximal** (coarse, steep, debris-flow dominated), **medial** (mixed fluvial and debris-flow), and **distal** (fine, low-gradient, fluvial-dominated) zones.

Depositional processes include:

- **Debris flows**: dense, sediment-laden flows that deposit lobate, poorly sorted, matrix-supported diamicts; dominate proximal fan segments in arid settings.
- **Sheetfloods and unconfined flows**: water spread over the fan surface deposits sand and gravel in sheets.
- **Confined channel flows**: entrenched channels on the fan surface deposit levees and terminal splays.
- **Hyperconcentrated flows**: intermediate between debris flow and streamflow.

### 9.2 Fan dynamics and hazards

Alluvial fans are hazardous because they concentrate flow and debris at the apex and because channels on fans avulse frequently. The **fan apex** is the locus of maximum hazard; fan surfaces below the apex experience decreasing frequency and magnitude of inundation. Fan deposits are also important aquifers and aggregate sources.

Fan geometry responds to climate and tectonics: increased discharge or decreased vegetation promotes channel incision and fan entrenchment; increased sediment supply promotes fan progradation and deposition.

## 10. Deltas

Deltas are depositional bodies formed where rivers enter standing water (seas, lakes) and lose competence. They are among the most productive and densely populated landscapes on Earth.

### 10.1 Delta types

The classic classification (Galloway 1975) uses the relative influence of river, waves, and tides:

- **River-dominated deltas**: elongated, finger-like lobes (e.g., Mississippi delta lobes, bird-foot deltas); form where river discharge dominates and waves/tides are weak. Lobes prograde then are abandoned as the river avulses.
- **Wave-dominated deltas**: smooth, arcuate coasts with beach ridges (e.g., Nile, Ebro); waves rework sediment alongshore and build strandplains.
- **Tide-dominated deltas**: dendritic, tide-influenced channels with mudflats and tidal flats (e.g., Ganges–Brahmaputra, Mekong); tidal currents transport and deposit sediment.

Most real deltas are mixed; the dominant process determines planform and stratigraphy.

### 10.2 Delta processes and stratigraphy

River water entering standing water forms a **buoyant plume** if the sediment-laden water is less dense than the basin water. The plume spreads laterally and deposits sediment in a **delta front**. Bedload is deposited near the river mouth; suspended load is carried farther offshore and deposited in prodelta clays. Delta-plain aggradation is dominated by crevasse splays, distributary channels, and tidal/overbank deposition.

Delta stratigraphy consists of **topset** (delta plain), **foreset** (delta front, dipping seaward), and **bottomset** (prodelta) beds. Clinoform geometry records progradation; the foreset slope depends on grain size and sediment supply rate.

### 10.3 Delta hazards and sustainability

Deltas are vulnerable to sea-level rise, reduced sediment supply (dams, soil conservation), subsidence (compaction, dewatering, tectonic), and storm surges. The balance between accommodation creation (sea-level rise + subsidence) and sediment supply determines whether a delta progrades, aggrades, or retrogrades.

## 11. Knickpoints and River Capture

### 11.1 Knickpoints

A knickpoint is a local steepening in a river long profile—an abrupt increase in slope that migrates upstream as the river erodes. Common causes:

- **Base-level fall**: sea-level drop, lake drainage, or downstream incision.
- **Lithologic contrast**: resistant rock layer over weaker rock.
- **Fault scarps**: uplift on a fault creates a knickpoint at the fault trace.
- **Glacial legacy**: hanging valleys and truncated spurs.
- **Sediment flux changes**: reduction in sediment supply can trigger knickpoint retreat.

Knickpoints can be **fixed** (anchored to a resistant feature or base-level control) or **migrating** (retreat upstream as a wave of incision). The migration rate depends on rock erodibility and discharge; in the stream-power framework, knickpoint migration rate is proportional to K·A^m·S^n.

### 11.2 River capture (stream piracy)

River capture occurs when one drainage basin is diverted into another by erosion, faulting, or base-level change. The captured stream's drainage area increases abruptly, increasing its discharge and erosion capacity; the losing stream's area decreases. Capture produces:

- **Elbows of capture**: sharp bends in the captor stream where it was diverted.
- **Wind gaps**: low cols through divides that mark former drainage routes.
- **Barbed tributaries**: tributaries that join the main stream at acute angles, indicating recent capture.
- **Abnormally large drainage area**: the captor stream has more area than expected for its position.

Capture can be driven by headward erosion, lateral migration, or tectonic tilting. It is a key mechanism of drainage reorganization in tectonically active landscapes.

## 12. Quantitative Approaches

### 12.1 Stream-power and detachment-limited models

The SPL is implemented in landscape evolution models (e.g., CHILD, Landlab's FastScape, TopoToolbox) coupled with hillslope diffusion:

```
∂z/∂t = U − K·A^m·S^n + D·∇²z
```

where D is hillslope diffusivity. This equation predicts steady-state topography and transient responses to forcing.

### 12.2 Transport-limited models

Transport-limited models compute sediment flux as a function of shear stress and compare it to supply; incision occurs only when transport capacity exceeds supply. These models are essential for alluvial rivers and foreland basins where sediment routing dominates.

### 12.3 Numerical models and tools

- **TopoToolbox** (Python): DEM analysis, channel extraction, chi-transformation, steepness mapping.
- **Landlab / CHILD / FastScape**: landscape evolution models with coupled fluvial and hillslope processes.
- **HEC-RAS / MIKE**: hydrodynamic modeling of channel flow.
- **Delft3D / TELEMAC**: morphodynamic modeling of rivers and estuaries.

### 12.4 Field and lab methods

- **Cosmogenic nuclides** (¹⁰Be, ²⁶Al): measure erosion rates over 10³–10⁶ yr timescales; used for river incision rates and catchment denudation.
- **Optically stimulated luminescence (OSL)**: dates terrace and fan deposits.
- **Terrestrial cosmogenic nuclide (TCN) profiles**: along valley walls, record incision history.
- **Sediment rating curves**: measure sediment flux in modern rivers.
- **Paleochannel analysis**: reconstruct paleodischarge from channel dimensions.

## 13. Paleohydrology and Fluvial Archives

### 13.1 Fluvial deposits as archives

Fluvial sediments preserve a record of past discharge, sediment supply, and landscape change. Key archives include:

- **Terrace deposits**: gravel and sand bodies overlain by floodplain fines; dated by OSL, cosmogenic nuclides, or tephra.
- **Paleochannels**: buried channel fills identified in stratigraphy or by remote sensing; dimensions yield paleodischarge estimates.
- **Slackwater deposits**: fine sediment deposited in protected locations during large floods; thickness and grain size record flood magnitude and frequency.
- **Alluvial fans and bajadas**: coalesced fan deposits record sediment supply and climate.
- **Delta stratigraphy**: clinoforms record progradation and sea-level change.

### 13.2 Paleodischarge reconstruction

Methods include:

- **Channel geometry**: width, depth, and slope of paleochannels → discharge via hydraulic geometry or Manning's equation.
- **Slope-area relationships**: paleochannel slope and drainage area constrain stream power and discharge.
- **Sediment size**: competence analysis—maximum clast size as a function of flow depth → paleovelocity and discharge.
- **Slackwater modeling**: inundation models calibrated to deposit distribution → peak discharge.

### 13.3 Fluvial response to past climate change

The fluvial record documents responses to glacial–interglacial cycles, Heinrich events, and the Younger Dryas. Common patterns: increased sediment supply during glacials (periglacial sediment production) → aggradation; increased discharge during deglaciation → incision; aridification → decreased discharge and increased aeolian sediment supply. These archives are essential for validating landscape evolution models.

## 14. Human Impacts and River Management

### 14.1 Dams and reservoirs

Dams interrupt sediment and water flux:

- **Sediment trapping**: reservoirs trap bedload and much suspended load; downstream sediment starvation causes incision, armoring, and delta erosion.
- **Flow regulation**: dam releases alter the flood regime, reducing overbank flow and floodplain inundation; environmental flows are now managed to mimic natural variability.
- **Delta drowning**: reduced sediment supply accelerates delta subsidence and shoreline retreat (e.g., the Mississippi, Nile, Mekong deltas).

### 14.2 Channelization and land use

- **Channelization**: straightening and lining of channels increases slope and velocity, causing incision and loss of habitat.
- **Urbanization**: impervious surfaces increase runoff and flood peaks; channelization and levees reduce floodplain storage.
- **Deforestation and agriculture**: increased erosion and sediment supply can cause aggradation, bar formation, and increased flood risk.

### 14.3 Restoration and nature-based solutions

Modern river management emphasizes restoring natural channel-floodplain processes: levee setbacks, side-channel reconnection, dam removal, and floodplain reconnection. These interventions aim to restore sediment budgets, habitat diversity, and flood resilience.

## 15. Synthesis and Open Questions

Fluvial geomorphology has evolved from a descriptive science (Davis, Penck, Hack) to a quantitative one grounded in fluid mechanics, sediment transport theory, and landscape evolution modeling. The stream-power framework provides a powerful null hypothesis for steady-state landscapes, but real rivers exhibit complexities—thresholds, sediment feedbacks, transient dynamics, and spatial heterogeneity—that challenge simple models.

Open questions include:

- How do we scale from grain-scale entrainment physics to landscape-scale erosion laws?
- What controls the transition between detachment-limited and transport-limited behavior?
- How do rivers respond to rapid climate change and anthropogenic perturbations (dams, land use)?
- Can we reliably invert terrace and knickpoint records to constrain tectonic and climatic histories?
- What is the role of extreme events (megafloods, debris flows) in long-term landscape evolution?

Further reading: Howard & Kerby (1983) on drainage analysis; Whipple & Tucker (1999) on stream-power theory; Sklar & Dietrich (2001) on sediment transport and bedrock erosion; Schumm (1977) on fluvial system classification; Bagnold (1966) on sediment transport by water.

<!-- END FILE -->
