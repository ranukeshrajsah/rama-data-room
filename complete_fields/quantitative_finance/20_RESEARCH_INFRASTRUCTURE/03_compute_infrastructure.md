---
title: "20.03 — Compute Infrastructure: Clusters, Cloud, and Economics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/03_compute_infrastructure.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.03 — Compute Infrastructure: Clusters, Cloud, and Economics

## 1. The Compute Landscape for Quantitative Research

Quantitative research is compute-hungry: backtesting thousands of strategies,
Monte Carlo simulations with millions of paths, ML model training on large
datasets, and high-frequency data processing all demand significant compute
resources. The infrastructure choices — local workstations, on-premise
clusters, HPC facilities, or cloud platforms — involve trade-offs between
cost, performance, flexibility, and control.

This chapter maps the compute landscape: hardware tiers (CPU, GPU, FPGA),
cluster architectures, cloud providers (AWS, GCP, Azure), pricing models,
and the economic decision framework for choosing infrastructure.

## 2. Hardware Tiers

### 2.1 CPU-only workloads

For backtesting, data processing, econometrics, and most research:

- **Workstation** — 16–64 cores, 128–512 GB RAM, ~$5k–50k. Good for
  individual researchers.
- **Server** — 64–128 cores, 512 GB–2 TB RAM, ~$20k–200k. Good for small
  teams.
- **HPC node** — 128–256 cores, 1–4 TB RAM, ~$50k–500k. Good for
  parameter sweeps and large-scale simulations.

CPU performance depends on:
- **Core count** — more cores for parallel workloads.
- **Clock speed** — higher GHz for single-threaded performance.
- **Cache size** — larger L3 cache for data-intensive workloads.
- **Memory bandwidth** — critical for numerical computing.

### 2.2 GPU workloads

For Monte Carlo, deep learning, and large-scale numerical computing:

- **Consumer GPU** — RTX 4090/5090, 24–32 GB VRAM, ~$1.5k–3k. Good for
  individual researchers, limited by driver restrictions in datacenters.
- **Data center GPU** — A100 (40/80 GB), H100 (80 GB), ~$10k–30k each.
  Good for production ML and large-scale simulation.
- **Multi-GPU server** — 8× A100/H100, ~$200k–500k. Good for distributed
  training and large-scale Monte Carlo.

GPU performance depends on:
- **FP64/FP32/FP16 throughput** — for numerical accuracy vs speed.
- **Memory bandwidth** — critical for data-intensive workloads.
- **NVLink** — GPU-to-GPU communication for multi-GPU workloads.
- **Tensor cores** — for ML training acceleration.

### 2.3 FPGA and specialized hardware

For ultra-low-latency trading and custom algorithms:

- **FPGA cards** — Xilinx Alveo, Intel Stratix, ~$5k–50k. Good for
  feed handling, order routing, simple strategies.
- **SmartNICs** — Mellanox BlueField, AMD/Xilinx Alveo, ~$2k–10k. Good
  for kernel bypass and network offload.

## 3. Cluster Architectures

### 3.1 Beowulf clusters

The classic HPC architecture: head node + compute nodes + shared storage +
fast interconnect (InfiniBand or high-speed Ethernet).

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Head Node  │────▶│ Compute 1   │     │ Compute 2   │
│  (login,    │     │ (CPU/GPU)   │     │ (CPU/GPU)   │
│   scheduler)│     │             │     │             │
└─────────────┘     └─────────────┘     └─────────────┘
       │                   │                   │
       └───────────────────┴───────────────────┘
                           │
                    ┌─────────────┐
                    │  Shared     │
                    │  Storage    │
                    │  (NFS/Lustre)│
                    └─────────────┘
