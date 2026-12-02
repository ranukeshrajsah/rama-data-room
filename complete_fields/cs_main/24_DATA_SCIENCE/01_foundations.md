---
id: dsci-01-foundations
title: "Foundations of Data Science"
domain: data-science
subdomain: foundations
description: "An overview of data science as a discipline: the data science lifecycle, the role of the data scientist, key skills (statistics, programming, domain knowledge, communication), the data science stack, and how data science differs from related fields (statistics, machine learning, data engineering, analytics)."
abstract: "This treatise introduces data science as an interdisciplinary field combining statistics, computer science, and domain expertise to extract knowledge from data. It presents the data science lifecycle (problem framing, data collection, cleaning, exploration, modeling, evaluation, deployment, monitoring), the canonical Venn diagram of data science skills, the typical data science stack (notebooks, pandas, scikit-learn, SQL, cloud platforms), and career paths. It contrasts data science with statistics (theory vs application), machine learning (algorithms vs end-to-end process), data engineering (infrastructure vs analysis), and business analytics (reporting vs prediction). It closes with the practical realities: most data science work is data wrangling, not modeling."
keywords: [data science, lifecycle, data scientist, statistics, machine learning, EDA, data wrangling]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Provost & Fawcett — Data Science for Business"
  - "Grus — 'Data Science from Scratch'"
  - "Schrödinger's data science; CrowdFlower 2016 survey"
evidence_class: widely_accepted_practice
related: [dsci-03-cleaning, dsci-07-pipelines, dsci-13-feature-engineering]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/01_foundations.md
document_type: document
last_reviewed: 2026-11-25
---

# Foundations of Data Science




## 1. What Is Data Science?

Data science is an interdisciplinary field that uses scientific methods, processes, algorithms, and systems to extract knowledge and insights from structured and unstructured data. It combines:

- **Statistics**: inference, hypothesis testing, experimental design.
- **Computer science**: programming, algorithms, systems, software engineering.
- **Domain knowledge**: understanding the business or scientific context.
- **Communication**: visualization, storytelling, stakeholder management.

The famous "data science Venn" (Drew Conway, 2010): hacking skills, math/statistics, and substantive expertise intersect at data science.

## 2. The Data Science Lifecycle

Most data science projects follow a lifecycle:

```
1. Problem Framing → 2. Data Collection → 3. Data Cleaning →
4. Exploratory Analysis → 5. Modeling → 6. Evaluation →
7. Deployment → 8. Monitoring → (back to 1)
```

### 2.1 Problem Framing

Define the business problem, success metrics, and constraints. "Improve recommendation click-through rate by 10%" is a framed problem; "use data science" is not. Good framing determines project success more than algorithm choice.

### 2.2 Data Collection

Acquire data from sources: databases, APIs, logs, files, sensors, third parties. See treatise 02.

### 2.3 Data Cleaning

Handle missing values, outliers, duplicates, inconsistencies, format issues. Typically 50–80% of project time. See treatise 03.

### 2.4 Exploratory Data Analysis (EDA)

Understand data distributions, relationships, anomalies through visualization and statistics. See treatise 11.

### 2.5 Modeling

Apply statistical models or machine learning algorithms. See treatise 13 (features) and ML treatises in 26_MACHINE_LEARNING.

### 2.6 Evaluation

Measure model performance against success metrics; validate on held-out data; check for bias and fairness.

### 2.7 Deployment

Put model into production: batch scoring, real-time inference, A/B testing, monitoring.

### 2.8 Monitoring

Track model performance drift, data drift, business metrics; retrain as needed.

## 3. The Data Scientist's Toolkit

### 3.1 Programming

- **Python**: dominant; pandas, NumPy, scikit-learn, matplotlib, Jupyter.
- **R**: statistics-focused; tidyverse, ggplot2.
- **SQL**: essential for data extraction and manipulation.

### 3.2 Databases and Big Data

- **Relational**: PostgreSQL, MySQL.
- **Data warehouses**: Snowflake, BigQuery, Redshift.
- **Big data**: Spark, Hadoop, Databricks.

### 3.3 Visualization

- **Python**: matplotlib, seaborn, plotly, altair.
- **BI tools**: Tableau, Power BI, Looker, Metabase.

### 3.4 Cloud Platforms

- **AWS**: SageMaker, Redshift, Athena, Glue.
- **Azure**: Azure ML, Synapse, Databricks.
- **GCP**: Vertex AI, BigQuery, Dataflow.

### 3.5 Version Control and Collaboration

- **Git/GitHub**: code versioning.
- **Notebooks**: Jupyter, Databricks notebooks, Google Colab.
- **Experiment tracking**: MLflow, Weights & Biases, Neptune.

