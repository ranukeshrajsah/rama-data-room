---
id: mf-linear-algebra
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Linear Algebra: Foundations for Computing"
domain: mathematical_foundations
subdomain: linear_algebra
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
abstract: "Linear algebra essentials for computer science: vectors, matrices, linear transformations, eigenvalues, singular value decomposition, and applications in graphics, machine learning, and numerical computing."
keywords: [linear algebra, vectors, matrices, eigenvalues, SVD, machine learning, graphics, numerical computing]
sources: [Strang "Introduction to Linear Algebra", Axler "Linear Algebra Done Right", Horn & Johnson "Matrix Analysis"]
related: [mf-abstract-algebra, mf-numerical-analysis, mf-computational-geometry]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/04_MATHEMATICAL_FOUNDATIONS/01_linear_algebra.md
document_type: document
last_reviewed: 2026-11-24
---

# Linear Algebra: Foundations for Computing

## 1. Vectors and vector spaces

A **vector** is an element of a **vector space** $V$ over a field $F$ (usually $\mathbb{R}$ or $\mathbb{C}$). Vectors support addition and scalar multiplication.

### Examples

- **$\mathbb{R}^n$**: $n$-tuples of real numbers — the standard vector space
- **Polynomials**: $\mathbb{R}[x]$ of degree $< n$ — vector space of dimension $n$
- **Matrices**: $m \times n$ matrices — vector space of dimension $mn$
- **Functions**: continuous functions on $[0,1]$ — infinite-dimensional vector space

### Subspaces

A **subspace** $W \subseteq V$ is a subset closed under addition and scalar multiplication.

**Basis**: a set of vectors that spans $V$ and is linearly independent. All bases have same size = **dimension** $\dim V$.

## 2. Matrices

An $m \times n$ **matrix** $A$ has entries $a_{ij}$, $i = 1..m$, $j = 1..n$.

### Operations

- **Addition**: $(A + B)_{ij} = a_{ij} + b_{ij}$
- **Scalar multiplication**: $(cA)_{ij} = c \cdot a_{ij}$
- **Matrix multiplication**: $(AB)_{ij} = \sum_k a_{ik} b_{kj}$ — requires $A$'s columns = $B$'s rows
- **Transpose**: $(A^T)_{ij} = a_{ji}$
- **Inverse**: $A^{-1}$ such that $AA^{-1} = A^{-1}A = I$ (only for square invertible)

### Special matrices

- **Identity** $I$: diagonal ones
- **Diagonal**: nonzero only on diagonal
- **Symmetric**: $A = A^T$
- **Orthogonal**: $A^T A = I$ (preserves lengths/angles)
- **Positive definite**: $x^T A x > 0$ for all $x \neq 0$ (symmetric)

## 3. Linear transformations

A **linear transformation** $T: V \to W$ satisfies:
- $T(u + v) = T(u) + T(v)$ (additivity)
- $T(cu) = cT(u)$ (homogeneity)

Every linear transformation corresponds to a matrix (after choosing bases).

### Kernel and image

- **Kernel** $\ker T = \{v : T(v) = 0\}$ — vectors mapped to zero
- **Image** $\text{im } T = \{T(v) : v \in V\}$ — vectors that are outputs

**Rank-nullity theorem**: $\dim \ker T + \dim \text{im } T = \dim V$.

## 4. Systems of linear equations

### Gaussian elimination

Solve $Ax = b$ by row operations:
1. Forward elimination: reduce to upper triangular
2. Back substitution: solve from bottom up

**Complexity**: $O(n^3)$ for $n \times n$ system.

### LU decomposition

$A = LU$ where $L$ lower triangular, $U$ upper triangular. Solve $Ax = b$ via $Ly = b$, $Ux = y$.

### QR decomposition

$A = QR$ where $Q$ orthogonal, $R$ upper triangular. Used for least squares.

## 5. Eigenvalues and eigenvectors

For square matrix $A$, **eigenvalue** $\lambda$ and **eigenvector** $v \neq 0$ satisfy:
$$Av = \lambda v$$

### Characteristic polynomial

$\det(A - \lambda I) = 0$ — roots are eigenvalues.

### Properties

