---
title: Remote Sensing and Vegetation Monitoring
corpus_id: plants
domain: 20_research_methods
subdomain: computational_methods
topic: remote_sensing_and_vegetation_monitoring
document_type: method
biological_scale: ecosystem
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/20_research_methods/computational_methods/remote_sensing_and_vegetation_monitoring.md
---

Remote sensing and vegetation monitoring use satellite, aerial, and drone imagery to observe, measure, and track plant cover, health, and dynamics across landscapes and through time. It provides the spatial and temporal data needed for large-scale ecological assessment, agriculture, forestry, and climate change monitoring (see `gis_in_botany.md`, `ecological_and_vegetation_modeling.md`).

## Satellite platforms

- **Landsat**: 30 m resolution, multispectral (visible, NIR, SWIR, thermal) — since 1972, the longest continuous Earth observation record; Landsat 8/9 operational.
- **Sentinel-2** (ESA): 10–60 m resolution, 13 bands including red-edge — high revisit (5 days), free data; ideal for vegetation monitoring.
- **MODIS** (NASA): 250–1000 m resolution, daily revisit — global vegetation indices, phenology.
- **PlanetScope/Dove**: 3–5 m resolution, daily revisit — commercial high-resolution monitoring.
- **GOES/ABI, Himawari**: geostationary weather satellites — frequent imaging for phenology and weather.

## Vegetation indices

Spectral indices derived from satellite bands quantify vegetation properties:

- **NDVI (Normalized Difference Vegetation Index)**: (NIR − Red)/(NIR + Red) — measures greenness/leaf area; ranges −1 to 1, healthy vegetation ~0.6–0.9.
- **EVI (Enhanced Vegetation Index)**: reduces atmospheric and soil effects — better for high biomass.
- **SAVI/OSAVI**: soil-adjusted indices — reduce soil background effects.
- **NDWI**: water content index — moisture stress.
- **Red-edge indices**: chlorophyll content, nitrogen status.
- **NBR**: burn severity — wildfire impact assessment.

## Applications in plant science

### Vegetation mapping

- **Land cover classification**: supervised/unsupervised classification of satellite imagery — forest, grassland, cropland, urban.
- **Vegetation types**: distinguishing forest types, grassland communities, crop types.
- **Change detection**: deforestation, land use change, vegetation dynamics over time.

### Agriculture

- **Crop monitoring**: NDVI/EVI time series track crop growth, stress, and yield prediction.
- **Yield forecasting**: satellite-derived biomass and greenness predict crop yields.
- **Irrigation management**: thermal and moisture indices guide water management.
- **Disease/pest detection**: spectral signatures of stress before visible symptoms.

### Ecology and conservation

- **Phenology**: tracking seasonal timing of green-up, senescence — climate change indicator.
- **Biodiversity**: habitat mapping, species distribution modeling inputs.
- **Disturbance**: wildfire, drought, insect outbreak impacts.
- **Carbon monitoring**: biomass estimation, forest carbon stocks.

### Forestry

- **Forest inventory**: biomass, volume, species composition estimation.
- **Deforestation alerts**: real-time monitoring (e.g., Global Forest Watch).
- **Carbon credits**: MRV (measurement, reporting, verification) for REDD+.

## Aerial and drone remote sensing

- **UAV/drone imagery**: very high resolution (cm–m), flexible timing — field-scale phenotyping, precision agriculture.
- **Hyperspectral drones**: hundreds of bands — detailed vegetation chemistry.
- **LiDAR drones**: 3D structure — biomass, canopy architecture.

## Time series analysis

- **Phenology metrics**: start of season, peak greenness, end of season, growing season length — derived from NDVI/EVI time series.
- **Trend analysis**: long-term vegetation trends — greening/ browning, climate responses.
- **Anomaly detection**: unusual vegetation conditions — drought, pest outbreaks.

## Challenges

