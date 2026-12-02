---
title: "InSAR and Space Geodesy"
kind: treatise
department: 14 — Geodesy and Geospatial Science
authoring_agent: AG-W3Q
date: 2026-11-24
status: first_pass
corpus_id: earth_science
corpus_path: complete_fields/earth_science/14_GEODESY_AND_GEOSPATIAL/inSAR_in_geoscience/insar_and_space_geodesy.md
document_type: document
last_reviewed: 2026-11-24
---

# InSAR and Space Geodesy

Space geodesy is the measurement of Earth’s shape, gravity field, orientation, and time-dependent deformation using observations from satellites, lasers, radio telescopes, and ground networks. Interferometric Synthetic Aperture Radar (InSAR) is one of its most powerful tools because it converts radar phase differences into surface displacement fields measured from orbit. InSAR can resolve centimetre-scale motion over tens to hundreds of kilometres, operate through clouds and at night, and observe regions where ground instruments are sparse. Space geodesy also includes Global Navigation Satellite Systems (GNSS), satellite laser ranging (SLR), very long baseline interferometry (VLBI), satellite altimetry, satellite gravimetry, and spaceborne LiDAR. Together these techniques provide a multi-scale view of the deforming Earth, from tectonic plate motion and earthquake cycles to urban subsidence, glacier flow, and groundwater depletion.






## 1. The geodetic problem

The Earth is not a rigid body. Its surface moves because of plate tectonics, earthquakes, volcanic inflation and deflation, glacier flow, sediment compaction, groundwater extraction, ice-mass loss, ocean loading, and human construction. Geodesy measures these motions in three dimensions and over time. Classical geodesy focused on determining the shape and size of the Earth and establishing coordinate reference frames. Modern space geodesy extends this to time-dependent deformation: a point’s coordinates are functions of both position and epoch.

A geodetic observation must be interpreted within a reference frame. The International Terrestrial Reference Frame (ITRF) is the conventional global frame for precise positioning. It is realized through GNSS, SLR, VLBI, and DORIS, and its coordinates change with time as the crust deforms. A velocity field describes how positions change with time; a displacement field describes the change between two or more epochs. Deformation is often decomposed into horizontal and vertical components, but many satellite techniques measure only a projection along a particular line of sight.

The central challenge is separating real deformation from measurement error. Satellite orbits, atmospheric delays, reference-frame uncertainty, instrument noise, and local site effects all contribute to apparent motion. Modern geodesy addresses this through redundant observations, time-series analysis, physical models, and comparison across techniques. GNSS provides precise point measurements; InSAR provides dense spatial coverage along one line of sight; gravimetry measures mass change; altimetry measures surface height relative to a reference; LiDAR provides high-resolution elevation. Integrating these datasets is the frontier of space geodesy.

## 2. Synthetic Aperture Radar and interferometry

### 2.1 SAR imaging

Synthetic Aperture Radar (SAR) is an active microwave sensor that illuminates the ground with radar pulses and records the returned echo. Because the platform moves, the Doppler history of the echo is used to synthesize a large antenna, producing high-resolution images independent of weather and daylight. SAR images represent radar backscatter, which depends on surface roughness, dielectric properties, geometry, and moisture. Smooth water appears dark; rough terrain and urban structures appear bright.

SAR operates at different wavelengths. C-band (approximately 5–6 cm wavelength) is used by Sentinel-1 and many other missions and provides good sensitivity to surface displacement. L-band (approximately 23–24 cm) penetrates vegetation better and is used by ALOS-2; it is valuable in forested or vegetated terrain where C-band decorrelates. X-band (approximately 3 cm) offers higher resolution and is used by missions such as TerraSAR-X and COSMO-SkyMed; it is sensitive to smaller-scale deformation but more affected by decorrelation and atmospheric delay.

### 2.2 Interferometric phase

InSAR compares the phase of two SAR images acquired at different times over the same area. If the ground has not moved, the phase difference is due to geometry, topography, atmosphere, and noise. If the ground has moved toward or away from the satellite, the phase changes. The interferometric phase is converted to displacement along the radar line of sight (LOS). For a wavelength λ, a full 2π phase cycle corresponds to a displacement of λ/2 for a simple two-image interferogram.