- Eigenvalues of $A^T$ = eigenvalues of $A$
- Eigenvalues of $A + B$ ≠ sum of eigenvalues in general
- Trace = sum of eigenvalues; determinant = product of eigenvalues

### Applications

- **PCA**: eigenvectors of covariance matrix = principal components
- **PageRank**: eigenvector of link matrix = ranking
- **Vibration analysis**: eigenvalues = natural frequencies
- **Stability analysis**: eigenvalues determine system stability

## 6. Singular value decomposition (SVD)

Any $m \times n$ matrix $A$ can be decomposed as:
$$A = U \Sigma V^T$$

where:
- $U$: $m \times m$ orthogonal (left singular vectors)
- $\Sigma$: $m \times n$ diagonal (singular values $\sigma_1 \geq \sigma_2 \geq \cdots \geq 0$)
- $V$: $n \times n$ orthogonal (right singular vectors)

### Properties

- Singular values = square roots of eigenvalues of $A^T A$
- Rank = number of nonzero singular values
- Best rank-$k$ approximation: truncate to top $k$ singular values

### Applications

- **PCA**: SVD of data matrix = principal components
- **Latent Semantic Analysis**: SVD of term-document matrix
- **Image compression**: truncate SVD
- **Recommender systems**: matrix factorization

## 7. Applications in computing

### Machine learning

- **Linear regression**: least squares via normal equations or QR
- **PCA**: dimensionality reduction via eigenvectors
- **Neural networks**: forward pass = matrix multiplication; backprop = gradient computation
- **SVM**: kernel methods use inner products

### Computer graphics

- **Transformations**: rotation, scaling, translation as matrices
- **Projections**: perspective/orthographic projection matrices
- **Lighting**: normal vectors, shading calculations
- **Mesh processing**: Laplacian eigenvectors for parameterization

### Numerical computing

- **Solving linear systems**: Gaussian elimination, LU, QR
- **Eigenvalue problems**: power iteration, QR algorithm
- **Least squares**: overdetermined systems
- **Matrix factorization**: SVD, LU, QR for efficient computation

### Quantum computing

- **Quantum states**: vectors in Hilbert space
- **Quantum gates**: unitary matrices (complex, $U^\dagger U = I$)
- **Measurement**: projectors onto eigenstates

## 8. Computational complexity

- **Matrix multiplication**: $O(n^3)$ naive, $O(n^{2.81})$ Strassen, $O(n^{2.37})$ current best
- **Gaussian elimination**: $O(n^3)$
- **Eigenvalue computation**: $O(n^3)$ for dense matrices
- **SVD**: $O(mn \min(m,n))$

**Sparse matrices**: special algorithms for sparse structures (Lanczos, conjugate gradient).

## 9. Summary

Linear algebra provides the mathematical foundation for vectors, matrices, and linear transformations. Key concepts — vector spaces, bases, eigenvalues, SVD — enable applications in machine learning (PCA, neural networks), computer graphics (transformations, projections), numerical computing (solving systems, least squares), and quantum computing. Gaussian elimination and matrix decompositions (LU, QR, SVD) are essential algorithms; understanding linear algebra is prerequisite for modern computing.

## 10. Formal definitions

### Vector space axioms

A **vector space** over a field $F$ is a set $V$ equipped with addition $+: V \times V \to V$ and scalar multiplication $\cdot: F \times V \to V$ satisfying, for all $u, v, w \in V$ and $a, b \in F$:

1. $u + v = v + u$ (commutativity)
2. $(u + v) + w = u + (v + w)$ (associativity)
3. There exists $0 \in V$ with $u + 0 = u$ (additive identity)
4. For each $u$ there exists $-u$ with $u + (-u) = 0$ (additive inverse)
5. $a(u + v) = au + av$ (distributivity over vector addition)
6. $(a + b)u = au + bu$ (distributivity over scalar addition)
7. $a(bu) = (ab)u$ (associativity of scalar multiplication)
8. $1u = u$ (unit)

### Span, linear independence, basis

- The **span** of $S = \{v_1, \dots, v_k\} \subseteq V$ is $\operatorname{span}(S) = \{\sum_i c_i v_i : c_i \in F\}$, the set of all finite linear combinations.
- $S$ is **linearly independent** if $\sum_i c_i v_i = 0$ implies all $c_i = 0$. Otherwise $S$ is **linearly dependent**, meaning some vector is a linear combination of the others.
- A **basis** is a linearly independent set that spans $V$. Equivalently, every $v \in V$ has a *unique* representation as a linear combination of basis vectors.

