---
title: "Geostatistics and Spatial Analysis"
authoring_agent: AG-W3U
date: 2026-11-24
kind: treatise
status: first_pass
department: 22 — Geodesy, Cartography & Geospatial Science
corpus_id: earth_science
corpus_path: complete_fields/earth_science/14_GEODESY_AND_GEOSPATIAL/geostatistics_spatial/geostatistics_and_spatial_analysis.md
document_type: document
last_reviewed: 2026-11-24
---

# Geostatistics and Spatial Analysis

Geostatistics is the branch of statistics that treats location as a first-class variable. Whereas classical statistics assumes observations are independent draws from a population, geostatistics starts from the empirical fact that things near each other on the Earth's surface tend to be more alike than things far apart. This spatial autocorrelation is the organizing principle of the entire field: it explains why soil samples 10 m apart are nearly redundant, why grade estimates can be interpolated from a sparse drilling campaign, why a single weather station can inform a rainfall map, and why a point pattern of earthquake epicentres looks nothing like random scatter. The discipline emerged from the needs of the French mining industry in the 1960s and has since grown into a family of methods used across mineral exploration, soil science, hydrology, climatology, ecology, epidemiology, and disaster science.

This treatise covers the full working stack of modern spatial statistics: measuring and modeling spatial dependence, interpolating continuous surfaces (kriging and its variants), simulating spatially coherent realizations, quantifying prediction uncertainty, analyzing point patterns, fitting spatial regression models, designing spatial sampling schemes, the software ecosystem that implements all of it, and the applied domains where these methods earn their keep.





## 1. Spatial autocorrelation: measuring the obvious

Spatial autocorrelation is the tendency for observations at nearby locations to be correlated. The concept is older than the name — agricultural statisticians were plotting field yields on maps in the 1920s and noticing patches — but it was formalized into a rigorous toolkit only in the mid-20th century.

### 1.1 Moran's I

Moran's I, introduced by Patrick Moran in 1950, is the workhorse global measure of spatial autocorrelation for areal (lattice) data. For a set of values \(z_i\) at \(n\) locations with a spatial weights matrix \(W\) encoding which locations are neighbours:

\[
I = \frac{n}{S_0}\,\frac{\sum_i\sum_j w_{ij}(z_i - \bar z)(z_j - \bar z)}{\sum_i (z_i - \bar z)^2}
\]

where \(S_0 = \sum_i\sum_j w_{ij}\). Values near \(+1\) indicate positive spatial autocorrelation (clustering of similar values), values near \(-1\) indicate negative autocorrelation (a checkerboard-like pattern), and values near \(0\) indicate spatial randomness. Moran's I is essentially a spatially weighted correlation coefficient, and it is usually tested by permutation (randomly reassigning values across locations) or against an analytical null distribution. Its interpretation depends entirely on the choice of \(W\): a queen-contiguity weights matrix for polygons, a distance-band matrix for points, or a k-nearest-neighbour matrix are all defensible but give different answers.

Moran's I is a *global* statistic — it compresses the entire map into one number. That compression is both its strength (a clean test of "is there spatial structure at all?") and its weakness (it cannot tell you *where* the structure is). It is routinely used as a diagnostic: run it on regression residuals, and a significant I tells you your model has left spatially structured signal on the table.

### 1.2 Geary's C

Geary's C (C. C. Geary, 1954) is the complementary measure, based on differences rather than products:

\[
C = \frac{(n-1)}{2S_0}\,\frac{\sum_i\sum_j w_{ij}(z_i - z_j)^2}{\sum_i (z_i - \bar z)^2}
\]

where \(n-1\) (not \(n\)) normalizes the variance denominator, matching the sample-variance convention. The scale is inverted relative to Moran's I: values near \(0\) indicate positive autocorrelation (neighbours are similar, so squared differences are small), values near \(1\) indicate randomness, and values near \(2\) indicate negative autocorrelation. Geary's C is sometimes preferred when local spatial contrasts matter, and the pair of statistics together — I sensitive to extreme values, C sensitive to local gradients — gives a more robust picture than either alone.

### 1.3 The Getis-Ord family

While Moran's I and Geary's C are global, the Getis and Ord statistics detect *local* clustering of high or low values. Getis and Ord's G statistics (G\(_d\) for distance-based and G\(_i\) for local statistics, introduced in 1992) examine whether values within a local neighbourhood sum to more (or less) than expected under randomization. A significant local G\(_i\) identifies a statistically significant hot spot (high values clustered) or cold spot (low values clustered) at a specific location.

The most widely used descendant is **Getis-Ord G\(_i^*\)**, which includes the focal location in its own neighbourhood sum — a subtle but important difference that makes it an LISA-type (Local Indicators of Spatial Association) statistic. G\(_i^*\) underpins the ubiquitous hot-spot maps in crime analysis, disease surveillance, retail site selection, and environmental monitoring. Because it is computed per location, it requires multiple-testing correction when the whole map is scanned: the z-scores are typically adjusted, or significance levels tightened, to control the family-wise error rate.