- **Cloud cover**: tropical regions have persistent cloud — limits optical imagery; SAR (radar) penetrates clouds.
- **Atmospheric effects**: aerosols, water vapor affect reflectance — atmospheric correction needed.
- **Mixed pixels**: moderate resolution pixels contain multiple land covers — spectral unmixing helps.
- **Sensor differences**: different sensors have different bands, resolutions — harmonization needed for time series.
- **Ground truth**: validation requires field data — essential for accuracy assessment.

## Data access and tools

- **Free data**: USGS EarthExplorer (Landsat), Copernicus Open Access Hub (Sentinel), NASA EOSDIS.
- **Google Earth Engine**: cloud platform for large-scale satellite analysis — petabyte-scale processing.
- **Software**: QGIS, ArcGIS, ENVI, SNAP, R (raster, terra), Python (rasterio, GDAL).
- **Indices**: calculated via raster algebra — simple band ratios.

## Sensor physics and what each band tells us

Understanding what satellite bands measure is essential for correct interpretation:

- **Visible bands (blue, green, red)**: measure reflected sunlight — chlorophyll absorbs red and blue strongly, reflects green (why vegetation is green). Senescing vegetation reflects more red as chlorophyll breaks down.
- **Near-infrared (NIR, ~0.7–1.3 μm)**: healthy leaf mesophyll reflects strongly in NIR due to spongy parenchyma air spaces — the basis of NDVI. Stressed or sparse vegetation reflects less NIR.
- **Red-edge (~0.7 μm transition)**: sensitive to chlorophyll content — used for precision agriculture nitrogen management.
- **Shortwave infrared (SWIR, ~1.5–2.5 μm)**: measures leaf water content — bands near 1.6 and 2.2 μm are absorbed by water; used for drought stress and fuel moisture.
- **Thermal infrared (~10–12 μm)**: measures surface temperature — canopy temperature rises when stomata close under water stress; the basis of thermal stress phenotyping.
- **Radar (SAR)**: microwave backscatter penetrates clouds and darkness — Sentinel-1 enables all-weather vegetation monitoring, particularly valuable in tropics.

## Time-series analysis methods

Raw satellite data is noisy — clouds, atmospheric effects, sensor changes. Extracting phenology requires careful smoothing:

- **Smoothing algorithms**: Savitzky–Golay filters, Whittaker smoother, or Gaussian process regression remove noise while preserving phenological signal.
- **Phenology metrics**: from smoothed NDVI/EVI curves — start of season (threshold crossing), time of maximum, end of season, amplitude, integrated greenness (area under curve correlates with biomass/productivity).
- **Break detection**: abrupt changes in time series indicate disturbance events — fire, harvest, pest outbreak.
- **Harmonic analysis**: fitting seasonal cycles as sine/cosine components — useful for comparing phenology across years and regions.

## Validation strategies

Satellite estimates must be ground-truthed:

- **Flux towers**: eddy covariance measurements of carbon/water exchange validate productivity estimates.
- **Field plots**: biomass harvests, LAI measurements, species surveys validate classification and index interpretation.
- **Cross-sensor calibration**: overlapping satellite records (e.g., Landsat 7/8/9) require harmonization to detect real trends vs. sensor artifacts.

## References

- Knipling, E.B. (1970). "Physical and physiological basis for the reflectance measurements of corn and soil." *Remote Sensing of Environment* 1: 11–19 — foundational vegetation indices.
- Tucker, C.J. (1979). "Red and photographic infrared linear combinations for monitoring vegetation." *Remote Sensing of Environment* 8: 127–150 — NDVI.
- Penuelas, J. et al. (2013). "Shifts in plant phenology due to global warming." *Science* 309: 1140–1142.
- Mulla, D.J. (2013). "Twenty five years of remote sensing in precision agriculture: Key advances and remaining knowledge gaps." *Biosystems Engineering* 114: 358–371.
- Gorelick, N. et al. (2017). "Google Earth Engine: Planetary-scale geospatial analysis for everyone." *Remote Sensing of Environment* 202: 18–27.