### Linear transformation and matrix representation

A map $T: V \to W$ between vector spaces over the same field is **linear** iff $T(u+v) = T(u) + T(v)$ and $T(cu) = cT(u)$ for all $u,v \in V$, $c \in F$. Fixing bases $\mathcal{B} = (b_1,\dots,b_n)$ of $V$ and $\mathcal{C} = (c_1,\dots,c_m)$ of $W$, the **matrix of $T$** is the $m \times n$ matrix $[T]_{\mathcal{C},\mathcal{B}}$ whose $j$-th column is the coordinate vector of $T(b_j)$ in basis $\mathcal{C}$. The fundamental theorem of linear algebra states: choosing different bases conjugates the matrix by the change-of-basis matrices.

### Inner product spaces

An **inner product** on $V$ is a map $\langle \cdot, \cdot \rangle : V \times V \to \mathbb{F}$ (with $\mathbb{F} = \mathbb{R}$ or $\mathbb{C}$) that is linear in the first argument, conjugate-symmetric ($\langle u,v\rangle = \overline{\langle v,u\rangle}$), and positive definite ($\langle v,v\rangle > 0$ for $v \neq 0$). On $\mathbb{R}^n$ the standard inner product is $\langle x,y\rangle = x^T y = \sum_i x_i y_i$. The **norm** induced is $\|x\| = \sqrt{\langle x,x\rangle}$. Two vectors are **orthogonal** if $\langle u,v\rangle = 0$; a set is **orthonormal** if all vectors have unit norm and are pairwise orthogonal.

### Singular value decomposition (formal)

**Theorem (existence of SVD).** Every $A \in \mathbb{R}^{m \times n}$ admits a factorization $A = U\Sigma V^T$ where $U \in \mathbb{R}^{m \times m}$ and $V \in \mathbb{R}^{n \times n}$ are orthogonal ($U^TU = I$, $V^TV = I$) and $\Sigma \in \mathbb{R}^{m \times n}$ is diagonal with nonnegative entries $\sigma_1 \geq \sigma_2 \geq \cdots \geq 0$ on the diagonal.

*Proof sketch.* The matrix $A^TA$ is symmetric positive semidefinite, hence by the spectral theorem it has an orthonormal eigenbasis $v_1,\dots,v_n$ with eigenvalues $\lambda_1 \geq \cdots \geq \lambda_n \geq 0$. Set $\sigma_i = \sqrt{\lambda_i}$ and $u_i = Av_i/\sigma_i$ for $\sigma_i > 0$; extend $\{u_i\}$ to an orthonormal basis of $\mathbb{R}^m$ arbitrarily. Then $Av_i = \sigma_i u_i$, which in matrix form is exactly $A = U\Sigma V^T$. $\square$

## 11. Theorem–proof pairs

### Rank–nullity theorem

**Theorem.** For a linear map $T: V \to W$ between finite-dimensional spaces, $\dim \ker T + \dim \operatorname{im} T = \dim V$.

*Proof.* Let $\{v_1,\dots,v_k\}$ be a basis of $\ker T$. Extend it to a basis $\{v_1,\dots,v_k, w_1,\dots,w_r\}$ of $V$, so $k + r = \dim V$. Claim: $\{T(w_1),\dots,T(w_r)\}$ is a basis of $\operatorname{im} T$. *Spanning:* any $T(v) \in \operatorname{im} T$ writes $v = \sum a_i v_i + \sum b_j w_j$, and $T(v_i) = 0$, so $T(v) = \sum b_j T(w_j)$. *Independence:* if $\sum b_j T(w_j) = 0$ then $T(\sum b_j w_j) = 0$, so $\sum b_j w_j \in \ker T$; writing it in the basis of $\ker T$ forces all $b_j = 0$. Hence $\dim \operatorname{im} T = r$ and $\dim \ker T + \dim \operatorname{im} T = k + r = \dim V$. $\square$

### Spectral theorem for symmetric matrices

**Theorem.** Every real symmetric matrix $A = A^T$ has an orthonormal eigenbasis: $A = Q\Lambda Q^T$ with $Q$ orthogonal and $\Lambda$ real diagonal.

