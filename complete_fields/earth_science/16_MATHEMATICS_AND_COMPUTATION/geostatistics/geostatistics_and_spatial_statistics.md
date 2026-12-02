---
id: ES-MATH-GEOSTAT-001
title: Geostatistics and Spatial Statistics
department: Earth Sciences Knowledge Corpus — Part 16 Mathematics and Computation
subject: Spatial data types, autocorrelation, variograms, kriging, simulation, interpolation, point-pattern analysis, spatial regression and clustering, uncertainty, software, and applications in Earth science
authoring_agent: AG-W3R
date: 2026-11-24
word_count: 5042
status: first_pass
evidence_notes: Describes established geostatistical and spatial-statistical methods and real software projects. No fabricated citations.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/16_MATHEMATICS_AND_COMPUTATION/geostatistics/geostatistics_and_spatial_statistics.md
document_type: document
last_reviewed: 2026-11-24
---

# GEOSTATISTICS AND SPATIAL STATISTICS






## 1. Purpose and Scope

Earth science is inherently spatial. Ore grades vary through a deposit, soil properties vary across a landscape, groundwater heads vary through an aquifer, contaminant concentrations vary around a plume, and species occur in patterns shaped by environment and dispersal. Spatial statistics and geostatistics are the disciplines that quantify these patterns, predict values at unsampled locations, estimate uncertainty, and test whether observed patterns are consistent with random or structured processes.

This treatise covers the major methods used in Earth-science spatial analysis: the nature of spatial data, measures of spatial autocorrelation, variogram and covariance modeling, kriging and simulation, deterministic interpolation methods, point-pattern analysis, spatial regression and clustering, stratification, uncertainty quantification, spatial cross-validation, software, and applications such as mineral resource estimation, soil mapping, contamination delineation, groundwater interpolation, climate interpolation, and species distribution modeling.

The distinction between **geostatistics** and **spatial statistics** is partly historical and partly methodological. Geostatistics traditionally focuses on random fields and regionalized variables — predicting a continuous property (grade, porosity, soil carbon) from sparse samples while quantifying spatial uncertainty. Spatial statistics is broader: it includes point patterns, lattice and areal data, spatial regression, spatial clustering, and methods for testing hypotheses about spatial processes. In practice, the two overlap heavily, and modern Earth-science workflows use both.

## 2. Spatial Data Types

Spatial data can be represented in several ways, and the representation determines which methods are appropriate.

### 2.1 Point data

Point data consist of observations at specific locations — well samples, boreholes, soil profiles, seismic stations, species occurrence records, weather stations. Points may be regularly spaced (grids), irregularly spaced, clustered, or stratified. Point data are the most common input to kriging and interpolation.

### 2.2 Line data

Lines represent linear features — rivers, roads, faults, pipelines, transects, flight lines. Line data can be used for interpolation along paths, for estimating properties along features, or for spatial indexing and visualization. In geostatistics, lines may represent sample support (e.g., a borehole interval) or constraints (e.g., a known fault).

### 2.3 Polygon (areal) data

Polygons represent areas — parcels, soil map units, administrative regions, catchments, land-cover classes, sampling zones. Polygon data are common in soil mapping, land-use analysis, and spatial epidemiology. Methods for polygon data include areal interpolation, spatial weighting, and hierarchical models.

### 2.4 Raster data

Raster data represent continuous fields as regular grids — digital elevation models, satellite imagery, climate grids, geophysical grids. Raster data are often the output of interpolation or simulation and the input to GIS analysis. Raster methods include resampling, regridding, focal operations, and spatial statistics on grids.

### 2.5 Mixed and irregular data

Many real datasets combine types: point samples, line features, polygons, and rasters. Modern spatial analysis often uses a unified data model (e.g., simple features, GeoPackage, cloud-optimized GeoTIFFs) and handles mixed data through spatial joins, overlays, and hierarchical models.

## 3. Spatial Autocorrelation

Spatial autocorrelation is the tendency for nearby observations to be more similar (positive autocorrelation) or less similar (negative autocorrelation) than distant observations. It is the fundamental property that makes spatial prediction possible.

### 3.1 Moran's I

Moran's I is a global measure of spatial autocorrelation for areal or point data:

$$I = \frac{n}{\sum_i\sum_j w_{ij}} \frac{\sum_i\sum_j w_{ij}(x_i - \bar{x})(x_j - \bar{x})}{\sum_i (x_i - \bar{x})^2}$$

where $x_i$ is the value at location $i$, $\bar{x}$ is the mean, $w_{ij}$ is a spatial weight (e.g., 1 for neighbors, 0 otherwise), and $n$ is the number of observations. Moran's I ranges roughly from -1 to +1; positive values indicate clustering of similar values, negative values indicate dispersion. Local Moran's I identifies clusters and outliers.

### 3.2 Geary's C

Geary's C is another autocorrelation measure, based on differences rather than products:

$$C = \frac{(n-1)}{2\sum_i\sum_j w_{ij}} \frac{\sum_i\sum_j w_{ij}(x_i - x_j)^2}{\sum_i (x_i - \bar{x})^2}$$

Geary's C ranges from 0 to ~2; values below 1 indicate positive autocorrelation, above 1 negative. Geary's C is often more sensitive to local variation than Moran's I.

### 3.3 Variogram and covariance

The variogram is the cornerstone of geostatistics. For a regionalized variable $Z(\mathbf{s})$, the semivariogram is:

$$\gamma(\mathbf{h}) = \frac{1}{2}E[(Z(\mathbf{s}+\mathbf{h}) - Z(\mathbf{s}))^2]$$

The variogram describes how variance increases with distance $\mathbf{h}$. Common models include nugget, spherical, exponential, Gaussian, and Matérn. The **nugget** represents measurement error and microscale variation; the **sill** is the total variance; the **range** is the distance beyond which observations are uncorrelated.

The covariance function $C(\mathbf{h}) = E[(Z(\mathbf{s}) - \mu)(Z(\mathbf{s}+\mathbf{h}) - \mu)]$ is related to the variogram by $\gamma(\mathbf{h}) = C(0) - C(\mathbf{h})$ for stationary processes. Covariance functions are used in kriging and Gaussian process models.

### 3.4 Anisotropy

Spatial autocorrelation may vary with direction — e.g., soil properties may vary more along a slope than across it. Anisotropic variograms model different ranges in different directions, often using geometric or zonal anisotropy. Detecting and modeling anisotropy is important for accurate prediction.

## 4. Geostatistical Methods

### 4.1 Kriging

Kriging is a family of linear, unbiased, minimum-variance estimators for spatial prediction. It uses the variogram or covariance to weight nearby observations optimally.

**Ordinary kriging** assumes an unknown constant mean and estimates it from the data. The kriging system solves for weights $\lambda_i$ that minimize prediction variance subject to the unbiasedness constraint $\sum_i \lambda_i = 1$. The prediction at location $\mathbf{s}_0$ is:

$$\hat{Z}(\mathbf{s}_0) = \sum_i \lambda_i Z(\mathbf{s}_i)$$

Ordinary kriging provides both the prediction and the kriging variance, which quantifies uncertainty.

**Simple kriging** assumes a known mean and covariance; it is more efficient but requires a priori knowledge of the mean.

**Universal kriging** (or kriging with a trend) models a spatially varying mean $m(\mathbf{s})$ (e.g., a polynomial trend) and kriges the residuals. It is useful when there is a large-scale trend.

**Indicator kriging** transforms continuous data into binary indicators (e.g., above/below a threshold) and kriges the indicators. It is used for estimating probabilities of exceeding thresholds, common in mineral resource estimation and environmental risk assessment.

**Co-kriging** uses secondary variables (e.g., well logs, geophysical surveys) that are correlated with the primary variable to improve predictions. It requires modeling cross-covariances and is more complex but can significantly reduce uncertainty when secondary data are abundant.

**Disjunctive kriging** estimates the expected value of a nonlinear function of the variable (e.g., grade above cutoff) using indicator kriging.

### 4.2 Sequential Gaussian Simulation

Sequential Gaussian simulation (SGS) generates multiple equally probable realizations of a spatial field, conditioned on observed data. It works by visiting unsampled locations in random order, kriging the conditional distribution at each location, drawing a random value from that distribution, and treating it as data for subsequent locations. SGS preserves the variogram and produces realistic spatial patterns, making it ideal for uncertainty quantification and risk assessment.

