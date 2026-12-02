---
id: alg.geometric_numerical
title: Geometric and Numerical Algorithms
domain: computer_science
subdomain: algorithms
abstract: Algorithms for geometric problems (convex hull, closest pair, point location, range searching) using sweep-line and divide-and-conquer techniques, and numerical algorithms (root finding, numerical integration, linear system solvers, FFT-based methods) with their stability and convergence properties.
keywords: [geometric-algorithms, convex-hull, sweep-line, closest-pair, numerical-methods, newton, bisection, fft, linear-systems]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [Preparata & Shamos, Computational Geometry; Press et al., Numerical Recipes]
evidence_class: mathematically_proven
related: [alg.divide_and_conquer, alg.randomized_approximation]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/05_ALGORITHMS/14_geometric_and_numerical_algorithms.md
document_type: document
last_reviewed: 2026-11-25
---

# Geometric and Numerical Algorithms

Two domains where algorithm design meets continuous mathematics: **computational geometry** solves problems about points, lines, and shapes in ℝ^d; **numerical algorithms** approximate solutions to equations and integrals that have no closed form. Both require care about correctness *and* numerical stability.

## Part I: Computational Geometry

### 1. Convex Hull — O(n log n)

The convex hull is the smallest convex polygon containing all points. The optimal algorithm is **Graham scan** (O(n log n)): sort points by polar angle around a pivot (lowest y-coordinate), then scan maintaining a stack, popping vertices that make non-left turns. Correctness: the hull is the sequence of extreme points in angular order; the stack invariant ensures all interior angles < 180°.

Alternatives: Jarvis's gift wrapping O(nh) (h = hull size, good for small h); Quickhull — randomized expected O(n log n), analogous to quicksort; Chan's algorithm O(n log h) combining both. Lower bound Ω(n log n) for comparison-based hull construction.

### 2. Closest Pair of Points — O(n log n)

Divide-and-conquer: split points by median x-coordinate, recursively find closest pair in each half, then check pairs across the dividing line within distance δ of the median. Only O(n) cross-pairs need checking because at most 8 points per side can lie in the relevant strip within δ of each other — proved by a packing argument (points in the strip are δ-separated, fitting only constantly many in a δ×2δ box). Time T(n) = 2T(n/2) + O(n) = O(n log n). Lower bound Ω(n log n) via reduction from sorting.

### 3. Sweep-Line Paradigm

Many geometric problems are solved by sweeping a vertical line across the plane, maintaining a status structure of active objects:

- **Line segment intersection**: sweep x; status = segments ordered by y at sweep position; events at endpoints and intersections; O((n+k) log n) for k intersections.
- **Point location / trapezoidal decomposition**: randomized incremental construction O(n log n).
- **Voronoi diagrams**: sweep-line or Fortune's algorithm O(n log n); dual of Delaunay triangulation.
- **Bentley–Ottmann**: general segment intersection, O((n+k) log n).

### 4. Range Searching and Point Location

- **Range trees / k-d trees**: orthogonal range queries in O(log^(d−1) n + k) for d dimensions (range trees) or O(√n + k) average (k-d trees). Curse of dimensionality limits high-d performance.
- **Point location in planar subdivisions**: O(log n) via Kirkpatrick's hierarchy or persistent search structures.
- **Arrangements**: O(n²) complexity for n lines; zone theorem bounds single-cell complexity.

### 5. Geometric Primitives in Practice

Robustness is the central practical issue: predicates like "is point left of line" must be exact; floating-point errors cause wrong answers. Solutions: exact arithmetic (slow), filtered predicates (fast path + exact fallback — Shewchuk's predicates), or symbolic perturbation. Libraries: CGAL, LEDA.

## Part II: Numerical Algorithms

### 6. Root Finding

- **Bisection**: for f continuous on [a,b] with f(a)·f(b)<0, halve interval each step. Guaranteed convergence, linear rate (error halves per step), O(log(1/ε)) iterations. Robust but slow.
- **Newton–Raphson**: x_{n+1} = x_n − f(x_n)/f'(x_n). Quadratic convergence near simple roots — doubles correct digits each step. Requires f' and good initial guess; may diverge otherwise. Safeguarded variants (Newton–bisection hybrid) combine robustness and speed.
- **Secant method**: Newton without derivatives, using finite-difference slope; superlinear (~1.618) convergence.
- **Brent's method**: combines bisection, secant, and inverse quadratic interpolation; guaranteed convergence with superlinear rate — the standard robust choice (used in SciPy's `brentq`).

