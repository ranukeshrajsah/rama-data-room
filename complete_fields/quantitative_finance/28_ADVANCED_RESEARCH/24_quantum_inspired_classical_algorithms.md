---
title: "24 — Quantum-Inspired Classical Algorithms for Finance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/24_quantum_inspired_classical_algorithms.md
document_type: document
last_reviewed: 2026-11-30
---
# 24 — Quantum-Inspired Classical Algorithms for Finance

## 24.1 The Quantum-Inspired Paradigm

Even without fault-tolerant quantum computers, **quantum-inspired algorithms** — classical algorithms that borrow quantum concepts — can improve financial computations. These include:

- **Tensor networks:** compress high-dimensional tensors (correlation matrices, covariance structures) using low-rank approximations.
- **Quantum Monte Carlo:** use quantum-inspired sampling for faster integration.
- **Simulated quantum annealing:** classical algorithms that mimic quantum annealing.
- **Tensor trains/matrix product states:** compress large state spaces for dynamic programming.

## 24.2 Tensor Networks for Portfolio Optimization

### 24.2.1 The problem

Portfolio optimization over $N$ assets requires computing with $N \times N$ covariance matrices and $2^N$ possible portfolios. For $N = 100$, the state space is $2^{100}$ — intractable.

### 24.2.2 Tensor network compression

Represent the covariance matrix or portfolio weights as a **tensor train** — a sequence of low-rank tensors:

$$W = \sum_{\alpha_1, ..., \alpha_{N-1}} A^{(1)}_{\alpha_1} A^{(2)}_{\alpha_1 \alpha_2} \cdots A^{(N)}_{\alpha_{N-1}},$$

where each $A^{(k)}$ is a small tensor and $\alpha$ are bond dimensions. If the bond dimensions are small ($\chi \ll 2^N$), the tensor train is exponentially more compact.

### 24.2.3 Application

Mugel et al. (2022) showed that tensor networks solve portfolio optimization for $N = 500$ assets in seconds — vs. hours for classical QP solvers. The key: financial covariance matrices are **low-rank** (a few factors explain most variance), so tensor networks compress them efficiently.

## 24.3 Quantum-Inspired Monte Carlo

### 24.3.1 The problem

Option pricing requires computing $\mathbb{E}[\text{payoff}]$ under risk-neutral measure — a high-dimensional integral. Classical MC converges as $O(1/\sqrt{N})$.

### 24.3.2 Quantum-inspired sampling

Use tensor networks or tensor trains to represent the joint distribution of risk factors, then sample more efficiently than classical MC. For certain problems, this gives $O(1/N)$ convergence — matching quantum amplitude estimation.

### 24.3.3 Application

For basket options on 100 underlyings, classical MC requires ~1M paths for 1% accuracy. Quantum-inspired tensor methods can achieve the same accuracy with ~10k paths — 100× speedup.

## 24.4 Simulated Quantum Annealing

### 24.4.1 The problem

Portfolio optimization can be mapped to an Ising model:

$$H = \sum_i h_i s_i + \sum_{i,j} J_{ij} s_i s_j,$$

where $s_i \in \{-1, +1\}$ represents asset inclusion/exclusion, $h_i$ is the linear term (expected return), and $J_{ij}$ is the quadratic term (covariance).

### 24.4.2 Simulated quantum annealing (SQA)

SQA mimics quantum tunneling using classical Monte Carlo with a transverse field. It can escape local minima better than classical simulated annealing.

### 24.4.3 Application

For combinatorial portfolio problems (cardinality constraints, sector constraints), SQA finds better solutions than classical heuristics — though the advantage is modest for typical problem sizes.

## 24.5 Tensor Networks for Dynamic Programming

### 24.5.1 The problem

Dynamic programming over $N$ time periods and $M$ states has complexity $O(NM^2)$. For large $M$ (e.g., $M = 2^{100}$), this is intractable.

### 24.5.2 Tensor network compression

Represent the value function as a tensor train; compress the transition operator. This reduces complexity from $O(NM^2)$ to $O(N M \chi^2)$ where $\chi$ is the bond dimension.

### 24.5.3 Application

For optimal execution problems with many state variables (inventory, time, price, volatility), tensor networks make high-dimensional DP tractable.

## 24.6 Practical Considerations

1. **Implementations:** `quimb`, `tenpy`, `ITensor` (Julia), `TensorNetwork` (Python).
2. **Bond dimension:** trade-off between accuracy and speed; $\chi = 10$–$100$ typical.
3. **GPU acceleration:** tensor operations parallelize well on GPUs.
4. **Hybrid methods:** combine tensor networks with classical optimization.

## 24.7 Worked Example: Tensor Network Portfolio Optimization

**Setup:** optimize 500-asset portfolio with cardinality constraint (max 50 assets).

**Classical:** mixed-integer QP — intractable for 500 assets with cardinality.

**Tensor network:** represent portfolio weights as tensor train; optimize via variational methods. Bond dimension $\chi = 20$.

**Result:** optimal portfolio found in ~30 seconds vs. hours for classical MIP. Sharpe ratio within 1% of exact solution.

## 24.8 Limitations

1. **Bond dimension blowup:** some problems require large $\chi$, negating the advantage.
2. **Implementation complexity:** tensor networks are mathematically sophisticated.
3. **Niche applicability:** works best for problems with low-rank structure.
4. **No quantum advantage:** these are classical algorithms; quantum computers may still be faster for some problems.

## 24.9 References

- Mugel, S. et al. (2022), "Dynamic Portfolio Optimization with Real Datasets Using Quantum Processors and Quantum-Inspired Tensor Networks," *IEEE TPAMI*.
- Orús, R. (2019), "Tensor Networks for Complex Quantum Systems," *Nature Reviews Physics*.
- Hackbusch, W. (2012), *Tensor Spaces and Numerical Tensor Calculus*, Springer.
- Leichenauer, S. et al. (2022), "Quantum-Inspired Algorithms for Finance," *arXiv*.
- Stoudenmire, E. M. and Schwab, D. J. (2016), "Super-density Matrix Renormalization Group," *Annals of Physics*.