### 4.3 Sequential Indicator Simulation

Sequential indicator simulation (SIS) extends SGS to categorical or thresholded data. It simulates indicators for multiple thresholds sequentially, ensuring consistency across thresholds. SIS is used for facies modeling in reservoir characterization and for estimating probabilities of exceeding thresholds.

### 4.4 Multiple-Point Geostatistics (MPS)

MPS uses a training image (a conceptual model of spatial patterns) to simulate realizations that reproduce complex, non-Gaussian patterns that cannot be captured by two-point variograms. Methods include SNESIM (single normal equation simulation) and its variants. MPS is widely used in reservoir characterization, mineral deposit modeling, and landscape ecology.

### 4.5 Other geostatistical methods

- **Regression kriging** combines a regression model (e.g., on covariates like elevation, slope, or remote sensing) with kriging of residuals.
- **Factorial kriging** decomposes spatial variation into different scales or components.
- **Probability kriging** uses soft (probabilistic) data in addition to hard measurements.
- **Bayesian kriging** incorporates prior information and provides posterior distributions.

## 5. Spatial Interpolation Methods

Interpolation predicts values at unsampled locations from sampled data. Deterministic methods produce a single prediction; geostatistical methods also provide uncertainty.

### 5.1 Inverse Distance Weighting (IDW)

IDW predicts values as a weighted average of nearby samples, with weights inversely proportional to distance raised to a power $p$:

$$\hat{Z}(\mathbf{s}_0) = \frac{\sum_i Z(\mathbf{s}_i) / d_i^p}{\sum_i 1/d_i^p}$$

IDW is simple and fast but does not account for spatial structure or provide uncertainty. It is often used for quick visualization or when variogram modeling is not feasible.

### 5.2 Spline interpolation

Splines fit smooth surfaces through or near data points. **Thin plate splines** minimize bending energy and produce smooth surfaces; they are used in GIS and spatial statistics. **Regularized splines** (e.g., smoothing splines) allow for measurement error and overfitting control. Splines are deterministic and do not provide formal uncertainty, but they can produce visually appealing surfaces.

### 5.3 Natural neighbor interpolation

Natural neighbor interpolation uses Voronoi diagrams to compute weights based on the area of overlap between the original and augmented tessellations. It produces smooth surfaces that honor data points and is often used in GIS (e.g., ArcGIS, QGIS).

### 5.4 Triangulation-based methods

**Linear interpolation** on a Delaunay triangulation produces piecewise linear surfaces; it is exact at data points but can be jagged. **Cubic interpolation** on triangulations produces smoother surfaces but may overshoot.

### 5.5 Radial basis functions (RBF)

RBF interpolation expresses the surface as a sum of radially symmetric basis functions centered at data points. Common kernels include thin plate, multiquadric, and Gaussian. RBF can produce smooth surfaces and is used in geostatistics and machine learning.

## 6. Spatial Point Pattern Analysis

Point pattern analysis tests whether observed point locations are random, clustered, or regular, and identifies the processes generating the pattern.

### 6.1 Ripley's K function

Ripley's K function counts the expected number of points within distance $r$ of a typical point:

$$K(r) = \frac{A}{n^2} \sum_i \sum_{j \neq i} \mathbb{1}(d_{ij} \le r)$$

where $A$ is the area, $n$ is the number of points, and $d_{ij}$ is the distance between points $i$ and $j$. For a homogeneous Poisson process (complete spatial randomness), $K(r) = \pi r^2$. Values above this indicate clustering; below indicate regularity. Edge corrections are essential for accurate estimation.

### 6.2 Pair correlation function

The pair correlation function $g(r)$ is the derivative of $K(r)$ and describes the density of point pairs at distance $r$. It is often easier to interpret than $K(r)$ and is used to identify clustering scales.

### 6.3 Kernel density estimation

Kernel density estimation (KDE) smooths point data into a continuous surface of intensity. It is used for visualization and for identifying hotspots. The choice of bandwidth is critical: too small produces noisy surfaces; too large oversmooths.

### 6.4 Other point pattern methods

