---
domain_id: AA-04-048
title: Computational Geometry and Spatial Analysis in Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: math-dept-agent
keywords: [computational geometry, spatial analysis, Voronoi, Delaunay, k-d trees, HEALPix, point processes, spatial statistics, nearest neighbors, clustering]
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/04_MATHEMATICS/computational_geometry_spatial_analysis.md
document_type: document
last_reviewed: 2026-11-24
---

# Computational Geometry and Spatial Analysis in Astronomy

## Abstract

Astronomy is fundamentally spatial: objects are points on the
sky or in three-dimensional space, and the analysis of their
distribution, clustering, and geometry is central to
understanding the universe. Computational geometry — algorithms
for points, lines, polygons, and spatial data structures —
provides the tools for this analysis: spatial indexing (k-d
trees, ball trees, HEALPix), nearest-neighbor searches,
Voronoi tessellations, Delaunay triangulations, convex hulls,
and spatial point process statistics. This treatise develops
computational geometry and its astronomical applications:
catalog cross-matching, clustering analysis, large-scale
structure statistics, galaxy environment measures, and the
geometry of the cosmic web.

## 1. Definition and Scope

**Computational geometry**: algorithms for geometric problems —
point location, range searching, nearest neighbors, convex
hulls, Voronoi diagrams, Delaunay triangulations, spatial
partitioning.

**Spatial analysis**: statistical analysis of spatial data —
point patterns, spatial autocorrelation, clustering, spatial
interpolation, spatial point processes.

**Key data structures**: k-d trees, ball trees, R-trees,
quadtrees, grid-based partitioning, HEALPix (hierarchical
equal-area isolatitude pixelation of the sphere).

Astronomical applications: catalog cross-matching (Gaia vs.
2MASS vs. SDSS), clustering analysis (friend-of-friends,
DBSCAN), large-scale structure (two-point correlation,
power spectrum), galaxy environment (local density,
nearest neighbors), void finding, cosmic web identification,
source association in crowded fields, and image analysis
(source extraction, deblending).

## 2. Historical Origins

Computational geometry emerged in the 1970s–1980s with the
advent of computers: Delaunay triangulation (1934), Voronoi
diagrams (1908), convex hull algorithms (Graham scan 1972,
Quickhull 1977), k-d trees (Bentley 1975), and spatial
data structures. The field was formalized by Preparata and
Shamos (*Computational Geometry: An Introduction*, 1985).

Astronomy's role: positional astronomy has always been
spatial — catalogs of star positions date to Hipparchus
(c. 130 BCE) and Ptolemy (c. 150 CE). The Harvard College
Observatory's Carte du Ciel project (1887–) aimed to
photograph the entire sky. Modern digital surveys (SDSS,
2MASS, Gaia, DES, LSST) produce billions of positions requiring
sophisticated spatial indexing. The spherical geometry of
the sky requires special treatment (HEALPix, igloo, hierarchical
triangular meshes).

## 3. Development of Understanding

- **Voronoi**: Voronoi diagrams (1908) — partition of space
  by nearest sites.
- **Delaunay**: Delaunay triangulation (1934) — dual of
  Voronoi diagram.
- **Bentley**: k-d trees (1975) — multidimensional search.
- **Preparata/Shamos**: computational geometry textbook
  (1985).
- **Górski**: HEALPix (2005) — spherical pixelation.
- **Modern**: spatial point processes, marked point processes,
  machine learning for spatial patterns.

## 4. Fundamental Mathematical Concepts

### 4.1 Points and spatial data structures

Points in $\\mathbb{R}^d$ (typically $d = 2$ for sky, $d = 3$
for space). Basic operations:

- **Range search**: find all points in region.
- **Nearest neighbor**: find closest point(s).
- **k-nearest neighbors**: find $k$ closest points.
- **Orthogonal range search**: find points in axis-aligned box.

### 4.2 k-d trees

Binary tree partitioning space by alternating coordinate
splits. Each node splits space along one dimension at a
median point. Operations: $O(\\log n)$ average for search,
$O(n^{1-1/d})$ for range search in $d$ dimensions.

**Applications**: nearest-neighbor search in high-dimensional
parameter space (e.g., photometric redshift estimation,
machine learning).

### 4.3 Ball trees and vantage point trees

Metric trees using distance rather than coordinate splits.
Ball trees partition by hyperspheres; vantage point trees
use reference points. Better for high-dimensional or
non-Euclidean metrics.

### 4.4 Voronoi diagrams and Delaunay triangulations