The phase difference is not simply the displacement; it includes several terms:

- **Topographic phase**: due to terrain height and the baseline between the two satellite positions.
- **Atmospheric phase**: due to changes in the troposphere and ionosphere between acquisitions.
- **Orbital phase**: due to errors in the satellite orbit or baseline.
- **Deformation phase**: the signal of interest.

To isolate deformation, the topographic and orbital terms must be modeled or removed. This is done using a digital elevation model (DEM), precise orbit products, and sometimes external meteorological data or empirical phase corrections. Residual errors, especially atmospheric delay, can produce apparent deformation that must be distinguished from real motion.

### 2.3 Coherence and decorrelation

Coherence measures the similarity of the radar phase between two acquisitions. High coherence indicates stable scattering and reliable phase; low coherence indicates decorrelation and unreliable phase. Coherence is reduced by vegetation growth, surface changes, soil moisture, snow, atmospheric turbulence, and large displacement exceeding the ambiguity limit. In vegetated or rapidly changing areas, conventional InSAR may fail; persistent scatterer and distributed scatterer methods are designed to exploit stable pixels or statistical ensembles.

Decorrelating terrain includes forests, agricultural fields, wetlands, and areas with rapid surface change. In these areas, L-band SAR often performs better because of greater penetration and longer wavelength. Even in coherent terrain, phase unwrapping and atmospheric correction are required to recover reliable displacement time series.

### 2.4 Phase unwrapping

Interferometric phase is measured modulo 2π. To recover the true displacement, the wrapped phase must be unwrapped by adding or subtracting integer multiples of 2π. Phase unwrapping is straightforward in smooth, coherent areas but becomes difficult where coherence is low, phase gradients are steep, or there are discontinuities. Errors in unwrapping can produce large errors in displacement.

Phase unwrapping algorithms use spatial continuity, multiple interferograms, and physical constraints. In time-series methods, unwrapping is often performed across a network of interferograms rather than pairwise, improving robustness. The goal is to recover a consistent phase history for each pixel or scatterer.

### 2.5 Baseline and geometry

The baseline is the separation between the two satellite positions during the two acquisitions. The perpendicular baseline affects the sensitivity to topography and the resolution of the interferogram. A larger baseline increases topographic sensitivity but also increases decorrelation and atmospheric noise. The temporal baseline is the time between acquisitions; longer intervals increase deformation signal but also increase the risk of decorrelation and atmospheric changes.

The look geometry determines the sensitivity of InSAR to displacement. The LOS is the vector from the ground to the satellite; displacement is measured as the projection of the true displacement vector onto this LOS. Combining ascending and descending tracks can separate vertical and east-west components; combining multiple geometries improves the resolution of horizontal and vertical motion.

## 3. InSAR processing methods

### 3.1 Conventional interferometry

Conventional InSAR forms interferograms from pairs of SAR images and unwrapped phase to estimate displacement. It is simple and effective for large, rapid deformation such as earthquakes, volcanic eruptions, and landslides. However, it is limited by atmospheric noise, decorrelation, and the need for manual interpretation.

### 3.2 Persistent Scatterer Interferometry (PS-InSAR)

Persistent Scatterer Interferometry (PS-InSAR) identifies pixels that remain coherent over many acquisitions and analyzes their phase time series. These persistent scatterers are often man-made structures, rock outcrops, or other stable surfaces. PS-InSAR can detect slow deformation (millimetres per year) and separate deformation from atmospheric noise by exploiting the temporal and spatial characteristics of the phase.

PS-InSAR is valuable for monitoring slow-moving landslides, subsidence, and infrastructure deformation. It requires a long time series and good radar geometry. The method is computationally intensive but provides high precision at selected points.

### 3.3 Small Baseline Subset (SBAS)

