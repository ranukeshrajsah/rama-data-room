---
title: "Multispectral and Hyperspectral Remote Sensing for Earth Sciences"
authoring_agent: AG-W3M
date: 2026-11-24
status: first_pass
kind: treatise
department: 29 — Earth Science Methods, Instruments & Experimentation
path: remote_sensing/multispectral_hyperspectral_remote_sensing.md
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/remote_sensing/multispectral_hyperspectral_remote_sensing.md
document_type: document
last_reviewed: 2026-11-24
---

# Multispectral and Hyperspectral Remote Sensing for Earth Sciences

Remote sensing is the science and art of acquiring information about Earth's surface without direct physical contact, using electromagnetic radiation reflected or emitted by materials. In earth sciences, multispectral and hyperspectral sensors provide systematic, repeatable, and spatially extensive measurements of minerals, vegetation, water, and soils. Multispectral systems record a handful of relatively broad spectral bands; hyperspectral systems record hundreds of narrow contiguous bands that approximate a continuous spectrum. Hyperspectral data are sometimes called imaging spectroscopy because each image pixel contains a spectrum analogous to that produced by a laboratory spectrometer.

The power of spectral remote sensing lies in the fact that every material absorbs and reflects electromagnetic energy at wavelengths determined by its chemical composition and physical structure. Iron oxides absorb in the visible and shortwave infrared, carbonate minerals have diagnostic absorptions near 2.33 µm, vegetation is strongly absorbing in the visible (because of chlorophyll) and strongly reflective in the near infrared (because of leaf internal structure), and silicate minerals show absorption features in the shortwave infrared and thermal infrared. By measuring these spectral patterns from orbit or aircraft, geoscientists can map lithology, alteration halos, hydrothermal systems, vegetation health, soil moisture, and the environmental consequences of earthquakes and landslides.

This treatise reviews the electromagnetic regions relevant to earth observation, the spectral signatures of common earth materials, atmospheric correction, the major sensor systems, spectral libraries, classification algorithms, mineral mapping applications, vegetation indices, change detection, data fusion and pansharpening, and accuracy assessment.






## 1. The electromagnetic spectrum in earth observation

Earth-observing remote sensing uses portions of the electromagnetic spectrum spanning roughly 0.4 µm to 14 µm in wavelength. The spectrum is conventionally divided into regions defined by wavelength and by the physical phenomena that dominate interaction with matter.

### 1.1 Visible (VIS), 0.4–0.7 µm

Visible light is the region in which solar illumination is strongest and in which human vision operates. Spectral bands in this region — typically blue (0.45–0.50 µm), green (0.53–0.59 µm), and red (0.64–0.67 µm) — discriminate iron minerals, vegetation vigor, water depth, and sediment transport. Chlorophyll absorbs strongly in the blue and red and reflects green, which is why healthy vegetation appears green. Ferric iron (hematite, goethite) has broad absorptions in the blue-green and yellow-orange. Turbidity and algal blooms alter the spectral signature of water in the visible and near infrared.

### 1.2 Near infrared (NIR), 0.7–1.4 µm

Beyond the red edge (~0.7 µm), healthy vegetation reflects strongly in the near infrared because of multiple scattering within leaf mesophyll cells. This red-edge response is the foundation of vegetation indices such as NDVI. In geology, the near infrared carries the first overtone absorption features of hydroxyl-bearing minerals: clays, micas, and carbonates show subtle absorptions between 0.7 and 1.4 µm. Water absorbs increasingly strongly toward 1.4 µm, making the near infrared useful for mapping surface water and for discriminating wet from dry soils.

### 1.3 Shortwave infrared (SWIR), 1.4–3.0 µm

The SWIR is the richest region for mineral mapping. Molecular vibrations of OH, CO3, NH4, and sulfate groups produce diagnostic absorption features at characteristic wavelengths. Key absorptions include: hydroxyl and Al-OH in clays and micas near 2.16–2.21 µm; Mg-OH in chlorite, serpentine, and dolomite near 2.30–2.33 µm; carbonate absorptions near 2.33–2.35 µm; and water-related absorptions near 1.9 µm. The strength, wavelength position, and shape of these features encode mineral identity, crystallinity, and chemical substitution (for example Al versus Fe versus Mg occupancy of octahedral sites in clay minerals). Most airborne hyperspectral mineral mapping is built on SWIR absorptions.

