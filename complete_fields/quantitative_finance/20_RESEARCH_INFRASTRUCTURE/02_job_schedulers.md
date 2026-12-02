---
title: "20.02 — Job Schedulers and Workflow Orchestration: SLURM, Airflow, Prefect"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/02_job_schedulers.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.02 — Job Schedulers and Workflow Orchestration: SLURM, Airflow, Prefect

## 1. The Need for Workflow Orchestration in Quant Research

Quantitative research workflows are rarely single scripts. A typical research
pipeline involves:

1. **Data ingestion** — download market data from vendor APIs, parse files,
   validate quality.
2. **Data processing** — clean, normalize, feature engineering, store in
   database or parquet files.
3. **Model training** — run backtests, calibrate models, train ML models.
4. **Evaluation** — compute metrics, generate reports, visualizations.
5. **Deployment** — update production models, notify stakeholders.

Each step may depend on previous steps, run on different machines, take
minutes to hours, and need to be retried on failure. Manually orchestrating
these steps is error-prone and doesn't scale. **Workflow orchestration
tools** automate scheduling, dependency management, retry logic, and
monitoring.

This chapter covers the three dominant categories: HPC schedulers (SLURM),
workflow orchestrators (Apache Airflow, Prefect), and cloud-native solutions
(AWS Step Functions, Google Cloud Composer, Azure Data Factory).


## 2. SLURM: Simple Linux Utility for Resource Management

### 2.1 Overview

SLURM is the dominant workload manager for high-performance computing (HPC)
clusters. It schedules jobs (batch scripts) on compute nodes, manages resource
allocation (CPUs, GPUs, memory), and handles job dependencies.

### 2.2 Basic usage

```bash
#!/bin/bash
#SBATCH --job-name=backtest
#SBATCH --output=logs/backtest_%j.out
#SBATCH --error=logs/backtest_%j.err
#SBATCH --time=24:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --gres=gpu:1

# Load environment
module load python/3.11
module load cuda/12.1

# Run backtest
python backtest.py --strategy momentum --universe sp500 --start 2020-01-01 --end 2023-12-31
```

Submit job:

```bash
sbatch backtest.sh
```

### 2.3 Job arrays

Run the same job with different parameters:

```bash
#!/bin/bash
#SBATCH --array=0-99%10  # 100 jobs, max 10 concurrent
#SBATCH --job-name=param_sweep

PARAM_ID=$SLURM_ARRAY_TASK_ID
python train.py --param_id $PARAM_ID
```

```bash
sbatch --array=0-99%10 sweep.sh
```

### 2.4 Job dependencies

Chain jobs with dependencies:

```bash
# Submit data preprocessing job
DATA_JOB=$(sbatch --parsable preprocess.sh)

# Submit training job that depends on data job
TRAIN_JOB=$(sbatch --parsable --dependency=afterok:$DATA_JOB train.sh)

# Submit evaluation job that depends on training job
EVAL_JOB=$(sbatch --parsable --dependency=afterok:$TRAIN_JOB evaluate.sh)
```

### 2.5 Interactive jobs

For debugging or interactive work:

```bash
salloc --nodes=1 --ntasks=1 --cpus-per-task=8 --mem=32G --time=4:00:00
# Once allocated, run commands on the node
srun python interactive_analysis.py
```

### 2.6 SLURM for quant research

SLURM is ideal for:

- **Parameter sweeps** — hundreds of backtest configurations.
- **Monte Carlo simulations** — embarrassingly parallel path generation.
- **Model training** — distributed training across multiple GPUs.
- **Batch processing** — nightly data pipelines.

Limitations: SLURM is cluster-focused, not designed for dynamic workflows
with complex dependencies or web-based monitoring.

## 3. Apache Airflow

### 3.1 Overview

Airflow is a platform for programmatically authoring, scheduling, and
monitoring workflows. It uses Directed Acyclic Graphs (DAGs) to define
task dependencies and schedules.