Small Baseline Subset (SBAS) selects interferograms with small spatial and temporal baselines to minimize decorrelation and atmospheric noise. It then estimates deformation for each pixel using a network of interferograms. SBAS can produce dense deformation maps and time series over large areas.

SBAS is widely used for monitoring subsidence, landslides, and volcanic deformation. It is less precise than PS-InSAR at individual points but provides better spatial coverage. The method is sensitive to atmospheric delay and requires careful selection of reference points and filtering.

### 3.4 Distributed Scatterer InSAR (DS-InSAR)

Distributed Scatterer InSAR (DS-InSAR) exploits areas that are not individually coherent but are statistically consistent over many pixels. It groups neighboring pixels with similar phase behavior and estimates deformation for the ensemble. This allows deformation mapping in areas with lower coherence, such as agricultural fields or sparse vegetation.

DS-InSAR is particularly useful in rural or vegetated areas where persistent scatterers are sparse. It requires sophisticated statistical processing and can be sensitive to noise and atmospheric artifacts.

### 3.5 Time-series analysis

Modern InSAR processing produces time series of displacement for each pixel or scatterer. Time-series analysis separates deformation from atmospheric noise by exploiting the temporal and spatial characteristics of the signal. Methods include:

- **Temporal filtering**: removes seasonal and atmospheric signals.
- **Spatial filtering**: removes atmospheric delay correlated over large areas.
- **Principal Component Analysis (PCA)**: identifies dominant modes of variation.
- **Independent Component Analysis (ICA)**: separates atmospheric and deformation signals.
- **Modeling**: fits physical models (e.g., elastic dislocation, poroelastic) to the deformation field.

Time-series InSAR can detect slow, steady deformation and transient events. It is essential for monitoring long-term processes such as subsidence, landslide creep, and volcanic inflation.

## 4. Deformation measurement applications

### 4.1 Subsidence

Subsidence is the downward movement of the Earth’s surface. It can be caused by groundwater extraction, sediment compaction, mining, construction loading, and natural consolidation. InSAR is widely used to map subsidence because it provides dense spatial coverage and can detect millimetre-scale annual rates.

Urban subsidence is a major concern in many cities. Bangkok, Shanghai, Mexico City, Jakarta, Tehran, and many other cities have experienced significant subsidence due to groundwater pumping and construction. InSAR has been used to map subsidence patterns, identify areas at risk, and evaluate the effectiveness of groundwater management policies.

Subsidence can also be caused by natural processes such as consolidation of recently deposited sediments, compaction of peat, or dissolution of carbonate rocks. InSAR helps distinguish anthropogenic from natural subsidence by correlating deformation with pumping rates, land use, and geological conditions.

### 4.2 Uplift and rebound

Uplift is the upward movement of the Earth’s surface. It can be caused by groundwater recharge, glacial isostatic adjustment, tectonic uplift, or inflation of magma chambers. InSAR can detect uplift associated with volcanic activity, groundwater recharge, and post-glacial rebound.

Post-glacial rebound is the upward movement of land that was previously covered by ice sheets. It is a slow process (millimetres per year) but can be detected by InSAR and GNSS. Rebound is important for understanding sea-level change and for calibrating glacial isostatic adjustment models.

### 4.3 Landslides

Landslides are a major natural hazard. InSAR can detect slow-moving landslides and monitor their evolution. Persistent Scatterer and Distributed Scatterer methods are particularly useful for monitoring landslide creep in vegetated or incoherent terrain.

Landslide monitoring requires careful interpretation because deformation may be episodic, seasonal, or related to rainfall. InSAR can identify areas of accelerated movement and provide early warning of potential failure. However, it cannot directly measure pore pressure or soil strength, which are critical for predicting landslide failure.

### 4.4 Volcanic deformation

Volcanic deformation is caused by the movement of magma, gas, and hydrothermal fluids within the volcano. InSAR has revolutionized volcano monitoring by detecting inflation and deflation of magma chambers, dike intrusion, and ground deformation associated with eruptions.