- **Nearest-neighbor distances**: tests for clustering or regularity at small scales.
- **K-function for marked point patterns**: analyzes patterns with additional information (e.g., species type, intensity).
- **Spatial point process models**: log-Gaussian Cox processes, Gibbs processes, and other models that describe the intensity and interaction of points.

## 7. Spatial Regression and Clustering

### 7.1 Spatial regression

Spatial regression accounts for spatial dependence in the error term or the dependent variable. Common models include:

- **Spatial lag model**: includes a spatially lagged dependent variable $\sum_j w_{ij} y_j$ to capture spillover effects.
- **Spatial error model**: includes spatially correlated errors to account for unobserved spatial factors.
- **Spatial Durbin model**: includes both lagged dependent and independent variables.
- **Geographically weighted regression (GWR)**: fits local regressions at each location, allowing coefficients to vary spatially. GWR is useful for exploring spatial non-stationarity but can overfit and has been criticized for inferential issues.
- **Multilevel models**: hierarchical models that account for spatial structure at multiple scales.

### 7.2 Spatial clustering

Spatial clustering identifies groups of similar or proximate observations.

- **DBSCAN** (Density-Based Spatial Clustering of Applications with Noise) groups points based on density and can identify arbitrary shapes and outliers. It is widely used in spatial data mining.
- **Hierarchical clustering**: builds a tree of clusters based on distance or similarity; useful for exploratory analysis.
- **K-means and variants**: partition data into $k$ clusters; less common for spatial data because they ignore spatial structure.
- **Spatially constrained clustering**: incorporates spatial adjacency or distance constraints to produce contiguous clusters.
- **Hot spot analysis**: identifies statistically significant clusters of high or low values (e.g., Getis-Ord Gi* statistic).

### 7.3 Spatial stratification

Stratification divides a region into homogeneous subregions for sampling or estimation. Methods include:

- **Post-stratification**: dividing by known auxiliary variables (e.g., soil type, land cover).
- **Model-based stratification**: using statistical models to define strata.
- **Spatial stratification**: using spatial clustering or segmentation to define contiguous strata.

Stratification improves sampling efficiency and estimation precision by ensuring representation across different conditions.

## 8. Uncertainty Quantification

Spatial prediction is inherently uncertain. Uncertainty arises from measurement error, model misspecification, and the inherent variability of natural processes.

### 8.1 Kriging variance

Kriging provides a prediction variance that quantifies uncertainty at each location. The variance is lowest near data points and increases with distance. Kriging variance assumes the variogram model is correct and the process is stationary.

### 8.2 Simulation-based uncertainty

Sequential simulation generates multiple realizations, providing a distribution of possible outcomes. This captures spatial uncertainty more realistically than kriging variance alone, especially for nonlinear functionals (e.g., volume above cutoff, probability of exceeding threshold).

### 8.3 Bayesian uncertainty

Bayesian methods incorporate prior information and provide posterior distributions. Bayesian kriging, Gaussian process regression, and hierarchical models provide full uncertainty quantification, including parameter uncertainty.

### 8.4 Sources of uncertainty

- **Measurement error**: instrument precision, sampling error, and data quality.
- **Model uncertainty**: choice of variogram model, mean function, and assumptions.
- **Spatial uncertainty**: the inherent variability of the process at unsampled locations.
- **Support uncertainty**: differences between point and block support (e.g., sample vs. mining block).

### 8.5 Uncertainty propagation

Uncertainty must be propagated through subsequent analyses. For example, mineral resource estimates require propagating grade uncertainty through tonnage and value calculations. Simulation-based methods are often used for this purpose.

## 9. Spatial Cross-Validation

Cross-validation assesses predictive performance by holding out data and predicting it from the rest. For spatial data, random cross-validation can be misleading because nearby points are correlated, leading to overly optimistic estimates.

### 9.1 Leave-one-out cross-validation

Leave-one-out (LOO) cross-validation removes one point at a time and predicts it from the rest. For kriging, LOO can be computed efficiently using the kriging system. LOO is useful for model selection and parameter estimation.

### 9.2 Spatial cross-validation

Spatial cross-validation uses spatially disjoint folds — e.g., leave-one-region-out or block cross-validation. This better simulates prediction at unsampled locations and gives more realistic error estimates. Methods include:

- **Leave-one-block-out**: divide the area into blocks and predict each block from the rest.
- **Leave-one-cluster-out**: divide by spatial clusters.
- **Leave-one-location-out with distance constraints**: ensure held-out points are separated by a minimum distance.

Spatial cross-validation is essential for evaluating interpolation and prediction models in Earth science.

## 10. Spatial Statistics Software

### 10.1 R packages

- **geoR**: geostatistical modeling and kriging in R.
- **gstat**: variogram estimation and kriging.
- **sp**: spatial data classes and basic spatial statistics.
- **sf**: simple features for vector spatial data.
- **raster**: raster data manipulation.
- **spdep**: spatial dependence and spatial regression.
- **spatstat**: spatial point pattern analysis.
- **fields**: spatial interpolation and spline smoothing.

### 10.2 Python packages

- **PyKrige**: kriging and variogram modeling in Python.
- **GSTools**: geostatistical modeling and interpolation in Python (Müller et al., 2022).
- **scikit-learn**: machine learning with spatial cross-validation.
- **geopandas**: vector spatial data analysis.
- **rasterio**: raster data I/O and processing.
- **xarray**: multi-dimensional array analysis.
- **libpysal**: spatial weights and exploratory spatial data analysis.
- **esda**: exploratory spatial data analysis (Moran's I, Geary's C, Getis-Ord).

### 10.3 GIS software

- **ArcGIS**: comprehensive GIS with geostatistical analyst, spatial statistics, and interpolation tools.
- **QGIS**: open-source GIS with plugins for geostatistics and spatial analysis.
- **GRASS GIS**: open-source GIS with extensive spatial analysis modules.
- **SAGA GIS**: open-source GIS with geostatistics and terrain analysis.

### 10.4 Specialized software

- **GeoDa**: free software for exploratory spatial data analysis (Anselin, 1995).
- **SGeMS**: geostatistical software for simulation and modeling.
- **Isatis**: geostatistical software for mineral resource estimation.
- **Leapfrog**: implicit modeling software for geological and mineral resource modeling.

## 11. Applications in Earth Science

### 11.1 Mineral resource estimation

Geostatistics is fundamental to mineral resource estimation. Ore grades are spatially correlated, and kriging provides unbiased, minimum-variance estimates of grade and tonnage. Indicator kriging and simulation are used to estimate probabilities of exceeding cut-off grades and to quantify uncertainty in resource classification. Multiple-point geostatistics is used to model complex ore-body geometries.

### 11.2 Soil mapping

Soil properties (pH, organic carbon, clay content, bulk density) vary spatially due to parent material, climate, topography, and vegetation. Geostatistics and digital soil mapping combine point samples with covariates (elevation, satellite imagery, climate) to produce high-resolution soil maps with uncertainty. Machine learning methods are increasingly used alongside traditional geostatistics.

### 11.3 Contamination plume delineation

Contaminant concentrations in soil or groundwater vary spatially. Kriging and simulation are used to map plumes, estimate volumes, and assess risk. Indicator kriging estimates the probability that concentrations exceed regulatory thresholds. Spatial cross-validation assesses prediction accuracy.

### 11.4 Groundwater head interpolation

Groundwater heads are measured in wells and interpolated to estimate flow directions and gradients. Kriging and splines are used; the choice depends on the heterogeneity of the aquifer and the density of wells. Uncertainty quantification is important for water resource management.

### 11.5 Climate data interpolation

Climate variables (temperature, precipitation) are measured at sparse stations and interpolated to grids. Methods include inverse distance weighting, splines, kriging, and regression with covariates (elevation, latitude, coastal proximity). Modern approaches use machine learning and reanalysis data to improve interpolation.

### 11.6 Species distribution modeling

Species occurrence data are point locations; environmental variables are raster covariates. Species distribution models (SDMs) predict the probability of occurrence across a region. Methods include logistic regression, MaxEnt, random forests, and neural networks. Spatial autocorrelation and sampling bias must be accounted for. SDMs are used for conservation planning, invasive species management, and climate change impact assessment.

## 12. Practical Workflows and Case Studies

Spatial analysis in Earth science is rarely a single method applied to a single dataset. It is a workflow that begins with data auditing and ends with decision support. A typical geostatistical workflow has the following stages.

