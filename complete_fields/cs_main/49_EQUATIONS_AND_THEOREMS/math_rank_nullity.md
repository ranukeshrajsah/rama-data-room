---
id: eq-rank-nullity
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Rank–Nullity Theorem"
domain: equations_and_theorems
subdomain: linear_algebra
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [rank-nullity, linear algebra, kernel, image, dimension]
sources: [Axler "Linear Algebra Done Right", Strang "Introduction to Linear Algebra", Horn & Johnson "Matrix Analysis"]
related: [eq-lagrange-theorem-group, mf-linear-algebra]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_rank_nullity.md
document_type: document
last_reviewed: 2026-11-24
---

# Rank–Nullity Theorem

- **Name**: Rank–Nullity Theorem (dimension theorem / fundamental theorem of linear maps)
- **Formal statement**: For a linear map $T: V \to W$ between finite-dimensional vector spaces:
$$\dim V = \dim \ker T + \dim \operatorname{im} T$$
Equivalently for an $m \times n$ matrix $A$: $\operatorname{rank}(A) + \operatorname{nullity}(A) = n$ (number of columns).
- **Expression**: $\dim V = \dim(\ker T) + \operatorname{rank}(T)$, where $\operatorname{rank}(T) = \dim(\operatorname{im} T)$.
- **Symbol definitions**: $V, W$ finite-dimensional vector spaces; $T$ linear map; $\ker T = \{v : T(v) = 0\}$ null space; $\operatorname{im} T = \{T(v)\}$ range/column space; $\operatorname{rank}$ = dimension of image; $\operatorname{nullity}$ = dimension of kernel.
- **Preconditions**: $V$ finite-dimensional.
- **Assumptions**: $T$ linear (preserves addition and scalar multiplication).
- **Proof/derivation**: Let $B = \{b_1, \ldots, b_k\}$ be a basis of $\ker T$; extend to basis $\{b_1,\ldots,b_k, v_1,\ldots,v_r\}$ of $V$. Then $\{T(v_1),\ldots,T(v_r)\}$ is a basis of $\operatorname{im} T$: they span (any $T(v)$ decomposes via kernel part + combination of $v_i$'s) and are independent (a linear relation $\sum c_i T(v_i) = 0$ gives $\sum c_i v_i \in \ker T$, forcing all $c_i = 0$ by basis independence). Hence $\dim V = k + r = \dim \ker T + \dim \operatorname{im} T$.
- **Interpretation**: the input space splits into "lost" dimensions (kernel, mapped to zero) and "preserved" dimensions (rank, dimension of output image). Rank measures how much information survives the map.
- **Example**: Projection $T: \mathbb{R}^3 \to \mathbb{R}^2$, $T(x,y,z) = (x,y)$: $\ker T = \{(0,0,z)\}$ dim 1, $\operatorname{im} T = \mathbb{R}^2$ dim 2; $3 = 1 + 2$. Matrix $A = \begin{pmatrix}1&0\\0&0\end{pmatrix}$: rank 1, nullity 1, $1 + 1 = 2$ columns.
- **Applications**: solving linear systems (consistency conditions); rank of matrices in data analysis (PCA effective dimension); network flow / graph Laplacians; control theory (controllability); cryptography (rank of parity-check matrices).
- **Limitations**: finite-dimensional only (infinite-dimensional analogs need care); gives dimensions, not explicit bases (though proof constructs them); no direct bound on condition number or numerical rank.
- **Related**: eq-lagrange-theorem-group, mf-linear-algebra.
- **References**: Axler, *Linear Algebra Done Right*; Strang, *Introduction to Linear Algebra*.
