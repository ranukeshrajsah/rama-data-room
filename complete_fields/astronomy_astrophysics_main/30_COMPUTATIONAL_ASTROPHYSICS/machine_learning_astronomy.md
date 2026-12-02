---
domain_id: AA-30-516
title: Machine Learning in Astronomy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-comp30
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/30_COMPUTATIONAL_ASTROPHYSICS/machine_learning_astronomy.md
document_type: document
last_reviewed: 2026-11-24
---

# Machine Learning in Astronomy

## Abstract

Machine learning (ML) has become a transformative tool in astronomy,
enabling automated classification, regression, anomaly detection, and
emulation of physical models at scales that manual analysis cannot
reach. Applications range from star–galaxy separation in imaging
surveys to photometric redshift estimation, transient classification,
and emulation of expensive simulations. This treatise covers the
foundations of supervised, unsupervised, and semi-supervised learning;
the classical algorithms most used in astronomy (random forests,
gradient boosting, support vector machines, k-nearest neighbors,
gaussian processes); the challenges specific to astronomical data
(selection effects, class imbalance, redshift evolution, instrumental
systematics); real applications (Galaxy Zoo, photometric redshifts,
variable-star classification, strong-lensing detection, cosmological
emulators); and the interpretability and uncertainty-quantification
problems that determine whether ML results can be trusted.

**Keywords:** machine learning, supervised learning, random forest,
gradient boosting, photometric redshift, classification, regression,
Galaxy Zoo, anomaly detection, feature engineering, domain adaptation

## 1. Definition and Scope

Machine learning in astronomy applies algorithms that learn patterns
from data without explicit programming of the physical model. The
scope includes:

- **Supervised learning**: train on labeled data to predict labels
  (classification) or continuous values (regression). E.g., star vs.
  galaxy classification, photometric redshift estimation.
- **Unsupervised learning**: find structure in unlabeled data —
  clustering (e.g., spectral types), dimensionality reduction, anomaly
  detection.
- **Semi-supervised learning**: leverage small labeled sets with
  large unlabeled data.
- **Reinforcement learning**: sequential decision-making; limited use
  in astronomy so far.
- **Physics-informed ML**: embed physical constraints into models
  (physics-informed neural networks, neural operators).

## 2. Why Astronomy Is Hard for ML

Astronomical datasets have unique challenges:

1. **Selection effects**: surveys are flux-limited, area-limited, or
   color-selected; the observed sample is not representative of the
   underlying population.
2. **Class imbalance**: rare classes (e.g., strong lenses, exotic
   transients) are vastly outnumbered by common ones.
3. **Redshift evolution**: object properties change with cosmic time;
   a classifier trained at z~0 fails at z~2.
4. **Instrumental systematics**: seeing, PSF, detector artifacts,
   and calibration errors contaminate features.
5. **Incompleteness**: missing data (e.g., no spectrum for faint
   objects) and censored measurements.
6. **Physical interpretability**: ML models are often black boxes;
   connecting predictions to physics requires care.
7. **Domain shift**: training on one survey (e.g., SDSS) and applying
   to another (e.g., LSST) requires domain adaptation.

## 3. Supervised Learning Algorithms

### 3.1 k-Nearest Neighbors (kNN)

Simple non-parametric method: classify a point by the majority class
of its k nearest neighbors in feature space. Works well for low-
dimensional problems with clear clusters; suffers in high dimensions
and with irregular class boundaries. Used for star–galaxy separation
and spectral classification.

### 3.2 Decision Trees and Random Forests

**Decision trees** recursively split features to maximize class
purity. **Random forests** (Breiman 2001) average many decorrelated
trees trained on bootstrap samples with random feature subsets.
Advantages: handles mixed data types, missing values, nonlinear
relationships, provides feature importance; robust to overfitting.
Disadvantages: piecewise-constant predictions, limited extrapolation.

**Astronomy applications:** star–galaxy separation (e.g., in SDSS,
DES, HSC), photometric redshift estimation (e.g., TPZ — Trees for
Photo-Z, Carrasco Kind & Brunner 2013), variable-star classification,
galaxy morphology classification.

### 3.3 Gradient Boosting

**XGBoost, LightGBM, CatBoost** sequentially add trees that correct
the errors of previous trees. State-of-the-art for tabular data;
often outperforms random forests. Used in photometric redshifts,
transient classification, and survey pipelines.

### 3.4 Support Vector Machines (SVM)

Find the maximum-margin hyperplane separating classes; kernel
trick handles nonlinear boundaries. Used for star–galaxy separation
and AGN/starburst classification. SVMs scale poorly to millions of
objects but work well for smaller samples.

### 3.5 Neural Networks (classical)

Multilayer perceptrons learn nonlinear mappings; with enough data
and proper regularization, they approach or exceed tree-based
methods. Now largely superseded by deep learning for images but
still used for tabular features.

### 3.6 Gaussian Processes (GP)

