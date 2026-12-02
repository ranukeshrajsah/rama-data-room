---
title: "20.11 — Research Compute Scheduling and Resource Economics at Scale"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/11_compute_scheduling.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.11 — Research Compute Scheduling and Resource Economics at Scale

## 1. Scheduling as a Research Productivity Problem

Quant research groups share finite compute: GPU clusters, large-memory
nodes, storage bandwidth, and cloud budgets. How jobs are scheduled —
who gets the GPUs, when, and at what cost — directly determines research
throughput. Poor scheduling wastes GPU-hours on stale jobs, starves
exploratory work behind long training runs, and forces researchers to
hoard resources "just in case." This chapter covers scheduling systems
(SLURM backfill, Kubernetes batch, cloud spot markets), priority and
fair-share policies, GPU time-sharing and MIG, and the economics of
research compute allocation.

## 2. Scheduling Systems

### 2.1 SLURM scheduling policies

- **FIFO** — simplest; first-come first-served.
- **Fair-share (multifactor)** — priority = job age × fairshare ratio /
  usage; groups that under-use their allocation get priority.
- **Backfill** — small jobs fill gaps in the schedule without delaying
  large jobs (SLURM's `sched/backfill` plugin).
- **Preemption** — high-priority jobs can preempt low-priority ones
  (`PreemptType=preempt/qos`, `PreemptMode=REQUEUE`).

Backfill example: a 64-GPU job is queued; meanwhile sixteen 4-GPU jobs
sneak into the reservation window if they finish before the big job
starts. This typically raises utilization from ~70% to ~90%+.

### 2.2 Kubernetes batch

For containerized research workloads, Kubernetes offers:

- **Jobs/CronJobs** — batch execution with retries and backoff limits.
- **Kueue** — Kubernetes-native job queue with cohorts, fair-share, and
  workload borrowing across queues (successor to volcano/admission
  controllers).
- **Volcano/YuniKorn** — gang scheduling: all-or-nothing allocation for
  distributed training jobs.

Gang scheduling matters for multi-GPU training: a job needing 8 GPUs
must get all 8 simultaneously; partial allocation wastes GPUs on idle
workers waiting for peers.

### 2.3 Cloud schedulers and spot markets

- **AWS Batch / GCP Batch** — managed job queues with spot/on-demand
  mix; automatic retry on spot interruption.
- **Spot fleets** — diversified instance pools; interruption rates vary
  by instance type and AZ. GPU spot interruption rates are higher than
  CPU but still often <5%/hour for popular types.
- **Checkpoint/resume** — spot-tolerant frameworks (PyTorch Lightning,
  Ray Train) save state every N steps; interruption costs only the
  steps since last checkpoint.

## 3. GPU Sharing and Fractional Allocation

### 3.1 MIG (Multi-Instance GPU)

NVIDIA A100/H100 support MIG: partition one GPU into up to 7 isolated
instances (e.g., 1g.5gb slices with dedicated SMs and memory). Ideal for
small models or inference serving where a full GPU is wasteful.

### 3.2 Time-slicing and MPS

- **Time-slicing** — multiple processes share a GPU via context switching;
  cheap but causes jitter (bad for latency-sensitive work).
- **MPS (Multi-Process Service)** — concurrent kernels from multiple
  processes; better utilization than time-slicing for compatible
  workloads, still shares SMs.

### 3.3 When to share

Share GPUs for: hyperparameter sweeps of small models, inference serving,
interactive notebooks. Don't share for: large training runs, latency-
critical inference, memory-bound workloads exceeding slice memory.

## 4. Priority, Quotas, and Fairness

### 4.1 QoS classes and priorities

Assign jobs to tiers:

- **Production/urgent** — trading signals, live calibration, deadline jobs.
- **Interactive** — researcher notebooks and debugging.
- **Batch** — sweeps, training runs, backtests.

Each tier gets a share of cluster capacity; lower tiers fill idle capacity
via backfill.

### 4.2 Quotas and chargeback

- **Per-group quotas** — max GPUs, CPU-hours, storage per team.
- **Chargeback/showback** — attribute costs to groups for budgeting;
  showback (report-only) avoids perverse incentives early on.
- **Budget alerts** — notify PI when group spend exceeds threshold.

### 4.3 Fairness vs utilization

Pure fairness (equal shares) wastes resources when a group is idle;
pure utilization (greedy) starves small groups. The practical answer is
work-conserving fair-share: idle capacity is lent out, reclaimed when the
owner submits work.

## 5. Storage and I/O Scheduling

Compute is often not the bottleneck — storage bandwidth is:

- **Parallel filesystems** (Lustre, GPFS, WEKA) deliver 10–100+ GB/s
  aggregate; training jobs that checkpoint large models can saturate them.
- **Caching tiers** — NVMe burst buffers absorb checkpoint spikes;
  warm datasets live on NVMe, cold archives on object storage.
- **Data locality** — schedule jobs on nodes near their data (Kubernetes
  topology-aware scheduling, SLURM `--constraint` on network locality).

A well-known pathology: 512-GPU training jobs spending 30% of wall-clock
time waiting on checkpoint writes to a slow filesystem. Fix: async
checkpointing to local NVMe + background flush to shared storage.

## 6. Economics of Research Compute

### 6.1 Cost per experiment

Track unit economics:

$$\text{Cost per experiment} = \frac{\text{GPU-hours} \times \text{price/hr}}
{\text{experiments completed}}.$$

If a sweep of 100 configs takes 200 GPU-hours at $3/hr spot = $600 → $6 per
experiment. If failed/duplicated runs inflate GPU-hours 3×, true cost is
$18/experiment — instrumentation matters.

### 6.2 Spot vs on-demand decision

Use spot when: job is checkpointable, runtime < spot interruption MTBF,
failure cost < spot savings. Use on-demand when: job is short (<1h),
non-checkpointable, deadline-critical, or interruption probability ×
restart cost exceeds savings. Mixed strategy: spot for sweeps, on-demand
for final training runs.

### 6.3 Right-sizing GPU types

Not all jobs need H100s: small models train fine on A10/L4 ($0.5–1/hr);
large language model training needs H100 NVL or B200. Match GPU tier to
model size — a 10× price premium for 1.5× speedup is a bad trade unless
time-to-result is the binding constraint.

## 7. Worked Example: Cluster Utilization Audit

A 64-GPU cluster shows 45% average utilization. Analysis:

- 20% idle: no jobs queued (overnight gaps).
- 15% idle: jobs waiting for full-node allocations (gang scheduling gap).
- 10% idle: stragglers — one slow worker holding 8 GPUs while peers idle.

Fixes: backfill small jobs into gaps; adopt elastic gang scheduling;
implement straggler detection (kill/restart slowest worker after median
completion × 1.5). Result: utilization 45% → 75%, effective capacity +67%
at zero hardware cost.

## 8. Key References

- SLURM documentation (`slurm.schedmd.com`) — scheduling plugins, backfill,
  fair-share, preemption.
- Kubernetes Kueue documentation; Volcano scheduler documentation.
- NVIDIA MIG user guide; MPS documentation.
- AWS Spot Instance Advisor; GCP preemptible VM pricing.
- *Designing Data-Intensive Applications* (Kleppmann) — batch vs stream.
