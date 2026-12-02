---
domain_id: STAT-22-096
title: Advanced Statistical Visualization I — Density, Projection, and Model-Based Displays
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p22b
keywords: [density estimation, contour plots, MDS, t-SNE, UMAP, parallel coordinates, heatmaps, survival curves, forest plots, calibration plots]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/22_STATISTICAL_VISUALIZATION/CH096_ADVANCED_STATISTICAL_VISUALIZATION_I.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Advanced Statistical Visualization I — Density, Projection, and Model-Based Displays

## Abstract

This chapter develops advanced statistical visualization techniques for displays that go beyond the elementary encodings of Chapter 89. We treat four families. First, density and contour displays — two-dimensional kernel density estimation, contour construction, bandwidth selection, and the pitfalls of smoothing arbitrary data. Second, dimensionality-reduction displays — classical MDS, t-SNE, and UMAP — including what distances they preserve, what they distort, and the cluster-distance-interpretation errors they invite. Third, specialized statistical graphics — parallel coordinates, heatmaps and association plots, survival curves and cumulative hazard displays, forest plots for meta-analysis, and calibration plots for probabilistic predictions. For each family we give construction principles, interpretation rules, and failure modes. The chapter assumes the foundations of Chapter 89 (visual encoding, graphical integrity) and feeds directly into Chapter 108, which treats posterior and simulation-based displays.

## Keywords

kernel density estimation; contour plots; multidimensional scaling; t-SNE; UMAP; parallel coordinates; heatmap; survival analysis graphics; forest plot; calibration plot

## 1. Density and Contour Displays

### 1.1 Why density displays [ESTABLISHED]

Histograms bin continuous data into discrete intervals; the binning choice can create or destroy visible structure — a multimodal distribution can appear unimodal under coarse bins, and sampling noise can appear as spurious peaks under fine bins. Kernel density estimation (KDE) replaces the histogram with a smooth function: given observations $x_1, \dots, x_n$ and a kernel $K$ with bandwidth $h$,

$$\hat{f}(x) = \frac{1}{nh}\sum_{i=1}^{n} K\!\left(\frac{x - x_i}{h}\right),$$

which estimates the underlying density $f$ under the usual conditions (Rosenblatt 1956; Parzen 1962). The bandwidth trades bias for variance: small $h$ yields a wiggly, high-variance estimate; large $h$ yields an oversmoothed, biased estimate. Bandwidth selection — plug-in rules (Silverman 1986), cross-validation, and rule-of-thumb formulas — is treated in the chapter on nonparametric methods; for visualization the practical point is that the displayed density is *always an estimate*, and different bandwidths are different pictures of the same data.

### 1.2 Two-dimensional density and contour plots [ESTABLISHED]

For bivariate data $(x_i, y_i)$, KDE generalizes to

$$\hat{f}(x,y) = \frac{1}{n h_x h_y}\sum_{i=1}^{n} K\!\left(\frac{x-x_i}{h_x},\frac{y-y_i}{h_y}\right),$$

producing a smooth surface rendered either as a filled contour plot, a set of nested contour lines, or a perspective surface. Contour displays excel at showing ridge structure, clusters, and correlation in joint distributions — structure invisible in two separate marginal histograms. A contour plot of a bivariate normal is elliptical with eccentricity determined by correlation; deviations from ellipticity reveal skewness, multimodality, or dependence beyond linear correlation.

### 1.3 Interpretation pitfalls of density displays [ESTABLISHED]

Several systematic errors recur. First, **contour level misreading**: viewers cannot reliably rank contour densities, and the visual "mass" of a filled region depends on the level chosen — a plot of a high contour level can make a diffuse distribution look concentrated. Second, **area-as-density error**: the area inside a contour is not proportional to probability mass; mass lives between contours, not inside them. Third, **boundary and support artifacts**: KDE places mass outside the feasible support (negative values for positive variables) unless boundary-corrected kernels are used. Fourth, **bandwidth as hidden parameter**: because smoothing is invisible, readers cannot tell whether a feature is a data feature or a bandwidth artifact; good practice is to report the bandwidth and, where structure matters, show two bandwidths side by side (small multiples). Cleveland (1994) recommended contour displays over 3-D surface plots because surfaces encode depth in a channel (perspective, occlusion) that humans decode poorly — contours restore position-based encoding on the plane.