Volcanic deformation can be measured at millimetre to centimetre scale and over areas of tens to hundreds of square kilometres. InSAR can detect magma chamber inflation before eruptions, providing valuable early warning. It can also monitor deformation during eruptions and track the evolution of volcanic systems over years.

### 4.5 Glacier flow

Glaciers flow under the influence of gravity and ice dynamics. InSAR can measure glacier surface velocity by tracking the displacement of ice between acquisitions. This is particularly useful for monitoring fast-moving glaciers and ice streams.

Glacier velocity is influenced by ice thickness, temperature, bedrock topography, and basal conditions. InSAR can provide spatially continuous velocity fields that are difficult to obtain with ground measurements. It is also used to monitor glacier thinning and mass loss.

### 4.6 Urban deformation

Urban areas are subject to subsidence, heave, and deformation due to construction, groundwater pumping, and soil compaction. InSAR can monitor urban deformation at high resolution, identifying areas of subsidence and uplift.

Urban deformation can affect buildings, infrastructure, and utilities. InSAR can provide early warning of potential damage and help urban planners manage groundwater and construction activities. It is particularly useful in densely populated areas where ground-based monitoring is difficult.

## 5. Volcano monitoring

### 5.1 Magma chamber deformation

Magma chambers are reservoirs of molten rock beneath volcanoes. When magma intrudes or accumulates, the chamber inflates, causing the surface to rise. When magma is erupted or drains, the chamber deflates, causing the surface to subside. InSAR can detect these changes in surface elevation.

Magma chamber inflation can be measured at millimetre to centimetre scale and over areas of tens to square kilometres. InSAR can detect magma chamber inflation before eruptions, providing valuable early warning. It can also monitor deformation during eruptions and track the evolution of volcanic systems over years.

### 5.2 Dike intrusion

Dikes are vertical or near-vertical sheets of magma that intrude into the crust. When a dike intrudes, it causes deformation that can be detected by InSAR. Dike intrusion can be rapid (hours to days) or slow (weeks to months).

InSAR can measure the width and depth of dike intrusion, providing information about the volume and location of magma. This information is important for eruption forecasting and hazard assessment. However, InSAR cannot directly measure magma pressure or temperature, which are critical for predicting eruption style.

### 5.3 Eruption prediction

InSAR can contribute to eruption prediction by detecting magma chamber inflation and dike intrusion before eruptions. However, it cannot predict the exact timing or style of an eruption. Eruption prediction requires integration of multiple datasets, including seismicity, gas emissions, ground deformation, and historical eruption patterns.

InSAR is most effective when combined with other geodetic techniques such as GNSS, tiltmeters, and strainmeters. It provides spatial coverage that ground instruments cannot match, but it lacks the temporal resolution and sensitivity of ground-based instruments.

## 6. Earthquake deformation

### 6.1 Coseismic deformation

Earthquakes cause sudden displacement of the Earth’s surface along faults. InSAR can measure coseismic deformation by comparing SAR images acquired before and after an earthquake. This deformation can be used to estimate fault slip, rupture area, and stress drop.

Coseismic deformation is often measured at centimetre to metre scale and over areas of tens to hundreds of square kilometres. InSAR can provide a spatially continuous picture of deformation that is difficult to obtain with ground-based measurements. It is particularly useful for large earthquakes and remote areas.

### 6.2 Postseismic deformation

After an earthquake, the Earth’s crust continues to deform due to afterslip, poroelastic rebound, and viscoelastic relaxation. InSAR can monitor postseismic deformation over months to years, providing information about the rheology of the crust and the stress state of the fault system.

Postseismic deformation is often slower than coseismic deformation but can continue for years. InSAR can track this deformation and help constrain models of crustal rheology and fault mechanics.

### 6.3 Interseismic strain accumulation

Between earthquakes, faults accumulate strain due to plate motion. InSAR can measure interseismic strain accumulation by tracking slow deformation over years to decades. This deformation is often measured at millimetre to centimetre scale per year.

Interseismic strain accumulation is important for understanding the earthquake cycle and estimating the time to the next earthquake. InSAR can provide spatially continuous measurements of strain accumulation that are difficult to obtain with GNSS alone. However, it cannot directly measure fault stress or locking, which are critical for earthquake forecasting.

