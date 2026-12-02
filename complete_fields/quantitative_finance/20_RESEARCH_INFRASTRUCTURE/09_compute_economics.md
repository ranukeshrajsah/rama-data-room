---
title: "20.09 — Compute Economics: Cost Optimization and Resource Allocation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/09_compute_economics.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.09 — Compute Economics: Cost Optimization and Resource Allocation

## 1. The Economics of Quantitative Research Computing

Quantitative research is compute-intensive: backtesting, Monte Carlo
simulation, machine learning training, and data processing consume
significant compute resources. The economics of compute — what to buy,
what to rent, how to allocate resources, and how to optimize costs —
directly impact research productivity and profitability.

This chapter covers compute economics: cost models for different
infrastructure options, pricing strategies (on-demand vs reserved vs
spot), resource allocation and scheduling, and the economic decision
framework for compute investments.

## 2. Cost Models

### 2.1 On-premise costs

**Capital expenditure (CapEx):**

- **Servers** — $20k–500k depending on configuration.
- **Storage** — $5k–100k for NAS/SAN.
- **Network** — $10k–100k for switches, cabling.
- **Power/cooling** — $5k–50k for UPS, cooling.

**Operational expenditure (OpEx):**

- **Power** — $0.10–0.30/kWh × 24/7 × 365.
- **Cooling** — proportional to power consumption.
- **Maintenance** — 10–15% of CapEx per year.
- **Staff** — sysadmin, HPC engineer ($100k–200k/year).
- **Depreciation** — 3–5 year useful life.

**Example: 64-core server with 4× A100 GPUs**

- CapEx: $200k
- Power: 2000W × 24h × 365 × $0.15/kWh = $2,628/year
- Cooling: $1,000/year
- Maintenance: $20,000/year
- Staff (amortized): $50,000/year
- **Total: ~$74k/year or ~$200k over 3 years**

### 2.2 Cloud costs

**Compute:**

- **CPU instances** — $0.10–5.00/hour depending on size.
- **GPU instances** — $1.00–30.00/hour depending on GPU type.
- **Spot instances** — 50–90% discount but interruptible.

**Storage:**

- **Object storage** — $0.02–0.20/GB/month.
- **Block storage** — $0.08–0.20/GB/month.
- **Archive storage** — $0.001–0.01/GB/month.

**Data transfer:**

- **Internet egress** — $0.02–0.10/GB.
- **Inter-region** — $0.01–0.05/GB.
- **Inter-AZ** — $0.01/GB.

**Example: 8× A100 GPU instance (AWS p4d.24xlarge)**

- On-demand: $32.77/hour
- Reserved (1 year): ~$20/hour
- Spot: ~$10/hour (interruptible)
- **Monthly (730 hours): $7,300–24,000**

### 2.3 Hybrid costs

**On-premise baseline + cloud burst:**

- **Baseline:** On-premise for steady-state workloads.
- **Burst:** Cloud for peak workloads (parameter sweeps, large-scale
  simulations).

**Example:**

- On-premise: $74k/year for baseline.
- Cloud burst: $10k/year for peak workloads.
- **Total: $84k/year** vs $150k/year all-cloud.

## 3. Pricing Strategies

### 3.1 On-demand

Pay per hour, no commitment. Most flexible, most expensive.

**Use when:**
- Unpredictable workloads.
- Short-term projects.
- Need for latest hardware.

**Example:** $32.77/hour for 8× A100 = $23,926/month if run 24/7.

### 3.2 Reserved instances

1–3 year commitment, 30–60% discount.

**Use when:**
- Predictable baseline workloads.
- Long-term projects.
- Budget certainty needed.

**Example:** $20/hour for 8× A100 = $14,600/month (39% discount).

### 3.3 Spot/preemptible instances

Bid-based pricing, 50–90% discount, can be interrupted.

**Use when:**
- Fault-tolerant workloads (batch jobs, parameter sweeps).
- Cost-sensitive projects.
- Can checkpoint and resume.

**Example:** $10/hour for 8× A100 = $7,300/month (69% discount).

**Risk:** Instance can be terminated with 30 seconds notice; need
checkpointing and retry logic.

### 3.4 Savings plans

Commit to consistent usage (e.g., $10/hour for 1 year), get 20–30% discount.

**Use when:**
- Steady-state workloads.
- Want flexibility to choose instance types.
- Longer commitment than reserved instances.

### 3.5 Serverless

Pay per execution (Lambda, Cloud Functions).

**Use when:**
- Event-driven workloads.
- Infrequent executions.
- Don't want to manage servers.

**Example:** $0.20 per 1M requests + $0.0000166667 per GB-second.

## 4. Resource Allocation and Scheduling

### 4.1 Job scheduling

For shared compute resources, job scheduling optimizes utilization:

- **SLURM** — HPC cluster scheduler.
- **Kubernetes** — container orchestration.
- **Airflow/Prefect** — workflow orchestration.

**Scheduling strategies:**

- **FIFO** — first-come, first-served.
- **Priority** — high-priority jobs first.
- **Fair-share** — allocate resources proportionally.
- **Backfill** — fill gaps with small jobs.

### 4.2 Resource quotas

Set quotas to prevent resource hogging:

```yaml
# Kubernetes ResourceQuota
apiVersion: v1
kind: ResourceQuota
metadata:
  name: compute-quota
spec:
  hard:
    requests.cpu: "100"
    requests.memory: 200Gi
    limits.cpu: "200"
    limits.memory: 400Gi
```

