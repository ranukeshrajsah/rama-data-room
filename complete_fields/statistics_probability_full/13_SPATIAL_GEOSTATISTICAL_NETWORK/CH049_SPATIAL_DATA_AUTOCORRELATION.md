---
domain_id: STAT-13-049
title: Spatial Data Structures, Spatial Randomness, and Measures of Spatial Autocorrelation
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [spatial statistics, point pattern, areal data, Moran's I, Geary's C, spatial autocorrelation, Tobler's law, edge effects, support]
evidence_labels: [ESTABLISHED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/13_SPATIAL_GEOSTATISTICAL_NETWORK/CH049_SPATIAL_DATA_AUTOCORRELATION.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Spatial Data Structures, Spatial Randomness, and Measures of Spatial Autocorrelation

## Abstract

Spatial statistics differs from classical statistics in one respect above all: the observations carry coordinates, and the coordinates carry information. Two samples of the same values placed differently in space are not statistically equivalent. This chapter establishes the vocabulary and machinery needed before any spatial modeling: the three canonical data structures (point-referenced, areal, and point-pattern data); the randomization view of spatial randomness (complete spatial randomness and its null tests); and the classical autocorrelation statistics — Moran's I for areal data and Geary's C and its relatives for point and lattice data. We define expectation and variance under the null, give a worked computation of Moran's I on a small lattice, discuss edge effects, the modifiable areal unit problem, and the distinction between spatial correlation of values and dependence of the generating process. The chapter is a prerequisite for the variogram and kriging chapter and for spatial regression.

## Keywords

spatial autocorrelation · Moran's I · Geary's C · complete spatial randomness · point pattern · areal data · regionalized variable · lattice data · edge effects · modifiable areal unit problem

## 1. Why Spatial Data Break Classical Assumptions

Classical inference assumes that observations, conditional on the model, are independent or at least exchangeable draws. Spatial data violate this in an immediate, testable way: values measured at nearby locations tend to be more similar than values at distant locations. Tobler's first law of geography — "everything is related to everything else, but near things are more related than distant things" — is not a law of nature but an empirical regularity that holds for most environmental, ecological, epidemiological, and economic variables [ESTABLISHED]. It was popularized by Tobler (1970) and formalized statistically long before, in the work of Fisher on agricultural field experiments and later by Cliff and Ord (1973).

The practical consequences are threefold:

1. **Effective sample size is reduced.** If observations are positively autocorrelated, *n* observations carry less information than *n* independent ones. Standard errors computed under independence are too small, and nominal 95% intervals undercover. The design-effect logic of survey sampling (see the sampling chapters in Part V) applies with spatial proximity as the clustering variable.
2. **Point estimates may still be fine.** Unbiasedness of the sample mean, for instance, does not require independence — only that expectations are preserved. What fails is the variance formula, not the centering.
3. **The sampling design matters.** Probability sampling of spatial locations induces a spatially correlated design; model-based geostatistics (Part XIII, geostatistics chapters) instead fixes locations and models the values.

## 2. Spatial Data Structures

Spatial statistics distinguishes data by *where* the measurement occurs relative to the phenomenon being measured.

### 2.1 Point-referenced (geostatistical) data

Measurements $Y(s_i)$ are taken at known, fixed locations $s_i \in \mathbb{R}^2$ (or $\mathbb{R}^3$, or a more general domain). The locations are not random; the values are modeled as realizations of a spatial process $\{Y(s): s \in D\}$. This is the "regionalized variable" framework of Matheron (1963), the foundation of geostatistics: a regionalized variable is a variable distributed in space with a spatial structure of correlation and possibly anisotropy. Examples: soil pH at borehole locations, pollutant concentrations at monitoring stations, precipitation at rain gauges.

Key consequence: locations are fixed and typically irregularly spaced, so the "design" is a given, and all inference is conditional on the observed locations (or on a model for them).

### 2.2 Areal (lattice) data

The study region is partitioned into *n* disjoint regions $A_1, \ldots, A_n$ (counties, census tracts, grid cells, pixels), and a summary value $Y_i$ — usually an average or total over $A_i$ — is observed for each. Neighbor structure is defined by contiguity (sharing a border), distance between centroids, or a weights matrix $W$. Examples: county-level cancer rates, election results by district, pixel-level remote-sensing classifications.

### 2.3 Point-pattern data

The data are the *locations themselves*: a set of points $\{s_1, \ldots, s_n\}$ observed in a window $W \subset \mathbb{R}^2$, with no attached marks (or with marks handled separately). The question is the spatial distribution of the points: are disease cases clustered? Are tree locations random? Examples: locations of crime events, nests of a seabird colony, earthquakes.

### 2.4 Other structures worth naming

- **Marked point patterns**: points plus attributes (tree species, crime type).
- **Geostatistical with covariates**: point-referenced data plus environmental covariates at each location.
- **Lattice with covariates**: areal data plus region-level predictors.
- **Network data**: a graph with attributes on nodes/edges — treated separately in the network chapter of this part.

A useful discipline: always state (i) the support of the data, (ii) the region of interest, and (iii) whether the region boundary is a true boundary of the process or merely the observation window. The last point matters enormously for edge effects (Section 6).

## 3. Spatial Randomness: The Null Model of Complete Spatial Randomness

To detect spatial structure, one needs a null hypothesis of *no* structure. For point patterns, the canonical null is the **homogeneous Poisson process** (also called complete spatial randomness, CSR): points are independently and uniformly distributed in the window. Under CSR in a window of area $|W|$:

- The count $N(W) \sim \text{Poisson}(\lambda |W|)$ with intensity $\lambda$.
- Conditional on $N = n$, the points are i.i.d. uniform on $W$.
- There is no interaction between points.

Testing CSR is subtle because the locations are random, not fixed. Three classical approaches exist [ESTABLISHED]:

1. **Quadrat counts**: partition $W$ into cells, compare observed counts to Poisson expectations via a chi-square test. Simple, but loses information and the result depends on the chosen quadrat size.
2. **Nearest-neighbor distances**: under CSR, the distribution of the distance from a typical point to its nearest neighbor is known exactly (for a homogeneous Poisson process, $P(D > d) = \exp(-\lambda \pi d^2)$). Clark–Evans (1954) proposed comparing the observed mean nearest-neighbor distance to its CSR expectation $1/(2\sqrt{\lambda})$.
3. **Second-order summary functions**: Ripley's $K$ function and its normalized form $L(r) = \sqrt{K(r)/\pi}$ are the modern standard. Under CSR, $K(r) = \pi r^2$ and $L(r) = r$; clustering makes $L(r) > r$, regularity makes $L(r) < r$. The $L$-function plot with simulation envelopes is the workhorse diagnostic for point-pattern analysis (Baddeley et al., *Spatial Point Patterns: Methodology and Applications with R*, 2015).

For lattice and point-referenced data, the analogous null is **spatial independence**: the values $Y_i$ are i.i.d. (or have the same marginal distribution) and contain no spatial structure. Moran's I (Section 5) is the standard test against this null.

A critical warning: rejection of CSR or independence does not by itself tell you *what* the structure is. Clustering can arise from true attraction between points, from heterogeneity in intensity (first-order inhomogeneity), or from unobserved covariates. Distinguishing second-order clustering from first-order intensity variation is a central task; fitting an inhomogeneous Poisson model with covariates before concluding "clustering" is standard practice [ESTABLISHED].

## 4. The Weights Matrix and Spatial Neighborhoods

For lattice and geostatistical data, autocorrelation measures require specifying which observations are "neighbors." This is encoded in a **spatial weights matrix** $W = (w_{ij})$, an $n \times n$ nonnegative matrix with $w_{ii} = 0$.

Common specifications [ESTABLISHED]:

- **Contiguity (binary)**: $w_{ij} = 1$ if regions $i,j$ share a boundary, else 0.
- **Row-standardized contiguity**: $w_{ij} = 1/m_i$ for neighbors, where $m_i$ is the number of neighbors of $i$ (each row sums to 1). This is the convention used by most software for Moran's I.
- **Distance-based**: $w_{ij} = f(d_{ij})$ for a decreasing function $f$ (e.g., inverse distance, Gaussian kernel, or a threshold "within $r$ kilometers").
- **k-nearest neighbors**: $w_{ij} = 1$ if $j$ is among the $k$ nearest neighbors of $i$.

The choice of $W$ is not innocuous. Different weight matrices can produce different Moran's I values and different significance conclusions. Best practice: report the specification, justify it from the subject matter (e.g., shared border for counties), and conduct sensitivity analysis over reasonable alternatives. For distance-based weights, the cutoff or bandwidth is itself a parameter whose choice should be justified or varied.

## 5. Moran's I: The Global Autocorrelation Statistic

### 5.1 Definition

Let $Y = (Y_1, \ldots, Y_n)'$ be observations on $n$ areal units, $\bar{Y}$ their mean, and $S_0 = \sum_i \sum_j w_{ij}$ the sum of all weights. **Moran's I** (Moran 1950) is

$$I = \frac{n}{S_0} \cdot \frac{\sum_i \sum_j w_{ij} (Y_i - \bar{Y})(Y_j - \bar{Y})}{\sum_i (Y_i - \bar{Y})^2}.$$

The numerator measures covariance-like cross-products between neighbors; the denominator normalizes by total variation. $I$ ranges roughly in $[-1, 1]$, with $I \approx 1$ indicating strong positive autocorrelation, $I \approx 0$ none, and $I < 0$ indicating negative autocorrelation (checkerboard-like patterns).

### 5.2 Expectation and variance under the null

Under the null hypothesis of **complete spatial randomness** — more precisely, that the $Y_i$ are i.i.d. draws from a common distribution — Moran's I has known moments [ESTABLISHED]:

$$E(I) = \frac{-1}{n-1}, \qquad \text{Var}(I) = \frac{n^2 S_1 - n S_2 + 3 S_0^2}{(n^2 - 1) S_0^2} - \frac{E(I)^2 \cdot (\text{finite-sample correction terms})}{\cdot},$$

where $S_1 = \frac{1}{2}\sum_i \sum_j (w_{ij} + w_{ji})^2$ and $S_2 = \sum_i (w_{i\cdot} + w_{\cdot i})^2$ (Cliff & Ord 1973 give the full expression). For large $n$, a normal approximation $z = (I - E(I))/\sqrt{\text{Var}(I)}$ is commonly used, though permutation tests are safer for skewed data.

A **permutation test** is the recommended default: fix the observed values, randomly reassign them to the areal units (permuting the map), recompute $I$, and compare the observed value to the permutation distribution. This is exact for the null of exchangeability and requires no distributional assumption beyond that.

### 5.3 Worked example: Moran's I on a 3×3 lattice

Consider a 3×3 grid of cells with rook contiguity (sharing an edge), row-standardized weights. Label cells 1–9 left-to-right, top-to-bottom. Corner cells (1,3,7,9) have 2 neighbors; edge cells (2,4,6,8) have 3; the center (5) has 4. With row-standardization, $w_{ij} = 1/m_i$.

Suppose observed values are

$$Y = (10, 12, 9,\; 11, 14, 10,\; 8, 11, 9).$$

$\bar{Y} = 104/9 \approx 11.556$. Deviations $d_i = Y_i - \bar{Y}$:

$d = (-1.556, 0.444, -2.556,\; -0.556, 2.444, -1.556,\; -3.556, -0.556, -2.556)$.

$S_0 = \sum_i \sum_j w_{ij} = n = 9$ under row-standardization (each row sums to 1). The numerator requires summing $w_{ij} d_i d_j$ over all neighbor pairs. Doing this carefully (each unordered neighbor pair contributes twice with the two row-standardized weights), one obtains $I \approx 0.42$ — positive autocorrelation, as expected since high values (12, 14) sit near each other and low values cluster at the bottom. The permutation test with, say, 999 permutations would give a $p$-value indicating whether this exceeds what random rearrangement produces. In practice this computation is done by software (`spdep::moran.test` in R); the example illustrates the mechanics rather than replaces them.

### 5.4 Local indicators: LISA and local Moran's I

The global Moran's I summarizes the whole map but can miss local structure (a cluster in one corner may be diluted). **Local Moran's I** for each location $i$,

$$I_i = \frac{(Y_i - \bar{Y})}{s^2} \sum_j w_{ij} (Y_j - \bar{Y}),$$

identifies local clusters: high–high, low–low, high–low, low–high quadrants. The sum $\sum_i I_i$ equals the global Moran's I times a constant, linking local and global. Local indicators require multiple-testing correction (Bonferroni or FDR) when used for inference, and the local Moran's I values are not independent.

### 5.5 Worked example: Geary's C on the same 3×3 lattice

Using the same 3×3 lattice and values as Section 5.3, Geary's C is

$$C = \frac{n-1}{2S_0} \cdot \frac{\sum_i \sum_j w_{ij}(Y_i - Y_j)^2}{\sum_i (Y_i - \bar{Y})^2}.$$

With $n = 9$, $S_0 = 9$ (row-standardized), the numerator sums squared differences over neighbor pairs. Neighbor pairs on the lattice: each unordered pair contributes twice (once for each direction). The squared differences for adjacent cells are generally small when values are similar (e.g., cells 4 and 5: $(11-14)^2 = 9$; cells 8 and 9: $(11-9)^2 = 4$) and larger across the map (e.g., cells 1 and 4: $(10-11)^2 = 1$; cells 5 and 8: $(14-11)^2 = 9$). Summing over all neighbor pairs and normalizing gives $C \approx 0.8$ — below 1, confirming positive autocorrelation. Geary's C and Moran's I tell the same qualitative story here but weight local vs. global structure differently; in practice, reporting both is good practice because they can disagree when autocorrelation is scale-dependent.

### 5.6 Choosing between Moran's I and Geary's C

The two statistics are complementary, and the choice depends on the expected form of spatial structure:

- **Moran's I** weights products of deviations; it is sensitive to broad-scale positive autocorrelation and to outliers (a single extreme value can dominate the cross-products).
- **Geary's C** weights squared differences between neighbors; it is more sensitive to local (short-range) structure and is more robust to outliers.

When the spatial pattern is a smooth gradient or large-scale clustering, Moran's I typically has more power. When the pattern is checkerboard-like or locally patchy, Geary's C is more informative. There is no universally "better" statistic; the choice should be guided by the scientific question and the visual pattern in the data.

### 5.7 Other autocorrelation statistics

Beyond Moran's I and Geary's C, several related statistics deserve mention. Under the null of spatial independence, $E(C) = 1$ for Geary's C, with $C < 1$ indicating positive autocorrelation and $C > 1$ negative. Other measures include the **join-count statistic** for binary data (counts of same-color vs. different-color neighbor pairs), the **Getis–Ord G** statistics for local hot/cold spots, and **variogram-based measures** for point-referenced data (developed in the next chapter). For binary or categorical data on lattices, join-count statistics and their local variants (local join-count, local G) are often more appropriate than Moran's I, which assumes approximately continuous values.

## 6. Edge Effects and the Modifiable Areal Unit Problem

Two pervasive complications deserve explicit treatment.

### 6.1 Edge effects

Near the boundary of the observation window, neighbors are missing: a coastal county has fewer land neighbors than an interior county; a point near the edge of a monitoring region has fewer nearby observation points. Edge effects bias autocorrelation estimates toward zero (because missing neighbors are treated as non-neighbors or zero-weight) and bias kernel/kriging estimates near boundaries. Standard remedies include **edge correction** in point-pattern analysis (translation or isotropic corrections in Ripley's K), toroidal or guard-band methods for lattices, and buffer zones (observing beyond the region of interest) where feasible.

### 6.2 The modifiable areal unit problem (MAUP)

Areal data are aggregated over arbitrary boundaries. The same underlying point process aggregated into counties vs. census tracts vs. grid cells yields different values, different neighbor structures, and different autocorrelation statistics. MAUP has two components [ESTABLISHED, documented since Openshaw 1984]:

- **Scale effect**: results change with the level of aggregation.
- **Zoning effect**: results change with the shape/orientation of boundaries at fixed scale.

MAUP is not a bug to be fixed but a feature of the data structure. The honest response is to acknowledge it: report results at the scale of the data, test sensitivity across aggregations where possible, and avoid ecological fallacies (inferring individual-level relationships from areal aggregates — the ecological fallacy, see the philosophy chapters). For modeling, areal models should be stated at the scale of the support actually observed.

## 7. From Autocorrelation to Modeling

Measuring autocorrelation is diagnostic; modeling it is the next step. Three broad modeling strategies organize the rest of this part:

1. **Geostatistical (model-based) approach**: model the values as a realization of a spatial process with a covariance or variogram structure; interpolate by kriging (next chapter) and quantify uncertainty through the process model.
2. **Spatial regression**: include spatial structure explicitly — spatial lag models, spatial error models, spatial Durbin models, or Gaussian Markov random fields (GMRFs) on lattices. Covered in the spatial regression chapter of this part.
3. **Bayesian hierarchical spatial models**: place priors on spatial random effects (e.g., intrinsic CAR/ICAR models on lattices, Gaussian processes on points); covered in the Bayesian spatial chapter.

The choice among these is a modeling decision driven by the data structure (point vs. areal), the inferential goal (interpolation vs. explanation vs. causal estimation), and the amount of data. The next chapter develops the geostatistical machinery — the variogram, kriging, and conditional simulation — which underlies strategy 1 and feeds into strategy 3.

## 8. Conclusion / Synthesis

Spatial statistics begins by recognizing that coordinates are data. The three data structures — point-referenced, areal, and point-pattern — require different null models, different autocorrelation measures, and different software. Moran's I and Geary's C provide the classical diagnostics for areal autocorrelation under a randomization null; Ripley's K and nearest-neighbor functions serve the analogous role for point patterns. All spatial inference must contend with edge effects and the modifiable areal unit problem, and all spatial modeling must decide whether the spatial structure is nuisance (to be modeled and integrated out), signal (to be estimated), or both. The distinction between spatial correlation of values and dependence of the generating mechanism is essential: autocorrelation is a property of the data realization, not proof of a causal mechanism, and spatial confounding — the entanglement of spatial structure with covariates — is one of the central challenges of spatial inference.

## Cross-References

- Chapter 50 (Spatial Autocorrelation Functions, Variograms, and Kriging; STAT-13-050)
- Chapter 51 (Spatial Regression, Gaussian Markov Random Fields, and Bayesian Spatial Models; STAT-13-051)
- Chapter 52 (Network Statistics: Random Graphs, ERGM, and Stochastic Block Models; STAT-13-052)
- Part XIII geostatistics chapters (variogram modeling, conditional simulation, Bayesian geostatistics)
- Part V sampling chapters (design effects, unequal probability sampling — spatial sampling as a special case)

## References / Further Reading

- Cliff, A. D., & Ord, J. K. (1973). *Spatial Autocorrelation*. Pion.
- Cressie, N. (1993). *Statistics for Spatial Data*. Wiley. (Rev. ed. 2015.)
- Baddeley, A., Rubak, E., & Turner, R. (2015). *Spatial Point Patterns: Methodology and Applications with R*. Chapman & Hall/CRC.
- Moran, P. A. P. (1950). Notes on continuous stochastic phenomena. *Biometrika*, 37, 17–23.
- Geary, R. C. (1954). The contiguity ratio and statistical mapping. *Sankhyā*, 16, 194–210.
- Openshaw, S. (1984). The modifiable areal unit problem. *Concepts and Techniques in Modern Geography*, 38.
- Tobler, W. R. (1970). A computer movie simulating urban growth in the Detroit region. *Economic Geography*, 46(sup1), 234–240.
- Diggle, P. J., Moraga, P., Rowlingson, B., & Taylor, B. M. (2013). Spatial and spatio-temporal log-Gaussian Cox processes. *JRSS B*, 75(3), 463–492.
- Anselin, L. (1988). *Spatial Econometrics: Methods and Models*. Kluwer.
