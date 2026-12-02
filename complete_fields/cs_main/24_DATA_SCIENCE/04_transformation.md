---
id: dsci-04-transformation
title: "Data Transformation and Reshaping"
domain: data-science
subdomain: data-engineering
description: "Transforming data into analysis-ready form: reshaping (pivot, melt, transpose), aggregation and summarization, joining and merging datasets, feature derivation, binning and discretization, encoding categorical variables, and text vectorization. Covers pandas workflows and SQL-based transformations."
abstract: "This treatise covers data transformation—the process of reshaping raw data into forms suitable for analysis. It covers restructuring operations: pivot tables (wide to long), melt/unpivot (long to wide), transpose, stack/unstack, and split-apply-combine patterns. It covers aggregation and summarization (groupby, rolling windows, window functions). It covers combining datasets: joins (inner, left, right, full, anti), unions, concatenation, and handling key mismatches. It covers feature derivation (ratios, differences, interactions, date/time features, binning/discretization) and encoding categorical variables (one-hot, label, target, ordinal encoding). It covers text vectorization (bag-of-words, TF-IDF). It provides pandas and SQL examples throughout."
keywords: [data transformation, reshaping, pivot, melt, groupby, joins, encoding, feature engineering]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Pandas documentation — reshaping and pivoting"
  - "Wickham — 'Tidy Data', Journal of Statistical Software 2014"
  - "scikit-learn preprocessing documentation"
evidence_class: widely_accepted_practice
related: [dsci-03-cleaning, dsci-06-modeling, dsci-13-feature-engineering]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/04_transformation.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Transformation and Reshaping

## 1. Why Transform

Raw data rarely matches the shape analysis requires. Transformation reshapes data: pivoting from wide to long, aggregating detail to summary, joining related datasets, deriving new features. The goal is **tidy data** (Wickham 2014): each variable a column, each observation a row, each value a cell.

## 2. Reshaping

### 2.1 Wide to Long (Melt/Unpivot)

```python
# Wide: one row per entity, columns per time period
df_wide = pd.DataFrame({
    'country': ['US', 'UK'],
    '2020': [100, 80],
    '2021': [120, 90],
    '2022': [150, 100]
})

# Long: one row per entity-period
df_long = df_wide.melt(id_vars=['country'], var_name='year', value_name='sales')
```

### 2.2 Long to Wide (Pivot)

```python
df_pivot = df_long.pivot(index='country', columns='year', values='sales')
```

### 2.3 Pivot Tables (Aggregation)

```python
pivot = df.pivot_table(
    index='category',
    columns='region',
    values='sales',
    aggfunc='sum',
    fill_value=0
)
```

### 2.4 Stack and Unstack

```python
df_stacked = df.stack()    # columns → index level
df_unstacked = df.unstack() # index level → columns
```

### 2.5 Transpose

```python
df.T  # swap rows and columns
```

## 3. Aggregation and Summarization

### 3.1 GroupBy

```python
df.groupby('category').agg({
    'sales': ['sum', 'mean', 'count'],
    'profit': 'sum'
})
```

### 3.2 Rolling and Expanding Windows

```python
df['rolling_mean'] = df['sales'].rolling(window=7).mean()
df['expanding_sum'] = df['sales'].expanding().sum()
```

### 3.3 SQL Equivalents

```sql
SELECT category, SUM(sales), AVG(sales), COUNT(*)
FROM orders
GROUP BY category;

SELECT date_trunc('month', order_date) AS month, SUM(amount)
FROM orders
GROUP BY month
ORDER BY month;
```

## 4. Joining and Merging

### 4.1 Join Types

```python
df1.merge(df2, on='key', how='inner')   # matching rows only
df1.merge(df2, on='key', how='left')    # all df1 + matches
df1.merge(df2, on='key', how='right')   # all df2 + matches
df1.merge(df2, on='key', how='outer')   # all rows both
df1.merge(df2, on='key', how='anti')    # df1 rows not in df2 (pandas 1.4+)
```