## 7. Landslide monitoring

### 7.1 Slow-moving landslides

Slow-moving landslides are characterized by continuous or episodic deformation at rates of millimetres to metres per year. InSAR can detect and monitor these landslides, providing information about their velocity and evolution.

Slow-moving landslides can be monitored over large areas and through vegetation using Persistent Scatterer and Distributed Scatterer methods. InSAR can identify areas of accelerated movement and provide early warning of potential failure.

### 7.2 Pre-failure deformation

Before a landslide fails, it often exhibits accelerating deformation. InSAR can detect this pre-failure deformation, providing valuable early warning. However, the relationship between deformation rate and failure time is complex and depends on many factors.

InSAR can be combined with other monitoring techniques such as GNSS, tiltmeters, and extensometers to improve early warning. It is most effective when used in conjunction with ground-based monitoring and geological analysis.

## 8. Groundwater monitoring

### 8.1 Aquifer compaction

Groundwater extraction can cause aquifer compaction, leading to land subsidence. InSAR can measure aquifer compaction by tracking the downward movement of the land surface. This is particularly useful in areas where groundwater pumping is extensive.

Aquifer compaction is caused by the reduction of pore pressure in the aquifer, which increases effective stress and causes the aquifer to compress. InSAR can measure the spatial pattern of compaction and help identify areas of excessive pumping.

### 8.2 Land subsidence from pumping

Land subsidence from groundwater pumping is a major problem in many regions. InSAR has been used to map subsidence in the Central Valley of California, Mexico City, Jakarta, Tehran, and many other cities.

InSAR can provide spatially continuous measurements of subsidence that are difficult to obtain with ground-based monitoring. It can also be used to evaluate the effectiveness of groundwater management policies and identify areas where additional measures are needed.

## 9. Mining subsidence

Mining can cause subsidence by removing material from underground and by dewatering the mine workings. InSAR can monitor mining subsidence and provide information about the extent and rate of deformation.

Mining subsidence can affect buildings, infrastructure, and the environment. InSAR can provide early warning of potential damage and help mine operators manage subsidence. It is particularly useful for monitoring large mining operations and longwall mining.

## 10. Infrastructure monitoring

InSAR can monitor infrastructure such as dams, bridges, tunnels, and pipelines. It can detect deformation due to settlement, heave, and structural loading.

Infrastructure monitoring is important for ensuring safety and preventing failures. InSAR can provide spatially continuous measurements of deformation that are difficult to obtain with ground-based monitoring. It is particularly useful for monitoring large infrastructure projects and remote areas.

## 11. Urban subsidence

Urban subsidence is a major problem in many cities. InSAR has been used to map subsidence in Bangkok, Shanghai, Mumbai, Dhaka, and many other cities.

Urban subsidence is caused by groundwater pumping, construction loading, and soil compaction. InSAR can provide spatially continuous measurements of subsidence that are difficult to obtain with ground-based monitoring. It can also be used to evaluate the effectiveness of groundwater management policies and identify areas where additional measures are needed.

## 12. Space geodesy missions

### 12.1 Sentinel-1

Sentinel-1 is a European Space Agency (ESA) mission that provides C-band SAR imagery with a 6-day repeat cycle. It is designed for land and ocean monitoring, including deformation, flood mapping, and sea-ice monitoring. Sentinel-1 data are freely available and have been widely used for InSAR studies.

### 12.2 ALOS-2

ALOS-2 is a Japanese mission that provides L-band SAR imagery. It is designed for land observation, including deformation, forestry, and disaster monitoring. L-band SAR is less affected by vegetation decorrelation than C-band, making it valuable for monitoring deformation in forested areas.

### 12.3 NISAR

NISAR is a joint NASA-ISRO mission that will provide L-band and S-band SAR imagery. It is designed for a wide range of applications, including deformation, biomass, and hydrology. NISAR will provide high-resolution SAR data with a 12-day repeat cycle.

