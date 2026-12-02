---
id: dsci-13-feature-engineering
title: "Feature Engineering"
domain: data-science
subdomain: machine-learning
description: "Feature engineering: creating predictive features from raw data. Covers feature types (numerical, categorical, text, temporal, interaction), encoding strategies, scaling, polynomial and interaction features, domain-driven feature creation, feature selection (filter, wrapper, embedded), dimensionality reduction (PCA), and avoiding data leakage."
abstract: "This treatise covers feature engineering—the process of transforming raw data into features that improve model performance. It surveys feature types: numerical (continuous, discrete, counts), categorical (nominal, ordinal), temporal (timestamps, durations, cyclical encoding), text (TF-IDF, embeddings), and derived (ratios, differences, aggregates). It covers encoding (one-hot, label, target, frequency), scaling (standardization, normalization, robust scaling), and feature creation techniques: polynomial features, interaction terms, binning, domain-specific transformations. It covers feature selection methods: filter (correlation, mutual information), wrapper (forward/backward selection, RFE), embedded (L1 regularization, tree importance), and dimensionality reduction (PCA, t-SNE). It emphasizes avoiding data leakage and the principle that good features often beat complex models."
keywords: [feature engineering, encoding, feature selection, PCA, data leakage, feature scaling, domain features]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kaggle feature engineering guides; scikit-learn preprocessing"
  - "Zheng & Casari — 'Feature Engineering for Machine Learning'"
  - "Guyon & Elisseeff — 'An Introduction to Variable and Feature Selection'"
evidence_class: widely_accepted_practice
related: [dsci-04-transformation, dsci-03-cleaning, ml-01-foundations]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/13_feature_engineering.md
document_type: document
last_reviewed: 2026-11-25
---

# Feature Engineering


## 1. Why Features Matter

"Feature engineering is the secret sauce" of applied ML. Models learn patterns from features; better features → better performance, often more than algorithm choice. The principle: **garbage features in, garbage predictions out**; conversely, clever features unlock signal that raw data hides.

## 2. Feature Types

### 2.1 Numerical

- **Continuous**: height, price, temperature.
- **Discrete/counts**: number of purchases, page views.
- **Derived ratios**: revenue per user, conversion rate.

### 2.2 Categorical

- **Nominal**: unordered categories (country, color, product type).
- **Ordinal**: ordered categories (small/medium/large, rating 1–5).
- **High cardinality**: thousands+ categories (user IDs, URLs)—need special handling.

### 2.3 Temporal

- **Timestamps**: extract year, month, day, hour, dayofweek.
- **Durations**: time since signup, time to conversion.
- **Cyclical**: hour-of-day, day-of-week (sin/cos encoding to preserve circularity).

### 2.4 Text

- **TF-IDF vectors**: term importance.
- **Embeddings**: dense vector representations (Word2Vec, BERT).
- **Metadata**: length, sentiment, language.

### 2.5 Interaction

- **Products**: `feature_a × feature_b`.
- **Differences**: `price - cost`.
- **Aggregates**: user-level mean, count, max of event-level features.

## 3. Encoding Strategies

| Type | Cardinality | Method |
|---|---|---|
| Low (<50) | Nominal | One-hot encoding |
| Medium (50–1000) | Nominal | Target/frequency encoding, embeddings |
| High (1000+) | Nominal | Hashing, target encoding, embeddings |
| Ordered | Ordinal | Ordinal/label encoding |
| Binary | Any | 0/1 or leave as-is |

```python
# One-hot for low cardinality
pd.get_dummies(df, columns=['country'], drop_first=True)

# Target encoding for high cardinality (use CV to avoid leakage)
from category_encoders import TargetEncoder
encoder = TargetEncoder(cols=['user_id'], cv=5)
df['user_id_te'] = encoder.fit_transform(df['user_id'], df['target'])

# Frequency encoding
df['cat_freq'] = df['category'].map(df['category'].value_counts(normalize=True))
```

## 4. Scaling

Required for distance-based models (KNN, SVM, neural nets) and gradient descent:

```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler

StandardScaler()   # mean=0, std=1; sensitive to outliers
MinMaxScaler()     # 0 to 1; preserves zeros
RobustScaler()     # median/IQR; robust to outliers
```