Non-parametric Bayesian regression providing predictive distributions
with uncertainty. Used for: light-curve fitting, stellar activity
modeling, and interpolation in parameter spaces. Computationally
O(N³) — limited to ~10⁴–10⁵ training points.

## 4. Feature Engineering for Astronomy

ML performance depends on features. Common astronomical features:

- **Photometry**: magnitudes, colors, color–color diagrams.
- **Morphology**: concentration, asymmetry, Gini coefficient,
  M20, Sérsic index, half-light radius.
- **Time series**: period, amplitude, skewness, Fourier coefficients,
  structure function.
- **Spectra**: line equivalent widths, line ratios, continuum slope,
  principal components (e.g., SDSS eigenspectra).
- **Environment**: local density, nearest-neighbor distance.

Feature selection and dimensionality reduction (PCA, t-SNE, UMAP)
are standard preprocessing steps.

## 5. Major Astronomical Applications

### 5.1 Galaxy Zoo and citizen science

Galaxy Zoo (Lintott et al. 2008) used human classifiers to label
millions of galaxies; the resulting labels trained ML classifiers
(e.g., Galaxy Zoo DECaLS, Walmsley et al. 2022) that now classify
galaxies automatically. This "human-in-the-loop" paradigm — humans
label a subset, ML generalizes — is widely used.

### 5.2 Photometric redshifts

Estimating redshift from broadband photometry without spectra.
Methods: template fitting (e.g., EAZY, LePhare, BPZ), ML regression
(random forests, neural networks, GP). ML methods outperform
template fitting when training data are representative; catastrophic
outliers remain a problem. Codes: TPZ, SkyNet, ANNz, Delight.

### 5.3 Star–galaxy separation

Classical problem: distinguishing point sources (stars) from extended
sources (galaxies). Modern methods use morphology + color + ML;
critical for all imaging surveys (LSST, Euclid, Roman).

### 5.4 Transient classification

Classifying supernovae, tidal disruption events, kilonovae, and other
time-domain transients from light curves and spectra. ML methods:
random forests, gradient boosting, recurrent neural networks,
transformers. Applications: ZTF, LSST alert brokers (e.g., ALeRCE,
ANTARES, FINK).

### 5.5 Strong lensing detection

Finding gravitational lenses in imaging surveys. Methods: CNNs
trained on simulations (e.g., Collett 2015; Metcalf et al. 2019),
unsupervised anomaly detection, citizen science (Space Warps).

### 5.6 Cosmological emulators

ML emulators trained on N-body simulations predict matter power
spectrum, halo mass function, and galaxy properties as functions of
cosmological parameters. Applications: CAMELS, Aemulus, Dark
Emulator. Enable likelihood-free cosmological inference.

### 5.7 Variable star classification

Classifying variable stars (Cepheids, RR Lyrae, eclipsing binaries,
δ Scuti) from light curves. Methods: feature-based ML (random
forests on period-amplitude features), recurrent neural networks,
1D CNNs. Applications: Gaia DR3 variability classification,
LSST alerts.

### 5.8 Spectral classification

Classifying stellar spectra (OBAFGKM types, carbon stars, etc.) and
galaxy spectra (star-forming vs. quiescent, AGN). Methods: PCA +
nearest neighbors, random forests, neural networks. Applications:
LAMOST, SDSS, DESI.

## 6. Unsupervised and Semi-Supervised Learning

- **Clustering**: k-means, DBSCAN, hierarchical clustering on
  photometric or spectroscopic features.
- **Dimensionality reduction**: PCA, t-SNE, UMAP for visualization
  and feature extraction.
- **Anomaly detection**: isolation forests, autoencoders, one-class
  SVMs for finding rare objects.
- **Self-supervised learning**: contrastive learning on unlabeled
  astronomical images.

## 7. Domain Adaptation and Transfer Learning

Applying models trained on one survey to another requires handling
domain shift:

- **Domain adaptation**: align feature distributions between source
  and target domains.
- **Transfer learning**: fine-tune pretrained models on small
  target-domain labeled sets.
- **Simulation-based training**: train on simulated data, apply to
  real observations (requires simulation fidelity).

## 8. Interpretability and Uncertainty

- **Feature importance**: random forests and gradient boosting
  provide permutation importance; SHAP values for individual
  predictions.
- **Uncertainty quantification**: conformal prediction, Bayesian
  neural networks, deep ensembles, MC dropout.
- **Physics-informed models**: incorporate physical constraints to
  improve interpretability.

## 9. Major Scientific Contributors

- **J. Brinchmann, E. Bertin** — photometric redshift methods.
- **M. Carrasco Kind, D. Brunner** — TPZ, ML photo-z.
- **C. Lintott, K. Schawinski, S. Bamford** — Galaxy Zoo,
  citizen science.
- **B. H. Margala, G. Fabbiano** — ML in X-ray astronomy.
- **J. D. Scargle** — ML for time-series astronomy.
- **V. D. Ivanov** — ML for cosmology.
- **D. W. Hogg, J. Bovy** — ML + statistics for astronomy.