### 4.2 Join Keys and Validation

- **Check key uniqueness**: `df1['key'].is_unique`.
- **Validate match rates**: what % of rows matched?
- **Handle many-to-many**: can explode row counts; check cardinality.
- **Suffixes**: `suffixes=('_x','_y')` for overlapping columns.

### 4.3 Union/Concatenation

```python
pd.concat([df1, df2], axis=0)  # stack rows
pd.concat([df1, df2], axis=1)  # side by side
```

## 5. Feature Derivation

### 5.1 Arithmetic Features

```python
df['profit_margin'] = df['profit'] / df['revenue']
df['revenue_per_customer'] = df['revenue'] / df['customers']
df['days_since_signup'] = (pd.Timestamp.now() - df['signup_date']).dt.days
```

### 5.2 Date/Time Features

```python
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['dayofweek'] = df['date'].dt.dayofweek
df['is_weekend'] = df['date'].dt.dayofweek >= 5
df['hour'] = df['timestamp'].dt.hour
```

### 5.3 Binning/Discretization

```python
df['age_group'] = pd.cut(df['age'], bins=[0,18,35,50,65,100],
                         labels=['0-17','18-34','35-49','50-64','65+'])
df['income_quintile'] = pd.qcut(df['income'], q=5, labels=False)
```

### 5.4 Text Features

```python
df['text_length'] = df['text'].str.len()
df['word_count'] = df['text'].str.split().str.len()
df['has_keyword'] = df['text'].str.contains('keyword', case=False)
```

## 6. Encoding Categorical Variables

### 6.1 One-Hot Encoding

```python
pd.get_dummies(df, columns=['category'], drop_first=True)
# sklearn
from sklearn.preprocessing import OneHotEncoder
ohe = OneHotEncoder(handle_unknown='ignore')
df_encoded = ohe.fit_transform(df[['category']])
```

Best for low cardinality (<~50 categories); creates sparse features.

### 6.2 Label/Ordinal Encoding

```python
from sklearn.preprocessing import LabelEncoder, OrdinalEncoder
le = LabelEncoder()
df['category_encoded'] = le.fit_transform(df['category'])
```

Best for tree models; ordinal for ordered categories.

### 6.3 Target Encoding

Replace category with mean target value; powerful but risk of overfitting—use CV-based encoding.

### 6.4 Frequency Encoding

Replace category with its frequency; handles high cardinality.

## 7. Text Vectorization

```python
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer

tfidf = TfidfVectorizer(max_features=1000, ngram_range=(1,2))
X = tfidf.fit_transform(df['text'])

bow = CountVectorizer()
X = bow.fit_transform(df['text'])
```

- **Bag-of-words**: term frequencies.
- **TF-IDF**: term frequency × inverse document frequency; downweights common terms.
- **N-grams**: capture word sequences ("machine learning").

## 8. SQL-Based Transformations

```sql
-- Pivot
SELECT category,
       SUM(CASE WHEN year=2020 THEN sales END) AS sales_2020,
       SUM(CASE WHEN year=2021 THEN sales END) AS sales_2021
FROM orders GROUP BY category;

-- Window functions
SELECT customer_id, order_date, amount,
       SUM(amount) OVER (PARTITION BY customer_id ORDER BY order_date
                         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM orders;
```

## 9. Best Practices

- **Document transformations**: reproducible pipelines.
- **Fit on train only**: prevent leakage in preprocessing.
- **Check cardinality**: one-hot explosion for high-cardinality features.
- **Preserve raw data**: transformations are reversible via pipeline.
- **Validate joins**: check match rates, row counts.

## 10. Summary

Data transformation reshapes raw data into analysis-ready form: pivoting, melting, aggregating, joining, deriving features, and encoding categoricals. The tidy data principle guides restructuring; pandas and SQL provide the tools. Feature derivation creates predictive signals; encoding makes categoricals usable by algorithms. Transformations are where domain knowledge meets data—good features often matter more than model choice.

