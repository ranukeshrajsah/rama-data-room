---
title: "15.3 Cross-Validation for Financial Machine Learning: Purging, Embossing, and Combinatorial Schemes"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/03_CROSS_VALIDATION_FINANCIAL_ML_PURGED_EMBARGO_COMBINATORIAL.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.3 Cross-Validation for Financial Machine Learning: Purging, Embossing, and Combinatorial Schemes

## 15.3.1 Why Standard k-Fold Fails in Finance

Standard $k$-fold cross-validation assumes observations are i.i.d. or at least exchangeable. Financial data violate this assumption in three structural ways:

1. **Serial dependence.** Returns and features are autocorrelated; labels constructed over a forward horizon overlap across adjacent time steps.
2. **Non-stationarity.** The joint distribution $p(x_t, y_t)$ drifts over time — volatility regimes, factor premia, and microstructure change.
3. **Overlapping labels.** If $y_t = \sum_{h=1}^{H} r_{t+h}$ (forward $H$-period return), then $y_t$ and $y_{t+1}$ share $H-1$ of the same returns; an observation in the training set shares its label's *randomness* with an observation in the test set even when the rows are different.

The consequence is **leakage through the test set**: random k-fold will place $t$ in train and $t+1$ in test, and because $y_{t+1}$ contains returns that also appear in $y_t$, the model effectively sees the answer. Reported CV scores are optimistically biased — often dramatically — and, worse, model selection based on them is unstable: the ranking of hyperparameters under leaky CV need not match ranking under honest evaluation.

López de Prado's *Advances in Financial Machine Learning* (2018) formalizes the fixes: **purging**, **embargoing**, and **combinatorial purged cross-validation (CPCV)**. This chapter presents them with precise definitions and worked examples.

## 15.3.2 Formal Setup

Let the dataset be $\{(x_t, y_t)\}_{t=1}^{T}$ ordered in time. A **labeling scheme** defines, for each $t$, a set of future times $\mathcal{L}(t) \subseteq \{t+1, ..., t+H_{\max}\}$ contributing to $y_t$. For a simple forward-return label, $\mathcal{L}(t) = \{t+1, ..., t+H\}$.

Two observations $t$ and $s$ are **dependent** if their information sets or label windows overlap: formally, $\mathcal{I}(t) \cap \mathcal{I}(s) \neq \emptyset$ where $\mathcal{I}(t)$ is the union of times used to construct both $x_t$ (lookback window) and $y_t$ (forward window). Standard random splits ignore this dependence.

Define the **overlap graph**: vertices are observations; edge $(t,s)$ exists if $t \in \mathcal{I}(s)$ or $s \in \mathcal{I}(t)$. A valid CV split must not place adjacent-in-time (dependent) observations on opposite sides of the train/test boundary.

## 15.3.3 Purged K-Fold

**Definition (purge).** Given a test fold $\mathcal{T} \subset \{1,...,T\}$, the **purged training set** is

$$
\mathcal{D}_{\text{train}} = \{t \notin \mathcal{T} : \mathcal{I}(t) \cap \mathcal{I}(\mathcal{T}) = \emptyset\},
$$

i.e., drop every training observation whose label window or feature window overlaps any test observation's label/feature window. For the common case of an $H$-period forward label and features with lookback $L$, the purge removes approximately $H + L$ observations on each side of the test fold.

**Implementation sketch (Python):**

```python
import numpy as np

def purged_kfold_indices(T, H, L, k=5):
    """Yield (train_idx, test_idx) with purged boundaries."""
    bounds = np.linspace(0, T, k + 1).astype(int)
    for i in range(k):
        test = np.arange(bounds[i], bounds[i + 1])
        # test observations span label windows [t, t+H]
        test_start = test.min()
        test_end = test.max() + H          # labels reach H ahead
        train_mask = np.ones(T, dtype=bool)
        # purge train points whose labels/features overlap test span
        train_mask[max(0, test_start - L - H): min(T, test_end + L + H)] = False
        train_mask[test] = False
        yield np.where(train_mask)[0], test
```