## 10. Representative Case Studies

- **Galaxy Zoo 2** [MULTI-OBSERVATION SUPPORTED]: citizen-science
  labels trained ML classifiers achieving >90% agreement with human
  classifications.
- **Photometric redshifts for DES** [MULTI-OBSERVATION SUPPORTED]:
  ML methods achieve σ_z/(1+z) ~ 0.03–0.05 with ~1–5% catastrophic
  outliers.
- **ZTF transient classification** [PRELIMINARY]: ML classifiers
  achieve ~80–90% accuracy for common classes.
- **Strong lensing in DES** [PRELIMINARY]: CNN detection yields
  candidate samples with ~10–50% purity.
- **Gaia variability** [MULTI-OBSERVATION SUPPORTED]: ML
  classification of ~1 billion variable sources.

## 11. Current Research Frontiers
n
- **Foundation models for astronomy**: large pretrained models
  (e.g., AstroCLIP, AstroLLaVA) adapting to downstream tasks.
- **Self-supervised learning**: learning representations from
  unlabeled survey data.
- **Physics-informed ML**: neural operators, PINNs for simulation
  emulation.
- **Real-time classification**: ML inference within minutes for
  transient alerts.
- **Uncertainty-aware ML**: conformal prediction, Bayesian deep
  learning for reliable posteriors.

## 12. Uncertainties and Limitations

- ML models can be wrong in ways that are hard to detect; validation
  on independent data is essential.
- Selection effects can bias training data; results may not
  generalize to different surveys or redshifts.
- Class imbalance leads to poor performance on rare classes.
- Black-box models may learn instrumental artifacts rather than
  physical features.
- Extrapolation beyond the training domain is unreliable.

## 13. Unsolved Problems

- Reliable uncertainty quantification for ML classifications.
- Domain adaptation across surveys with different systematics.
- Interpretability of deep-learning predictions.
- Rare-event detection with minimal false positives.
- ML for multi-messenger astronomy (GW + EM + neutrino).

## Appendix A — Feature Engineering for Astronomical Data

### A.1 Why Features Matter

Machine learning models operate on numerical feature vectors; the
quality of features determines model performance more than the
choice of algorithm in many astronomical applications. Good features
encode physical knowledge:

- **Colors/magnitudes**: $m_i - m_j$ are distance-independent
  (reddening aside) and encode spectral energy distribution.
- **Morphological parameters**: concentration, asymmetry,
  Gini coefficient, $M_{20}$, CAS system (Conselice 2003).
- **Variability features**: period, amplitude, skewness, structure
  function of light curves.
- **Environmental features**: local density, distance to nearest
  neighbor, cluster membership.

### A.2 Feature Selection and Dimensionality Reduction

With high-dimensional data (hundreds of features), feature selection
prevents overfitting:

- **Univariate selection**: correlation with target, mutual
  information.
- **Model-based selection**: feature importance from random
  forests, gradient boosting.
- **Dimensionality reduction**: PCA for linear, t-SNE/UMAP for
  visualization, autoencoders for nonlinear.

For astronomical catalogs with millions of objects, feature
engineering often involves SQL queries or vectorized operations on
columns — less about ML and more about data wrangling.

### A.3 Worked Example: Galaxy Feature Vector

```python
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

# Load catalog
df = pd.read_csv("galaxy_catalog.csv")

# Construct features
features = pd.DataFrame({
    "u_g": df["mag_u"] - df["mag_g"],
    "g_r": df["mag_g"] - df["mag_r"],
    "r_i": df["mag_r"] - df["mag_i"],
    "i_z": df["mag_i"] - df["mag_z"],
    "concentration": df["r90"] / df["r50"],
    "asymmetry": df["asymmetry"],
    "log_mass": np.log10(df["stellar_mass"]),
    "sfr": df["star_formation_rate"],
    "redshift": df["photoz"],
})

# Handle missing values
features = features.fillna(features.median())

# Standardize
scaler = StandardScaler()
X = scaler.fit_transform(features)

# Target: morphology class (e.g., elliptical vs. spiral)
y = df["morphology_class"].values
```

## Appendix B — Supervised Learning Methods

### B.1 Classification

**Algorithms**:
- **Random Forest**: ensemble of decision trees; robust, handles
  non-linear relationships, provides feature importance.
- **Gradient Boosting** (XGBoost, LightGBM): sequential trees
  correcting previous errors; state-of-the-art for tabular data.
- **Support Vector Machines**: effective for small datasets with
  clear margins.
- **Neural Networks**: flexible but require more data and tuning.

**Applications**:
- Star/galaxy separation (morphology + colors).
- Galaxy morphology classification (elliptical/spiral/irregular).
- Stellar spectral classification (O/B/A/F/G/K/M).
- Quasar vs. star vs. galaxy separation.
- Gravitational-wave event classification (BBH/BNS/NSBH).