### 1.4 Violin plots and letter-value plots [ESTABLISHED]

A related family renders the density itself in miniature: the violin plot (Hintze & Nelson 1998) mirrors a KDE beside a boxplot, showing shape for many groups simultaneously. Violin width encodes density, not count, and the mirrored halves are identical — so violin plots cannot show asymmetry unless the two sides are decoupled (as in `geom_violin(draw_quantiles=)` or split violins for two groups). Letter-value plots (Hofmann, Wickham & Kafadar 2017) generalize boxplots by adding progressively finer quantile "letters," tracing the full distribution tail behavior while remaining robust — they extend the boxplot's resistance to outliers rather than smoothing over them.

## 2. Dimensionality-Reduction Displays

### 2.1 Classical MDS [ESTABLISHED]

Multidimensional scaling (Torgerson 1952; Kruskal 1964) embeds objects into a low-dimensional space so that interpoint distances approximate a given dissimilarity matrix $D = (d_{ij})$. Classical (metric) MDS takes the double-centered matrix $B = -\tfrac{1}{2} J D^{(2)} J$ (where $D^{(2)}$ is the elementwise square of distances and $J$ centers) and extracts eigenvectors scaled by $\sqrt{\lambda_k}$ as coordinates. The eigenvalues quantify how much variance each dimension explains; plotting eigenvalues (a "scree" display) is itself a diagnostic of dimensionality adequacy. Nonmetric MDS instead preserves only the *rank order* of distances, fitting an isotonic regression between data dissimilarities and embedded distances — useful when distances are ordinal or only approximately meaningful.

### 2.2 t-SNE and UMAP [EMERGING]

Modern embedding methods optimize different objectives. t-Distributed Stochastic Neighbor Embedding (van der Maaten & Hinton 2008) minimizes the Kullback–Leibler divergence between pairwise similarities in high- and low-dimensional space, using Student-t kernels in the low-dimensional space to counteract the crowding problem (the tendency of all points to collapse toward the center when a Gaussian kernel is used in 2-D). UMAP (McInnes, Healy & Melville 2018) instead optimizes a fuzzy-set cross-entropy between fuzzy simplicial complexes, producing embeddings faster and often better preserving global structure than t-SNE. Both methods are stochastic — different random seeds produce different plots — and both have parameters (perplexity, number of neighbors, learning rate, min-dist) that materially change the picture.

### 2.3 What these displays do and do not show [CONTESTED]

The dominant interpretive failure of embedding plots is treating visual cluster separation as evidence of real cluster separation. t-SNE and UMAP can *create* apparent clusters from uniform data and *separate* clusters that overlap in the original space; conversely, inter-cluster distances in the embedding are not proportional to distances in the data. Published guidance [EMERGING]:

- Report the perplexity/neighbors parameter and random seed; regenerate across seeds to check stability.
- Validate apparent clusters against the original high-dimensional space (e.g., by a clustering metric computed in input space, not plot space).
- Use the embedding for *hypothesis generation*, then confirm with model-based clustering whose assumptions are stated.
- Never infer cluster sizes from dot density — each point is one observation, but cluster *area* has no quantitative meaning.
- For confirmatory claims, prefer displays grounded in defined distances (PCA biplots, MDS with stress values) over stochastic embeddings.

A useful heuristic: an embedding plot answers "what neighborhoods exist"; it cannot answer "how far apart are neighborhoods" or "how many observations are in each." Claims requiring those answers need the underlying distances.

### 2.4 PCA biplots and factor displays [ESTABLISHED]

