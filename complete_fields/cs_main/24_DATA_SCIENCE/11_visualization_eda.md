---
id: dsci-11-visualization
title: "Data Visualization and Exploratory Data Analysis"
domain: data-science
subdomain: analysis
description: "Exploratory data analysis (EDA) and data visualization: principles of effective visual communication, chart types for different data and questions, Python visualization libraries (matplotlib, seaborn, plotly), BI tools (Tableau, Power BI), and the role of visualization in discovering patterns, communicating findings, and driving decisions."
abstract: "This treatise covers exploratory data analysis (EDA) and data visualization. It presents the EDA workflow: understanding distributions, relationships, anomalies, and patterns through statistical summaries and visual inspection before modeling. It covers visualization principles: choosing the right chart for the data and question (bar for comparison, line for trend, scatter for relationship, histogram for distribution, heatmap for correlation), the grammar of graphics, color and perception, and avoiding misleading visualizations. It surveys tools: matplotlib/seaborn/plotly for Python, ggplot2 for R, Tableau/Power BI/Looker for BI, and D3.js for custom. It addresses dashboard design, storytelling with data, and accessibility."
keywords: [EDA, data visualization, matplotlib, seaborn, plotly, Tableau, exploratory analysis, charts]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Tukey — 'Exploratory Data Analysis', 1977"
  - "Wickham — 'ggplot2'; Few — 'Show Me the Numbers'"
  - "matplotlib, seaborn, plotly documentation"
evidence_class: widely_accepted_practice
related: [dsci-01-foundations, dsci-03-cleaning, dsci-12-statistics]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/11_visualization_eda.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Visualization and Exploratory Data Analysis

## 1. Exploratory Data Analysis (EDA)

EDA is the process of investigating data through statistics and visualization to understand its structure, patterns, anomalies, and relationships—**before** modeling. Coined by John Tukey (1977), it's the "detective work" of data science.

### 1.1 EDA Questions

- What do the distributions look like? (normal, skewed, bimodal)
- Are there outliers or anomalies?
- How do variables relate to each other?
- What's missing or inconsistent?
- Are there obvious patterns or trends?

### 1.2 EDA Workflow

1. **Understand the data**: shape, types, columns, sample rows.
2. **Univariate analysis**: distribution of each variable.
3. **Bivariate analysis**: relationships between pairs.
4. **Multivariate analysis**: patterns across multiple variables.
5. **Missing data**: where and how much.
6. **Document findings**: hypotheses for modeling.

## 2. Visualization Principles

### 2.1 Choose the Right Chart

| Question | Chart |
|---|---|
| Compare categories | Bar chart, grouped/stacked bar |
| Trend over time | Line chart, area chart |
| Distribution | Histogram, box plot, violin plot |
| Relationship between two variables | Scatter plot, bubble chart |
| Correlation matrix | Heatmap |
| Part-to-whole | Pie (limited), stacked bar, treemap |
| Geographic | Choropleth map |
| Flow/process | Sankey diagram, funnel |

### 2.2 Perception and Design

- **Position** is the most accurate visual encoding; length second; color/area less accurate.
- **Color**: use for categories (qualitative) or magnitude (sequential); avoid rainbow colormaps; ensure colorblind-safe palettes.
- **Labels**: always label axes, units, titles; direct labeling beats legends.
- **Scale**: start bar charts at zero; be careful with truncated axes.
- **Simplicity**: remove chartjunk (3D effects, excessive gridlines).

### 2.3 Avoiding Misleading Visualizations

- Don't truncate axes without indication.
- Don't use 3D charts for 2D data.
- Don't use pie charts for many categories or similar values.
- Don't cherry-pick time ranges.
- Show uncertainty (error bars, confidence intervals).

## 3. Python Visualization

### 3.1 matplotlib

Low-level, full control:

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10,6))
ax.hist(df['age'], bins=30, edgecolor='black')
ax.set_xlabel('Age')
ax.set_ylabel('Count')
ax.set_title('Age Distribution')
plt.show()
```

### 3.2 seaborn

Statistical visualization on top of matplotlib:

```python
import seaborn as sns

