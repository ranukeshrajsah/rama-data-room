---
title: "20.08 — Collaborative Research Tools: Git, DVC, Papers with Code"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/08_collaborative_tools.md
document_type: document
last_reviewed: 2026-11-30
recommendation_for_quant_research: GitHub Flow or trunk-based for
---
# 20.08 — Collaborative Research Tools: Git, DVC, Papers with Code

## 1. Collaboration Challenges in Quantitative Research

Quantitative research is rarely a solo endeavor. Teams of researchers,
quants, engineers, and domain experts collaborate on:

- **Code** — strategy implementations, backtesting frameworks, research
  notebooks.
- **Data** — market data, alternative data, simulation outputs.
- **Experiments** — parameter sweeps, model training, backtests.
- **Documentation** — research notes, methodology papers, reports.
- **Knowledge** — domain expertise, institutional memory, best practices.

Effective collaboration requires tools that support:

- **Version control** — track changes, merge contributions, revert mistakes.
- **Code review** — peer review for correctness and quality.
- **Data sharing** — share datasets without copying files.
- **Experiment tracking** — share runs, compare results, reproduce work.
- **Documentation** — share knowledge, onboarding, institutional memory.

This chapter covers the tools and practices for collaborative quant research:
Git workflows, DVC for data, experiment tracking, and academic collaboration
(Papers with Code, arXiv).

## 2. Git Workflows for Quant Research

### 2.1 Branching strategies

**Git Flow** — traditional branching model:

```
main (production)
├── develop (integration)
│   ├── feature/momentum-strategy
│   ├── feature/risk-model
│   └── release/v1.0
└── hotfix/critical-bug
```

**GitHub Flow** — simplified model:

```
main (production)
└── feature/* (short-lived branches)
```

**Trunk-based development** — commit directly to main with feature flags:

```
main (production + development)
└── short-lived feature branches
```

**Recommendation for quant research:** GitHub Flow or trunk-based for
research code; Git Flow for production trading systems.

### 2.2 Commit conventions

Use conventional commits for clarity:

```
feat: add momentum strategy implementation
fix: correct Black-Scholes formula sign error
docs: update README with usage examples
test: add unit tests for risk metrics
refactor: extract pricing functions to separate module
perf: optimize backtest inner loop with numba
```

### 2.3 Pull request workflow

```markdown
## PR Template

### Description
Brief description of changes.

### Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Refactoring
- [ ] Documentation
- [ ] Performance improvement

### Testing
- [ ] Unit tests added/updated
- [ ] Integration tests added/updated
- [ ] Manual testing performed

### Checklist
- [ ] Code follows style guide
- [ ] Documentation updated
- [ ] No breaking changes (or documented)
```

### 2.4 Code review for quant code

**Review checklist:**

- **Correctness** — formula matches reference, edge cases handled.
- **Performance** — no unnecessary loops, vectorized operations.
- **Testing** — unit tests, integration tests, edge cases.
- **Documentation** — docstrings, comments, README updates.
- **Numerical stability** — no catastrophic cancellation, overflow.

**Review tools:**
- GitHub/GitLab pull requests.
- Gerrit for more rigorous review.
- CodeClimate for automated review.

## 3. DVC for Collaborative Data Management

### 3.1 DVC workflow for teams

```bash
# Researcher A adds data
dvc add data/market_prices.parquet
git add data/market_prices.parquet.dvc
git push
dvc push  # Push data to remote storage

# Researcher B pulls data
git pull
dvc pull  # Download data from remote storage
```

### 3.2 DVC branches for experiments

```bash
# Create experiment branch
git checkout -b experiment/new-feature

# Add modified data
dvc add data/modified_features.parquet

# Run experiments
dvc repro

# Merge if successful
git checkout main
git merge experiment/new-feature
```

### 3.3 DVC studio for collaboration

DVC Studio provides a web UI for:

- Visualizing pipelines.
- Comparing experiments.
- Sharing results.
- Tracking metrics.

## 4. Experiment Tracking for Collaboration

### 4.1 Shared experiment tracking

Use MLflow or W&B for team experiment tracking:

```python
import mlflow

# Researcher A runs experiment
with mlflow.start_run(run_name="momentum_v1"):
    mlflow.log_param("lookback", 20)
    mlflow.log_metric("sharpe", 1.45)
    mlflow.log_artifact("equity_curve.png")

# Researcher B runs variant
with mlflow.start_run(run_name="momentum_v2"):
    mlflow.log_param("lookback", 50)
    mlflow.log_metric("sharpe", 1.52)
    mlflow.log_artifact("equity_curve.png")

# Team compares runs in MLflow UI
```

### 4.2 Experiment comparison

Use tracking UI to compare:

- Sort by Sharpe ratio.
- Filter by universe, date range.
- Overlay equity curves.
- Identify parameter regions with consistent performance.

### 4.3 Reproducibility for collaborators

Ensure collaborators can reproduce:

```bash
# Clone repo
git clone https://github.com/org/quant-research.git
cd quant-research

# Checkout specific commit
git checkout abc123

# Install dependencies
pip install -r requirements.txt

# Pull data
dvc pull

# Run experiment
python research/backtest.py --config configs/momentum.yaml
```