## 4. Data Science vs Related Fields

| Field | Focus | Output |
|---|---|---|
| Statistics | Theory, inference, uncertainty | Models, tests, confidence intervals |
| Machine Learning | Algorithms that learn from data | Predictive models |
| Data Engineering | Infrastructure, pipelines, data quality | Reliable data platforms |
| Business Analytics | Reporting, dashboards, descriptive stats | Insights for decisions |
| Data Science | End-to-end: question → data → model → insight | Actionable insights, models |

Data scientists often overlap with all of these; specialization varies by company size and role.

## 5. The Reality of Data Science Work

The "80/20 rule" of data science: ~80% of time is data wrangling (collection, cleaning, transformation), ~20% is modeling and analysis. This surprises newcomers who expect mostly algorithm work.

Common activities:
- Writing SQL queries to extract data.
- Cleaning messy data in pandas.
- Building features for models.
- Running experiments and documenting results.
- Communicating findings to stakeholders.
- Debugging data pipelines.
- Meeting with stakeholders to understand requirements.

## 6. Maturity Models

Organizations vary in data science maturity:

- **Ad-hoc**: individual analysts using spreadsheets/notebooks.
- **Managed**: shared infrastructure, standard tools, some governance.
- **Strategic**: data platform, ML pipelines, experimentation platform, dedicated teams.

The "data science hierarchy of needs" (Monica Rogati): data collection → storage → cleaning → modeling → deployment. Can't skip levels.

## 7. Career Paths

- **Data Scientist**: end-to-end analysis and modeling.
- **Data Analyst**: reporting, dashboards, SQL-heavy.
- **Data Engineer**: pipelines, infrastructure, data quality.
- **ML Engineer**: production ML systems, MLOps.
- **Research Scientist**: novel algorithms, publications.
- **Analytics Engineer**: dbt, data modeling, BI.

## 8. Summary

Data science is the disciplined extraction of knowledge from data through statistics, programming, and domain expertise. The lifecycle—from problem framing through deployment and monitoring—emphasizes that modeling is only one step; data collection, cleaning, and communication are equally critical. Most practitioners spend the majority of their time on data wrangling, not algorithms. Understanding this reality—and the tools and practices covered in the rest of this section—prepares for effective data science work.

## Part II — Foundations in Depth

### 9. The Lifecycle as an Iterative System

The linear diagram in Section 2 is a simplification. In practice the lifecycle is a feedback system: monitoring in production frequently sends work back to data collection (new instrumentation needed to explain drift), cleaning (a new edge case invalidates assumptions), or modeling (a retrain with different features). Treat the stages as **states with transition costs**, not a conveyor belt.

Two consequences follow. First, **framing quality compounds**: a poorly framed metric (e.g., "reduce churn") can produce months of work optimizing the wrong target, whereas "reduce voluntary churn among annual-plan customers in their first 90 days, measured as contract non-renewal" is actionable and falsifiable. Second, **feedback loops should be designed in from the start**: logging the model's inputs and outputs during development makes later debugging tractable; retrofitting instrumentation after deployment is expensive.

A useful mental model is the **cost-of-change curve**: decisions made early (data sources, grain of analysis, metric definitions) are cheap to change and expensive to get wrong; decisions made late (model architecture, hyperparameters) are the reverse. Senior practitioners spend disproportionate effort on the cheap-to-change, expensive-to-get-wrong stages.

### 10. A Worked Lifecycle: Subscription Churn Prediction

Consider a streaming-service company that wants to predict which subscribers will cancel in the next 30 days.

**Problem framing.** The business question is not "predict churn" but "which customers should the retention team contact this week, and with what offer?" This reframing changes the success metric: ranking quality at the top of the list (precision@k) matters more than overall AUC, because only ~50 customers can be contacted daily. It also changes the deliverable: a scored list integrated into the CRM, not a notebook report.

**Data collection.** Internal sources: subscription records (plan, tenure, billing), usage events (streams, sessions, playlists), support tickets, payment history. External data is probably unnecessary — the causal levers are internal. The collection step produces a **feature table** at customer-week grain, assembled from five sources with different update cadences.

**Cleaning.** Usage logs contain duplicate events from retried client calls; billing has $0.00 amounts for promo periods that must be distinguished from real churn signals; support tickets arrive as free text requiring categorization.

**Exploratory analysis.** EDA reveals that churn is not uniform: it concentrates in the first 60 days and after price increases, and usage decline precedes cancellation by roughly three weeks — which sets the prediction horizon and motivates usage-trend features.