Tree-based models (Random Forest, XGBoost, LightGBM) don't need scaling.

## 5. Feature Creation Techniques

### 5.1 Polynomial Features

```python
from sklearn.preprocessing import PolynomialFeatures
poly = PolynomialFeatures(degree=2, include_bias=False)
X_poly = poly.fit_transform(X[['x1','x2']])  # x1, x2, x1², x1x2, x2²
```

Captures nonlinear relationships; risk of overfitting.

### 5.2 Binning/Discretization

```python
df['age_bin'] = pd.cut(df['age'], bins=[0,18,35,50,65,100])
df['income_quintile'] = pd.qcut(df['income'], q=5)
```

Reduces noise; captures nonlinearity; loses information.

### 5.3 Domain Features

The most valuable features often come from domain knowledge:

- **E-commerce**: days since last purchase, cart abandonment rate, RFM scores.
- **Fraud**: transaction velocity, unusual merchant categories, geographic distance from usual.
- **Churn**: support ticket count, feature usage decline, contract days remaining.
- **Recommendation**: user-item interaction history, item similarity, contextual features.

## 6. Feature Selection

Reduce dimensionality, remove noise, improve interpretability.

### 6.1 Filter Methods

Rank features by statistical score independent of model:

```python
from sklearn.feature_selection import mutual_info_classif, f_classif
mi = mutual_info_classif(X, y)
f, p = f_classif(X, y)
```

### 6.2 Wrapper Methods

Evaluate feature subsets by model performance:

- **Forward selection**: add features one at a time.
- **Backward elimination**: remove features one at a time.
- **Recursive Feature Elimination (RFE)**: iteratively remove least important.

```python
from sklearn.feature_selection import RFE
from sklearn.ensemble import RandomForestClassifier
rfe = RFE(estimator=RandomForestClassifier(), n_features_to_select=10)
X_selected = rfe.fit_transform(X, y)
```

### 6.3 Embedded Methods

Feature selection built into model training:

- **L1 (Lasso)**: shrinks coefficients to zero; automatic selection.
- **Tree importance**: Random Forest/GBM feature_importances_.

### 6.4 Dimensionality Reduction

- **PCA**: linear projection to fewer dimensions; unsupervised.
- **t-SNE/UMAP**: nonlinear visualization (not for modeling).
- **Autoencoders**: neural network compression.

## 7. Data Leakage

The cardinal sin of feature engineering: using information not available at prediction time.

**Examples**:
- Target encoding computed on full dataset (includes test labels).
- Features derived from future information (e.g., "total purchases next 30 days" to predict churn).
- Scaling fit on full dataset (includes test statistics).
- Deduplication before train/test split (same entity in both).

**Prevention**: fit all preprocessing on train only; use pipelines; time-based splits for temporal data; careful feature review.

## 8. Best Practices

- **Domain first**: understand the problem before engineering features.
- **Iterate**: feature engineering is iterative—model → analyze errors → new features.
- **Avoid leakage**: the most common and damaging mistake.
- **Document features**: name, definition, source, transformation.
- **Keep it simple**: complex features need justification.
- **Automate**: build feature pipelines (Featuretools, Tecton, Feast).

## 9. Summary

Feature engineering transforms raw data into predictive features. Key techniques: encoding categoricals (one-hot, target, frequency), scaling numerical features, creating domain-driven features (ratios, aggregates, temporal), polynomial/interaction features, binning, and text vectorization. Feature selection (filter, wrapper, embedded) and dimensionality reduction (PCA) manage complexity. Data leakage must be avoided at all costs. Good features often matter more than model sophistication—invest time understanding the domain and the data.

## 10. Formalizing Data Leakage

### 10.1 A Working Definition

A feature `f` for prediction at time `t` is **leaky** if its computation uses information not available at prediction time `t`. Formally: let `I_t` be the information set available at time `t` (all records with timestamps ≤ t, plus static attributes). A feature is legitimate iff `f(x) ∈ σ(I_t)` — it is measurable with respect to information available at `t`. Leakage occurs when the feature's computation implicitly depends on `I_{t'}` for `t' > t`.