### 1.4 Midwave infrared (MWIR), 3–5 µm

The MWIR contains thermal emission from warm Earth surfaces and atmospheric windows at roughly 3–5 µm. Thermal sensors such as ASTER band 5 (8.125–8.475 µm is actually TIR; the MWIR window near 3–5 µm is used by some airborne sensors and MODIS bands 20–25). Emissivity in the MWIR is informative for silicate rock discrimination, quartz content, and high-temperature features such as active lava and wildfires. The region is heavily affected by atmospheric water vapor, so airborne or high-altitude platforms are generally required.

### 1.5 Thermal infrared (TIR), 8–14 µm

The thermal infrared is dominated by emitted rather than reflected radiation. Earth surfaces radiate as approximate gray bodies with brightness temperatures that depend on surface temperature and emissivity. Atmospheric windows exist near 8–9 µm, 10–11 µm, and 11.5–12.5 µm. TIR remote sensing maps land surface temperature, volcanic heat, geothermal anomalies, and — through emissivity spectroscopy — silicate mineralogy, carbonate abundance, and quartz content. Day-night differences in TIR are exploited in change detection of volcanic and geothermal activity. Water has very high emissivity (~0.99) in the TIR, which makes it easy to separate from most land surfaces.

### 1.6 Microwave and radar

Although not the focus of this treatise, radar (microwave, ~1 mm–1 m) deserves mention because multispectral optical data are frequently fused with SAR for all-weather mapping. Radar is sensitive to surface roughness, moisture, and structure rather than chemistry, and complements optical spectroscopy rather than replacing it.

## 2. Spectral signatures of earth materials

A spectral signature is the reflectance or emittance of a material as a function of wavelength, measured under defined illumination and viewing geometry. Signatures are controlled by electronic transitions (absorption in the visible and near UV by transition metals and charge-transfer processes), vibrational transitions (absorption in the NIR, SWIR, and TIR by molecular bonds), and physical scattering (grain size, porosity, surface roughness, intimate versus areal mixing).

### 2.1 Minerals

Mineral spectra are the foundation of hyperspectral mineral mapping. A single rock may contain quartz (featureless in the SWIR), feldspar, mica, clay, carbonate, iron oxides, and amphibole, each contributing absorptions. The diagnostic features are narrow — tens of nanometers wide — which is why only hyperspectral sensors can resolve them. Library spectra show that, for example, kaolinite has a doublet of Al-OH absorptions near 2.16 and 2.20 µm, illite shows a single Al-OH absorption near 2.20 µm with a shoulder near 2.33 µm, montmorillonite shows a broader Al-OH feature near 2.21 µm, and chlorite shows a Mg-OH feature near 2.33 µm. Kaolinite's well-separated doublet distinguishes it from illite and montmorillonite, which matters because different clay minerals form under different alteration conditions.

Iron oxide minerals (hematite, goethite) produce strong visible absorptions: hematite absorbs broadly in the blue-green with a reflectance rise toward red, producing the classic red coloration of gossans and lateritic soils; goethite shows a yellow-brown signature with a characteristic absorption near 0.9 µm and a reflectance peak in the green-yellow. Malachite and other copper minerals have diagnostic green-blue spectra in the visible. Carbonates (calcite, dolomite) show a sharp CO3 absorption near 2.33 µm for calcite that shifts toward shorter wavelength and broadens in dolomite; this shift has been used to map carbonate mineralogy and to detect Mg substitution.

Spectra are not fixed: grain size, crystallinity, and intimate mixing with other phases alter absorption depth and width. Fine-grained, well-crystalline kaolinite has deeper absorptions than poorly crystalline kaolinite; intimate mixtures produce nonlinear spectral combinations. This is why field spectroscopy and laboratory measurements of the actual rock types in a study area are essential — library spectra provide a starting point, not a final answer.

### 2.2 Rocks and lithologies

