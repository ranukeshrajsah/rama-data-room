---
id: dsci-03-cleaning
title: "Data Cleaning and Preprocessing"
domain: data-science
subdomain: data-engineering
description: "Cleaning and preprocessing raw data for analysis: handling missing values, outliers, duplicates, inconsistent formats, data type conversion, normalization and standardization, and text cleaning. Covers pandas workflows, common pitfalls, and the principle that data quality determines model quality."
abstract: "This treatise covers data cleaning—the most time-consuming stage of data science. It addresses missing data (deletion, imputation, indicator variables, model-based imputation), outliers (detection via IQR, z-score, isolation forests; treatment via clipping, transformation, removal), duplicates (exact and fuzzy matching), inconsistent formats (dates, currencies, categorical values), data type conversion, and normalization/standardization. It covers text cleaning (lowercasing, punctuation removal, stemming) and provides pandas code examples for each technique. It emphasizes that cleaning decisions must be documented and justified, and that garbage in produces garbage out regardless of model sophistication."
keywords: [data cleaning, missing values, outliers, deduplication, normalization, pandas, preprocessing, data quality]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Pandas documentation; scikit-learn preprocessing"
  - "Osborne — 'Best Practices in Data Cleaning'"
  - "Kaggle data cleaning guides"
evidence_class: widely_accepted_practice
related: [dsci-02-collection, dsci-11-eda, dsci-13-feature-engineering]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/03_cleaning.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Cleaning and Preprocessing

## 1. Why Cleaning Matters

"Garbage in, garbage out"—model quality is bounded by data quality. Studies suggest data scientists spend 50–80% of time on cleaning. Most real-world datasets are messy: missing values, inconsistent formats, duplicates, outliers, encoding issues.

Cleaning is not mechanical—each decision (impute vs delete, clip vs remove outlier) affects downstream analysis and must be justified and documented.

## 2. Missing Data

### 2.1 Types