This definition yields a practical test for every feature: **"Could I compute this value for a row at the moment the prediction is needed, using only data that existed then?"** If the answer requires knowledge of the future (the label, a later event, a statistic computed over the full dataset including the row's own label), the feature leaks.

### 10.2 Leakage Taxonomy

| Type | Mechanism | Example | Detection |
|---|---|---|---|
| **Target leakage** | Feature derived from the label | `total_purchases_next_30d` predicting churn | Suspiciously high CV score; feature importance dominated by one column |
| **Train/test leakage** | Preprocessing fit on all data | `StandardScaler` fit on train+test; target encoding without CV | Impossible generalization gap; inflated validation metrics |
| **Temporal leakage** | Features from the future relative to prediction time | Using "days_since_last_login" computed with today's date for a model predicting next month's churn | Timeline audit; features whose values change over time |
| **Dedup leakage** | Same entity in train and test | Random split when multiple rows per customer exist | `customer_id` overlap between folds |
| **Proxy leakage** | Feature highly correlated with label but unavailable at inference | Post-event survey responses predicting an event that triggers the survey | Ask "is this measured before or after the decision?" |

### 10.3 The Suspiciously-Good-Model Test

A practical heuristic: if a model achieves performance far above domain-plausible ceilings (e.g., 99.5% AUC on a problem where human experts agree ~80% of the time), assume leakage until proven otherwise. Trace the top-importance features backward through the pipeline and ask the §10.1 question of each.

### 10.4 Leakage-Proof Pipeline Pattern

```python
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer

# ALL preprocessing lives inside the pipeline, fit on train folds only
preprocess = ColumnTransformer([
    ("num", Pipeline([
        ("impute", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ]), numeric_cols),
    ("cat", Pipeline([
        ("impute", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ]), categorical_cols),
])

model = Pipeline([
    ("preprocess", preprocess),
    ("clf", GradientBoostingClassifier()),
])

# cross_val_score fits the ENTIRE pipeline inside each training fold —
# no statistic ever sees held-out data
scores = cross_val_score(model, X, y, cv=5)
```

For target encoding specifically, the safe pattern is out-of-fold encoding: within each CV fold, compute category means on the fold's training portion only, apply to both train and test portions of that fold, then concatenate. Libraries like `category_encoders.TargetEncoder(cv=5)` implement this correctly; a hand-rolled `df.groupby('cat')['target'].transform('mean')` on the full dataframe is the classic leak.

## 11. Worked Example: End-to-End Feature Engineering

Dataset: predict `will_repurchase` for an e-commerce customer. Raw columns: `customer_id`, `signup_date`, `first_order_date`, `last_order_date`, `total_orders`, `total_spend`, `avg_order_value`, `country`, `device_type`, plus an event log (separate table).

### Step 1 — Temporal features

```python
df["customer_tenure_days"] = (df["last_order_date"] - df["signup_date"]).days
df["days_since_last_order"] = (reference_date - df["last_order_date"]).days
df["signup_dayofweek"] = df["signup_date"].dt.dayofweek
df["signup_month"] = df["signup_date"].dt.month

# Cyclical encoding — dayofweek is circular: Sunday(6) is adjacent to Monday(0)
df["dow_sin"] = np.sin(2*np.pi*df["signup_dayofweek"]/7)
df["dow_cos"] = np.cos(2*np.pi*df["signup_dayofweek"]/7)
```

The sin/cos pair preserves circularity: raw `dayofweek` treated as numeric implies Sunday is "far" from Monday; the encoding puts them adjacent on the unit circle. The same applies to hour-of-day, month-of-year, and day-of-month.

### Step 2 — Ratio and difference features

```python
df["avg_order_value"] = df["total_spend"] / df["total_orders"].clip(lower=1)
df["spend_per_tenure_day"] = df["total_spend"] / df["customer_tenure_days"].clip(lower=1)
df["orders_per_month"] = df["total_orders"] / (df["customer_tenure_days"]/30).clip(lower=1)
```

Ratios compress two correlated columns into one interpretable signal — `total_spend` alone conflates "big spender" with "long-tenured customer"; `spend_per_tenure_day` isolates intensity.

### Step 3 — Event-log aggregates (the highest-value features)

```python
# From clickstream events: recency, frequency, monetary (RFM)
events = pd.read_parquet("events.parquet")
rfm = events.groupby("customer_id").agg(
    n_sessions=("session_id", "nunique"),
    n_pageviews=("page", "size"),
    cart_adds=("event_type", lambda s: (s=="add_to_cart").sum()),
    purchases=("event_type", lambda s: (s=="purchase").sum()),
    last_event=("ts", "max"),
)
df = df.merge(rfm, on="customer_id", how="left")
df["cart_abandon_rate"] = 1 - df["purchases"]/df["cart_adds"].clip(lower=1)
df["pages_per_session"] = df["n_pageviews"]/df["n_sessions"].clip(lower=1)
```

`cart_abandon_rate` is a domain feature no generic algorithm would invent: it captures purchase intent friction. These event-derived features typically dominate tabular model performance.

### Step 4 — Encoding and scaling

```python
# country: ~180 categories → target encoding with CV (or frequency + top-10 one-hot)
# device_type: 4 categories → one-hot
# Drop raw IDs: customer_id is not a feature (it's a join key)
```

### Step 5 — Leakage audit

- `last_order_date` is legitimate **only if** the prediction is made at a fixed `reference_date` and the feature is computed relative to it — for a model scoring customers "today," it's fine; for a backtest predicting churn as of March 1, you must compute it as of March 1, not as of the data export date. **This is the subtle temporal leak that survives naive pipeline checks.**
- `total_orders`/`total_spend` must be computed only over events before `reference_date`.
- The event-log aggregates must be filtered `WHERE ts <= reference_date` before grouping.

## 12. Feature Selection: Comparative Analysis

| Method | Mechanism | Pros | Cons | When to use |
|---|---|---|---|---|
| Filter (correlation, MI, chi²) | Score each feature vs target, keep top-k | Fast; model-agnostic; scalable | Misses interactions; ignores redundancy | High-dimensional data (text, genomics); initial screening |
| Wrapper (forward/backward, RFE) | Iteratively evaluate subsets with the model | Captures interactions; directly optimizes performance | Expensive; overfits validation; unstable | Moderate feature counts (<~200); small datasets |
| Embedded (L1, tree importance) | Selection inside training | Cheap; L1 gives sparse models; tree importance captures nonlinearity | Importance biased toward high-cardinality features; correlated features share credit arbitrarily | Default choice for most tabular problems |
| PCA / factor methods | Linear projection | Handles multicollinearity; denoises | Components uninterpretable; unsupervised (may discard signal) | Multicollinear sensors, image/pixel data, before linear models |

A robust practical protocol: (1) remove near-constant and duplicate features; (2) run a filter pass to drop clearly useless columns; (3) train a gradient-boosted model and inspect permutation importance (more reliable than impurity-based importance); (4) use SHAP values to understand *why* top features matter before deciding to keep or engineer around them.

## 13. Text and Embedding Features

For text columns, the modern default is pretrained embeddings rather than hand-crafted TF-IDF when a suitable model exists:

- **TF-IDF + logistic regression** remains competitive for short texts (reviews, search queries) and is fully interpretable via coefficient inspection.
- **Sentence embeddings** (e.g., models from the Sentence-Transformers family) produce fixed-length dense vectors capturing semantics; feed them to any downstream model.
- **Domain metadata features** (text length, language ID, sentiment score from a pretrained classifier, readability metrics) are cheap and surprisingly predictive.

For high-cardinality categoricals, **target encoding** is the workhorse: replace category `c` with the smoothed mean target `E[y | c]`. The smoothing formula `sum_c / (count_c + m)` with `m ≈ 10–100` prevents rare categories from producing extreme estimates. Always cross-fit (see §10.4).

## 14. Exercises

1. **Leakage hunt**: Given a dataset with columns `[signup_ts, last_purchase_ts, days_to_first_purchase, total_orders, churned]` and a model predicting `churned` as of "today," identify which features are safe and which leak if the model is backtested on historical dates. Specify the fix for each leaky feature.
2. **Cyclical encoding**: Write the sin/cos transform for `hour_of_day` (0–23) and verify numerically that hour 23 and hour 0 are adjacent (compute pairwise distances on the unit circle).
3. **Ratio features**: For the e-commerce example, propose three additional ratio/difference features a domain expert might create, and state what business question each answers.
4. **Encoding comparison**: A categorical column has 500 levels. Compare one-hot, target encoding (with CV), and frequency encoding on: model compatibility, information retained, leakage risk, and interpretability. Recommend one for a gradient-boosting model and justify.
5. **Feature selection protocol**: Outline the exact sequence of steps you would run to select features for a 300-column dataset with 50k rows, including which tools at each stage and what you'd do with the results.

## 15. Further Reading

- Zheng & Casari, *Feature Engineering for Machine Learning* (O'Reilly, 2018) — the most systematic treatment; every chapter is a catalog of techniques by data type.
- Guyon & Elisseeff, "An Introduction to Variable and Selection" (JMLR 2003) — the standard survey of filter/wrapper/embedded methods.
- Kuhn & Johnson, *Feature Engineering and Selection: A Practical Approach* — recipe-driven, scikit-learn-aligned.
- scikit-learn documentation on `compose.ColumnTransformer` and `pipeline.Pipeline` — for leakage-safe preprocessing patterns.

## 16. Feature Stores and Feature Pipelines at Scale

Once feature engineering logic is proven in notebooks, productionizing it raises the question of *where feature computation lives*. Three architectural patterns:

- **Batch features in the warehouse**: compute features in SQL inside the data warehouse during the nightly ETL; models read them as columns. Simplest; limited to SQL-expressible logic; freshness bounded by batch cadence.
- **Streaming features**: compute features incrementally from the event stream (Kafka Streams, Flink, Spark Structured Streaming); store in a low-latency key-value store for online serving. Necessary for features like "events in last 5 minutes."
- **Feature store**: a dedicated system (Feast, Tecton, cloud-native) that unifies both — defines features once, materializes them to offline stores (for training) and online stores (for serving) with identical logic, and supports **point-in-time joins** so training rows get the feature values as they existed at prediction time, not today's values.

The point-in-time correctness problem deserves emphasis: if you train on "user's current lifetime spend" but at prediction time the user has spent more since, training and serving disagree. Feature stores solve this by joining feature values as-of each training row's timestamp — the same mechanism that prevents a subtler form of leakage.

### 16.1 Feature Pipelines as Code

Feature logic should be versioned like model code. Patterns:

- **dbt models** for SQL-computable features — gives you tests, documentation, and lineage for free.
- **Python feature modules** for complex logic — versioned in Git, unit-tested like any code.
- **Feature definitions in YAML/DSL** (Feast feature views, Tecton feature definitions) — declarative, reviewable, portable across offline/online stores.

The anti-pattern to avoid: feature logic scattered across notebooks, SQL scripts, and serving code, each slightly different. That is how train/serve skew is born.

## 17. Dimensionality Reduction: When and How

PCA and friends are sometimes misused as a default "make it smaller" step. Decision guidance:

- **Use PCA when**: features are highly collinear (sensors, pixels, spectrograms); you need denoising before a distance-based model; or interpretability is not required.
- **Don't use PCA when**: you need to keep feature semantics (tree models don't need it; linear models lose interpretability); the signal is sparse (PCA spreads sparse signal across components); or you haven't tried feature selection first — removing junk features beats compressing them.
- **The pipeline rule**: `StandardScaler → PCA` — PCA on unscaled features is dominated by whichever column has the largest units.
- **Choosing components**: the elbow method and cumulative-variance thresholds (e.g., 95%) are heuristics, not laws; validate downstream model performance at each candidate dimension.

For visualization only, t-SNE and UMAP are the tools — but they are not feature extractors for modeling (distances are distorted and not stable across runs); use them to *inspect* clusters, then engineer real features that capture what you see.

## 18. Validation Strategy for Feature Work

Feature engineering is model selection in disguise: each feature choice should be validated like a hyperparameter.

- **Nested evaluation**: if you select features using the same CV folds you report performance on, you've overfit the validation. Use an inner loop for feature selection inside an outer loop for honest estimates, or a held-out test set untouched until the end.
- **Ablation**: drop one feature family at a time and measure performance delta — the cheapest way to find features that hurt (often leakage-adjacent or noise).
- **Stability checks**: features whose importance sign flips across CV folds or bootstrap resamples are unreliable; prefer stable features even if slightly weaker.
- **The 80/20 heuristic**: a small number of well-chosen domain features typically capture most of the achievable lift; the marginal return on feature #47 is usually near zero and the overfitting risk is real.
