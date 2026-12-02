---
id: idc-007
title: "Geographic Information Systems and Geospatial Computing"
domain: "Interdisciplinary Computing"
subdomain: "Geospatial Science"
abstract: "Geographic information systems and geospatial computing: spatial data models, GIS analysis, remote sensing, spatial statistics, and applications in urban planning, environmental science, and location-based services."
keywords: ["GIS", "geospatial", "spatial analysis", "remote sensing", "geostatistics", "spatial data", "cartography", "location-based services"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Longley et al., 'Geographic Information Systems and Science' (2015)."
  - "Burrough & McDonnell, 'Principles of Geographical Information Systems' (2015)."
  - "Goodchild, 'Geographical information science' (2009)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["idc-005", "idc-008", "idc-009"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/40_INTERDISCIPLINARY_COMPUTING/07_gis_geospatial.md
document_type: document
last_reviewed: 2026-11-25
---

# Geographic Information Systems and Geospatial Computing

## 1. GIS Fundamentals

### 1.1 Spatial Data Models

- **Vector**: Points, lines, polygons.
- **Raster**: Grid cells.
- **Network**: Graph-based.
- **3D**: Terrain, buildings.

### 1.2 Coordinate Systems

- **Geographic**: Latitude/longitude.
- **Projected**: Cartesian coordinates.
- **Vertical**: Elevation.
- **Temporal**: Time dimension.

### 1.3 Data Sources

- **Remote sensing**: Satellites, aerial.
- **GPS**: Global positioning.
- **Census**: Administrative data.
- **OpenStreetMap**: Crowdsourced.

## 2. GIS Analysis

### 2.1 Spatial Operations

- **Buffer**: Proximity zones.
- **Overlay**: Combine layers.
- **Clip**: Extract area.
- **Dissolve**: Merge features.
- **Spatial join**: Link by location.

### 2.2 Spatial Statistics

- **Hot spot analysis**: Identify clusters.
- **Kriging**: Spatial interpolation.
- **Geostatistics**: Spatial dependence.
- **Point pattern**: Spatial distribution.

### 2.3 Network Analysis

- **Shortest path**: Route finding.
- **Service area**: Coverage analysis.
- **Origin-destination**: Flow analysis.

## 3. Remote Sensing

### 3.1 Sensors

- **Optical**: Visible, infrared.
- **Radar**: Synthetic aperture radar (SAR).
- **LiDAR**: Laser scanning.
- **Hyperspectral**: Many spectral bands.

### 3.2 Applications

- **Land use**: Classification.
- **Change detection**: Temporal analysis.
- **Disaster assessment**: Damage mapping.
- **Agriculture**: Crop monitoring.

## 4. Geostatistics

### 4.1 Variogram

- **Nugget**: Measurement error.
- **Sill**: Maximum variance.
- **Range**: Spatial correlation distance.

### 4.2 Kriging

- **Ordinary kriging**: Best linear unbiased.
- **Universal kriging**: With trend.
- **Co-kriging**: Multiple variables.

## 5. Applications

### 5.1 Urban Planning

- **Zoning**: Land use regulation.
- **Transportation**: Network design.
- **Infrastructure**: Utilities, services.

### 5.2 Environmental Science

- **Habitat mapping**: Species distribution.
- **Climate change**: Sea level, temperature.
- **Pollution**: Source tracking.

### 5.3 Location-Based Services

- **Navigation**: Route guidance.
- **Geofencing**: Location triggers.
- **Proximity search**: Nearby services.

## 6. Software

- **ArcGIS**: Commercial, comprehensive.
- **QGIS**: Open-source.
- **GRASS GIS**: Open-source.
- **PostGIS**: Spatial database.
- **Python**: GeoPandas, Rasterio.

## 7. Challenges

- **Data quality**: Incomplete, inaccurate.
- **Spatial resolution**: Scale issues.
- **Temporal dynamics**: Change over time.
- **Privacy**: Location data privacy.

## 8. Machine Learning Integration

- **Image classification**: Land use classification.
- **Object detection**: Feature extraction.
- **Spatial prediction**: Kriging alternatives.

## 9. Summary

GIS and geospatial computing analyze spatial data using vector/raster models, spatial analysis, remote sensing, and geostatistics. Applications span urban planning, environmental science, and location-based services. Software like ArcGIS and QGIS enable GIS analysis. Challenges include data quality, spatial resolution, temporal dynamics, and privacy. Machine learning enhances classification and prediction. GIS continues to be essential for understanding and managing spatial phenomena.

## 10. Spatial Data Models in Depth

### 10.1 Vector Data

Vector data represent discrete objects as points, lines, and polygons with explicit topology — polygons have boundaries shared with neighbors, enabling adjacency queries ("which parcels border this one?"). The topological model (arc-node) stores geometry once and references it, avoiding the duplication errors of spaghetti models. Vector data excel at representing administrative boundaries, roads, buildings — entities with clear edges — but poorly represent continuous phenomena like elevation or temperature, where raster is better.

### 10.2 Raster Data

Raster data partition space into a regular grid of cells, each storing a value (elevation, land-cover class, reflectance). Resolution is the cell size — finer grids capture more detail but require more storage and processing. Rasters are natural for continuous fields, image processing, and mathematical operations (map algebra). The cost: boundaries are approximated by cell edges (staircase artifacts), and large rasters demand tiling and pyramid structures for efficient access.

### 10.3 Choosing Between Models

The choice depends on the phenomenon and the analysis: vector for discrete objects and topology; raster for continuous fields and spatial statistics; network for flow and connectivity (roads, rivers, utilities). Many analyses require converting between them — raster-to-vector (polygonizing classified land cover) or vector-to-raster (rasterizing boundaries for overlay) — and each conversion introduces error. Modern GIS increasingly uses hybrid approaches and formats like GeoPackage that store both natively.

## 11. Coordinate Reference Systems and Projections

### 11.1 Geodetic Foundations

The Earth is modeled as an ellipsoid (WGS84 being the standard); positions are expressed as latitude/longitude (angular coordinates on the ellipsoid) or as projected Cartesian coordinates (meters on a plane). The fundamental problem: you cannot flatten a sphere/ellipsoid onto a plane without distortion — area, shape, distance, and direction cannot all be preserved simultaneously. Projections make different trade-offs: Mercator preserves angles (navigation) but inflates areas at high latitudes; Albers Equal-Area preserves area (thematic mapping); UTM (Universal Transverse Mercator) provides low distortion within narrow longitude bands.

### 11.2 Practical Consequences

Choosing the wrong CRS produces real errors: buffering in degrees (not meters) at high latitude gives wrong distances; overlaying layers in different projections misaligns features; area calculations in unprojected coordinates are meaningless. Best practice: store data in a geographic CRS (WGS84) for exchange, project to a local CRS for analysis, and always document the CRS. Modern tools (PROJ library, `sf` in R, GeoPandas) handle transformations transparently but require the analyst to specify the right target CRS — typically an equal-area projection for thematic maps, a conformal one for navigation.

### 11.3 Vertical Datums and Time

Elevation requires a vertical datum (NAVD88 in the US, EGM96 globally); GPS gives ellipsoidal heights that must be converted. Temporal data adds another dimension: satellite imagery is a snapshot, but land cover, population, and climate change — GIS must handle time-series rasters and event data. The OGC standards (WMS, WFS, WCS) standardize web access to geospatial services.

## 12. Spatial Analysis Operations

### 12.1 Overlay and Map Algebra

Overlay combines layers: union, intersection, difference, symmetric difference — the foundation of suitability analysis ("which areas are within 1 km of a river AND on slope < 10% AND outside protected zones?"). Map algebra extends raster operations: local (cell-by-cell), focal (neighborhood windows — moving averages, filters), zonal (statistics within zones), and global (entire raster — distance transforms). These operations are the workhorses of environmental modeling, habitat suitability, and suitability analysis for siting.

### 12.2 Distance and Proximity

Euclidean distance assumes straight-line travel — wrong for most real movement (roads, rivers, terrain). Cost-distance analysis computes the least-cost path where cost varies by land cover (walking through forest is slower than on a road); network distance uses the road network directly. Service-area analysis ("which areas are within 15 minutes of a fire station?") combines network analysis with travel-time models — critical for emergency planning and healthcare access studies.

### 12.3 Spatial Interpolation

Given point samples (weather stations, soil tests), interpolation estimates values at unsampled locations. Inverse distance weighting (IDW) weights nearby points inversely by distance; spline interpolation fits smooth surfaces; kriging (Section on geostatistics) uses spatial covariance to produce best linear unbiased estimates with uncertainty quantification. The choice matters: IDW can produce bullseyes around data points; splines can overshoot; kriging respects the spatial covariance structure but requires variogram estimation.

## 13. Geostatistics: Variograms and Kriging

### 13.1 The Variogram

The semivariogram $\gamma(h) = \frac{1}{2}E[(Z(s+h) - Z(s))^2]$ measures how variance grows with distance $h$. Three parameters characterize it: nugget (variance at zero distance — measurement error plus micro-scale variation), sill (the plateau — total spatial variance), and range (distance at which the variogram reaches the sill — beyond this, samples are spatially independent). Fitting a theoretical model (spherical, exponential, Gaussian) to the empirical variogram enables kriging.

### 13.2 Kriging Mathematics

Ordinary kriging predicts $Z(s_0)$ at an unsampled location as a weighted sum $\hat{Z}(s_0) = \sum_i \lambda_i Z(s_i)$ where weights $\lambda$ minimize prediction variance subject to $\sum \lambda_i = 1$ (unbiasedness). The weights depend on the variogram: nearby samples with low nugget get high weight; the constraint ensures unbiasedness even with unknown mean. Kriging's advantage over IDW: it provides prediction variance (uncertainty map) and adapts to anisotropy (direction-dependent correlation, e.g., along vs across geological strata).

### 13.3 Worked Example

Suppose soil pH sampled at 5 points; variogram shows nugget 0.1, sill 0.5, range 500 m. Kriging at a new point 200 m from the nearest sample gives a prediction weighted heavily toward that sample but with moderate variance reflecting the nugget. At 800 m (beyond range), the prediction reverts toward the mean with high variance — kriging correctly expresses "I don't know" far from data, which IDW cannot.

## 14. Remote Sensing: Physics and Processing

### 14.1 Spectral Signatures

Different materials reflect/absorb electromagnetic radiation differently across wavelengths. Healthy vegetation absorbs red (chlorophyll) and reflects near-infrared (leaf structure) — the basis of NDVI = (NIR - Red)/(NIR + Red), ranging -1 to 1, where high values indicate dense vegetation. Water absorbs near-infrared strongly; soil has relatively flat spectra; clouds reflect across all bands. Hyperspectral sensors (hundreds of narrow bands) can identify mineral types and stress states invisible to multispectral sensors (few broad bands).

### 14.2 SAR and LiDAR

Synthetic Aperture Radar (SAR) emits microwave pulses and measures backscatter — works day/night and through clouds, sensitive to surface roughness and moisture. Interferometric SAR (InSAR) measures millimeter-scale ground deformation by comparing phase differences between acquisitions — used for volcano monitoring, landslide detection, and subsidence. LiDAR (Light Detection and Ranging) uses laser pulses to measure distance, producing dense 3D point clouds that penetrate vegetation to reveal bare-earth topography — essential for flood modeling and archaeological survey.

### 14.3 Image Classification

Supervised classification assigns pixels to classes (forest, water, urban, agriculture) using training samples. Traditional methods: maximum likelihood, decision trees, random forests, support vector machines. Deep learning (U-Net for semantic segmentation) now dominates, achieving high accuracy with sufficient labeled data. Accuracy assessment requires independent validation points and confusion matrices — a classifier reporting 95% accuracy on training data may perform much worse on new imagery due to overfitting or domain shift.

## 15. Web GIS and Spatial Data Infrastructure

Modern GIS is increasingly web-based: tiled map services (WMTS/XYZ tiles) serve pre-rendered map images; vector tiles (Mapbox Vector Tiles) serve compressed geometry for interactive styling; OGC services (WMS for maps, WFS for features, WCS for coverages) standardize access. Cloud-native GIS (PostGIS + open-source stack, or managed services like Google Earth Engine, AWS Open Data) enables planetary-scale analysis — Earth Engine processes satellite archives in the cloud, enabling queries like "deforestation in the Amazon 2000–2020" in minutes. The open-data movement (OpenStreetMap, Sentinel satellites, Landsat archive) has democratized access but raises quality-control questions — crowdsourced data varies in completeness and accuracy by region.

## 16. Applications: Worked Examples

### 16.1 Urban Heat Island Analysis

Combine Landsat thermal bands (surface temperature) with land-cover classification (impervious surface vs vegetation) to quantify urban heat islands. Analysis: zonal statistics of temperature by land-cover class, buffer analysis around parks to measure cooling effects, regression of temperature on impervious-surface percentage. This informs urban planning — where to plant trees, where to require green roofs — with quantitative evidence.

### 16.2 Disease Vector Mapping

Malaria risk mapping combines climate data (temperature, rainfall suitability for Anopheles mosquitoes), land cover (breeding sites), population density, and case reports. Geostatistical models (Bayesian hierarchical models with spatial random effects) produce risk maps with uncertainty — used by organizations like the Malaria Atlas Project to target interventions. The method generalizes: any disease with environmental drivers can be mapped this way (Lyme disease and tick habitat, dengue and urban water containers).

## 17. Challenges and Future Directions

### 17.1 Data Quality and Uncertainty

Spatial data have unique error structures: positional error (GPS accuracy ~5 m consumer, cm-level with RTK), attribute error (misclassified land cover), temporal error (imagery from different dates), and scale error (analysis at wrong resolution). Error propagates through analysis — overlay of two layers each with 90% accuracy can yield combined accuracy much lower. Best practice: document lineage, propagate uncertainty, and validate at each step.

### 17.2 Privacy and Ethics

Location data are highly identifying — four spatiotemporal points can uniquely identify most individuals (de Montjoye et al., 2013). GPS trails, mobility patterns, and fine-grained location traces raise serious privacy concerns. Mitigations: aggregation (publish at census-block level, not individual), k-anonymity for location datasets, differential privacy for mobility data, and strict access controls. The tension between open-data transparency and individual privacy is unresolved and domain-specific.

### 17.3 ML Integration

Deep learning is transforming remote sensing (semantic segmentation of satellite imagery), spatial prediction (geographically weighted regression, geographically neural networks), and spatial statistics (graph neural networks on spatial graphs). The frontier: foundation models for Earth observation (pretrained on massive satellite archives) that can be fine-tuned for specific tasks with minimal labels — analogous to BERT for language but for pixels.

## 18. Terrain Analysis and Hydrological Modeling

Digital Elevation Models (DEMs) are the foundation of terrain analysis. From a DEM, GIS derives slope (gradient), aspect (downslope direction), and curvature. Hydrological analysis uses flow-direction grids: each cell drains to its lowest neighbor, and accumulation produces flow-accumulation maps that identify streams and watersheds — the basis of automated watershed delineation. The D8 algorithm (flow to one of 8 neighbors) is simple but produces artifacts on flat areas and divergent terrain; D-infinity and MFD (multiple flow direction) algorithms distribute flow proportionally, better representing diffusion on hillslopes. Depression filling (priority-flood algorithm) removes spurious sinks before flow routing. These tools underpin flood modeling (height-above-nearest-drainage), landslide susceptibility (slope × soil × rainfall), and viewshed analysis for line-of-sight and visual-impact assessment.

## 19. Location-Based Services and Spatial Indexing

Location-based services (maps, navigation, proximity search) require fast spatial queries on massive datasets. Spatial indexing structures accelerate them: R-trees partition space into nested bounding rectangles for range and nearest-neighbor queries; k-d trees partition by coordinate medians; geohashes and S2/H3 cells provide hierarchical discrete representations enabling O(1) neighbor lookup and aggregation at multiple scales. H3 (Uber's hexagonal grid) is increasingly popular for spatial aggregation because hexagons have uniform neighbor distances — unlike latitude/longitude grids where cell sizes vary with latitude. PostGIS extends PostgreSQL with geometry/geography types and spatial indexes (GiST on R-trees) — the standard open-source spatial database. Real-time location services add streaming challenges: millions of GPS points per second require stream processing (Kafka + spatial joins) and privacy-preserving aggregation (publishing heatmaps rather than individual tracks).

## 20. Spatial Statistics: Formal Details

### 20.1 Moran's I

Global Moran's I measures spatial autocorrelation:

$$I = \frac{n}{\sum_i \sum_j w_{ij}} \cdot \frac{\sum_i \sum_j w_{ij}(x_i - \bar{x})(x_j - \bar{x})}{\sum_i (x_i - \bar{x})^2}$$

where $w_{ij}$ is a spatial weight (1 if neighbors, 0 otherwise; or distance-decay). $I$ ranges roughly from -1 (perfect negative autocorrelation) to +1 (perfect positive), with expected value $-1/(n-1)$ under randomization. Significance is assessed by permutation tests (shuffle values across locations, recompute $I$, compare observed to null distribution). Local Moran's $I_i$ identifies hot/cold spots per location.

### 20.2 Geographically Weighted Regression (GWR)

Ordinary regression assumes relationships are constant across space — a strong assumption when analyzing phenomena like housing prices (distance-to-work effect varies by neighborhood) or disease risk (covariate effects vary regionally). GWR fits a local regression at each location, weighting observations by distance (kernel bandwidth). The output is a map of local coefficients — revealing spatial heterogeneity that global models average away. The cost: local models have fewer effective observations, so coefficients can be unstable; bandwidth selection and multiple-testing correction for the coefficient maps are essential.

### 20.3 Point Pattern Analysis

For point data (crime locations, tree positions, disease cases), point pattern analysis tests whether the pattern is random (complete spatial randomness, CSR), clustered, or regular. Ripley's $K$ function counts neighbors within distance $r$ and compares observed to CSR expectation; $L(r) = \sqrt{K(r)/\pi} - r$ transforms it so CSR gives 0. Clustering above CSR indicates aggregation (disease hotspots); below indicates inhibition (territorial spacing). Kernel density estimation smooths points into continuous surfaces but bandwidth choice dramatically affects the result — too small produces speckle, too large obscures real clusters.

## 21. Exercises

1. Explain why buffering in geographic coordinates (degrees) produces different results at different latitudes, and how to fix it.
2. For a variogram with nugget 0.2, sill 1.0, range 1000 m, compute the kriging weight of a sample 500 m from the prediction point vs one 2000 m away — explain your reasoning qualitatively.
3. A land-cover classification reports 92% overall accuracy. The user's area is 80% forest. Given a confusion matrix where forest has 95% producer's accuracy and 85% user's accuracy, explain what these mean and whether 92% is misleading.
4. Design a cost-distance analysis for locating a new fire station: what cost surface would you build, and how would you validate the resulting service areas?
5. Compare InSAR and LiDAR for monitoring landslide risk: what does each measure, what are their limitations, and when would you use both?
6. Explain why OpenStreetMap coverage varies by region and what biases this introduces for analyses using it as a "global" dataset.
7. A GWR analysis of house prices produces a map where the coefficient on square footage is strongly positive downtown but near zero in suburbs. Interpret this spatial heterogeneity and explain why a global OLS model would mislead.
8. You have crime points for a city and want to test whether they cluster around bars. Describe the point-pattern analysis you'd run and how you'd distinguish true clustering from an artifact of population density.

## 22. Further Reading

- Longley et al., *Geographic Information Systems and Science* (2015) — comprehensive standard text.
- Burrough & McDonnell, *Principles of Geographical Information Systems* (2015) — classic, mathematically rigorous.
- Goodchild, "Geographical information science" (*Annals of the Association of American Geographers*, 2009) — field-defining vision paper.
- de Smith, Goodchild & Longley, *Geospatial Analysis* (6th ed., free online at spatialanalysisonline.com) — practical, updated continuously.
- Pebesma, "Multivariable geostatistics in S" (*Computers & Geosciences*, 2004) — foundational paper on the `gstat`/`sp` R ecosystem for geostatistics.
- For machine learning in remote sensing specifically: Ma et al., "Deep learning in remote sensing applications" (*IEEE Geoscience and Remote Sensing Magazine*, 2019) reviews CNNs, RNNs, and GANs applied to satellite imagery.