**Voronoi diagram**: partition of space into cells, each
containing points closest to a site. Properties: cells are
convex polygons; edges are perpendicular bisectors.

**Delaunay triangulation**: dual of Voronoi diagram —
triangulation maximizing minimum angle (avoids skinny
triangles). Properties: circumcircle of each triangle
contains no other points.

**Applications**: galaxy environment (local density from
Voronoi volume), cosmic web (Delaunay for structure
identification), interpolation on irregular grids.

### 4.5 Convex hulls

Smallest convex polytope containing all points. Algorithms:
Graham scan $O(n\\log n)$, Quickhull $O(nh)$ average.

**Applications**: bounding volumes for collision detection,
alpha shapes for structure identification, minimum bounding
boxes for catalogs.

### 4.6 HEALPix

Hierarchical Equal Area isoLatitude Pixelization — divides
the sphere into equal-area pixels in rings of constant
declination. Properties: equal area (important for
statistics), hierarchical (supports multiresolution), fast
neighbor finding.

**Applications**: CMB analysis, all-sky surveys, galaxy
clustering, any spherical data.

**Resolution**: $N_{\\rm side}$ parameter gives $12N_{\\rm side}^2$
pixels. For $N_{\\rm side} = 2048$, ~50 million pixels —
used by Planck.

### 4.7 Spatial point processes

**Poisson point process**: points distributed randomly with
constant intensity $\\lambda$ — null hypothesis for
clustering.

**Cox process**: doubly stochastic Poisson — intensity
itself random (e.g., galaxies trace dark matter density).

**Cluster process**: points clustered around parent points
(e.g., galaxies in clusters).

**Marked point process**: points with attributes (e.g.,
galaxies with luminosity, color, redshift).

### 4.8 Spatial statistics

- **Ripley's K function**: $K(r)$ = expected number of
  points within distance $r$ of typical point — measures
  clustering.
- **Pair correlation function**: $\\xi(r) = n(r)/(n_0^2) - 1$
  where $n(r)$ is pair density, $n_0$ mean density —
  standard clustering statistic.
- **Nearest neighbor distribution**: $G(r)$ = distribution
  of distance to nearest neighbor.
- **Empty space function**: $F(r)$ = distribution of distance
  from random point to nearest data point.
- **J-function**: $J(r) = (1-G(r))/(1-F(r))$ — combines $G$
  and $F$ for clustering detection.

## 5. Mathematical Mechanisms

### 5.1 Hierarchical decomposition

Spatial data structures exploit hierarchical structure —
partition space into regions, recurse within regions.
Enables efficient search in high-dimensional or large
spaces.

### 5.2 Equal-area pixelation

HEALPix divides sphere into equal-area pixels — essential
for unbiased statistics on sphere. Hierarchical structure
enables multiresolution analysis.

### 5.3 Duality

Voronoi and Delaunay are dual — properties of one inform
the other. Delaunay maximizes minimum angle; Voronoi gives
local density estimate.

### 5.4 Local density estimation

For point patterns, local density can be estimated by:
- Counting neighbors within radius.
- Voronoi cell volume (inverse density).
- Kernel density estimation (KDE).
- k-nearest neighbor distance.

### 5.5 Clustering algorithms

- **Friend-of-friends (FoF)**: link points within linking
  length — standard for dark matter halos, galaxy clusters.
- **DBSCAN**: density-based clustering — finds clusters of
  arbitrary shape.
- **K-means**: partition into $k$ clusters minimizing
  within-cluster variance.
- **Hierarchical clustering**: dendrogram of nested clusters.
- **Spectral clustering**: uses eigenvectors of similarity
  matrix.

## 6. Governing Equations and Worked Examples

### 6.1 Pair correlation function

$$\\xi(r) = \\frac{n(r)}{n_0^2} - 1,$$

where $n(r)$ is the pair density at separation $r$, $n_0$
is mean number density. For Poisson process, $\\xi(r) = 0$.
For clustered distribution, $\\xi(r) > 0$ at small $r$.

**Worked example**: For galaxies with $n_0 = 0.01$ Mpc$^{-3}$,
at $r = 1$ Mpc, observed pair density $n(r) = 1.5\\times10^{-4}$
Mpc$^{-3}$. Then $\\xi(1) = (1.5\\times10^{-4})/(0.01)^2 - 1 =
1.5 - 1 = 0.5$ — galaxies are 50% more clustered than random
at 1 Mpc separation (typical for galaxy clustering; MULTI-
OBSERVATION SUPPORTED; e.g., SDSS, 2dFGRS measurements).