sns.histplot(data=df, x='age', hue='gender', kde=True)
sns.boxplot(data=df, x='category', y='sales')
sns.scatterplot(data=df, x='feature1', y='feature2', hue='target')
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
sns.pairplot(df, hue='target')
```

### 3.3 plotly

Interactive visualizations:

```python
import plotly.express as px

fig = px.scatter(df, x='feature1', y='feature2', color='category',
                 hover_data=['name'], trendline='ols')
fig.show()
```

### 3.4 Other Libraries

- **altair**: declarative grammar of graphics.
- **bokeh**: interactive for large datasets.
- **pygal**: SVG charts.
- **matplotlib + Jupyter**: standard for notebooks.

## 4. BI Tools

For dashboards and self-service analytics:

- **Tableau**: drag-and-drop; powerful; expensive.
- **Power BI**: Microsoft; Azure integration; affordable.
- **Looker**: Google; SQL-based modeling (LookML).
- **Metabase**: open-source; simple.
- **Superset**: open-source; Airbnb-originated; SQL-first.
- **Grafana**: metrics/observability dashboards.

BI tools connect to warehouses, provide drag-drop exploration, scheduled reports, and embedded analytics.

## 5. Dashboard Design

- **Audience**: executives need KPIs; analysts need detail.
- **Layout**: most important metrics top-left; consistent placement.
- **Interactivity**: filters, drill-down, time range selectors.
- **Refresh**: real-time vs scheduled.
- **Alerting**: thresholds trigger notifications.

## 6. Storytelling with Data

Effective visualization tells a story:

1. **Context**: what question are we answering?
2. **Evidence**: charts that support the answer.
3. **Narrative**: guide the viewer through the insight.
4. **Action**: what should be done?

Example: not just "sales dropped" but "sales dropped 15% in Q3 driven by product X in region Y, recovering in October"—with supporting charts.

## 7. Accessibility

- **Colorblind-safe palettes**: avoid red-green; use ColorBrewer/viridis.
- **Text alternatives**: describe charts for screen readers.
- **Sufficient contrast**: readable for low vision.
- **Don't rely on color alone**: use shapes, patterns, labels.

## 8. Summary

EDA is the investigative phase of data science—understanding data through statistics and visualization before modeling. Effective visualization chooses the right chart for the question, follows perception principles, and avoids misleading techniques. Python libraries (matplotlib, seaborn, plotly) provide flexibility; BI tools (Tableau, Power BI) provide self-service dashboards. Visualization is both a discovery tool and a communication medium—the bridge between data and decisions.

## 9. EDA Techniques in Depth

### 9.1 Univariate Analysis: The Numerical Toolkit

For each numeric column, compute and interpret:

- **Five-number summary**: min, Q1 (25th percentile), median, Q3 (75th percentile), max. The IQR = Q3 − Q1 describes the middle 50% of the data and is robust to outliers.
- **Mean vs. median divergence**: if mean − median is large relative to the standard deviation, the distribution is skewed. A mean much larger than the median signals right skew (income, latency, file sizes); smaller signals left skew.
- **Outlier fences**: values below `Q1 − 1.5·IQR` or above `Q3 + 1.5·IQR` are *candidate* outliers (Tukey's rule). They are not automatically errors — they are prompts for investigation. In a dataset of `age`, a value of 250 is an error; in `household_income`, a value of $2M is a real observation that matters.
- **Zero/near-zero inflation**: many real columns have a spike at zero (days-since-purchase for churned users, claim amounts for non-claimants). A histogram reveals this instantly; summary statistics hide it.

```python
for col in df.select_dtypes(include='number').columns:
    s = df[col]
    q1, q3 = s.quantile([0.25, 0.75])
    iqr = q3 - q1
    outliers = ((s < q1 - 1.5*iqr) | (s > q3 + 1.5*iqr)).sum()
    print(f"{col}: n={s.notna().sum()}, mean={s.mean():.2f}, "
          f"median={s.median():.2f}, skew={s.skew():.2f}, "
          f"zero%={(s==0).mean():.1%}, tukey_outliers={outliers}")