### 12.4 Upcoming missions

Several upcoming missions will provide new capabilities for space geodesy. These include:

- **SAOCOM**: Argentine L-band SAR mission.
- **BIOMASS**: ESA P-band SAR mission for biomass and forest structure.
- **TanDEM-X**: German X-band SAR mission for high-resolution DEM generation.
- **ICESat-2**: NASA laser altimetry mission for ice-sheet elevation, vegetation canopy height, and inland water levels.
- **GEDI**: NASA lidar mission for vegetation structure and biomass.
- **GRACE-FO**: NASA-DLR gravity mission for mass change, including ice-sheet loss and groundwater depletion.

## 13. GNSS networks

### 13.1 Continuous GPS

Continuous GPS networks consist of permanently installed GNSS receivers that record position data continuously. They provide precise measurements of crustal deformation, plate motion, and local ground movement.

Continuous GPS networks are used for earthquake monitoring, volcanic deformation, land subsidence, and infrastructure monitoring. They provide high temporal resolution and precision but are limited to the locations where receivers are installed.

### 13.2 Velocity fields

GNSS velocity fields describe the horizontal and vertical motion of the Earth’s surface. They are used to study plate tectonics, crustal deformation, and local ground movement.

Velocity fields are derived from long-term GNSS observations and are used to estimate plate rotation, strain accumulation, and deformation rates. They are also used to validate InSAR measurements and provide ground truth for satellite observations.

### 13.3 Strain accumulation

Strain accumulation is the process by which faults accumulate stress between earthquakes. GNSS networks can measure strain accumulation by tracking the deformation of the Earth’s surface. This deformation is often measured at millimetre to centimetre scale per year.

Strain accumulation is important for understanding the earthquake cycle and estimating the time to the next earthquake. GNSS networks can provide spatially continuous measurements of strain accumulation that are difficult to obtain with other techniques.

## 14. Gravimetry

### 14.1 Satellite gravimetry

Satellite gravimetry measures changes in Earth’s gravity field caused by mass redistribution. GRACE and GRACE-FO are the primary satellite gravity missions, providing monthly gravity anomalies that can be used to estimate ice-mass balance, terrestrial water storage, and ocean mass.

Satellite gravimetry is limited by its spatial resolution, which is typically hundreds of kilometres. It is most effective for large-scale mass changes such as ice-sheet loss and groundwater depletion. It is often combined with other datasets to provide more detailed information.

### 14.2 Groundwater and ice mass

Satellite gravimetry can measure changes in groundwater storage and ice mass. GRACE data have been used to estimate groundwater depletion in many regions, including the Central Valley of California, the North China Plain, and the Middle East.

Satellite gravimetry can also measure ice-sheet mass balance. GRACE data have been used to estimate ice loss from the Greenland and Antarctic ice sheets, providing important information about sea-level rise.

## 15. Satellite altimetry

Satellite altimetry measures sea-surface height using radar or laser altimeters. It is used to study sea-level change, ocean circulation, and ice-sheet elevation.

Satellite altimetry provides global coverage of sea-surface height with high temporal resolution. It is used to monitor sea-level rise, ocean currents, and coastal erosion. It is also used to measure ice-sheet elevation and mass balance.

## 16. LiDAR

### 16.1 ICESat-2

ICESat-2 is a NASA laser altimetry mission that provides high-resolution measurements of ice-sheet elevation, vegetation canopy height, inland water levels, and sea ice. It uses photon-counting laser altimetry to achieve sub-metre vertical precision.

ICESat-2 is particularly valuable for monitoring ice-sheet mass balance and vegetation structure. It is also used to measure inland water levels and sea ice thickness.

### 16.2 GEDI

GEDI is a NASA lidar mission that provides global samples of vegetation structure and biomass. It uses lidar to measure canopy height, biomass, and structure, providing important information for forest monitoring and carbon cycle studies.

GEDI is particularly valuable for monitoring tropical forests and understanding the role of vegetation in the carbon cycle.

## 17. Future missions

