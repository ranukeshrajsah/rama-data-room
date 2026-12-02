---
id: hyperparameter-optimization
title: "Hyperparameter Optimization: Grid Search, Random Search, Bayesian Methods, and Multi-Fidelity"
domain: machine_learning
subdomain: optimization
abstract: "A treatise on hyperparameter optimization: search strategies (grid, random, Bayesian, evolutionary), multi-fidelity methods, and practical guidelines for tuning ML models."
keywords: ["hyperparameter optimization", "grid search", "random search", "Bayesian optimization", "multi-fidelity", "early stopping", "hyperband"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Bergstra, J. & Bengio, Y. (2012). Random search for hyper-parameter optimization. JMLR, 13, 281–305."
  - "Snoek, J., Larochelle, H., & Adams, R. P. (2012). Practical Bayesian optimization of machine learning algorithms. NeurIPS 2012."
  - "Li, L. et al. (2018). Hyperband: A novel bandit-based approach to hyperparameter optimization. JMLR, 18, 1–52."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/26_MACHINE_LEARNING/15_hyperparameter_optimization.md
document_type: document
last_reviewed: 2026-11-25
---

# Hyperparameter Optimization

## What are hyperparameters?

Hyperparameters are configuration choices set before training, not learned from data:

- **Model complexity**: number of trees, network depth, regularization strength.
- **Training dynamics**: learning rate, batch size, epochs.
- **Algorithm-specific**: kernel choice, distance metric, clustering k.

Unlike parameters (learned during training), hyperparameters are chosen by the practitioner or automated search.

## Search strategies

### Grid search

Exhaustively try all combinations of hyperparameter values.

**Advantages**: simple, parallelizable, guarantees coverage.
**Disadvantages**: exponential in number of hyperparameters, wastes time on unimportant parameters, may miss optimal values between grid points.

**When to use**: few hyperparameters (≤3), all equally important, discrete values.

### Random search

Sample hyperparameters uniformly (or from distributions) from search space.

**Key insight** (Bergstra & Bengio, 2012): if only few hyperparameters matter, random search finds good configurations faster than grid search. Grid search wastes evaluations on unimportant dimensions.

**Advantages**: efficient for high-dimensional spaces, easy to implement, parallelizable.
**Disadvantages**: no guarantee of coverage, may miss regions.

**When to use**: many hyperparameters, some unimportant, continuous ranges.

### Bayesian optimization

Model performance as function of hyperparameters, use surrogate to guide search.

**Algorithm**:
1. Define search space (continuous, discrete, or mixed).
2. Fit surrogate model (Gaussian process, random forest, TPE) to observed (hyperparameters, performance) pairs.
3. Use acquisition function (expected improvement, UCB, probability of improvement) to select next hyperparameters to try.
4. Evaluate true objective, update surrogate, repeat.

**Advantages**: sample-efficient, handles expensive objectives, works with mixed search spaces.
**Disadvantages**: surrogate model overhead, may get stuck in local optima, complex to implement.

**Common implementations**: Optuna, Hyperopt, scikit-optimize, BoTorch.

### Evolutionary algorithms

Population-based search:
- **Genetic algorithms**: mutate/crossover hyperparameter vectors.
- **Evolution strategies**: perturb parameters, select best.
- **Differential evolution**: population-based, good for continuous spaces.

**Advantages**: handles mixed/discrete spaces, parallelizable, robust.
**Disadvantages**: many evaluations needed, complex tuning.

### Multi-fidelity methods

Use cheap approximations to evaluate hyperparameters before expensive full evaluation.

#### Successive Halving (SH)

1. Start with many configurations, evaluate on small budget (few epochs, subset of data).
2. Keep top 1/η configurations, increase budget.
3. Repeat until budget exhausted.

**Hyperband** (Li et al., 2018): extends SH by running multiple SH with different budget allocations — better exploration-exploitation tradeoff.

#### Learning curve extrapolation

Fit model to learning curve (performance vs. budget), extrapolate to full budget, prune unpromising configurations early.

#### Multi-fidelity Bayesian optimization

Use cheap evaluations (few epochs, subset of data) as additional observations for surrogate.

**Advantages**: dramatic speedup when full evaluation expensive.
**Disadvantages**: approximation may not correlate with full performance, requires careful budget allocation.

## Practical considerations

### Search space design

- **Log scale for learning rates**: sample `lr ~ 10^Uniform(-5, -1)` not uniform.
- **Log scale for regularization**: similar reasoning.
- **Categorical for discrete choices**: optimizer, kernel, activation.
- **Conditional spaces**: only tune relevant hyperparameters (e.g., don't tune `max_depth` if using `max_leaf_nodes`).

### Number of evaluations

Rule of thumb: 50-100 evaluations for Bayesian optimization, 100-1000 for random search, depends on evaluation cost.

### Parallelization

Most methods support parallel evaluation:
- Random search: trivially parallel.
- Grid search: parallel across grid points.
- Bayesian optimization: sequential by nature, but can use batch acquisition.
- Multi-fidelity: parallel across configurations.

### Early stopping

For iterative algorithms (neural networks, boosting), stop training when validation performance plateaus:
- **Fixed patience**: stop after N epochs without improvement.
- **Relative improvement**: stop if improvement < threshold.
- **Learning rate reduction**: reduce LR when plateau, stop if no improvement after reduction.

Early stopping acts as regularization and saves computation.

### Nested cross-validation

For unbiased performance estimation:
- Outer loop: k-fold CV for performance.
- Inner loop: hyperparameter search within each outer fold.

Prevents optimistic bias from tuning on validation data.

## Common pitfalls

### Overfitting to validation

Repeatedly evaluating on same validation set → validation becomes test set. Mitigations:
- Use nested CV.
- Keep test set untouched.
- Use one-standard-error rule (choose simplest model within 1 SE of best).

### Ignoring interaction effects

Grid search misses interactions between hyperparameters. Random/Bayesian search handle better.

### Wrong search space

Too narrow: miss optimal. Too wide: waste evaluations. Use domain knowledge + preliminary experiments.

### Insufficient budget

Complex models (deep nets) need more evaluations. Simple models (linear) need fewer.

## Hyperparameter importance

Not all hyperparameters matter equally. Use:
- **fANOVA**: functional ANOVA to decompose variance.
- **Partial dependence**: how performance changes with each hyperparameter.
- **Permutation importance**: shuffle hyperparameter values, measure performance drop.

Focus search on important hyperparameters, fix unimportant ones.

## Applications

- **Neural networks**: learning rate, batch size, architecture, regularization.
- **Gradient boosting**: learning rate, max depth, n_estimators, subsample.
- **SVM**: C, gamma, kernel.
- **Random forests**: n_estimators, max_depth, min_samples_split.
- **Any ML model**: hyperparameters exist everywhere.

## Tools

- **Optuna**: Bayesian optimization, pruners, parallel.
- **Hyperopt**: TPE-based Bayesian optimization.
- **Ray Tune**: distributed hyperparameter search.
- **Weights & Biases**: experiment tracking + sweeps.
- **scikit-learn**: GridSearchCV, RandomizedSearchCV.

## References within the treatise

Bergstra & Bengio (2012); Snoek et al. (2012); Li et al. (2018) Hyperband; Jamieson & Talwalkar (2016) non-stochastic best arm; Falkner et al. (2018) BOHB.

## Bayesian optimization mathematics

### The surrogate model

Bayesian optimization treats the unknown objective `f(θ)` (e.g., negative CV loss as a function of hyperparameters `θ`) as a random function with a prior — almost always a **Gaussian process**:

```
f(θ) ~ GP(μ(θ), k(θ, θ'))
```

After observing `D = {(θ_i, y_i)}_{i=1}^n`, the posterior predictive at a new point `θ*` is Gaussian:

```
f(θ*) | D ~ N( μ_post(θ*), σ²_post(θ*) )
```

with closed-form mean and variance from the GP conditioning equations. The kernel `k` encodes smoothness assumptions — the Matérn-5/2 or squared-exponential kernels are standard; ARD (automatic relevance determination) versions learn a length-scale per hyperparameter, effectively performing automatic relevance weighting.

### Acquisition functions

The surrogate alone doesn't choose the next point — an **acquisition function** `a(θ)` balances exploration (high posterior variance) and exploitation (high posterior mean):

- **Probability of improvement (PI)**: `a(θ) = P(f(θ) > f* + ε)` where `f*` is the best observed value. Simple but can be too greedy.
- **Expected improvement (EI)**: `a(θ) = E[max(0, f(θ) - f*)]` — has a closed form under the GP posterior:
  `EI(θ) = σ(θ)[γ Φ(γ) + φ(γ)]` where `γ = (μ(θ) - f*)/σ(θ)`. EI is the default in most libraries.
- **Upper confidence bound (UCB)**: `a(θ) = μ(θ) + κ·σ(θ)` — explicit explore/exploit knob via `κ`; `κ ≈ 2` is a common choice.
- **Entropy search / predictive entropy**: maximize expected information gain about the optimum — more principled, more expensive.

Each iteration: maximize `a(θ)` over the search space (itself a nonconvex optimization, done by random sampling + local refinement), evaluate `f` at the argmax, update the GP, repeat. Because `a(θ)` is cheap to evaluate (closed form), hundreds of candidate points can be screened per iteration while only one expensive model fit is performed.

### Why BO beats random search on expensive objectives

Random search wastes evaluations in regions the surrogate already knows are bad. BO concentrates samples where the GP predicts either high mean or high uncertainty — the classic explore/exploit tradeoff. Empirically BO needs roughly an order of magnitude fewer evaluations than random search for expensive objectives like neural network training, though the advantage shrinks for cheap objectives where random search's simplicity wins.

### TPE: the other major surrogate

Tree-structured Parzen Estimator (Bergstra et al., 2011) replaces the GP with two density models: `l(θ)` fitted to observations below a quantile threshold and `g(θ)` fitted to the rest. The acquisition is `EI ∝ l(θ)/g(θ)` — points likely under the good-density but unlikely under the bad-density. TPE handles mixed discrete/continuous spaces natively, scales better than GPs to many observations, and powers Hyperopt. Its weakness: less principled uncertainty quantification than a GP.

## Hyperband worked example

Suppose we have 81 candidate configurations and a budget of 81 "units" (e.g., epochs or a data subset) per configuration for full evaluation.

**Successive Halving** with `η = 3`:
- Round 1: evaluate all 81 configs on budget 1 (say 1 epoch each). Keep top `81/3 = 27`.
- Round 2: evaluate those 27 on budget 3. Keep top 9.
- Round 3: evaluate 9 on budget 9. Keep top 3.
- Round 4: evaluate 3 on budget 27. Keep top 1.

Total budget: `81·1 + 27·3 + 9·9 + 3·27 + 1·81 = 81 + 81 + 81 + 81 + 81 = 405` units vs. `81 × 81 = 6561` for full evaluation of everything — a 16× saving, at the risk that a configuration that looks bad at 1 epoch would have been best at 81.

**Hyperband** runs several SH brackets in parallel with different `(n_configs, min_budget)` tradeoffs — e.g., one bracket explores many configs cheaply, another explores few configs thoroughly — and picks the best final result across brackets. This hedges against the "slow starter" problem where the best config needs many epochs before it shines.

## Learning curve extrapolation

For iterative algorithms, performance vs. budget often follows a saturating curve `y(b) = a - c·b^{-α}`. Fit this to early observations (e.g., first 20% of epochs), extrapolate to full budget, and prune configurations whose predicted final score can't beat the current incumbent. This is the principle behind early stopping as a multi-fidelity method and behind tools like `learning_curve` in sklearn and the `MedianStop`/`LearningRate` pruners in Optuna.

## Pseudocode: Bayesian optimization loop

```
Input: search space Θ, objective f(θ) (returns CV score), budget N
1. Initialize: evaluate f at n_init random points (e.g., 5-10 via Latin hypercube)
2. Fit GP surrogate on {(θ_i, y_i)}
3. For t = n_init+1 to N:
     a. θ_t = argmax_θ a(θ; GP)         # acquisition optimization
     b. y_t = f(θ_t)                     # expensive true evaluation
     c. Add (θ_t, y_t) to data; refit GP
4. Return θ* = argmax y_i, optionally refit on full data
```

Practical details: standardize `y` before fitting the GP; use log-transform for strictly positive objectives; add a small jitter for numerical stability; for mixed spaces, enumerate discrete dimensions or use warped kernels.

## Comparison table

| Method | Evaluations needed | Handles mixed space | Sequential/parallel | Best for |
|--------|-------------------|--------------------|--------------------|----------|
| Grid search | Exhaustive `Π|grid_i|` | Discrete only | Parallel | ≤3 important params |
| Random search | ~50-1000 | Any | Parallel | Many params, cheap evals |
| Bayesian opt (GP) | ~20-50 | Via warping | Sequential/batch | Expensive evals, few params |
| TPE | ~50-200 | Native | Sequential/batch | Mixed spaces, many evals |
| Evolutionary | ~100s-1000s | Any | Population-parallel | Non-smooth, deceptive landscapes |
| Hyperband/SH | Adaptive | Any | Parallel brackets | Iterative training, early stopping |
| BOHB | Adaptive | Any | Parallel | Expensive + iterative combined |

## Advanced topics

### Multi-objective HPO

When optimizing accuracy *and* inference latency *and* model size simultaneously, scalarization (weighted sum) hides the tradeoff frontier. Pareto-based methods (ParEGO, NSGA-II style) maintain a set of non-dominated configurations and let the practitioner pick from the frontier afterward.

### HPO for neural architecture search

Architecture search is HPO at larger scale: the "hyperparameters" include layer counts, widths, connectivity patterns. Weight-sharing methods (ENAS, DARTS) amortize evaluation cost by training a supernet once and deriving sub-architectures — related but distinct from classical HPO.

### HPO with constraints and priors

Domain knowledge can be injected as priors over the search space (e.g., learning rate almost certainly in `[1e-5, 1e-1]` on log scale), as constraints (e.g., model must fit in memory), or as multi-fidelity approximations (small data subset correlates with full-data performance).

## Common pitfalls (expanded)

- **Optimizing the wrong objective**: CV score is a proxy; if deployment cares about latency, include it in the objective or as a constraint.
- **Budget misallocation**: spending 90% of compute on the final evaluation of one config vs. exploring many — multi-fidelity methods exist precisely for this.
- **Ignoring seed variance**: deep learning results vary across seeds; evaluate finalists with multiple seeds before declaring a winner.
- **Categorical explosion**: too many discrete choices (optimizers × schedulers × architectures) make even random search sparse; prune the space with domain knowledge first.
- **Static search spaces**: the best `learning_rate` depends on `batch_size` and `n_epochs`; consider conditional or multi-stage search (coarse-to-fine).
- **Forgetting to log everything**: without experiment tracking, failed runs leave no trace and you cannot diagnose whether the search space or the optimizer was at fault; log every evaluation's hyperparameters, metric, and cost.
- **Reusing validation for both search and reporting**: the reported score of the winning configuration is biased upward because selection used the same data; keep a final untouched test set for honest reporting.
- **Underestimating seed variance**: for stochastic training, a single-seed evaluation can rank lucky configurations above genuinely better ones; evaluate finalists across multiple seeds.

## Search space design in depth

The search space is itself a modeling decision and often matters more than the optimizer:

- **Log-uniform for scale parameters**: learning rates, regularization strengths, and kernel bandwidths live on multiplicative scales — good values span orders of magnitude (`1e-5` to `1e-1`). Uniform sampling in log space gives equal probability per decade; uniform sampling in linear space wastes nearly all samples near the upper bound.
- **Bounded transforms**: parameters with natural ranges (dropout ∈ [0,1), momentum ∈ [0,1)) should be sampled in their valid range — use logit transforms for probabilities or truncated distributions.
- **Conditional spaces**: only tune `max_depth` when the learner uses depth-based growth; only tune `C` for SVMs that have it. Sampling irrelevant dimensions wastes budget and can distort the surrogate.
- **Categorical choices**: optimizer (Adam/SGD), activation (ReLU/GELU), kernel (linear/RBF) — treat as categorical, not ordinal. One-hot or native categorical handling in the surrogate.
- **Architecture parameters**: for neural nets, layer widths and depths interact strongly — prefer staged search (fix architecture, tune optimization; then tune architecture) or weight-sharing supernets.

## The final evaluation protocol

HPO produces a winner `θ*` — but `θ*` was selected because it maximized a noisy CV estimate, so its *apparent* score is optimistically biased (the winner's curse). The honest protocol:

1. Run HPO on the training+validation pool with internal CV.
2. Take the top few configurations (not just the single best).
3. Re-evaluate each finalist on the untouched test set — or better, run a fresh nested CV.
4. Report the test-set score of the selected config, acknowledging it is still slightly optimistic because selection used the same test set if you peeked.

For maximum rigor: split data into train/validation/test *before* HPO; run all search on train+validation; evaluate the winner once on test. If you must iterate on test results, you've converted it into validation and need a new test set.

## Cost-aware optimization

When evaluations cost real money (GPU-hours, API calls), the objective should include cost: `objective = score - λ·cost` or constrained `max score s.t. cost ≤ budget`. Multi-fidelity methods are the primary cost-saving tool, but also consider:

- **Learning curve early stopping**: kill clearly-bad runs after 10% of budget.
- **Successive halving on data subsets**: evaluate on 10% of data first, promote promising configs.
- **Transfer learning across tasks**: warm-start the surrogate with observations from related problems (e.g., same model family, different dataset).
- **Meta-learning**: train a model that predicts good hyperparameters from dataset features (OpenML-CC18 style) — works when you have many past experiments.

## Reading learning curves for HPO

The learning curve (validation score vs. training budget) is the most underused diagnostic in HPO:

- **Still rising at max budget**: the configuration is undertrained — increase epochs or decrease learning rate; don't prune it.
- **Plateaued early**: the configuration has converged; extra budget is wasted — prune or reduce its allocation.
- **Noisy/erratic**: learning rate too high or batch size too small — the optimization itself is unstable.
- **Diverging**: loss exploded — check for NaNs, too-large LR, or bad initialization.

Plotting these curves for the top configurations after HPO reveals whether the winner is genuinely better or just lucky at the evaluated budget. Two configs tied at 50 epochs may diverge at 200 — extend the budget for finalists before final selection.

## Exercises

1. Derive the closed-form EI for a GP predictive `N(μ, σ²)` and explain why EI → 0 as `σ → 0` in regions far from the optimum.
2. Implement a simple TPE-like ratio `l(θ)/g(θ)` using kernel density estimates on a 1-D toy objective and visualize the acquisition landscape.
3. For Hyperband with `η = 3`, `n_configs = 27`, `min_budget = 1`, `max_budget = 27`, compute the total budget consumed and compare with exhaustive evaluation.
4. Explain why log-uniform sampling for learning rate is better than uniform sampling, using the fact that good learning rates span orders of magnitude.
5. A GP surrogate with ARD length-scales finds that `max_depth` has a very short length-scale and `learning_rate` a long one. Interpret this in terms of hyperparameter importance.
6. Design an HPO experiment comparing grid, random, and Bayesian search on a gradient-boosting model with 5 hyperparameters; specify the budget and evaluation metric.

## Further reading

- Bergstra & Bengio, "Random Search for Hyper-Parameter Optimization" (JMLR, 2012).
- Snoek, Larochelle & Adams, "Practical Bayesian Optimization of Machine Learning Algorithms" (NeurIPS, 2012).
- Bergstra et al., "Algorithms for Hyper-Parameter Optimization" (NeurIPS, 2011) — TPE.
- Li et al., "Hyperband: A Novel Bandit-Based Approach to Hyperparameter Optimization" (JMLR, 2018).
- Falkner, Klein & Hutter, "BOHB: Robust and Efficient Hyperparameter Optimization at Scale" (ICML, 2018).
- Bischl et al., "Hyperparameter Optimization: Foundations, Algorithms, Best Practices, and Open Issues" (WIREs DMKD, 2023) — modern survey.