## 5. Documentation and Knowledge Sharing

### 5.1 README files

Every project should have a README:

```markdown
# Quant Research

## Overview
Quantitative research tools for strategy development and backtesting.

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
# Run backtest
python research/backtest.py --strategy momentum --universe sp500

# Run parameter sweep
python research/sweep.py --lookback 10,20,30,40,50
```

## Project Structure
```
quant-research/
├── src/           # Source code
├── research/      # Research scripts
├── notebooks/     # Exploratory analysis
├── data/          # Data (managed by DVC)
├── results/       # Results (managed by DVC)
└── tests/         # Tests
```

## Contributing
See CONTRIBUTING.md for guidelines.
```

### 5.2 Documentation sites

Use Sphinx, MkDocs, or GitBook for documentation:

```markdown
# docs/momentum_strategy.md

## Momentum Strategy

### Overview
The momentum strategy buys stocks with high recent returns and sells
stocks with low recent returns.

### Parameters
- `lookback`: Number of days for momentum calculation (default: 20)
- `universe`: Stock universe (default: "sp500")
- `rebalance`: Rebalance frequency (default: "monthly")

### Usage
```python
from quant.strategies import momentum_signal

signals = momentum_signal(prices, lookback=20)
```

### References
- Jegadeesh & Titman (1993), "Returns to Buying Winners and Selling Losers"
```

### 5.3 Research notebooks

Share exploratory analysis via notebooks:

- **nbviewer** — view notebooks on GitHub without cloning.
- **Binder** — run notebooks in browser without installation.
- **JupyterBook** — publish notebooks as books.

## 6. Academic Collaboration

### 6.1 Papers with Code

Papers with Code is a platform for sharing research papers with code:

- **Browse papers** — search by task, dataset, method.
- **Share code** — link GitHub repositories to papers.
- **Reproduce results** — run code to verify results.
- **Leaderboard** — compare methods on benchmarks.

```python
# Link paper to code
# In paper abstract or GitHub README:
# "Code available at: https://github.com/org/paper-repo"
# "Paper: https://arxiv.org/abs/XXXX.XXXXX"
```

### 6.2 arXiv for preprints

Share research before publication:

- **arXiv** — preprint server for physics, math, CS, finance.
- **SSRN** — preprint server for social sciences.
- **ResearchGate** — academic social network.

### 6.3 Collaboration tools

- **Overleaf** — collaborative LaTeX editor for papers.
- **Google Docs** — collaborative writing.
- **Slack/Discord** — team communication.
- **Zoom/Teams** — video meetings.

## 7. Open Source vs Proprietary

### 7.1 Open source benefits

- **Community contributions** — bug fixes, features.
- **Transparency** — code is auditable.
- **Reproducibility** — others can verify results.
- **Recruitment** — attractive to talent.

### 7.2 Proprietary considerations

- **Competitive advantage** — keep alpha-generating code private.
- **IP protection** — protect intellectual property.
- **Security** — reduce attack surface.

### 7.3 Hybrid approach

- **Open source core** — backtesting framework, data tools.
- **Proprietary strategies** — alpha-generating models.
- **Internal tools** — research infrastructure.

## 8. Best Practices for Collaborative Quant Research

### 8.1 Code organization

```
quant-research/
├── src/                    # Source code (package)
│   ├── quant/
│   │   ├── data/          # Data loading
│   │   ├── strategies/    # Strategy implementations
│   │   ├── backtest/      # Backtesting engine
│   │   ├── metrics/       # Performance metrics
│   │   └── utils/         # Utilities
├── research/               # Research scripts
├── notebooks/              # Exploratory analysis
├── tests/                  # Tests
├── docs/                   # Documentation
├── data/                   # Data (DVC-managed)
├── results/                # Results (DVC-managed)
├── configs/                # Configuration files
└── scripts/                # Utility scripts
```

### 8.2 Version control discipline

- **Commit early, commit often** — small, focused commits.
- **Write meaningful commit messages** — explain why, not just what.
- **Branch for features** — don't commit directly to main.
- **Review before merge** — peer review for all changes.

### 8.3 Communication

- **Document decisions** — ADRs (Architecture Decision Records).
- **Share findings** — regular team meetings, research presentations.
- **Ask questions** — don't assume, clarify.
- **Share knowledge** — document lessons learned.

## 9. Anti-Patterns in Collaborative Research

1. **No version control** — code on shared drives, no history.
2. **No code review** — bugs reach production.
3. **No documentation** — "figure it out yourself."
4. **Siloed work** — researchers don't share findings.
5. **Over-sharing** — proprietary code exposed publicly.
6. **Under-sharing** — team members can't access needed resources.

## 10. Key References

- *Pro Git* (Chacon & Straub) — Git documentation.
- DVC documentation (`dvc.org`).
- Papers with Code (`paperswithcode.com`).
- arXiv (`arxiv.org`).
- *The Pragmatic Programmer* (Hunt & Thomas) — collaboration practices.
- *Software Engineering at Google* (Winters et al.) — engineering culture.
