---
id: eq-gradient-descent
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Gradient Descent Update Rule"
domain: equations_and_theorems
subdomain: optimization-ml
evidence_class: mathematical_derivation
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [gradient descent, optimization, learning rate, backpropagation]
sources: [Ruder 2016 "An overview of gradient descent", Goodfellow "Deep Learning"]
related: [eq-backpropagation, eq-attention-softmax, eq-jensen-inequality]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/cs_gradient_descent.md
document_type: document
last_reviewed: 2026-11-24
---

# Gradient Descent

- **Name**: Gradient Descent (batch, stochastic, mini-batch variants)
- **Formal statement**: To minimize a differentiable loss function $L(\theta)$, iteratively update parameters in the direction of the negative gradient: $\theta_{t+1} = \theta_t - \eta \nabla_\theta L(\theta_t)$, where $\eta > 0$ is the learning rate.
- **Expression**: $\theta_{t+1} = \theta_t - \eta \, \nabla_\theta L(\theta_t)$; batch GD uses full-data gradient $\nabla L = \frac{1}{n}\sum_i \nabla \ell(x_i, y_i; \theta)$; SGD uses single-sample gradient; mini-batch uses a subset.
- **Symbol definitions**: $\theta$ = model parameters; $L$ = loss function; $\nabla_\theta L$ = gradient of loss w.r.t. parameters; $\eta$ = learning rate (step size); $t$ = iteration index; $\ell$ = per-example loss.
- **Preconditions**: $L$ differentiable w.r.t. $\theta$; a gradient oracle (exact or stochastic); bounded variance for SGD convergence guarantees.
- **Assumptions**: Loss landscape reasonably behaved (Lipschitz gradient for convergence proofs); learning rate chosen appropriately; data distribution stationary.
- **Proof/derivation**: Descent lemma: for $L$ with $\beta$-Lipschitz gradient, $L(\theta - \eta \nabla L) \le L(\theta) - \eta(1 - \beta\eta/2)\|\nabla L\|^2$. With $\eta < 2/\beta$, each step decreases $L$ → converges to a stationary point ($\nabla L = 0$). For non-convex $L$, converges to local minima or saddle points. SGD convergence: with decreasing $\eta_t$, $\sum \eta_t = \infty$, $\sum \eta_t^2 < \infty$, converges to stationary point in expectation under smoothness + bounded variance.
- **Interpretation**: The foundational optimization algorithm of machine learning — all neural network training is gradient descent (via backpropagation to compute gradients). The learning rate controls the exploration-exploitation trade-off: too small = slow, too large = divergence.
- **Example**: Linear regression: $L(\theta) = \frac{1}{2n}\|X\theta - y\|^2$. Gradient: $\nabla L = \frac{1}{n}X^T(X\theta - y)$. Update: $\theta \leftarrow \theta - \eta \frac{1}{n}X^T(X\theta - y)$. With appropriate $\eta$ (e.g., $\eta = 1/\lambda_{max}(X^TX/n)$), converges to least-squares solution.
- **Applications**: Training all deep learning models; convex optimization (SVMs, logistic regression); reinforcement learning (policy gradients); hyperparameter tuning; scientific computing.
- **Limitations**: Can get stuck in local minima (non-convex); sensitive to learning rate and initialization; saddle points can slow convergence; vanilla GD doesn't handle sparse gradients or constraints well (needs variants: Adam, momentum, constrained optimization).
- **Related**: eq-backpropagation, eq-attention-softmax, eq-jensen-inequality, eq-cauchy-schwarz.
- **References**: Ruder (2016); Goodfellow et al., *Deep Learning*; Bottou et al. (2018) "Optimization methods for large-scale ML".