Lithological mapping exploits combinations of mineral absorptions and broadband color. Granitic rocks are typically bright in the visible and SWIR with weak clay absorptions, unless weathered; basalts are dark in the visible with Fe-bearing mineral absorptions and distinctive TIR emissivity; sandstones are bright and spectrally flat in the visible-NIR but may show carbonate or clay features if cemented or weathered; shales are dark with strong clay absorptions; limestones show the carbonate feature near 2.33 µm and high emissivity contrast in the TIR. Spectral unmixing and classification algorithms map these combinations at pixel scale.

### 2.3 Vegetation

Vegetation spectra are dominated by three features: strong visible absorption by chlorophyll and carotenoids (blue ~0.45 µm and red ~0.66 µm), a sharp red edge between ~0.68 and 0.75 µm marking the transition from absorption to reflection, and high NIR reflectance (~0.8–1.3 µm) caused by scattering in leaf cell structure. Leaf water content produces absorptions near 1.4 and 1.9 µm; lignin and cellulose produce features near 2.1 and 2.3 µm in dried vegetation. Stress reduces chlorophyll (less red absorption), changes leaf structure (reduced NIR reflectance), and alters water content — all detectable spectrally before visible symptoms appear. Hyperspectral sensors can even discriminate vegetation species and detect biochemical parameters such as nitrogen and lignin through subtle absorption features.

### 2.4 Water

Clear water is nearly black in the visible-NIR beyond ~0.75 µm because of strong absorption by water itself. In the visible, water reflects blue-green and absorbs red, producing the blue color of clear ocean water. Sediment-laden water shows higher visible reflectance and altered color (brown, green); chlorophyll and suspended particles produce the green of algal blooms; dissolved organic matter darkens water in the blue. Water bodies are typically separated from land by near-zero NIR reflectance, forming the basis of water indices such as NDWI and MNDWI. Thermal infrared distinguishes warm surface water from cool deep water and detects thermal plumes from industrial discharge or submarine groundwater.

### 2.5 Soils and regolith

Soil spectra are mixtures of mineral, organic matter, moisture, and iron oxide signatures. Fresh mineral surfaces dominate in arid regions; organic matter darkens spectra and suppresses mineral features in temperate soils; moisture deepens water absorptions at 1.4 and 1.9 µm. In exploration geology, soil and regolith spectra record the dispersion of minerals from underlying bedrock — gossans, carbonate staining, and clay alteration halos all leave spectral footprints detectable from the air.

## 3. Atmospheric correction

Atmospheric correction converts at-sensor radiance measured by the sensor into surface reflectance or emittance, removing the effects of atmospheric scattering, absorption, and emission. This is the most critical preprocessing step for quantitative hyperspectral analysis because the atmosphere imprints its own spectral features — water vapor absorptions near 0.94, 1.14, 1.38, 1.9, and 2.7 µm, oxygen at 0.76 µm, CO2 near 2.0 and 2.7 µm — that can mimic or mask mineral absorptions. The standard approach estimates atmospheric parameters (aerosol optical depth, water vapor, visibility) and inverts a radiative transfer model.

### 3.1 Physics-based radiative transfer models

The foundation of atmospheric correction is a radiative transfer code that computes top-of-atmosphere radiance given surface reflectance and atmospheric state. Widely used models include 6S (Second Simulation of a Satellite Signal in the Solar Spectrum), MODTRAN, and the community codes now distributed through the 6S successor projects. These models require atmospheric profiles (temperature, pressure, water vapor, aerosols), solar geometry, sensor spectral response, and viewing geometry. They solve the equation of radiative transfer approximately, using correlated-k or line-by-line absorption coefficients, Rayleigh and Mie scattering, and surface bidirectional reflectance distribution functions where available.

### 3.2 Operational atmospheric correction algorithms

**FLAASH** (Fast Line-of-sight Atmospheric Analysis of Spectral Hypercubes) is an ENVI module that estimates and removes atmospheric effects from airborne and satellite hyperspectral data. It fits the observed spectrum to a MODTRAN-derived lookup table, estimating aerosol optical depth and water vapor column, and then inverts the model to retrieve surface reflectance. FLAASH works well for clear-sky data with reasonable signal-to-noise and is the standard correction for AVIRIS, Hyperion, PRISMA, EnMAP, and EMIT products.

