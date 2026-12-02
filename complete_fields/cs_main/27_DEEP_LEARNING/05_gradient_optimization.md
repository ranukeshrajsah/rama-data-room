---
id: gradient-optimization
title: "Gradient-Based Optimization: Algorithms, Convergence, and Modern Practice"
domain: deep_learning
subdomain: optimization
abstract: "A comprehensive treatise on gradient-based optimization for neural networks: gradient descent variants, adaptive methods (Adam, AdamW), learning rate schedules, and convergence theory."
keywords: ["gradient descent", "SGD", "Adam", "AdamW", "learning rate", "optimization", "convergence"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Kingma, D. P. & Ba, J. (2015). Adam: A method for stochastic optimization. ICLR 2015."
  - "Loshchilov, I. & Hutter, F. (2019). Decoupled weight decay regularization. ICLR 2019."
  - "Ruder, S. (2016). An overview of gradient descent optimization algorithms. arXiv:1609.04747."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/27_DEEP_LEARNING/05_gradient_optimization.md
document_type: document
last_reviewed: 2026-11-25
---

# Gradient-Based Optimization

## The optimization problem

Training a neural network minimizes loss function `L(θ)` over parameters `θ`:

```
θ* = argmin_θ L(θ)
```

For large datasets, we can't compute exact gradient (requires all data). Instead, use **stochastic gradient descent (SGD)**: compute gradient on mini-batch.

## Gradient descent variants

### Batch gradient descent

```
θ_{t+1} = θ_t - η ∇L(θ_t)    where ∇L computed over all data
```

**Pros**: stable convergence to optimum.
**Cons**: slow for large datasets, memory intensive.

### Stochastic gradient descent (SGD)

```
θ_{t+1} = θ_t - η ∇L_i(θ_t)    where ∇L_i computed on single sample i
```

**Pros**: fast, memory efficient, can escape local minima.
**Cons**: noisy gradients, may not converge precisely.

### Mini-batch gradient descent

```
θ_{t+1} = θ_t - η (1/B) Σ_{i∈batch} ∇L_i(θ_t)
```

where `B` = batch size (typically 32-256).

**Pros**: balance speed and stability, standard in practice.
**Cons**: need to tune batch size.

## Momentum

Standard SGD oscillates in narrow valleys. **Momentum** accumulates velocity:

```
v_t = β v_{t-1} + η ∇L(θ_t)
θ_{t+1} = θ_t - v_t
```

where `β` = momentum coefficient (typically 0.9).

**Benefits**:
- Smooths updates, reduces oscillation.
- Helps escape shallow local minima.
- Accelerates convergence in consistent directions.

## Adaptive learning rates

Different parameters may need different learning rates. Adaptive methods adjust per-parameter.

### AdaGrad

Accumulate squared gradients:

```
G_t = G_{t-1} + ∇L(θ_t)²
θ_{t+1} = θ_t - η ∇L(θ_t) / (√G_t + ε)
```

**Pros**: adapts to sparse gradients, no need to tune learning rate as much.
**Cons**: learning rate decreases over time, may stop learning too early.

### RMSProp

Exponential moving average of squared gradients:

```
v_t = β v_{t-1} + (1-β) ∇L(θ_t)²
θ_{t+1} = θ_t - η ∇L(θ_t) / (√v_t + ε)
```

Fixes AdaGrad's decreasing learning rate.

### Adam

Combines momentum and RMSProp:

```
m_t = β_1 m_{t-1} + (1-β_1) ∇L(θ_t)        (first moment - momentum)
v_t = β_2 v_{t-1} + (1-β_2) ∇L(θ_t)²       (second moment - adaptive LR)

m̂_t = m_t / (1-β_1^t)                       (bias correction)
v̂_t = v_t / (1-β_2^t)

θ_{t+1} = θ_t - η m̂_t / (√v̂_t + ε)
```

**Default parameters**: `β_1 = 0.9`, `β_2 = 0.999`, `ε = 1e-8`, `η = 0.001`.

**Pros**: works well out-of-the-box, adaptive per-parameter, handles sparse gradients.
**Cons**: can converge to sharp minima that generalize poorly, may not find global optimum.

### AdamW

Adam with **decoupled weight decay**:

```
θ_{t+1} = θ_t - η m̂_t / (√v̂_t + ε) - ηλθ_t
```

Weight decay applied directly to parameters, not through gradient. Better generalization than Adam with L2 regularization. **Standard for transformers**.

## Learning rate schedules

Learning rate `η` typically decays over training.

### Step decay

Reduce LR by factor at fixed intervals:

```
η_t = η_0 · γ^⌊t/T⌋
```

where `T` = steps between decays, `γ` = decay factor.

### Exponential decay

```
η_t = η_0 · exp(-t/τ)
```

### Cosine annealing

Smooth decay following cosine curve:

```
η_t = η_min + 0.5(η_max - η_min)(1 + cos(πt/T))
```

### Warmup

Increase LR linearly at start, then decay:

```
η_t = η_max · t/warmup_steps    (t < warmup_steps)
η_t = decay_schedule(t)          (t ≥ warmup_steps)
```

Important for transformers — prevents early instability.

### Cyclic learning rates

Cycle LR between min and max to escape local minima:

```
η_t = η_min + 0.5(η_max - η_min)(1 + cos(2πt/T))
```

## Convergence theory

### Convex optimization

For convex loss, gradient descent converges to global optimum at rate `O(1/t)` for smooth functions, `O(1/√t)` for nonsmooth.

### Non-convex optimization

Neural network loss is non-convex. Gradient descent converges to **stationary point** (where gradient = 0) at rate `O(1/√t)` for smooth functions.

**Local minima vs. saddle points**: In high dimensions, saddle points are more common than local minima. Gradient descent can escape saddle points but may get stuck in local minima.

### Stochastic gradient descent

SGD converges to neighborhood of optimum. With decreasing learning rate `η_t = η_0/t^α` (α ∈ (0.5, 1]), converges almost surely.

## Practical considerations

### Learning rate selection

Most important hyperparameter. Rules of thumb:
- **SGD**: 0.01-0.1, needs tuning.
- **Adam**: 0.001 default, works well.
- **AdamW**: 0.0001-0.001, tune for transformers.

**Learning rate finder**: try range of LRs, plot loss vs. LR, choose LR at steepest descent.

### Batch size

- **Small batch** (32-64): more noise, better generalization, slower convergence.
- **Large batch** (256-512): less noise, faster convergence, may need LR scaling.
- **Rule**: when increasing batch size by k, increase LR by √k or k.

### Gradient clipping

Prevent exploding gradients:

```
if ||∇L|| > threshold:
    ∇L ← ∇L · threshold/||∇L||
```

Common for RNNs, transformers.

### Mixed precision training

Use 16-bit floats for forward/backward pass, 32-bit for accumulation:

- **Speed**: ~2x faster on modern GPUs.
- **Memory**: half memory usage.
- **Stability**: loss scaling to prevent underflow.

## Advanced optimizers

### Nesterov accelerated gradient (NAG)

Look ahead before updating:

```
v_t = β v_{t-1} + η ∇L(θ_t - βv_{t-1})
θ_{t+1} = θ_t - v_t
```

Faster convergence than momentum.

### AdaDelta

Adaptive learning rate without manual tuning:

```
Δθ_t = -η Δθ_{t-1} / (√E[Δθ²]_{t-1} + ε) · (√E[g²]_{t-1} + ε)
```

### Yogi

Improves Adam's second moment estimation for better convergence.

### Lion

Google's optimizer (2023): sign-based updates, memory efficient.

## Optimization challenges

### Saddle points

In high dimensions, saddle points are more common than local minima. Gradient descent can escape but slowly.

**Solutions**: momentum, adaptive methods, noise injection.

### Sharp vs. flat minima

Sharp minima generalize poorly; flat minima generalize better. Adam tends to find sharper minima than SGD — may explain why SGD sometimes generalizes better despite slower convergence.

**Solutions**: weight decay, early stopping, batch normalization.

### Loss landscape

Neural network loss landscape is complex with many local minima, saddle points, plateaus. Modern optimizers navigate this landscape effectively but understanding remains incomplete.

## Applications

Gradient-based optimization is used for:
- **Neural network training**: primary method.
- **Matrix factorization**: collaborative filtering, PCA.
- **Support vector machines**: dual problem optimization.
- **Logistic regression**: convex optimization.
- **Any differentiable objective**: automatic differentiation enables gradient computation.

## References within the treatise

Kingma & Ba (2015) Adam; Loshchilov & Hutter (2019) AdamW; Ruder (2016) optimization overview; Bottou et al. (2018) optimization for deep learning; Goodfellow, Bengio & Courville (2016).

## Optimizer taxonomy and comparison

| Optimizer | Update rule | Memory | Best for | Notes |
|---|---|---|---|---|
| SGD | `θ ← θ - η∇L` | 1× | CNNs, final fine-tuning | Needs momentum + LR tuning |
| SGD+momentum | `v = βv + η∇L` | 2× | General | β=0.9 typical |
| Nesterov | Look-ahead momentum | 2× | Faster convergence | Slightly better than momentum |
| AdaGrad | Accumulate g² | 1× | Sparse features | LR decays too fast |
| RMSProp | EMA of g² | 2× | RNNs | Fixed AdaGrad decay |
| Adam | m + v | 2× | General default | β1=0.9, β2=0.999 |
| AdamW | Adam + decoupled WD | 2× | Transformers | Standard for LLMs |
| LAMB | Adam + layer-wise LR | 2× | Large batch | Scales to huge batches |
| Adafactor | Factored second moment | ~1× | Memory-bound | Approximate Adam |
| Lion | Sign-based | 1× | LLMs (Google) | Memory efficient |
| Muon | Orthogonalized momentum | 2× | LLMs (2024) | New SOTA contender |
| SOAP | Preconditioned Adam | ~4× | Large models | Second-order-ish |

## Adam variants in detail

### AMSGrad

Reddi et al. (2018) showed Adam can fail to converge on some convex problems because `v_t` (second moment) can decrease, making the effective step size increase. **AMSGrad** fixes this by maintaining a maximum of past `v` values:

```
v̂_t = max(v̂_{t-1}, v_t)
```

This guarantees convergence but rarely changes practical performance.

### Nadam

Nesterov-accelerated Adam: applies the look-ahead idea to the momentum term. Converges faster in practice but can be less stable.

### Adamax

Replaces the `L2` norm in the second moment with `L∞` norm (`max(|g|)`), making it more robust to outliers in gradients.

### RAdam

Liu et al. (2019) proposed **Rectified Adam**, which corrects Adam's bias in early training when `v_t` is poorly estimated. Prevents the large initial steps that can destabilize training.

## Large-batch optimization

Training with batch sizes >1024 requires special handling:

- **LARS/LAMB** (You et al., 2017; You et al., 2020): layer-wise adaptive rate scaling; LAMB extends LARS to Adam and scales to batch sizes of 32k+ for BERT pretraining.
- **Linear scaling rule**: multiply LR by `k` when multiplying batch size by `k` (for SGD); for Adam, sqrt scaling is often used.
- **Warmup is critical**: large batches need longer warmup (thousands of steps) to avoid divergence.
- **Gradient noise scale**: beyond a critical batch size, larger batches don't improve convergence speed — they just use more compute per step.

## Modern optimizers (2023-2025)

- **Lion** (Chen et al., 2023): uses sign of momentum rather than adaptive second moment; memory efficient (no `v_t` storage); competitive with AdamW on LLM training.
- **Muon** (Jordan et al., 2024): orthogonalizes the momentum matrix via Newton-Schulz iteration; shows strong results on transformer training, especially for the hidden layers. Represents a shift toward structured preconditioning.
- **SOAP** (Vyas et al., 2024): combines Adam's adaptivity with Shampoo's preconditioning; currently among the best optimizers for large-scale LLM training.

## Learning rate finder

The **LR range test** (Smith, 2015):

1. Start with very small LR (e.g., 1e-7).
2. Increase LR exponentially each batch (e.g., ×1.3).
3. Plot loss vs. LR.
4. Choose LR at the point where loss decreases most steeply (before it diverges).

This finds a good LR in one training run instead of grid search.

## Learning rate schedules in practice

| Schedule | Formula | When to use |
|---|---|---|
| Constant | `η` | Short fine-tuning |
| Step decay | `η · γ^⌊t/T⌋` | Simple, predictable |
| Cosine | `η_min + 0.5(η_max-η_min)(1+cos(πt/T))` | Most common for transformers |
| Warmup + cosine | Linear warmup then cosine | Standard for LLMs |
| WSD | Warmup, stable, decay | Modern LLM recipe |
| One-cycle | Triangle up then down | Fast convergence, needs tuning |

## Convergence theory deep dive

For **L-smooth** functions (gradient is L-Lipschitz), gradient descent with `η ≤ 1/L` satisfies:

```
min_{t≤T} ||∇L(θ_t)||² ≤ 2L(L(θ_0) - L(θ*)) / T
```

i.e., converges to a stationary point at rate `O(1/T)`. For non-convex deep learning, this is the best general guarantee — no algorithm can do better without additional assumptions.

**Polyak-Łojasiewicz (PL) condition**: if the loss satisfies `||∇L||² ≥ 2μ(L - L*)`, gradient descent converges linearly to the global optimum. Many overparameterized networks approximately satisfy PL, explaining their fast convergence.

## Weight decay and regularization

Weight decay is not just regularization — it interacts with the optimizer:

- **L2 in gradient**: `∇L += λθ` — coupled with adaptive LR; less effective.
- **Decoupled (AdamW)**: `θ ← θ(1 - ηλ)` — independent of gradient scaling; standard.
- **Schedule**: often increased late in training (e.g., WSD schedules) to find flatter minima.

## Exercises

1. Implement SGD, momentum, Adam, and AdamW in NumPy; compare their convergence on a simple non-convex function.
2. Implement the LR range test and use it to find a good LR for training an MLP on MNIST.
3. Compare Adam and SGD+momentum on a small CNN; discuss which generalizes better and why.
4. Research and implement a simple version of Lion or Muon; compare to AdamW on a small transformer task.
5. Analyze the effect of batch size on convergence speed and final accuracy for a fixed model and dataset.

## Second-order and quasi-Newton methods

While first-order methods dominate deep learning, second-order methods offer faster convergence at higher per-step cost:

- **L-BFGS**: limited-memory BFGS approximates the inverse Hessian using the last `m` gradient pairs. Works well for small networks and convex problems; rarely used for large deep networks due to memory and poor scaling with batch noise.
- **Natural gradient**: uses the Fisher information matrix `F = E[∇log p · ∇log p^T]` as a preconditioner, respecting the geometry of the parameter space. K-FAC approximates `F` as a Kronecker product, making it tractable for moderate networks.
- **SOAP/Shampoo**: modern preconditioned optimizers that maintain running estimates of gradient second moments in matrix form; currently state-of-the-art for some large-scale LLM training runs.

## Gradient noise and implicit regularization

SGD's noise is not a bug — it's a feature:

- **Implicit bias**: SGD converges to solutions that generalize better than the empirical risk minimizer would suggest (Soudry et al., 2018 showed SGD finds max-margin solutions for linearly separable data).
- **Flat minima**: noise helps escape sharp minima; large batches reduce noise and may converge to sharper minima that generalize worse.
- **Annealing**: decreasing LR over time reduces noise, allowing convergence to a precise minimum.

## Distributed optimization

Large-scale training distributes optimization across devices:

- **Data parallelism**: each device computes gradients on a data shard; gradients are averaged (all-reduce) before updating. Standard for most training.
- **Large-batch training**: requires LAMB/LARS or careful LR scaling; beyond critical batch size, returns diminish.
- **Asynchronous SGD**: workers update a shared parameter server without synchronization; can diverge — largely superseded by synchronous methods.

## Hyperparameter tuning strategies

- **Learning rate**: most important; use LR finder or grid search over 1e-5 to 1e-1.
- **Batch size**: start with 32-256; scale LR when changing.
- **Weight decay**: 1e-4 to 1e-2 for AdamW; tune on validation.
- **β1, β2**: Adam defaults (0.9, 0.999) usually work; for LLMs sometimes β2=0.95 is better.
- **Warmup steps**: ~1-3% of total steps for transformers.

## Common optimization pathologies

| Symptom | Cause | Fix |
|---|---|---|
| Loss NaN early | LR too high; bad init | Lower LR; check init; use bf16 |
| Loss plateaus high | Dead ReLUs; vanishing grads | Lower LR decay; add skip connections |
| Train ≪ val gap | Overfitting | Dropout, weight decay, augmentation |
| Oscillating loss | LR too high; batch too small | Reduce LR; increase batch size |
| Slow convergence | Bad conditioning; poor optimizer | Adam; normalize features; gradient clipping |
| Divergence late | LR schedule wrong; instability | Check warmup; reduce peak LR; add clipping |

## Exercises (continued)

6. Implement L-BFGS in NumPy and compare to Adam on a small non-convex problem.
7. Analyze the implicit bias of SGD: train a linear model on separable data and show it converges to max-margin solution.
8. Implement gradient accumulation and verify it produces identical results to a single large batch.
9. Compare the convergence speed of Adam, SGD+momentum, and Nesterov on a fixed task.
10. Research and summarize the SOAP optimizer's approach to preconditioning.

## Summary

Gradient-based optimization is the engine of deep learning. From simple SGD to sophisticated adaptive methods like AdamW, Lion, and Muon, the field has evolved to handle increasingly large models and datasets. Understanding the tradeoffs — convergence speed vs. generalization, memory vs. compute, theory vs. practice — is essential for training neural networks effectively. The next treatise in this directory applies these optimization principles to the specific architecture that dominates modern deep learning: the transformer — and its predecessors in computer vision. Together, these treatises trace the arc from biological inspiration to the large-scale training recipes that produce today's foundation models.

## A worked example: one Adam step by hand

Consider a single parameter `θ = 0.5` with loss `L(θ) = θ²`, so `∇L = 2θ = 1.0`. Use Adam defaults `β1 = 0.9, β2 = 0.999, ε = 1e-8, η = 0.001` at step `t = 1` (m, v initialized to 0):

```
m_1 = 0.9·0 + 0.1·1.0   = 0.1
v_1 = 0.999·0 + 0.001·1.0 = 0.001
m̂_1 = 0.1 / (1 - 0.9^1) = 1.0
v̂_1 = 0.001 / (1 - 0.999^1) ≈ 1.0
θ_1 = 0.5 - 0.001 · 1.0 / (√1.0 + 1e-8) ≈ 0.499
```

Two observations. First, the bias-corrected update is essentially `η · sign(g)` on the first step — Adam takes a near-constant step regardless of gradient magnitude, which is why warmup matters. Second, on this quadratic, Adam will keep stepping by ~`η` per iteration until `|g|` shrinks enough that `m̂/√v̂ < g`-relative effects dominate; plain SGD with `η = 0.01` would take a much larger first step (`θ ← 0.49`) but then slow down linearly. This illustrates the core tradeoff: Adam normalizes away gradient scale (fast on ill-conditioned problems) at the cost of a fixed step-size floor early in training.

## Sharpness-aware minimization

A complementary line of work attacks generalization directly rather than convergence speed. **Sharpness-Aware Minimization (SAM)** (Foret et al., 2021) replaces `min_θ L(θ)` with a minimax objective:

```
min_θ max_{||ε|| ≤ ρ} L(θ + ε)
```

The inner maximization finds the worst-case perturbation of radius `ρ` in parameter space; the outer minimization prefers parameters whose neighborhoods all have low loss — i.e., flat minima. In practice SAM is approximated by a two-step procedure: (1) ascend the gradient to `θ + ρ·g/||g||`, (2) compute the gradient at the perturbed point and descend. SAM roughly doubles per-step cost but often improves generalization, and it composes cleanly with AdamW.

## Choosing an optimizer: decision guide

| Situation | Recommended | Why |
|---|---|---|
| Transformer pretraining | AdamW + cosine + warmup | Robust, decoupled WD |
| CNN from scratch | SGD+momentum or AdamW | SGD often generalizes better at convergence |
| Fine-tuning LLMs | AdamW, small LR, no warmup or short warmup | Preserve pretrained features |
| Memory-constrained | Adafactor, 8-bit Adam | Factorized/quantized moments |
| Very large batch (>32k) | LAMB, SOAP | Layer-wise scaling prevents divergence |
| Research on optimizer design | Lion, Muon, SOAP | Active frontier |

The pragmatic default remains AdamW with a cosine schedule and warmup; deviate only when you have a measured reason (generalization gap, memory pressure, or batch-size constraints).

## Convergence diagnostics

In practice, "convergence" is judged by held-out metrics, not gradient norms:

- **Gradient norm**: spikes early (warmup), then should decay smoothly; persistent spikes suggest LR too high or batch outliers.
- **Update-to-weight ratio** `||Δθ|| / ||θ||`: should stay roughly constant (~1e-3); a rising ratio warns of instability even when loss looks fine.
- **Loss landscape probes**: perturb converged weights and re-measure loss — flat response indicates a flat minimum, which correlates with better generalization.
