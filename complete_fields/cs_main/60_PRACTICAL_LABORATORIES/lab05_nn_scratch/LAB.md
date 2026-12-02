---
id: lab05
title: "Lab 05 — Neural Network From Scratch (NumPy)"
domain: practical_laboratories
subdomain: machine_learning
abstract: "Implement a 2-layer MLP with manual backpropagation in NumPy, train it to solve XOR, and inspect loss/predictions — no ML framework."
keywords: [neural network, backpropagation, numpy, xor, from-scratch, lab]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["nn_from_scratch.py in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/60_PRACTICAL_LABORATORIES/lab05_nn_scratch/LAB.md
document_type: document
last_reviewed: 2026-11-24
---

# Lab 05 — Neural Network From Scratch




## 1. Title
NN From Scratch (NumPy).

## 2. Objective
Derive and implement forward/backward passes for a tiny MLP; observe
non-convex optimization on XOR; connect to backprop theory (Rumelhart 1986).

## 3. Theory
- Architecture: 2→8 (tanh) →1 (sigmoid); binary cross-entropy loss.
- Backprop: `dz2 = (yhat−y)/n`; chain rule through `W2`, `tanh'`, `W1`.
- XOR is not linearly separable → hidden layer required.

## 4. Prerequisites
Linear algebra (matmul, broadcasting); calculus chain rule; Python+NumPy.

## 5. Environment
`/opt/anaconda3/bin/python3` (NumPy 2.4.6 confirmed). No GPU needed.

## 6. Tools
`nn_from_scratch.py`; NumPy only.

## 7. Source code
`lab05_nn_scratch/nn_from_scratch.py` — full training loop + asserts.

## 8. Instructions
1. `cd lab05_nn_scratch`
2. `/opt/anaconda3/bin/python3 nn_from_scratch.py`
3. Vary hidden size, LR, epochs; observe convergence.

## 9. Expected behavior
Loss decreases ~0.74 → <0.001; predictions `[0,1,1,0]`.

## 10. Test cases
- Final assertion `pred == [0,1,1,0]`.
- Loss monotonic-ish decrease (print every 10k epochs).
- Manual gradient check (extension): finite differences vs analytic grads.

## 11. Expected output
`epoch 0 loss ~0.74`, `epoch 20000 loss <0.001`, `XOR learned.`

## 12. Performance analysis
Full-batch GD on 4 samples: 30k epochs runs in ~1-2 s (NumPy overhead
dominates). Larger nets need mini-batches + vectorization; this lab is
about correctness, not speed. Note: 4-sample batch means gradient noise
is zero — convergence depends on init/architecture.

## 13. Common errors
- Wrong `tanh'` derivative (`1−a1²`, not `1−tanh(z)`).
- Forgetting `/n` in `dz2` → gradients n× too large.
- Shape bugs: `db` needs `keepdims=True` for broadcast.
- Sigmoid overflow for large |z| → clip or use stable formulation.
- Local minima: some seeds/architectures stall (we use 8 hidden units, LR 0.5).

## 14. Debugging
- Print loss each epoch for first 100 to spot divergence.
- Gradient check via finite differences on one parameter.
- Visualize decision boundary (matplotlib extension).

## 15. Security
No direct security surface. Note: training on untrusted data →
data poisoning; model files can hide malicious payloads (pickle risk).

## 16. Extensions
- Mini-batch + Adam optimizer; add L2 regularization.
- Swap activation to ReLU; add dropout.
- Train on MNIST (sklearn digits subset) with softmax output.
- Compare against `sklearn.MLPClassifier`/PyTorch equivalent.

## 17. Exercises
1. Derive gradients on paper, then verify numerically.
2. Make it learn XOR with only 2 hidden units — does it always converge?
3. Add weight decay and measure effect on loss curve.

## 18. References
- Rumelhart, Hinton, Williams 1986 (backprop) — lit-backprop-1986.
- Nielsen, Neural Networks and Deep Learning (free online book).
- 26_MACHINE_LEARNING, 27_DEEP_LEARNING corpus sections.

## Verification audit (2026-11-24)
3/3 tests pass (tests/test_nn_from_scratch.py). Note: importing the module runs the full 30k-epoch XOR training (~1s, numpy required). Verified 2026-11-24.