**ATCOR** (Atmospheric CORrection) is a commercial package that performs atmospheric correction for airborne and satellite sensors using MODTRAN-based radiative transfer. It offers several levels of correction: a simple empirical line approach, a full radiative transfer inversion (ATCOR-3), and specialized modules for water vapor retrieval and BRDF effects. ATCOR is widely used in the commercial hyperspectral industry and for sensors like APEX, CASI, and HySpex.

**6S** itself is used as a building block: users run 6S for each image band under appropriate atmospheric conditions, build a look-up table, and invert to surface reflectance. The **QUAC** (Quick Atmospheric Correction) algorithm in ENVI provides an empirical alternative that does not require atmospheric parameters, using the image's own darkest pixels to estimate the atmosphere — fast but less accurate than physics-based methods.

### 3.3 Empirical and hybrid methods

The empirical line method (ELM) uses field spectra of known targets (e.g., bright and dark calibration panels) measured simultaneously with image acquisition to derive a linear or quadratic relationship between at-sensor and surface reflectance. ELM is highly accurate when good calibration targets are available but does not generalize across scenes or atmospheres. Internal average relative reflectance (IARR) methods normalize each pixel's spectrum to a scene mean. For multispectral sensors with few bands, simpler corrections — dark object subtraction (DOS), histogram matching, or atmospheric invariants — are common.

Modern operational products (e.g., from Landsat, Sentinel-2, MODIS) are delivered with atmospheric correction already applied by the data provider, using algorithms such as LaSRC (Landsat Surface Reflectance Code), Sen2Cor (for Sentinel-2), and the MODIS atmospheric correction. Users working with Level-1 products must apply their own correction.

## 4. Sensor systems

Hyperspectral and multispectral sensors are deployed on aircraft, the International Space Station, and free-flying satellites. They differ in spectral coverage, spatial resolution, swath width, revisit time, and signal-to-noise ratio.

### 4.1 Airborne hyperspectral systems

**AVIRIS** (Airborne Visible/Infrared Imaging Spectrometer) was developed at NASA's Jet Propulsion Laboratory and has been the reference airborne hyperspectral sensor for decades. It covers 0.4–2.5 µm in ~224 contiguous bands with ~10 nm sampling, at ~20 m spatial resolution from typical aircraft altitudes. AVIRIS-class instruments (AVIRIS-NG, the next-generation version) have improved signal-to-noise and coverage. Airborne systems offer high spatial resolution and flexible acquisition but are expensive and limited in coverage.

**HySpex** (Norwegian) and **CASI** (ITRES, Canada) are commercial airborne hyperspectral sensors offering VNIR and SWIR coverage with high spatial resolution for mineral exploration and environmental monitoring.

### 4.2 Spaceborne hyperspectral systems

**EO-1 Hyperion** (NASA, 2000–2017) was the first spaceborne imaging spectrometer, covering 0.4–2.5 µm in 220 bands at 30 m spatial resolution over a 7.7 km swath. Despite its modest signal-to-noise ratio, Hyperion demonstrated that spaceborne hyperspectral mineral mapping was feasible and remains a reference dataset.

**PRISMA** (Italian Space Agency, launched 2019) is a hyperspectral satellite covering 0.4–2.5 µm in ~240 bands at 30 m resolution with a 30 km swath. It provides global coverage and has been used for mineral mapping, agriculture, and coastal studies.

**EnMAP** (German Aerospace Center, launched 2022) is a hyperspectral satellite covering 0.42–2.45 µm in ~224 bands at 30 m resolution with a 30 km swath. It was designed specifically for land and water applications, with improved signal-to-noise over Hyperion.

**EMIT** (Earth Surface Mineral Dust Source Investigation, NASA, installed on the ISS in 2022) is an imaging spectrometer covering 0.38–5.1 µm at ~60 m spatial resolution. Its unique midwave and thermal infrared coverage enables mineral dust characterization, but its ISS orbit gives limited revisit and fixed viewing geometry.

**DESIS** (DLR Earth Sensing Imaging Spectrometer, launched 2018) covers 0.4–1.0 µm in ~235 bands at 30 m resolution — a VNIR-only hyperspectral sensor on the MUSES platform. DESIS is optimized for vegetation, coastal, and inland water applications where SWIR is less critical.

