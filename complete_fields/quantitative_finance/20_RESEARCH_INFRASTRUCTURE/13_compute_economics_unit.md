---
title: "20.13 — Research Compute Economics: Unit Economics, Chargeback, and Portfolio Optimization of Compute Spend"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/13_compute_economics_unit.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.13 — Research Compute Economics: Unit Economics, Chargeback, and Portfolio Optimization of Compute Spend

## 1. Compute as a Research Portfolio Problem

Research compute is a portfolio: finite budget allocated across projects
with uncertain payoffs. Like any portfolio, allocation should maximize
expected value, not just utilization. A $500k/year GPU cluster should be
treated as a capital allocation decision — projects compete for GPU-hours
on expected research value (probability of publishable/tradeable findings
× payoff), not on seniority or who asks first. This chapter develops the
economic framework: unit economics per experiment, cost attribution and
chargeback, portfolio-level optimization, and the organizational
governance of compute budgets.


## 2. Unit Economics of Experiments

### 2.1 Cost per completed experiment

Track fully-loaded cost:

$$C_{\text{exp}} = \frac{\text{GPU-hours} \times \text{loaded \$/hr} +
\text{storage + egress}}{\text{valid experiments completed}},$$

where "valid" excludes crashed, duplicated, and superseded runs. If a
sweep generates 500 runs but 40% crash on OOM and 20% are duplicates of
prior work, the true cost per unique result is 1.67× the naive figure.
Instrumentation (run IDs, lineage tracking) is what makes this
measurable.

### 2.2 Loaded cost of compute

Fully-loaded $/GPU-hour includes more than the instance price:

- Instance price (spot/on-demand/reserved).
- Storage (dataset reads, checkpoint writes).
- Network egress (multi-node training).
- Engineering time amortized (jobs that need babysitting cost more).
- Idle capacity allocated to the project.

A $2/hr A100 spot instance realistically costs $2.50–3.50/hr loaded for
a research workload with checkpointing, data loading, and engineer time.

### 2.3 Expected value per experiment

For a research portfolio, each experiment has:

- **Probability of success** $p$ (produces a usable result).
- **Payoff** $V$ if successful (publication value, strategy alpha, cost
  savings).
- **Expected value:** $EV = p \cdot V - C_{\text{exp}}$.

Projects should be ranked by EV per dollar, not by raw probability or
hype. A cheap 1-hour screening experiment with $p = 0.3$ often beats an
expensive 200-hour training run with $p = 0.5$ on EV/hour.

## 3. Chargeback and Cost Attribution

### 3.1 Chargeback models

- **Showback (report-only):** Teams see their usage costs but aren't
  billed — good starting point; builds awareness without perverse
  incentives.
- **Chargeback:** Actual internal billing; teams optimize spend. Risk:
  incentivizes under-investment in exploration.
- **Hybrid:** Chargeback for production/batch workloads, showback for
  research exploration.

### 3.2 Attribution granularity

Attribute costs to: user, project, job, GPU-hour, storage-GB. Kubernetes
labels + Prometheus metrics + cloud billing exports make this feasible.
Tools: OpenCost, Kubecost, AWS Cost Explorer + tags, custom Grafana
dashboards.

### 3.3 Budget governance

- **Team budgets:** Annual compute allocations per research group.
- **Project approvals:** Large runs (>1000 GPU-hours) require PI sign-off.
- **Quota alerts:** 80%/100% budget thresholds with automatic throttling.
- **Quarterly reviews:** Kill or continue projects based on EV tracking.

## 4. Portfolio Optimization of Compute

### 4.1 The allocation problem

Given budget $B$ and projects $i = 1..n$ with cost $c_i$ and expected
value $v_i$, the knapsack problem:

$$\max \sum_i v_i x_i \quad \text{s.t.} \quad \sum_i c_i x_i \leq B, \quad
x_i \in \{0,1\}.$$

With uncertainty, use expected values and re-optimize quarterly as
results arrive — a multi-armed bandit structure where each project is an
arm with uncertain payoff.

### 4.2 Exploration vs exploitation

Research compute should fund both:

- **Exploitation:** Known-good projects (funded strategies, proven models).
- **Exploration:** High-variance bets (new data sources, novel
  architectures) with low $p$ but high $V$.

A reasonable heuristic: 70% exploitation, 30% exploration — matching the
70/20/10 innovation portfolio framework. Pure exploitation misses
breakthroughs; pure exploration wastes resources.

### 4.3 Stage-gate funding

Instead of funding projects for their full duration, gate funding at
milestones:

1. **Proposal:** ~10 GPU-hours for feasibility study.
2. **Gate 1:** Data validation + baseline → 100 GPU-hours.
3. **Gate 2:** Promising results → 1000 GPU-hours.
4. **Gate 3:** Production candidate → full funding.

Each gate requires demonstrated EV improvement — kills zombie projects
early.

## 5. Spot Markets and Compute Arbitrage

### 5.1 Spot as a research strategy

Spot instances are 50–90% cheaper but interruptible. For research:

- **Checkpointing is mandatory:** Every N steps, save state to durable
  storage; on interruption, resume from last checkpoint.
- **Interruption modeling:** Spot interruption rates vary by instance
  type, region, and time of day — schedule fault-tolerant jobs on
  historically stable pools.
- **Mixed fleets:** Run 80% of sweep on spot, reserve 20% on-demand for
  deadline-critical final runs.

### 5.2 Multi-cloud arbitrage

GPU prices differ across clouds and regions by 2–3×. A research
scheduler that routes jobs to the cheapest available capacity (subject
to data locality and egress costs) can cut compute spend 30–50%. Tools:
SkyPilot, dstack, or custom schedulers with spot instance advisors.

## 6. Worked Example: Compute Budget Allocation

**Budget:** $1M/year for a 10-person quant research group.

**Allocation:**

- **40% ($400k):** Production research infrastructure — data pipelines,
  backtesting cluster, storage.
- **35% ($350k):** Project compute — sweeps, training runs, simulations.
- **15% ($150k):** Exploration — high-risk bets, new data sources.
- **10% ($100k):** Reserve — burst capacity, unexpected opportunities.

**Within project compute, stage-gate:**

- 50 projects proposed → 20 pass Gate 1 → 8 pass Gate 2 → 3 get full
  funding.
- Average cost per project: $17.5k.
- Expected: 1–2 projects produce tradeable alpha justifying the spend.

## 7. Anti-Patterns in Compute Economics

1. **Free-for-all scheduling** — first-come-first-served wastes GPUs on
   stale jobs.
2. **No cost attribution** — can't optimize what you can't measure.
3. **Zombie projects** — multi-month runs with no intermediate checkpoints
   or kill criteria.
4. **Over-provisioning for peak** — paying for idle capacity 90% of the
   time.
5. **Ignoring egress costs** — moving data between clouds can exceed
   compute savings.
6. **No checkpointing culture** — spot interruptions waste days of work.

## 8. Key References

- OpenCost / Kubecost documentation for Kubernetes cost attribution.
- AWS Spot Instance Advisor; GCP preemptible VM pricing.
- SkyPilot documentation for multi-cloud GPU scheduling.
- *The Innovator's Dilemma* (Christensen) — exploration/exploitation
  portfolio framework.
- Multi-armed bandit literature for sequential resource allocation.