**Evaluation**:
- Accuracy, precision, recall, F1, ROC AUC.
- Confusion matrix for multi-class.
- Calibration (predicted probabilities vs. actual frequencies).

### B.2 Regression

**Algorithms**:
- **Linear regression**: baseline; interpretable coefficients.
- **Random Forest/GBM**: non-linear regression; robust.
- **Gaussian Process**: provides uncertainty estimates; good for
  small datasets.
- **Neural Networks**: flexible function approximation.

**Applications**:
- Photometric redshift estimation (photo-z).
- Stellar parameter estimation (Teff, log g, [Fe/H]).
- Distance estimation.
- Mass/luminosity estimation.

**Evaluation**:
- RMSE, MAE, R².
- Bias and scatter as function of magnitude/redshift.
- Outlier fraction and catastrophic failure rate.

### B.3 Worked Example: Photometric Redshift

```python
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# Features: magnitudes and colors
X = df[["u_g", "g_r", "r_i", "i_z", "z_y", "mag_r"]].values
# Target: spectroscopic redshift
y = df["specz"].values

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train
rf = RandomForestRegressor(n_estimators=500, max_depth=20,
                           n_jobs=-1, random_state=42)
rf.fit(X_train, y_train)

# Predict
y_pred = rf.predict(X_test)

# Evaluate
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
print(f"RMSE: {rmse:.4f}")

# Photo-z specific metrics
dz = (y_pred - y_test) / (1 + y_test)
catastrophic = np.abs(dz) > 0.15
print(f"Catastrophic outlier fraction: {catastrophic.mean():.4f}")
```

## Appendix C — Unsupervised and Semi-Supervised Learning

### C.1 Unsupervised Learning

**Clustering**:
- **K-means**: partition into k clusters; simple, fast.
- **DBSCAN**: density-based; finds arbitrary shapes, handles noise.
- **Hierarchical**: dendrogram of nested clusters.
- **Gaussian Mixture Models**: probabilistic clustering with
  soft assignments.

**Applications**:
- Galaxy group/cluster finding in redshift space.
- Stellar population identification in color-magnitude diagrams.
- Anomaly detection (outliers from clusters).
- Dimensionality reduction for visualization.

**Dimensionality Reduction**:
- **PCA**: linear projection maximizing variance.
- **t-SNE**: nonlinear embedding preserving local neighborhoods.
- **UMAP**: faster alternative to t-SNE with better global
  structure preservation.
- **Autoencoders**: learned nonlinear compression.

### C.2 Semi-Supervised Learning

When labeled data is scarce but unlabeled data is abundant:

- **Self-training**: train on labeled, predict unlabeled, add
  high-confidence predictions to training set, repeat.
- **Co-training**: train two models on different feature sets,
  use each to label data for the other.
- **Label propagation**: propagate labels through similarity graph.
- **Active learning**: iteratively select most informative
  unlabeled examples for labeling.

**Astronomical applications**:
- Galaxy morphology with few labels (Galaxy Zoo provides some).
- Transient classification with limited spectroscopic follow-up.
- Rare object discovery (strong lenses, high-z quasars).

### C.3 Anomaly Detection

Finding unusual objects in large datasets:

- **Isolation Forest**: isolates anomalies by random partitioning.
- **Local Outlier Factor (LOF)**: density-based outlier detection.
- **Autoencoders**: reconstruction error as anomaly score.
- **One-class SVM**: learn boundary of normal data.

**Applications**:
- Novel transient discovery.
- Data quality control (artifacts, errors).
- Rare object searches.
- Instrument anomaly detection.

## Appendix D — Deep Learning for Tabular Astronomical Data

### D.1 Why Deep Learning for Catalogs?

While deep learning dominates image analysis, tabular data
(catalogs) presents different challenges:

- **Mixed data types**: continuous (magnitudes, redshifts),
  categorical (morphology flags), ordinal (quality flags).
- **Missing values**: common in astronomical catalogs.
- **Irregular distributions**: heavy tails, outliers, skewed.
- **Feature interactions**: complex non-linear relationships.

Traditional ML (random forests, gradient boosting) often outperforms
deep learning on tabular data, but deep learning is improving:

- **TabNet**: attention-based deep learning for tabular data.
- **NODE**: neural oblivious decision ensembles.
- **FT-Transformer**: transformer architecture for tabular data.

### D.2 Handling Missing Data

Astronomical catalogs have missing values for various reasons
(detection limits, saturation, artifacts). Approaches:

- **Mean/median imputation**: simple but can bias.
- **Model-based imputation**: predict missing from other features.
- **Indicator variables**: add flags for missingness.
- **Native handling**: some algorithms (XGBoost, LightGBM) handle
  missing values natively.

### D.3 Categorical Features

- **One-hot encoding**: for low-cardinality categories.
- **Target encoding**: encode categories by target mean (with
  regularization to prevent overfitting).
- **Embeddings**: learned vector representations for high-cardinality
  categories.

