---
id: se-11-14
title: "DevOps and CI/CD: Continuous Integration, Continuous Delivery, and the Deployment Pipeline"
domain: "Software Engineering"
subdomain: "DevOps and CI/CD"
abstract: "A treatment of DevOps as an engineering culture and CI/CD as its technical expression: the three ways (flow, feedback, continual learning), CI practices (frequent integration, automated builds/tests, trunk-based development), CD vs. continuous deployment, deployment pipeline design (build → test → deploy stages, promotion, feature flags), deployment strategies (blue-green, canary, rolling), infrastructure as code, configuration management, secrets management, and the DORA metrics framework for measuring delivery performance."
keywords: [DevOps, CI/CD, continuous integration, continuous delivery, continuous deployment, deployment pipeline, blue-green deployment, canary release, feature flags, infrastructure as code, DORA metrics]
agent: "agent_se_testing"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kim, Humble & Debois, 'The Phoenix Project', IT Revolution, 2013"
  - "Humble & Farley, 'Continuous Delivery', Addison-Wesley, 2010"
  - "Forsgren, Humble & Kim, 'Accelerate', IT Revolution, 2018"
  - "DORA State of DevOps Reports (dora.dev)"
  - "Burns, 'Infrastructure as Code', O'Reilly, 2022"
evidence_class: "widely_accepted_practice"
related: ["se-11-01", "se-11-12", "se-11-13", "se-11-15", "se-11-16"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/11_SOFTWARE_ENGINEERING/14_devops_and_cicd.md
document_type: document
last_reviewed: 2026-11-25
---

# DevOps and CI/CD

## 1. DevOps as Culture, CI/CD as Mechanism

DevOps is not a tool but an engineering culture answering a historical failure: the wall between development (who builds) and operations (who runs) that produced slow releases, adversarial handoffs, and systems nobody fully owned. The movement's intellectual foundation is *The Phoenix Project* (Kim, Humble, Debois) and its empirical validation is the **DORA research program** (Forsgren, Humble, Kim — *Accelerate*, 2018), which identified measurable practices correlating with software delivery performance.

CI/CD is the technical machinery that makes DevOps possible: **Continuous Integration** — developers integrate changes to a shared branch frequently (daily or more), each integration verified by automated build and test; **Continuous Delivery** — every change that passes CI is deployable to production at any time, with release approval as the only manual gate; **Continuous Deployment** — every passing change deploys automatically without human gate. The progression CI → CD → continuous deployment represents increasing automation and decreasing human ceremony.

## 2. The Three Ways

*The DevOps Handbook* (Kim et al.) articulates three principles:

- **The First Way — Flow**: optimize the flow of work from development to operations to customer. Apply lean principles: visualize work, limit work-in-progress, reduce batch size (small changes), eliminate waste (waiting, rework, handoffs), and make problems visible immediately. The deployment pipeline is the flow's embodiment.
- **The Second Way — Feedback**: create fast, constant feedback from right to left — from operations and customers back to development. Shorten feedback loops: automated tests, production monitoring, error reporting, user analytics. Feedback that arrives in days is nearly useless; feedback in minutes changes behavior.
- **The Third Way — Continual Learning and Experimentation**: foster a culture of continuous improvement through experimentation (chaos engineering, A/B testing), learning from failures (blameless postmortems), and institutionalizing knowledge. The goal is a system that improves itself.

## 3. Continuous Integration Practices

CI's core loop: commit → automated build → automated test → report → fix fast. The practices that make CI work:

- **Trunk-based development**: all developers integrate into a shared main branch frequently; short-lived branches (hours to days) or none. Long-lived branches are CI's enemy — integration pain grows nonlinearly with branch age.
- **Fast builds**: the build-test cycle must complete in minutes, not hours. Slow CI trains engineers to ignore failures — the "broken windows" of build health.
- **Comprehensive automated testing**: unit, integration, contract tests run on every commit. Tests that are flaky or slow get fixed or removed — a test suite that isn't trusted is worse than none.
- **Single-command reproducibility**: `make ci` or equivalent runs the entire pipeline locally — CI failures should be reproducible without CI infrastructure.
- **Immediate feedback**: build status visible within minutes; failures block merges (branch protection).

## 4. Deployment Pipeline Design

The deployment pipeline automates the path from commit to production:

1. **Build stage**: compile, package, create artifacts — reproducible builds preferred.
2. **Unit test stage**: fast, isolated tests — seconds to minutes.
3. **Integration test stage**: tests with real dependencies — databases, services.
4. **Acceptance/system test stage**: end-to-end validation.
5. **Staging/preview stage**: deploy to production-like environment for final validation.
6. **Production deployment**: the final stage — automated (continuous deployment) or gated (continuous delivery).

Design principles: **fail fast** (cheapest tests first — don't run expensive e2e tests on code that fails unit tests); **artifact promotion** (the same artifact built once is deployed through all stages — never rebuild per environment); **deployment as the goal** (every commit is potentially deployable — if a commit can't deploy, it's not done); **parallelization** (independent test stages run concurrently).

## 5. Deployment Strategies

- **Blue-green**: two identical environments; deploy to inactive, switch traffic, keep old for instant rollback. Fast rollback, double infrastructure cost.
- **Canary**: deploy to small percentage of traffic, monitor, gradually increase. Limits blast radius; requires traffic splitting and metric-based analysis.
- **Rolling**: update instances gradually — some old, some new. Simple but creates version-mixed windows.
- **Feature flags**: deploy code dark, enable features selectively per user/cohort — decouples deployment from release; enables trunk-based development with incomplete features; adds flag-management complexity and the risk of flag debt.
- **Shadow/mirror**: send production traffic copies to new version without serving responses — validates behavior under real load before cutover.

## 6. Infrastructure as Code and Configuration Management

Modern DevOps treats infrastructure as software: servers, networks, databases defined in code (Terraform, Pulumi, CloudFormation, Ansible, Chef, Puppet, Kubernetes manifests) — versioned, reviewed, tested, reproducible. IaC provides: repeatability (same infrastructure everywhere), auditability (infrastructure changes in Git), disaster recovery (rebuild from code), and self-service (developers provision without tickets). Configuration management ensures deployed artifacts have correct configuration per environment — externalized config (env vars, config services), never baked into artifacts.

## 7. Secrets Management

Secrets (API keys, passwords, certificates) must never appear in code, logs, or IaC state. Practices: centralized secret stores (Vault, AWS Secrets Manager, cloud KMS), secret injection at runtime (never in images), rotation policies, and scanning for accidental commits (git-secrets, trufflehog). The 2022+ era of supply-chain attacks made secrets hygiene a security imperative, not just an ops nicety.

## 8. DORA Metrics

The DORA research program identified four key metrics correlating with software delivery and organizational performance:

- **Deployment frequency**: how often to production — elite performers deploy on demand (multiple per day); low performers yearly or less.
- **Lead time for changes**: commit to production — elite: <1 hour; low: >6 months.
- **Change failure rate**: percentage of deployments causing degraded service — elite: <5%; low: >45%.
- **Time to restore**: incident recovery — elite: <1 hour; low: >1 week.

A fifth metric — **reliability** — was added later. Critically, DORA found these metrics are *outcomes* of practices (trunk-based dev, CI, small batches, loose coupling, blameless culture), not targets to game — teams optimizing the metrics without the practices produce worse outcomes (Goodhart's law applies).

## 9. DevOps Pitfalls

- **DevOps as a team**: hiring "DevOps engineers" while keeping dev and ops siloed — DevOps is a practice, not a job title; the wall must dissolve, not be staffed.
- **Tool-first adoption**: buying Jenkins/Kubernetes without the culture — tools amplify existing practices, they don't create them.
- **Metric gaming**: optimizing DORA metrics without the underlying practices.
- **Premature microservices**: adopting distributed architecture before CI/CD maturity exists to manage it.
- **Neglected feedback loops**: automating deployment while ignoring monitoring — shipping fast into the dark.

## 11. A Deployment Pipeline Walkthrough

A concrete CI/CD pipeline for a web service, stage by stage:

```yaml
# Simplified GitHub Actions pipeline
name: deploy
on: [push to main]

jobs:
  build:
    steps:
      - checkout
      - setup-python 3.12
      - pip install -r requirements.txt
      - python -m compileall src/          # syntax check
      - docker build -t app:$SHA .        # artifact = container image
      - docker push registry/app:$SHA

  unit-test:
    needs: build
    steps:
      - pytest tests/unit/ -x --timeout=60
      - coverage report --fail-under=80

  integration-test:
    needs: unit-test
    steps:
      - docker-compose up postgres redis
      - pytest tests/integration/

  security-scan:
    needs: build
    steps:
      - trivy image registry/app:$SHA     # vulnerability scan
      - bandit -r src/                    # SAST
      - safety check                     # dependency vulns

  deploy-staging:
    needs: [integration-test, security-scan]
    steps:
      - kubectl apply -f k8s/staging/
      - run smoke tests against staging

  deploy-production:
    needs: deploy-staging
    environment: production              # manual approval gate
    steps:
      - kubectl set image deployment/app app=registry/app:$SHA
      - canary analysis (5% traffic, 15min)
      - promote to 100% or rollback
```

Key properties: **artifact promotion** — the same `app:$SHA` image built once is deployed everywhere (never rebuilt per environment); **fail fast** — unit tests run before expensive integration tests; **parallel stages** — security scan runs concurrently with tests; **progressive delivery** — canary analysis before full promotion; **audit trail** — every step logged, every deployment traceable to a commit SHA.

## 12. Deployment Strategies: When Each Wins

- **Blue-green**: two identical environments; switch traffic atomically. Best for: instant rollback needs, zero-downtime requirements, simple architectures. Cost: double infrastructure.
- **Canary**: route 1–5% traffic to new version, monitor metrics, gradually increase. Best for: detecting subtle regressions, large user bases where even small failure rates matter. Requires: traffic splitting, metric comparison, automated rollback triggers.
- **Rolling**: update instances one at a time. Best for: simple deployments, stateless services, cost-sensitive environments. Risk: mixed-version windows.
- **Feature flags**: deploy code dark, enable per cohort. Best for: decoupling deploy from release, trunk-based development with incomplete features, A/B testing. Risk: flag debt, combinatorial complexity.
- **Shadow**: mirror production traffic to new version without serving responses. Best for: validating behavior under real load before cutover. Cost: double compute for shadow traffic.

The modern pattern combines strategies: canary deployment for the infrastructure change + feature flags for the feature release — deploy dark, enable for 1% of users, monitor, expand.

## 13. DevOps Metrics in Practice: A Team Assessment

A team reports: deploys weekly (not daily), lead time 3 days, change failure rate 15%, MTTR 4 hours. DORA classification: medium performer. Improvement plan:

1. **Reduce batch size**: the weekly deploy suggests large batches — split features into smaller deployable units behind flags. Target: daily deploys.
2. **Speed up CI**: 3-day lead time suggests slow pipeline — profile build times, add caching, parallelize test stages. Target: <1 day.
3. **Reduce failure rate**: 15% change failure rate is high — invest in integration tests, staging validation, canary deployments. Target: <5%.
4. **Improve MTTR**: 4-hour recovery suggests manual processes — automate rollback, improve monitoring/alerting, run game days. Target: <1 hour.

The cultural prerequisite: blameless postmortems — every failure analyzed for systemic causes, not individual blame. Without this, teams hide failures, metrics look better than reality, and improvement stalls.

## 14. Exercises

1. **Pipeline design.** Design a CI/CD pipeline for a new microservice: list stages, tools, gates, and rollback strategy. Identify the three stages most likely to fail and how you'd make them reliable.

2. **DORA assessment.** For a real team or project you know, estimate the four DORA metrics. Compare to elite benchmarks. Identify the single highest-leverage improvement.

3. **Deployment strategy selection.** For each scenario — (a) a payment-processing service requiring zero downtime, (b) a marketing-website redesign, (c) a database schema migration, (d) a feature needing A/B testing — recommend a deployment strategy and justify.

4. **DevOps culture audit.** Assess a team's DevOps maturity: do developers deploy? Do they get paged? Do they write runbooks? Is there blameless postmortem culture? Identify the top three cultural gaps.

## 16. Continuous Delivery vs. Continuous Deployment: The Distinction

These terms are often conflated but differ critically:

- **Continuous Delivery**: every change that passes CI is *deployable* to production — the release decision is a business choice, not a technical one. A human approves the release; the pipeline is ready.
- **Continuous Deployment**: every change that passes CI *deploys automatically* — no human gate. The pipeline is the release mechanism.

The progression: CI → Continuous Delivery → Continuous Deployment represents increasing automation and decreasing human ceremony. Most organizations practice Continuous Delivery (deployable anytime, release on business schedule); Continuous Deployment is appropriate for consumer products where every change is an experiment and rollback is fast.

The prerequisite for Continuous Deployment: extremely high confidence in automated testing — the pipeline must catch what humans would catch, because humans aren't reviewing before production.

## 17. DevOps Transformation: A Realistic Roadmap

DevOps adoption is a journey, not a destination:

**Phase 1 — Foundation** (months 1–3): version control discipline, CI pipeline (build + unit tests), basic monitoring, deployment automation. Goal: every commit builds and deploys automatically.

**Phase 2 — Integration** (months 4–6): trunk-based development, fast CI (<10 min), integration tests, staging environment, deployment strategies (blue-green/canary). Goal: deploy daily with confidence.

**Phase 3 — Maturity** (months 7–12): infrastructure as code, secrets management, observability (metrics/traces/logs), SLOs/error budgets, blameless postmortems. Goal: measure and improve delivery performance.

**Phase 4 — Optimization** (year 2+): chaos engineering, AIOps, advanced deployment strategies (progressive delivery), platform engineering, self-service infrastructure. Goal: autonomous, self-improving delivery.

The anti-pattern: trying to skip phases — adopting Kubernetes before CI works, microservices before CI/CD maturity, SRE practices before basic DevOps foundations.

## 18. Capstone Exercises

1. **Pipeline maturity assessment.** For a real team's CI/CD pipeline, assess maturity: build time, test coverage, deployment frequency, rollback capability, monitoring integration. Identify the three highest-impact improvements.

2. **Deployment strategy experiment.** For a service you operate, implement a canary deployment: route 5% traffic to new version, monitor metrics, auto-rollback on error threshold. Document the process and results.

3. **DevOps transformation plan.** For an organization adopting DevOps, create a 12-month roadmap: quarterly goals, key practices to implement, metrics to track, cultural changes required.

4. **DORA improvement project.** For a team below elite DORA performance, design an improvement program: identify the bottleneck (lead time? failure rate? MTTR?), implement targeted changes, measure improvement over 3 months.

## 20. DevOps Metrics: Leading vs. Lagging Indicators

DORA metrics are lagging indicators — they measure outcomes after the fact. Leading indicators predict performance:

- **Build time**: faster builds enable faster feedback — leading indicator of deployment frequency.
- **Test coverage**: higher coverage predicts lower change failure rate.
- **Deployment frequency**: more frequent deploys predict faster lead time and better MTTR.
- **Mean time to detect (MTTD)**: faster detection predicts faster recovery.
- **Change size**: smaller changes predict lower failure rates.

A balanced scorecard includes both: leading indicators for early warning, lagging indicators for outcome measurement.

## 21. DevOps in Regulated Industries

Regulated environments constrain DevOps practices:

- **Change control**: every change requires approval — slows deployment but ensures audit trail.
- **Environment separation**: dev/staging/prod isolation — prevents production access during development.
- **Validation requirements**: FDA, SOX, HIPAA require documented verification — testing must be formalized.
- **Audit trails**: every deployment must be traceable — Git history, CI logs, approval records.
- **Rollback capability**: quick rollback is essential — blue-green, canary, feature flags enable it.

DevOps in regulated contexts requires more ceremony but the principles hold: automation, feedback, shared ownership.

## 22. Capstone Exercises

1. **DevOps metrics dashboard.** For a real team, build a DevOps metrics dashboard: DORA metrics, leading indicators, trend analysis. Identify improvement opportunities.

2. **Pipeline optimization project.** For a real CI/CD pipeline, optimize: reduce build time, parallelize stages, add caching, improve test speed. Measure before/after.

3. **Deployment strategy implementation.** For a real service, implement a deployment strategy: blue-green, canary, or rolling. Document the process and measure deployment frequency/MTTR improvement.

4. **DevOps culture assessment.** For a real team, assess DevOps culture: do developers deploy? Do they get paged? Is there blameless postmortem culture? Identify top 3 gaps and propose fixes.

## 24. DevOps Maturity Model

Organizations progress through DevOps maturity:

**Level 1 — Manual**: manual builds, manual deployments, no automation, tribal knowledge.

**Level 2 — Automated**: CI pipeline, automated builds/tests, basic deployment automation.

**Level 3 — Continuous**: continuous integration, continuous delivery, trunk-based development, fast feedback.

**Level 4 — Measured**: DORA metrics tracked, SLOs defined, blameless postmortems, chaos engineering.

**Level 5 — Autonomous**: self-healing systems, AIOps, platform engineering, continuous experimentation.

Most organizations operate at Level 2–3 — automation exists but isn't systematic.

## 25. Summary

DevOps is the cultural commitment to shared ownership of the full software lifecycle; CI/CD is its technical expression — frequent integration, automated verification, and continuous deployment through managed pipelines. The practices — trunk-based development, fast builds, deployment strategies, IaC, secrets hygiene — are well-established; the differentiator is cultural: blameless learning, fast feedback, and treating deployment as a routine engineering activity rather than a risky event. DORA's metrics measure the outcome; the practices produce it.

## 26. Anatomy of a Deployment Pipeline

A mature pipeline is a sequence of stages with increasing confidence and cost:

1. **Commit stage.** On every push: compile, lint, unit tests. Must complete in minutes — slow feedback trains developers to ignore failures.
2. **Integration stage.** Merge result on the mainline: integration tests, static analysis, dependency scanning, license checks. Runs on the merge commit, not the branch tip, so it tests what will actually ship.
3. **Acceptance stage.** Staging environment running production-like configuration: end-to-end tests, performance smoke tests, security scans (SAST/DAST).
4. **Production stage.** Deploy the verified artifact — the same binary built once in stage 2, never rebuilt. Promotion moves artifacts through environments; it does not rebuild them.

Key properties: every stage is automated and non-interactive except production approval gates where policy requires them; artifacts flow forward unchanged (build once, deploy many); failed stages block promotion, and the pipeline is the *only* path to production — no manual deploys bypass it.

## 27. Deployment Strategies Compared

| Strategy | Mechanism | Blast radius | Rollback | Best for |
|---|---|---|---|---|
| Rolling | Replace instances incrementally | Partial during deploy | Redeploy previous version | Stateless services, low-risk changes |
| Blue-green | Two identical environments; switch traffic | Zero (atomic switch) | Instant (switch back) | High-availability requirements |
| Canary | Route small % of traffic to new version | Small, bounded | Stop canary traffic | Risky changes needing real-traffic validation |
| Feature flags | Deploy code dark; enable per-user/percentage | Zero until enabled | Toggle flag off | Decoupling deploy from release |
| Shadow/mirror | Duplicate traffic to new version, compare outputs | Zero user impact | Stop mirroring | Validating correctness before cutover |

The strategies compose: feature flags decouple deployment from release, canaries validate under real load, and blue-green provides instant rollback for the cutover itself.