### 1.4 Choosing and building the weights matrix

All of these statistics are only as good as the spatial weights matrix \(W\) that defines "neighbourhood." Common choices:

- **Contiguity** (rook or queen) for polygon data — adjacent polygons are neighbours.
- **Distance band** — all points within a fixed radius \(d\) are neighbours.
- **k-nearest neighbours** — each point's k closest points are neighbours.
- **Kernel weights** — weights decay smoothly with distance (bisquare, Gaussian, Epanechnikov kernels).
- **Delaunay triangulation** — neighbours share a triangle edge.

The weights are usually row-standardized (each row sums to 1) for interpretability, though this choice affects the statistic's null distribution. Sensitivity analysis across weight specifications is essential: a result that only appears under one contiguity definition is fragile.

## 2. The variogram: modeling spatial dependence

The variogram is the geostatistical signature of spatial dependence, and it is the single most important concept in the discipline. Where Moran's I says "there is autocorrelation," the variogram says *how much* autocorrelation exists at *each distance* and *in which directions*.

### 2.1 Definition and computation

For a regionalized variable \(Z(\mathbf{x})\) observed at locations \(\mathbf{x}_i\), the **semivariogram** is defined as half the expected squared difference between pairs separated by vector \(\mathbf{h}\):

\[
\gamma(\mathbf{h}) = \frac{1}{2}\,\mathrm{E}\left[(Z(\mathbf{x}) - Z(\mathbf{x}+\mathbf{h}))^2\right]
\]

In practice, with \(N(\mathbf{h})\) pairs at lag \(\mathbf{h}\):

\[
\hat\gamma(\mathbf{h}) = \frac{1}{2N(\mathbf{h})}\sum_{i,j} [Z(\mathbf{x}_i) - Z(\mathbf{x}_j)]^2
\]

This is the **empirical variogram**: a cloud of points (lag distance vs. semivariance) that must be modeled by a theoretical function. Note the relationship to covariance: under second-order stationarity, \(\gamma(\mathbf{h}) = C(0) - C(\mathbf{h})\), where \(C\) is the covariance function. The variogram formulation is preferred because it only requires *intrinsic* stationarity (constant variance of increments), a weaker assumption that holds in more geological and environmental settings.

### 2.2 The variogram parameters

A fitted theoretical variogram is characterized by three (sometimes four) parameters:

- **Nugget (\(c_0\))**: the intercept at zero lag. It represents measurement error, micro-scale variation below the sampling resolution, and the discontinuity of the variable at coincident points. A pure nugget effect means no spatial structure at the sampled scale.
- **Partial sill (\(c\))**: the magnitude of spatially structured variance; total sill = nugget + partial sill.
- **Range (\(a\))**: the distance at which the variogram reaches (approximately) the sill and beyond which observations are effectively uncorrelated. Practical range is often taken as the distance where the variogram reaches 95% of the sill.
- **Anisotropy**: the variogram may differ by direction. **Geometric anisotropy** means the range varies with direction but the sill does not; it is corrected by rescaling coordinates along the principal axes (the range is longest along the major axis of continuity). **Zonal anisotropy** means the sill itself differs by direction, which cannot be removed by coordinate rescaling.

### 2.3 Theoretical variogram models

Common parametric models, all monotonically increasing and bounded by the sill:

- **Spherical**: \(\gamma(h) = c_0 + c\left[\frac{3h}{2a} - \frac{1}{2}\left(\frac{h}{a}\right)^3\right]\) for \(h \le a\), reaching the sill at \(h=a\). The most widely used model; it has a clear range.
- **Exponential**: \(\gamma(h) = c_0 + c\left[1 - \exp(-h/a)\right]\). Reaches the sill only asymptotically; practical range ≈ 3a.
- **Gaussian**: \(\gamma(h) = c_0 + c\left[1 - \exp(-h^2/a^2)\right]\). Very smooth at the origin — implies an extremely smooth underlying surface. Its use signals caution: real Earth-surface variables rarely have such smooth increments.
- **Matern**: \(\gamma(h) = c_0 + c\left[1 - \frac{2^{1-\nu}}{\Gamma(\nu)}\left(\frac{h}{a}\right)^\nu K_\nu\left(\frac{h}{a}\right)\right]\), with smoothness parameter \(\nu\). The Gaussian and exponential are special cases (\(\nu \to \infty\) and \(\nu = 0.5\) respectively). Matern is the preferred model in spatial statistics packages because it interpolates smoothly between smooth and rough surfaces.

Model selection combines visual fit with cross-validation (leave-one-out prediction errors) and, increasingly, restricted maximum likelihood (REML) estimation of the variogram parameters under a Gaussian process model.

### 2.4 Anisotropy in practice

Directional variograms computed in angular sectors reveal anisotropy. In mineral exploration, grade continuity is often strong along strike and weak across it; in soil science, drainage-related properties may follow topographic gradients. Correcting geometric anisotropy involves rotating and rescaling the coordinate system so the variogram becomes isotropic, fitting the model, and transforming back. Zonal anisotropy requires direction-specific models or, more rigorously, modeling the covariance as a function of the full lag vector rather than scalar distance.