### 6.2 Ripley's K function

$$K(r) = \\frac{1}{\\lambda}\\mathbb{E}[\\text{number of points
within distance } r \\text{ of typical point}],$$

where $\\lambda$ is intensity. For Poisson process in 3D:
$K(r) = \\frac{4}{3}\\pi r^3$.

### 6.3 Two-point correlation in cosmology

For matter density field, correlation function:

$$\\xi(r) = \\langle\\delta(\\mathbf{x})\\delta(\\mathbf{x}+
\\mathbf{r})\\rangle,$$

where $\\delta = \\delta\\rho/\\bar{\\rho}$ is density contrast.
Power spectrum $P(k)$ is Fourier transform of $\\xi(r)$:

$$P(k) = \\int \\xi(r)e^{-i\\mathbf{k}\\cdot\\mathbf{r}}
d^3r.$$

**Worked example**: For $\\Lambda$CDM, $\\xi(r)$ has BAO
peak at $r \\approx 150$ Mpc — sound horizon at recombination.
Observed in galaxy surveys (SDSS, 2dFGRS, BOSS) — DIRECTLY
OBSERVED.

### 6.4 Friend-of-friends algorithm

For point set $\\{x_i\\}$ and linking length $b$:

1. For each point, find all neighbors within distance $b$.
2. Link points into groups (transitive closure).
3. Groups with $\\ge N_{\\min}$ members are clusters.

**Applications**: dark matter halo finding (e.g., ROCKSTAR,
AHF), galaxy cluster identification (e.g., friends-of-friends
in SDSS), star cluster membership.

### 6.5 Voronoi density estimation

For point $i$, Voronoi cell volume $V_i$ estimates local
density: $\\hat{n}_i = 1/V_i$ (in 3D) or $1/A_i$ (in 2D).
Sum of cell volumes = total volume; mean density =
$N/V_{\\rm total}$.

### 6.6 HEALPix neighbor finding

For HEALPix pixelization, each pixel has 8 neighbors
(4 edges, 4 corners). Ring structure enables fast neighbor
search. Used for CMB analysis, all-sky surveys.

### 6.7 k-nearest neighbor density

For point $i$, distance to $k$-th nearest neighbor $r_k$
estimates local density: $\\hat{n}_i \\approx k/(\\frac{4}{3}
\\pi r_k^3)$ in 3D.

**Worked example**: For galaxy with $k = 10$ nearest neighbors
at $r_{10} = 2$ Mpc: $\\hat{n} \\approx 10/(\\frac{4}{3}\\pi
\\times 8) \\approx 10/33.5 \\approx 0.3$ Mpc$^{-3}$ — local
density estimate.

### 6.8 Delaunay triangulation for structure

Delaunay triangulation of galaxy positions gives tetrahedra
connecting nearby galaxies. Properties of tetrahedra (volume,
shape) characterize large-scale structure — voids are large
empty tetrahedra, filaments are elongated structures, clusters
are dense regions (e.g., Bond et al. 2010, *MNRAS*).

## 7. Physical Mechanisms

- **Spatial clustering**: gravitational instability amplifies
  initial density fluctuations → cosmic web.
- **Hierarchical structure formation**: small structures form
  first, merge into larger ones.
- **Bias**: galaxies trace dark matter with bias factor $b$ —
  $\\xi_{gg}(r) = b^2\\xi_{mm}(r)$.
- **Redshift space distortions**: peculiar velocities distort
  observed clustering — need correction.
- **Selection effects**: survey geometry, magnitude limits,
  spectroscopic completeness.

## 8. Classification Systems

- **Point patterns**: Poisson, clustered, regular, Cox.
- **Spatial data structures**: k-d tree, ball tree, R-tree,
  quadtree, grid, HEALPix.
- **Clustering algorithms**: FoF, DBSCAN, k-means, hierarchical,
  spectral.
- **Spatial statistics**: K function, correlation function,
  nearest neighbor, KDE.
- **Tessellations**: Voronoi, Delaunay, alpha shapes.
- **Spatial interpolation**: IDW, kriging, RBF, KDE.

## 9. Observational Evidence

- **Galaxy clustering**: two-point correlation, power
  spectrum measured — DIRECTLY OBSERVED.
- **BAO peak**: correlation function peak at ~150 Mpc —
  DIRECTLY OBSERVED.
- **Void statistics**: underdense regions identified —
  DIRECTLY OBSERVED.
- **Cosmic web**: filaments, walls, voids mapped — MULTI-
  OBSERVATION SUPPORTED.