In practice, the exact purge depends on the labeling scheme; a conservative implementation purges $H_{\max} + L_{\max}$ samples on both sides of each test block.

**Contiguous vs. interleaved folds.** For time series, the test fold should be a *contiguous block* (time-ordered CV), not scattered indices — scattered test points let the model interpolate between them and hide regime-dependence. Purged contiguous k-fold: split $[1,T]$ into $k$ contiguous blocks; for each block as test, purge training points within $H+L$ of the block edges, train on the remainder (which is two disjoint segments — before and after the test block).

## 15.3.4 Embargo

Purge removes observations whose *windows overlap* the test set. **Embargo** removes an additional buffer *after* the test set (in time), addressing a subtler leak: serial correlation in features/residuals means a training observation just after the test block still shares regime information with the test block, and — more importantly for labels — a test observation's label may extend into the post-test period while post-test training labels extend backward? No — labels only look forward. The real reason for embargo:

> Even when label windows do not overlap, features computed from data *after* the test period can encode information about the test period through serial correlation (e.g., volatility clustering: a volatility spike inside the test block predicts elevated volatility just after it). A model trained on post-test data learns regime patterns that "explain" the test block.

**Definition.** After the test fold ends at time $t_e$, embargo all training observations with $t \le t_e + E$ where $E$ is the embargo length, typically $E \geq H$ (the label horizon) or a multiple of the feature lookback. Symmetrically, purge handles the pre-test side.

Embargo matters most for medium-frequency strategies (daily/weekly bars, $H = 5$–$63$). For ultra-high-frequency data with tiny $H$, purge alone often suffices.

## 15.3.5 Combinatorial Purged Cross-Validation (CPCV)

Purged k-fold has a structural weakness: each test fold is one contiguous block, so each CV run trains on a *different* time segment — the model sees different regimes across folds, and the average score mixes regime effects with model quality. It also produces only $k$ train/test splits, a small sample of possible evaluations.

**CPCV** (López de Prado 2018, Ch. 7) generates many more splits while preserving purge/embargo discipline:

1. Partition the time index into $N$ contiguous **groups** (e.g., $N = 6$ or 10).
2. Choose $k$ groups as test (e.g., $k = 2$), the remaining $N - k$ as train candidate.
3. Apply purge + embargo to the train candidate relative to the test groups.
4. Repeat over all $\binom{N}{k}$ combinations — e.g., $\binom{10}{2} = 45$ splits.

The key benefit: **each observation appears in the test set multiple times** across combinations, and each train set is a union of non-contiguous segments covering most of the timeline. This produces:

- **Backtest-path dispersion**: the $\binom{N}{k}$ score distribution estimates the variance of strategy performance across plausible historical orderings — the raw material for probability-of-backtest-overfitting (PBO) and for confidence intervals on Sharpe.
- **Less regime bias**: every regime appears in both train and test across combinations.

**Pseudocode:**

```python
def cpcv_splits(T, N_groups=10, k_test=2, H=5, L=20, embargo=5):
    groups = np.array_split(np.arange(T), N_groups)
    for test_groups in combinations(range(N_groups), k_test):
        test_idx = np.concatenate([groups[g] for g in test_groups])
        # purge: drop train obs whose [t-L, t+H] window hits test span
        keep = np.ones(T, dtype=bool)
        for g in test_groups:
            lo, hi = groups[g][0], groups[g][-1]
            keep[max(0, lo - L - H): min(T, hi + H + embargo + L)] = False
        keep[test_idx] = False
        yield np.where(keep)[0], test_idx
```

With $N=10, k=2$ you get 45 splits; each model fit is more expensive, so CPCV is typically applied at the *model-selection* stage (comparing a handful of candidates), not inside a large hyperparameter search.

## 15.3.6 Purged CV in Practice: Walk-Forward as a Special Case