### 3.2 Basic DAG

```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'quant-team',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': True,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

with DAG('daily_research_pipeline',
         default_args=default_args,
         schedule_interval='@daily',
         catchup=False) as dag:
    
    def download_data(**context):
        # Download market data
        pass
    
    def process_data(**context):
        # Clean and process data
        pass
    
    def train_model(**context):
        # Train ML model
        pass
    
    def evaluate_model(**context):
        # Evaluate and generate report
        pass
    
    t1 = PythonOperator(task_id='download_data', python_callable=download_data)
    t2 = PythonOperator(task_id='process_data', python_callable=process_data)
    t3 = PythonOperator(task_id='train_model', python_callable=train_model)
    t4 = PythonOperator(task_id='evaluate_model', python_callable=evaluate_model)
    
    t1 >> t2 >> t3 >> t4
```

### 3.3 Airflow operators

- **PythonOperator** — run Python functions.
- **BashOperator** — run shell commands.
- **DockerOperator** — run Docker containers.
- **KubernetesPodOperator** — run Kubernetes pods.
- **S3ToLocalOperator** — transfer files from S3.
- **EmailOperator** — send emails.
- **SlackOperator** — send Slack messages.

### 3.4 Airflow for quant research

```python
from airflow.providers.amazon.aws.operators.s3 import S3ToLocalOperator
from airflow.operators.docker_operator import DockerOperator

def process_market_data(**context):
    """Process daily market data."""
    import pandas as pd
    # Read data
    df = pd.read_parquet('/data/market_data.parquet')
    # Process
    processed = df.groupby('symbol').apply(compute_features)
    # Save
    processed.to_parquet('/data/processed.parquet')

with DAG('quant_pipeline', schedule_interval='@daily') as dag:
    download = S3ToLocalOperator(
        task_id='download_data',
        bucket='market-data',
        key='daily/{{ ds }}.parquet',
        filename='/tmp/market_data.parquet',
    )
    
    process = PythonOperator(
        task_id='process_data',
        python_callable=process_market_data,
    )
    
    train = DockerOperator(
        task_id='train_model',
        image='quant-ml:latest',
        command='python train.py --data /data/processed.parquet',
        mounts=[{'type': 'bind', 'source': '/data', 'target': '/data'}],
    )
    
    download >> process >> train
```

### 3.5 Airflow UI and monitoring

Airflow provides a web UI for:

- Viewing DAG runs and task status.
- Triggering manual runs.
- Viewing logs for each task.
- Pausing/resuming DAGs.
- Setting up alerts (email, Slack, PagerDuty).

### 3.6 Airflow limitations

- **DAG complexity** — complex workflows with many branches can be hard to
  debug.
- **Dynamic DAGs** — generating DAGs dynamically is possible but complex.
- **Real-time processing** — Airflow is batch-oriented, not suited for
  streaming data.
- **Learning curve** — requires understanding of DAGs, operators, and
  Airflow's execution model.

## 4. Prefect

### 4.1 Overview

Prefect is a modern workflow orchestration tool designed to be simpler than
Airflow. It uses Python functions as tasks and flows, with automatic
dependency inference.

### 4.2 Basic flow

```python
from prefect import flow, task
from datetime import timedelta

@task(retries=3, retry_delay_seconds=60)
def download_data(date: str):
    """Download market data for a given date."""
    import pandas as pd
    df = pd.read_csv(f"s3://market-data/{date}.csv")
    return df

@task
def process_data(df):
    """Process market data."""
    # Clean and compute features
    return df.groupby('symbol').apply(compute_features)

@task
def train_model(data):
    """Train ML model."""
    model = train(data)
    return model

@flow(name="daily_pipeline", log_prints=True)
def daily_pipeline(date: str):
    """Daily research pipeline."""
    data = download_data(date)
    processed = process_data(data)
    model = train_model(processed)
    return model

# Run manually
daily_pipeline("2024-01-15")
```