Principal component analysis (Chapter 88 of this part) produces coordinates with a *linear* interpretation: loadings are correlations between original variables and components, scores are projections of observations. A biplot overlays variable vectors (loadings) and observation points (scores), letting viewers read which variables drive which separation — a property neither t-SNE nor UMAP provides. Factor analysis displays extend this to latent-variable models. The interpretive advantage of linear methods is exactly their limitation: if the structure is nonlinear, PCA can miss it; if the goal is discovery of nonlinear neighborhoods, PCA will not find them. Choosing between them is a modeling decision, not a preference.

## 3. Parallel Coordinates

### 3.1 Construction [ESTABLISHED]

Parallel coordinates (Inselberg 1985) display multivariate data by drawing one vertical axis per variable, each scaled to its range, and connecting each observation's values with a polyline. A dataset of $n$ observations in $p$ dimensions becomes $n$ polylines over $p$ parallel axes. The technique inverts the scatterplot's dimensionality problem: instead of projecting high dimensions down, it *juxtaposes* them, letting the viewer trace individual profiles and detect intersections, bands, and clusters.

### 3.2 Reading and design rules [ESTABLISHED]

Key reading rules: a horizontal band across all axes indicates a consistent ordering or a shared level across variables; crossing patterns between two axes indicate negative association between those variables; dense regions indicate common profiles. Design choices matter: axis order determines which adjacent-variable relationships are most visible (adjacent axes show pairwise dependence most clearly, so ordering axes to place related variables together — or to trace a hypothesized path — is the main analytic act); axis scale must be consistent across panels when comparing groups; and overplotting quickly destroys readability beyond a few hundred observations, requiring alpha blending, subsampling with disclosure, or aggregation (e.g., density ribbons behind lines).

### 3.3 Strengths and limits [ESTABLISHED]

Parallel coordinates handle mixed-type data (after appropriate scaling), reveal profile-level structure ("which observations have high X but low Y?"), and support interactive reordering as a core exploration gesture. Their limits: they do not preserve metric distances — a viewer cannot judge how *different* two profiles are, only how they differ on displayed variables; they suffer from occlusion; and they require the analyst to mentally integrate across axes, a serial rather than parallel task. They are best used for profile discovery and hypothesis generation, complemented by scatterplot matrices for pairwise verification.

## 4. Heatmaps and Association Plots

### 4.1 Heatmaps for matrices [ESTABLISHED]

A heatmap renders a matrix — correlation matrix, contingency table, adjacency matrix, confusion matrix, or any $n \times m$ quantitative array — as a grid of colored cells. For symmetric matrices (correlations, distances), the lower triangle is often suppressed to avoid redundancy; for contingency tables, the raw counts, row percentages, or contributions to chi-square can be mapped to color. The critical design choice is the color scale: sequential for one-directional quantities (counts, distances), diverging for quantities with a meaningful midpoint (correlations around 0, log-fold-changes around 0). Annotations (cell values) should be added when exact values matter, since color alone cannot convey magnitude precisely — color is a poor quantitative channel per Cleveland and McGill (1984), so heatmaps are best for *pattern* detection, with exact values in a companion table or tooltip.

### 4.2 Association plots [EMERGING]

Association plots (Friendly 1994) extend mosaic plots to display departures from independence in contingency tables: rectangle area is proportional to expected cell frequency under independence, and the rectangle's position within its tile encodes the sign and magnitude of the residual $(O - E)/\sqrt{E}$. This makes association plots the standard display for testing independence visually — clusters of rectangles shifted in the same direction reveal systematic association patterns that chi-square summaries compress into a single number. They are particularly valuable for sparse tables where residuals are heterogeneous.

### 4.3 Clustering displays [ESTABLISHED]

Heatmaps are frequently paired with hierarchical clustering dendrograms (the "heatmap + dendrogram" of Eisen et al. 1998 in gene-expression analysis): rows and columns are reordered by clustering so that similar profiles are adjacent, making block structure visible. The danger is that the clustering itself is a model with assumptions (linkage method, distance metric) that the plot does not display — the dendrogram's branch heights encode merge distances, but viewers rarely interpret them quantitatively. Reporting the clustering method alongside the plot, and marking cluster boundaries explicitly, is necessary for interpretability.