**Walk-forward (rolling) CV** is the industry-standard alternative: train on $[1, t_0]$, test on $[t_0+1, t_0+h]$, roll forward. It is automatically purge/embargo-safe if the gap between train end and test start is $\geq H$ (embargo) — though the pre-test purge for overlapping *features* is usually satisfied since features only look backward. Walk-forward's weakness: only one path through time, high variance in the score, and the training window choice (expanding vs. rolling) is itself a hyperparameter. Use it for final validation; use CPCV for model/hyperparameter selection.

## 15.3.7 Evaluation Metrics Under Dependence

Even with honest splits, evaluation metrics must respect dependence:

- **Sharpe ratio inference**: use the Ledoit–Wolf / Bailey–López de Prado deflated Sharpe framework; the variance of the Sharpe estimator scales with the *effective* number of independent bets, not the number of observations. Annualization factor should be based on the number of *non-overlapping* periods: if labels overlap by $H$, effective sample size is $T/H$.
- **IC with Newey–West**: information coefficient series $\{\mathrm{IC}_t\}$ are autocorrelated; use Newey–West/HAC standard errors with lag $\geq H$ before claiming significance.
- **Cross-sectional vs. time-series**: for cross-sectional equity models, each date gives one IC observation; $T$ dates is the sample size, not $T \times N$.

## 15.3.8 Numerical Illustration

Suppose daily equity data, $T = 2{,}500$ days, label = 5-day forward return ($H=5$), features with max lookback $L = 126$ (6-month momentum). Purge window $= H + L = 131$ days on each side of every test block.

- **Naive 5-fold**: test blocks of 500 days; training set for fold 1 is days 501–2500 *including* days 506–630 whose labels overlap test days 501–505, and features of test-adjacent days. Expected leakage: substantial.
- **Purged 5-fold**: each test block loses ~131 training days on each side → effective training ~1,740 days per fold; score drops typically 10–40% vs. naive.
- **CPCV $N=10, k=2$**: 45 splits; each test set is 2 non-adjacent (or adjacent) groups of 250 days; purge removes up to ~131 days around each test group. Dispersion of the 45 Sharpe estimates gives the PBO input.

## 15.3.9 Common Mistakes

1. **Purging only labels, not features.** A training observation at $t$ whose *features* (lookback $L$) overlap the test period still leaks regime information; purge on the union of feature and label windows.
2. **Embargo in the wrong direction.** Embargo applies *after* the test block (forward in time). Some implementations embargo symmetrically; harmless but wasteful.
3. **Applying CPCV inside hyperparameter search.** 45 fits × 100 hyperparameter configs × refits = prohibitive. Use cheap purged k-fold for search, CPCV for final candidates.
4. **Ignoring label horizon in walk-forward.** If test block is days $[a,b]$ and next train starts at $b+1$, training labels at $b+1$ include returns from days $b+2..b+H$ — fine — but the *test* labels at day $b$ include returns through $b+H$, which are *future* relative to the next train block's features. Walk-forward is safe only if train always precedes test.
5. **Reporting mean CV score without dispersion.** With $k=5$ you have 5 numbers; report the distribution or use CPCV's 45.

## 15.3.10 References

- López de Prado, M. (2018), *Advances in Financial Machine Learning*, Wiley — Ch. 7 (cross-validation), Ch. 11–12 (backtest overfitting, PBO).
- Bailey, D. H. and López de Prado, M. (2014), "The Deflated Sharpe Ratio," *Journal of Portfolio Management*.
- Bergmeir, C. and Benítez, J. M. (2012), "On the Use of Cross-Validation for Time Series Predictor Evaluation," *Information Sciences*.
- Bergstra, J. and Bengio, Y. (2012), "Practical Bayesian Optimization of Machine Learning Algorithms," *NeurIPS* — nested-CV context for HPO.
- Hansen, P. R. and Lunde, A. (2005), "A Forecast Comparison of Volatility Models: Does Anything Beat a GARCH(1,1)?" *Journal of Applied Econometrics* — walk-forward precedent.