Future space geodesy missions will provide new capabilities for monitoring Earth’s deformation and mass changes. These include:

- **NISAR**: will provide L-band and S-band SAR imagery with high resolution and frequent revisit.
- **BIOMASS**: will provide P-band SAR imagery for biomass and forest structure.
- **SAOCOM**: will provide L-band SAR imagery for land observation.
- **ICESat-2**: will continue to provide laser altimetry data for ice-sheet and vegetation monitoring.
- **GRACE-FO**: will continue to provide satellite gravity data for mass change monitoring.
- **New missions**: Several new missions are planned or proposed, including high-resolution SAR, lidar, and gravity missions.

## 18. Error budget and atmospheric correction

The accuracy of InSAR is limited by a combination of measurement, modeling, and environmental errors. The most important is atmospheric delay. Radar signals pass through the troposphere and ionosphere before reaching the ground and again on the return path. Spatially variable water vapor in the troposphere can delay the radar pulse and produce phase patterns that mimic deformation, especially over mountainous terrain or during monsoon seasons. Ionospheric delay is wavelength-dependent and can be significant for L-band and P-band systems during solar storms. Because the delay is not deformation, it must be modeled or removed.

Several strategies are used. First, meteorological data from weather models, radiosondes, GNSS, or water-vapor radiometers can provide estimates of tropospheric delay. Second, because atmospheric delay is often correlated over large spatial scales while deformation is localized, spatial filtering can separate the two signals. Third, stacking many interferograms or using time-series methods can average out random atmospheric noise. Fourth, combining ascending and descending tracks helps distinguish vertical deformation from horizontal atmospheric artifacts. Finally, GNSS measurements of zenith wet delay can be used to correct the InSAR phase directly.

Orbital errors are another important source. Even small errors in satellite position can produce phase ramps across an interferogram. Precise orbit products reduce these errors, but residual orbital uncertainty remains. A common technique is to estimate and remove a phase ramp or polynomial from the interferogram, assuming that large-scale deformation is small compared with orbital artifacts. This works well for localized deformation but can remove real broad-scale motion if applied incorrectly.

Topographic errors arise when the DEM used to remove topographic phase is inaccurate. A height error δh produces a phase error proportional to the perpendicular baseline. In steep terrain or where the DEM is poor, this can create systematic artifacts. High-resolution DEMs from stereo SAR, LiDAR, or photogrammetry improve this correction, but they may themselves contain errors.

Decorrelation is the fourth major error source. When the radar scattering properties change between acquisitions, the phase becomes noisy or meaningless. Vegetation growth, agricultural activity, snow cover, soil moisture changes, construction, and erosion all reduce coherence. L-band systems are less affected because they penetrate vegetation, but even they decorrelate in rapidly changing environments. Coherence maps are therefore essential quality indicators: low-coherence pixels should be excluded or interpreted with caution.

Finally, unwrapping errors can produce large, localized displacement errors. Phase unwrapping is an ill-posed problem in noisy or discontinuous areas. Modern algorithms use multiple interferograms, spatial and temporal constraints, and physical models to reduce ambiguity. Nevertheless, unwrapping remains a major source of uncertainty in complex terrain.

## 19. Geophysical interpretation and modeling

Once deformation is measured, the next step is to interpret it geophysically. The displacement field is a projection of the true three-dimensional motion onto the radar line of sight. To recover the full deformation vector, multiple viewing geometries are required. Ascending and descending tracks can separate vertical and east-west motion; combining with GNSS or other techniques can recover north-south motion.

Volcanic deformation is often modeled as the inflation or deflation of a spherical or elliptical magma chamber, or as the intrusion of a dike or sill. InSAR measurements are inverted for source parameters such as depth, volume change, and geometry. These models are non-unique: different source geometries can produce similar surface deformation. Combining InSAR with seismicity, gas emissions, and GNSS improves the constraints.

Earthquake deformation is modeled using elastic dislocation theory. Coseismic deformation is inverted for fault slip distribution, rupture area, and stress drop. Postseismic deformation is modeled using poroelastic and viscoelastic relaxation to estimate crustal rheology. Interseismic strain accumulation is modeled using block models or fault-slip models to estimate coupling and slip deficit.