### D.4 Worked Example: Gradient Boosting for Photo-z

```python
import lightgbm as lgb
from sklearn.model_selection import train_test_split

# Prepare data
features = ["u_g", "g_r", "r_i", "i_z", "mag_r", "mag_i",
            "concentration", "asymmetry", "log_mass"]
X = df[features]
y = df["specz"]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train LightGBM
train_data = lgb.Dataset(X_train, label=y_train)
valid_data = lgb.Dataset(X_test, label=y_test)

params = {
    "objective": "regression",
    "metric": "rmse",
    "learning_rate": 0.05,
    "num_leaves": 63,
    "feature_fraction": 0.8,
    "bagging_fraction": 0.8,
    "bagging_freq": 5,
    "verbose": -1,
}

model = lgb.train(
    params,
    train_data,
    num_boost_round=1000,
    valid_sets=[valid_data],
    callbacks=[lgb.early_stopping(50), lgb.log_evaluation(100)]
)

# Predict
y_pred = model.predict(X_test)

# Feature importance
importance = pd.DataFrame({
    "feature": features,
    "importance": model.feature_importance()
}).sort_values("importance", ascending=False)
print(importance)
```

## Appendix E — Model Evaluation and Validation

### E.1 Cross-Validation Strategies

- **K-fold**: standard; partition data into k folds, train on k-1,
  validate on held-out.
- **Stratified k-fold**: preserve class proportions in each fold.
- **Group k-fold**: keep related samples together (e.g., same
  galaxy in different bands).
- **Time-series split**: for time-domain data, train on past,
  validate on future.

### E.2 Astronomical-Specific Validation

- **Redshift-stratified**: ensure model works across redshift range.
- **Magnitude-stratified**: verify performance at faint magnitudes.
- **Spatial cross-validation**: test on different sky regions to
  check for spatially correlated systematics.
- **Injection tests**: inject artificial sources/objects to test
  recovery.

### E.3 Calibration

ML models often produce poorly calibrated probabilities:

- **Platt scaling**: fit sigmoid to predicted probabilities.
- **Isotonic regression**: non-parametric calibration.
- **Temperature scaling**: for neural networks.
- **Conformal prediction**: distribution-free uncertainty
  quantification.

