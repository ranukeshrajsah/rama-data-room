---
title: "20.05 — Notebooks vs Scripts: Workflow Patterns for Quant Research"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/05_notebooks_vs_scripts.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.05 — Notebooks vs Scripts: Workflow Patterns for Quant Research

## 1. The Notebook Dilemma in Quantitative Research

Jupyter notebooks have become the default tool for quant research — and for
good reason. They provide an interactive environment for exploratory data
analysis, immediate visualization, and rapid prototyping. A researcher can
load data, compute statistics, plot results, and iterate in seconds rather
than minutes. However, notebooks also introduce serious problems for
production-grade research: hidden state, non-reproducible execution order,
difficulty of code review, poor version control, and challenges in scaling
to production.

This chapter examines the notebook vs script debate, the failure modes of
notebook-centric workflows, and the hybrid patterns that combine the
exploratory benefits of notebooks with the reproducibility and maintainability
of scripts.

## 2. The Case for Notebooks

### 2.1 Interactive exploration

Notebooks excel at exploratory work:

- **Immediate feedback** — run a cell, see results instantly.
- **Rich output** — inline plots, tables, images, HTML.
- **Iterative development** — modify and rerun cells rapidly.
- **Documentation** — markdown cells interleaved with code.

For early-stage research — understanding data distributions, testing
hypotheses, visualizing relationships — notebooks are unmatched.

### 2.2 Teaching and communication

Notebooks are excellent for:

- **Tutorials** — step-by-step explanations with code and output.
- **Presentations** — literate programming with narrative and results.
- **Reproducing papers** — implementing algorithms from papers interactively.

### 2.3 Rapid prototyping

For throwaway analysis or proof-of-concept:

- "Does this feature predict returns?" — quick notebook check.
- "What does the distribution of returns look like?" — exploratory plot.
- "Can I implement this pricing formula?" — prototype then productionize.

## 3. The Failure Modes of Notebooks

### 3.1 Hidden state and execution order

Notebooks maintain state across cells. A cell may depend on variables
defined in a previous cell, but there's no enforcement of execution order.
Running cells out of order produces wrong results silently.

```python
# Cell 1
returns = np.diff(np.log(prices))

# Cell 2 (run before Cell 1)
print(returns.mean())  # NameError if Cell 1 not run, or stale value if prices changed
```

**Problem:** No way to know which cells have been run, in what order, or
whether the state is consistent.

### 3.2 Non-reproducibility

A notebook that works on your machine may fail on a colleague's because:

- Different package versions.
- Different data files.
- Hidden state from previous runs.
- Random seeds not set.

**Problem:** "It works on my machine" is not reproducible research.

### 3.3 Code review difficulty

Reviewing a notebook is painful:

- Outputs are interleaved with code.
- Execution order is unclear.
- Large outputs make diffs unreadable.
- No clear separation of code and results.

**Problem:** Code review is essential for quant code; notebooks make it hard.

### 3.4 Version control challenges

Jupyter notebooks are JSON files with embedded outputs. Git diffs are
unreadable, merge conflicts are common, and repository size grows quickly.

```bash
# .gitignore for notebooks
*.ipynb
!templates/*.ipynb
```

**Problem:** Notebooks don't version control well; outputs bloat repos.

### 3.5 Scaling limitations

Notebooks don't scale to:

- Large datasets (memory limits).
- Long-running computations (browser timeouts).
- Production deployment (no clear entry point).
- Team collaboration (merge conflicts, inconsistent environments).

**Problem:** Notebooks are for exploration, not production.

## 4. The Script-First Approach

### 4.1 Scripts as the backbone

Production-grade quant research should be script-first:

```python
# research/momentum_study.py
"""
Momentum strategy research study.

This script evaluates momentum strategies across different lookback periods
and universes. Results are saved to results/momentum_study/.

Usage:
    python research/momentum_study.py --lookback 20 --universe sp500
    python research/momentum_study.py --all  # Run all configurations
"""

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd

from quant.data import load_prices
from quant.strategies import momentum_signal
from quant.backtest import run_backtest
from quant.metrics import compute_metrics

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--lookback", type=int, default=20)
    parser.add_argument("--universe", type=str, default="sp500")
    parser.add_argument("--start", type=str, default="2010-01-01")
    parser.add_argument("--end", type=str, default="2023-12-31")
    parser.add_argument("--output", type=str, default="results/momentum_study")
    args = parser.parse_args()
    
    # Load data
    prices = load_prices(args.universe, args.start, args.end)
    
    # Generate signals
    signals = momentum_signal(prices, lookback=args.lookback)
    
    # Run backtest
    results = run_backtest(prices, signals)
    
    # Compute metrics
    metrics = compute_metrics(results)
    
    # Save results
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    results.to_csv(output_dir / f"trades_{args.lookback}_{args.universe}.csv")
    metrics.to_json(output_dir / f"metrics_{args.lookback}_{args.universe}.json")
    
    logging.info(f"Completed: Sharpe={metrics['sharpe']:.2f}, "
                 f"MaxDD={metrics['max_drawdown']:.2%}")

if __name__ == "__main__":
    main()
```

### 4.2 Script benefits

- **Reproducibility** — same command, same result.
- **Testability** — unit tests, integration tests.
- **Version control** — clean diffs, mergeable.
- **Automation** — cron jobs, CI/CD pipelines, workflow orchestrators.
- **Documentation** — docstrings, type hints, clear entry points.

### 4.3 Script limitations

- **Less interactive** — no immediate feedback loop.
- **Harder exploration** — need to run script, wait, check output.
- **No inline visualization** — need separate plotting scripts.

## 5. Hybrid Patterns

### 5.1 Exploration notebook → production script

The standard workflow:

1. **Explore in notebook** — prototype, visualize, iterate.
2. **Extract to script** — move working code to `.py` file.
3. **Add tests** — unit tests for functions, integration tests for pipeline.
4. **Document** — docstrings, README, usage examples.
5. **Version control** — commit script, tag release.

```python
# Step 1: Notebook exploration
# notebook.ipynb
# - Load data
# - Try different parameters
# - Visualize results
# - Identify promising approach

# Step 2: Extract to script
# src/momentum_strategy.py
"""Momentum strategy implementation."""

def compute_momentum_signals(prices, lookback=20):
    """Compute momentum signals."""
    returns = prices.pct_change(lookback)
    return (returns > 0).astype(int)

# Step 3: Add tests
# tests/test_momentum.py
def test_momentum_signals():
    prices = pd.DataFrame({'AAPL': [100, 105, 110, 115, 120]})
    signals = compute_momentum_signals(prices, lookback=2)
    assert signals.iloc[-1, 0] == 1  # Uptrend
```

### 5.2 Notebook for analysis, script for production

Use notebooks for one-off analysis and scripts for repeated workflows:

```python
# notebooks/analysis.ipynb
# - Exploratory analysis
# - Hypothesis testing
# - Visualization
# - Findings documented in markdown

# scripts/daily_pipeline.py
# - Production workflow
# - Scheduled execution
# - Error handling
# - Logging
```

### 5.3 Parameterized notebooks

Use `papermill` or `nbclient` to parameterize notebooks for batch execution:

```python
# parameterized_notebook.ipynb
# Cell with parameters
lookback = 20  # Default value
universe = "sp500"

# Rest of notebook uses parameters
```

```bash
# Execute with different parameters
papermill parameterized_notebook.ipynb output_lookback50.ipynb -p lookback 50
papermill parameterized_notebook.ipynb output_universe_ndx.ipynb -p universe ndx100
```

### 5.4 Jupytext for notebook-script sync

`jupytext` allows notebooks to be stored as scripts (`.py` or `.Rmd`) while
still being executable as notebooks:

```bash
# Install jupytext
pip install jupytext

# Pair notebook with script
jupytext --set-formats ipynb,py notebook.ipynb

# Edit as script
vim notebook.py

# Execute as notebook
jupyter notebook notebook.ipynb
```

This gives you script-like version control with notebook-like interactivity.

## 6. Best Practices for Notebook Usage

### 6.1 Notebook hygiene

- **Restart kernel and run all** before sharing or committing.
- **Clear outputs** before committing (`jupyter nbconvert --clear-output`).
- **Use version control** — commit notebooks but exclude outputs.
- **Document assumptions** — markdown cells explaining data sources,
  parameters, and expected outputs.

### 6.2 Notebook organization

```
notebooks/
├── exploration/          # Throwaway analysis
├── analysis/             # One-off research questions
├── tutorials/            # Educational notebooks
└── templates/            # Reusable notebook templates
```

### 6.3 When to use notebooks

| Use Case | Notebook | Script |
|---|---|---|
| Exploratory analysis | ✅ | ❌ |
| Data visualization | ✅ | ⚠️ (matplotlib) |
| Production pipeline | ❌ | ✅ |
| Scheduled jobs | ❌ | ✅ |
| Team collaboration | ⚠️ | ✅ |
| Code review | ❌ | ✅ |
| Reproducibility | ⚠️ | ✅ |

## 7. Tools for Better Notebook Workflows

### 7.1 nbdev

`nbdev` treats notebooks as source code, generating documentation and
tests from notebooks:

```python
# #| hide
# import libraries

# #| export
# def my_function(x):
#     """Function documentation."""
#     return x * 2
```

```bash
# Generate docs and tests
nbdev_build_lib
nbdev_build_docs
nbdev_test
```

### 7.2 Jupytext

As discussed, sync notebooks with scripts for version control.

### 7.3 Papermill

Parameterize and execute notebooks programmatically for batch runs.

### 7.4 Voilà

Turn notebooks into interactive dashboards without exposing code.

### 7.5 Binder

Share executable notebooks without requiring users to install dependencies.

## 8. Migration Strategies

### 8.1 Gradual migration

Don't try to convert all notebooks at once:

1. **Identify production notebooks** — those used for repeated workflows.
2. **Extract functions** — move reusable code to modules.
3. **Add tests** — test extracted functions.
4. **Convert to script** — create script wrapper around notebook logic.
5. **Deprecate notebook** — mark as exploratory, point to script.

### 8.2 Notebook archival

Keep notebooks for historical reference but clearly mark as archived:

```markdown
# ARCHIVED: Exploratory Analysis

**Status:** Archived for historical reference only.
**Production code:** See `src/momentum_strategy.py`
**Last updated:** 2024-01-15

This notebook was used for initial exploration of momentum strategies.
The production implementation is in `src/momentum_strategy.py` with
tests in `tests/test_momentum.py`.
```

## 9. Anti-Patterns in Notebook Usage

1. **Notebook as production code** — using notebooks for scheduled
   pipelines or production services.
2. **No kernel restart** — running cells out of order, hidden state.
3. **Large outputs committed** — bloating Git repositories.
4. **No documentation** — notebooks without markdown explanation.
5. **Copy-paste between notebooks** — code duplication instead of
   shared modules.
6. **Ignoring version control** — notebooks not committed to Git.

## 10. Key References

- Jupyter documentation (`jupyter.org`).
- `jupytext` documentation (`jupytext.readthedocs.io`).
- `papermill` documentation (`papermill.readthedocs.io`).
- `nbdev` documentation (`nbdev.fast.ai`).
- *Python for Data Analysis* (McKinney) — pandas and Jupyter workflows.
- *Interactive Data Science* — various tutorials on notebook best practices.
