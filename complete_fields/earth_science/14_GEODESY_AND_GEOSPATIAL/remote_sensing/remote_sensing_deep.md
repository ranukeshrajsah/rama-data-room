---
title: "Remote Sensing: Principles and Deep Practice for Earth Science"
authoring_agent: AG-W3U
date: 2026-11-24
kind: treatise
status: first_pass
department: 22 — Geodesy, Cartography & Geospatial Science
corpus_id: earth_science
corpus_path: complete_fields/earth_science/14_GEODESY_AND_GEOSPATIAL/remote_sensing/remote_sensing_deep.md
document_type: document
last_reviewed: 2026-11-24
---

# Remote Sensing: Principles and Deep Practice for Earth Science

Remote sensing is the acquisition and interpretation of information about the Earth without direct physical contact, typically by measuring electromagnetic radiation reflected or emitted from the surface. It is the single most important observational technology in modern Earth science: satellites, aircraft, and drones measure the planet continuously, in all weather, at scales from centimeters to global, and have transformed hydrology, geology, ecology, agriculture, disaster response, and climate science. This treatise covers the physics of the electromagnetic spectrum and surface interactions, spectral signatures, atmospheric effects and correction, the sensor systems that populate the observational record, the image processing chain, classification and change detection algorithms, hyperspectral mineral mapping, time series analysis, accuracy assessment, and the data archives through which the community accesses these data.






## 1. The electromagnetic spectrum and interactions with Earth surfaces

### 1.1 The spectrum relevant to Earth observation

Remote sensing uses a subset of the electromagnetic (EM) spectrum. The key regions:

- **Visible (VIS)**: approximately 0.4–0.7 µm. The only region humans see; corresponds to the solar spectrum peak and to human photopic sensitivity.
- **Near-infrared (NIR)**: approximately 0.7–1.4 µm. Strongly reflected by vegetation (leaf mesophyll structure), absorbed by water.
- **Shortwave infrared (SWIR)**: approximately 1.4–3.0 µm. Diagnostic of mineral composition, soil moisture, and vegetation water content.
- **Mid-wave infrared (MWIR)**: approximately 3–5 µm. Sensitive to high-temperature phenomena (fires, volcanic activity) and to some atmospheric constituents.
- **Thermal infrared (TIR)**: approximately 8–14 µm. Emitted radiation from Earth's surface at ambient temperatures (~300 K); diagnostic of surface temperature.
- **Microwave**: approximately 1 mm–1 m. Penetrates clouds and darkness; used by synthetic aperture radar (SAR) and radiometers.

The boundaries are approximate; different communities draw them differently, and atmospheric absorption bands create the practical "windows" discussed below.

### 1.2 Energy sources: reflected vs. emitted

Optical and SWIR sensors measure **reflected solar radiation** — sunlight that hits the surface and bounces back. They require daylight and are affected by solar geometry. Thermal infrared sensors measure **emitted radiation** — the Earth's own thermal emission, which peaks in the TIR according to Wien's displacement law (for 300 K, peak ≈ 9.7 µm). Microwave sensors (SAR, passive radiometers) measure **microwave energy** — either actively transmitted pulses (SAR) or naturally emitted microwave radiation (passive microwave, e.g., SMAP, SMOS). Microwave remote sensing works day or night and through clouds.

### 1.3 Interaction mechanisms

When EM radiation hits an Earth surface, four processes occur:

- **Reflection**: radiation bounces back at the same wavelength. Specular reflection (mirror-like) from water, snow, and smooth surfaces; diffuse reflection (Lambertian) from rough surfaces like soil and vegetation.
- **Absorption**: radiation is absorbed by surface materials, converting to heat or driving chemical/physical processes. Water strongly absorbs NIR and SWIR; minerals absorb at diagnostic wavelengths.
- **Transmission**: radiation passes through the surface (e.g., through leaves, snow, or shallow water).
- **Scattering**: radiation is redirected in multiple directions — Rayleigh scattering (small particles, λ⁻⁴ dependence), Mie scattering (larger particles, weaker wavelength dependence), non-selective scattering (water droplets, clouds).

The **spectral signature** of a material is the pattern of reflected, absorbed, and emitted energy across wavelengths, determined by its chemical composition, physical structure, moisture content, and surface roughness.

### 1.4 Surface-specific interactions