- **Galaxy environment**: local density effects on galaxy
  properties — MULTI-OBSERVATION SUPPORTED.
- **Star clusters**: membership via spatial clustering —
  DIRECTLY OBSERVED.
- **Catalog cross-matching**: positional matching between
  surveys — DIRECTLY OBSERVED.

## 10. Instrumentation and Measurement

- **Sky surveys**: SDSS, 2MASS, Gaia, DES, LSST — produce
  catalogs of positions.
- **Spectroscopic surveys**: measure redshifts → 3D positions.
- **Photometric surveys**: measure colors → photometric
  redshifts.
- **Time-domain surveys**: detect transients → spatial
  distribution.
- **CMB experiments**: measure sky maps → HEALPix analysis.
- **Radio interferometry**: measure visibilities → image
  reconstruction.

## 11. Theoretical Models

- **Poisson point process**: random distribution — null
  hypothesis.
- **Cox process**: galaxies trace dark matter.
- **Neyman–Scott process**: cluster process for halos.
- **Halo model**: galaxies occupy dark matter halos —
  predicts clustering statistics.
- **Perturbation theory**: linear bias, nonlinear bias.
- **Cosmological simulations**: N-body + hydro for realistic
  clustering.

## 12. Important Discoveries

- Galaxy clustering (1930s–1960s): Shapley–Ames, Zwicky —
  DIRECTLY OBSERVED.
- Two-point correlation function (Peebles 1970s): standard
  statistic — DIRECTLY OBSERVED.
- Power spectrum (1970s–1980s): Fourier-space statistic —
  DIRECTLY OBSERVED.
- BAO detection (2005): correlation function peak —
  DIRECTLY OBSERVED.
- Cosmic web (1980s–2000s): filaments, walls, voids —
  MULTI-OBSERVATION SUPPORTED.
- Void statistics (2000s+): underdense regions — DIRECTLY
  OBSERVED.
- Galaxy environment effects (2000s+): morphology–density
  relation — MULTI-OBSERVATION SUPPORTED.
- DESI early results (2024): precision BAO — DIRECTLY OBSERVED.

## 13. Major Scientific Contributors

Voronoi, Delaunay, Bentley, Preparata, Shamos, Górski
(HEALPix), Peebles (correlation function), Davis & Peebles
(1977 power spectrum), Jing (halo model), Springel
(Simulations), and the large-scale structure community.

## 14. Important Objects and Systems

Galaxies (positions, clustering), galaxy clusters, dark
matter halos, cosmic web (filaments, walls, voids), star
clusters, globular clusters, open clusters, stellar
associations, planetary systems (orbital configurations),
solar system (small body distribution).

## 15. Representative Case Studies

**Case 15.1 — Galaxy clustering and BAO.** The two-point
correlation function $\\xi(r)$ of galaxies shows a peak at
$r \\approx 150$ Mpc — baryon acoustic oscillations imprinted
on galaxy distribution. This "standard ruler" measures cosmic
distance scale and constrains $H_0$, $\\Omega_m$. Detected in
2dFGRS (2005), SDSS (2005), BOSS (2011), eBOSS (2020), DESI
(2024) — DIRECTLY OBSERVED.

**Case 15.2 — Cosmic web identification.** The large-scale
structure of the universe forms a cosmic web: dense clusters
(nodes), elongated filaments, sheet-like walls, and large
underdense voids. Algorithms: Hessian-based (NEXUS, DisPerSE,
VIDE, spine). Applied to SDSS, 2MASS, IllustrisTNG
simulations — MULTI-OBSERVATION SUPPORTED.

**Case 15.3 — Galaxy environment and morphology.** Galaxies
in dense environments (clusters, groups) are more likely to
be elliptical, red, and quenched than galaxies in voids.
Local density estimated via nearest neighbors, Voronoi volume,
or FoF groups — the morphology–density relation (Dressler
1980, *ApJ*; MULTI-OBSERVATION SUPPORTED).

**Case 15.4 — Catalog cross-matching.** Matching sources
across catalogs (Gaia, 2MASS, SDSS, WISE) requires spatial
indexing — k-d trees or HEALPix for efficient nearest-
neighbor search. Gaia DR3 cross-matches with 2MASS, SDSS,
WISE, etc. — DIRECTLY OBSERVED operational practice.

## 16. Current Research

- DESI: precision BAO and RSD measurements.
- LSST: real-time transient detection and clustering.
- SKA: 21-cm intensity mapping for large-scale structure.
- Euclid: weak lensing + galaxy clustering.
- Machine learning for cosmic web classification.
- Topological data analysis (persistent homology) for
  cosmic web.