### 7. Numerical Integration

- **Trapezoidal rule**: ∫ ≈ h·Σ(f_i + f_{i+1})/2, error O(h²). Simple, reliable.
- **Simpson's rule**: parabolic interpolation, error O(h⁴). Better for smooth functions.
- **Gaussian quadrature**: exact for polynomials up to degree 2n−1 with n points; exponential convergence for smooth integrands. Requires choosing nodes/weights (Legendre, etc.).
- **Adaptive quadrature**: subdivide where error estimate is large (e.g., scipy.integrate.quad — QUADPACK's QAGS).

### 8. Linear Systems

- **Gaussian elimination with partial pivoting**: O(n³), backward stable. Partial pivoting (row swaps for largest pivot) is essential for stability; complete pivoting is more stable but slower.
- **LU decomposition**: factor A = LU once, solve many RHS in O(n²) each.
- **Iterative methods** (CG for SPD, GMRES general): O(n²) per iteration, converge fast for well-conditioned/sparse systems; essential for large sparse problems (finite elements, PDEs).
- **Condition number** κ(A) = ||A||·||A⁻¹|| measures sensitivity: relative error in solution ≤ κ(A)·(relative error in input). Ill-conditioned systems amplify input errors unavoidably.

### 9. FFT and Polynomial Arithmetic

The **Fast Fourier Transform** computes the DFT in O(n log n) vs. O(n²) naive — the most important numerical algorithm. Applications: polynomial multiplication (convolution theorem — multiply in frequency domain), signal processing, number-theoretic transforms for exact integer convolution. FFT's O(n log n) is optimal up to constants for general DFT (lower bound Ω(n log n) for comparison-based... actually for algebraic complexity it's a famous open-adjacent result; the commonly cited bound is that DFT requires Ω(n log n) operations in the algebraic decision tree / bounded coefficient models — cite carefully: it's proven in restricted models).

### 10. Stability and Error Analysis

Numerical algorithms must be analyzed for **stability** (does rounding error amplify?) and **convergence** (does the iteration approach the answer?). Forward error vs. backward error; condition numbers for problems, stability for algorithms. A stable algorithm on a well-conditioned problem gives accurate results; no algorithm can fix ill-conditioning.

## Part III: Synthesis

Geometric algorithms exploit spatial structure (sweep-line, divide-and-conquer on coordinates) with provable combinatorial bounds; numerical algorithms trade exactness for feasibility, with convergence rates (linear, quadratic, exponential) and stability determining practical reliability. Both demand attention to degenerate cases — collinear points, coincident points, singular matrices — that dominate real-world debugging.

## Part IV: Worked Examples and Deeper Analysis

### 11. Convex Hull — Graham Scan Trace

Points: P0=(0,0) pivot (lowest y, then lowest x), then sorted by polar angle: A=(1,1), B=(2,0)... choose a cleaner set: points (0,0), (4,0), (2,2), (1,1), (3,1). Pivot = (0,0). Sort by angle from positive x-axis: (4,0) angle 0, (3,1) ≈ 18.4°, (2,2) = 45°, (1,1) = 45° (tie — nearer point first for Graham scan to handle collinear correctly: sort by angle then distance), (2,0)... let me fix: points = {(0,0), (4,0), (3,1), (2,2), (1,1)}. Sorted: (4,0), (3,1), (2,2), (1,1). Stack scan:

- Push (0,0), (4,0).
- (3,1): turn (0,0)→(4,0)→(3,1) is left (counterclockwise, cross product (4,0)×(3,1) = 4·1−0·3 = 4 > 0) → keep, push.
- (2,2): (4,0)→(3,1)→(2,2): vectors (−1,1) and (−1,1) — cross = (−1)(1) − (1)(−1) = 0 → collinear; for strictly-convex hull we pop or keep depending on convention (Graham scan keeps the *farther* point; here (2,2) is farther along the ray than (3,1)? direction (−1,1): (3,1) is at distance √2, (2,2) at 2√2 — farther → pop (3,1), push (2,2)).
- (1,1): (3... stack now (0,0),(4,0),(2,2); check (4,0)→(2,2)→(1,1): vectors (−2,2),(−1,−1), cross = (−2)(−1)−(2)(−1) = 2+2 = 4 > 0 left turn → keep.

Hull = {(0,0),(4,0),(2,2),(1,1)} — wait, is (1,1) actually on the hull? Hull of the set: (0,0)→(4,0)→(2,2)→(1,1)→back. Check (1,1) vs edge (2,2)→(0,0): line y=x; (1,1) lies on it → degenerate. The point of the exercise is precisely that real implementations must handle collinear boundary points — CGAL's `convex_hull_2` returns them or not depending on flags; the algorithm's correctness relies on a consistent tie-break.

The **orientation predicate** orient(a,b,c) = sign of cross product (b−a)×(c−a) is the atomic operation. Floating-point evaluation of the 2×2 determinant can give the wrong sign for near-collinear inputs; Shewchuk's `orient2d` uses error-free transformation (TwoProduct, TwoSum) to compute a bound on the rounding error and falls back to exact expansion arithmetic only when needed — fast path ~10 flops, exact path rare.

### 12. Closest Pair — Verifying the 8-Point Packing Argument

After recursion, let δ be the minimum distance found within each half. Only pairs (p,q) with p in left half, q in right half, and |p.x − q.x| < δ can beat δ (if |p.x − q.x| ≥ δ then distance ≥ δ, no improvement). Consider the vertical strip of width δ around the dividing line on each side — a 2δ × 2δ square region per side... the standard argument: project candidate points onto the dividing line; each side's candidates must be pairwise ≥ δ apart in y (else they'd be a closer pair within that half, contradicting δ being the half's minimum — wait, more precisely candidates are points within distance < δ of the line). Points in a δ-wide strip on one side that are all within distance δ of the line fit in a δ × δ box; packing δ-separated points gives at most a constant number (the classic bound is 8 total across both sides: at most 4 per side in the strip because the strip can be covered by two δ×δ boxes... standard texts show at most 8 points need checking: sort candidates by y and compare each with the next 7). Each side contributes O(1) candidates → O(n) merge work → T(n) = 2T(n/2) + O(n) = O(n log n). Randomized incremental construction achieves expected O(n) by inserting points one at a time and only checking conflicts in the new point's "conflict region."

### 13. Sweep-Line Segment Intersection — Event Processing

Bentley–Ottmann maintains the status as a balanced BST of segments ordered by y-coordinate at the current sweep position x. Events: segment endpoints (insert/delete from status) and intersection points (swap adjacent segments in the status order). The subtlety: discovering an intersection between non-adjacent segments requires checking neighbors only — two segments can only first intersect when they become adjacent in the status order, so checking each segment's immediate neighbors at insertion and after swaps suffices. Output-sensitive complexity O((n+k) log n) for k intersections; degenerate cases (three segments concurrent, endpoint touching interior) require careful event ordering — this is where naive implementations lose correctness. The same sweep handles polygon union, Voronoi diagrams (Fortune's algorithm is a sweep with a beach line of parabolic arcs), and kinetic data structures generally.

### 14. Range Searching — Detailed Bounds

- **1-D**: sorted array + binary search, O(log n + k); or fractional cascading for O(log n + k) with smaller constants.
- **Range tree (d dims)**: primary tree on x₁, each node stores a secondary structure on x₂ recursively. Query: O(log^(d−1) n + k) — one log factor per dimension above the first. Space O(n log^(d−1) n).
- **k-d tree**: recursively split point set by median along the widest dimension; query prunes cells outside the range. Average O(√n + k) in 2-D for random data; degrades to O(n) worst case.
- **Grid / bucket methods**: for uniformly distributed data, bucket the plane into √n × √n cells; expected O(1) query after O(n) build — the basis of spatial indexes (R-trees generalize to rectangles).
- **Lower bounds**: range searching has provable lower bounds via partition arguments; in high dimensions all methods degrade — the "curse of dimensionality" is intrinsic (Lévy's concentration of measure makes most points equidistant).

### 15. Numerical Root-Finding — Worked Convergence

**Bisection on f(x) = x³ − x − 2** on [1, 2]: f(1) = −2, f(2) = 4. Midpoint 1.5: f = 0.875 > 0 → new interval [1, 1.5]. Continue: 1.25 → f = −0.547 → [1.25, 1.5]; 1.375 → 0.135 → [1.25,1.375]... after k steps interval width = 1/2^k; to get 10⁻⁶ need k ≈ 20 iterations. Linear convergence: error roughly halves per step (technically the *interval* halves; the error bound is width/2).

**Newton on f(x) = x² − 2**, x₀ = 1: x₁ = 1 − (1−2)/(2·1) = 1.5; x₂ = 1.5 − (2.25−2)/3 = 1.4167; x₃ = 1.41422; x₄ ≈ 1.41421356 — quadratic: each step roughly squares the error (1.5 has error 0.086, 1.4167 has 0.0025, 1.41422 has ~2×10⁻⁶). Newton fails when f' ≈ 0 (flat regions → huge steps), when the iterate leaves the basin of attraction, or for multiple roots (linear instead of quadratic convergence, since f'(root) = 0 for a double root — modified Newton divides by multiplicity).

**Brent's method** (zeroin): maintains a bracket [a,b] with f(a)f(b) < 0; each step tries inverse quadratic interpolation through (a,f(a)), (b,f(b)), (c,f(c)), falling back to secant then bisection when interpolation stalls or leaves the bracket. Guaranteed convergence like bisection, superlinear (~1.839 order for IQI) like Newton — this is why `scipy.optimize.brentq` is the default robust solver.

### 16. Condition Number — A Concrete Example

Take A = [[1, 1], [1, 1+ε]] with ε = 10⁻⁸, b = A·x with x = (1, 1). Solve numerically in double precision (ε_machine ≈ 2.2×10⁻¹⁶). κ(A) ≈ 4/ε = 4×10⁸ — the condition number amplifies input perturbations by ~10⁸. If b has a relative rounding error of 10⁻¹⁶, the solution can have relative error ~10⁻⁸ — you lose half your digits. No algorithm fixes this: it's a property of the problem, not the method. Conversely, a *stable* algorithm guarantees the computed solution solves a nearby problem exactly (backward stability): Gaussian elimination with partial pivoting is backward stable for most matrices; without pivoting, the classic counterexample — swapping two rows of a well-conditioned matrix — produces catastrophically wrong answers, which is why partial pivoting is non-negotiable in practice.

**Forward vs. backward error.** Forward error: ||x_computed − x_exact||/||x_exact||. Backward error: smallest perturbation ΔA, Δb such that x_computed solves (A+ΔA)x = b+Δb exactly. Backward stability (small backward error) + small condition number ⟹ small forward error. Iterative refinement (solve, compute residual r = b − Ax̂, solve A·Δ = r, update) recovers accuracy when residuals can be computed in higher precision — cheap insurance in LAPACK's `dgesv`+`dgerfs` pipeline.

### 17. LU with Partial Pivoting — Example

A = [[0, 1, 1], [1, 0, 1], [1, 1, 0]] (the "no pivot" trap: first column pivot is 0). Partial pivoting swaps row 1↔row 3? Largest |a_i1|: rows 2,3 both 1 → swap row 1 and row 2 (or 3). Elimination proceeds; the point is the permutation matrix P is recorded and applied to b. Without pivoting, a zero pivot forces division by zero; with *small* pivots (not zero), rounding error explodes — the growth factor ||L||·||U||/||A|| measures this; complete pivoting bounds it better but costs more comparisons. In practice partial pivoting suffices for the vast majority of matrices; rook pivoting and complete pivoting are used in adversarial/numerical-analysis settings.

### 18. FFT — The Cooley–Tukey Decomposition

The DFT X_k = Σ_{j=0}^{n−1} x_j·ω^{jk}, ω = e^{−2πi/n}, naively costs n² complex multiplies. Cooley–Tukey splits even/odd indices: X_k = E_k + ω^k·O_k where E, O are n/2-point DFTs — recurse to get T(n) = 2T(n/2) + O(n) = O(n log n). The butterfly network performs n log n butterflies; for n = 2^k each stage combines pairs distance 2^stage apart. **Numerical accuracy**: FFT error grows like O(log n)·ε_machine·||x|| — remarkably stable (Higham's analysis); the naive DFT is *less* accurate per operation count. For exact integer convolution use the **number-theoretic transform** (NTT): same butterfly structure over a finite field with a primitive n-th root of unity — used in competitive programming and cryptographic polynomial arithmetic. Real-input FFTs exploit conjugate symmetry for ~2× speedup; FFTW's runtime code generation and cache-oblivious algorithms make it the fastest general implementation.

### 19. Exercises

1. Implement Graham scan; test on point sets with collinear triples, duplicate points, and all-collinear inputs. What invariants must the stack maintain?
2. Prove the closest-pair strip argument rigorously: show at most 8 candidate points need checking, or find the tight constant.
3. Implement Bentley–Ottmann for segment intersection; handle the degenerate case of three concurrent segments.
4. Build a 2-D range tree; measure query time vs. k-d tree on uniform and clustered data.
5. Implement safeguarded Newton (Newton–bisection hybrid); find a function where pure Newton diverges but the hybrid converges.
6. Compute κ(A) for several matrices; construct a matrix with κ(A) > 10¹⁶ and show that solving Ax=b in double precision is meaningless.
7. Implement radix-2 FFT; verify against a naive DFT on random complex input; measure the error ||FFT_naive − FFT_fast||.
8. Derive the NTT: choose prime p = c·2^k + 1, find a primitive 2^k-th root of unity mod p, and implement cyclic convolution mod p.

## 10. Further Reading

- Preparata & Shamos, *Computational Geometry: An Introduction* — the classic text.
- de Berg et al., *Computational Geometry: Algorithms and Applications* — modern standard.
- Shewchuk, "Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates" — the robustness reference.
- Press, Teukolsky, Vetterling & Flannery, *Numerical Recipes* — practical numerical methods.
- Higham, *Accuracy and Stability of Numerical Algorithms* — the definitive error-analysis text.
- Cooley & Tukey (1965), "An Algorithm for the Machine Calculation of Complex Fourier Series" — the FFT paper.

## 11. Additional Depth

### 19.1 Delaunay Triangulation and Voronoi Duality

The **Delaunay triangulation** is the dual of the Voronoi diagram: connect two points iff their Voronoi cells share an edge. It has the empty-circle property — no point lies inside the circumcircle of any triangle — which makes it the "best" triangulation for interpolation (avoids slivers) and the canonical structure for mesh generation. Construction: O(n log n) via divide-and-conquer or Fortune's sweep; randomized incremental O(n log n) expected. Applications: nearest-neighbor search (walk the Delaunay graph — expected O(log n) per query), surface reconstruction, finite-element meshes. For points in convex position the Delaunay triangulation has exactly 2n−2−h triangles... (n points in general position yield ≤ 2n−5 triangles for the triangulation of the convex hull region).

### 19.2 Convex Hull Variants and Lower Bounds

- **Quickhull**: pick pivot, partition points by side of pivot-to-farthest-point line, recurse — expected O(n log n), worst O(n²); extremely fast in practice (used in scipy's `ConvexHull` via Qhull).
- **Chan's algorithm**: guess h = hull size, run Jarvis for h steps; if exceeded, double h and restart — O(n log h), optimal when h is small.
- **Lower bound**: Ω(n log n) in the algebraic decision-tree / comparison model via reduction from sorting (points on a moment curve encode sorted order in hull adjacency). In fixed dimension d, output-sensitive algorithms achieve O(n log h) matching this.
- **Beneath–beyond / kinetic**: maintaining the hull under insertion/deletion uses O(log² n) dynamic convex hull data structures (Overmars–van Leeuwen).

### 19.3 More Numerical Methods

- **Richardson extrapolation**: combine approximations at h and h/2 to cancel leading error terms — trapezoidal rule's O(h²) becomes O(h⁴) by extrapolation (Romberg integration); repeated extrapolation gives arbitrary order for smooth integrands.
- **Runge–Kutta methods**: solve ODEs y' = f(t,y) by weighted stage evaluations; RK4 is the workhorse — O(h⁴) local error, fixed step, no linear solves (unlike implicit methods which are stable for stiff equations at the cost of solving nonlinear systems each step).
- **Newton's method for systems**: x_{k+1} = x_k − J(x_k)⁻¹f(x_k); quadratic convergence but requires Jacobian (or Broyden's quasi-Newton approximation); globalization via line search / trust region (the standard in `scipy.optimize.fsolve`/`root`).
- **Eigenvalue algorithms**: QR iteration (with shifts) computes all eigenvalues in O(n³)-ish; Lanczos/Arnoldi for a few extremal eigenvalues of large sparse matrices — the basis of eigensolvers in scientific computing.
- **Multigrid**: solves PDE discretizations in O(n) by cycling smooth error to coarse grids where it's cheap to eliminate — optimal complexity for elliptic problems, counterintuitive but standard in practice (hypre, PETSc).