## 3. Kriging: optimal linear spatial prediction

Kriging is a family of linear unbiased predictors that minimize prediction variance under a specified covariance/variogram model. It is best understood as *generalized least squares with spatial weights*: each prediction is a weighted average of neighbouring observations, where the weights are derived from the variogram model to be unbiased and as precise as possible.

### 3.1 Ordinary kriging

Ordinary kriging (OK) is the default and most widely used member. It assumes only *intrinsic stationarity* — unknown constant mean, constant variance of increments. The OK system solves for weights \(\lambda_i\) such that:

\[
\sum_j \lambda_j \gamma(\mathbf{x}_i - \mathbf{x}_j) + \mu = \gamma(\mathbf{x}_i - \mathbf{x}_0), \quad \sum_j \lambda_j = 1
\]

where \(\mathbf{x}_0\) is the prediction location and \(\mu\) is a Lagrange multiplier enforcing the unbiasedness constraint. The weights can be negative (unlike IDW), which is correct: negative weights allow kriging to honor local gradients and avoid oversmoothing. The kriging variance

\[
\sigma^2_{OK} = \sum_j \lambda_j \gamma(\mathbf{x}_j - \mathbf{x}_0) + \mu
\]

is the minimum achievable prediction variance given the data and model — it is a genuine uncertainty estimate, not just an interpolation artifact.

### 3.2 Simple kriging

Simple kriging (SK) assumes the mean is *known* (typically zero after detrending) rather than estimated. This produces slightly lower variance than OK when the assumption holds, but biased results when it does not. SK underlies sequential Gaussian simulation and is the appropriate choice when a trend or external model supplies the mean.

### 3.3 Universal kriging and kriging with external drift

When a trend exists — elevation-dependent temperature, grade varying with depth — ordinary kriging's constant-mean assumption fails. **Universal kriging (UK)** incorporates a polynomial trend surface: the data are modeled as \(Z(\mathbf{x}) = \sum_k \beta_k f_k(\mathbf{x}) + \varepsilon(\mathbf{x})\) with polynomial basis functions \(f_k\), and the trend coefficients \(\beta_k\) are estimated jointly with the kriging weights under generalized least squares. The residuals are then kriged and added back to the trend.

**Kriging with external drift (KED)** generalizes this by replacing polynomial basis functions with *any* known covariate field — satellite-derived soil moisture, a digital elevation model, a geophysical survey, a process-model output. KED is the workhorse of modern environmental interpolation because it fuses point observations with spatially exhaustive auxiliary data. The distinction from regression kriging (below) is subtle: KED treats the drift as a fixed (deterministic) function of covariates, while regression kriging separates the covariate model from the residual kriging step explicitly.

### 3.4 Indicator kriging and disjunctive kriging

When the variable is highly skewed — gold grades, contaminant concentrations, ore presence/absence — transforming to indicators helps. **Indicator kriging** kriges the binary variables \(I(Z \le z_k)\) for a set of thresholds \(z_k\), producing a predictive CDF at each location. **Disjunctive kriging** (DK) is the formal version, using the bi-variate distribution of the data and kriging to estimate local conditional expectations. These methods underpin probabilistic reserve estimates in mining and threshold-based risk mapping.

### 3.5 Co-kriging and regression kriging

**Co-kriging** exploits cross-correlation between a primary variable (e.g., gold grade) and secondary variables sampled more densely (e.g., base-metal grades, geophysical responses). A co-kriging system jointly models the direct variograms of each variable and their cross-variograms, producing predictions that borrow strength from the secondary data. It is powerful but fragile: cross-variogram models must satisfy validity conditions (the joint covariance matrix must be positive definite), and gains over ordinary kriging are modest unless the cross-correlation is strong.

**Regression kriging (RK)** — also called kriging of residuals or hybrid kriging — is the modern, more flexible alternative. It fits a regression model \(Z(\mathbf{x}) = f(\mathbf{x})\boldsymbol{\beta} + \varepsilon(\mathbf{x})\) using ordinary least squares or a machine-learning regressor, then kriges the residuals \(\varepsilon\) to capture spatially structured signal the covariates missed. RK is easier to validate, easier to extend (any regressor works), and the uncertainty can be decomposed into regression uncertainty and residual kriging variance. It is arguably the most-used advanced kriging variant in contemporary applied work.

### 3.6 Other members of the family

**Factorial kriging** decomposes the variogram into nested spatial scales (e.g., a short-range nugget-plus-sill plus a long-range trend) and kriges each scale separately, useful for multi-scale geological phenomena. **Median polish kriging**, **colocated co-kriging**, and **multivariate factorial kriging** address specific data configurations. **Bayesian kriging** places priors on variogram parameters and trend coefficients, propagating parameter uncertainty that classical kriging treats as fixed. **Trans-Gaussian kriging** handles non-Gaussian data via normal-score or Box-Cox transforms. **Lognormal kriging** is the mining industry standard for skewed grade distributions.