**GF-5** (China) carries the AHSI hyperspectral imager covering 0.4–2.5 µm; **HISUI** (Japan) covers 0.4–2.5 µm at 30 m. Hyperspectral capability is expanding rapidly with missions such as CHIME (ESA) and NASA's SBG (Surface Biology and Geology) planned for the 2030s.

### 4.3 Multispectral satellite systems

**Landsat** (NASA/USGS) provides the longest continuous Earth observation record. Landsat 8/9 OLI (Operational Land Imager) records 9 bands including coastal aerosol, blue, green, red, NIR, SWIR1, SWIR2, pan (0.50–0.68 µm), and TIR bands at 15–100 m resolution with a 16-day revisit. OLI's SWIR bands at 1.57–1.65 and 2.11–2.29 µm capture some mineral absorption features, enabling lithological mapping at moderate spectral resolution.

**Sentinel-2** (ESA/Copernicus) provides 13 bands including four 10 m bands (visible, NIR), six 20 m bands (including three SWIR bands and red edge), and three 60 m bands, with a 5-day revisit from the twin S2A/S2B constellation. Sentinel-2's red-edge bands and SWIR bands make it excellent for vegetation monitoring and some geological applications, though its ~6 SWIR bands cannot resolve the narrow mineral features that hyperspectral sensors capture.

**MODIS** (NASA, Terra/Aqua) provides daily global coverage in 36 bands from 0.4–14.5 µm at 250 m–1 km resolution. MODIS is the workhorse for global vegetation, fire, aerosol, and land surface temperature monitoring, but its broad bands limit geological applications.

**ASTER** (NASA/METI, Terra) provides 14 bands: three VNIR (15 m, including a stereo pair for DEM generation), six SWIR (30 m), and five TIR (90 m). ASTER's SWIR bands were designed for mineral mapping — they capture carbonate, clay, and iron oxide features — and its TIR bands enable silicate emissivity mapping. Though the SWIR detectors failed in 2008, the VNIR and TIR instruments continue to operate, and the archive remains invaluable.

## 5. Spectral libraries

Spectral libraries provide reference spectra for minerals, rocks, soils, vegetation, and man-made materials measured under controlled laboratory conditions. They are essential for classification and unmixing because they establish the spectral endmembers against which image spectra are compared.

The **USGS Spectral Library** (Version 7, hosted by the USGS Spectroscopy Laboratory) contains spectra of minerals, rocks, soils, vegetation, and man-made materials measured in the 0.2–200 µm range using multiple instruments. The **ASTER Spectral Library** (versions 1–3) provides spectra resampled to ASTER bandpasses for direct comparison with ASTER imagery. The **JPL spectral library** (now part of the USGS library collection) contains spectra collected for the AVIRIS program and hyperspectral research. The **ECOSTRESS** spectral library provides vegetation and soil spectra measured from the space station. **Splib08** and related libraries extend coverage to thermal infrared.

Field spectroscopy — measuring spectra in situ with portable spectrometers such as the ASD FieldSpec, SVC HR-1024i, or Spectra Vista SIRIS — bridges the gap between laboratory libraries and image data. Field spectra account for illumination geometry, atmospheric path effects at ground level, and the actual materials present. Best practice is to collect field spectra during or near image acquisition under conditions matching the sensor's viewing geometry.

## 6. Classification algorithms

Spectral classification assigns each pixel to a material class based on its spectrum. The choice of algorithm depends on the number of classes, the availability of training data, the spectral complexity, and the computational resources.

### 6.1 Spectral matching and feature-based methods

**Spectral Angle Mapper (SAM)** computes the spectral angle between each pixel spectrum and reference endmember spectra in n-dimensional space. The angle is insensitive to illumination intensity (which scales reflectance) but sensitive to spectral shape. SAM works well when classes have distinct spectral shapes and does not require training data — endmembers come from libraries or field spectra. Its limitation is that it cannot handle mixtures or classes with similar shapes.

**Spectral Information Divergence (SID)** is a probabilistic measure of spectral similarity based on information theory. It treats spectra as probability distributions and computes the divergence between them. SID is often more discriminative than SAM for minerals with similar shapes but different absorption depths, and it is less sensitive to noise in low-reflectance bands.