- Simulation-based inference for spatial statistics.
- Graph neural networks for galaxy clustering.

## 17. Competing Theories and Frameworks

- Poisson vs. clustered vs. regular point processes.
- Parametric vs. non-parametric spatial statistics.
- FoF vs. DBSCAN vs. other clustering algorithms.
- Delaunay vs. other tessellations for structure.
- Frequentist vs. Bayesian spatial statistics.
- Linear vs. nonlinear bias models.

## 18. Uncertainties and Observational Limitations

- Survey geometry: incomplete sky coverage, masks.
- Selection effects: magnitude limits, spectroscopic
  completeness.
- Redshift uncertainties: photometric vs. spectroscopic.
- Redshift space distortions: peculiar velocities.
- Cosmic variance: finite volume sampling.
- Fiber collisions: spectroscopic incompleteness in dense
  regions.
- Systematic errors: photometric calibration, astrometry.

## 19. Unsolved Problems

- Nonlinear bias: how galaxies trace dark matter at small
  scales.
- Redshift space distortions: modeling peculiar velocities.
- Cosmic web classification: unambiguous definition.
- Topology of the universe: non-trivial topology constraints.
- Environmental effects: disentangling nature vs. nurture.
- Void statistics: definition and physical significance.
- Machine learning interpretability for spatial patterns.

## 20. Interdisciplinary Relationships

Computational geometry connects to: computer science
(algorithms, data structures), mathematics (geometry, topology),
statistics (spatial statistics, point processes), and all fields
dealing with spatial data. In astronomy: catalog analysis,
clustering, structure formation, and survey science.
Related to: probability/statistics (AA-04-042), numerical
analysis (AA-04-043), machine learning (AA-04-045), and all
observational departments.

## 21. Future Research Directions

- LSST: real-time spatial analysis of billions of objects.
- SKA: 21-cm intensity mapping for cosmic web.
- Euclid: weak lensing + clustering synergy.
- Machine learning for cosmic web classification.
- Topological data analysis for large-scale structure.
- Quantum algorithms for spatial problems.
- Better treatment of systematic uncertainties.

## 22. Comprehensive Synthesis

Computational geometry and spatial analysis provide the tools
for understanding the spatial distribution of astronomical
objects — from stars on the celestial sphere to galaxies in
the cosmic web. Spatial data structures enable efficient
search and analysis; spatial statistics quantify clustering;
and geometric algorithms identify structure. In astronomy,
these tools are essential for catalog analysis, clustering
studies, large-scale structure, and the cosmic web — the
largest-scale organization of matter in the universe.

## 27. Depth-Expansion Addendum: Algorithms in Detail and Worked Examples

### 27.1 Convex hulls and the gift-wrapping intuition

The convex hull of a point set is the smallest convex polygon
containing all points — the boundary beyond which no point lies.
Two classical algorithms illustrate the field's flavor. Jarvis's
march (gift wrapping) starts from the leftmost point and
repeatedly selects the point that makes the largest clockwise
angle with the current edge, wrapping the hull in $O(nh)$ time
where $h$ is the number of hull vertices. For astronomical point
sets on the celestial sphere the hull corresponds to the
smallest convex region containing a set of sources — used in
defining survey footprints and in alpha-shape generalizations for
irregular cluster boundaries. Quickhull instead builds the hull
by recursively adding the farthest point from a facet plane,
achieving expected $O(n\log n)$ for uniform data — the algorithm
behind most production convex-hull codes. On the sphere the
appropriate generalization is the convex hull on $S^2$ (or in
$\mathbb{R}^3$ of the unit vectors), since great-circle geometry
replaces planar geometry for all-sky surveys.

### 27.2 Delaunay triangulation and empty circumcircles

The Delaunay triangulation of a planar point set maximizes the
minimum angle of all triangles — it avoids slivers. Equivalently,
no point lies inside the circumcircle of any triangle. Bowyer–Watson
insertion starts with a supertriangle, removes triangles whose
circumcircle contains the new point, and re-triangulates the
cavity; the lifting interpretation (points lifted to a paraboloid
in 3D, lower convex hull projected down) connects Delaunay to
convex hulls. In astronomy, Delaunay/Voronoi decompositions
underlie: mesh-free interpolation of irregularly sampled fields
(e.g. reconstructing sky brightness from sparse pointings);
tomographic reconstruction heuristics; and the "delaunay
neighbor" searches used in friends-of-friends variants for
identifying cluster substructure. Voronoi cells — duals of
Delaunay triangles — partition space so each cell contains all
points closer to its generator than to any other; they appear in
cosmic-web analyses as the geometric basis of tessellation
estimators of density.