## 4. Sequential simulation: generating spatial realizations

Kriging gives one best estimate plus a variance map. But many Earth-science problems need *ensembles* of plausible spatial fields — for risk assessment, for propagating spatial uncertainty into downstream models, for generating equally probable ore-body realizations. Sequential simulation produces these.

### 4.1 Sequential Gaussian simulation (SGS)

SGS generates a realization of a Gaussian random field conditioned on the data:

1. Transform data to approximate normality (normal-score transform).
2. Fit a variogram model to the transformed data.
3. Define a random visiting order over a grid.
4. At each grid node, perform simple kriging using both the original data and previously simulated nodes.
5. Draw a random value from the conditional Gaussian distribution rather than taking the mean.
6. Proceed to the next node; repeat for all nodes.
7. Back-transform to the original units.

Each realization is a plausible spatial field honoring the data and the variogram model. Running SGS 100 times produces 100 realizations whose pointwise mean approximates the kriging estimate and whose spread approximates kriging variance — but with the crucial advantage that each realization has *realistic spatial structure* (connected high-grade zones, coherent patterns) rather than the smooth, variance-deflated kriging surface. This is why SGS is standard in mineral reserve estimation: the connectivity of high-grade zones controls recoverable tonnage and must be preserved in the uncertainty analysis.

### 4.2 Sequential indicator simulation (SIS)

For non-Gaussian or threshold-sensitive variables, SIS simulates indicators \(I(Z \le z_k)\) sequentially at each threshold. It directly produces realizations of the full predictive distribution without assuming Gaussianity, at the cost of requiring multiple thresholds and an ordered, monotone set of indicator variograms. SIS is common in groundwater contamination modeling (probability of exceeding a regulatory threshold) and in categorical simulation of lithology or land cover.

### 4.3 Multiple-point statistics (MPS)

Two-point geostatistics (the variogram) captures only pairwise spatial relationships. Many geological features — channel systems, fracture networks, curvilinear ore bodies — are defined by *patterns* that two-point statistics cannot reproduce. **Multiple-point geostatistics (MPS)** extracts multi-point patterns from a **training image** (a conceptual or analogue geological model) and reproduces them conditioned on the data.

MPS algorithms include:

- **SNESIM** (Single Normal Equation Simulation, Strebelle 2002) — the original MPS method, based on a search tree of pattern frequencies.
- **DSIM** (Direct Sampling, Mari and Renoso 2010) — samples patterns directly from the training image without a search tree; more flexible and widely adopted.
- **ENESIM, CC-MPS, VG-MPS** — variants addressing computational or pattern-matching limitations.

MPS has transformed subsurface modeling in petroleum (channelized reservoirs), mining (curvilinear ore bodies), and hydrogeology (connected preferential flow paths). Its main challenge is training-image dependence: the simulation inherits whatever patterns the training image contains, so geological judgment in constructing that image is critical.

### 4.4 Other simulation methods

**Annealing (simulated annealing)** perturbs a realization to better match target statistics — variogram, proportions, connectivity — used when exact data conditioning is relaxed. **Object-based modeling** generates discrete geological objects (channels, lenses, faults) and conditions them to data; more interpretable than pixel-based MPS for some geometries. **Sequential simulation by direct resampling** is the basis of most modern MPS implementations. **Random field generation via spectral methods** (FFT-based) is efficient for unconditional simulation on large grids.

## 5. Uncertainty quantification in spatial prediction

Spatial prediction without uncertainty is incomplete. The kriging variance is a model-based variance under the assumption that the variogram is correct and the process is stationary — both approximations. Modern practice layers several uncertainty sources:

- **Parameter uncertainty**: the variogram parameters (nugget, sill, range) are estimated from finite data and carry error. Classical kriging ignores this; Bayesian kriging and bootstrap resampling propagate it.
- **Model uncertainty**: different variogram models, different neighborhood sizes, different transformations give different predictions. Ensemble approaches average across models.
- **Support effect**: the variance of a block average is lower than the variance of point values (the "change of support" problem). Block kriging accounts for this via integration of the point covariance over the block volume — critical in mining where selective mining units are larger than sample support.
- **Data uncertainty**: measurement error (the nugget), sampling bias, and preferential sampling locations all degrade predictions. Preferential sampling — where high-grade zones are sampled more densely — biases variogram estimation unless explicitly modeled.
- **Transformation uncertainty**: back-transforming lognormal kriging predictions requires a bias correction; ordinary kriging on log-transformed data underpredicts the mean without it.

For decision-making, the relevant output is not a single map but a **probability map**: the probability that the variable exceeds a threshold (e.g., grade above cutoff, contaminant above a standard) at each location. Indicator kriging and SIS produce this directly; regression kriging plus residual simulation approximates it.

## 6. Spatial interpolation: beyond kriging