**Mixture Tuned Matched Filtering (MTMF)** combines spectral matching with linear unmixing. It first performs a matched filter to estimate the abundance of a target endmember, then uses an infeasibility measure to identify pixels that are statistically unlikely to contain the target. MTMF produces maps of mineral abundance and confidence, making it powerful for detecting trace minerals in mixed pixels. It was developed for AVIRIS mineral mapping and has been widely applied to hydrothermal alteration studies.

### 6.2 Machine learning methods

**Support Vector Machines (SVM)** find the optimal hyperplane separating classes in spectral space. SVM handles high-dimensional data well, works with limited training samples, and can use nonlinear kernels (radial basis function) for complex class boundaries. SVM has been widely used for lithological classification and mineral mapping, often outperforming traditional classifiers when training data are limited but representative.

**Random Forest** is an ensemble of decision trees trained on bootstrap samples with random feature subsets. It handles high-dimensional data, provides feature importance rankings, is robust to noise and outliers, and produces probability estimates. Random forest has become a standard for land cover classification with multispectral and hyperspectral data, and it scales well to large datasets.

**Convolutional Neural Networks (CNN)** learn spectral-spatial features automatically from image patches. CNNs can exploit spatial context (textures, spatial patterns) that pixel-based classifiers ignore, and they have achieved state-of-the-art results in land cover classification, mineral mapping, and change detection. Deep learning requires large training datasets and significant computational resources but can discover subtle spectral-spatial patterns that traditional algorithms miss.

**Linear unmixing** models each pixel spectrum as a linear combination of endmember spectra plus noise. It estimates the abundance of each endmember and produces fraction maps. Linear unmixing assumes intimate mixing is negligible and that endmembers are spectrally distinct; nonlinear unmixing methods (e.g., kernel-based, intimate mixing models) handle more complex cases. **Vertex Component Analysis (VCA)** and **N-FINDR** are algorithms for automatically extracting endmembers from image data when field spectra are unavailable.

## 7. Mineral mapping applications

Hyperspectral remote sensing has transformed mineral exploration by enabling detection of alteration minerals that indicate hydrothermal systems, ore deposits, and geothermal resources — often before any drilling.

### 7.1 Hydrothermal alteration zones

Porphyry copper, epithermal gold, and other hydrothermal ore deposits produce zoned alteration halos: a central potassic zone (K-feldspar, biotite), surrounded by phyllic (sericite/illite), argillic (clay), and propylitic (chlorite, epidote, carbonate) zones. Each zone has a distinctive mineral assemblage with characteristic SWIR absorptions. Hyperspectral mapping detects the distribution of these minerals, their abundance, and their spatial relationships — propylitic halos can extend kilometers beyond the ore body, making them detectable targets.

Advanced argillic alteration (alunite, pyrophyllite, kaolinite, dickite) forms in the acid leached cores of high-sulfidation systems and is spectrally distinctive. Kaolinite's doublet near 2.16/2.20 µm is a key indicator. Illite crystallinity (measured by the depth and width of the 2.2 µm absorption) correlates with temperature and proximity to mineralization. Hyperspectral sensors have mapped alteration zones in the Andes, the Arabian Shield, and the southwestern United States with spatial detail impossible from field mapping alone.

### 7.2 Lithological mapping

Regional lithological mapping uses spectral classification and unmixing to distinguish rock types based on their mineral assemblages. In arid regions with good exposure, hyperspectral data can map granite, gneiss, schist, basalt, sandstone, limestone, and shale at 10–30 m resolution. Carbonate vs. silicate discrimination uses the 2.33 µm absorption; mafic vs. felsic discrimination uses TIR emissivity and visible color. Spectral unmixing reveals sub-pixel lithological variations in mixed terrain.

### 7.3 Geothermal and volcanic systems

Hyperspectral mineral mapping identifies clay minerals (montmorillonite, illite, kaolinite) that form through hydrothermal alteration of volcanic rocks. The spatial distribution and composition of these clays indicates the temperature and intensity of hydrothermal activity — a proxy for geothermal potential. EMIT and PRISMA have been used to map alteration around geothermal fields and active volcanoes.

### 7.4 Environmental applications