```

### 9.2 Categorical Analysis

- **Cardinality**: count distinct values. Low cardinality → bar chart; high cardinality → top-N plus "other."
- **Mode frequency**: if one category is >80% of data, the variable carries little signal for classification but may matter for regression.
- **Rare categories**: categories with <1% frequency often need grouping; in target encoding they produce unstable estimates.
- **Level naming quality**: check for typos (`"USA"` vs `"US"` vs `"usa"`), trailing whitespace, and encoding artifacts — the classic EDA find.

### 9.3 Missingness Patterns

Missing data is rarely random. Classify each column's missingness:

- **MCAR** (missing completely at random): missingness independent of everything — rare in practice.
- **MAR** (missing at random): missingness depends on *observed* data (e.g., income missing more often for part-time workers — observable).
- **MNAR** (missing not at random): missingness depends on the *missing value itself* (e.g., high earners decline to report income) — the dangerous case, because imputation is biased.

Visualize with a missingness heatmap (`missingno` library) and a matrix of missingness-by-group: does `income` go missing more often when `employment=part-time`? That pattern suggests MAR and a group-conditional imputation strategy.

### 9.4 Correlation and Collinearity Screening

```python
corr = df[num_cols].corr()
high_pairs = [(a, b, corr.loc[a,b]) for a in corr for b in corr
              if a < b and abs(corr.loc[a,b]) > 0.9]
```

Flag `|r| > 0.9` pairs for review — they indicate redundant features that destabilize linear models and inflate variance. Remember Pearson `r` measures only *linear* association: two variables can have `r ≈ 0` and be perfectly dependent (e.g., `x` uniform on [−1,1] and `y = x²` have zero linear correlation). Always pair correlation matrices with scatter plots or mutual information for nonlinear checks.

## 10. Chart Selection: A Decision Procedure

Rather than memorizing a chart table, use this procedure:

1. **Identify the variable roles**: how many variables? What are their types (numeric, categorical, temporal, geographic)?
2. **State the question**: comparison, trend, distribution, relationship, composition, or flow?
3. **Pick the simplest chart that answers it** — escalate only when the simple chart fails.

| Data shape | Question | First choice | Escalation |
|---|---|---|---|
| 1 numeric | Distribution? | Histogram / density | Box/violin for groups; ECDF for exact quantiles |
| 1 categorical | Frequencies? | Bar chart | Treemap if part-to-whole + magnitude |
| 2 numeric | Relationship? | Scatter | Hexbin/2D density if overplotted; add trend line |
| numeric + category | Compare distributions? | Box/violin per group | Ridgeline for many groups; jittered strip plot for small n |
| time + numeric | Trend? | Line | Area for stacked composition; dual-axis only with care |
| 2+ numeric | Correlation structure? | Heatmap of correlation | Pairplot for small feature sets |
| category + category | Association? | Grouped bar / mosaic | Heatmap of proportions |
| geo + numeric | Spatial pattern? | Choropleth | Bubble map if magnitude matters |

Rules of thumb that prevent most bad charts: **never** use a pie chart beyond ~5 slices or when slices are similar; **never** use 3D; **always** show distributions rather than single summary points when the distribution is the story; **prefer** position encodings (scatter, bar length) over angle (pie) or area (bubble) because humans judge position most accurately (the Cleveland–McGill ranking of visual encodings).

## 11. Worked Example: EDA on a Churn Dataset

```python
import pandas as pd, seaborn as sns, matplotlib.pyplot as plt

df = pd.read_csv("churn.csv", parse_dates=["signup_date", "last_active"])

# 1. Shape and types
print(df.shape, df.dtypes)

# 2. Target balance — is this a rare-event problem?
print(df["churned"].value_counts(normalize=True))
# → churned: 0.18 — moderate imbalance; consider class_weight or SMOTE later