- **MCAR (Missing Completely at Random)**: missingness unrelated to data.
- **MAR (Missing at Random)**: missingness related to observed data.
- **MNAR (Missing Not at Random)**: missingness related to unobserved value (e.g., high earners don't report income).

### 2.2 Handling Strategies

**Deletion**:
```python
df.dropna()                    # drop rows with any missing
df.dropna(subset=['col'])       # drop rows missing specific col
df.drop(columns=['col'])        # drop column if mostly missing
```
Risk: losing data, biasing sample (especially if MNAR).

**Imputation**:
```python
df['age'].fillna(df['age'].median())     # median for skewed
df['income'].fillna(df['income'].mean()) # mean for symmetric
df['category'].fillna('Unknown')         # mode/constant for categorical
df['col'].fillna(df['col'].interpolate())# time series
```

**Model-based**: KNN imputation, MICE (multiple imputation), iterative imputation (sklearn `IterativeImputer`). Better for MAR data.

**Indicator variables**: add `is_missing` flag to preserve information.

## 3. Outliers

### 3.1 Detection

```python
# IQR method
Q1 = df['col'].quantile(0.25)
Q3 = df['col'].quantile(0.75)
IQR = Q3 - Q1
outliers = df[(df['col'] < Q1 - 1.5*IQR) | (df['col'] > Q3 + 1.5*IQR)]

# Z-score
df['z'] = (df['col'] - df['col'].mean()) / df['col'].std()
outliers = df[abs(df['z']) > 3]

# Isolation Forest (multivariate)
from sklearn.ensemble import IsolationForest
iso = IsolationForest(contamination=0.01)
df['outlier'] = iso.fit_predict(df[['col1','col2']]) == -1
```

### 3.2 Treatment

- **Keep**: outliers may be real (fraud, errors in measurement).
- **Clip/Winsorize**: cap at percentiles.
  ```python
  df['col'] = df['col'].clip(lower=df['col'].quantile(0.01),
                             upper=df['col'].quantile(0.99))
  ```
- **Transform**: log transform reduces skew and outlier impact.
- **Remove**: only if confirmed errors.

## 4. Duplicates

```python
df.duplicated().sum()          # count exact duplicates
df.drop_duplicates()           # remove exact duplicates
df.drop_duplicates(subset=['email'])  # subset-based
```

Fuzzy duplicates ("John Smith" vs "Jon Smith") require fuzzy matching (fuzzywuzzy, rapidfuzz).

## 5. Inconsistent Formats

### 5.1 Dates

```python
df['date'] = pd.to_datetime(df['date'], format='%Y-%m-%d', errors='coerce')
```

Handle mixed formats: `dayfirst=True`, custom parsing, or `dateutil` inference.

### 5.2 Categorical Values

```python
df['country'] = df['country'].str.strip().str.title()
df['country'] = df['country'].replace({'USA': 'United States', 'UK': 'United Kingdom'})
```

Standardize case, whitespace, abbreviations; map to canonical values.

### 5.3 Numeric Strings

```python
df['price'] = df['price'].str.replace('[$,]', '', regex=True).astype(float)
```

### 5.4 Encoding Issues

```python
df = pd.read_csv('file.csv', encoding='utf-8')  # or 'latin-1', 'cp1252'
df['text'] = df['text'].str.encode('utf-8', errors='ignore').str.decode('utf-8')
```

## 6. Normalization and Standardization

For many algorithms (distance-based, gradient descent), scale features:

```python
from sklearn.preprocessing import StandardScaler, MinMaxScaler

scaler = StandardScaler()  # mean=0, std=1
df[['col1','col2']] = scaler.fit_transform(df[['col1','col2']])

minmax = MinMaxScaler()    # 0 to 1
df[['col1','col2']] = minmax.fit_transform(df[['col1','col2']])
```

- **Standardization**: for normally distributed data; sensitive to outliers.
- **Normalization**: for bounded data; preserves zero.
- **Robust scaling**: uses median/IQR; robust to outliers.

Tree-based models don't require scaling.

## 7. Text Cleaning

```python
import re
df['text'] = (df['text'].str.lower()
              .str.replace(r'[^a-z0-9\s]', '', regex=True)
              .str.replace(r'\s+', ' ', regex=True)
              .str.strip())
```

Further: stopword removal, stemming/lemmatization (NLTK, spaCy), TF-IDF vectorization.

## 8. Best Practices

- **Document everything**: log what was done, why, and impact.
- **Clean train/test consistently**: fit scalers/imputers on train only.
- **Check after cleaning**: visualize distributions before/after.
- **Preserve raw data**: keep original; cleaning is reversible via pipeline.
- **Automate**: build reusable cleaning pipelines (sklearn Pipeline, dbt tests).

## 9. Summary

Data cleaning transforms raw, messy data into analysis-ready form. Key tasks: handle missing values (deletion, imputation, indicators), detect and treat outliers, remove duplicates, fix inconsistent formats, convert types, and scale features. Each decision affects downstream results and must be justified. The principle "garbage in, garbage out" holds—no sophisticated model can compensate for poor data quality. Document cleaning steps, validate results, and automate where possible.

## Part II — Cleaning in Depth

### 10. Missing Data: A Formal Treatment

Section 2 named the three missingness mechanisms; here is the operational consequence of each.

**MCAR (Missing Completely at Random).** The probability that a value is missing is independent of both observed and unobserved data. Example: a sensor fails randomly. Under MCAR, deleting incomplete rows yields unbiased estimates — you lose efficiency (larger standard errors) but not validity. Listwise deletion is defensible.

**MAR (Missing at Random).** Missingness depends on *observed* data but not the missing value itself. Example: older customers are more likely to skip a survey question about technology usage; given age, the missingness is random. Under MAR, deletion can bias estimates if the observed covariates correlate with the outcome, but **imputation conditioned on the observed variables is unbiased**. This is why model-based methods (MICE, IterativeImputer, KNN) that use other columns outperform mean imputation.

**MNAR (Missing Not at Random).** Missingness depends on the unobserved value itself. Example: high-income individuals are less likely to report income; sick patients are less likely to show up for follow-up. Under MNAR, *no* standard method — deletion or imputation — is unbiased, because the missing values are systematically different from observed ones in a way the data cannot reveal. The only remedies are collecting more data, using external information, or sensitivity analysis (bounding the possible bias).

A diagnostic that helps distinguish these: compare the distribution of observed values across groups defined by missingness indicators. If `income` is missing more often for high `age`, check whether `income` differs by age among the non-missing — if yes, the mechanism may be MAR (age explains it); if the missingness still correlates with unobservables after conditioning, suspect MNAR.

### 11. Imputation Methods Compared

| Method | Assumption | Strengths | Weaknesses |
|---|---|---|---|
| Mean/median/mode | MCAR | Simple, fast | Ignores relationships; shrinks variance; biases correlations downward |
| KNN imputation | MAR | Uses local structure; preserves distributions | O(n²) or approximate; sensitive to feature scaling |
| MICE / IterativeImputer | MAR | Models each variable conditional on others; multiple imputation propagates uncertainty | Slower; needs careful convergence checking |
| Forward/back fill | Time series MAR | Natural for temporal gaps | Assumes continuity; fails on regime changes |
| Indicator + imputation | Any | Preserves "was missing" signal | Doubles features; may not help tree models |
| Model-based (e.g., regression) | MAR | Uses predictive relationships | Same as MICE but single imputation understates uncertainty |

**Single vs multiple imputation** is a subtle but important distinction. Single imputation (fill once) treats imputed values as real data, understating uncertainty and inflating confidence. Multiple imputation (MICE) produces several plausible completed datasets, analyzes each, and pools results — the statistically correct approach when uncertainty matters (e.g., publication-grade inference). For predictive modeling where only point predictions matter, single imputation is usually acceptable.

```python
from sklearn.impute import IterativeImputer
from sklearn.experimental import enable_iterative_imputer  # noqa

imp = IterativeImputer(max_iter=10, random_state=0)
X_imp = imp.fit_transform(df)  # fit on TRAIN only
```

### 12. Outlier Detection: Theory and Practice

**The IQR rule.** For a roughly symmetric distribution, the interquartile range $IQR = Q_3 - Q_1$ captures the middle 50% of data. The fences at $Q_1 - 1.5 \times IQR$ and $Q_3 + 1.5 \times IQR$ correspond approximately to the range expected under normality: for a normal distribution, $Q_1 \approx \mu - 0.674\sigma$ and $Q_3 \approx \mu + 0.674\sigma$, so $IQR \approx 1.349\sigma$ and the 1.5× fences sit at about $\mu \pm 2.7\sigma$ — flagging roughly the outer 0.7% of normal data. The 3× fences are more conservative (~$\mu \pm 4.7\sigma$).

**Z-score.** $(x - \mu)/\sigma$ measures distance in standard deviations. For normal data, $|z| > 3$ flags ~0.3% — but the mean and standard deviation themselves are sensitive to outliers, so one extreme value can mask others. Robust alternatives use median and MAD (median absolute deviation): $MAD = \text{median}(|x_i - \text{median}(x)|)$, with the robust z-score $0.6745 \times (x - \text{median}) / MAD$.

**Multivariate outliers.** Univariate methods miss points that are normal in each dimension but anomalous jointly (e.g., age=25, income=$5M). Methods: Mahalanobis distance (assumes elliptical distributions), Isolation Forest (tree-based, no distribution assumption), LOF (local outlier factor, density-based).

**When outliers are signal, not noise.** Fraud detection, rare disease diagnosis, and equipment failure prediction all *rely* on outliers. The decision to remove should be driven by whether the outlier represents a data error, a legitimate extreme, or the phenomenon of interest — not by its statistical unusualness alone.

### 13. Deduplication: Exact vs Fuzzy

Exact duplicates (`df.duplicated()`) are trivial but rare in real data. The harder problem is **entity deduplication**: the same real-world thing represented differently — "Jon Smith" vs "John Smith", "123 Main St." vs "123 Main Street", "+1-555-123-4567" vs "5551234567".

Fuzzy matching uses string similarity metrics:

- **Levenshtein distance**: minimum edits (insert/delete/substitute) to transform one string into another. "Smith"→"Smyth" = 1.
- **Jaro-Winkler**: rewards matching characters and common prefixes; better for names.
- **Token-based**: Jaccard or cosine on word sets handles word-order differences.

```python
from rapidfuzz import fuzz, process

# Find close matches for each name against a canonical list
canonical = ["John Smith", "Jane Doe", "Robert Johnson"]
for name in df["customer_name"]:
    match = process.extractOne(name, canonical, scorer=fuzz.token_sort_ratio)
    if match[1] >= 90:
        df.loc[df["customer_name"] == name, "canonical_name"] = match[0]
```

Threshold choice is a precision–recall trade-off: a high threshold (≥95) catches only near-identical strings (few false merges, many missed duplicates); a low threshold (≥80) merges aggressively (many false merges — "John Smith" and "Jon Smyth" might be different people). Always review a sample of proposed merges before applying at scale.

### 14. A Worked Cleaning Pipeline

Consider a messy e-commerce orders extract:

```python
import pandas as pd
import numpy as np

df = pd.read_csv("orders_raw.csv", encoding="utf-8", parse_dates=["order_date"])

# 1. Standardize column names and dtypes
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce", utc=True)

# 2. Remove exact duplicates
df = df.drop_duplicates(subset=["order_id", "customer_id", "order_date"], keep="first")

# 3. Fix categorical inconsistencies
df["status"] = (df["status"].str.strip().str.lower()
               .replace({"complete": "completed", "canceled": "cancelled"}))

# 4. Parse currency strings to numeric
df["amount"] = (df["amount"].astype(str)
                .str.replace(r"[$,]", "", regex=True)
                .replace("", np.nan)
                .astype(float))

# 5. Handle missing values with documented rationale
#    - amount: impute with median (MAR; amount correlates with category)
#    - customer_id: drop rows (cannot impute an identifier)
#    - notes: fill with "" (free text, not used in modeling)
df["amount"] = df.groupby("category")["amount"].transform(
    lambda s: s.fillna(s.median()))
df = df.dropna(subset=["customer_id"])
df["notes"] = df["notes"].fillna("")

# 6. Flag and treat outliers
df["amount_missing"] = df["amount"].isna()  # preserved before imputation in real code
df.loc[df["amount"] < 0, "amount"] = np.nan  # negative amounts are errors
df["amount"] = df["amount"].clip(
    lower=df["amount"].quantile(0.001),
    upper=df["amount"].quantile(0.999))

# 7. Add derived indicator for downstream use
df["is_rush"] = df["shipping_method"].str.contains("express|overnight", case=False, na=False)

# 8. Validate
assert df["amount"].notna().all(), "amount still has nulls"
assert df["order_date"].notna().all(), "order_date has nulls"
assert df["amount"].between(0, df["amount"].quantile(0.9999) * 1.1).all()
```

Every step logs what was done and why — the cleaning decisions are as important as the cleaning itself.

### 15. Text Cleaning at Scale

Section 7 introduced basic text cleaning. For NLP-oriented pipelines, additional steps matter:

- **Unicode normalization**: `unicodedata.normalize("NFKC", text)` handles composed vs decomposed characters (é vs e + combining accent).
- **HTML/markup removal**: strip tags with `BeautifulSoup.get_text()` or regex before tokenizing.
- **Tokenization choices**: whitespace splitting fails on "don't" and hyphenated words; use a real tokenizer (spaCy, NLTK, or transformer tokenizers).
- **Stemming vs lemmatization**: stemming chops suffixes crudely ("running"→"run", "runner"→"runner"); lemmatization uses vocabulary and POS to get dictionary forms ("better"→"good"). Lemmatization is more accurate but slower.
- **Stopword removal**: removes high-frequency low-information words. Often skipped for modern embeddings/transformers, which learn their own representations.

### 16. Validation and Data Quality Checks

Cleaning is not complete until the output is validated. A checklist of checks that catch most problems:

- **Null rates**: per column, vs expected thresholds. A column that was 2% null suddenly at 40% signals an upstream change.
- **Uniqueness**: primary keys and natural keys should be unique; duplicates indicate join explosions or upstream retries.
- **Ranges**: numeric columns within plausible bounds (ages 0–120, percentages 0–100); flag violations before they propagate.
- **Referential integrity**: foreign keys resolve to existing primary keys; orphaned records indicate broken joins or deletes.
- **Distribution stability**: compare cleaned output distributions to a reference period; a shifted mean or variance may reflect a real change or a cleaning bug.
- **Cross-column consistency**: `end_date >= start_date`, `quantity * unit_price ≈ total` (within tolerance), categorical values drawn from known domains.

These checks belong in the pipeline, not just in ad-hoc notebooks. Encoding them as tests (Great Expectations, dbt tests, or simple assertions) means every run is validated automatically, and failures alert before bad data reaches downstream consumers.

### 17. Common Cleaning Pitfalls

- **Leakage through preprocessing**: fitting scalers, imputers, or encoders on the full dataset before splitting leaks test information into training. Always fit on train, transform both.
- **Cleaning train and test differently**: applying different rules to train vs test breaks comparability. The same pipeline must process both.
- **Silent coercion**: `pd.to_datetime(errors="coerce")` turns unparseable dates into NaT — which then looks like "missing data" rather than "bad format." Count coercions explicitly.
- **Over-cleaning**: removing "outliers" that are actually the signal (rare diseases, fraud). Cleaning should remove errors, not inconvenient truth.
- **Ignoring timezone**: mixing naive and aware timestamps, or treating all times as UTC when they're local, shifts aggregates by hours.
- **String matching without normalization**: comparing "USA", "usa", "U.S.A." as distinct categories fragments the data. Normalize before grouping.

### 18. Cleaning in Production: From Notebook to Pipeline

The worked pipeline in Section 14 assumes a single CSV on a laptop. Production cleaning runs inside orchestrated pipelines where the same rules must handle bad upstream data without corrupting downstream consumers. The translation involves:

- **Schema enforcement on read**: declare expected columns, types, and nullability; fail fast rather than producing a malformed DataFrame.
- **Quarantine bad records**: route rows that fail validation to a dead-letter table for inspection rather than dropping them silently or crashing the job.
- **Idempotent transforms**: cleaning must be safe to re-run — `fillna`, `clip`, and `replace` are naturally idempotent; appending or accumulating operations are not.
- **Versioned rules**: cleaning logic changes over time (a new category mapping, a new outlier threshold). Version the rules so historical data can be re-cleaned consistently.

The discipline that separates professional cleaning from ad-hoc wrangling is treating cleaning decisions as **reviewable artifacts**: documented, tested, versioned, and reversible.

### 19. Data Profiling Before Cleaning

Cleaning decisions should be driven by evidence, not guesswork. **Data profiling** — computing summary statistics before touching the data — reveals what needs cleaning:

- **Completeness**: null counts and rates per column; identify columns that are mostly empty.
- **Uniqueness**: distinct counts vs row counts; detect identifier columns and accidental duplicates.
- **Distributions**: histograms for numerics, frequency tables for categoricals; reveal skew, multimodality, and impossible values.
- **Patterns**: regex-based profiling of string columns to detect format inconsistencies (dates in multiple formats, mixed phone number patterns).
- **Correlations**: which columns move together; informs imputation strategy.
- **Cardinality**: number of distinct values per categorical; flags one-hot explosion risk and high-cardinality text fields.

Tools: pandas `.describe()`, `value_counts()`, custom profiling scripts, or dedicated tools (Great Expectations, ydata-profiling). Profiling output should be documented alongside cleaning decisions — it is the evidence base for why a particular cleaning rule was applied.

### 20. Handling Special Data Types

Cleaning extends beyond numeric and text columns:

- **Dates and times**: parse once, store as proper datetime types, never as strings. Normalize timezones explicitly — store UTC internally, convert at presentation. Watch for fiscal calendars, business-day adjustments, and daylight-saving gaps.
- **Geographic data**: standardize to a canonical format (ISO country codes, WGS84 coordinates). "Springfield" exists in dozens of states; postal codes are more reliable than city names.
- **Identifiers**: treat IDs as opaque strings, never as numbers — leading zeros matter ("007" ≠ 7). Preserve them exactly; don't "clean" them.
- **Monetary values**: store as integers in the smallest unit (cents) or DECIMAL, never float — floating-point rounding corrupts financial calculations.
- **Booleans**: normalize "yes/no", "Y/N", "true/false", "1/0", "T/F" to a single representation; watch for NULL vs False distinction.

### 21. Exercises

1. **Missingness diagnosis.** Given a dataset where `income` is missing for 30% of records, describe how you'd test whether the mechanism is MCAR, MAR, or MNAR. What analyses would you run?
2. **Imputation comparison.** On a dataset with synthetic missingness (randomly blank 20% of a column), compare mean imputation, KNN imputation, and MICE. Which preserves the variance best? Why does it matter?
3. **Outlier judgment.** A dataset of hospital stays shows a length-of-stay value of 400 days. Describe three hypotheses for this value and how you'd investigate each before deciding to clip, keep, or remove it.
4. **Deduplication threshold.** Using the customer names above, compute Jaro-Winkler similarities for a sample of pairs and choose a threshold. What precision/recall trade-off did you accept?
5. **Pipeline reproducibility.** Convert the worked pipeline in Section 14 into a scikit-learn `Pipeline` with `ColumnTransformer`. Why does this matter for train/test consistency?

### 22. Further Reading

- Osborne, *Best Practices in Data Cleaning* — comprehensive, practice-oriented.
- van Buuren, *Flexible Imputation of Missing Data* — the statistical treatment of MICE.
- Wickham, *Tidy Data* (JSS 2014) — the tidy-data principles that underlie cleaning.
- McKinney, *Python for Data Analysis* — pandas idioms for cleaning workflows.