Hyperspectral data map acid mine drainage (using iron oxide and sulfate minerals), map asbestos minerals (chrysotile, tremolite) in ultramafic terranes, detect hydrocarbon seepage through vegetation stress, and monitor coastal sediment composition. Mining waste, tailings, and smelter emissions leave spectral signatures detectable from orbit.

## 8. Vegetation indices

Vegetation indices compress multispectral data into a single number that correlates with vegetation properties. They exploit the contrast between red absorption and NIR reflectance.

### 8.1 NDVI — Normalized Difference Vegetation Index

NDVI = (NIR − Red) / (NIR + Red). It ranges from −1 to +1, with healthy vegetation typically 0.2–0.8, bare soil ~0.1–0.2, and water ~0. NDVI is the most widely used vegetation index globally, applied in MODIS, Landsat, and Sentinel-2 products. Its limitations include saturation in dense vegetation, sensitivity to soil background, and atmospheric effects.

### 8.2 EVI — Enhanced Vegetation Index

EVI = 2.5 × (NIR − Red) / (NIR + 6×Red − 7.5×Blue + 1). The blue band corrects for aerosol effects and the coefficients reduce saturation in high-biomass regions. EVI is preferred for tropical forests and dense vegetation where NDVI saturates.

### 8.3 SAVI — Soil-Adjusted Vegetation Index

SAVI = (NIR − Red) / (NIR + Red + L) × (1 + L), where L is a soil adjustment factor (typically 0.5). SAVI minimizes soil brightness effects, making it useful in arid and semi-arid regions where vegetation is sparse and soil background dominates.

### 8.4 NDWI and MNDWI — Water Indices

NDWI = (Green − NIR) / (Green + NIR) highlights water bodies and moisture. MNDWI (Modified NDWI) = (Green − SWIR) / (Green + SWIR) is better for distinguishing water from built-up areas and bare soil. These indices are essential for flood mapping, wetland monitoring, and surface water extent.

### 8.5 Other indices

Additional indices include the Red Edge Position Index (for vegetation stress and species discrimination), the Photochemical Reflectance Index (for photosynthetic efficiency), the Normalized Difference Water Index for vegetation moisture content, and mineral-specific indices for iron oxide (ratio of red to blue), clay (ratio of SWIR bands), and carbonate (ratio involving 2.33 µm absorption). Hyperspectral indices can be tuned to specific absorption features for mineral mapping.

## 9. Change detection

Change detection identifies differences between images acquired at different times. It is fundamental for monitoring deforestation, urbanization, glacier retreat, volcanic activity, landslide deformation, and mineral exploration (e.g., comparing pre- and post-disturbance spectra).

### 9.1 Image differencing and ratioing

The simplest methods subtract or ratio corresponding bands between two images. Band differencing highlights areas of change; band ratioing normalizes for illumination differences. These methods are fast but sensitive to atmospheric differences and require careful preprocessing.

### 9.2 Change vector analysis

Change vector analysis (CVA) computes the magnitude and direction of spectral change in multi-dimensional space. Each pixel's spectral vector difference between dates defines a change vector; its magnitude indicates the amount of change and its direction indicates the type (e.g., vegetation loss vs. gain, mineral alteration). CVA is powerful for distinguishing types of change.

### 9.3 Post-classification comparison

Images are classified independently at each date, and the class maps are compared pixel-by-pixel. This produces a change matrix showing transitions between classes (e.g., forest → urban, water → dry land). It is intuitive and easy to interpret but accumulates classification errors from both dates.

### 9.4 Spectral change detection

For hyperspectral data, spectral change detection compares full spectra or derived features rather than classified labels. Methods include spectral angle difference, matched filter difference, and spectral unmixing difference. These detect subtle changes in mineralogy or vegetation chemistry that broadband classification would miss.

### 9.5 Time series analysis

With repeated acquisitions (e.g., Landsat since 1972, Sentinel-2 since 2015), time series analysis detects trends and phenology. Breakpoint detection identifies abrupt changes (e.g., deforestation, fire); harmonic analysis extracts seasonal cycles; trend analysis quantifies long-term change. Google Earth Engine and similar platforms have democratized time series analysis of satellite data.

## 10. Data fusion and pansharpening