**Modeling.** Gradient-boosted trees on the feature table; the temporal structure means a naive random split leaks the future into training, so validation must use time-based splits (train on customers before March, validate on April+).

**Evaluation.** Precision@50 on the weekly scored list, plus a business metric: contacted-vs-control lift in retention, measured by A/B test rather than model metrics alone.

**Deployment and monitoring.** Scores refresh nightly into the CRM; dashboards track score distribution drift, feature drift (a logging change halves measured session counts), and business lift. A quarterly review decides whether to retrain.

This example illustrates a general truth: **the modeling step is perhaps 15–25% of the effort**, and the "boring" steps determine whether the model is useful at all.

### 11. Skill Decomposition

The Venn diagram compresses several distinct competencies worth separating:

- **Statistical reasoning**: knowing when an association is causal vs confounded, what a confidence interval means, when a p-value is misleading, and how sampling bias distorts conclusions. This is not the same as knowing which `scikit-learn` call to make.
- **Programming and software engineering**: beyond writing pandas code — version control, testing, reproducibility, and enough systems knowledge to debug a failing pipeline at 2 a.m.
- **Machine learning mechanics**: bias–variance trade-offs, cross-validation design, leakage, calibration, and evaluation metric selection.
- **Domain knowledge**: the vocabulary, incentives, and constraints of the business or science being analyzed. Without it, a data scientist cannot tell whether a "significant" result is meaningful or whether a data field means what its name suggests.
- **Communication**: translating statistical results into decisions. This includes visualization literacy, written reports, and the political skill of presenting inconvenient findings.

The relative weighting depends on role and organization size. In a startup, one person does all five. In a large company, specialists cover subsets — but even specialists need working knowledge of the others to collaborate effectively.

### 12. The Data Science Stack in More Detail

Section 3 listed tools; the deeper point is that the stack has **layers with different stability**. Languages and algorithms change slowly; storage and compute platforms change faster; orchestration and MLOps tooling changes fastest. A durable career strategy invests in the slow layers (statistics, SQL, software fundamentals) and treats fast layers as learnable-on-demand.

Notebooks deserve special mention. Jupyter and similar tools dominate exploration because they interleave code, output, and narrative — matching how analysts actually think. Their weakness is reproducibility and testing: a notebook that runs top-to-bottom once is not a pipeline. Mature teams treat notebooks as **scratchpads and prototypes**, promoting validated logic into versioned, tested modules.

### 13. Distinguishing Data Science from Neighboring Disciplines

The Section 4 table can be sharpened along two axes: **time horizon** and **deliverable**.

- **Statistics** is primarily concerned with inference under uncertainty — what can be concluded from data, with quantified doubt. Its deliverable is often a test, interval, or model with known properties. Data science borrows its rigor but typically must also deliver a working system.
- **Machine learning** is the subset of data science concerned with algorithms that improve with data — though the term is also used loosely for the whole modeling activity.
- **Data engineering** builds the infrastructure that makes data reliable and accessible; data science consumes it. The boundary is porous: many data scientists write production-grade extraction and transformation code.
- **Business analytics** emphasizes descriptive and diagnostic reporting — "what happened" — while data science emphasizes predictive and prescriptive work — "what will happen" and "what should we do."
- **Analytics engineering** (a recent specialization, associated with the dbt ecosystem) sits between analytics and engineering: it owns the transformation layer that turns raw data into analytics-ready models, with software-engineering discipline (version control, testing) applied to SQL.

### 14. Failure Modes and Counterexamples

Data science projects fail for reasons rarely discussed in tool tutorials:

- **Solving the wrong problem**: a perfectly executed churn model is worthless if retention is actually driven by a product bug, not customer choice. Framing discipline prevents this.
- **The demo-to-production gap**: a notebook achieving 0.95 AUC on cleaned data often deploys at 0.70 because production data is messier, features arrive late, or the label is defined differently.
- **Metric gaming**: optimizing click-through rate can degrade user satisfaction; a model that maximizes a proxy may harm the real objective. Provost & Fawcett's *Data Science for Business* formalizes this as the distinction between the **target variable** (what you predict) and the **business objective** (what you ultimately want).
- **Survivorship and selection bias**: analyzing only customers who completed onboarding misses those who churned before data existed. Historical datasets are filtered by past decisions.
- **Automation bias**: stakeholders over-trust model outputs, especially when presented confidently. Calibration and uncertainty communication mitigate this.
- **The "one more model" trap**: teams iterate on algorithms while ignoring that the features or labels are wrong.

### 15. Maturity Revisited: From Ad-hoc to Strategic