## Part II — Transformation in Depth

### 11. Tidy Data: The Formal Principle

Wickham's tidy data framework (2014) defines three rules:

1. Each **variable** forms a column.
2. Each **observation** forms a row.
3. Each **value** forms a cell.

A dataset is "messy" (untidy) when it violates these rules. The canonical example is a table where each column is a different measurement instrument:

| Name | Treatment A | Treatment B | Treatment C |
|---|---|---|---|
| Alice | 5 | 3 | 8 |
| Bob | 7 | 4 | 6 |

Here `treatment` is stored as column names rather than as a variable — the table is wide. Tidy form:

| Name | Treatment | Score |
|---|---|---|
| Alice | A | 5 |
| Alice | B | 3 |
| Alice | C | 8 |
| Bob | A | 7 |
| Bob | B | 4 |
| Bob | C | 6 |

Tidy data is not an aesthetic preference — it is what makes a single analysis tool (one `groupby`, one regression call, one visualization) work uniformly across datasets. Most of pandas' reshaping verbs exist to convert untidy data into tidy form.

The second tidy rule also implies a practical constraint: **each row should represent exactly one observation at a consistent grain**. A table mixing order-level rows and customer-level rows is untidy because the grain is inconsistent; aggregation or splitting is required before analysis.

### 12. Reshaping Mechanics

#### 12.1 melt vs pivot_table

`melt` (unpivot) and `pivot_table` are inverse operations but serve different purposes. `melt` converts selected columns into rows without aggregation — it preserves every value. `pivot_table` reshapes *and aggregates* — duplicate `(index, column)` pairs are combined via `aggfunc` (default `mean`).

```python
# melt: wide → long, no aggregation
df_long = df_wide.melt(id_vars=["country"], var_name="year", value_name="sales")

# pivot_table: long → wide WITH aggregation
df_pivot = df_long.pivot_table(
    index="country", columns="year", values="sales",
    aggfunc="sum", fill_value=0, margins=True  # margins adds row/col totals
)
```

`pivot` (no `_table`) requires unique index/column pairs and errors on duplicates; `pivot_table` handles duplicates via aggregation. Use `pivot` when uniqueness is guaranteed and you want to catch violations loudly.

#### 12.2 Stack/unstack vs melt/pivot

`stack`/`unstack` operate on index levels rather than columns — useful for multi-index DataFrames. For flat DataFrames, `melt`/`pivot_table` are clearer. A mental shortcut: **melt/pivot_table work on named columns; stack/unstack work on index levels**.

#### 12.3 The Split-Apply-Combine Pattern

`groupby().apply()` and its relatives implement Wickham's split-apply-combine: split data by a key, apply a function to each group, combine results. Beyond simple aggregation:

```python
# Normalize each group's sales to its own mean (within-group z-score)
df["sales_z"] = df.groupby("store")["sales"].transform(
    lambda s: (s - s.mean()) / s.std()
)
```

`transform` returns same-shaped output aligned to original index — essential for adding group-level features back to row-level data without losing rows.

### 13. Window Functions in SQL

Section 8 introduced a running total; the general mechanism deserves formal treatment. Window functions compute across a set of rows related to the current row **without collapsing them** (unlike `GROUP BY`).

```sql
SELECT
  order_id, customer_id, order_date, amount,
  SUM(amount) OVER (
    PARTITION BY customer_id
    ORDER BY order_date
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
  ) AS running_total,
  AVG(amount) OVER (
    PARTITION BY customer_id
    ORDER BY order_date
    ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
  ) AS moving_avg_3,
  RANK() OVER (PARTITION BY region ORDER BY amount DESC) AS region_rank
FROM orders;
```

