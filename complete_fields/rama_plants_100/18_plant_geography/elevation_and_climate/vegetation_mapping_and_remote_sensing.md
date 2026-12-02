---
title: Vegetation Mapping and Remote Sensing
corpus_id: plants
domain: 18_plant_geography
subdomain: elevation_and_climate
topic: vegetation_mapping_and_remote_sensing
document_type: methodology
biological_scale: ecosystem
evidence_type: review
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/18_plant_geography/elevation_and_climate/vegetation_mapping_and_remote_sensing.md
---

**Vegetation mapping and remote sensing** are methods for observing, classifying, and monitoring plant cover at spatial and temporal scales impossible by ground survey alone. Remote sensing — the acquisition of information about Earth's surface from airborne or satellite sensors — is now the primary tool for producing global and regional vegetation maps, detecting change, and supporting ecological modeling. This document covers the sensors, classification methods, and applications relevant to botanical and ecological research.

## Remote sensing platforms

### Satellite sensors

- **Optical multispectral**: Landsat (30 m, since 1972), Sentinel-2 (10–20 m, since 2015), MODIS (250–1000 m, daily). These measure reflected sunlight in visible and infrared bands, enabling discrimination of vegetation types via spectral signatures.
- **Hyperspectral**: airborne and satellite sensors (e.g. AVIRIS, EnMAP, PRISMA) capture hundreds of narrow bands, allowing finer discrimination of species and functional types.
- **Radar (SAR)**: Sentinel-1, ALOS PALSAR, RADARSAT — penetrates clouds and detects structure (canopy height, moisture, biomass) regardless of weather; essential in tropical regions.
- **LiDAR**: airborne laser scanning provides 3D canopy structure, tree height, and understory detail; increasingly used for forest inventory (e.g. NASA's GEDI mission on the ISS).
- **Thermal**: Landsat TIRS, MODIS — measure surface temperature, useful for evapotranspiration and stress detection.

### Aerial and drone platforms

- **Aerial photography**: historical and modern aerial photos are the basis of many classic vegetation maps (e.g. Küchler's potential natural vegetation of the US, 1964).
- **UAV/drone imagery**: high-resolution (cm-scale) imagery for local mapping, invasive species detection, and validation of satellite products.

## Classification methods

### Spectral indices

Simple band ratios highlight vegetation properties:

- **NDVI** (Normalized Difference Vegetation Index): (NIR − Red)/(NIR + Red); measures greenness/leaf area.
- **EVI** (Enhanced Vegetation Index): reduces atmospheric and soil effects.
- **SAVI, NDWI, NBR** (Normalized Burn Ratio): for soil adjustment, water content, and burn severity.

### Supervised classification

Algorithms (e.g. maximum likelihood, support vector machines, random forests) are trained on labeled pixels (from field surveys or aerial photos) and then applied to the whole image. Modern machine learning approaches handle large, multi-temporal datasets.

### Unsupervised classification

Clustering algorithms (e.g. k-means, ISODATA) group similar pixels without prior labels; useful for exploratory mapping.

### Object-based image analysis (OBIA)

Segments images into objects (trees, stands, patches) rather than pixels, improving classification of heterogeneous vegetation.

### Time-series analysis

Phenology — the seasonal cycle of vegetation — is captured by analyzing dense time series (e.g. MODIS 16-day composites, Sentinel-2 dense stacks). Methods like **LandTrendr** and **BFAST** detect breakpoints, trends, and disturbance events.

## Key global vegetation products

- **MODIS land cover** (MCD12Q1): annual global land cover at 500 m, 17 classes (IGBP or LC&CI scheme).
- **ESA WorldCover** (2020, 2021): 10 m global land cover using Sentinel-1 and Sentinel-2.
- **Copernicus Global Land Service**: high-resolution land cover and vegetation products.
- **GLOBMAP** and **GLC_FCS30**: 30 m global land cover maps.
- **Hansen et al. (2013) tree cover loss**: annual global forest loss at 30 m.
- **Intact Forest Landscapes (IFL)**: Potapov et al. (2008, updated 2017); see *wilderness_and_intact_vegetation.md*.

## Applications in botany and ecology

- **Species distribution modeling**: remote-sensed vegetation variables (e.g. NDVI, land cover) are key predictors; see *species_distribution_modeling.md*.
- **Habitat mapping**: delineating biomes, forest types, and vegetation zones (see *elevation_zonation_of_vegetation.md*).
- **Change detection**: deforestation, degradation, desertification, urbanization, and fire impacts.
- **Biomass and carbon**: estimating aboveground biomass and carbon stocks from optical, radar, and LiDAR data.
- **Invasive species**: detecting and monitoring invasive plant spread.
- **Restoration monitoring**: tracking recovery of degraded ecosystems.
- **Climate change**: phenology shifts, range shifts, and vegetation-climate feedbacks; see *range_shifts_and_climate_change.md*.

## Limitations

- **Spectral confusion**: different species with similar spectra cannot be distinguished by optical sensors alone.
- **Cloud cover**: optical sensors are limited in tropical regions; radar and LiDAR mitigate this.
- **Scale**: pixel size limits the detection of small features; mixed pixels are common in heterogeneous landscapes.
- **Ground truth**: classification accuracy depends on the quality and representativeness of training data.
- **Temporal resolution**: high spatial resolution often means low revisit frequency (e.g. Landsat 16-day revisit).

## Validation

- **Field plots**: ground-truth surveys for accuracy assessment.
- **Very high-resolution imagery**: cross-checking classifications against aerial photos or drone imagery.
- **Accuracy metrics**: confusion matrices, overall accuracy, Kappa coefficient, user's and producer's accuracy.

## References

- Lillesand, T., Kiefer, R. W., & Chipman, J., *Remote Sensing and Image Interpretation*, 7th ed., Wiley, 2015.
- Hansen, M. C. et al., "High-resolution global maps of 21st-century forest cover change," *Science* 342: 850–853, 2013.
- Zhu, Z. et al., "Continuous change detection and classification of land cover using all available Landsat data," *Remote Sens. Environ.* 144: 152–171, 2014 (LandTrendr).
- Gorelick, N. et al., "Google Earth Engine: planetary-scale geospatial analysis for everyone," *Remote Sens. Environ.* 202: 18–27, 2017.
- ESA WorldCover 2020/2021 product documentation, European Space Agency.
- Potapov, P. et al., "Mapping the world's intact forest landscapes by remote sensing," *Ecol. Soc.* 13: 51, 2008.
- Franklin, S. E. & Wulder, M. A. (eds.), *Remote Sensing for Vegetation Monitoring*, CRC Press, 2002.