### 27.3 k-d trees and range searching

A k-d tree partitions $k$-dimensional space by recursive
axis-aligned splits, storing points in a binary tree. Nearest-
neighbor queries descend the tree, pruning branches whose
bounding boxes cannot contain a closer point — expected
$O(\log n)$ per query for uniform data, degrading toward $O(n)$
for clustered distributions unless the tree is balanced
(median splits) or approximate methods (KD-forest, LSH, VP-trees)
are used. Astronomical catalogs are pathological for k-d trees:
galaxies cluster hierarchically, so depth can grow badly. In
practice, ball trees (partition by hyperspheres) and vantage-
point trees handle clustered data better, and for exact 3D
positions Gaia-scale queries often use space-filling curves
(Hilbert/Morton order) to get cache-friendly locality. The
cross-match problem — associating sources across catalogs — is
the canonical k-d tree application: query each source of catalog
A within a small radius of catalog B, total cost
$O(n_A \log n_B + n_{\rm matches})$.

### 27.4 Worked example: nearest-neighbor density estimation

For a galaxy catalog of $N$ points in a volume $V$, the kNN
density estimator assigns to each point $i$ the density

$$\hat n_i = \frac{k}{V\cdot V_{\rm nn}}$$

where $V_{\rm nn}$ is the volume of the sphere containing its
$k$ nearest neighbors. The bias–variance tradeoff is explicit:
small $k$ gives noisy but unbiased local estimates; large $k$
smooths over real structure. For a cluster with $k = 10$ neighbors
within a sphere of radius $r_{10} = 0.5\ {\rm Mpc}$:

$$\hat n = \frac{10}{(4\pi/3)(0.5)^3} = \frac{10}{0.524}
\approx 19\ {\rm galaxies\,Mpc^{-3}},$$

to be compared with the cosmic mean $\bar n \approx
0.02\ h^3\ {\rm Mpc^{-3}} \sim 0.01$ — a density contrast of
~2000, typical of rich cluster cores. The kNN estimator's chief
weakness is edge bias: near survey boundaries the neighbor sphere
extends beyond the observed volume, overestimating densities
unless boundary corrections (e.g. dividing by the observed
fraction of the sphere) are applied — a standard step in
photometric-redshift and large-scale-structure analyses.

### 27.5 Spherical geometry on the sky

All-sky data live on $S^2$, not the plane. Distances between
directions are great-circle distances
$\cos\theta = \sin\delta_1\sin\delta_2 + \cos\delta_1\cos\delta_2
\cos(\alpha_1-\alpha_2)$, and areas are measured in steradians
($1\ {\rm sr} = 3282.8\ {\rm deg^2}$; the full sky is $4\pi\ {
\rm sr} = 41253\ {\rm deg^2}$). Small-patch approximations use
the tangent plane: $x = (\alpha-\alpha_0)\cos\delta_0$,
$y = \delta-\delta_0$ in radians, valid to sub-percent accuracy
for patches under ~10 degrees but breaking down near the poles
where $\cos\delta \to 0$. HEALPix resolves the sphere by equal-
area pixels: with $N_{\rm side} = 64$, $N_{\rm pix} =
12N_{\rm side}^2 = 49152$ pixels each of area
$4\pi/N_{\rm pix} \approx 2.7\times10^{-4}\ {\rm sr}
\approx 0.84\ {\rm deg^2}$ — the resolution class used by WMAP
and Planck CMB maps. Equal area is essential for power-spectrum
estimation: pixel windows are identical, so mode coupling is
uniform.

### 27.6 Spatial point processes: the Poisson benchmark

The null model for galaxy positions is a homogeneous Poisson
process: points independently and uniformly distributed. Its K
function is exactly $K(r) = (4\pi/3)r^3$ — the mean number of
neighbors within $r$ equals the mean density times the sphere
volume. Any deviation signals clustering. The two-point
correlation function $\xi(r)$ measures the excess probability of
finding a pair separated by $r$ over random: $dP = \bar n^2[1+
\xi(r)]dV_1dV_2$. On large scales galaxies trace the dark-matter
field with a roughly scale-independent bias $b$, so
$\xi_{gg}(r) = b^2\xi_{mm}(r)$ — the foundation of galaxy bias
inference. Estimating $\xi(r)$ requires edge corrections because
pairs near survey boundaries are undercounted: the standard
estimators (Landy–Szalay, $\xi = (DD - 2DR + RR)/(RR)$ with
normalized pair counts) use random catalogs to cancel geometry.
The same machinery applies to star clusters (substructure,
mass segregation), globular cluster tidal tails, and the
spatial distribution of supernova remnants in a galaxy.