## 5. Survival Analysis Displays

### 5.1 Kaplan–Meier curves [ESTABLISHED]

Time-to-event data with right censoring is conventionally displayed by the Kaplan–Meier (product-limit) estimator (Kaplan & Meier 1958): a step function

$$\hat{S}(t) = \prod_{t_j \le t}\left(1 - \frac{d_j}{n_j}\right),$$

where $d_j$ is the number of events and $n_j$ the number at risk just before time $t_j$. The curve steps down at each event time and is flat between events; censored observations reduce $n_j$ without stepping the curve. Display conventions: step plots (not smooth lines, which falsely imply continuous hazard), confidence bands (Greenwood's formula or log-log transform for better small-sample behavior), and a risk table beneath the axis showing numbers at risk at fixed time points — without the risk table, late-time portions of the curve may rest on a handful of subjects and appear more precise than they are.

### 5.2 Cumulative hazard and competing displays [ESTABLISHED]

The Nelson–Aalen cumulative hazard estimator $\hat{H}(t) = \sum_{t_j \le t} d_j/n_j$ is often plotted alongside or instead of $\hat{S}$; for small samples it is less biased, and on the complementary log-log scale it linearizes proportional-hazards models. Competing-risks data require cumulative incidence functions (not cause-specific hazards plotted as if they were survival probabilities — a common error where summing cause-specific curves exceeds 1). Multi-state models use stacked or faceted displays per transition. The interpretive principle throughout: survival displays are *estimator outputs*, and the number at risk is the effective sample size at each time — a curve extending into sparse-risk territory is a small-sample estimate regardless of its visual smoothness.

## 6. Meta-Analysis and Model-Evaluation Displays

### 6.1 Forest plots [ESTABLISHED]

The forest plot displays effect estimates (typically log-scale for ratios) with confidence intervals as horizontal lines or boxes, one row per study, a summary diamond for the pooled estimate, and often a vertical line at the null (0 or 1). The box width is sometimes proportional to study weight (inverse-variance or sample size), making the display simultaneously a precision-weighted display — studies with wide intervals and narrow boxes contribute little to the pooled estimate, which is visually apparent. Forest plots are the canonical display for heterogeneity assessment: if intervals overlap substantially, heterogeneity is low; systematic ordering by study characteristic suggests subgroup effects. The plot answers "what does each study say and how precisely" — a question no single number answers.

### 6.2 Calibration plots [EMERGING]

For probabilistic predictions (risk scores, forecasts), a calibration plot bins predicted probabilities and plots observed event frequencies against predicted means — ideally with a diagonal reference line. Miscalibration patterns are diagnostic: points above the diagonal indicate under-prediction (events more frequent than predicted), points below indicate over-prediction; an S-shaped deviation suggests a link-function misspecification; a flat line at the base rate suggests the predictor carries no signal. Calibration is distinct from discrimination (AUC, C-index): a model can be perfectly calibrated and useless (predicting the base rate) or well-discriminating and miscalibrated. Both must be displayed together — the calibration plot shows *level* accuracy, the discrimination measure shows *ranking* accuracy, and neither substitutes for the other. For continuous outcomes, calibration generalizes to reliability diagrams and probability integral transform (PIT) histograms; for binary outcomes, the Hosmer–Lemeshow test provides a formal check but the plot is more informative because it localizes miscalibration across the probability range.

## 7. Design Synthesis

Advanced displays share a common vulnerability: they render *estimated structure* — a smoothed density, an optimized embedding, a fitted survival curve, a pooled effect — and the estimation step is invisible unless deliberately disclosed. The design rules that follow from this are uniform: (a) state the estimator and its tuning parameters (bandwidth, perplexity, linkage, binning) in or near the plot; (b) show the raw-data context where feasible (rug plots, scatter overlays, histograms beside densities); (c) annotate sample sizes and numbers at risk where they vary across the display; (d) prefer displays whose visual distances preserve quantitative meaning over those optimized for cluster discovery, unless discovery is the stated goal; (e) generate multiple views under reasonable parameter variation before committing to one. Chapter 108 extends this to posterior and simulation displays, where the estimation step is replaced by Monte Carlo sampling and the same disclosure principles apply with greater force.

## Conclusion / Synthesis

Advanced statistical visualization trades the simplicity of elementary charts for the ability to display structure that elementary charts cannot: joint densities via contours, high-dimensional neighborhoods via embeddings and parallel coordinates, matrix patterns via heatmaps, time-to-event risk via survival curves, and model trustworthiness via forest and calibration plots. Each display is an estimator rendered as geometry, and each carries characteristic failure modes — hidden tuning parameters, distorted distances, sparse-risk tails, miscalibrated levels. The statistically literate practitioner treats these displays as model outputs requiring the same scrutiny as numerical estimates: parameters reported, assumptions stated, and conclusions cross-checked against displays that preserve quantitative meaning.

## Cross-References

- Chapter 89 (Statistical Visualization Foundations and Visual Encoding; STAT-22-089)
- Chapter 108 (Advanced Statistical Visualization II — Bayesian, Simulation, and Integrity Displays; STAT-22-108)
- Chapter on nonparametric density estimation (Part XI; STAT-11-xxx)
- Chapter on survival analysis (Part XII; STAT-12-xxx)
- Chapter on meta-analysis (Part XVIII; STAT-18-xxx)

## References / Further Reading

- Cleveland, W. S. (1994). The elements of graphing data. *Atlantic Monthly*, 272(3), 70–79.
- Cleveland, W. S., & McGill, R. (1984). Graphical perception: Theory, experimentation, and application to the development of graphical methods. *JASA*, 79, 531–554.
- Eisen, M. B., Spellman, P. T., Brown, P. O., & Botstein, D. (1998). Cluster analysis and display of genome-wide expression patterns. *PNAS*, 95, 14863–14868.
- Friendly, M. (1994). Mosaic displays for multi-way contingency tables. *JASA*, 89, 905–913.
- Harrell, F. E. (2015). *Regression Modeling Strategies* (2nd ed.). Springer. (Calibration and validation chapters.)
- Hintze, J. L., & Nelson, R. D. (1998). Violin plots: A box plot–density trace synergism. *American Statistician*, 52, 181–184.
- Hofmann, H., Wickham, H., & Kafadar, K. (2017). Letter-value plots: Boxplots for large data. *Journal of Computational and Graphical Statistics*, 26, 469–477.
- Inselberg, A. (1985). The plane with parallel coordinates. *The Visual Computer*, 1, 69–91.
- Kaplan, E. L., & Meier, P. (1958). Nonparametric estimation from incomplete observations. *JASA*, 53, 457–481.
- Kruskal, J. B. (1964). Multidimensional scaling by optimizing goodness of fit to a nonmetric hypothesis. *Psychometrika*, 29, 1–27.
- McInnes, L., Healy, J., & Melville, J. (2018). UMAP: Uniform manifold approximation and projection for dimension reduction. *arXiv:1802.03426*.
- Parzen, E. (1962). On estimation of a probability density function and mode. *Annals of Mathematical Statistics*, 33, 1065–1076.
- Rosenblatt, M. (1956). Remarks on some nonparametric estimates of a density function. *Annals of Mathematical Statistics*, 27, 832–837.
- Silverman, B. W. (1986). *Density Estimation for Statistics and Data Analysis*. Chapman & Hall.
- Torgerson, W. S. (1952). Multidimensional scaling: I. Theory and method. *Psychometrika*, 17, 401–419.
- van der Maaten, L., & Hinton, G. (2008). Visualizing data using t-SNE. *JMLR*, 9, 2579–2605.