```

- **Head node** — runs scheduler (SLURM, PBS), login, monitoring.
- **Compute nodes** — run jobs, no direct user access.
- **Interconnect** — InfiniBand for low-latency, high-bandwidth; Ethernet
  for cost-effective.
- **Storage** — shared filesystem (NFS, Lustre, BeeGFS) or object storage
  (S3, MinIO).

### 3.2 Cloud clusters

Cloud providers offer virtual clusters:

- **AWS** — EC2 instances + EBS/EFS/S3 storage + VPC networking.
- **GCP** — Compute Engine + Persistent Disk + Cloud Storage.
- **Azure** — Virtual Machines + Managed Disks + Blob Storage.

Cloud clusters offer:
- **Elasticity** — scale up/down on demand.
- **No upfront cost** — pay per use.
- **Global reach** — data centers worldwide.
- **Managed services** — Kubernetes, batch processing, ML platforms.

### 3.3 Hybrid and multi-cloud

- **Hybrid** — on-premise + cloud burst for peak workloads.
- **Multi-cloud** — use multiple providers for redundancy or best-of-breed
  services.

## 4. Cloud Provider Comparison

### 4.1 AWS

**Strengths:**
- Largest market share, most services.
- EC2 instance variety (CPU, GPU, FPGA, Inferentia).
- SageMaker for ML, Batch for HPC, EMR for big data.
- Extensive documentation and community.

**Weaknesses:**
- Complex pricing, easy to incur unexpected costs.
- Vendor lock-in with proprietary services.
- GPU availability can be limited during peak demand.

**Pricing (rough estimates):**
- CPU instance (c5.4xlarge, 16 vCPU, 32 GB): ~$0.68/hr on-demand.
- GPU instance (p3.2xlarge, 1× V100): ~$3.06/hr on-demand.
- GPU instance (p4d.24xlarge, 8× A100): ~$32.77/hr on-demand.
- Spot instances: 50–90% discount but can be interrupted.

### 4.2 GCP

**Strengths:**
- Strong in data analytics (BigQuery, Dataflow).
- TPUs for ML training (often cheaper than GPUs).
- Preemptible VMs for cost-effective batch jobs.
- Kubernetes Engine (GKE) is mature.

**Weaknesses:**
- Smaller market share than AWS.
- Fewer instance types than AWS.
- Some services less mature than AWS equivalents.

**Pricing (rough estimates):**
- CPU instance (n2-standard-16, 16 vCPU, 64 GB): ~$0.78/hr on-demand.
- GPU instance (a2-highgpu-1g, 1× A100): ~$3.67/hr on-demand.
- TPU v3-8: ~$8.00/hr on-demand.
- Preemptible: 60–91% discount.

### 4.3 Azure

**Strengths:**
- Strong enterprise integration (Active Directory, Office 365).
- Good GPU availability (NC-series instances).
- Azure ML for ML workflows.
- Hybrid cloud capabilities (Azure Stack).

**Weaknesses:**
- Pricing can be higher than AWS/GCP.
- Some services less mature than AWS.
- Smaller community than AWS.

**Pricing (rough estimates):**
- CPU instance (D16s_v3, 16 vCPU, 64 GB): ~$0.77/hr on-demand.
- GPU instance (NC6s_v3, 1× V100): ~$3.06/hr on-demand.
- GPU instance (ND96amsr_A100_v4, 8× A100): ~$27.20/hr on-demand.

## 5. Pricing Models and Cost Optimization

### 5.1 Pricing models

- **On-demand** — pay per hour, no commitment. Most expensive.
- **Reserved instances** — 1–3 year commitment, 30–60% discount.
- **Spot/preemptible** — bid-based, 50–90% discount, can be interrupted.
- **Savings plans** — commit to consistent usage, 20–30% discount.
- **Serverless** — pay per execution (Lambda, Cloud Functions).

### 5.2 Cost optimization strategies

1. **Right-size instances** — don't use a 64-core instance for a 4-core
   workload.
2. **Use spot instances** — for fault-tolerant batch jobs.
3. **Reserved instances** — for predictable baseline workloads.
4. **Auto-scaling** — scale up for peak, down for off-peak.
5. **Storage tiering** — hot (SSD) for active data, cold (S3 Glacier)
   for archives.
6. **GPU scheduling** — time-share GPUs for small jobs, dedicate for
   large jobs.
7. **Monitoring** — track actual usage, identify waste.

### 5.3 Total cost of ownership (TCO)

When comparing on-premise vs cloud:

**On-premise costs:**
- Hardware: $50k–500k upfront.
- Power/cooling: $5k–20k/year.
- Maintenance: $10k–50k/year.
- Staff: $100k–200k/year (sysadmin).
- Depreciation: 3–5 year lifespan.

**Cloud costs:**
- Compute: $0.50–30/hour depending on instance.
- Storage: $0.02–0.20/GB/month.
- Data transfer: $0.02–0.10/GB.
- Management overhead: included.

**Break-even analysis:** For a 64-core server running 24/7, on-premise
costs ~$50k/year vs cloud ~$30k/year. For bursty workloads, cloud is
usually cheaper. For steady-state HPC, on-premise can be cheaper over
3–5 years.

## 6. Network and Storage Considerations

### 6.1 Network bandwidth

- **Within cluster** — InfiniBand (100–400 Gbps) for HPC, 10–100 Gbps
  Ethernet for cloud.
- **To storage** — 10–100 Gbps for parallel filesystems, 1–10 Gbps for
  cloud block storage.
- **Internet** — 1–10 Gbps for data transfer.

### 6.2 Storage types

- **Parallel filesystem** — Lustre, BeeGFS, GPFS for HPC.
- **Network filesystem** — NFS for simple sharing.
- **Object storage** — S3, GCS, Azure Blob for archives and datasets.
- **Block storage** — EBS, Persistent Disk for databases.

### 6.3 Data locality

For large datasets, data locality matters:

- **Compute near data** — move compute to data, not data to compute.
- **Cached data** — keep frequently accessed data in fast storage.
- **Compression** — reduce storage and transfer costs.

## 7. Security and Compliance

### 7.1 Data security

- **Encryption at rest** — encrypt stored data (AES-256).
- **Encryption in transit** — TLS for network traffic.
- **Access control** — IAM roles, least privilege.
- **Audit logging** — track all access and changes.

### 7.2 Compliance

- **SOC 2** — security, availability, confidentiality.
- **ISO 27001** — information security management.
- **GDPR** — data protection (EU).
- **HIPAA** — healthcare data (if applicable).
- **PCI DSS** — payment card data (if applicable).

### 7.3 Air-gapped environments

For sensitive research or regulatory requirements:

- **On-premise clusters** — no internet access.
- **Private cloud** — dedicated infrastructure.
- **Air-gapped VMs** — cloud VMs without internet access.

## 8. Worked Example: Choosing Infrastructure for a Research Team

**Scenario:** 5-person quant research team, 50 backtest strategies,
parameter sweeps of 1000 configurations, daily data processing.

**Option A: On-premise cluster**
- 2 servers, each 64 cores, 512 GB RAM, 4× A100 GPUs.
- Cost: $200k upfront + $30k/year operating.
- 3-year TCO: $290k.

**Option B: AWS cloud**
- 2× p4d.24xlarge (8× A100 each) for GPU workloads: $65/day.
- 4× c5.4xlarge (16 vCPU) for CPU workloads: $65/day.
- Total: $130/day × 365 = $47k/year.
- 3-year TCO: $142k + data transfer costs.

**Option C: Hybrid**
- On-premise for baseline workloads: $200k + $30k/year.
- Cloud burst for peak: $10k/year.
- 3-year TCO: $320k.

**Recommendation:** Option B (cloud) is cheaper for this scale and offers
elasticity. If the team grows to 20+ people or workloads become
steady-state, on-premise may be more cost-effective.

## 9. Anti-Patterns in Compute Infrastructure

1. **Over-provisioning** — paying for resources you don't use.
2. **Under-provisioning** — jobs queue for hours waiting for resources.
3. **No monitoring** — can't identify bottlenecks or waste.
4. **Vendor lock-in** — using proprietary services that can't be migrated.
5. **Ignoring data transfer costs** — moving data between cloud and
   on-premise can be expensive.
6. **No disaster recovery** — single point of failure.

## 10. Key References

- AWS documentation; GCP documentation; Azure documentation.
- *Site Reliability Engineering* (Google) — infrastructure best practices.
- TOP500 supercomputer rankings.
- Green500 energy-efficient supercomputers.
- Various cloud pricing calculators and comparison sites.