### 27.7 Convex hulls of dark-matter halos and phase-space structure

In six-dimensional phase space $(\mathbf x,\mathbf v)$, bound
structures occupy complicated non-convex regions — tidal tails,
streams, and shell structures are filamentary. Computational
geometry tools adapted to this setting include: alpha shapes
(unions of balls of radius $\alpha$ around points) for
reconstructing the shapes of tidal debris and stellar streams;
persistent homology for identifying topologically significant
substructure (voids, filaments, clusters) robust to noise; and
orbit-superposition methods that treat the phase-space density as
a mixture of orbital tori. The tidal tails of globular clusters
— narrow stellar streams extending tens of degrees — are
essentially one-dimensional phase-space filaments, and their
reconstruction from sparse photometry is a spatial interpolation
problem combining distance, proper motion, and color information.

### 27.8 Minimum spanning trees and filament finding

The minimum spanning tree (MST) of a point set connects all
points with the minimum total edge length without cycles;
Boruvka's, Prim's, and Kruskal's algorithms solve it in
$O(n\log n)$ or better. In astronomy the MST is used to define
filaments in the cosmic web (edges below a length threshold), to
quantify substructure in galaxy clusters (MST edge-length
distributions distinguish relaxed from merging systems), and in
star-cluster membership analysis where MST linkage approximates
friends-of-friends. A cluster in the process of merging shows a
bimodal MST edge-length distribution — short edges within each
subclump, long edges bridging them — a diagnostic applied to
comparing X-ray, galaxy, and weak-lensing maps of merging
clusters like the Bullet Cluster.

### 27.9 Worked example: friends-of-friends linking lengths

The friends-of-friends (FoF) algorithm links points separated by
less than a linking length $b$ into groups. For a galaxy catalog
with mean interparticle separation $\bar r = (V/N)^{1/3}$, the
standard choice is $b = 0.2\bar r$ for dark-matter halos in
cosmological simulations — calibrated so that FoF groups
approximately reproduce the halo mass function. The linking
length is a free parameter controlling fragmentation vs.
merging: too small splits real structures, too large bridges
distinct halos. Anisotropic variants use different link lengths
along vs. across filaments, or use the local density to set
$b_i \propto n_i^{-1/3}$. For star clusters in proper-motion
surveys, FoF is applied in 4D phase space $(\mathbf x,\mathbf v)$
with separate linking lengths for position and velocity — the
position link captures spatial clustering while the velocity
link rejects foreground contaminants with similar positions but
different kinematics. This is exactly how Gaia-based cluster
membership studies separate true members from field stars.

### 27.10 Geometric hashing and pattern matching in image analysis

Astronomical image analysis is computational geometry in pixel
space. Geometric hashing represents a set of detected sources by
invariant features (e.g. pairwise distance ratios or angles)
that are preserved under translation, rotation, and scaling —
used to match a detected pattern (a constellation, a detector
artifact, a diffraction pattern) against a catalog template.
RANSAC (random sample consensus) is the workhorse robust
fitting method: repeatedly sample minimal subsets (e.g. 2 points
for a line), count inliers within a tolerance, and keep the
model with most inliers. Astrometric solutions — mapping pixel
coordinates to sky coordinates — are RANSAC applications: match
~10 bright stars, solve for the WCS transformation, reject
outliers, iterate. The same framework underlies cosmic-ray
rejection (outlier detection in time series), bad-pixel masking,
and automated transient classification where the "pattern" is a
light-curve morphology rather than a spatial configuration.

### 27.11 Spherical Delaunay and spherical Voronoi tessellations

On the celestial sphere the analogues of planar Delaunay and
Voronoi constructions use great-circle distances. The spherical
Delaunay triangulation of star positions maximizes the minimum
great-circle edge length and underlies the construction of
optimal sky tessellations for survey planning: each field
centered on a Voronoi cell ensures uniform coverage without
overlaps or gaps. The Sloan Digital Sky Survey's tiling
algorithm is precisely this problem — covering the survey footprint
with circular fields of the spectrograph's field of view such
that every target is observed at least once, minimizing
overlap. Solutions use greedy set-cover heuristics or
integer programming; the resulting tile pattern determines the
survey's selection function, which must be modeled in every
downstream clustering and luminosity-function analysis.