- **Bare rock and soil**: reflection across VIS/SWIR determined by mineral composition (iron oxides, clays, carbonates) and moisture. Dry soil is bright in SWIR; wet soil is dark.
- **Vegetation**: strong absorption in VIS (chlorophyll) and SWIR (water), strong reflection in NIR (leaf structure). The red-edge (sharp transition from red absorption to NIR reflection, ~0.7 µm) is the key vegetation indicator.
- **Water**: strong absorption in NIR and SWIR, weak reflection in VIS (blue-green penetration), specular reflection of sky in visible. Thermal emission varies with temperature; microwave penetration depends on salinity and roughness.
- **Snow and ice**: high reflectance across VIS and NIR (snow is bright), absorption in SWIR (ice absorbs SWIR strongly). Fresh snow reflects ~80–90% in VIS; old snow less.
- **Urban surfaces**: complex mixture of materials (concrete, asphalt, metal, glass, vegetation). Generally bright in VIS, variable in NIR and SWIR, high thermal emission (urban heat island).

## 2. Spectral signatures

### 2.1 What creates a spectral signature

A material's spectral signature is determined by:

- **Electronic transitions**: absorption features in VIS and NIR caused by electrons in atoms and molecules (iron oxides, copper minerals, organic matter).
- **Vibrational transitions**: absorption features in SWIR and TIR caused by molecular bond vibrations (OH, CO₃, SO₄, Si-O). These are diagnostic of minerals.
- **Physical structure**: grain size, porosity, and surface roughness affect scattering and thus overall reflectance magnitude.
- **Moisture content**: water has strong absorption bands at ~1.4, 1.9, and 2.7 µm; the depth and width of these bands indicate moisture.

### 2.2 Key spectral features

- **Vegetation**: high NIR reflectance (0.7–1.3 µm), low VIS reflectance (chlorophyll absorption at ~0.45 and ~0.65 µm), red-edge slope, SWIR water absorption bands. The normalized difference vegetation index (NDVI) = (NIR − Red)/(NIR + Red) exploits these features.
- **Water**: low reflectance in NIR and SWIR, moderate reflectance in blue-green VIS, strong absorption in red. Water leaves are dark in NIR.
- **Minerals**: diagnostic absorption features in SWIR (clays at ~2.2 µm, carbonates at ~2.3 µm, iron oxides at ~0.9 µm) and TIR (silicates, carbonates). The exact wavelength and depth of absorption features identify mineral species.
- **Snow/ice**: high VIS and NIR reflectance, strong SWIR absorption (ice is dark in SWIR beyond ~1.4 µm). The VIS/SWIR ratio distinguishes snow from clouds.
- **Urban**: variable spectra, often bright in VIS, moderate in NIR, high in SWIR (concrete, asphalt), high thermal emission.

### 2.3 Spectral libraries

Spectral libraries provide reference spectra for minerals, vegetation, soils, and man-made materials. Key libraries:

- **USGS Spectral Library** (splib06): the standard for mineral and soil spectra, measured in the laboratory.
- **ASTEN/ASTRA**: airborne and satellite spectral libraries.
- **ECOSTRESS spectral library**: vegetation and soil spectra.
- **JPL Spectral Library**: mineral and planetary spectra.
- **ASTER Spectral Library**: mineral spectra for the ASTER instrument.

Matching observed pixel spectra to library spectra is the basis of hyperspectral classification and mineral mapping.

## 3. Atmospheric effects and correction

### 3.1 Atmospheric interactions

Atmospheric gases and aerosols interact with EM radiation between the surface and the sensor:

- **Absorption**: atmospheric gases (H₂O, CO₂, O₃, O₂, CH₄, N₂O) absorb radiation at specific wavelengths, creating absorption bands that define the usable "windows." Water vapor absorbs strongly in SWIR and TIR; CO₂ absorbs in TIR; ozone absorbs in UV and VIS.
- **Rayleigh scattering**: scattering by air molecules (N₂, O₂), proportional to λ⁻⁴. Dominates in UV and blue, decreases rapidly with wavelength. Causes the sky to appear blue.
- **Mie scattering**: scattering by larger particles (aerosols, water droplets), roughly wavelength-independent. Dominates in hazy conditions.
- **Non-selective scattering**: scattering by particles much larger than the wavelength (cloud droplets, fog), scattering all wavelengths equally.

The result is **path radiance**: radiation scattered into the sensor path that does not come from the target. It adds a haze-like signal, reducing contrast, especially in blue wavelengths and over dark surfaces.

### 3.2 Atmospheric windows

Atmospheric windows are wavelength regions where absorption is minimal and surface signal can reach the sensor:

- **Visible/NIR window**: ~0.4–2.5 µm, interrupted by water vapor bands at ~0.94, 1.14, 1.38, 1.9 µm.
- **SWIR window**: ~2.0–2.5 µm.
- **MWIR window**: ~3–5 µm.
- **TIR window**: ~8–14 µm, with sub-windows at ~10–12 µm.

### 3.3 Atmospheric correction methods

Atmospheric correction converts sensor-measured radiance to surface reflectance (or temperature), removing atmospheric effects. Methods range from simple to sophisticated:

- **Dark object subtraction (DOS)**: assumes the darkest pixel in the scene is a shadowed or water body with near-zero reflectance; subtracts the path radiance estimated from that pixel. Simple but approximate.
- **QUAC (QUick Atmospheric Correction)**: an empirical method that estimates atmospheric parameters from the image statistics themselves, without external atmospheric data. Fast and useful for relative comparisons.
- **FLAASH (Fast Line-of-sight Atmospheric Analysis of Spectral Hypercubes)**: a radiative transfer model-based method that accounts for adjacency effects, aerosol content, and water vapor. Standard for hyperspectral data (ENVI software).
- **6S (Second Simulation of the Satellite Signal in the Solar Spectrum)**: a widely used radiative transfer model for atmospheric correction of optical satellite data. Requires atmospheric profiles and aerosol optical depth.
- **ATCOR**: a commercial atmospheric correction software package (ReSe Applications) supporting multiple sensors and algorithms.
- **MODTRAN/6S-V**: more advanced radiative transfer models for high-accuracy correction.
- **Empirical line method**: calibrates using known reflectance targets (calibration panels) in the scene.
- **Internal average relative reflectance (IARR)**: normalizes to scene-average reflectance; useful for relative comparisons.

For thermal data, atmospheric correction requires estimating atmospheric temperature and water vapor profiles; split-window algorithms use two TIR bands to estimate and remove atmospheric effects.

### 3.4 Adjacency effects

Adjacency effects occur when scattered light from bright neighboring pixels contaminates the signal from a dark pixel (e.g., a dark water body surrounded by bright land). They are most significant in high-spatial-resolution data and in coastal areas. Correction requires modeling the spatial distribution of surface reflectance and the atmospheric point spread function.

## 4. Sensor systems overview

### 4.1 Optical sensors

**Landsat 8/9 OLI (Operational Land Imager)**:
- 9 spectral bands: coastal aerosol (0.44 µm), blue (0.48), green (0.56), red (0.65), NIR (0.86), SWIR1 (1.6), SWIR2 (2.2), pan (0.5–0.68), cirrus (1.38).
- 30 m multispectral, 15 m panchromatic.
- 16-day repeat, WRS-2 path/row system.
- Free, long archive since 1984 (Landsat 5 TM, 7 ETM+).
- Applications: land cover, agriculture, mineral mapping, change detection.

**Sentinel-2 MSI (Multispectral Instrument)**:
- 13 bands: 4 bands at 10 m (VIS, NIR), 6 bands at 20 m (red-edge, SWIR), 3 bands at 60 m (atmospheric).
- 5-day repeat (2 satellites), 290 km swath.
- Free, European Copernicus program.
- Applications: vegetation monitoring, agriculture, disaster response, land cover.

**MODIS (Moderate Resolution Imaging Spectroradiometer)**:
- 36 bands, 250 m–1 km resolution.
- Daily global coverage, on Terra and Aqua satellites.
- Free, long archive since 2000.
- Applications: global vegetation indices, land cover, fire detection, snow cover, ocean color.

**VIIRS (Visible Infrared Imaging Radiometer Suite)**:
- Successor to MODIS on Suomi-NPP and NOAA satellites.
- 22 bands, 375 m–750 m resolution.
- Daily global coverage.
- Applications: similar to MODIS, improved calibration.

**ASTER (Advanced Spaceborne Thermal Emission and Reflection Radiometer)**:
- 14 bands: 3 VIS/NIR (15 m), 6 SWIR (30 m), 5 TIR (90 m).
- On Terra satellite, 16-day repeat, 60 km swath.
- Free since 2016.
- Applications: mineral mapping, geology, land surface temperature.

**Hyperion (EO-1)**:
- 220 contiguous spectral bands, 0.4–2.5 µm, 30 m resolution.
- 7.5 km swath, 10-day repeat.
- Hyperspectral; limited coverage.
- Applications: mineral mapping, vegetation species discrimination.

**AVIRIS-NG (Airborne Visible/Infrared Imaging Spectrometer — Next Generation)**:
- 425 bands, 0.38–2.5 µm, 5 m resolution.
- Airborne, research missions.
- Applications: mineral mapping, vegetation analysis, environmental monitoring.

**PRISMA (PRecursore IperSpettrale della Missione Applicativa)**:
- Italian hyperspectral satellite, 30 m resolution, 30 km swath.
- 66 bands in SWIR, 240 bands in VIS/NIR.
- Applications: environmental monitoring, agriculture, mineral mapping.

**EnMAP (Environmental Mapping and Analysis Program)**:
- German hyperspectral satellite, 30 m resolution, 30 km swath.
- 224 bands, 0.42–2.45 µm.
- Applications: environmental monitoring, agriculture, mineral mapping.