### 12.1 Data auditing and preprocessing

Before any spatial analysis, the data must be audited. This includes checking coordinate reference systems (CRS), units, sampling support (point, interval, block), missing values, outliers, and measurement error. Data should be projected to an appropriate CRS for distance calculations; geographic coordinates (latitude/longitude) are not suitable for distance-based methods because degrees of longitude vary with latitude. In Python, `geopandas` and `pyproj` handle CRS transformations; in R, the `sf` package does the same.

Exploratory spatial data analysis (ESDA) is the next step. Histograms and quantile-quantile plots reveal distributions and outliers; scatterplots against coordinates reveal trends; variogram cloud plots reveal spatial structure; and Moran's I or Geary's C tests confirm autocorrelation. ESDA should be iterative: each plot may suggest a transformation (e.g., log-transform for skewed grade data), a trend model (e.g., elevation for temperature), or a non-stationarity that requires local methods.

### 12.2 Variogram modeling

The variogram is the heart of geostatistics, and modeling it well is essential. The empirical variogram is computed from pairs of observations at similar distances. It is noisy at large lags because fewer pairs are available; fitting should therefore use weighted least squares or maximum likelihood, and the model should be checked visually and by cross-validation.

Model selection involves choosing a parametric family (spherical, exponential, Gaussian, Matérn), estimating the nugget, sill, and range, and checking for anisotropy. The Matérn family is often preferred because its smoothness parameter controls the differentiability of the underlying process; the exponential model corresponds to a non-differentiable process, while the Gaussian model is very smooth. In practice, model choice should be guided by the physical process: soil properties may be rough (exponential), while topographic surfaces may be smoother (Gaussian or Matérn with high smoothness).

### 12.3 Kriging and simulation

Once the variogram is modeled, kriging can be applied. Ordinary kriging is the default for many applications because it does not require a mean model. Universal kriging or regression kriging is preferred when covariates explain a large fraction of variance. Co-kriging is useful when secondary data (e.g., geophysical logs, remote sensing) are available.

For uncertainty quantification, sequential simulation is often preferred over kriging because it generates multiple realizations that preserve spatial structure. Each realization can be post-processed to compute functionals of interest (e.g., volume above cutoff, probability of exceeding a threshold, expected value of a nonlinear function). The ensemble of realizations provides a distribution of outcomes, which is more informative than a single kriging variance map.

### 12.4 Post-processing and visualization

Kriging and simulation produce grids of predictions and uncertainties. These should be visualized with appropriate symbology, uncertainty maps (kriging variance, simulation spread), and cross-sections. For decision-making, predictions should be combined with economic or environmental thresholds to produce risk maps or probability maps. For example, in mineral resource estimation, a simulation ensemble can be used to compute the probability that a block is ore-grade, which feeds into pit optimization and valuation.

### 12.5 Case study: porphyry copper deposit

Porphyry copper deposits are large, low-grade, disseminated ore bodies. Grade (copper percent) is spatially correlated over hundreds of meters. Drilling provides point or interval samples; the goal is to estimate the grade-tonnage curve and classify resources.

A typical workflow begins with compositing drill-hole assays to a standard length (e.g., 5 m or 10 m) and assigning coordinates. Exploratory analysis may reveal a strong east-west trend due to structural control; universal kriging or a trend-plus-residual model is appropriate. The variogram may show a nugget (measurement error and small-scale variability), a range of ~100–300 m, and possible anisotropy aligned with the dominant structural trend.

Ordinary kriging produces a grade estimate for each block; indicator kriging estimates the probability that grade exceeds a cut-off (e.g., 0.2% Cu). Sequential Gaussian simulation generates 50–100 realizations, which are used to compute the probability of ore above cut-off and the expected metal content. The realizations are also used to assess the risk of misclassifying waste as ore or vice versa, which has direct economic consequences.

### 12.6 Case study: soil organic carbon mapping

Soil organic carbon (SOC) is a key indicator of soil health and carbon sequestration. SOC varies with climate, vegetation, topography, and land use. Point samples from soil surveys are sparse relative to the area of interest; remote sensing and terrain data provide covariates.

