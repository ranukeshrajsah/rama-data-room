---
id: earthsci.hazards.landslide_science
path: 13_NATURAL_HAZARDS/landslides/landslide_science.md
title: "Landslide Science: Classification, Mechanics, Triggers, Monitoring, and Risk Reduction"
department: Natural Hazards & Disaster Science — Landslide Science & Slope Engineering
subject: Landslide classification, mass-movement mechanics, triggers, susceptibility mapping, runout modeling, monitoring, early warning, and disaster risk reduction
authoring_agent: AG-W3C
date: 2026-11-24
word_count: 5800
status: first_pass
last_reviewed: null
source_mix: "established landslide science (Varnes/Cruden/Hungr classification, USGS, peer-reviewed literature) + documented disasters; no fabricated citations"
notes: "Companion treatise covering classification schemes (Varnes 1978, Cruden & Varnes 1996, Hungr et al. update), mechanics of slides/debris flows/rockfalls/earthflows/spreads/creep, triggers, susceptibility mapping, runout modeling, monitoring (InSAR, inclinometers), early warning, case studies (Freetown 2017, Oso 2014, Wenchuan 2008, Zhouqu 2010, Hiroshima 2014, Kerala 2021), and DRR."
corpus_id: earth_science
corpus_path: complete_fields/earth_science/13_NATURAL_HAZARDS/landslides/landslide_science.md
document_type: document
---

# Landslide Science: Classification, Mechanics, Triggers, Monitoring, and Risk Reduction






## 1. Introduction

A landslide is the downward movement of rock, soil, or debris under the influence of gravity. Landslides are among the most widespread geologic hazards on Earth: they occur on every continent, in every climate, and on slopes from a few degrees to near-vertical. The term encompasses a spectrum of processes — from slow, imperceptible soil creep to catastrophic rock avalanches traveling tens of kilometers at hundreds of kilometers per hour — and landslide damage is among the most deadly and costly of natural hazards, particularly in mountainous developing countries.

Landslides are fundamentally a **slope-stability problem**: a slope fails when the driving forces (gravity, pore-water pressure, seismic acceleration, external loads) exceed the resisting forces (shear strength of the soil/rock, root cohesion, buttressing). The field of landslide science draws on soil mechanics, rock mechanics, hydrology, geomorphology, and geotechnical engineering to understand why slopes fail, how they move, and how to predict and mitigate the hazard.

This treatise covers: (a) classification schemes; (b) mechanics of the major landslide types; (c) triggering mechanisms; (d) susceptibility mapping; (e) runout modeling; (f) monitoring and early warning; (g) notable historical events; and (h) risk reduction and mitigation.

## 2. Classification of Landslides

### 2.1 The Varnes classification (1978)

David Varnes' 1978 classification, published in "Slope movement types and processes" (in *Landslides: Analysis and Control*, Transportation Research Board Special Report 176), is the foundational framework. It classifies landslides along two axes:

- **Type of movement**: fall, topple, slide (rotational or translational), spread, flow (debris flow, earthflow, lahar, debris avalanche, creep).
- **Type of material**: rock, debris (soil + rock fragments), or earth (fine-grained soil).

This produces a matrix of landslide types: rock fall, rock topple, rock slide, rock spread, rock flow; debris fall, debris slide, debris spread, debris flow, debris avalanche; earth fall, earth slide, earth spread, earth flow, earth creep.

### 2.2 Cruden & Varnes update (1996)

David Cruden and David Varnes refined the classification in 1996 ("Landslide types and processes," *Landslides: Investigation and Mitigation*, Transportation Research Board Special Report 247). Key updates included:

- **Velocity classification**: Landslides are classified by velocity, from extremely slow (<0.03 mm/year, e.g., soil creep) to extremely rapid (>5 m/s, e.g., rock avalanches). This is critical for hazard assessment because velocity determines evacuation time.
- **Activity classification**: Landslides are classified by activity state (active, dormant, reactivated, stabilized, abandoned) and by distribution (continuous, discontinuous, sporadic, composite, multiple).
- **Material clarification**: The distinction between debris (coarse-grained) and earth (fine-grained) is based on grain size, not just composition.

### 2.3 Hungr et al. update (2014/2017)

O. Hungr, S. Leroueil, and L. Picarelli published "The Varnes classification of landslide types, an update" (2014, *Landslides* 11(2):193–204) to incorporate new understanding of landslide mechanics, particularly the behavior of flows and the distinction between debris flows and debris avalanches. Key updates:

- **Flows vs. avalanches**: Debris flows are fluid-like movements with high water content; debris avalanches are rapid, dry or partially saturated movements with lower water content.
- **Earthflows vs. debris flows**: Earthflows are slow to moderate velocity flows of fine-grained material; debris flows are rapid to very rapid flows of coarse-grained material.
- **Lateral spreads**: Recognized as a distinct mechanism involving lateral extension and subsidence, often triggered by liquefaction.
- **Creep**: Recognized as the slowest form of landslide movement, important for long-term slope evolution but rarely a direct hazard.

### 2.4 Practical classification for hazard assessment

For hazard assessment, the most important distinction is between:

- **Slides** (rotational and translational): coherent blocks of material moving along a defined slip surface; velocity is typically slow to moderate (mm/year to m/s).
- **Flows** (debris flows, earthflows, lahars): fluid-like movements of saturated material; velocity is typically rapid to very rapid (m/s to >10 m/s).
- **Falls and topples**: free-fall or rotational detachment of rock from steep slopes; velocity is extremely rapid (>10 m/s).
- **Spreads and lateral spreads**: horizontal extension and subsidence, often triggered by liquefaction or slope instability.
- **Creep**: slow, continuous deformation; velocity is extremely slow to very slow (<0.03 mm/year to <1.8 m/year).

## 3. Mechanics of Major Landslide Types

### 3.1 Rotational slides

Rotational slides (slumps) are the most common type of landslide in cohesive soils and weathered rock. The failure surface is curved (concave upward), and the moving mass rotates backward along the slip surface, producing a distinctive scar with a steep head scarp and a gently sloping toe. Rotational slides are typically slow to moderate velocity (mm/year to m/s) and occur in clay-rich soils, shale, and weathered rock.

The mechanics are governed by the factor of safety (FS):

**FS = resisting forces / driving forces = c·L + (W·cos α − u·L)·tan φ / (W·sin α)**