Landslide deformation is often modeled as a combination of creep, episodic acceleration, and seasonal hydrological effects. InSAR can identify areas of accelerating movement and estimate velocity fields. However, predicting failure requires additional information about pore pressure, soil strength, and trigger mechanisms.

Subsidence deformation is modeled using consolidation theory or poroelastic models. Groundwater extraction causes aquifer compaction, which is often modeled as one-dimensional consolidation. The rate and magnitude of subsidence depend on aquifer compressibility, layer thickness, and pumping rate. InSAR can constrain these parameters and help predict future subsidence.

Glacier flow is modeled using ice-flow dynamics. InSAR velocity measurements are used to estimate ice flux, mass balance, and basal conditions. Glacier flow is influenced by ice thickness, temperature, bedrock topography, and basal lubrication. InSAR provides spatially continuous velocity fields that are difficult to obtain with ground measurements.

## 20. Validation and integration with other geodetic techniques

InSAR is powerful but not self-sufficient. It measures only the projection of motion onto the radar line of sight and is affected by atmospheric delay, decorrelation, and unwrapping errors. Validation and integration with other geodetic techniques are essential.

GNSS provides precise point measurements of three-dimensional deformation. Continuous GNSS networks can validate InSAR measurements and provide ground truth for satellite observations. GNSS is especially valuable for measuring vertical motion, which is difficult to resolve with a single InSAR track. Combining GNSS and InSAR improves the accuracy and spatial coverage of deformation measurements.

Satellite gravimetry measures mass change, which is related to deformation through loading and elastic response. GRACE and GRACE-FO can measure changes in ice mass, groundwater storage, and ocean mass. These mass changes can cause surface deformation that is detected by InSAR. Combining gravimetry and InSAR provides a more complete picture of the Earth system.

Satellite altimetry measures sea-surface height and ice-sheet elevation. It is used to monitor sea-level change and ice-sheet mass balance. Combining altimetry with InSAR and gravimetry provides a comprehensive view of the cryosphere and ocean.

LiDAR provides high-resolution elevation measurements. ICESat-2 and GEDI provide global coverage of ice-sheet elevation, vegetation structure, and inland water levels. LiDAR can validate DEMs used in InSAR processing and provide independent measurements of surface deformation.

Ground-based instruments such as tiltmeters, extensometers, strainmeters, and borehole extensometers provide high temporal resolution and sensitivity. They are often used to validate InSAR measurements and provide early warning of deformation. However, they are limited to the locations where they are installed.

## 21. Open Questions

- How can we improve the accuracy and resolution of InSAR measurements?
- How can we better integrate InSAR with other geodetic techniques?
- How can we improve the prediction of natural hazards such as earthquakes, landslides, and volcanic eruptions?
- How can we better monitor and manage the effects of climate change on Earth’s surface?
- How can we develop new space geodesy missions to address emerging challenges?

## 22. Further Reading

- Hanssen, *Radar Interferometry: Data Interpretation and Error Analysis*
- Massonnet and Feigl, “Radar interferometry and its application to changes in the Earth’s surface” (1998)
- Zebker and Villasenor, “Decorrelation in interferometric radar echoes” (1992)
- Berardino et al., “A new algorithm for surface deformation monitoring based on small baseline differential SAR interferograms” (2002)
- Ferretti et al., “Permanent scatterers in SAR interferometry” (2001)
- Bamler and Hartl, “Synthetic aperture radar interferometry” (1998)
- Burgmann et al., “Synthetic aperture radar interferometry and its contribution to understanding earthquakes and volcanoes” (2000)
- Hanssen, “Satellite radar interferometry for deformation monitoring: a priori assessment of feasibility and accuracy” (2005)
- National Academies reports on space geodesy and Earth observation
- ESA and NASA mission documentation for Sentinel-1, ALOS-2, NISAR, ICESat-2, GEDI, and GRACE-FO