A digital soil mapping workflow might use regression kriging: a machine learning model (e.g., random forest or gradient boosting) predicts SOC from covariates (elevation, slope, aspect, climate, land cover, spectral indices), and kriging is applied to the residuals to capture spatially correlated errors. Alternatively, a fully Bayesian model can integrate covariates and spatial correlation.

Validation uses spatial cross-validation: blocks of the study area are held out and predicted from the rest. This gives realistic error estimates and helps select among models. The final map includes predicted SOC and prediction uncertainty, which is essential for carbon accounting and climate mitigation planning.

### 12.7 Case study: contaminant plume delineation

A contaminant plume in groundwater or soil requires delineation of the area where concentrations exceed regulatory limits. Point samples from monitoring wells or soil borings are sparse; the plume shape is controlled by advection, dispersion, and source history.

Indicator kriging is commonly used: each sample is transformed to an indicator of exceedance (e.g., concentration > MCL), and kriging estimates the probability of exceedance at each location. The probability map is thresholded to delineate the plume, and simulation realizations quantify the uncertainty in the plume boundary. This is critical for risk assessment and remediation design.

## 13. Choosing the Right Method

The choice of spatial method depends on the data, the process, and the objective.

### 13.1 Data characteristics

- **Sample size**: small datasets (<100 points) may require simple methods (IDW, splines) or parametric geostatistics; large datasets (>10,000 points) may require approximations (covariance tapering, Vecchia approximations, or machine learning).
- **Spatial distribution**: clustered samples may require declustering or preferential sampling corrections; regular grids may allow simpler methods.
- **Support**: point samples vs. block averages require change-of-support adjustments for accurate block estimates.
- **Non-stationarity**: trends or varying covariance require local methods (local kriging, GWR) or non-stationary models.

### 13.2 Process characteristics

- **Continuity**: continuous variables (grade, temperature) suit kriging and splines; categorical variables (facies, land cover) suit indicator kriging, SIS, or MPS.
- **Spatial scale**: the range of the variogram determines the scale of spatial dependence; multi-scale processes may require factorial kriging or wavelet methods.
- **Anisotropy**: directional dependence requires anisotropic variograms or directional interpolation.

### 13.3 Objective

- **Prediction**: kriging, splines, IDW, machine learning.
- **Uncertainty**: kriging variance, simulation, Bayesian methods.
- **Pattern analysis**: point pattern statistics, clustering, hot spot analysis.
- **Hypothesis testing**: spatial regression, autocorrelation tests.

### 13.4 Combining geostatistics with machine learning

Machine learning is increasingly used in spatial prediction. Common approaches include:

- **Regression kriging**: ML for the mean function, kriging for residuals.
- **Gaussian process regression**: ML with spatial covariance kernels.
- **Neural networks**: deep learning for complex covariate relationships, sometimes with spatial regularization.
- **Hybrid models**: ML for feature extraction, geostatistics for uncertainty.

The choice depends on data size, complexity, and the need for uncertainty quantification. ML can capture complex nonlinear relationships but may not provide formal uncertainty without additional methods (e.g., ensembles, Bayesian neural networks).

## 14. Common Pitfalls and Best Practices

### 14.1 Coordinate systems and units

Using geographic coordinates for distance-based methods is a common error. Always project to a suitable CRS (e.g., UTM for local studies, Lambert conformal conic for regional). Check units: variogram ranges should be in meters or kilometers, not degrees.

### 14.2 Edge effects and boundary conditions

Observations near the edge of the study area have fewer neighbors, which can bias variogram estimates and kriging predictions. Edge corrections are available for point pattern analysis; for kriging, the boundary effect is usually less severe but should be checked.

### 14.3 Non-stationarity

Spatial processes are often non-stationary: the mean or variance changes across the region. Ignoring non-stationarity can lead to poor predictions. Local kriging, trend models, and non-stationary covariance models are solutions.

### 14.4 Overfitting and model selection

Complex variogram models or many covariates can overfit. Cross-validation is essential for model selection. AIC/BIC can be used for parametric models, but spatial cross-validation is generally more reliable.

### 14.5 Support and change of support

Point samples and block estimates have different support; predicting block averages from point data requires change-of-support adjustments. Kriging can handle this through the variogram, but it must be modeled correctly.

### 14.6 Compositional data