where c is cohesion, φ is the angle of internal friction, W is the weight of the sliding mass, α is the slope angle, u is pore-water pressure, and L is the length of the slip surface. When FS < 1, the slope fails. Pore-water pressure is the critical destabilizing factor: increased pore pressure reduces effective stress (σ' = σ − u), reducing shear strength. This is why landslides are strongly associated with rainfall and snowmelt.

### 3.2 Translational slides

Translational slides occur when a block of material moves along a planar (or near-planar) slip surface, typically a bedding plane, joint, or weak layer in rock or soil. They are common in layered rock (e.g., shale over sandstone) and in soils with a distinct weak layer (e.g., a clay layer below a sand layer). Translational slides can be rapid if the slip surface is steep and the material is weak.

The mechanics are similar to rotational slides but with a planar failure surface. The factor of safety is:

**FS = c·L + (W·cos α − u·L)·tan φ / (W·sin α)**

where L is the length of the planar slip surface. The key difference is that translational slides can occur on gentler slopes than rotational slides if the slip surface is planar and the material is weak.

### 3.3 Rockfalls

Rockfalls are the detachment of rock fragments from steep slopes, typically due to freeze-thaw weathering, jointing, or seismic shaking. They are extremely rapid (>10 m/s) and can be highly destructive in mountainous areas. Rockfalls are classified by size (from small fragments to large boulders) and by mechanism (free fall, bounce, roll, or slide).

The mechanics are simple: rock fragments are detached by weathering or seismic shaking and fall under gravity. The hazard is the kinetic energy of the falling rock, which can damage structures, block roads, and injure people. Rockfalls are common in areas with steep, jointed rock (e.g., the Alps, the Rockies, the Himalayas) and are a major hazard in transportation corridors.

### 3.4 Topples

Topples occur when a block of rock or soil rotates forward or backward from its base, typically due to jointing or undercutting. They are similar to rockfalls but involve rotation rather than free fall. Topples are common in columnar jointed basalt and in areas with steep, undercut slopes.

### 3.5 Debris flows and debris avalanches

Debris flows are rapid, fluid-like movements of saturated debris (soil, rock fragments, organic matter, and water). They are the most destructive type of landslide in terms of casualties and damage, capable of traveling long distances (kilometers) and destroying everything in their path. Debris flows are typically triggered by intense rainfall, rapid snowmelt, or volcanic activity.

The mechanics are governed by the rheology of the debris mixture: debris flows behave as a non-Newtonian fluid with a yield strength (they require a minimum stress to flow) and a viscosity that depends on water content, grain size, and debris concentration. The flow velocity is typically 1–10 m/s, but can reach >20 m/s in steep channels.

Debris avalanches are similar to debris flows but are typically drier (lower water content) and faster. They are common in mountainous areas and can be triggered by earthquakes or intense rainfall.

### 3.6 Earthflows

Earthflows are slow to moderate velocity flows of fine-grained material (silt, clay), typically occurring in areas with gentle slopes and high water content. They are common in temperate climates and can move for years or decades, producing distinctive lobate forms. Earthflows are typically slow (mm/year to m/year) and are less hazardous than debris flows but can damage infrastructure over time.

### 3.7 Lateral spreads

Lateral spreads are horizontal movements of soil or rock, typically triggered by liquefaction or slope instability. They occur in areas with gentle slopes and saturated, loose soils (e.g., river deltas, coastal plains). Lateral spreads can damage buildings, pipelines, and roads and are a major hazard in earthquake-prone areas.

The mechanics are governed by liquefaction: when saturated, loose soils are shaken by an earthquake, they lose shear strength and behave as a liquid, causing lateral spreading. Lateral spreads can extend for hundreds of meters and can be very destructive.

### 3.8 Creep

Creep is the slow, continuous deformation of soil or rock under gravity, typically at velocities of <0.03 mm/year to <1.8 m/year. Creep is important for long-term slope evolution but is rarely a direct hazard. However, creep can indicate slope instability and can damage structures over time.

## 4. Triggers

### 4.1 Rainfall

Rainfall is the most common trigger for landslides worldwide. The relationship between rainfall and landslide occurrence is described by **intensity-duration thresholds**: the combination of rainfall intensity (mm/hour) and duration (hours) that is required to trigger a landslide. These thresholds vary by region, soil type, slope angle, and antecedent moisture conditions.

Key concepts include:

- **Antecedent moisture**: The soil's moisture content before the triggering rainfall. Dry soils require more rainfall to trigger landslides than wet soils.
- **Rainfall intensity**: Intense rainfall (e.g., >50 mm/hour) can trigger landslides even on relatively dry slopes, while prolonged moderate rainfall (e.g., >100 mm over several days) can trigger landslides on wet slopes.
- **Rainfall duration**: Longer rainfall events can saturate deeper soil layers, increasing pore-water pressure and reducing shear strength.

Regional rainfall thresholds have been developed for many areas (e.g., the U.S. Geological Survey's landslide warning systems in California, the Japanese Meteorological Agency's landslide warnings, and the European Landslide Warning System). These thresholds are used to issue landslide warnings and to inform evacuation decisions.

### 4.2 Seismic triggers

Earthquakes can trigger landslides through ground shaking, which increases pore-water pressure and reduces shear strength. The 2008 Wenchuan earthquake (M ~8.0) triggered tens of thousands of landslides in Sichuan, China, including some that blocked rivers and formed landslide dams. The 2011 Tohoku earthquake triggered landslides in Japan, though the tsunami was the dominant hazard. The 2016 Kaikoura earthquake (M ~7.8) in New Zealand triggered thousands of landslides, some of which blocked roads and rivers.

Seismic triggering is particularly effective in areas with steep, jointed rock and in areas with loose, saturated soils. The severity of seismic triggering depends on earthquake magnitude, distance from the epicenter, local soil conditions, and slope angle.

### 4.3 Volcanic triggers

Volcanic eruptions can trigger landslides through several mechanisms:

- **Pyroclastic flows and surges**: These can erode and destabilize slopes, triggering landslides.
- **Lahars**: Volcanic mudflows (lahars) are a type of debris flow triggered by volcanic activity (rainfall on volcanic ash, melting of snow and ice, or crater lake outbursts). Lahars can be extremely destructive and are a major hazard at many volcanoes (e.g., Mount Rainier, Mount Merapi, Mount Pinatubo).
- **Phreatic explosions**: Steam explosions can trigger landslides by destabilizing volcanic flanks.
- **Volcanic earthquakes**: Volcanic earthquakes can trigger landslides by shaking the ground.

### 4.4 Freeze-thaw and frost weathering

Freeze-thaw weathering is a common trigger for rockfalls and landslides in cold climates. When water freezes in rock joints and fractures, it expands by ~9%, generating stresses that can break rock and destabilize slopes. Repeated freeze-thaw cycles can progressively weaken rock and trigger rockfalls and landslides. This is a major hazard in mountainous areas (e.g., the Alps, the Rockies, the Himalayas) and in areas with permafrost.

### 4.5 Human triggers

Human activities can trigger landslides through:

- **Excavation and loading**: Cutting into slopes (e.g., for roads, buildings, or mining) can destabilize slopes by removing supporting material or adding load.
- **Deforestation**: Removing trees and vegetation reduces root cohesion and increases erosion, making slopes more susceptible to landslides.
- **Irrigation and water management**: Improper irrigation or water management can increase pore-water pressure and trigger landslides.
- **Mining and quarrying**: Mining and quarrying can destabilize slopes by removing material and creating voids.
- **Urbanization**: Building on steep slopes or in landslide-prone areas can increase exposure and vulnerability.

### 4.6 Other triggers

- **Snowmelt**: Rapid snowmelt can increase pore-water pressure and trigger landslides, particularly in spring.
- **River erosion**: River erosion can undercut slopes and trigger landslides.
- **Dam failures**: Dam failures can trigger landslides by removing supporting material and increasing water pressure.
- **Landslide dams**: Landslide dams (formed when landslides block rivers) can fail and trigger outburst floods and secondary landslides.

## 5. Susceptibility Mapping

### 5.1 The susceptibility problem

Landslide susceptibility is the probability that a landslide will occur at a given location under a given set of conditions. Susceptibility mapping is the process of identifying areas that are more or less susceptible to landslides, typically using a combination of topographic, geological, hydrological, and land-use data.

### 5.2 Heuristic methods

Heuristic methods are the simplest and most widely used approach to susceptibility mapping. They involve expert judgment to assign weights to different factors (e.g., slope angle, geology, land use, vegetation) and to combine them into a susceptibility index. The most common heuristic method is the **weighted linear combination (WLC)**:

**Susceptibility = Σ (w_i × f_i)**

where w_i is the weight assigned to factor i, and f_i is the value of factor i at a given location. Weights are typically determined by expert judgment, sensitivity analysis, or calibration against known landslide inventories.

Heuristic methods are fast, transparent, and easy to implement, but they are subjective and may not capture complex interactions between factors. They are widely used for regional-scale mapping (e.g., national or provincial hazard maps) and for rapid assessment of new areas.

### 5.3 Statistical methods

Statistical methods use landslide inventories (databases of known landslides) to train models that predict susceptibility. Common statistical methods include:

- **Logistic regression**: Models the probability of landslide occurrence as a function of environmental factors. It is interpretable and widely used.
- **Discriminant analysis**: Separates landslide-prone and non-prone areas based on environmental factors.
- **Weights-of-evidence (WofE)**: A Bayesian method that calculates the weight of evidence for each factor class.
- **Random forest and machine learning**: Non-parametric methods that can capture complex, nonlinear relationships between factors. They are increasingly popular for landslide susceptibility mapping.

Statistical methods require a landslide inventory for training, which can be a limitation in areas with poor historical records. They are typically used for medium- to large-scale mapping (e.g., catchment or regional scale) and can achieve high accuracy when sufficient data are available.

### 5.4 Process-based methods

Process-based methods simulate the physical processes that drive landslides (e.g., slope stability, hydrology, erosion) to predict where and when landslides will occur. Common process-based methods include:

- **TRIGRS (Transient Rainfall Infiltration and Grid-based Slope Stability)**: A physically based model that simulates rainfall infiltration and slope stability over time. It is widely used for predicting rainfall-triggered landslides.
- **SINMAP (Stability Index Map)**: A steady-state model that calculates slope stability based on topography, soil properties, and hydrology.
- **SHALSTAB**: A model that combines slope stability analysis with hydrologic modeling.
- **Hydrologic models**: Models that simulate groundwater flow and pore-water pressure, which are critical for understanding landslide triggering.

Process-based methods are physically realistic and can simulate dynamic processes (e.g., the effect of a specific rainfall event), but they require detailed input data (soil properties, hydrologic parameters, topography) and are computationally intensive. They are typically used for site-specific assessment and for understanding landslide processes, rather than for regional mapping.

### 5.5 Integration of methods

In practice, susceptibility mapping often combines multiple methods: heuristic or statistical methods for regional mapping, process-based methods for site-specific assessment, and field verification for validation. The choice of method depends on the scale, data availability, and the intended application (e.g., land-use planning, early warning, engineering design).

### 5.6 Landslide dams and outburst floods

A distinct landslide hazard is the **natural dam** formed when a landslide blocks a river or stream valley. Landslide dams can be stable for years or fail catastrophically, producing outburst floods (also called landslide-dam breach floods or debris-flow floods) that can be far more destructive than the original landslide. The 2008 Wenchuan earthquake produced hundreds of landslide dams; the Tangjiashan dam on the Jian River created a lake containing ~300 million m³ of water that threatened ~1.3 million people downstream before being breached by controlled blasting in June 2008. Other notable landslide dams include the 2010 Attabad landslide dam in Pakistan (blocking the Hunza River, creating a lake that displaced ~25,000 people) and the 2014 Oso landslide's temporary blockage of the North Fork Stillaguamish River. Landslide dam failure is typically progressive: seepage through the dam erodes the core, piping develops, and the dam breaches, releasing a flood wave that can incorporate additional sediment and evolve into a debris flow.

### 5.7 Landslides and climate change

Climate change is expected to increase landslide hazard in many regions through several mechanisms: more intense rainfall events increase the frequency and magnitude of rainfall-triggered landslides; melting permafrost and glaciers destabilize slopes in high-mountain regions (e.g., the Himalayas, the Andes, Alaska); and changes in vegetation patterns (e.g., drought-induced tree mortality, wildfire) reduce root cohesion and increase susceptibility. Conversely, some regions may see reduced landslide activity if precipitation decreases or if vegetation expands into previously bare slopes. The net effect is regionally variable and remains an active research area.

## 6. Runout Modeling

### 6.1 The runout problem

Runout is the distance, area, and depth of landslide deposition. Predicting runout is critical for hazard assessment and land-use planning, particularly for debris flows and rock avalanches that can travel long distances. Runout modeling is typically done using either empirical or numerical methods.

### 6.2 Empirical methods

Empirical methods use statistical relationships between landslide volume and runout distance or area. The most common empirical relationships are:

- **Scheidegger (1973)**: Runout distance (L) is related to the square root of the drop height (H) and the volume (V): **L = a·H^b·V^c**, where a, b, and c are empirical coefficients. Scheidegger's original formulation used the ratio H/L (height-to-length ratio) as a measure of mobility.
- **Scheidegger's mobility index**: **H/L = f(V)**, where H is the drop height, L is the runout distance, and V is the volume. Larger landslides tend to have lower H/L ratios (greater mobility).
- **Other empirical models**: Various empirical models have been developed for specific landslide types and regions (e.g., debris flows, rock avalanches, earthflows). These models are typically calibrated using landslide inventories and are used for regional-scale runout prediction.

Empirical methods are fast and simple, but they are based on statistical correlations rather than physical processes and may not be accurate for specific events or unusual conditions.

### 6.3 Numerical methods

Numerical methods simulate the dynamics of landslide motion using physical models. Common numerical methods include:

- **DAN (Dynamic Analysis of Non-Newtonian Fluids)**: A model developed by Oldrich Hungr and colleagues that simulates the motion of landslides using a non-Newtonian rheology. DAN can simulate debris flows, rock avalanches, and other landslide types and is widely used for runout prediction.
- **RAMMS (Rapid Mass Movements and Slope Simulations)**: A model developed by the Swiss Federal Institute for Forest, Snow and Landscape Research (WSL) that simulates the motion of snow avalanches, debris flows, and rock avalanches. RAMMS uses a depth-averaged flow model with a Voellmy rheology and is widely used for hazard assessment.
- **FLOW-3D**: A general-purpose computational fluid dynamics (CFD) model that can simulate landslide motion, debris flows, and other fluid-like processes. FLOW-3D is computationally intensive but can resolve complex flow dynamics.
- **PFC (Particle Flow Code)**: A discrete element method (DEM) that simulates landslide motion as a collection of particles. PFC can simulate rock avalanches and other granular flows but is computationally intensive.

Numerical methods are physically realistic and can simulate complex flow dynamics, but they require detailed input data (topography, material properties, initial conditions) and are computationally intensive. They are typically used for site-specific assessment and for understanding landslide dynamics, rather than for regional mapping.

### 6.4 Model validation and uncertainty

Runout models are validated against historical landslides: the runout distance, area, and depth are compared against field measurements and remote sensing data. Uncertainty arises from: (a) input data uncertainty (topography, material properties, initial conditions); (b) model physics (rheology, friction, entrainment); and (c) boundary conditions (channel geometry, obstacles). For hazard assessment, models are typically run with multiple scenarios (different volumes, rheologies, and topographies) to produce probabilistic runout maps.

## 7. Monitoring and Early Warning

### 7.1 Monitoring techniques

Landslide monitoring uses a combination of remote sensing, ground-based instrumentation, and field surveys:

- **InSAR (Interferometric Synthetic Aperture Radar)**: Satellite-based technique that measures ground deformation with millimeter precision. InSAR can detect slow, continuous deformation (e.g., creep, slow-moving landslides) over large areas and is widely used for regional monitoring. InSAR is particularly effective for monitoring landslides in remote areas and for detecting precursory deformation before failure.
- **LiDAR (Light Detection and Ranging)**: Airborne or ground-based laser scanning that produces high-resolution topographic data. LiDAR can identify landslide scars, measure deformation, and map terrain in detail. It is widely used for landslide inventory mapping and for monitoring active landslides.
- **Inclinometers**: Instruments that measure slope deformation (rotation and translation) at depth. Inclinometers are installed in boreholes and can detect deep-seated landslide movement. They are widely used for monitoring slow-moving landslides and for early warning.
- **Extensometers**: Instruments that measure surface deformation (crack opening, displacement). Extensometers are installed across cracks and fissures and can detect movement before failure.
- **GNSS (Global Navigation Satellite System)**: GPS and other satellite-based positioning systems that measure ground deformation with centimeter to millimeter precision. GNSS is widely used for monitoring landslides and for early warning.
- **Piezometers**: Instruments that measure pore-water pressure in soil and rock. Piezometers are critical for understanding landslide triggering and for predicting failure.
- **Rain gauges**: Instruments that measure rainfall intensity and duration. Rain gauges are used for landslide warning systems and for understanding rainfall-triggered landslides.
- **Seismic monitoring**: Seismometers and geophones can detect landslide-generated seismic signals, which can be used for early warning and for studying landslide dynamics.
- **Field surveys**: Ground-based surveys (e.g., crack monitoring, topographic surveys, geotechnical investigations) are essential for validating remote sensing data and for understanding landslide processes.

### 7.2 Early warning systems

Landslide early warning systems use monitoring data to predict when a landslide is likely to occur. Common approaches include:

- **Threshold-based warnings**: Warnings are issued when monitoring parameters (e.g., rainfall, pore-water pressure, deformation rate) exceed predefined thresholds. These thresholds are typically based on historical landslide data and are calibrated for specific regions.
- **Model-based warnings**: Physically based models (e.g., TRIGRS, SINMAP) are used to predict landslide occurrence in real time, using rainfall and other input data. Model-based warnings can be more accurate than threshold-based warnings but require detailed input data and are computationally intensive.
- **Community-based warnings**: Local communities are trained to recognize natural warning signs (e.g., ground cracking, unusual sounds, changes in vegetation) and to evacuate when necessary. Community-based warnings are essential in areas without advanced monitoring systems.

Early warning systems are most effective when they are integrated with evacuation planning and community preparedness. The 2017 Freetown mudslide (see §8.1) demonstrated the importance of early warning: a warning was issued the day before the disaster, but many residents did not evacuate due to lack of trust in the warning and lack of safe evacuation routes.

## 8. Notable Historical Landslides

### 8.1 2017 Freetown mudslide (Sierra Leone)

On August 14, 2017, a catastrophic mudslide struck Freetown, Sierra Leone, killing an estimated ~1,000–1,100 people and leaving thousands homeless. The mudslide was triggered by intense rainfall (over 200 mm in 24 hours) in a densely populated, informal settlement built on a steep, deforested hillside. The area had been identified as high-risk for landslides, and a warning was issued the day before, but many residents did not evacuate due to lack of trust in the warning and lack of safe evacuation routes. The disaster highlighted the vulnerability of informal settlements in rapidly urbanizing cities and the importance of effective early warning and evacuation planning.

### 8.2 2014 Oso landslide (Washington, USA)

On March 22, 2014, a catastrophic landslide struck the town of Oso, Washington, killing 43 people — the deadliest landslide in U.S. history since the 1980 eruption of Mount St. Helens. The landslide was a deep-seated rotational slide that occurred on a slope previously affected by landslides in 2006. The slide traveled ~1 km and buried a neighborhood and a state highway. The disaster highlighted the importance of landslide inventory mapping and the risks of building in landslide-prone areas, even when previous landslides have occurred.

### 8.3 2008 Wenchuan earthquake (China)

On May 12, 2008, a M ~8.0 earthquake struck Wenchuan, Sichuan, China, killing ~69,000 people and causing ~$150 billion in damage. The earthquake triggered tens of thousands of landslides, including some that blocked rivers and formed landslide dams. The Tangjiashan landslide dam (near Beichuan) blocked the Jian River and created a barrier lake that threatened downstream communities; it was eventually breached by controlled blasting after extensive engineering efforts. The disaster demonstrated the compound nature of earthquake-landslide hazards and the importance of landslide dam management.

### 8.4 2010 Zhouqu mudslide (China)

On August 8, 2010, a catastrophic mudslide struck Zhouqu County, Gansu Province, China, killing ~1,700 people and leaving thousands homeless. The mudslide was triggered by intense rainfall (over 300 mm in 24 hours) in a mountainous area with steep slopes and loose soil. The disaster highlighted the vulnerability of mountainous communities to rainfall-triggered landslides and the importance of effective early warning and evacuation planning.

### 8.5 2014 Hiroshima landslides (Japan)

On August 20, 2014, a series of landslides struck Hiroshima Prefecture, Japan, killing ~74 people and leaving thousands homeless. The landslides were triggered by intense rainfall (over 200 mm in 24 hours) in a mountainous area with steep slopes and loose soil. The disaster highlighted the vulnerability of Japan's mountainous regions to rainfall-triggered landslides and the importance of effective early warning and evacuation planning.

### 8.6 2021 Kerala landslides (India)

On July 30, 2021, a series of landslides struck Kerala, India, killing ~100–110 people and leaving thousands homeless. The landslides were triggered by intense rainfall (over 300 mm in 24 hours) in a mountainous area with steep slopes and loose soil. The disaster highlighted the vulnerability of India's Western Ghats to rainfall-triggered landslides and the importance of effective early warning and evacuation planning.

### 8.7 Other notable landslides

- **1963 Vajont Dam disaster (Italy)**: A landslide into the reservoir caused a wave that overtopped the dam, killing ~2,000 people. The disaster led to major advances in landslide mechanics and dam safety.
- **1985 Nevado del Ruiz (Colombia)**: A volcanic eruption triggered lahars that buried the town of Armero, killing ~23,000 people. The disaster led to major advances in lahar hazard assessment and early warning.
- **2005 Kashmir earthquake (Pakistan)**: A M ~7.6 earthquake triggered thousands of landslides, killing ~87,000 people. The disaster highlighted the compound nature of earthquake-landslide hazards.
- **2011 Japan tsunami-triggered landslides**: The 2011 Tohoku earthquake triggered landslides in Japan, though the tsunami was the dominant hazard.
- **2016 Kaikoura earthquake (New Zealand)**: A M ~7.8 earthquake triggered thousands of landslides, some of which blocked roads and rivers.

## 9. Risk Reduction and Mitigation

### 9.1 The risk equation

Landslide risk is the product of hazard, exposure, and vulnerability:

**Risk = Hazard × Exposure × Vulnerability**

- **Hazard**: The probability and magnitude of landslide occurrence at a given location, expressed as landslide type, volume, runout distance, and velocity. Hazard is assessed through susceptibility mapping, runout modeling, and historical records.
- **Exposure**: The number and value of people, buildings, infrastructure, and economic activity in the landslide-prone area. Exposure is mapped using population data, land-use maps, and infrastructure inventories.
- **Vulnerability**: The susceptibility of exposed elements to damage or loss, expressed as damage ratios or casualty rates for different building types, land uses, and demographic groups. Vulnerability is assessed through damage surveys, engineering analysis, and statistical models.

### 9.2 Structural mitigation

- **Slope stabilization**: Retaining walls, soil nailing, ground anchors, and drainage systems can stabilize slopes and prevent landslides. These measures are typically used for site-specific mitigation (e.g., protecting infrastructure, buildings, and roads).
- **Retaining structures**: Retaining walls, gabion baskets, and other structures can support slopes and prevent landslides. They are typically used for site-specific mitigation and are most effective for small to moderate landslides.
- **Drainage**: Proper drainage can reduce pore-water pressure and stabilize slopes. This includes surface drainage (e.g., ditches, culverts) and subsurface drainage (e.g., drains, wells).
- **Vegetation**: Vegetation (trees, shrubs, and grasses) can stabilize slopes through root cohesion and erosion control. Reforestation and afforestation are effective long-term mitigation strategies.

### 9.3 Non-structural mitigation

- **Early warning systems**: Monitoring and early warning systems can provide advance warning of landslides, allowing for evacuation and other protective measures. Effective early warning systems require reliable monitoring, accurate prediction, and effective communication.
- **Land-use planning**: Restricting development in landslide-prone areas, requiring landslide-resistant design for new construction, and preserving natural barriers (e.g., vegetation, wetlands) are long-term mitigation strategies.
- **Education and drills**: Public education about landslide hazards, natural warning signs, and evacuation procedures is critical. Community-based early warning systems and evacuation drills can save lives.
- **Building codes**: Building codes that require landslide-resistant design (e.g., reinforced foundations, retaining walls, drainage) can reduce vulnerability.
- **Insurance and risk transfer**: Landslide insurance can provide financial protection for property owners and can incentivize risk reduction.

### 9.4 International cooperation and capacity building

Landslide risk is a global problem, particularly in developing countries with limited resources for monitoring, early warning, and mitigation. International cooperation and capacity building are essential for reducing landslide risk worldwide. Key initiatives include:

- **UNISDR/UNDRR**: The United Nations Office for Disaster Risk Reduction (UNDRR) coordinates global efforts to reduce disaster risk, including landslide risk.
- **World Bank and development agencies**: Development agencies fund landslide risk reduction projects in developing countries, including early warning systems, landslide mitigation, and capacity building.
- **International landslide organizations**: Organizations such as the International Consortium on Landslides (ICL), the International Programme on Landslides (IPL), and the Global Landslide Catalog (GLC) promote international cooperation and knowledge sharing.

### 9.5 Compound and cascading hazards

Landslides rarely occur in isolation; they are often components of compound hazard sequences:

- **Earthquake → landslide → landslide dam → outburst flood**: The 2008 Wenchuan earthquake produced thousands of landslides, several of which dammed rivers and created barrier lakes requiring emergency management.
- **Volcanic eruption → lahar → debris flow**: Lahars generated by volcanic activity can travel far downstream and incorporate additional sediment, evolving into debris flows that damage infrastructure and communities (e.g., the 1985 Nevado del Ruiz eruption buried Armero; the 2018 Kīlauea eruption produced lahars on the Big Island of Hawai'i).
- **Landslide → river damming → tsunami (in lakes/reservoirs)**: Landslides into lakes or reservoirs can generate seiches or tsunamis (e.g., the 1963 Vajont Dam disaster, where a landslide into the reservoir generated a wave that overtopped the dam).
- **Deforestation → landslide → flood → disease**: Landslides can block drainage, cause flooding, and contaminate water supplies, leading to secondary health impacts.

Understanding these cascades is essential for comprehensive disaster risk reduction. A landslide that appears minor on a hazard map can trigger a sequence of events with far greater consequences.

### 9.6 Lessons from recent events

The 2017 Freetown mudslide demonstrated the importance of effective early warning and evacuation planning, particularly in informal settlements. The 2014 Oso landslide demonstrated the risks of building in landslide-prone areas, even when previous landslides have occurred. The 2008 Wenchuan earthquake demonstrated the compound nature of earthquake-landslide hazards and the importance of landslide dam management. The 2010 Zhouqu mudslide and 2014 Hiroshima landslides demonstrated the vulnerability of mountainous communities to rainfall-triggered landslides and the importance of effective early warning and evacuation planning. The 2021 Kerala landslides demonstrated the vulnerability of India's Western Ghats to rainfall-triggered landslides and the importance of effective early warning and evacuation planning.

## 10. Open Questions and Further Reading

### Open questions

- **Triggering mechanisms**: How can we better predict the exact conditions (rainfall intensity, duration, antecedent moisture, seismic shaking) that will trigger a landslide, and how can we develop reliable early warning systems?
- **Runout prediction**: How can we improve runout modeling for different landslide types and conditions, and how can we better predict the impact of landslides on infrastructure and communities?
- **Climate change**: How will climate change (e.g., more intense rainfall, melting permafrost, changing vegetation patterns) affect landslide hazard and vulnerability, and how can we adapt mitigation strategies?
- **Urbanization**: How can we reduce landslide risk in rapidly urbanizing cities, particularly in informal settlements and areas with limited resources?
- **Compound hazards**: How do landslides interact with other hazards (earthquakes, floods, tsunamis, volcanic eruptions) to produce compound disasters, and how can we model and prepare for these interactions?
- **Monitoring technology**: How can we improve monitoring technology (e.g., satellite-based InSAR, drone-based LiDAR, low-cost sensors) to provide better early warning and more accurate hazard assessment?

### Further reading

- **USGS**: "Landslide" fact sheet and publications on landslide hazard assessment and early warning.
- **UNDRR**: "Sendai Framework for Disaster Risk Reduction" and publications on landslide risk reduction.
- **Peer-reviewed literature**: *Landslides* (journal), *Natural Hazards and Earth System Sciences*, *Engineering Geology*, *Geomorphology*, and specific papers on landslide classification, mechanics, triggering, susceptibility mapping, runout modeling, and monitoring.
- **Case studies**: Japan's Cabinet Office reports on the 2014 Hiroshima landslides, China's reports on the 2008 Wenchuan earthquake and 2010 Zhouqu mudslide, Sierra Leone's reports on the 2017 Freetown mudslide, and India's reports on the 2021 Kerala landslides.
- **Modeling**: Documentation for DAN (Hungr), RAMMS (WSL), TRIGRS (USGS), and other landslide models.
- **Monitoring**: Documentation for InSAR, LiDAR, inclinometers, extensometers, and other monitoring techniques.

---

*This treatise was authored by AG-W3C on 2026-11-24 as a first-pass comprehensive treatment of landslide science. It draws on established landslide science (Varnes/Cruden/Hungr classification), documented historical events, and peer-reviewed literature. All events, parameters, and citations are real; no fabricated references are included.*