*Proof sketch.* Existence of a real eigenvalue follows from the fact that the unit sphere is compact and $x \mapsto x^TAx$ attains a maximum at some unit vector $v$; the gradient condition yields $Av = \lambda v$. Induction on $n$ applied to the orthogonal complement of $v$ (which is $A$-invariant because $u \perp v \Rightarrow u^TAv = (Au)^Tv = \lambda u^Tv = 0$) produces the full orthonormal eigenbasis. $\square$

### Orthogonal projection is best approximation

**Theorem.** Let $W \subseteq \mathbb{R}^n$ be a subspace and $P_W$ the orthogonal projection onto $W$. For any $x \in \mathbb{R}^n$ and $w \in W$, $\|x - P_W x\| \leq \|x - w\|$, with equality iff $w = P_W x$.

*Proof.* Write $x = P_W x + (x - P_W x)$ where $x - P_W x \perp W$. For any $w \in W$, $x - w = (P_W x - w) + (x - P_W x)$ is an orthogonal decomposition, so by Pythagoras $\|x - w\|^2 = \|P_W x - w\|^2 + \|x - P_W x\|^2 \geq \|x - P_W x\|^2$, with equality iff $P_W x - w = 0$. $\square$

### Determinant as volume scaling

**Theorem.** If $A$ is an $n \times n$ real matrix, $|\det A|$ equals the factor by which $A$ scales $n$-dimensional volume; $\det A = 0$ iff $A$ is singular.

*Proof sketch.* Row operations of type "add a multiple of one row to another" and "swap two rows" change $\det$ predictably (unchanged or sign flip) and do not change the absolute volume scaling; reducing $A$ to a diagonal (or triangular) form multiplies volumes by $|\det|$ directly, since a diagonal map scales the unit cube to a box of volume $\prod |d_i| = |\det D|$. $\square$

## 12. Worked examples

### Example A — Least squares via normal equations and QR

