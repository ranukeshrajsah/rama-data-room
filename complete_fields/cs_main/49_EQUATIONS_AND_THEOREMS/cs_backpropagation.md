---
id: eq-backpropagation
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Backpropagation (Chain Rule for Neural Networks)"
domain: equations_and_theorems
subdomain: optimization-ml
evidence_class: mathematical_derivation
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [backpropagation, chain rule, neural networks, automatic differentiation]
sources: [Rumelhart-Hinton-Williams 1986, Goodfellow "Deep Learning"]
related: [eq-gradient-descent, eq-attention-softmax]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/cs_backpropagation.md
document_type: document
last_reviewed: 2026-11-24
---

# Backpropagation

- **Name**: Backpropagation Algorithm (reverse-mode automatic differentiation)
- **Formal statement**: For a neural network computing $L = f_n \circ f_{n-1} \circ \cdots \circ f_1(x; \theta)$, gradients of $L$ w.r.t. each parameter are computed by applying the chain rule backwards through the network: $\frac{\partial L}{\partial \theta_i} = \frac{\partial L}{\partial a_n} \frac{\partial a_n}{\partial a_{n-1}} \cdots \frac{\partial a_{i+1}}{\partial \theta_i}$, where $a_i$ are layer activations.
- **Expression**: Forward pass: $a^{(l)} = \sigma(W^{(l)} a^{(l-1)} + b^{(l)})$. Backward pass: $\delta^{(l)} = (W^{(l+1)})^T \delta^{(l+1)} \odot \sigma'(z^{(l)})$; $\frac{\partial L}{\partial W^{(l)}} = \delta^{(l)} (a^{(l-1)})^T$; $\frac{\partial L}{\partial b^{(l)}} = \delta^{(l)}$.
- **Symbol definitions**: $a^{(l)}$ = activation at layer $l$; $z^{(l)}$ = pre-activation; $W^{(l)}, b^{(l)}$ = weights/biases; $\sigma$ = activation function; $\delta^{(l)}$ = error signal (gradient of loss w.r.t. pre-activation); $\odot$ = element-wise product.
- **Preconditions**: Network is a composition of differentiable functions; loss is differentiable; activations have known derivatives.
- **Assumptions**: Feedforward or recurrent computation graph is a DAG (or unrolled to one); gradients can be computed exactly via chain rule.
- **Proof/derivation**: Chain rule: for $y = g(f(x))$, $\frac{dy}{dx} = g'(f(x)) f'(x)$. Applied recursively: the gradient of loss w.r.t. early-layer parameters is the product of local Jacobians along the path. Backpropagation computes this efficiently by caching forward activations and propagating error signals backward — computing all parameter gradients in $O(\text{network size})$ time, same order as forward pass.
- **Interpretation**: The algorithm that makes deep learning practical — it reduces gradient computation from exponential (naive chain rule expansion) to linear in network size. Every gradient in a deep network is computed by backpropagation (or its reverse-mode AD generalization).
- **Example**: For a 2-layer network $L = \frac{1}{2}(\hat{y} - y)^2$, $\hat{y} = W_2 \sigma(W_1 x + b_1) + b_2$: backprop computes $\delta_2 = \hat{y} - y$, then $\delta_1 = W_2^T \delta_2 \odot \sigma'(z_1)$, then gradients $\partial L/\partial W_2 = \delta_2 a_1^T$, etc.
- **Applications**: Training all neural networks (MLP, CNN, RNN, Transformer); automatic differentiation frameworks (PyTorch, TensorFlow implement backprop); scientific computing (adjoint methods for PDEs); any gradient-based optimization of compositional functions.
- **Limitations**: Requires differentiable activations (ReLU is piecewise differentiable); vanishing/exploding gradients in deep networks (mitigated by residual connections, normalization, careful initialization); memory-intensive (must store all activations); doesn't work for non-differentiable operations (needs workarounds: straight-through estimators, Gumbel-softmax).
- **Related**: eq-gradient-descent, eq-attention-softmax, eq-jensen-inequality.
- **References**: Rumelhart, Hinton, Williams (1986) "Learning representations by back-propagating errors"; Goodfellow et al., *Deep Learning*; Baydin et al. (2018) "Automatic differentiation in machine learning".