Rogati's hierarchy deserves operational detail. At the **ad-hoc** level, value comes from individual analysts answering questions with whatever tools exist; the bottleneck is access to data, not algorithms. At the **managed** level, shared infrastructure (warehouses, notebooks, experiment tracking) lets teams reuse work; the bottleneck becomes data quality and governance. At the **strategic** level, the organization treats data as a product: dedicated platform teams, data contracts between producers and consumers, experimentation platforms (feature stores, model registries), and executive sponsorship that aligns data work with revenue.

A common anti-pattern is attempting to skip levels: buying a model platform before the data is reliable, or hiring data scientists before there is data to analyze. The hierarchy is a diagnostic: identify which level you're at, fix the lowest broken layer, then move up.

### 16. Exercises

1. **Framing practice.** Take a vague request — "use data science to improve our app" — and rewrite it as three candidate problems with metrics, data sources, and a hypothesis for each. Discuss which is most tractable.
2. **Lifecycle mapping.** For a recommendation system at a video platform, list the data sources at each lifecycle stage and identify which stage is likely the bottleneck and why.
3. **Skill audit.** Rate yourself 1–5 on each of the five competencies in Section 11. Identify the weakest and propose a concrete learning activity.
4. **Failure analysis.** Find a public example of a failed data-science or ML project (a postmortem, news story, or paper) and classify it under the failure modes in Section 14.
5. **Hierarchy placement.** Interview or research a company and place it on Rogati's hierarchy; identify the lowest broken layer.

### 17. Portfolios, Interviews, and the Practitioner's Craft

Data science careers are evaluated differently from most technical fields. Employers rarely ask candidates to recite algorithm complexity; they look for evidence of **end-to-end judgment**. A strong portfolio project demonstrates the full lifecycle: a clearly framed problem, documented data provenance, visible cleaning decisions, honest evaluation (including where the model fails), and a deployment or at least a reproducible pipeline. Projects that show only a high-accuracy model on a clean benchmark signal technical literacy but not professional maturity.

Interview loops typically mirror the lifecycle: a statistics or ML screen tests modeling fundamentals; a SQL or data-engineering screen tests extraction and transformation; a case study or take-home tests problem framing and communication; and a behavioral round probes collaboration and judgment under ambiguity. Candidates who can discuss trade-offs — "I chose a simpler model because the data was small and interpretability mattered for the compliance team" — outperform those who reflexively reach for the most complex algorithm.

Two habits separate durable practitioners from those who burn out. The first is **reproducibility discipline**: treating analysis code as software — versioned, tested, parameterized — rather than as a sequence of notebook cells. The second is **stakeholder literacy**: learning enough of the business domain to ask good questions and to recognize when an answer, however statistically sound, will not be acted on. Data science is applied statistics married to software engineering and tempered by organizational reality; neglecting any leg produces technically correct work that fails in practice.

### 18. Further Reading

- Provost & Fawcett, *Data Science for Business* — the target-variable vs business-objective distinction and lifecycle framing.
- Grus, *Data Science from Scratch* — bottom-up programming-oriented introduction.
- Wickham & Grolemund, *R for Data Science* — tidy-data workflow and communication.
- Drew Conway's original "Data Science Venn" essay — the canonical skill framing.
- Monica Rogati's blog posts on the data science hierarchy of needs.

## Closing Checklist

Before starting any data science project, verify:

- [ ] The problem is framed as a measurable business or scientific question, not a technology request.
- [ ] Success metrics are defined and agreed with stakeholders before modeling begins.
- [ ] Data sources are identified, accessible, and legally usable for the intended purpose.
- [ ] The team understands which lifecycle stage is the likely bottleneck.
- [ ] Reproducibility is planned: versioned code, documented data provenance, seeded randomness.
- [ ] Evaluation includes both model metrics and business outcomes (A/B tests where feasible).
- [ ] Monitoring and retraining plans exist before deployment, not after.
- [ ] Communication plan addresses how findings will be presented and to whom.

Data science is ultimately a team sport played at the intersection of statistics, engineering, and domain expertise. The tools change; the discipline of framing problems honestly, cleaning data carefully, evaluating rigorously, and communicating clearly does not.

**Key takeaways.** The lifecycle is iterative, not linear; modeling is a minority of the effort. Framing quality compounds — a well-posed problem with the right metric determines success more than algorithm choice. Most failures come from solving the wrong problem, not from weak models. Maturity matters: fix the lowest broken layer of the data-science hierarchy before reaching for more sophisticated tooling. The durable skills are statistics, software engineering, domain literacy, and communication — the fast-moving tools are learnable on demand. Internalize this foundation before proceeding to the specialized treatises that follow.
