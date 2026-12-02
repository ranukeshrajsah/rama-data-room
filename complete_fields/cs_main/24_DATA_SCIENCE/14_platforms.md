---
id: dsci-14-platforms
title: "Data Science Platforms and Tooling"
domain: data-science
subdomain: tooling
description: "The modern data science toolchain: notebooks (Jupyter, Databricks, Colab), Python/R libraries (pandas, NumPy, scikit-learn, tidyverse), experiment tracking (MLflow, W&B), feature stores, model registries, MLOps platforms, cloud data platforms (SageMaker, Vertex AI, Azure ML), and collaboration workflows."
abstract: "This treatise surveys the data science platform landscape. It covers interactive computing: Jupyter notebooks, Google Colab, Databricks notebooks, VS Code, and their role in exploration vs production. It surveys core libraries: pandas/NumPy (data manipulation), scikit-learn (ML), statsmodels (statistics), matplotlib/seaborn/plotly (visualization), PyTorch/TensorFlow (deep learning), spaCy/NLTK (NLP). It covers MLOps tooling: experiment tracking (MLflow, Weights & Biases, Neptune), model registries, feature stores (Feast, Tecton, Databricks Feature Store), model serving (SageMaker, Vertex AI, TorchServe, ONNX), and orchestration (Airflow, Kubeflow). It examines cloud platforms: AWS SageMaker, GCP Vertex AI, Azure ML, Databricks, and their managed vs self-managed trade-offs."
keywords: [Jupyter, pandas, scikit-learn, MLflow, feature store, SageMaker, Vertex AI, MLOps, notebooks]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Jupyter, pandas, scikit-learn documentation"
  - "MLflow, Feast, Tecton documentation"
  - "AWS SageMaker, GCP Vertex AI, Azure ML documentation"
evidence_class: widely_accepted_practice
related: [dsci-01-foundations, dsci-07-pipelines, dsci-13-feature-engineering]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/14_platforms.md
document_type: document
last_reviewed: 2026-11-25
---

# Data Science Platforms and Tooling

## 1. Interactive Computing: Notebooks

### 1.1 Jupyter

The dominant data science environment: cells of code, markdown, and output in one document.

- **JupyterLab**: modern interface; file browser, terminals, extensions.
- **Kernels**: Python, R, Julia, Scala.
- **Use cases**: EDA, prototyping, tutorials, reports.

### 1.2 Hosted Notebooks

- **Google Colab**: free GPU/TPU; integrates with Google Drive; popular for education/research.
- **Databricks Notebooks**: Spark-integrated; collaborative; production-adjacent.
- **Kaggle Notebooks**: competition platform; free GPU.
- **Deepnote, Observable**: collaborative alternatives.

### 1.3 Notebooks vs Production

Notebooks excel at exploration but are poor for production: hidden state, non-reproducible execution order, hard to test/version. Best practice: prototype in notebooks, productionize as scripts/modules/pipelines.

## 2. Core Python Libraries

| Library | Purpose |
|---|---|
| **NumPy** | N-dimensional arrays; numerical computing foundation |
| **pandas** | DataFrames; data manipulation, cleaning, analysis |
| **scikit-learn** | Classical ML: regression, classification, clustering, preprocessing |
| **statsmodels** | Statistical models: regression, time series, hypothesis tests |
| **matplotlib/seaborn/plotly** | Visualization |
| **PyTorch/TensorFlow** | Deep learning frameworks |
| **spaCy/NLTK/transformers** | NLP: tokenization, models, embeddings |
| **XGBoost/LightGBM/CatBoost** | Gradient boosting; tabular ML state-of-art |

### 2.1 The Standard Stack

```python
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns
```

## 3. R Ecosystem

R remains strong in statistics and academia:

- **tidyverse**: dplyr (manipulation), ggplot2 (visualization), tidyr (tidying), readr.
- **shiny**: interactive web apps.
- **rmarkdown**: reproducible reports.
- **Use cases**: statistical analysis, academic research, biostatistics.

## 4. MLOps Tooling

Moving models from notebook to production requires tooling.

### 4.1 Experiment Tracking

Track runs, parameters, metrics, artifacts:

- **MLflow**: open-source; tracking, models, projects, registry.
- **Weights & Biases (W&B)**: hosted; rich visualizations, sweeps.
- **Neptune**: hosted; metadata store.
- **Comet, Sacred, Aim**: alternatives.