### 4.3 Scheduling

```python
from prefect import flow
from prefect.deployments import Deployment
from prefect.server.schemas.schedules import CronSchedule

@flow
def daily_pipeline():
    ...

# Deploy with schedule
deployment = Deployment.build_from_flow(
    flow=daily_pipeline,
    name="daily",
    schedule=CronSchedule(cron="0 6 * * *"),  # 6 AM daily
)
deployment.apply()
```

### 4.4 Prefect vs Airflow

| Feature | Airflow | Prefect |
|---|---|---|
| Learning curve | Steeper | Gentler |
| DAG definition | Explicit DAG | Implicit via function calls |
| Dynamic workflows | Complex | Natural |
| UI | Mature | Modern, improving |
| Community | Larger | Growing |
| Enterprise features | Airflow 2.x | Prefect Cloud |

Prefect is often preferred for new projects due to its simpler API and
better support for dynamic workflows.

## 5. Cloud-Native Workflow Tools

### 5.1 AWS Step Functions

Serverless workflow orchestration on AWS:

```json
{
  "Comment": "Quant research pipeline",
  "StartAt": "DownloadData",
  "States": {
    "DownloadData": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-1:123456789012:function:downloadData",
      "Next": "ProcessData"
    },
    "ProcessData": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-1:123456789012:function:processData",
      "Next": "TrainModel"
    },
    "TrainModel": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:us-east-1:123456789012:function:trainModel",
      "End": true
    }
  }
}
```

### 5.2 Google Cloud Composer

Managed Airflow service on GCP. Same DAG syntax as Airflow, with GCP
integrations (BigQuery, GCS, Dataflow).

### 5.3 Azure Data Factory

Visual workflow designer with ADF pipelines. Good for Azure shops.

### 5.4 Dagster

Modern data orchestration with asset-based modeling. Growing in popularity
for data engineering workflows.

## 6. Choosing the Right Tool

| Use Case | Recommended Tool |
|---|---|
| HPC cluster, batch jobs | SLURM |
| Complex ETL pipelines | Airflow or Prefect |
| Dynamic workflows | Prefect |
| AWS-native | Step Functions |
| GCP-native | Cloud Composer |
| Data engineering focus | Dagster |
| Simple scripts | Cron + shell scripts |

## 7. Best Practices

### 7.1 Idempotency

Tasks should be idempotent: running them multiple times produces the same
result. Use deterministic outputs, check for existing results before
recomputing.

### 7.2 Error handling

- **Retry logic** — retry transient failures (network, API rate limits).
- **Dead letter queues** — route failed tasks for manual inspection.
- **Alerting** — notify on failure via email, Slack, PagerDuty.

### 7.3 Monitoring

- **Task duration** — track how long each task takes; alert on anomalies.
- **Data quality** — validate outputs (row counts, null rates, ranges).
- **Resource usage** — monitor CPU, memory, GPU utilization.

### 7.4 Testing

- **Unit tests** — test individual task functions.
- **Integration tests** — test task dependencies with mock data.
- **Dry runs** — test workflows with small data samples before production.

## 8. Anti-Patterns

1. **Monolithic DAGs** — one giant DAG that's hard to debug; break into
   smaller DAGs.
2. **No retry logic** — transient failures cause pipeline failures.
3. **Hardcoded parameters** — use configuration files or environment
   variables.
4. **No monitoring** — can't tell if pipeline is stuck or failing.
5. **Over-engineering** — using Airflow for simple cron jobs; use the
   simplest tool that works.

## 9. Key References

- SLURM documentation (`slurm.schedmd.com`).
- Apache Airflow documentation (`airflow.apache.org`).
- Prefect documentation (`docs.prefect.io`).
- AWS Step Functions documentation.
- Google Cloud Composer documentation.
- Dagster documentation (`docs.dagster.io`).