**Astronomical importance**: calibrated probabilities are essential
for sample selection (e.g., "objects with >90% probability of being
quasars") and for combining ML with Bayesian inference.

### E.4 Uncertainty Quantification

- **Ensemble methods**: train multiple models, use spread as
  uncertainty.
- **Bootstrap**: resample training data, train multiple models.
- **Bayesian neural networks**: learn weight distributions.
- **Gaussian processes**: natural uncertainty estimates.
- **MC dropout**: approximate Bayesian inference via dropout.

## Appendix F — Interpretability and Explainability

### F.1 Why Interpretability Matters

Astronomers need to understand *why* a model makes predictions:

- **Scientific insight**: identify which features drive
  classification.
- **Trust**: verify model isn't learning spurious correlations.
- **Debugging**: identify failure modes.
- **Publication**: reviewers demand explanation of methods.

### F.2 Techniques

- **Feature importance**: permutation importance, SHAP values.
- **Partial dependence plots**: show marginal effect of features.
- **SHAP (SHapley Additive exPlanations)**: game-theoretic feature
  attribution.
- **LIME**: local linear approximations of model behavior.
- **Attention visualization**: for transformer/attention models.
- **Saliency maps**: for image models, which pixels matter.

### F.3 Worked Example: SHAP for Galaxy Classification

```python
import shap

# Train model
model = lgb.train(params, train_data)

# Compute SHAP values
explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X_test)

# Summary plot
shap.summary_plot(shap_values, X_test,
                  feature_names=features)

# Dependence plot for key feature
shap.dependence_plot("g_r", shap_values, X_test,
                     feature_names=features)
```

SHAP reveals which colors/morphologies drive classification,
enabling physical interpretation.

## Appendix G — Domain-Specific Applications

### G.1 Photometric Redshift Estimation

Photo-z is the canonical ML application in astronomy:

**Methods**:
- **Template fitting**: compare observed SEDs to galaxy templates
  (BPZ, LePhare, EAZY).
- **Machine learning**: TPZ (Gaussian processes), SkyNet (neural
  networks), ANNz (MLP), random forests, gradient boosting.
- **Hybrid**: ML for training, template fitting for extrapolation.

**Challenges**:
- Spectroscopic training samples are biased (bright, low-z).
- Faint, high-z galaxies have different SEDs.
- Redshift degeneracies (e.g., Lyman vs. Balmer breaks).
- Catastrophic outliers ($\Delta z > 0.15$) corrupt cosmological
  analyses.

**Evaluation**:
- $\sigma_{\rm NMAD}$: normalized median absolute deviation.
- Outlier fraction: $|z_{\rm phot} - z_{\rm spec}|/(1+z_{\rm spec})
  > 0.15$.
- Bias as function of magnitude, redshift, color.

### G.2 Galaxy Morphology Classification

**Classical approaches**:
- **Concentration-asymmetry-clumpiness (CAS)**: quantitative
  morphology parameters.
- **GALFIT**: parametric fitting (Sérsic profiles).
- **Non-parametric**: Gini, $M_{20}$, CAS.

**ML approaches**:
- **CNNs**: deep learning on image cutouts (e.g., Galaxy Zoo
  DECaLS).
- **Citizen science + ML**: Galaxy Zoo labels train ML models.
- **Self-supervised**: contrastive learning on unlabeled images.

**Challenges**:
- Irregular/peculiar morphologies defy simple classification.
- Redshift evolution: high-z galaxies look different.
- Resolution effects: ground-based vs. space-based imaging.
- Band-shifting: rest-frame wavelength changes with redshift.

### G.3 Strong Gravitational Lensing

ML applications:
- **Lens finding**: detect strong lens candidates in survey
  images (CNNs, anomaly detection).
- **Lens modeling**: predict mass profile parameters from
  imaging (simulation-based inference).
- **Source reconstruction**: reconstruct background galaxy
  from lensed arcs (e.g., `PyAutoLens`, `lenstronomy`).

Challenges:
- Rare objects (few thousand known lenses).
- Complex mass distributions (substructure, environment).
- Degeneracies between mass profile and source morphology.

### G.4 Exoplanet Detection and Characterization

ML applications:
- **Transit detection**: identify periodic dimming in light
  curves (Box-fitting Least Squares, BLS; ML classifiers).
- **RV detection**: identify periodic velocity shifts (Gaussian
  processes, periodograms, ML).
- **False positive rejection**: classify transit/RV candidates
  as planet vs. false positive (e.g., eclipsing binaries).
- **Atmospheric retrieval**: infer atmospheric composition from
  transmission/emission spectra (ML emulators, neural networks).

Challenges:
- Extremely low signal-to-noise (Earth-like transits ~100 ppm).
- Systematics (stellar variability, instrumental effects).
- Sparse, irregular sampling.
- Limited labeled data (confirmed exoplanets ~5000).

### G.5 Gravitational-Wave Analysis

ML applications:
- **Detection**: identify GW signals in detector noise (matched
  filtering, CNNs, normalizing flows).
- **Parameter estimation**: infer source parameters (masses,
  spins, distance) from strain data (neural posterior estimation,
  normalizing flows, simulation-based inference).
- **Classification**: distinguish BBH/BNS/NSBH events.
- **Glitch rejection**: identify and remove instrumental glitches.

Challenges:
- Real-time requirements (alerts within minutes).
- Non-Gaussian, non-stationary noise.
- Complex waveform models (numerical relativity).
- Limited training data (hundreds of confirmed events).

### G.6 Cosmological Emulation

ML applications:
- **N-body emulation**: predict matter power spectrum from
  cosmological parameters (e.g., `EuclidEmulator`, `CAMB` neural
  network emulators).
- **Galaxy formation emulation**: predict galaxy properties from
  halo properties (e.g., CAMELS simulations).
- **Lensing emulation**: predict weak-lensing shear from N-body
  simulations.
- **21cm emulation**: predict 21cm power spectrum from astrophysical
  parameters.

Advantages:
- Replace expensive simulations with fast ML predictions.
- Enable Bayesian inference over cosmological parameters.
- Explore parameter space more efficiently.

Challenges:
- Extrapolation beyond training range.
- Capturing non-linear physics accurately.
- Quantifying emulator uncertainty.

## Appendix H — Ensemble Methods and AutoML

### H.1 Ensemble Learning

Combining multiple models improves robustness:

- **Bagging**: train on bootstrap samples, average predictions
  (random forests).
- **Boosting**: sequential training, each model corrects previous
  errors (gradient boosting, AdaBoost).
- **Stacking**: train meta-model on base model predictions.
- **Voting**: combine predictions from diverse models.

**Astronomical applications**:
- Photo-z: ensemble of template fitting + ML methods.
- Classification: combine CNN + random forest + template fitting.
- Anomaly detection: ensemble of isolation forest + autoencoder +
  one-class SVM.

### H.2 AutoML

Automated machine learning:

- **Auto-sklearn**: automated model selection, hyperparameter
  tuning, ensemble construction.
- **TPOT**: genetic programming for pipeline optimization.
- **H2O AutoML**: automated ML for tabular data.
- **Google AutoML**: cloud-based AutoML for images, tables, text.

For astronomers, AutoML can:
- Quickly benchmark methods on new datasets.
- Find strong baselines without extensive tuning.
- Free up time for scientific interpretation.

### H.3 Hyperparameter Optimization

- **Grid search**: exhaustive but expensive.
- **Random search**: more efficient than grid for many
  hyperparameters.
- **Bayesian optimization**: Gaussian process-based; efficient for
  expensive evaluations (e.g., neural network training).
- **Successive halving**: early stopping of poor configurations.

Tools: `scikit-optimize`, `optuna`, `hyperopt`.

## Appendix I — Deployment and Production ML

### I.1 Model Deployment

Once trained, models must be deployed for inference:

- **Batch inference**: process large catalogs offline (e.g.,
  photo-z for entire survey).
- **Real-time inference**: process alerts within seconds (e.g.,
  transient classification for follow-up).
- **API services**: model as a service for multiple users.
- **Edge deployment**: on telescopes, spacecraft, or user
  machines.

### I.2 Model Monitoring

Deployed models can degrade:

- **Data drift**: input distribution changes over time.
- **Concept drift**: relationship between features and target
  changes.
- **Performance monitoring**: track accuracy on labeled data.

Solutions:
- Periodic retraining.
- Drift detection (e.g., Kolmogorov-Smirnov tests on features).
- A/B testing for model updates.
- Human-in-the-loop for uncertain cases.

### I.3 Model Versioning

- **MLflow**: experiment tracking, model registry.
- **DVC**: data and model versioning.
- **Weights & Biases**: experiment tracking and visualization.
- **Git LFS**: version large model files.

### I.4 Worked Example: Batch Photo-z Pipeline

```python
import joblib
import pandas as pd

# Load trained model
model = joblib.load("photoz_model.pkl")

# Load new catalog
catalog = pd.read_csv("new_survey_catalog.csv")

# Prepare features (same as training)
features = catalog[["u_g", "g_r", "r_i", "i_z", "mag_r"]]

# Predict
photoz = model.predict(features)
photoz_err = model.predict(features)  # if quantile regression

# Save results
results = pd.DataFrame({
    "object_id": catalog["object_id"],
    "photoz": photoz,
    "photoz_err": photoz_err,
})
results.to_csv("photoz_results.csv", index=False)
```

## Appendix J — Best Practices Summary

1. **Start simple**: baseline models before deep learning.
2. **Validate rigorously**: cross-validation, injection tests,
   spatial splits.
3. **Calibrate probabilities**: essential for sample selection.
4. **Quantify uncertainty**: ensembles, bootstrap, Bayesian
   methods.
5. **Interpret models**: SHAP, feature importance, partial
   dependence.
6. **Document everything**: code, data, parameters, seeds.
7. **Test on real data**: simulations may not capture all
   systematics.
8. **Compare to baselines**: template fitting, simple cuts.
9. **Monitor deployment**: track performance over time.
10. **Share models**: publish trained models with documentation.

## Appendix K — Data Quality and Selection Effects

### K.1 The Central Challenge

Astronomical ML faces a fundamental problem: **training data is
biased**. Spectroscopic samples (the gold standard for labels) are:

- **Magnitude-limited**: bright objects overrepresented.
- **Redshift-biased**: low-z galaxies easier to observe.
- **Morphology-biased**: peculiar/interesting objects targeted.
- **Spatially clustered**: specific sky regions surveyed.

Models trained on biased data inherit those biases, producing
systematically wrong predictions for underrepresented populations.

### K.2 Mitigation Strategies

**Reweighting**:
- Weight training samples to match target distribution (e.g.,
  magnitude distribution of full photometric sample).
- Importance weighting based on selection function.

**Active learning**:
- Iteratively select unlabeled objects most likely to improve
  model (uncertainty sampling, diversity sampling).
- Human-in-the-loop for labeling uncertain cases.

**Domain adaptation**:
- Train on simulations, adapt to real data.
- Domain adversarial training.
- Self-training on unlabeled real data.

**Semi-supervised learning**:
- Use abundant unlabeled photometric data.
- Pseudo-labeling with confidence thresholds.

### K.3 Selection Function Modeling

For statistical analyses, the selection function — probability
that an object enters the sample — must be modeled:

$$P(\text{detected} | \text{properties}) = f(\text{survey depth},
\text{seeing}, \text{extinction}, \text{source properties})$$

ML can help model selection functions, but requires careful
validation. Errors in selection function propagate to all
downstream science (luminosity functions, clustering, cosmology).

### K.4 Worked Example: Debiasing Photo-z

```python
# Training data biased toward bright, low-z galaxies
# Reweight to match photometric sample distribution

from sklearn.utils.class_weight import compute_sample_weight

# Compute weights: inverse of selection probability
# Simplified: weight by 1/selection_function(magnitude, color)
weights = 1.0 / selection_function(X_train)
weights = weights / weights.sum() * len(weights)  # normalize

# Train with sample weights
model = lgb.train(
    params,
    lgb.Dataset(X_train, label=y_train, weight=weights),
    num_boost_round=1000
)
```

This ensures the model performs well across the full magnitude/
color range, not just the spectroscopic training sample.

### K.5 Validation on Independent Data

The ultimate test: apply model to independent data with known
truth:

- **Injection tests**: inject artificial objects, verify recovery.
- **Cross-survey validation**: train on one survey, test on
  another with different systematics.
- **Spectroscopic follow-up**: observe model predictions to
  verify accuracy.
- **Clustering tests**: check if model predictions produce
  physically sensible clustering.

### K.6 Reporting Bias and Limitations

Papers using ML must report:

- Training data properties (size, selection, biases).
- Performance metrics across relevant parameter space.
- Known failure modes and limitations.
- Comparison to simpler methods.
- Uncertainty quantification.

Transparency about biases is as important as model performance —
a model that works perfectly on biased training data but fails
on the full sample is worse than no model at all.

## Appendix L — Summary and Outlook

Machine learning has transformed astronomical data analysis,
enabling analyses impossible with traditional methods: billions
of objects classified, subtle patterns discovered, real-time
alerts processed, and complex forward models inverted. But ML is
a tool, not a magic bullet. Its success depends on:

- **Quality of training data** — biased data produces biased
  models.
- **Understanding of systematics** — models amplify, not remove,
  observational biases.
- **Rigorous validation** — performance on training data says
  nothing about generalization.
- **Physical interpretation** — ML predictions must connect to
  physical understanding.
- **Reproducibility** — models, code, and data must be archived.

The future lies in **physics-informed ML**: incorporating physical
constraints (conservation laws, symmetries, known scaling relations)
into model architectures and training objectives. This promises
models that extrapolate better, require less training data, and
yield physically meaningful representations — moving beyond black-box
prediction toward genuine scientific understanding. The astronomers
who master both the statistical and physical aspects of these methods
will be the ones who turn tomorrow's petabyte surveys into discovery
rather than noise.
## 14. Bibliography

### Books
- Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*.
  Springer.
- Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements
  of Statistical Learning*. Springer.
- Ivezic, Z., et al. (2014). *Statistics, Data Mining, and Machine
  Learning in Astronomy*. Princeton University Press.
- Feigelson, E. D., & Babu, G. J. (2012). *Modern Statistical
  Methods for Astronomy*. Cambridge University Press.

### Original papers
- Breiman, L. (2001). Random forests. *Machine Learning*, 45, 5–32.
- Friedman, J. H. (2001). Greedy function approximation. *Annals
  of Statistics*, 29, 1189.
- Lintott, C. J., et al. (2008). Galaxy Zoo: Morphologies of
  nearly 900,000 galaxies. *MNRAS*, 389, 1179.
- Carrasco Kind, M., & Brunner, R. J. (2013). TPZ. *MNRAS*, 432,
  1483.
- Ball, N. M., & Brunner, R. J. (2010). Data mining and machine
  learning in astronomy. *Int. J. Mod. Phys. D*, 19, 1049.
- Baron, D., & Poznanski, D. (2017). The first year of S-PLUS: ML
  classification. *MNRAS*, 465, 4530.
- Kim, E. J., & Brunner, R. J. (2017). Star–galaxy classification
  with ML. *MNRAS*, 464, 4463.
- Hocking, A., et al. (2018). A deep-learning model for galaxy
  morphology. *MNRAS*, 473, 1108.
- Walmsley, M., et al. (2022). Galaxy Zoo DECaLS. *MNRAS*, 509,
  3966.
- D'Isanto, A., et al. (2018). PHANGS-ML. *A&A*, 616, A97.

### Web resources
- scikit-learn.org; xgboost.readthedocs.io; lightgbm.readthedocs.io;
  galaxyzoo.org; ALeRCE alert broker.

## 15. Glossary

- **Supervised learning** — learning from labeled data.
- **Unsupervised learning** — finding structure in unlabeled data.
- **Random forest** — ensemble of decision trees.
- **Gradient boosting** — sequential tree ensemble (XGBoost,
  LightGBM).
- **Feature engineering** — constructing informative input
  variables.
- **Photometric redshift** — redshift from broadband photometry.
- **Domain adaptation** — transferring models across datasets.
- **Transfer learning** — fine-tuning pretrained models.
- **Class imbalance** — unequal class frequencies.
- **Selection effect** — non-representative sampling.
- **Anomaly detection** — finding rare/outlier objects.
- **Emulator** — ML surrogate for expensive simulations.
- **SHAP** — SHapley Additive exPlanations for interpretability.
- **Conformal prediction** — distribution-free uncertainty.

## 16. Equation and Symbol Index

- Random forest prediction: ŷ = (1/B)Σ_{b=1}^B f_b(x).
- Gradient boosting: F_m(x) = F_{m−1}(x) + ν·h_m(x).
- kNN: classify by majority of k nearest neighbors.
- SVM: max-margin hyperplane w·x + b = 0.
- Gaussian process: f ~ GP(m, k).
- Cross-validation error estimate.

## 17. Suggested Further Study

- Ivezic et al. (2014) for astronomy-specific ML.
- The TPZ, SkyNet, and ANNz papers for photo-z practice.
- The Galaxy Zoo papers for citizen-science ML.
- The CAMELS papers for cosmological emulators.