Kriging is optimal under its assumptions but not always the best practical choice. The interpolation landscape includes:

- **Inverse distance weighting (IDW)**: weights decay as \(1/d^p\). Simple, fast, always passes through data points, but no variance estimate and no treatment of anisotropy or trends. Adequate for visualization, inadequate for decision support.
- **Spline interpolation**: thin-plate splines and regularized splines minimize a bending-energy functional. Excellent for smooth surfaces (temperature, elevation) but can overshoot near data gaps and boundaries.
- **Natural neighbor interpolation**: uses Voronoi tessellation to compute weights based on the area stolen from neighbouring cells. Produces smooth surfaces without overshoot, is exact at data points, and is well-suited for elevation and environmental surfaces. Implemented in ArcGIS as "Natural Neighbor" and available in R and Python packages.
- **Triangulation-based methods**: linear and cubic interpolation on Delaunay triangulations. Fast and exact, but sensitive to triangulation geometry and produces faceted surfaces.
- **Regression-based interpolation**: thin-plate regression splines, GAMs, and machine-learning regressors (random forest, gradient boosting, k-NN) with spatial covariates. Increasingly preferred for large, heterogeneous datasets where the variogram assumption is questionable.
- **Kriging variants**: as detailed above — OK, SK, UK, KED, RK, indicator, co-kriging. The only family that provides a formal prediction variance.

The choice depends on the goal: visualization favors splines and natural neighbor; resource estimation demands kriging or simulation; large-area environmental mapping increasingly favors regression + residual kriging or pure machine learning with spatial cross-validation.

## 7. Spatial point pattern analysis

Not all spatial data are continuous surfaces. Events — earthquake epicentres, disease cases, tree locations, crime incidents, species observations — form **point patterns** analyzed by a different toolkit.

### 7.1 Ripley's K function

Ripley's K(r) (1976) counts the expected number of points within distance r of a typical point, normalized by intensity:

\[
K(r) = \frac{A}{n^2}\sum_i\sum_{j\ne i} \frac{1}{\hat\lambda}\,\mathbf{1}(d_{ij} \le r)
\]