Some variables are compositional (e.g., mineral percentages, land-cover fractions) and must sum to a constant. Standard geostatistics may not apply; compositional data analysis (e.g., log-ratio transformations) is required.

### 14.7 Temporal and spatiotemporal data

Many Earth-science processes are dynamic. Spatiotemporal geostatistics models variation in both space and time, often using separable or non-separable covariance functions. Dynamic models (e.g., state-space models) are also used.

## 15. Advanced Topics

### 15.1 Large-scale geostatistics

For very large datasets, exact kriging is computationally infeasible. Approximations include covariance tapering, Vecchia approximations, fixed-rank kriging, and the use of nearest neighbors. Machine learning methods (e.g., random forests, neural networks) are also used for large-scale prediction.

### 15.2 Functional and object data

Some spatial data are functions (e.g., well logs, time series) or objects (e.g., shapes, trees). Functional geostatistics extends variogram concepts to function-valued data; object-oriented spatial analysis handles complex geometries.

### 15.3 Network data

Spatial processes can occur on networks (e.g., rivers, roads, power grids) rather than continuous space. Network geostatistics and graph-based methods are used for these applications.

### 15.4 Bayesian hierarchical models

Bayesian hierarchical models integrate data, process models, and prior knowledge. They are flexible and provide full uncertainty quantification but can be computationally intensive. Integrated Nested Laplace Approximation (INLA) and Markov Chain Monte Carlo (MCMC) are common tools.

### 15.5 Spatial extremes

Extreme events (floods, droughts, wildfires) require spatial extreme value theory. Methods include max-stable processes, Pareto processes, and spatial peaks-over-threshold models. These are active research areas with applications in climate risk assessment.

## 16. Open Questions

- How can geostatistical methods be extended to handle very large datasets (millions of observations) and high-dimensional covariates without sacrificing accuracy or interpretability?
- How should uncertainty be quantified and communicated in spatial predictions, especially when data are sparse, biased, or non-stationary?
- Can machine learning and geostatistics be integrated more effectively — e.g., using neural networks as mean functions in kriging, or using geostatistical principles to regularize ML models?
- How should spatial cross-validation be adapted for complex sampling designs (e.g., preferential sampling, transects, nested grids)?
- What are the best practices for combining multiple data sources (point samples, remote sensing, process models) in spatial prediction?
- How can spatial statistics contribute to the interpretation of foundation models and AI-driven geoscience tools?

## 17. Further Reading

- Cressie, N. *Statistics for Spatial Data* (Wiley, 1993; revised editions).
- Goovaerts, P. *Geostatistics for Natural Resources Evaluation* (Oxford University Press, 1997).
- Isaaks, E. H., & Srivastava, R. M. *An Introduction to Applied Geostatistics* (Oxford University Press, 1989).
- Getis, A., & Ord, J. K. *Applied Spatial Econometrics: Moving Beyond Regression* (University of Chicago Press, 2010).
- Ripley, B. D. *Spatial Statistics* (Wiley, 1981; revised editions).
- Anselin, L. *Local Indicators of Spatial Association — LISA* (Geographical Analysis, 1995).
- Ord, J. K., & Getis, A. *Local Spatial Autocorrelation Statistics: Distributional Issues and an Application* (Geographical Analysis, 1995).
- Müller, S., et al. *GSTools v1.0: A Toolbox for Geostatistical Modeling in Python* (Geoscientific Model Development, 2022).
- PyKrige documentation (official project documentation).
- GeoDa documentation (official project documentation).
- Wackernagel, H. *Multivariate Geostatistics: An Introduction with Applications* (Springer, 2003).
- Chiles, J.-P., & Delfiner, P. *Geostatistics: Modeling Spatial Uncertainty* (Wiley, 2012).
- Diggle, P. J., et al. *Model-based Geostatistics* (Springer, 1998).
- Baddeley, A., et al. *Spatial Point Patterns: Methodology and Applications with R* (CRC Press, 2015).
- Hengl, T., et al. *SoilGrids250m: Global Gridded Soil Information Based on Machine Learning* (PLoS ONE, 2017).
- Elith, J., et al. *A Statistical Explanation of MaxEnt for Ecologists* (Diversity and Distributions, 2011).