**EMIT (Earth Surface Mineral Dust Source Investigation)**:
- NASA hyperspectral sensor on ISS.
- 285 bands, 380–2500 nm, 60 m resolution.
- Applications: mineral dust source mapping, geology.

### 4.2 Thermal sensors

**Landsat TIRS (Thermal Infrared Sensor)**:
- 2 bands: 10.8 µm and 12 µm, 100 m resolution (resampled to 30 m).
- Surface temperature, evapotranspiration, fire detection.

**MODIS TIR**:
- Bands at 3.9, 4.0, 8.5, 11.0, 12.0 µm, 1 km resolution.
- Land surface temperature, fire detection.

**ECOSTRESS (ECOsystem Spaceborne Thermal Radiometer Experiment on Space Station)**:
- 5 TIR bands, 70 m resolution.
- Evapotranspiration, water stress, fire detection.

**SLSTR (Sea and Land Surface Temperature Radiometer)**:
- On Sentinel-3 satellites.
- Dual-view TIR, 1 km resolution.
- Sea and land surface temperature.

### 4.3 Microwave sensors

**Sentinel-1 C-SAR**:
- C-band SAR (5.4 GHz, 5.6 cm wavelength).
- 4 modes: Stripmap (5 × 5 m), Interferometric Wide Swath (5 × 20 m), Extra-Wide Swath (20 × 40 m), Wave mode ( ocean wave spectra).
- 6–12 day repeat, dual polarization (VV, VH).
- Free, European Copernicus.
- Applications: land deformation (InSAR), flood mapping, ice velocity, ship detection, agriculture.

**ALOS-2 PALSAR-2**:
- L-band SAR (1.2 GHz, 23.6 cm wavelength).
- 1 m–25 m resolution depending on mode.
- Longer wavelength penetrates vegetation and dry soil.
- Applications: forest biomass, earthquake damage, geological mapping.

**RADARSAT-2**:
- C-band SAR, Canadian Space Agency.
- Quad-polarization, 1–100 m resolution.
- Applications: sea ice, disaster monitoring, agriculture.

**NISAR (NASA-ISRO Synthetic Aperture Radar)**:
- L-band and S-band SAR.
- 5–10 m resolution, global coverage every 12 days.
- Applications: ecosystem dynamics, natural hazards, cryosphere.

**SMAP (Soil Moisture Active Passive)**:
- L-band radiometer and radar.
- Global soil moisture every 2–3 days, 9 km resolution.
- Applications: hydrology, agriculture, weather forecasting.

**SMOS (Soil Moisture and Ocean Salinity)**:
- L-band radiometer.
- Global soil moisture and ocean salinity every 3 days, 40 km resolution.
- Applications: hydrology, climate, oceanography.

### 4.4 Lidar

**GEDI (Global Ecosystem Dynamics Investigation)**:
- NASA lidar on ISS.
- 8 laser beams, 25 m footprint, 60 m along-track.
- Forest structure, biomass, canopy height.

**ICESat-2**:
- NASA laser altimeter.
- 6 laser beams, 0.7 m footprint.
- Ice sheet elevation, sea ice thickness, vegetation height.

**Airborne lidar**:
- High-resolution topographic mapping, bathymetric lidar.
- Applications: flood modeling, archaeological mapping, forest inventory.

## 5. Image processing chain

### 5.1 Level of processing

Satellite data are distributed at multiple processing levels:

- **Level-0**: raw instrument data.
- **Level-1**: radiometrically and geometrically corrected data (sensor geometry).
- **Level-2**: geophysical parameters (surface reflectance, temperature, etc.).
- **Level-3**: gridded, composited, or merged products.

### 5.2 Radiometric calibration

Radiometric calibration converts digital numbers (DN) to physical units (radiance or reflectance):

- **Radiance calibration**: DN → at-sensor radiance (W m⁻² sr⁻¹ µm⁻¹) using calibration coefficients (gain, offset, solar irradiance).
- **Reflectance calibration**: radiance → surface reflectance, accounting for solar geometry and atmospheric effects.
- **Brightness temperature**: for thermal bands, DN → brightness temperature (K) using Planck's law.

### 5.3 Geometric correction

Geometric correction aligns the image to a map projection:

- **Systematic correction**: removes sensor-induced distortions (e.g., Landsat's whiskbroom scanner distortion).
- **Georeferencing**: uses ground control points (GCPs) to warp the image to a coordinate system.
- **Orthorectification**: corrects for topographic relief using a DEM; produces a map-accurate image where features are at their true planimetric positions. Essential for mountainous terrain.
- **Resampling**: nearest neighbor (preserves pixel values), bilinear (smooth), cubic convolution (sharper).

### 5.4 Mosaicking and compositing

- **Mosaicking**: combines multiple images into a seamless product, handling overlapping areas and radiometric differences.
- **Cloud masking**: identifies and removes cloud-contaminated pixels using spectral tests (e.g., Fmask, CFmask) or machine learning.
- **Compositing**: creates cloud-free, seasonally representative images by selecting the best pixels from a time series (e.g., median composite, best-pixel composite). Essential for annual land cover mapping.

### 5.5 Pansharpening and fusion

- **Pansharpening**: combines high-resolution panchromatic with lower-resolution multispectral to produce high-resolution multispectral. Methods include Gram-Schmidt, Brovey transform, principal component analysis (PCA).
- **Data fusion**: combines data from different sensors (e.g., Sentinel-2 + Landsat, optical + SAR) to exploit complementary information. SAR can penetrate clouds; optical provides spectral detail.

## 6. Classification algorithms

### 6.1 Unsupervised classification

Unsupervised methods group pixels into clusters without training data:

- **ISODATA (Iterative Self-Organizing Data Analysis Technique)**: iterative k-means that automatically determines the number of clusters and handles outliers.
- **K-means clustering**: partitions pixels into k clusters minimizing within-cluster variance.
- **Hierarchical clustering**: builds a tree of clusters.

Unsupervised classification is fast and requires no training data but produces clusters that must be interpreted and labeled by the analyst.

### 6.2 Supervised classification

Supervised methods use labeled training data:

- **Maximum likelihood classification (MLC)**: assumes each class has a Gaussian distribution; assigns pixels to the class with highest likelihood. Classic method, still widely used.
- **Support vector machines (SVM)**: finds the optimal hyperplane separating classes in feature space; handles non-linear boundaries with kernel functions. Excellent for high-dimensional hyperspectral data.
- **Random forest (RF)**: ensemble of decision trees; robust to overfitting, handles mixed data types, provides feature importance. The most popular modern classifier for remote sensing.
- **Gradient boosting (XGBoost, LightGBM)**: ensemble of weak learners; often outperforms RF.
- **Convolutional neural networks (CNN)**: deep learning for image classification; learns spatial features automatically. State-of-the-art for many tasks.

### 6.3 Object-based image analysis (OBIA)

OBIA segments the image into homogeneous objects (segments) before classification, rather than classifying individual pixels. Advantages:

- Incorporates spatial context (shape, texture, neighborhood).
- Reduces salt-and-pepper noise.
- Better for high-resolution imagery where pixels are smaller than features.

OBIA is the standard for very high-resolution imagery (e.g., WorldView, Planet) and for complex landscapes.

### 6.4 Deep learning

- **U-Net**: encoder-decoder architecture for semantic segmentation; state-of-the-art for land cover mapping.
- **Fully convolutional networks (FCN)**: pixel-wise classification.
- **Vision transformers (ViT)**: attention-based models for image classification.
- **Self-supervised learning**: learns features from unlabeled data; useful for large unlabeled archives.

Deep learning requires large training datasets and computational resources but achieves state-of-the-art accuracy for many tasks.

## 7. Change detection

### 7.1 Methods

- **Image differencing**: subtracts one image from another; highlights areas of change. Simple but sensitive to radiometric differences.
- **Post-classification comparison**: classifies each date independently and compares the maps; robust but propagates classification errors.
- **Change vector analysis (CVA)**: computes the vector difference between corresponding pixels in multi-dimensional feature space; magnitude indicates change, direction indicates type.
- **Spectral angle mapping (SAM)**: measures the angle between pixel spectra and reference spectra; useful for detecting specific materials (e.g., burn scars, mineral changes).
- **Breakpoints (BFAST, CCDC)**: detects temporal breakpoints in time series; identifies when change occurred.
- **Machine learning change detection**: trains classifiers to distinguish change vs. no-change; requires labeled change examples.

### 7.2 Applications

- Deforestation and forest degradation.
- Urban expansion.
- Agricultural change.
- Disaster damage assessment (floods, earthquakes, wildfires).
- Glacier retreat and ice sheet change.
- Land cover/land use change.

## 8. Hyperspectral mineral mapping

### 8.1 Hyperspectral data

Hyperspectral sensors acquire hundreds of contiguous narrow bands, enabling detailed spectral analysis. Key sensors: Hyperion, AVIRIS-NG, PRISMA, EnMAP, EMIT.

### 8.2 Spectral analysis methods

- **Spectral Angle Mapper (SAM)**: measures the angle between pixel spectra and library spectra; simple, fast, but sensitive to noise.
- **Mixture-Tuned Matched Filtering (MTMF)**: estimates abundance of target minerals while suppressing background; standard for mineral exploration.
- **Linear spectral unmixing**: decomposes pixel spectra into endmember fractions; assumes linear mixing.
- **Non-linear unmixing**: accounts for intimate mixing.
- **Support vector machines (SVM)**: supervised classification of mineral types.
- **Convolutional neural networks (CNN)**: deep learning for mineral classification.
- **Spectral feature fitting (SFF)**: fits absorption features to determine mineral composition.

### 8.3 Applications

- Mineral exploration (lithium, copper, gold, rare earths).
- Geological mapping.
- Environmental mineral dust mapping.
- Soil mineralogy.

## 9. Time series analysis

### 9.1 Vegetation phenology

Phenology is the timing of biological events (green-up, peak, senescence). Remote sensing tracks phenology through vegetation indices:

- **NDVI (Normalized Difference Vegetation Index)**: (NIR − Red)/(NIR + Red).
- **EVI (Enhanced Vegetation Index)**: reduces atmospheric and soil effects.
- **NDWI (Normalized Difference Water Index)**: monitors water content.

### 9.2 Time series methods

- **LandTrendr**: detects trends, breakpoints, and recovery in vegetation time series; widely used for forest disturbance monitoring.
- **BFAST (Breaks For Additive Seasonal and Trend)**: decomposes time series into trend, seasonal, and residual components; detects breakpoints.
- **CCDC (Continuous Change Detection and Classification)**: models temporal trajectories and detects change; used for land cover change.
- **Phenology metrics**: start of season, end of season, peak, amplitude, integrated NDVI.

### 9.3 Applications

- Crop monitoring and yield prediction.
- Drought monitoring.
- Forest disturbance and recovery.
- Phenological shifts due to climate change.
- Invasive species detection.

## 10. Accuracy assessment

### 10.1 Error matrix

The error matrix (confusion matrix) compares classified pixels to reference data:

- **Producer's accuracy**: probability that a pixel of class i is correctly classified (omission error complement).
- **User's accuracy**: probability that a pixel classified as class i is actually class i (commission error complement).
- **Overall accuracy**: proportion of correctly classified pixels.

### 10.2 Kappa coefficient

Cohen's kappa measures agreement beyond chance:

\[
\kappa = \frac{p_o - p_e}{1 - p_e}
\]

where \(p_o\) is observed agreement and \(p_e\) is expected agreement by chance. Kappa > 0.8 is considered excellent, 0.6–0.8 substantial, 0.4–0.6 moderate.

### 10.3 Confidence intervals

Accuracy estimates should include confidence intervals. For overall accuracy, the binomial confidence interval is common; for class-specific accuracies, bootstrap methods are preferred.

### 10.4 Best practices

- Use an independent reference dataset (not the training data).
- Stratified random sampling of reference points.
- Sufficient sample size (typically 50–100 points per class).
- Report producer's, user's, and overall accuracy with confidence intervals.
- Consider spatial autocorrelation in reference points.

## 11. Data archives and access

### 11.1 Major archives

- **USGS EarthExplorer** (earthexplorer.usgs.gov): Landsat, ASTER, MODIS, and other USGS data. Free registration.
- **NASA Earthdata** (earthdata.nasa.gov): MODIS, VIIRS, ECOSTRESS, GEDI, ICESat-2, and other NASA data. Free registration.
- **Copernicus Data Space** (dataspace.copernicus.eu): Sentinel-1, Sentinel-2, Sentinel-3. Free registration.
- **ESA Earth Online** (earth.esa.int): ESA missions (Envisat, CryoSat, etc.).
- **USGS/NASA LP DAAC** (lpdaac.usgs.gov): Land Processes Distributed Active Archive Center — MODIS, VIIRS, Landsat products.
- **NSIDC DAAC** (nsidc.org): snow and ice data.
- **ORNL DAAC** (ornldaac.ornl.gov): biogeochemical data.
- **Google Earth Engine** (earthengine.google.com): cloud-based processing of petabytes of satellite data; free for research.
- **Microsoft Planetary Computer** (planetarycomputer.microsoft.com): cloud-based access to satellite data.

### 11.2 Access methods

- **Direct download**: most archives provide direct download of scenes.
- **API**: programmatic access (e.g., Google Earth Engine API, USGS API, Copernicus API).
- **Cloud processing**: Google Earth Engine, Microsoft Planetary Computer allow server-side processing without downloading data.
- **Virtual rasters**: tools like rasterio, xarray, and GDAL support reading remote data without downloading.

## 12. Radar and microwave remote sensing in depth

Microwave remote sensing deserves separate treatment because its physics, geometry, and information content differ fundamentally from optical systems.

### 12.1 Backscatter mechanisms

A radar transmits microwave pulses and measures the fraction of energy scattered back to the antenna — the **backscatter coefficient** (σ⁰). Backscatter depends on:

- **Surface roughness** relative to wavelength: smooth surfaces (calm water, bare soil) act as specular reflectors, sending energy away from the sensor (low σ⁰); rough surfaces scatter in all directions including back to the sensor (high σ⁰).
- **Dielectric constant**: water has a high dielectric constant (~80) versus dry soil (~3–5); even small moisture changes produce large backscatter changes, which is why SAR is so effective for flood mapping and soil moisture.
- **Penetration**: longer wavelengths penetrate deeper. L-band (~23 cm) penetrates vegetation canopies to the ground surface; C-band (~5.6 cm) interacts with the upper canopy; X-band (~3 cm) with the outermost layer. This is why L-band is preferred for biomass and ALOS-2/NISAR emphasize it.
- **Polarization**: HH (horizontal transmit/receive), VV, HV, VH. Cross-polarization (HV/VH) is sensitive to volume scattering (vegetation, snow); co-polarization is sensitive to surface scattering.

### 12.2 SAR imaging geometry

Unlike optical pushbroom scanners, SAR uses the along-track motion of the platform to synthesize a large aperture — hence **synthetic aperture radar**. The antenna points sideways (side-looking), so layover, foreshortening, and shadow occur in mountainous terrain. Radar images are in **slant range**, not ground range; terrain correction (orthorectification) is essential for mountainous regions. Speckle — the granular noise caused by coherent interference from many scatterers — is the characteristic image artifact, reduced by multi-look processing or despeckling filters.

### 12.3 Interferometric SAR (InSAR)

When two SAR images of the same area are acquired from slightly different positions, their phase difference encodes the path-length difference, which translates to surface elevation or displacement. **Differential InSAR (DInSAR)** measures surface deformation at millimeter precision — the method behind earthquake fault mapping, volcano deformation monitoring, land subsidence tracking, and glacier velocity measurement. Sentinel-1's regular revisit makes it the workhorse of operational InSAR. Limitations include atmospheric phase delays (water vapor causes apparent deformation) and decorrelation over vegetated or rapidly changing surfaces.

### 12.4 Polarimetry and tomography

**Polarimetric SAR** transmits and receives in multiple polarizations, enabling decomposition of backscatter into surface, double-bounce, volume, and helix scattering mechanisms — powerful for land-cover and geologic mapping. **Tomographic SAR** uses multiple baselines to reconstruct the vertical structure of scattering — research-stage for vegetation and snow studies.

### 12.5 Passive microwave

**Radiometers** (SMAP, SMOS, AMSR2) measure naturally emitted microwave radiation. Because emissivity is low for water and high for dry soil, microwave brightness temperature is sensitive to soil moisture and ocean salinity. The long wavelengths penetrate clouds and moderate vegetation, giving global coverage day and night. Retrieval algorithms invert brightness temperature to geophysical parameters using emission models.

## 13. LiDAR principles

LiDAR (Light Detection and Ranging) is an active optical technique: a laser pulse is transmitted, and the time-of-flight of the returned echo gives distance. Because laser pulses are short, the return waveform encodes vertical structure.

- **Discrete-return LiDAR** records individual echoes; **full-waveform LiDAR** records the entire return signal, allowing separation of ground, canopy, and intermediate returns.
- **Airborne LiDAR** produces point clouds with ~10–30 points/m² in typical surveys; used for bare-earth DEMs, forest canopy metrics, and archaeological feature detection (e.g., Maya sites under jungle canopy).
- **Spaceborne LiDAR** (ICESat-2, GEDI) provides global coverage but sparse sampling — ICESat-2's photon-counting ATLAS instrument detects single photons, enabling 0.7 m footprints along six beams.
- **Bathymetric LiDAR** uses green light (532 nm) that penetrates clear water to map shallow seabeds and riverbeds.

## 14. Thermal remote sensing in depth

Thermal infrared sensing measures emitted radiation. Because emitted radiance follows Planck's law, converting DN to temperature requires knowing emissivity — a surface property ranging from ~0.95–0.99 for most natural surfaces but lower for bare metal. **Land surface temperature (LST)** products apply emissivity corrections using NDVI-based or ASTER spectral emissivity methods. Applications include evapotranspiration estimation (via surface energy balance models), urban heat island mapping, wildfire monitoring, geothermal anomaly detection, and volcanic monitoring. ECOSTRESS provides high-resolution (70 m) LST from the ISS; Landsat TIRS provides 100 m LST globally every 16 days; MODIS provides daily 1 km LST.

Thermal remote sensing of the atmosphere uses the same physics: temperature sounding retrieves vertical temperature profiles from TIR radiances using weighting functions; this underpins numerical weather prediction data assimilation.

## 15. Data formats, resolution, and quality metrics

### 15.1 Common data formats

- **GeoTIFF**: the standard for raster geospatial data — embeds georeferencing tags, supports compression.
- **HDF4/HDF5**: used by NASA missions (MODIS, VIIRS) for multi-band, multi-resolution swath data.
- **netCDF**: used for climate and model data; self-describing, supports subsetting.
- **COG (Cloud-Optimized GeoTIFF)**: GeoTIFF organized for efficient HTTP range requests; enables partial reads from cloud archives.
- **Zarr**: chunked array storage for cloud-native analysis.

### 15.2 Resolution types

- **Spatial**: ground sampling distance — 0.3 m (WorldView) to 1 km (MODIS).
- **Spectral**: number and width of bands — multispectral (3–15 bands) vs. hyperspectral (100–400 bands).
- **Temporal**: revisit frequency — minutes (GOES) to weeks (Landsat) to never (one-time surveys).
- **Radiometric**: bit depth (8–16 bits) and signal-to-noise ratio; determines sensitivity to subtle spectral differences.

### 15.3 Image quality issues

- **Geometric errors**: misregistration between bands or dates; must be corrected before comparison.
- **Radiometric errors**: calibration drift, detector differences (e.g., Landsat 7 ETM+ SLC-off gaps).
- **Atmospheric contamination**: clouds, haze, aerosols — cloud masking is essential.
- **BRDF effects**: bidirectional reflectance varies with sun-sensor geometry; significant for coarse-resolution daily products.

## 16. Vegetation and water indices

Indices compress multi-band information into single metrics optimized for specific applications:

- **NDVI** = (NIR − Red)/(NIR + Red): greenness/vegetation vigor. Saturates at high biomass; affected by soil background.
- **EVI** = 2.5 × (NIR − Red)/(NIR + 6×Red − 7.5×Blue + 1): reduces atmospheric and soil effects; better in high-biomass regions.
- **NDWI (McFeeters)** = (Green − NIR)/(Green + NIR): surface water; **NDMI** (NIR − SWIR)/(NIR + SWIR): vegetation water content.
- **SAVI**: soil-adjusted vegetation index for sparse vegetation.
- **NBR** (Normalized Burn Ratio): (NIR − SWIR2)/(NIR + SWIR2): burn severity mapping.
- **Albedo**: surface reflectance integrated over the solar spectrum; derived products from MODIS (MCD43).

Index-based change detection (e.g., differencing NDVI time series) underpins operational drought monitoring (USDM, FEWS NET) and agricultural assessment (USDA CropScape).

## 17. Open Questions

- **How to handle mixed-pixel problems in heterogeneous landscapes?** Spectral unmixing helps but assumes linear mixing; intimate mixing and nonlinear effects remain challenging.
- **How to scale up high-resolution classifications to regional/global extent?** Deep learning models trained on limited data may not generalize; transfer learning and self-supervised approaches are active research areas.
- **How to integrate multi-sensor, multi-temporal data optimally?** Data fusion, harmonization, and spatiotemporal modeling are active research areas.
- **How to quantify uncertainty in remote sensing products?** Most products lack rigorous uncertainty estimates; propagating uncertainty through downstream analyses is an open problem.
- **How to make remote sensing accessible to non-experts?** Cloud platforms (Google Earth Engine, Microsoft Planetary Computer) lower barriers but require technical skills.

## 18. Further Reading

### Foundational texts

- Jensen, J. R. *Remote Sensing of the Environment: An Earth Resource Perspective*. Pearson, 2007. Comprehensive textbook.
- Campbell, J. B., and Wynne, R. H. *Introduction to Remote Sensing*. Guilford Press, 2011. Standard introductory text.
- Lillesand, T., Kiefer, R. W., and Chipman, J. *Remote Sensing and Image Interpretation*. Wiley, 2015. Classic remote sensing text.
- Richards, J. A., and Jia, X. *Remote Sensing Digital Image Analysis*. Springer, 2006. Image processing and classification.
- Elachi, C., and van Zyl, J. *Introduction to the Physics and Techniques of Remote Sensing*. Wiley, 1986. Physics of remote sensing.

### Key papers and resources

- USGS Spectral Library: https://speclab.cr.usgs.gov/spectral-lib.html
- NASA Earthdata: https://www.earthdata.nasa.gov/
- Google Earth Engine: https://earthengine.google.com/
- Copernicus Data Space: https://dataspace.copernicus.eu/
- Landsat missions: https://www.usgs.gov/landsat-missions
- Sentinel missions: https://sentinel.esa.int/
- MODIS: https://modis.gsfc.nasa.gov/
- GEDI: https://gedi.umd.edu/
- ICESat-2: https://icesat-2.gsfc.nasa.gov/
- NISAR: https://nisar.jpl.nasa.gov/
- SMAP: https://smap.jpl.nasa.gov/
- SMOS: https://www.esa.int/Applications/Observing_the_Earth/SMOS