Under complete spatial randomness (CSR), \(K(r) = \pi r^2\) in 2D. Values above the CSR envelope indicate clustering; below indicate regularity (repulsion). Edge effects are corrected by dividing by the proportion of the circle around each point that lies inside the study window (Ripley's isotropic correction or border correction). The L-function \(L(r) = \sqrt{K(r)/\pi}\) transforms the expectation to a line, making deviations easier to see.

### 7.2 Pair correlation function and other summary statistics

The **pair correlation function** \(g(r)\) is the derivative of K(r) with respect to area; it describes the intensity of point pairs at distance r and is often easier to interpret (a peak at r indicates a characteristic clustering distance). Related tools include:

- **Nearest-neighbor distances** and the G function (distribution of distances to nearest neighbor) — detects regularity or clustering at small scales.
- **Empty-space function F(r)** — distribution of distances from random test points to the nearest event; detects clustering (small F values) or regularity (large F values).
- **J-function** — combines G and F into a single summary.
- **Kernel density estimation (KDE)** — smooths point events into a continuous intensity surface; bandwidth selection is critical (too small = noise, too large = oversmoothing).
- **DBSCAN** (Density-Based Spatial Clustering of Applications with Noise) — a non-parametric clustering algorithm that groups points in dense regions and marks sparse points as noise. Widely used for hotspot detection in crime and ecology, though it requires parameter tuning (eps, minPts) and does not provide statistical significance tests like K-function methods.
- **Hawkes processes** — self-exciting point process models where each event increases the probability of future nearby events; standard for earthquake aftershock sequences and crime contagion modeling.

### 7.3 Inhomogeneous point processes

Real point patterns are rarely homogeneous: disease cases cluster where population is dense, trees cluster in suitable habitat. **Inhomogeneous K-functions** (Baddeley et al.) and **log-Gaussian Cox processes** model intensity as a spatially varying function, separating first-order (intensity) from second-order (interaction) structure. This is the modern standard in spatial epidemiology and ecology.

## 8. Spatial regression: when the covariates have spatial structure

Classical regression assumes independent errors. Spatial regression acknowledges that residuals — and sometimes the dependent variable itself — are spatially autocorrelated, and models that structure explicitly.

### 8.1 Spatial lag models

The **spatial lag model** (also called spatial autoregressive model) includes a spatially lagged dependent variable:

\[
y = \rho W y + X\boldsymbol{\beta} + \varepsilon
\]

where \(\rho\) is the spatial autoregressive coefficient and \(Wy\) is the weighted average of neighbouring \(y\) values. This captures **spillover effects**: the outcome in one location depends on outcomes in neighbouring locations (e.g., housing prices, technology adoption, disease spread). Estimation is by maximum likelihood or instrumental variables because \(Wy\) is endogenous.

### 8.2 Spatial error models

The **spatial error model** assumes the covariates have no direct spatial effect but the errors are spatially autocorrelated:

\[
y = X\boldsymbol{\beta} + u, \quad u = \lambda W u + \varepsilon
\]

where \(\lambda\) is the spatial error coefficient. This captures **unmeasured spatially structured confounders** — omitted variables that vary smoothly across space. It is the more common specification in practice because it does not require the spillover interpretation.

### 8.3 Geographically weighted regression (GWR)

**GWR** (Brunsdon, Fotheringham, Charlton 1996) abandons the global-coefficient assumption entirely. Instead of one set of regression coefficients for the whole study area, it fits a *local* regression at each location, weighting observations by distance from the focal point (typically a Gaussian or bisquare kernel). The result is a map of *local* coefficients — showing, for example, how the relationship between income and house price varies across a city, or how the effect of temperature on crop yield varies across a region.

GWR is enormously popular in applied geography but has known issues:

- **Local multicollinearity**: coefficients in one area may be poorly determined.
- **Multiple testing**: thousands of local regressions inflate Type I error rates; significance tests must be corrected.
- **Bandwidth selection**: the kernel bandwidth is critical; cross-validation or AICc is used, but the "optimal" bandwidth is scale-dependent.
- **Edge effects**: local regressions at the boundary have fewer neighbours.

**GWR4** is a software implementation supporting mixed-scale GWR (some covariates global, some local), which addresses some of the over-parameterization of standard GWR.

### 8.4 Other spatial regression approaches

- **Spatial Durbin model**: includes spatial lags of both the dependent variable and the covariates; the most general linear spatial model.
- **Multilevel/multiscale models**: partition the data into spatial scales and model each separately.
- **Bayesian spatial regression**: uses conditional autoregressive (CAR) or simultaneous autoregressive (SAR) priors on spatial random effects; the standard in spatial epidemiology (e.g., disease mapping with the Besag-York-Mollie model).
- ** geographically weighted summary statistics**: GWR applied to descriptive statistics rather than regression.

## 9. Sampling design for spatial data

Spatial sampling design determines how well a phenomenon can be estimated and mapped. The classical designs:

- **Simple random sampling**: every location equally likely. Unbiased but inefficient — clusters of samples and gaps are common.
- **Systematic/grid sampling**: samples on a regular grid. Simple, provides uniform coverage, and is efficient for interpolation, but vulnerable to periodicity in the underlying phenomenon.
- **Stratified random sampling**: divide the area into strata (by elevation, land cover, soil type) and sample randomly within each. Guarantees representation across known gradients; requires prior stratification information.
- **Cluster sampling**: sample clusters (plots, transects, quadrats) and then points within clusters. Logistically efficient for fieldwork but reduces effective sample size due to intra-cluster correlation.
- **Adaptive sampling**: adjust sampling intensity based on observed values — sample more densely where variance is high. Efficient for rare events (rare species, contamination hotspots) but complicates inference.
- **Spatially balanced sampling**: designs that spread samples evenly while retaining randomness — e.g., Generalized Random Tessellation Stratified (GRTS) sampling, used by the US Environmental Protection Agency and the US Forest Service. GRTS is the design underlying the National Ecological Observatory Network (NEON) and many environmental monitoring programs.

For geostatistical estimation, the **sample support** (point vs. block), **sample density** relative to the variogram range, and **preferential sampling** bias are the dominant considerations. A useful rule of thumb: for ordinary kriging, a sample spacing of roughly half the variogram range gives good predictions; for simulation-based uncertainty analysis, denser sampling is needed to constrain the short-range structure.

## 10. The software landscape

### 10.1 R

R is the most complete open-source ecosystem for geostatistics and spatial statistics:

- **geoR** (Ribeiro and Diggle): geostatistical modeling, variogram fitting, kriging, likelihood-based inference for Gaussian and non-Gaussian data.
- **geoRglm**: generalized linear geostatistical models for non-Gaussian data (binomial, Poisson, gamma).
- **spdep**: spatial dependence tests (Moran's I, Geary's C), spatial lag/error models, CAR/SAR models, LISA statistics. The standard for spatial econometrics in R.
- **gstat** and **automap**: variogram modeling and kriging (gstat is the workhorse; automap automates model selection).
- **compositions** and **spc**: compositional data analysis for spatial data (e.g., mineral assemblages).
- **spatstat**: the definitive spatial point pattern analysis package — K-functions, pair correlation, model fitting (Poisson, Cox, Gibbs), simulation envelopes.
- **sf**, **sp**, **raster**, **terra**, **stars**: spatial data infrastructure — vector, raster, and spatiotemporal data handling.
- **GWmodel**: geographically weighted regression and related local models.
- **RandomFields**, **RandomFieldsUtils**: Gaussian random field simulation and kriging.
- **CAST** (Carey et al.): spatial cross-validation and prediction for machine learning with spatial data.
- **sdm**: species distribution modeling.

### 10.2 Python

Python's spatial stack is younger but rapidly maturing:

- **PyKrige**: ordinary, simple, universal, and regression kriging; 2D and 3D; integrates with SciPy.
- **GSTools**: geostatistical toolbox — variogram estimation, kriging, sequential Gaussian simulation, covariance models (Matern, exponential, etc.), integrates with NumPy/SciPy.
- **PySAL** (Python Spatial Analysis Library): the umbrella project — **esda** for exploratory spatial data analysis (Moran's I, Geary's C, Getis-Ord), **libpysal** for weights and IO, **mgwr** for multiscale GWR, **spreg** for spatial regression, **pointpats** for point pattern analysis.
- **scikit-gstat**: geostatistics for scikit-learn pipelines.
- **geopandas**, **rasterio**, **xarray**, **rioxarray**: spatial data infrastructure.
- **shapely**, **pyproj**: geometry and coordinate transformations.
- **PyKrige**, **GSTools**, **pykrige**, **verde**: kriging and gridding.
- **PyMC**, **NumPyro**: Bayesian spatial models.

### 10.3 Commercial and desktop GIS

- **ArcGIS Geostatistical Analyst**: the industry standard for mining and petroleum — variogram modeling, kriging, co-kriging, indicator kriging, sequential simulation. Deep integration with ArcGIS Spatial Analyst.
- **ArcGIS Spatial Analyst**: surface interpolation (IDW, spline, natural neighbor, kriging), raster analysis, map algebra.
- **QGIS**: open-source desktop GIS with SAGA and GRASS integration — provides variogram analysis, kriging (via SAGA), and interpolation tools, though less specialized than ArcGIS Geostatistical Analyst.
- **GeoDa**: free, user-friendly spatial data analysis — LISA clusters, spatial regression, Moran scatterplots. Excellent for exploratory analysis and teaching.
- **SAGA GIS**: open-source GIS with geostatistics module — variogram, kriging, simulation.
- **Surfer / Golden Software**: specialized contouring and geostatistics for environmental and geological data.
- **Datamine Studio RM**: mining-specific geostatistics.
- **Leapfrog / Gemcom**: implicit geological modeling with geostatistics.

### 10.4 Emerging tools

- **Google Earth Engine**: server-side geospatial processing at planetary scale — useful for spatial analysis of global datasets but not for point-data geostatistics.
- **R-INLA / INLABru**: fast approximate Bayesian inference for spatial models (SPDE approach) — increasingly popular for large spatial datasets.
- **PyMC / Stan**: full Bayesian spatial modeling.
- **Deep learning for spatial prediction**: convolutional neural networks, graph neural networks, and transformer-based models for spatial interpolation — an active research area, not yet standard practice.

## 11. Applications across Earth science

### 11.1 Mineral resource estimation

The original application and still the most demanding. Ore-body geometry is complex, data are sparse and clustered along drill holes, grades are skewed and bounded, and the cost of estimation error is enormous. The workflow: exploratory data analysis → variography by domain (oxidized vs. fresh, lithology, weathering) → domain modeling → kriging or simulation within domains → resource classification → reserve estimation. Indicator kriging and SGS are standard for recoverable-resource estimation; co-kriging exploits correlated elements; regression kriging integrates geological and geophysical data.

### 11.2 Soil mapping

Soil properties (pH, organic carbon, clay content, bulk density) vary continuously at scales from centimeters to kilometers. Digital soil mapping combines point soil surveys with covariates (terrain, remote sensing, climate) using regression kriging, machine learning, or hybrid methods. The SoilGrids project (ISRIC) produces global soil property maps at 250 m resolution using machine-learning covariate methods. Soil mapping exemplifies the modern trend: covariate-rich regression + residual spatial interpolation.

### 11.3 Groundwater head interpolation

Potentiometric surface mapping from well measurements is a classic kriging application. Head data are typically sparse, clustered near pumping centers, and show regional gradients. Universal kriging or KED with topography as a covariate captures the regional gradient; the kriging variance map identifies where additional monitoring wells are needed. Anisotropy often aligns with geological structure (faults, stratigraphy).

### 11.4 Climate data interpolation

Interpolating temperature, precipitation, and other climate variables from station networks to grids is one of the largest spatial interpolation problems on Earth. Methods range from simple inverse-distance schemes (used in some legacy products) to thin-plate splines (WorldClim), regression kriging with elevation and coastal-distance covariates (PRISM — Parameter-elevation Regressions on Independent Slopes Model), and machine-learning approaches. The PRISM method, developed at Oregon State University, is the standard for high-resolution climate surfaces in the western United States. Anisotropy and orographic effects are critical: temperature decreases with elevation, precipitation has rain-shadow patterns, and coastal proximity matters.

### 11.5 Species distribution modeling

SDM predicts where species occur based on environmental covariates. Traditional methods (GARP, MaxEnt, BIOCLIM) use presence-only or presence-absence data; modern approaches use ensemble machine learning. Spatial autocorrelation in both the response and the sampling design complicates validation — spatial cross-validation is essential. Point pattern analysis (K-functions, KDE) is used to characterize aggregation patterns. SDM is a major application of spatial regression and geostatistics in conservation biology.

### 11.6 Epidemiology and public health

Disease mapping uses spatial statistics to identify clusters of disease, exposure, or risk. Methods include kernel density estimation of cases, scan statistics (Kulldorff's spatial scan statistic), spatial regression (CAR models), and geographically weighted regression. Hot-spot analysis (Getis-Ord G\(_i^*\)) identifies statistically significant clusters of high or low disease incidence. Spatial epidemiology was transformed by the availability of geocoded case data and the development of fast Bayesian methods (INLA, R-INLA).

### 11.7 Crime mapping and environmental justice

Crime analysis uses KDE for hotspot mapping, spatial regression for identifying risk factors, and point pattern analysis for testing for clustering beyond population density. Environmental justice analysis uses spatial statistics to test whether pollution sources, hazardous facilities, or environmental amenities are disproportionately located in minority or low-income communities — a direct application of spatial regression and point pattern analysis to environmental policy.

## 12. Practical guidance

1. **Always visualize first.** Maps reveal patterns that statistics summarize; statistics reveal patterns that maps obscure. Do both.
2. **Check for spatial autocorrelation in residuals.** If OLS regression residuals have significant Moran's I, spatial structure is being ignored.
3. **Validate interpolation with cross-validation.** Leave-one-out or k-fold cross-validation, preferably spatially blocked to avoid leakage.
4. **Match the method to the goal.** Visualization → splines/natural neighbor. Estimation with uncertainty → kriging. Risk assessment → simulation. Pattern analysis → point process methods.
5. **Respect the support.** Point, block, and areal data have different statistical properties; change-of-support matters.
6. **Be honest about assumptions.** Stationarity, isotropy, and Gaussianity are assumptions, not facts. Test them.
7. **Use simulation for decisions.** When the cost of being wrong is high, a single best estimate is less useful than an ensemble of plausible realizations.

## 13. Open Questions

- **How should spatial cross-validation be standardized?** Different blocking schemes give different estimates of predictive performance; there is no consensus on the best approach for irregularly sampled data.
- **Can deep learning replace variogram-based geostatistics?** Neural networks can learn spatial patterns directly from data, but they lack the interpretability and uncertainty quantification of kriging. Hybrid approaches (neural network covariates + residual kriging) are promising but not yet standard.
- **How to handle non-stationarity at continental scales?** Climate and ecological data span enormous spatial extents with non-stationary processes; global models often assume stationarity within tiles or use local methods.
- **What is the right balance between covariates and spatial autocorrelation?** Regression kriging uses both, but the optimal partitioning of variance between covariates and residual spatial structure is not well understood.
- **How to propagate uncertainty through multi-step spatial analyses?** Spatial predictions feed into further spatial analyses (e.g., habitat suitability → species distribution → conservation prioritization); uncertainty compounds but is rarely tracked end-to-end.

## 14. Further Reading

### Foundational texts

- Cressie, N. A. C. *Statistics for Spatial Data*. Wiley, 1993 (revised editions 2015). The definitive reference on spatial statistics theory.
- Isaaks, E. H., and Srivastava, R. M. *An Introduction to Applied Geostatistics*. Oxford University Press, 1989. The standard applied geostatistics textbook.
- Ripley, B. D. *Spatial Statistics*. Wiley, 1981. The classic on point pattern analysis.
- Goovaerts, P. *Geostatistics for Natural Resources Evaluation*. Oxford University Press, 1997. Comprehensive treatment of kriging and simulation for resource estimation.
- Chiles, J.-P., and Delfiner, P. *Geostatistics: Modeling Spatial Uncertainty*. Wiley, 1999. Rigorous treatment of kriging, simulation, and uncertainty.
- Pebesma, E. J., and Wessels, R. *Applied Spatial Data Analysis with R*. Springer, 1998 (updated editions). Practical R-based spatial analysis.
- Bivand, R. S., Pebesma, E. J., and Gomez-Rubio, V. *Applied Spatial Data Analysis with R*, 2nd ed. Springer, 2013. The modern R spatial statistics textbook.

### Key papers

- Moran, P. A. P. "Notes on Continuous Stochastic Phenomena." *Biometrika* 37 (1950): 17–23.
- Cressie, N. A. C. "The Origins of Kriging." *Mathematical Geology* 22 (1990): 239–246.
- Brunsdon, C., Fotheringham, A. S., and Charlton, M. E. "Geographically Weighted Regression: A Method for Exploring Spatial Nonstationarity." *Geographical Analysis* 28 (1996): 281–298.
- Ripley, B. D. "The Second-Order Analysis of Stationary Point Processes." *Journal of Applied Probability* 13 (1976): 255–266.
- Strebelle, S. "Conditional Simulation of Complex Geological Structures Using Multiple-Point Statistics." *Mathematical Geology* 34 (2002): 1–21.
- Baddeley, A., et al. "Logistic Regression for Spatial Data." *Statistical Science* 29 (2014): 555–574.