# 3. Univariate: tenure distribution by churn status
fig, ax = plt.subplots(1, 2, figsize=(12, 4))
sns.histplot(df, x="tenure_months", hue="churned", bins=30, ax=ax[0], kde=True)
sns.boxplot(df, x="churned", y="monthly_spend", ax=ax[1])
plt.show()
# Finding: churners cluster at low tenure AND low spend; bimodal tenure suggests
# two populations (trial users vs. established customers)

# 4. Temporal feature engineering signal
df["days_since_active"] = (pd.Timestamp.now() - df["last_active"]).dt.days
sns.scatterplot(df, x="tenure_months", y="days_since_active",
                hue="churned", alpha=0.3)
# Finding: churned points form a diagonal band — tenure and inactivity are
# correlated; a "days_since_active / tenure" ratio may predict better than either

# 5. Missingness
df.isna().mean().sort_values(ascending=False).head()
# Finding: 'support_tickets' 12% missing, concentrated in churned=0 → MAR;
# impute with group-conditional median or add a missingness indicator
```

Each numbered step produces a *hypothesis* that feeds modeling: the bimodal tenure suggests a `tenure_segment` feature; the diagonal scatter suggests a ratio feature; the MAR missingness suggests indicator + conditional imputation. EDA's output is not a chart — it is a set of testable feature hypotheses.

## 12. Misleading Visualizations: A Taxonomy

Beyond the rules already listed, recognize these recurring failure modes:

- **Truncated axis on bars**: a bar chart of `[98, 99, 100]` with y-axis starting at 95 visually triples the differences. Lines may truncate (the slope is what matters); bars may not (length encodes magnitude from zero).
- **Dual-axis charts**: plotting two series with independent y-scales invites spurious correlation claims. If the scales are chosen to make lines cross dramatically, the chart manufactures a story.
- **Cherry-picked windows**: showing only the favorable quarter of a time series. Always show the full context range or annotate the window.
- **Area/3D distortion**: 3D bar charts foreshorten the back bars; area charts exaggerate differences when stacked. Use position, not area.
- **Ecological fallacy via aggregation**: a scatter of state-level averages can show a correlation invisible (or reversed) at the individual level — Simpson's paradox in visual form. Label the aggregation level.
- **Missing uncertainty**: a line chart of daily means without confidence bands invites over-reading noise as trend.

## 13. Accessibility and Reproducibility

- **Colorblind safety**: ~8% of males have red-green deficiency. Use palettes validated for colorblind safety (viridis, cividis, Okabe–Ito) and never encode information by color alone — add shape, line style, or direct labels.
- **Screen readers**: charts need text alternatives — a summary sentence plus a data table fallback. Tools like `altair` produce accessible SVG; matplotlib requires manual effort.
- **Reproducible figures**: figures in reports must be regenerable from code — commit plotting code alongside notebooks, fix random seeds, and snapshot the data version used.

## 14. Exercises

1. **Five-number drill**: Given `[3, 7, 8, 12, 15, 18, 22, 30, 45, 100]`, compute Q1, median, Q3 by the inclusive method, the IQR, and the Tukey fences. Is 100 an outlier?
2. **Chart critique**: Find a real chart (news article, dashboard) and identify which misleading technique from §12 it uses, if any.
3. **EDA on your own data**: Run the §11 workflow on any dataset you have (e.g., `sklearn.datasets.load_diabetes`). Produce five written findings, each phrased as a modeling hypothesis.
4. **Encoding judgment**: For each pair, choose Pearson or Spearman correlation and justify: (a) `height` vs `weight`; (b) `rank` vs `score`; (c) `age` vs `income` with several extreme earners.
5. **Missingness diagnosis**: Construct a small DataFrame where missingness in column B depends on column A, and explain whether imputation by overall mean would be biased.

## 15. Further Reading

- Tukey, *Exploratory Data Analysis* (1977) — the original; the five-number summary, stem-and-leaf, and boxplot all originate here.
- Wickham, *ggplot2: Elegant Graphics for a Data Analysis* — the grammar of graphics implemented.
- Few, *Show Me the Numbers* — practical dashboard and chart-selection guidance.
- Healy, *Data Visualization: A Practical Introduction* — modern, code-forward treatment.
- Cleveland & McGill (1984), "Graphical Perception" — the empirical basis for ranking visual encodings.

## 16. Specialized Chart Types Worth Knowing

Beyond the common charts, several specialized types earn their place in a working EDA toolkit:

- **ECDF (empirical cumulative distribution function)**: plots the fraction of data below each value. Unlike a histogram, it makes no binning choices, shows exact quantiles, and overlays cleanly for group comparisons. For comparing distributions across groups, an ECDF plot is often more honest than overlaid histograms.
- **Ridgeline plot (joyplot)**: stacked density curves for many categories — ideal when you have 10+ groups to compare (e.g., distributions of wait times across store locations).
- **Sankey diagram**: flows between states (user journey: visit → cart → checkout → purchase). Answers "where do users drop off?" better than any bar chart.
- **Heatmap of a pivot table**: for two categorical dimensions (day-of-week × hour), a color-encoded grid reveals patterns invisible in separate charts — the classic "when do orders spike?" view.
- **Sparkline**: tiny inline trend lines for dashboards with many series; shows shape without axes.
- **Waterfall chart**: decomposes a total into contributing parts (revenue bridge: start → +new → +expansion → −churn → end). The standard for explaining change over a period.
- **Small multiples (faceting)**: the same chart repeated across panels for each category. Tufte's principle: "above all else show the data" — faceting prevents the distortion of forcing different scales into one plot.

## 17. Statistical Graphics Principles

Tukey's original EDA vision and modern practice converge on a few durable principles:

1. **Graph data before computing statistics on them.** Anscombe's quartet — four datasets with identical means, variances, correlations, and regression lines but wildly different shapes — is the canonical demonstration. Any pipeline that reports summary statistics without plots is hiding exactly the information that matters.
2. **Let the data suggest the model.** EDA findings (bimodality → mixture model or segment feature; heavy tails → robust methods or log transform; heteroscedasticity → weighted regression or variance-stabilizing transform) should directly shape modeling choices.
3. **Iterate between statistics and graphics.** A residual plot after fitting suggests the next transformation; a transformed histogram suggests re-checking the model. EDA is not a phase that ends — it's a loop.
4. **Document dead ends too.** "We checked X and found nothing" prevents the next analyst from repeating the investigation.

## 18. Dashboard Design: Detailed Guidance

Dashboards fail in predictable ways; the antidotes:

- **One dashboard, one question**: "Is the business healthy?" is not a question a dashboard can answer; "Are weekly active users growing?" is. Decompose executive asks into measurable questions before building.
- **KPI hierarchy**: 3–7 headline KPIs at top (each answering a yes/no or trend question), detail below for drill-down. More than ~7 top-level numbers exceeds working memory.
- **Consistent semantics**: "active user" must mean the same thing on every tile; maintain a metric dictionary alongside the dashboard.
- **Appropriate granularity**: daily data for ops, weekly for trends, monthly for execs. Showing daily noise to executives invites over-reaction.
- **Annotations for context**: mark launches, outages, holidays, and definition changes on time series — without them, every dip looks like a crisis.
- **Alert placement**: alerts belong on tiles where action is possible; an alert nobody can act on trains people to ignore alerts.

## 19. From EDA to Modeling: The Handoff

A disciplined EDA produces a written findings document — not just charts. For each finding, record: the observation, the evidence (chart + summary stat), the hypothesis it suggests, and the modeling implication (feature to create, transform to apply, model class to prefer, caveat to respect). This document is what makes EDA transferable: a teammate or a future you can pick up the hypotheses without redoing the exploration. Teams that skip this step rediscover the same insights (and the same dead ends) every quarter.

The cumulative lesson of this chapter is that visualization is not decoration applied after analysis — it *is* the analysis. Statistics compress data into numbers that hide the shape of the data; graphics preserve that shape and let the analyst's pattern-recognition do what no summary statistic can. The best data scientists are not those who know the most chart types but those who have internalized the discipline: graph before you compute, choose the chart that matches the question, respect the limits of human perception, and never let a pretty visualization outrun what the data actually supports.