```python
import mlflow
mlflow.set_experiment("churn-prediction")
with mlflow.start_run():
    mlflow.log_param("n_estimators", 100)
    model.fit(X_train, y_train)
    mlflow.log_metric("accuracy", accuracy)
    mlflow.sklearn.log_model(model, "model")
```

### 4.2 Feature Stores

Centralized feature management:

- **Feast**: open-source; feature registry, offline/online stores.
- **Tecton**: commercial; streaming features, monitoring.
- **Databricks Feature Store**: Unity Catalog integration.
- **AWS Feature Store, Vertex AI Feature Store**: cloud-native.

Solve train/serve skew: same features for training and inference.

### 4.3 Model Registries and Serving

- **MLflow Model Registry**: versioning, stages (staging/production).
- **SageMaker Model Registry**: AWS-native.
- **Vertex AI Model Registry**: GCP-native.
- **TorchServe, TensorFlow Serving, ONNX Runtime**: model serving.
- **BentoML, Seldon Core, KServe**: open-source serving platforms.

### 4.4 Orchestration

- **Airflow/Prefect/Dagster**: data pipelines including ML workflows.
- **Kubeflow**: Kubernetes-native ML workflows (pipelines, notebooks, model serving).
- **Metaflow**: Netflix-originated; Python-native ML workflows.

## 5. Cloud ML Platforms

### 5.1 AWS SageMaker

End-to-end ML platform: notebooks, training (managed instances), model registry, endpoints (real-time/batch inference), pipelines (SageMaker Pipelines), Feature Store.

### 5.2 GCP Vertex AI

Unified ML platform: Workbench (notebooks), Training, Prediction, Feature Store, Pipelines, Model Registry, Vector Search.

### 5.3 Azure Machine Learning

Designer (drag-drop), notebooks, automated ML, pipelines, model registry, endpoints.

### 5.4 Databricks

Spark-native ML: MLflow integration, Feature Store, Model Serving, GPU support, Unity Catalog governance.

### 5.5 Comparison

| Platform | Strength | Best for |
|---|---|---|
| SageMaker | AWS integration, breadth | AWS-centric teams |
| Vertex AI | GCP integration, AutoML | GCP-centric teams |
| Azure ML | Enterprise, .NET integration | Azure/Microsoft shops |
| Databricks | Spark, lakehouse | Data-intensive teams |

## 6. Collaboration and Reproducibility

- **Git**: version control for code, notebooks (via Jupytext, nbdime).
- **Environments**: conda, pipenv, poetry, Docker for reproducibility.
- **Code review**: notebooks in Git; review like code.
- **Documentation**: README, docstrings, Quarto/RMarkdown for reports.
- **Reproducibility**: seed everything, version data, log experiments.

## 7. Choosing Tools

- **Start simple**: pandas + scikit-learn + Jupyter for most work.
- **Scale when needed**: Spark for big data; cloud platforms for managed ML.
- **Match team skills**: Python vs R; cloud provider alignment.
- **Invest in MLOps early**: experiment tracking and reproducibility pay off.
- **Avoid over-engineering**: don't adopt Kubernetes/Kubeflow until needed.

## 8. Summary

The data science toolchain spans interactive computing (Jupyter, Colab, Databricks), core libraries (pandas, scikit-learn, PyTorch), MLOps tooling (MLflow, feature stores, model registries), orchestration (Airflow, Kubeflow), and cloud platforms (SageMaker, Vertex AI, Azure ML, Databricks). Notebooks are for exploration; production requires pipelines, versioning, and monitoring. The trend is toward integrated platforms that unify experimentation, training, and deployment—but the fundamentals (good data, features, evaluation) matter more than tool choice.

## 9. Notebook Hygiene: From Exploration to Reproducibility