### 27.12 Persistent homology for cosmic structure

Persistent homology tracks how topological features (connected
components, loops, voids) appear and disappear as a scale
parameter varies. For a galaxy distribution smoothed at scale
$\epsilon$, the persistence diagram records the birth and death
scales of $H_0$ (clusters), $H_1$ (filaments/loops), and $H_2$
(voids) features. Features persisting across a wide range of
scales are statistically significant; short-lived features are
noise. Applied to the cosmic web, persistence analysis has
identified the characteristic scales of filaments and voids and
provided a parameter-free way to compare simulations with
observations. The computational cost is dominated by computing
the Delaunay triangulation of the point set — which is why the
geometric algorithms of this treatise are the computational
foundation of topological data analysis in cosmology.
## 23. Bibliography

Books:

- F. P. Preparata & M. I. Shamos, *Computational Geometry: An
  Introduction* (1985) — classic.
- M. de Berg et al., *Computational Geometry: Algorithms and
  Applications* (2008, 3rd ed.).
- J. O'Rourke, *Computational Geometry in C* (1998).
- A. J. Baddeley, *Spatial Point Processes* (2007) — spatial
  statistics.
- J. Illian et al., *Statistical Analysis and Modelling of
  Spatial Point Patterns* (2008).
- J. Binney & S. Tremaine, *Galactic Dynamics* (2008).
- P. Peebles, *The Large-Scale Structure of the Universe*
  (1980) — clustering statistics.

Original papers:

- G. Voronoi, "Nouvelles applications des paramètres
  continus à la théorie des formes quadratiques" (1908),
  *J. Reine Angew. Math.* 134, 198.
- B. Delaunay, "Sur la sphère vide" (1934), *Izv. Akad.
  Nauk SSSR* 7, 793.
- J. L. Bentley, "Multidimensional binary search trees used
  for associative searching" (1975), *Commun. ACM* 18, 509.
- K. Górski et al., "HEALPix: A Framework for High-Resolution
  Discretization and Fast Analysis of Data Distributed on
  the Sphere" (2005), *ApJ* 622, 759.
- P. J. E. Peebles, "The large-scale structure of the
  universe" (1980), *Princeton University Press* — book.
- M. Davis & P. J. E. Peebles, "A survey of galaxy redshifts.
  V. The two-point position and velocity correlations" (1977),
  *ApJS* 34, 425.
- A. J. S. Hamilton, "Toward better ways to measure the galaxy
  power spectrum" (1993), *ApJ* 417, 19.
- DESI Collaboration, "DESI 2024 VI: cosmological constraints
  from the measurements of baryon acoustic oscillations" (2024),
  *arXiv:2404.03002*.

Data references:

- SDSS DR17, 2MASS, Gaia DR3, DES DR2, DESI early data.

## 24. Glossary

- **Ball tree**: metric tree using hyperspheres.
- **Delaunay triangulation**: dual of Voronoi diagram.
- **Friend-of-friends**: clustering algorithm linking nearby
  points.
- **HEALPix**: hierarchical equal-area pixelation of sphere.
- **k-d tree**: binary tree for multidimensional search.
- **Pair correlation function**: $\\xi(r) = n(r)/n_0^2 - 1$.
- **Ripley's K**: clustering statistic.
- **Voronoi diagram**: partition by nearest sites.

## 25. Equation and Symbol Index

- $\\xi(r) = n(r)/n_0^2 - 1$ — pair correlation.
- $K(r) = \\frac{4}{3}\\pi r^3$ — Poisson K function.
- $\\xi(r) = \\langle\\delta(\\mathbf{x})\\delta(\\mathbf{x}+
  \\mathbf{r})\\rangle$ — correlation function.
- $P(k) = \\int \\xi(r)e^{-i\\mathbf{k}\\cdot\\mathbf{r}}d^3r$
  — power spectrum.
- $\\hat{n} \\approx k/(\\frac{4}{3}\\pi r_k^3)$ — kNN density.
- $N_{\\rm pix} = 12N_{\\rm side}^2$ — HEALPix resolution.

## 26. Suggested Further Study

- Preparata & Shamos, de Berg et al. (computational geometry),
  Baddeley (spatial statistics), Peebles (large-scale structure),
  Binney & Tremaine (galactic dynamics). Cross-references:
  AA-04-042 (statistics), AA-04-043 (numerics), AA-04-045
  (optimization), AA-19-* (large-scale structure), AA-18-*
  (galaxies), AA-30-* (computational).