Many sensors provide multispectral bands at moderate resolution and a panchromatic band at higher resolution. Pansharpening fuses them to produce high-resolution multispectral imagery. Methods include:

- **Brovey transform**: simple ratio-based sharpening, works best when spectral bands are well-separated.
- **Gram-Schmidt**: transforms multispectral bands into a new space, substitutes the pan band for the first component, and transforms back.
- **Principal components**: replaces the first principal component with the pan band.
- **Wavelet transform**: decomposes images into frequency components and replaces high-frequency detail with pan band detail, preserving spectral integrity better than component substitution methods.

**Data fusion** also refers to combining different sensors — e.g., fusing optical multispectral with SAR for all-weather mapping, or fusing hyperspectral with LiDAR for structural + spectral information. Fusion algorithms range from simple stacking to sophisticated machine learning approaches that learn the relationships between modalities.

## 11. Accuracy assessment

Classification accuracy is assessed using a confusion matrix comparing predicted classes to reference data (typically field observations or high-resolution imagery). Key metrics include:

- **Overall accuracy**: percentage of correctly classified pixels.
- **User's accuracy**: probability that a pixel classified as class X actually is class X (reliability of the map).
- **Producer's accuracy**: probability that a pixel of class X is correctly classified as X (completeness).
- **Kappa coefficient**: agreement beyond chance, correcting for the probability of random agreement.

For mineral mapping, accuracy assessment requires field validation — collecting spectra and samples at predicted locations to confirm the presence of target minerals. Reference spectra should be collected under conditions matching the image acquisition. Spatial autocorrelation in training and test data can inflate accuracy estimates; test samples should be spatially independent of training samples. For hyperspectral mineral maps, validation typically involves comparing predicted mineral assemblages to field observations, thin section analysis, or laboratory spectra of collected samples.

## 12. Open questions

- How can hyperspectral mineral mapping be validated quantitatively when field access is limited and alteration is subtle?
- What is the optimal spectral resolution for specific mineral discrimination tasks, and can compressive sensing reduce data volume without losing diagnostic features?
- How will the next generation of spaceborne hyperspectral sensors (CHIME, SBG, PRISMA follow-ons) change the economics and coverage of mineral exploration remote sensing?
- Can hyperspectral data detect economically important minerals that have no diagnostic absorption features (e.g., gold, sulfides) only indirectly through alteration footprints?
- What are the best practices for fusing hyperspectral mineral data with geophysical (gravity, magnetic) and geochemical data for integrated mineral systems modeling?
- How does intimate mixing vs. areal mixing affect unmixing accuracy in real geological terrains, and can nonlinear unmixing models be operationalized?

## 13. Further reading

- Goetz, A. F. H., et al. (1985). "Imaging spectrometry for earth remote sensing." *Science* 228, 1147–1153. (Foundational AVIRIS paper.)
- Clark, R. N., et al. (2003). "Imaging spectroscopy: Earth and planetary remote sensing with the USGS Tetracorder and expert systems." *Journal of Geophysical Research* 108(E1). (Tetracorder mineral mapping.)
- Kruse, F. A. (2012). "Mapping surface mineralogy using imaging spectrometry." *Remote Sensing of Environment* 108, 3–25. (Review of hyperspectral mineral mapping.)
- Van der Meer, F. D., et al. (2012). "Multi- and hyperspectral geologic remote sensing: A review." *International Journal of Applied Earth Observation* 14, 112–128.
- USGS Spectral Library Version 7: splib07 (USGS Spectroscopy Laboratory).
- ENVI FLAASH and ATCOR user guides (Harris Geospatial / Bayer). Operational atmospheric correction documentation.
- Boesche, K. N. (1993). "Pixel purity indexing (PPI): The spectral unmixing algorithm." *International Geoscience and Remote Sensing Symposium* proceedings.
- Rogge, D. M., et al. (2007). "Mapping of iron oxides using the false colour composite ratio technique." *International Journal of Remote Sensing* 28, 559–570.
- Asadzadeh, S., et al. (2014). "Assessing and comparing the accuracy of image fusion techniques." *Remote Sensing* 6, 7588–7614.
- Richau, K., et al. (2012). "Comparison of different classification techniques for rock classification using hyperspectral imagery." *ISPRS Archives*.