Three components: `PARTITION BY` defines groups (like `GROUP BY` but non-collapsing), `ORDER BY` defines ordering within groups, and the frame clause (`ROWS BETWEEN ...`) defines which rows in the window contribute. Frame options: `RANGE` (value-based) vs `ROWS` (position-based); `UNBOUNDED PRECEDING/FOLLOWING`, `CURRENT ROW`, `N PRECEDING/FOLLOWING`.

Window functions are the SQL equivalent of pandas `groupby().rolling()` / `groupby().transform()` — reach for them when the computation must stay in the database (large data that shouldn't be extracted just for a feature).

### 14. Joins: Formal Semantics

A join combines two relations on a predicate. The standard inner join is a **natural selection** over the Cartesian product:

$$R \bowtie_{R.a = S.b} S = \{ (r, s) \mid r \in R,\ s \in S,\ r.a = s.b \}$$

Outer joins extend this to preserve unmatched rows with NULLs on the absent side. The practical dangers:

- **Row explosion**: if the join key is not unique on one side, each left row matches multiple right rows — the output is larger than either input. Always check cardinality before merging: `df[key].is_unique` or `df[key].value_counts().max()`.
- **Column collisions**: overlapping non-key column names get suffixed (`_x`, `_y`). Rename beforehand if the suffixes are ambiguous.
- **NULL keys never match**: rows with NULL join keys are excluded from inner joins and produce NULL-extended rows in outer joins — a frequent source of "missing" data that isn't actually missing.
- **Asymmetric null semantics**: `left` join keeps all left rows; `right` keeps all right rows; `full outer` keeps all of both. `anti` joins (left rows with no match) are the set-difference operation — useful for "customers who never ordered."

```python
# Anti-join: customers with no orders
no_orders = customers.merge(orders[["customer_id"]].drop_duplicates(),
                            on="customer_id", how="left", indicator=True)
no_orders = no_orders[no_orders["_merge"] == "left_only"]
```

### 15. Encoding Categorical Variables: Decision Framework

The Section 6 summary compresses a real decision problem. The right encoding depends on the algorithm, cardinality, and whether order matters:

| Encoding | When to use | Avoid when |
|---|---|---|
| One-hot | Low cardinality (<~50); linear models, neural nets | High cardinality (dimension explosion); tree models (wasteful) |
| Ordinal | Categories have natural order (education level, rating) | Unordered categories (imposes false ordering) |
| Label | Tree-based models only | Linear models (imposes arbitrary numeric order) |
| Target | High cardinality; enough data per category | Small data (overfitting); must use out-of-fold encoding to avoid leakage |
| Frequency | High cardinality; ordinal relationship with frequency is meaningful | When frequency itself is the signal you want to model separately |
| Embedding | Very high cardinality; deep learning | Traditional ML (no infrastructure for embeddings) |

**Target encoding** deserves care: replacing each category with the mean target is powerful but leaks the target into features if computed naively. The correct approach uses **K-fold cross-fitting** — compute each row's encoded value from a model trained on the other folds — so a row's own label never influences its feature.

```python
from sklearn.model_selection import KFold

def target_encode_cv(df, cat_col, target_col, n_splits=5, smoothing=10):
    df = df.copy()
    df["_enc"] = np.nan
    global_mean = df[target_col].mean()
    for tr_idx, va_idx in KFold(n_splits).split(df):
        tr, va = df.iloc[tr_idx], df.iloc[va_idx]
        stats = tr.groupby(cat_col)[target_col].agg(["mean", "count"])
        # Bayesian smoothing: shrink small groups toward global mean
        smoothed = (stats["mean"] * stats["count"] + global_mean * smoothing) / (stats["count"] + smoothing)
        df.loc[va.index, "_enc"] = va[cat_col].map(smoothed).fillna(global_mean)
    return df["_enc"]
```

### 16. Text Vectorization: From BoW to Embeddings

Section 7 covered BoW and TF-IDF. The progression of text representations:

- **Bag-of-words / TF-IDF**: sparse, high-dimensional, ignores word order and semantics. Fast, interpretable, works well for traditional ML on short texts.
- **Word embeddings** (Word2Vec, GloVe): dense vectors capturing semantic similarity — "king" − "man" + "woman" ≈ "queen". Fixed vocabulary; can't handle unseen words.
- **Contextual embeddings** (BERT, transformer models): representations depend on surrounding context; state of the art for most NLP tasks but computationally expensive.
- **TF-IDF variants**: BM25 (used in search engines) improves on TF-IDF by saturating term frequency and normalizing by document length.

For most tabular ML tasks, TF-IDF with `max_features` capping and `ngram_range=(1,2)` is the pragmatic default; reserve embeddings for tasks where semantic nuance matters (sentiment, similarity, classification of short texts).

### 17. Feature Derivation: Domain Knowledge in Action

The arithmetic features in Section 5.1 are templates; the real skill is knowing which ratios, differences, and interactions carry signal:

- **Ratios normalize for scale**: `revenue / population` compares regions fairly; `clicks / impressions` is a rate.
- **Differences capture change**: `sales_today - sales_yesterday`, `balance - balance_30d_ago`.
- **Interactions capture synergies**: `price * discount`, `age * income` — effects that only appear in combination.
- **Lag features** capture temporal dependence: `sales_lag_7` predicts today's sales from last week's.
- **Rolling statistics** smooth noise: `rolling_mean_7`, `rolling_std_30`.
- **Cyclical encoding** for periodic features: hour-of-day as `sin(2π·hour/24)`, `cos(2π·hour/24)` preserves the wrap-around (23:00 is close to 00:00, not far).

```python
# Cyclical time encoding — avoids the artificial discontinuity at midnight
df["hour_sin"] = np.sin(2 * np.pi * df["hour"] / 24)
df["hour_cos"] = np.cos(2 * np.pi * df["hour"] / 24)
df["dow_sin"] = np.sin(2 * np.pi * df["dayofweek"] / 7)
df["dow_cos"] = np.cos(2 * np.pi * df["dayofweek"] / 7)
```

### 18. Transformation Performance and Scale

The pandas idioms in this treatise assume data fits in memory. When it doesn't, the same logical transformations must be expressed in distributed frameworks:

- **Spark DataFrames**: `groupBy().agg()`, `join()`, `pivot()` mirror pandas but execute across a cluster. The API is similar but not identical — `pivot_table` has no direct equivalent; use `groupBy` + `pivot`.
- **SQL pushdown**: many transformations are more efficient expressed in SQL and executed in the warehouse rather than extracted to pandas. The rule of thumb: transform as close to the data as possible.
- **Incremental vs full recompute**: for slowly changing dimensions and large fact tables, recomputing everything each run is wasteful. Incremental transforms process only new/changed partitions.

The choice of tool is less important than the discipline: transformations should be **declarative** (what to compute, not how), **idempotent** (safe to re-run), and **tested** (output matches expected shape and values).

### 19. Worked Example: Sales Analytics Transformation

A realistic transformation chain combining reshaping, aggregation, and encoding:

```python
import pandas as pd
import numpy as np

# Raw: one row per order line
orders = pd.read_csv("orders.csv", parse_dates=["order_date"])
customers = pd.read_csv("customers.csv")
products = pd.read_csv("products.csv")

# Join to enrich
orders = orders.merge(customers, on="customer_id", how="left")
orders = orders.merge(products, on="product_id", how="left")

# Derive time features
orders["order_month"] = orders["order_date"].dt.to_period("M")
orders["order_quarter"] = orders["order_date"].dt.to_period("Q")
orders["days_since_order"] = (pd.Timestamp.now(tz="UTC") - orders["order_date"]).dt.days

# Aggregate to monthly sales by category and region
monthly = orders.groupby(["order_month", "category", "region"]).agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "nunique"),
    avg_order_value=("revenue", "mean"),
    unique_customers=("customer_id", "nunique"),
).reset_index()

# Pivot to wide for reporting
pivot = monthly.pivot_table(
    index=["order_month", "region"],
    columns="category",
    values="total_revenue",
    aggfunc="sum",
    fill_value=0
)

# Encode region for modeling (one-hot, drop first to avoid collinearity)
region_encoded = pd.get_dummies(monthly["region"], prefix="region", drop_first=True)
model_df = pd.concat([monthly.drop(columns=["region"]), region_encoded], axis=1)
```

This chain embodies the transformation philosophy: raw rows → enriched rows → aggregated summaries → model-ready features, each step explicit and documented.

### 20. Transformation Anti-patterns

- **Transforming before understanding**: reshaping data before profiling it leads to wasted effort and missed insights. Profile first, transform second.
- **Joining on non-unique keys**: silently multiplies rows; always validate cardinality.
- **Encoding leakage**: fitting encoders or scalers on full data before splitting; use pipelines and cross-fitting.
- **Losing provenance**: transformations that discard the raw data or don't document the logic make debugging and re-running impossible.
- **Over-aggregation**: collapsing detail too early destroys information needed for later analysis; aggregate as late as possible.
- **Timezone-naive dates**: mixing timezones or treating all times as local shifts aggregates by hours.

### 21. Choosing the Right Tool

The same logical transformation can be expressed in pandas, SQL, Spark, or dbt. Selection criteria:

- **Data size**: pandas for <~1GB in memory; Spark/SQL for larger.
- **Latency**: interactive exploration favors pandas; scheduled pipelines favor SQL/Spark.
- **Team skills**: SQL is more widely understood than pandas; dbt adds versioning and testing.
- **Ecosystem**: transformations in the warehouse avoid data movement; transformations in Python offer more flexibility.

There is no universally correct choice — the best transformation is the one that is correct, documented, and maintainable by the team that owns it.

### 22. Exercises

1. **Tidy data audit.** Take a real dataset (e.g., a pivot table export) and identify which tidy rule it violates. Rewrite it in tidy form and show the transformation.
2. **Join cardinality.** Given `orders` and `customers`, write code to detect whether the join is one-to-many, many-to-many, or one-to-one. What happens to the row count in each case?
3. **Encoding choice.** For a `country` column with 200 categories predicting customer churn, compare one-hot, target encoding (with cross-fitting), and frequency encoding. Which would you choose and why?
4. **Window function.** Write a SQL query computing each customer's order total as a percentage of their all-time total, using a window function.
5. **Feature engineering.** For a ride-sharing dataset (pickup time, pickup location, fare, tip), propose five derived features and justify each.

### 22. Further Reading

- Wickham, *Tidy Data* (JSS 2014) and *R for Data Science* — the canonical tidy-data references.
- McKinney, *Python for Data Analysis* — pandas reshaping and merging in depth.
- Kimball & Ross, *The Data Warehouse Toolkit* — dimensional modeling context for transformations.
- scikit-learn documentation on preprocessing — encoding and vectorization references.

## Closing Checklist

Sound transformation practice ensures:

- [ ] Data is profiled before transformation; decisions are evidence-based.
- [ ] Reshaping follows tidy-data principles: one variable per column, one observation per row.
- [ ] Joins validate cardinality; row explosions and NULL-key drops are checked.
- [ ] Aggregations preserve the grain needed for downstream analysis; detail is not lost prematurely.
- [ ] Encodings match the algorithm (one-hot for linear, label for trees) and avoid leakage (cross-fitted target encoding).
- [ ] Feature derivation uses domain knowledge: ratios, lags, rolling stats, cyclical encodings.
- [ ] Transformations are idempotent, documented, and tested on realistic data.
- [ ] Train/test splits happen before any fitting; preprocessing never leaks.

Transformation is where raw data becomes analytical fuel. The quality of features derived here often determines model performance more than algorithm choice — invest in getting it right.