Notebooks create three well-documented pathologies: **hidden state** (cells depend on execution order that isn't visible), **non-reproducibility** (a notebook that ran once in January cannot be re-run in March because the data changed), and **untestability** (no unit tests for cell #47 of 200). Mitigations that preserve the notebook's exploratory value while bounding the damage:

### 9.1 Structural Rules

- **Restart-and-run-all before committing**: the notebook must execute cleanly top-to-bottom from a fresh kernel. If it doesn't, hidden state exists.
- **One question per notebook**: notebooks that try to do EDA + feature engineering + training + reporting become unmaintainable. Split by purpose; name files `01_eda.ipynb`, `02_baseline.ipynb`, `03_tuning.ipynb`.
- **Parameters at the top**: every magic constant lives in a clearly-marked config cell (`DATA_PATH`, `RANDOM_SEED`, `TEST_SIZE`) so reviewers can see all knobs in one place.
- **Markdown narrative**: a notebook without prose is a script with extra steps. Each section should state the question, show the evidence, and state the conclusion — this is what makes notebooks shareable with non-coders.

### 9.2 Version Control for Notebooks

- **Jupytext**: stores notebooks as paired `.py`/`.md` files; diffs become readable and code review works normally. Recommended for any notebook destined for review or production-adjacent use.
- **nbdime**: cell-level diffs for `.ipynb` files in Git — shows which outputs changed, not just which JSON changed.
- **Review outputs, not just code**: a notebook PR should include cleared outputs regenerated by CI, or reviewers cannot verify the results are real.

### 9.3 The Notebook-to-Pipeline Boundary

A practical promotion rule: when a notebook cell is run more than twice on the same logic, it graduates to a Python module. The notebook keeps the *exploration narrative*; the module owns the *reusable logic*; a pipeline (Airflow/Dagster/Prefect) owns the *schedule and dependencies*. The notebook may remain as documentation of how the module was derived — that's a feature, not a failure.

## 10. The Python Data Stack: A Deeper Map

Beyond the headline libraries, the ecosystem has layers worth knowing:

### 10.1 Data Manipulation Layer

| Tool | Role | When it wins |
|---|---|---|
| **pandas** | In-memory DataFrames; the lingua franca | < ~1 GB data; interactive work; rich dtype support |
| **Polars** | Lazy, multithreaded DataFrames (Rust core) | Larger-than-RAM single-node data; faster groupby/joins; expression API |
| **PyArrow** | Columnar memory format + compute kernels | Interchange format; zero-copy with pandas/polars/Spark; Parquet I/O |
| **Dask** | Parallel pandas/Spark-like DataFrames on Python objects | Cluster-scale pandas semantics without JVM; heterogeneous tasks |
| **Spark (PySpark)** | JVM-based distributed engine | Petabyte scale; mature SQL/ML/streaming ecosystem; JVM operational overhead |

The modern single-machine sweet spot is increasingly **Polars + PyArrow** for speed, with pandas retained for its ecosystem compatibility (most libraries still assume pandas). The cluster sweet spot is Spark or cloud warehouses; Dask occupies a niche for Python-native distributed work.

### 10.2 Modeling Layer

- **scikit-learn**: the baseline library — consistent `fit`/`predict` API, preprocessing, model selection, metrics. Default for classical ML.
- **statsmodels**: inference-first — p-values, confidence intervals, diagnostic tests that scikit-learn deliberately omits.
- **XGBoost / LightGBM / CatBoost**: gradient-boosted trees; the state of the art on tabular data for most competitions and production systems. CatBoost handles categorical features natively.
- **PyTorch / TensorFlow / JAX**: deep learning; PyTorch dominates research, TensorFlow has stronger production tooling (TFX), JAX is rising in research for its functional, compiler-friendly design.
- **scikit-learn-compatible wrappers**: most boosting libraries expose the sklearn API, so pipelines and `GridSearchCV` work uniformly.

### 10.3 Evaluation and Experiment Infrastructure

- **MLflow**: the de facto open standard for run tracking, parameters, metrics, artifacts, and model registry. Self-hostable; integrates with every major platform.
- **Weights & Biases**: hosted alternative with richer visualization, hyperparameter sweeps, and team features.
- **Optuna / Ray Tune / Hyperopt**: hyperparameter optimization frameworks; Optuna's TPE sampler is the most widely used.

## 11. MLOps Maturity Model

Teams typically progress through recognizable stages; knowing which stage you're at prevents premature platform adoption:

| Level | Name | Characteristics | Typical tooling |
|---|---|---|---|
| 0 | Manual | Model trained in notebook, exported manually, deployed by hand | Jupyter, pickle files, spreadsheets |
| 1 | ML pipeline automation | Training is scripted; retraining scheduled; basic logging | scripts + cron/Airflow, MLflow tracking |
| 2 | CI/CD for ML | Automated retraining on data drift; model validation gates; staged rollout | MLflow registry, SageMaker/Vertex pipelines, feature stores |
| 3 | Full MLOps | Continuous training, A/B testing of models, automated rollback, feature monitoring | Kubeflow/KServe, Tecton, comprehensive observability |

Most organizations operate at level 1–2. The jump from 1 to 2 is where most value lies: reproducible training, versioned models, and the ability to answer "which model is in production and why?" Jumping to level 3 before level 2 works produces impressive dashboards over broken foundations.

### 11.1 Train/Serve Skew: The Central MLOps Problem

The most common production ML failure is **train/serve skew**: features computed one way during training and another way at inference. Causes: different code paths, different libraries, different data freshness, online approximations of batch statistics. The structural fix is the **feature store**: a system that computes features once, serves the identical values to training and inference, with point-in-time correctness for backtesting. Feast (open source) and Tecton (commercial) implement this pattern; cloud platforms (SageMaker Feature Store, Vertex AI Feature Store, Databricks Feature Store) bundle it with their ecosystems.

### 11.2 Model Serving Patterns

- **Real-time REST/gRPC endpoints**: SageMaker endpoints, Vertex AI endpoints, KServe, TorchServe — for latency-sensitive interactive predictions.
- **Batch inference**: scheduled jobs scoring large tables overnight — simpler, cheaper, and often sufficient for non-real-time use cases.
- **Edge/on-device**: Core ML, TensorFlow Lite, ONNX Runtime Mobile — for latency/privacy constraints.
- **Streaming inference**: Flink/Kafka Streams applying models inside the event stream — for sub-second event-driven decisions.

The choice depends on the latency budget and data gravity: if features live in a warehouse, batch scoring inside the warehouse (e.g., BigQuery ML, Snowflake Cortex) avoids data movement entirely.

## 12. Cloud Platform Deep Dive: Decision Factors

Beyond the comparison table in §5, the real decision drivers:

- **Data gravity**: put compute where the data lives. If data is already in S3, SageMaker/EMR/Athena avoid egress; if in BigQuery, Vertex AI co-locates naturally. Cross-cloud ML on another cloud's data incurs egress fees that can dominate costs.
- **GPU access and cost**: all three clouds offer managed GPU training, but quotas, spot/preemptible pricing, and availability differ; for bursty deep learning, compare spot-instance economics carefully.
- **Ecosystem fit**: Azure ML integrates with Purview/AD/Power BI for Microsoft shops; SageMaker with AWS IAM/Lambda/Step Functions; Vertex AI with BigQuery/GCP IAM. Governance tooling matters as much as model tooling.
- **Lock-in surface**: managed training is portable-ish (export to ONNX/PyTorch), but feature stores, registries, and pipeline definitions are platform-specific. If multi-cloud is a stated requirement, prefer open formats (Iceberg tables, MLflow models, ONNX) at every layer.
- **Serverless vs. managed-cluster**: serverless (SageMaker Studio Lab-style, Vertex Workbench, Azure ML serverless compute) minimizes ops but constrains customization; managed clusters (EMR, Dataproc, AKS) maximize flexibility at operational cost.

## 13. Collaboration and the Reproducibility Checklist

A working agreement that prevents most team pain:

1. **One canonical environment spec**: `environment.yml` or `pyproject.toml` + lockfile committed to the repo; Docker image for anything deployed. "Works on my machine" is a process failure, not a developer failure.
2. **Every experiment logged**: parameters, metrics, data version, code commit hash — via MLflow or equivalent, not via notebook cell outputs.
3. **Data versioned like code**: snapshot datasets (DVC, lakehouse time travel, or dated exports); never train on a moving table.
4. **Seeds everywhere**: `random_state` set for every stochastic component; document GPU nondeterminism where relevant.
5. **PRs for notebooks**: treat notebook changes like code changes — review, CI-run, merge.
6. **Runbooks for production models**: what to do when predictions drift, when the pipeline fails, when a retrain is needed. The model is not done when it deploys; it's done when someone else can operate it.

## 14. Exercises

1. **Notebook audit**: Take a real notebook you have (or write a small one with deliberate hidden state — e.g., a variable defined in cell 3 used in cell 20). Identify the hidden dependencies and restructure it to pass restart-and-run-all.
2. **Library selection**: For each scenario, choose pandas vs. Polars vs. Spark and justify: (a) 50 GB CSV on a 64 GB laptop; (b) 50 TB event log joined nightly; (c) interactive exploration of a 2 GB DataFrame where you iterate on transformations 50 times.
3. **MLOps staging**: A team currently retrains a model monthly by hand in a notebook. Write a 5-step plan to reach level 2 (pipeline automation) without adopting Kubernetes.
4. **Skew analysis**: Describe three concrete ways train/serve skew can arise for a churn model using a feature store vs. one computing features ad hoc at inference. Which is worse and why?
5. **Platform choice**: A healthcare startup on Azure with PHI data needs ML with strict audit logging. Compare Azure ML vs. self-managed SageMaker-equivalent on compliance, effort, and cost dimensions.

## 15. Further Reading

- VanderPlas, *Python Data Science Handbook* — the canonical free reference for the core stack.
- "Beyond the Notebook" essays and the Jupyter project documentation — for the notebook-to-production discourse.
- "Hidden Technical Debt in Machine Learning Systems" (Sculley et al., NeurIPS 2015) — the classic paper on why ML systems rot; required reading for MLOps.
- MLflow, Feast, and Kubeflow documentation — for hands-on tooling.
- Cloud provider ML documentation (SageMaker, Vertex AI, Azure ML) — for current service catalogs, which evolve faster than any book.

## 16. Development Environment Engineering

The unglamorous layer that determines whether the glamorous tools work:

### 16.1 Dependency Management

- **pip + requirements.txt**: simplest; fine for small projects; no lockfile guarantees by default.
- **pip-tools / uv**: `pip-compile` generates locked `requirements.txt` from `pyproject.toml`; `uv` is a fast modern resolver gaining adoption.
- **conda / mamba**: necessary when dependencies include compiled scientific stacks (torch, tensorflow, cudatoolkit) where pip wheels may not cover your platform; `environment.yml` captures channels.
- **poetry / pdm / hatch**: full project management — packaging, versioning, dependency groups, lockfiles.

For data science specifically, the pragmatic standard is: `pyproject.toml` or `environment.yml` for humans + a committed lockfile + a Docker image for anything that runs unattended.

### 16.2 Containerization

Docker is the portability layer between "works on my machine" and "works in production":

- **Base images**: `python:3.11-slim` for minimal footprint; GPU images (`nvidia/cuda` bases or pytorch official images) for deep learning; always pin versions.
- **Reproducible builds**: pin base image digests, not just tags — `python:3.11-slim` moves.
- **Multi-stage builds**: separate build dependencies from runtime to keep images small.
- **When not to containerize**: interactive notebook exploration on a managed platform (Colab, Databricks, SageMaker Studio) — the platform provides the environment; containerizing adds friction without benefit.

### 16.3 IDEs and Workflow

- **VS Code + Jupyter extension**: the most common modern setup — notebooks, debugging (`debugpy` supports cell-level breakpoints), Git integration, remote development to cloud VMs.
- **PyCharm Professional**: strongest refactoring and scientific-mode support; paid.
- **JupyterLab**: still the standard for notebook-centric work; extensions cover most needs.
- **Marimo**: a newer reactive notebook — cells auto-rerun on dependency change, eliminating the hidden-state problem structurally. Worth evaluating for new projects.

## 17. Testing in Data Science

Software testing culture is thinner in DS than in engineering, but the same principles apply with data-specific twists:

- **Unit tests for transformations**: feature functions, cleaning logic, metric calculations — pure functions are trivially testable; keep them pure.
- **Data tests**: the quality rules from `10_quality_governance` *are* tests — run them in CI on sampled data.
- **Model tests**: not "is accuracy > X" (data-dependent) but "does the pipeline run end-to-end on a fixture," "does prediction latency meet the SLA," "does the model reject malformed inputs."
- **Golden datasets**: a fixed small dataset with expected outputs catches regressions when refactoring pipelines.
- **The notebook exception**: exploratory notebooks legitimately skip tests; the code that graduates to modules gets tests at graduation — that is the boundary rule from §9.3.

The meta-lesson across this entire chapter is that tooling choices are secondary to discipline. The same pandas + scikit-learn + Jupyter stack that produces fragile, unreproducible notebooks in one team produces reliable, tested, versioned pipelines in another — the difference is entirely in the working agreements: locked environments, logged experiments, tested transformations, versioned data, and the humility to treat notebooks as scaffolding rather than architecture.