Fit a line $y = \alpha + \beta x$ to data $(0,1), (1,2), (2,2), (3,5)$. The design matrix is
$$A = \begin{pmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{pmatrix}, \quad b = \begin{pmatrix} 1 \\ 2 \\ 2 \\ 5 \end{pmatrix}.$$
Then $A^TA = \begin{pmatrix} 4 & 6 \\ 6 & 14 \end{pmatrix}$ and $A^Tb = \begin{pmatrix} 10 \\ 23 \end{pmatrix}$. Solving $A^TAx = A^Tb$ gives $4\alpha + 6\beta = 10$, $6\alpha + 14\beta = 23$, hence $\alpha = 1/2$, $\beta = 4/3$. The fitted line is $y = 0.5 + 1.333x$. Residuals are $0.5, 0.167, -0.667, 0.0$; sum of squares $\approx 0.694$.

In practice one should **not** form $A^TA$ (it squares the condition number); the QR approach computes $Q, R$ from $A$, solves $Rx = Q^Tb$ in $O(n^2)$ after the $O(mn^2)$ factorization, and is backward stable.

### Example B — Eigen decomposition of a 2×2 matrix

Let $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. The characteristic polynomial is $(2-\lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = (\lambda - 3)(\lambda - 1)$, so $\lambda_1 = 3$, $\lambda_2 = 1$. Eigenvectors: for $\lambda = 3$, $(A - 3I)v = \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}v = 0$ gives $v_1 = (1,1)/\sqrt{2}$; for $\lambda = 1$, $v_2 = (1,-1)/\sqrt{2}$. So $A = Q\Lambda Q^T$ with $Q = \frac{1}{\sqrt 2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$. This is exactly a rotation by 45° conjugating a diagonal scaling — the geometric content of symmetric eigendecomposition.

### Example C — SVD truncation for compression

Take the rank-2 matrix $A = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{pmatrix}$ (three points in 2D). Then $A^TA = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ with eigenvalues $3, 1$ and eigenvectors $(1,1)/\sqrt2, (1,-1)/\sqrt2$. So $\sigma_1 = \sqrt3, \sigma_2 = 1$. Keeping only $\sigma_1$ gives the best rank-1 approximation $A_1 = \sigma_1 u_1 v_1^T$; the discarded singular value $\sigma_2 = 1$ equals the Frobenius-norm error $\|A - A_1\|_F = 1$. This is the Eckart–Young theorem: the truncated SVD minimizes $\|A - B\|$ over all rank-$k$ matrices $B$.

### Example D — PageRank as an eigenvector problem

Model the web as a column-stochastic matrix $P$ where $P_{ij}$ is the probability of clicking link $j \to i$ (with dangling-node handling). The stationary distribution $\pi$ satisfies $P\pi = \pi$, i.e., $\pi$ is the eigenvector of $P$ for eigenvalue $1$. In practice Google solves $(P - I)\pi = 0$, $\mathbf{1}^T\pi = 1$ via power iteration $\pi^{(k+1)} = P\pi^{(k)}$ on a sparse matrix — each iteration is one sparse matrix–vector product, feasible because $P$ has $O(\text{links})$ nonzeros. Convergence is geometric with ratio $|\lambda_2|$, motivating the teleportation/damping fix for reducible graphs.

## 13. Counterexamples and pitfalls

### $AB = BA$ fails in general

Take $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, $B = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$. Then $AB = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ but $BA = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$. Noncommutativity is why order matters in matrix code and why $(A+B)^2 \neq A^2 + 2AB + B^2$.

### $(AB)^{-1} = B^{-1}A^{-1}$, not $A^{-1}B^{-1}$

If both products were equal then $AB = BA$; the counterexample above already shows the order reversal is essential. A common bug: code that assumes $(AB)^{-1} = A^{-1}B^{-1}$ silently computes the wrong inverse.

### Eigenvalues do not add

$\det(A + B) \neq \det A + \det B$ and eigenvalues of $A+B$ are not sums of eigenvalues. E.g., $A = \operatorname{diag}(1,0)$, $B = \operatorname{diag}(0,1)$: eigenvalues of $A+B = I$ are both $1$, but the multisets $\{1,0\}$ and $\{0,1\}$ have no elementwise sum equal to $\{1,1\}$ in general.

### Full rank does not imply well-conditioned

The Hilbert matrix $H_{ij} = 1/(i+j-1)$ is invertible for every size but has condition number growing exponentially in $n$ (for $n = 13$ already $\kappa_2 \approx 10^{17}$, beyond double precision). Solving $Hx = b$ with "exact" $b$ computed from a known $x$ can still return garbage — invertibility and numerical solvability are different questions.

### SVD rank-$k$ truncation is optimal only in the stated norm

The Eckart–Young theorem guarantees optimality in spectral and Frobenius norms, but not, e.g., for entrywise max-norm approximation in general. Also, computing the *exact* rank can be numerically ambiguous: singular values near machine epsilon relative to $\sigma_1$ should be treated as zero, a judgment call that changes the answer.

### Orthogonal matrices preserve inner products — but only orthogonal ones

$Q^TQ = I$ preserves lengths and angles: $\langle Qx, Qy\rangle = x^TQ^TQy = \langle x,y\rangle$. But a general invertible matrix $M$ does not; it distorts angles by the condition number of its Gram matrix $M^TM$. This is why "whitening" in statistics requires $M = \Sigma^{-1/2}$, not just any invertible transform.

## 14. CS and ML applications — deeper look

### Backpropagation is the chain rule on Jacobians

In a feedforward network $y = f_L \circ \cdots \circ f_1(x)$, each layer is (affine + elementwise nonlinearity). The gradient $\partial \mathcal{L}/\partial W_l$ factors through products of Jacobian matrices $J_l = \partial f_l/\partial h_l$. Vanishing/exploding gradients are literally the product of singular values of these Jacobians leaving $[0,1]$ or exceeding it; residual connections and careful initialization keep the singular-value spectrum near 1. Orthogonal initialization (e.g., initializing weight matrices with (semi-)orthogonal matrices) is a direct application of the spectral theorem.

### PCA and whitening

PCA computes the eigendecomposition of the covariance $C = \frac{1}{n}X^TX$ (or equivalently the SVD of centered data $X = U\Sigma V^T$, with principal components = columns of $V$). Projecting onto the top-$k$ right singular vectors gives the best rank-$k$ reconstruction in $\ell_2$ sense. Whitening transforms data by $W = \Lambda^{-1/2}V^T$ so that the covariance becomes identity — i.e., all directions have unit variance and zero correlation. Whitening is essential before k-means, Gaussian naive Bayes assumptions, and many optimization landscapes.

### Numerical linear algebra stack

Real libraries (LAPACK/BLAS, Eigen, NumPy) implement blocked algorithms: Gaussian elimination with partial pivoting, Householder QR, divide-and-conquer SVD. Partial pivoting is required for stability — without it, even small systems can fail (the classic example: swapping two rows changes success completely). Cholesky factorization $A = LL^T$ for SPD matrices halves the work of LU and is used pervasively in Kalman filters and GP regression.

### Quantum computing

A qubit state is a unit vector in $\mathbb{C}^2$ (up to global phase); an $n$-qubit register lives in $\mathbb{C}^{2^n}$. Quantum gates are unitary matrices ($U^\dagger U = I$); measurement corresponds to orthogonal projection onto a basis. The exponential dimension $2^n$ is why state-vector simulation is limited to ~30–40 qubits classically, and why algorithms like Shor's exploit structure (period-finding = Fourier transform over $\mathbb{Z}_N$) rather than brute force.

### Graph algorithms

The adjacency/Laplacian matrices of graphs connect linear algebra to network science: spectral clustering uses the eigenvectors of the graph Laplacian $L = D - A$; the matrix-tree theorem counts spanning trees via any cofactor of $L$; PageRank and spectral graph drawing both reduce to eigenproblems. Linear-algebraic graph algorithms (e.g., solving Laplacian linear systems for effective resistance) run in nearly-linear time on sparse graphs.

## 15. Exercises

1. Prove that the set of $2\times2$ matrices of the form $\begin{pmatrix} a & b \\ -b & a \end{pmatrix}$ is a subspace of $M_2(\mathbb{R})$, find its dimension, and show it is closed under multiplication.
2. Compute the rank and a basis for the kernel of $A = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix}$ using row reduction. Verify rank-nullity.
3. Show that if $A$ is $n\times n$ with all eigenvalues satisfying $|\lambda_i| < 1$, then $A^k \to 0$ as $k \to \infty$. (Hint: Jordan form or diagonalization.)
4. For $A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}$, find eigenvalues and eigenvectors, and verify $\operatorname{tr} A = \lambda_1 + \lambda_2$, $\det A = \lambda_1\lambda_2$.
5. Prove the Eckart–Young theorem for Frobenius norm using the fact that $\|A - U_k\Sigma_k V_k^T\|_F^2 = \sum_{i>k} \sigma_i^2$.
6. Implement (on paper) two iterations of power iteration on $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ starting from $(1,0)$, and explain the convergence rate in terms of $\lambda_2/\lambda_1$.
7. Show that for orthogonal $Q$, $\|Qx\| = \|x\|$, and deduce that the condition number of an orthogonal matrix is 1.
8. Find the SVD of the diagonal matrix $\operatorname{diag}(3, -2, 0)$ and state its rank and best rank-1 approximation.
9. Explain why the normal equations $A^TAx = A^Tb$ can be numerically unstable even when $A$ is well-conditioned, and describe how QR avoids this.
10. (Programming) Write a function that computes the condition number estimate of a matrix via a few power-iteration steps on $A^TA$; test it on the Hilbert matrix $H_5$.

## 16. Further reading

- Gilbert Strang, *Introduction to Linear Algebra* (Wellesley-Cambridge Press) — the standard applied treatment; chapters on SVD and eigenvalues are essential.
- Sheldon Axler, *Linear Algebra Done Right* — determinant-free, proof-oriented; best for the abstract vector-space viewpoint.
- Roger Horn and Charles Johnson, *Matrix Analysis* — comprehensive reference for norms, eigenvalue bounds, and perturbation theory.
- Trefethen and Bau, *Numerical Linear Algebra* — the definitive text on stable algorithms: QR, SVD, and condition numbers.
- Cleve Moler, *Numerical Computing with MATLAB* — free online; excellent for intuition and experiments.
- Papers: Eckart & Young (1936) "The approximation of one matrix by another of lower rank"; Page et al. (1999) "The PageRank citation ranking"; Jolliffe (2002) *Principal Component Analysis*.