### 4.3 Autoscaling

Automatically scale resources based on demand:

```yaml
# Kubernetes Horizontal Pod Autoscaler
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: quant-app-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: quant-app
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

### 4.4 Spot instance strategies

For cost-sensitive workloads:

```python
# Use spot instances with fallback
try:
    instance = ec2.run_instances(
        ImageId='ami-12345678',
        InstanceType='p4d.24xlarge',
        SpotPrice='10.00',  # Max bid
        InstanceMarketOptions={
            'MarketType': 'spot',
            'SpotOptions': {
                'MaxPrice': '10.00',
                'SpotInstanceType': 'one-time'
            }
        }
    )
except ClientError as e:
    # Fallback to on-demand if spot unavailable
    instance = ec2.run_instances(
        ImageId='ami-12345678',
        InstanceType='p4d.24xlarge'
    )
```

## 5. Economic Decision Framework

### 5.1 Build vs buy vs rent

**Build (on-premise):**

- **Pros:** Control, no recurring costs, data stays on-premise.
- **Cons:** High upfront cost, maintenance burden, less flexible.

**Buy (reserved instances):**

- **Pros:** Predictable costs, discount, dedicated resources.
- **Cons:** Commitment, less flexible, still pay for idle time.

**Rent (on-demand/spot):**

- **Pros:** Flexibility, no upfront cost, pay for what you use.
- **Cons:** Higher per-unit cost, potential interruption (spot).

### 5.2 Break-even analysis

**Example: GPU cluster for ML training**

- **On-premise:** $200k CapEx + $74k/year OpEx = $422k over 3 years.
- **Cloud on-demand:** $32.77/hour × 24h × 365 × 3 = $859k.
- **Cloud reserved:** $20/hour × 24h × 365 × 3 = $525k.
- **Cloud spot:** $10/hour × 24h × 365 × 3 = $263k (but interruptible).

**Break-even:** On-premise vs cloud reserved at ~2.5 years of 24/7 usage.

### 5.3 ROI calculation

**Example: Parameter sweep for strategy research**

- **Cost:** 1000 backtests × 1 hour × $0.50/hour (CPU) = $500.
- **Benefit:** Find strategy with 2% higher Sharpe.
- **Value:** 2% Sharpe improvement on $10M AUM = $200k/year additional return.
- **ROI:** $200k / $500 = 400× return on compute investment.

## 6. Cost Optimization Strategies

### 6.1 Right-sizing

Don't use a 64-core instance for a 4-core workload:

- **Monitor utilization** — identify over-provisioned resources.
- **Downsize** — use smaller instances where possible.
- **Autoscale** — scale up for peak, down for off-peak.

### 6.2 Spot instance strategies

- **Checkpointing** — save state periodically for spot interruptions.
- **Retry logic** — automatically restart interrupted jobs.
- **Fallback** — use on-demand if spot unavailable.

### 6.3 Storage optimization

- **Tiered storage** — hot (SSD) for active data, cold (S3 Glacier)
  for archives.
- **Compression** — reduce storage costs.
- **Lifecycle policies** — automatically delete old data.

### 6.4 GPU optimization

- **Mixed precision** — use FP16 for training, FP32 for inference.
- **Model quantization** — reduce model size for faster inference.
- **Batch size tuning** — optimize GPU utilization.

### 6.5 Monitoring and alerting

- **Cost monitoring** — track spending by service, project, team.
- **Utilization monitoring** — identify idle resources.
- **Budget alerts** — notify when approaching budget limits.

## 7. Worked Example: Optimizing Research Compute Costs

**Scenario:** Quant research team, 10 researchers, 50 backtest
strategies, parameter sweeps of 1000 configurations, daily data
processing.

**Current state:**
- 5× c5.4xlarge instances (16 vCPU each) running 24/7.
- Cost: 5 × $0.68/hour × 24 × 365 = $29,808/year.
- Utilization: 30% average (mostly idle).

**Optimization:**

1. **Right-size:** Use c5.2xlarge (8 vCPU) instead of c5.4xlarge.
   - Cost: 5 × $0.34/hour × 24 × 365 = $14,904/year (50% savings).

2. **Autoscale:** Scale down to 2 instances during off-peak (nights/weekends).
   - Savings: 40% of compute time → additional $5,962/year savings.

3. **Spot instances:** Use spot for parameter sweeps.
   - Spot price: $0.17/hour (50% discount).
   - Savings: $7,452/year.

**Total savings:** $22,322/year (75% reduction).

**New cost:** $7,486/year for same workload.

## 8. Anti-Patterns in Compute Economics

1. **Over-provisioning** — paying for resources you don't use.
2. **Under-provisioning** — jobs queue for hours waiting for resources.
3. **No cost monitoring** — can't identify waste.
4. **Ignoring spot instances** — missing 50–90% savings.
5. **No autoscaling** — paying for idle resources.
6. **Vendor lock-in** — using proprietary services that can't be migrated.
7. **No budget alerts** — surprise bills.

## 9. Key References

- AWS Pricing Calculator; GCP Pricing Calculator; Azure Pricing Calculator.
- *Site Reliability Engineering* (Google) — cost optimization.
- *The DevOps Handbook* (Kim et al.) — cloud economics.
- Various cloud cost optimization guides and tools.
- `kubecost` — Kubernetes cost monitoring.
- `cloud custodian` — cloud resource management.
