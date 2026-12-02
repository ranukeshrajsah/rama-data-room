---
title: "20.07 — Continuous Integration and Deployment for Research Code"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/07_ci_cd.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.07 — Continuous Integration and Deployment for Research Code

## 1. Why CI/CD Matters for Quantitative Research

Quantitative research code has unique CI/CD requirements:

- **Correctness is critical** — a bug in a pricing model can lose millions.
- **Reproducibility is mandatory** — results must be reproducible for audit.
- **Collaboration is essential** — multiple researchers contribute code.
- **Regulatory compliance** — model validation and change control required.

Continuous Integration (CI) and Continuous Deployment (CD) automate testing,
building, and deploying code, ensuring that:

- Every change is tested before merging.
- Broken code is caught early.
- Deployments are automated and repeatable.
- Audit trails are maintained.

This chapter covers CI/CD practices adapted for quant research: testing
strategies, build pipelines, deployment automation, and compliance
considerations.






## 2. CI/CD Pipeline Stages

A typical CI/CD pipeline for quant research:

```
┌─────────┐   ┌─────────┐   ┌─────────┐   ┌─────────┐   ┌─────────┐
│  Lint   │ → │  Test   │ → │  Build  │ → │  Deploy │ → │ Monitor │
└─────────┘   └─────────┘   └─────────┘   └─────────┘   └─────────┘
```

### 2.1 Lint

Static analysis to catch style issues, bugs, and security vulnerabilities:

```yaml
# GitHub Actions example
- name: Lint with ruff
  run: ruff check .

- name: Type check with mypy
  run: mypy src/ --strict

- name: Security scan with bandit
  run: bandit -r src/
```

**Tools:**
- `ruff` — fast Python linter + formatter.
- `mypy` — static type checking.
- `pylint` — comprehensive linting.
- `bandit` — security linting.
- `clang-tidy` — C++ static analysis.

### 2.2 Test

Automated testing at multiple levels:

```yaml
- name: Unit tests
  run: pytest tests/unit/ -v --tb=short

- name: Integration tests
  run: pytest tests/integration/ -v --tb=short

- name: Property-based tests
  run: pytest tests/property/ -v --hypothesis-seed=0

- name: Regression tests
  run: pytest tests/regression/ -v --tb=short
```

**Test types for quant:**
- **Unit tests** — individual functions (pricing formulas, risk metrics).
- **Integration tests** — component interactions (strategy + broker + risk).
- **Property-based tests** — mathematical invariants (no-arbitrage, parity).
- **Regression tests** — golden files for complex pipelines.
- **Statistical tests** — Monte Carlo verification, distribution checks.

### 2.3 Build

Package code into deployable artifacts:

```yaml
- name: Build Docker image
  run: |
    docker build -t quant-app:${{ github.sha }} .
    docker push quant-app:${{ github.sha }}

- name: Build Python package
  run: |
    pip install build
    python -m build
```

**Artifacts:**
- Docker images for containerized deployment.
- Python wheels/sdists for pip installation.
- Conda packages for conda environments.
- Documentation (Sphinx, MkDocs).

### 2.4 Deploy

Deploy to staging/production:

```yaml
- name: Deploy to staging
  run: |
    kubectl set image deployment/quant-app quant-app=quant-app:${{ github.sha }}
    kubectl rollout status deployment/quant-app

- name: Run smoke tests
  run: |
    pytest tests/smoke/ -v

- name: Deploy to production
  if: github.ref == 'refs/heads/main'
  run: |
    kubectl set image deployment/quant-app quant-app=quant-app:${{ github.sha }}
    kubectl rollout status deployment/quant-app
```

**Deployment strategies:**
- **Blue-green** — two identical environments, instant rollback.
- **Canary** — gradual rollout to subset of users.
- **Rolling** — update instances one at a time.

### 2.5 Monitor

Post-deployment monitoring:

- **Health checks** — verify service is running.
- **Metrics** — latency, error rate, throughput.
- **Logs** — check for errors and warnings.
- **Alerts** — notify on anomalies.

## 3. Testing Strategies for Quant CI

### 3.1 Fast feedback

CI should provide fast feedback (< 10 minutes for PR checks):

- **Unit tests** — run on every commit (< 1 minute).
- **Integration tests** — run on PR (< 5 minutes).
- **System tests** — run nightly (< 30 minutes).

### 3.2 Test isolation

Tests should be independent and not interfere with each other:

```python
# Use fixtures for test setup/teardown
@pytest.fixture
def sample_data():
    return pd.DataFrame({'price': [100, 105, 110], 'volume': [1000, 1200, 1500]})

@pytest.fixture
def mock_broker():
    broker = Mock()
    broker.submit.return_value = OrderResponse(success=True)
    return broker

# Tests use fixtures
def test_strategy_with_mock_broker(sample_data, mock_broker):
    strategy = MomentumStrategy(lookback=2)
    signals = strategy.generate_signals(sample_data)
    # ... test logic ...
```

### 3.3 Deterministic tests

Tests must be deterministic:

```python
# Set random seed for reproducibility
@pytest.fixture(autouse=True)
def set_random_seed():
    np.random.seed(42)
    random.seed(42)
    torch.manual_seed(42)
```

### 3.4 Test data management

Use small, representative test data:

```python
# tests/fixtures/market_data.parquet
# Small dataset for fast tests

# tests/fixtures/golden_results.json
# Expected outputs for regression tests
```

### 3.5 Coverage requirements

Set coverage thresholds:

```yaml
# .coveragerc
[run]
source = src
omit = 
    */tests/*
    */test_*

[report]
fail_under = 80
show_missing = True
```

## 4. Build and Package Management

### 4.1 Python packaging

Modern Python packaging with `pyproject.toml`:

```toml
[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "quant-research"
version = "0.1.0"
description = "Quantitative research tools"
requires-python = ">=3.11"
dependencies = [
    "numpy>=1.26",
    "pandas>=2.1",
    "scipy>=1.11",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4",
    "ruff>=0.1",
    "mypy>=1.7",
]
```

### 4.2 Dependency management

Use lockfiles for reproducible builds:

```bash
# Generate lockfile
pip-compile pyproject.toml > requirements.txt

# CI uses lockfile
pip install -r requirements.txt
```

### 4.3 Docker images

Optimize Docker images for CI/CD:

```dockerfile
# Multi-stage build
FROM python:3.11-slim as builder
WORKDIR /build
COPY pyproject.toml requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

FROM python:3.11-slim
COPY --from=builder /root/.local /root/.local
ENV PATH="/root/.local/bin:$PATH"
COPY . /app
WORKDIR /app
CMD ["python", "-m", "quant_app"]
```

## 5. Deployment Automation

### 5.1 Infrastructure as Code

Define infrastructure in code:

```yaml
# kubernetes/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: quant-app
spec:
  replicas: 3
  selector:
    matchLabels:
      app: quant-app
  template:
    metadata:
      labels:
        app: quant-app
    spec:
      containers:
      - name: quant-app
        image: quant-app:latest
        ports:
        - containerPort: 8080
        env:
        - name: ENVIRONMENT
          value: "production"
        resources:
          requests:
            memory: "4Gi"
            cpu: "2"
          limits:
            memory: "8Gi"
            cpu: "4"
```

```bash
# Deploy
kubectl apply -f kubernetes/deployment.yaml
```

### 5.2 GitOps

GitOps uses Git as the source of truth for infrastructure:

- **ArgoCD** — continuous delivery for Kubernetes.
- **Flux** — GitOps toolkit for Kubernetes.
- **Weaveworks** — GitOps for multi-cluster.

```yaml
# argocd application
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: quant-app
spec:
  project: default
  source:
    repoURL: https://github.com/org/quant-research
    targetRevision: HEAD
    path: kubernetes/production
  destination:
    server: https://kubernetes.default.svc
    namespace: production
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
```

### 5.3 Feature flags

Deploy code with features disabled, enable gradually:

```python
from feature_flags import is_enabled

if is_enabled("new_pricing_model", user_id=user.id):
    price = new_pricing_model(option)
else:
    price = legacy_pricing_model(option)
```

**Benefits:**
- Decouple deployment from release.
- Gradual rollout reduces risk.
- Easy rollback by disabling flag.

## 6. CI/CD for Different Quant Workloads

### 6.1 Research code

- **Frequent commits** — multiple times per day.
- **Fast CI** — unit tests < 1 minute, integration < 5 minutes.
- **No auto-deploy** — manual deployment after review.
- **Branch protection** — require PR review before merge.

### 6.2 Production trading systems

- **Strict CI** — all tests must pass.
- **Automated deployment** — deploy to staging automatically, production manually.
- **Rollback plan** — instant rollback capability.
- **Audit trail** — every deployment logged with commit hash.

### 6.3 ML models

- **Model validation** — test model performance before deployment.
- **A/B testing** — compare model versions on live traffic.
- **Shadow deployment** — run new model in parallel, compare outputs.
- **Model registry** — version models, track lineage.

## 7. Compliance and Audit

### 7.1 Change control

For regulated environments:

- **Approval workflow** — require approval for production changes.
- **Change log** — record who changed what and when.
- **Rollback capability** — ability to revert changes.
- **Documentation** — explain why changes were made.

### 7.2 Audit trail

Maintain audit trail for:

- Code changes (Git history).
- Deployments (CI/CD logs).
- Model versions (model registry).
- Data versions (DVC, data catalog).

### 7.3 Regulatory requirements

- **SEC Rule 15c3-5** — market access rule requires testing and approval.
- **MiFID II RTS 6** — algorithmic trading testing requirements.
- **SOC 2** — security and availability controls.
- **ISO 27001** — information security management.

## 8. Anti-Patterns in CI/CD

1. **No CI** — code committed without testing; bugs reach production.
2. **Slow CI** — tests take hours; developers bypass CI.
3. **Flaky tests** — tests that pass/fail randomly; erodes trust.
4. **No staging** — testing in production.
5. **Manual deployments** — error-prone, not reproducible.
6. **No rollback plan** — can't revert bad deployments.
7. **Over-automation** — auto-deploying untested code.

## 9. Key References

- GitHub Actions documentation.
- GitLab CI/CD documentation.
- Jenkins documentation.
- Kubernetes documentation.
- ArgoCD documentation.
- *Continuous Delivery* (Humble & Farley).
- *Accelerate* (Forsgren et al.) — DevOps research.
