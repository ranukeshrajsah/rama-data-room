---
id: rob-09
title: "Path Planning and Motion Planning"
domain: robotics
subdomain: planning
abstract: "Path planning finds collision-free routes; motion planning finds feasible trajectories respecting dynamics and constraints. This treatise covers configuration space, sampling-based planners (RRT, PRM), search-based planners (A*, Dijkstra), optimization-based planners (CHOMP, TrajOpt), kinodynamic planning, manipulation planning, multi-robot planning, and real-time planning for autonomous systems."
keywords: [path planning, motion planning, RRT, PRM, A*, trajectory optimization, configuration space, kinodynamic planning, manipulation planning]
agent: agent_ai_apps
verification_status: "reviewed"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: [LaValle Planning Algorithms, Siciliano & Khatib Handbook of Robotics, Karaman & Frazzoli 2011 sampling-based planning, Kuffner & LaValle 2000 RRT]
evidence_class: widely_accepted_practice
related: [rob-02, rob-07, rob-11]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/31_ROBOTICS/09_path_motion_planning.md
document_type: document
last_reviewed: 2026-11-25
---

# Path Planning and Motion Planning







## 1. Planning in Robotics

Planning enables robots to move safely from start to goal — avoiding obstacles, respecting constraints, optimizing objectives. Two levels:

- **Path planning**: find geometric path (sequence of waypoints) — ignores dynamics, assumes point robot.
- **Motion planning**: find feasible trajectory (position + velocity + acceleration over time) — respects dynamics, actuator limits, collision avoidance.

Planning is hierarchical: task planning (what to do) → path planning (where to go) → motion planning (how to move) → control (execute).

## 2. Configuration Space (C-space)

Robot's configuration space — all possible joint configurations (for manipulators) or poses (for mobile robots):

- **C-space obstacles**: configurations causing collision — robot or environment.
- **C-space free space**: collision-free configurations — robot can move here.
- **Planning**: find path in C-space from start to goal — then map back to joint/pose space.

C-space planning separates geometry from kinematics — plan in configuration space, execute in task space.

## 3. Search-Based Planning

Discretize C-space → graph → search for shortest path:

### 3.1 Grid-based methods

- **A***: heuristic-guided search — admissible heuristic ensures optimality.
- **Dijkstra**: uniform-cost search — optimal but explores all directions.
- **Greedy best-first**: prioritize heuristic — fast but suboptimal.
- **Jump Point Search**: optimized grid search — uniform-cost grids.

Grid resolution trade-off: fine grids = accurate but expensive; coarse = fast but may miss narrow passages.

### 3.2 Sampling-based methods

Sample C-space randomly → build graph/roadmap → find path:

- **RRT** (Rapidly-exploring Random Tree): grow tree from start toward random samples — fast, probabilistically complete. Kuffner & LaValle 2000.
- **RRT***: asymptotically optimal RRT — rewires tree for shorter paths.
- **PRM** (Probabilistic Roadmap): sample configurations, connect neighbors → roadmap → query path. Good for repeated queries.
- **BIT***: batch informed trees — efficient optimal planning.
- **FMT***: fast marching trees — efficient sampling-based.

Sampling-based: handle high-dimensional C-space (30+ DOF humanoids), any geometry, but produce jagged paths needing smoothing.

### 3.3 Kinodynamic planning

Plan in state space (position + velocity) respecting dynamics:

- **Kinodynamic RRT**: extend with dynamically feasible motions.
- **LQR-RRT**: local LQR trees for kinodynamic planning.
- **State lattices**: discretize state space → graph search.

Kinodynamic planning: necessary for fast mobile robots, manipulators with momentum, aggressive flight.

## 4. Optimization-Based Planning

Trajectory optimization — minimize cost subject to constraints:

- **CHOMP** (Covariant Hamiltonian Optimization for Motion Planning): gradient descent on trajectory — smoothness + obstacle avoidance.
- **TrajOpt**: sequential convex optimization — handle constraints iteratively.
- **GPMP** (Gaussian Process Motion Planning): Gaussian process trajectories — smooth, efficient.
- **STOMP** (Stochastic Trajectory Optimization): random shooting — simple, effective.
- **MPC** (Model Predictive Control): receding horizon optimization — real-time, handles disturbances.

Optimization-based: produce smooth, optimal trajectories, handle constraints explicitly, but local minima, computationally expensive.

## 5. Manipulation Planning

Plan arm motions for grasping, assembly:

- **Configuration space**: joint space (6-7 DOF typical).
- **Constraints**: joint limits, self-collision, obstacle avoidance, grasp constraints.
- **Approaches**: RRT, PRM, trajectory optimization — same as general planning but higher DOF.
- **Task and motion planning (TAMP)**: combine high-level task planning (what to grasp, in what order) with low-level motion planning.

Challenges: high DOF, clutter, tight tolerances, contact-rich manipulation.

## 6. Multi-Robot Planning

Multiple robots moving simultaneously:

- **Decoupled planning**: plan each robot independently → prioritize → replan conflicts. Simple but suboptimal.
- **Coupled planning**: plan joint configuration space — exponential in robot count.
- **Prioritized planning**: plan robots sequentially, treat higher-priority as moving obstacles.
- **Velocity obstacles / ORCA**: reciprocal collision avoidance — real-time multi-agent navigation.
- **Conflict-Based Search (CBS)**: optimal multi-agent path finding — for discrete environments.

Challenges: coordination, communication, scalability (exponential in agents).

## 7. Real-Time Planning

Dynamic environments require fast replanning:

- **Reactive planning**: local obstacle avoidance — DWA (Dynamic Window Approach), VFH (Vector Field Histogram).
- **Anytime algorithms**: return solution quickly, improve over time — anytime RRT, anytime A*.
- **Predictive planning**: anticipate moving obstacles — time-parameterized planning.
- **GPU acceleration**: parallel sampling for faster RRT — GPU-RRT.

## 8. Applications

- **Mobile robots**: navigation, exploration, warehouse robots.
- **Autonomous vehicles**: path planning, trajectory planning — highway, urban driving.
- **Manipulators**: pick-and-place, assembly, welding — trajectory planning.
- **Drones**: autonomous flight, path planning — inspection, delivery.
- **Humanoid robots**: whole-body planning — walking, manipulation.
- **Multi-robot systems**: swarm robotics, warehouse fleets.

## 9. Open Problems

- **High-dimensional planning**: 30+ DOF humanoids — curse of dimensionality.
- **Dynamic environments**: moving obstacles, uncertain predictions — robust planning.
- **Contact-rich manipulation**: planning with contact — hybrid discrete-continuous.
- **Multi-robot coordination**: scalability, communication, decentralized planning.
- **Real-time**: fast planning for high-frequency control — approximate methods.
- **Learning-based planning**: learn planning policies — end-to-end, foundation models.
- **Semantic planning**: plan at task level, not just geometric — 'tidy the room'.

## 10. RRT in Detail: Algorithm and Variants

The Rapidly-exploring Random Tree is the most influential sampling-based planner. The basic algorithm:

```
T.init(q_start)
for i = 1 to N:
    q_rand ← SampleFree()
    q_near ← Nearest(T, q_rand)          # nearest node in tree
    q_new ← Steer(q_near, q_rand, η)      # extend toward sample by step η
    if CollisionFree(q_near, q_new):
        T.add_node(q_new)
        T.add_edge(q_near, q_new)
        if q_new within ε of q_goal: return path
```

Key properties: **probabilistically complete** — given infinite time, finds a path if one exists (for a given δ-clearance); **anytime** in the sense that solution quality improves with iterations; and it handles arbitrary dimensionality because it never discretizes space — it samples it. The Voronoi-bias property drives exploration: random samples are more likely to land in large unexplored regions, so the tree expands efficiently toward open space.

Critical variants:

- **RRT-Connect** bidirectional search — grows trees from both start and goal, dramatically faster in practice (the standard for manipulation planning).
- **RRT*** adds rewiring: after adding a node, check nearby nodes for shorter paths through it — asymptotic optimality at modest extra cost.
- **Informed RRT*** restricts sampling to the ellipsoid defined by current best cost — focuses search on promising regions.
- **Batch Informed Trees (BIT*)** and **Fast Marching Trees (FMT*)** improve convergence by processing batches of samples with dynamic programming — often 10× faster than RRT* for the same solution quality.
- **Kinodynamic RRT** replaces the steer function with dynamically feasible motions (e.g., bang-bang acceleration primitives for cars, polynomial trajectories for drones).

The jagged paths RRT produces require **smoothing**: shortcutting (randomly remove intermediate waypoints if the direct segment is collision-free), spline fitting (B-spline or Bézier through waypoints), or gradient-based trajectory optimization (CHOMP/TrajOpt initialized from the RRT path).

## 11. Search-Based Planning on Grids

For 2D navigation, grid-based search remains competitive because it provides **optimality guarantees** that sampling methods lack:

- **A* with admissible heuristics** (Euclidean distance, octile distance on grids) guarantees the shortest path if the heuristic never overestimates. With consistent heuristics, A* expands each node once — efficient.
- **D* Lite** is the incremental replanning version: when the map changes (new obstacle), it reuses the previous search tree and repairs only affected regions — orders of magnitude faster than replanning from scratch. This is what powers real-time replanning in production mobile robots.
- **Anytime variants** (ARA*, anytime D*) return a solution quickly then improve — essential for dynamic environments where a suboptimal path now beats an optimal path later.
- **Lattice planners** discretize the state space (x, y, θ) for non-holonomic robots — the lattice motion primitives are precomputed dynamically feasible motions (arcs for cars), and A* searches over them. This is the standard for autonomous vehicles: kinematically feasible by construction.

The grid-resolution trade-off is fundamental: at 10 cm cells, a 100×100 m warehouse is 1M cells — A* handles this fine, but a 1 km² site at 10 cm is 100M cells, requiring hierarchical or anytime approaches. For manipulators, grid methods are infeasible beyond ~4-6 DOF — sampling-based methods take over.

## 12. Trajectory Parameterization and Time-Optimal Planning

A geometric path is not a trajectory — it lacks timing. **Time parameterization** assigns velocity and acceleration along the path respecting actuator limits:

- **TOPP (Time-Optimal Path Parameterization)** computes the fastest feasible timing along a given geometric path subject to velocity, acceleration, and torque limits. For a manipulator, the constraint is |τ_i| ≤ τ_max where τ = M(q)q̈ + C(q,q̇)q̇ + g(q) couples all joints — TOPP solves this via convex optimization or the TOPP-RA algorithm (recursive, real-time capable).
- **B-spline trajectories** parameterize smooth paths with control points; the timing is a separate optimization over the parameterization.
- **Minimum-snap trajectories** (used in drone racing and quadrotor flight) minimize the fourth derivative of position — producing trajectories that are smooth in acceleration, which matters because motors can't instantaneously change acceleration.

For mobile robots, the **velocity obstacle** framework provides real-time reactive planning: each agent computes the set of velocities that would lead to collision with other agents' predicted trajectories, then selects a velocity outside all VO cones that best matches the desired direction. ORCA (Optimal Reciprocal Collision Avoidance) makes this reciprocal — each agent assumes others also avoid — yielding guaranteed collision-free motion for holonomic agents and practical results for near-holonomic ones.

## 13. Exercises

1. **RRT implementation.** Implement RRT-Connect for a 2D point robot in a cluttered environment. Measure planning time vs. PRM for 100 random queries. When does each win?
2. **Path smoothing.** Take an RRT path through a maze and apply (a) shortcut smoothing, (b) cubic B-spline fitting. Compare path length, smoothness (max curvature), and computation time.
3. **A* analysis.** Prove that A* with an admissible heuristic returns the optimal path. Then show a case where the heuristic is inadmissible and the result is suboptimal.
4. **TOPP.** For a single-link arm with torque limit τ_max, derive the time-optimal trajectory between two rest positions. What is the structure of the optimal solution (bang-bang, bang-coast-bang)?
5. **Velocity obstacles.** Two robots approach head-on at 1 m/s each in a corridor of width 2 m. Draw the velocity obstacle and compute a collision-free velocity for each using ORCA.
6. **Kinodynamic planning.** For a car-like robot (min turning radius 2 m), plan a path through a narrow S-curve corridor. Explain why geometric RRT fails and what kinodynamic primitive set is needed.

## 14. Summary

Path planning finds collision-free routes; motion planning finds feasible trajectories respecting dynamics. Configuration space separates geometry from kinematics. Sampling-based planners (RRT, PRM) handle high-dimensional spaces; search-based (A*) provide optimality on grids; optimization-based (CHOMP, TrajOpt, MPC) produce smooth trajectories with constraints. Kinodynamic planning respects dynamics; manipulation planning handles high-DOF arms; multi-robot planning coordinates agents. Real-time planning enables dynamic environments. Applications span mobile robots, vehicles, manipulators, drones, and humanoids.

## Appendix A. Formal Properties: Completeness, Optimality, and the Curse of Dimensionality

Planning algorithms are characterized by two formal properties that every serious treatment must distinguish:

- **Completeness**: if a solution exists, the algorithm will find one given infinite time. Grid-based A* on a finite discretization is complete *for the discretized problem* — it may miss narrow passages below grid resolution, so completeness holds only relative to the discretization. RRT and PRM are **probabilistically complete**: the probability of finding a solution approaches 1 as iterations → ∞, provided the solution path has positive measure (nonzero clearance). This "positive clearance" requirement is the practical loophole — paths through gaps narrower than the robot's swept volume, or requiring exact contact, are invisible to sampling methods.
- **Optimality**: **resolution-optimal** algorithms (A*, Dijkstra) return the best path *on the graph*; **asymptotic optimality** (RRT*, PRM*, BIT*, FMT*) guarantees the returned cost converges to the true optimum as samples → ∞; **anytime bounded suboptimality** (ARA*) returns solutions within a factor ε of optimal with finite-time guarantees.

The **curse of dimensionality** explains why method choice is dimensionality-driven. Grid-based search cost grows as b^d where b is branching factor and d is dimension: a 6-DOF arm with 20 values per joint has 64 million grid cells — infeasible. Sampling-based methods avoid explicit discretization but their convergence rate also degrades with dimension — covering a d-dimensional space with n samples leaves typical nearest-neighbor distance ~n^(−1/d); at d = 30, even a million samples leave sparse coverage. This is why manipulation planning relies on *problem structure*: goal biasing (sample the goal region more often), bridge test (reject samples that create narrow passages), and workspace-guided sampling (bias toward the region between start and goal).

## Appendix B. PRM in Detail: Construction, Query, and Lazy Variants

The Probabilistic Roadmap decouples the expensive graph construction from cheap path queries — the right choice when many paths are needed in a static environment (warehouse AGVs, repeated manipulation tasks).

**Construction phase:**

```
V ← {q_start, q_goal};  E ← ∅
repeat N times:
    q_rand ← SampleFree()
    Q_near ← k nearest neighbors of q_rand in V
    for q ∈ Q_near:
        if CollisionFree(q_rand, q):  E ← E ∪ {(q_rand, q)}
    V ← V ∪ {q_rand}
```

Two design parameters dominate performance: **connection radius** (or k-nearest neighbors — fixed radius fails when sampling density varies; k-NN adapts) and **lazy vs. eager collision checking**. Eager checking validates every edge during construction — expensive upfront, cheap queries. Lazy PRM* defers edge validation until query time — builds the roadmap almost instantly, then validates only edges on the candidate shortest path, iterating until a fully validated path is found. Lazy variants typically outperform eager by 5-20× on cluttered scenes.

**Query phase:** run Dijkstra or A* on the roadmap graph — microseconds for thousands of nodes. The roadmap is reusable across queries and can be **reused across similar environments** (a warehouse layout learned once, transferred to a new warehouse with the same rack geometry — the basis of experience-based planning).

**Failure modes:** narrow passages narrower than the connection radius get missed entirely; the roadmap may be disconnected even when a path exists (fix: increase samples, decrease radius, or add medial-axis sampling biased toward narrow regions); and dynamic obstacles invalidate edges silently — production systems timestamp edges and re-validate lazily.

## Appendix C. Comparison of Planning Paradigms

| Property | Grid A*/D* | RRT/RRT* | PRM/PRM* | CHOMP/TrajOpt | MPC |
|---|---|---|---|---|---|
| Dimensionality | ≤6 DOF practical | High (30+ DOF) | High | High (smooth opt.) | Moderate (state dim.) |
| Optimality | Optimal on grid | Asymptotically optimal (RRT*) | Asymptotically optimal | Local optimum | Receding-horizon optimal |
| Path quality | Jagged (grid-aligned) | Jagged (needs smoothing) | Jagged (needs smoothing) | Smooth by construction | Smooth, dynamically feasible |
| Constraint handling | Grid resolution only | Collision checks | Collision checks | Explicit constraints | Explicit constraints + dynamics |
| Replanning | D* Lite incremental | Replan from scratch | Reuse roadmap | Warm-start from previous | Native receding horizon |
| Typical latency | ms–s | ms–s (RRT-Connect) | ms query after build | 100 ms–s | 10–100 ms |
| Best for | 2D nav, structured envs | Manipulation, exploration | Repeated queries, static envs | Smooth arm trajectories | Dynamic systems, disturbance rejection |

The engineering rule: **use the simplest method that satisfies the constraints**. A warehouse AGV navigating aisles uses grid A* or lattice planning — optimality and guarantees matter more than elegance. A 7-DOF arm in clutter uses RRT-Connect for feasibility then TrajOpt for smoothness. A quadrotor racing through gates uses minimum-snap polynomials solved in milliseconds — a specialized closed-form optimizer, not a general planner.

## Appendix D. Worked Example: PRM Roadmap for a Warehouse

Consider a 50×30 m warehouse with 4 rows of shelving creating corridors 3 m wide. Build a PRM with 2000 samples, k = 10 nearest neighbors, connection radius 1.5 m, edge length limit 2 m.

**Construction:** ~2000 samples × 10 neighbors = 20,000 edge candidates; with 60% collision rejection, ~8,000 valid edges. Construction takes ~2-5 s with parallel collision checking (GPU or multi-core voxel lookups). **Query:** a path from dock to pick station traverses ~40 roadmap edges; A* on the roadmap returns it in <1 ms. The path is jagged — shortcut smoothing reduces waypoint count by 60-80% while staying collision-free.

**Dynamic obstacles:** a forklift temporarily blocks a corridor. Edges intersecting the forklift's swept volume are invalidated; queries replan around it in <5 ms. When the forklift leaves, edges are lazily re-validated on next use — no full rebuild needed. This lazy validation is what makes PRM practical in semi-dynamic environments: the roadmap persists, only the validation state changes.

**Why not RRT?** RRT plans from scratch each query — ~50-200 ms per plan for this environment. At 10 queries/second fleet-wide, PRM's amortized cost (5 s build + 0.001 s/query) wins decisively after ~30 queries. RRT wins when the environment changes faster than the roadmap can be reused — exploration, disaster response, construction sites.

## Appendix E. Exercises (Additional)

7. **Completeness analysis.** A 7-DOF manipulator must insert a peg into a hole with 0.5 mm clearance. Explain why sampling-based planners may fail despite probabilistic completeness, and what planner modification (bridge test, medial-axis bias, or contact-space planning) addresses it.
8. **PRM parameter tuning.** For the warehouse example, compute the expected number of roadmap nodes needed for the narrowest corridor (1.5 m wide) to be covered with connection radius 1.5 m. What happens if the radius is doubled?
9. **Optimality gap.** RRT* run for 10,000 iterations produces a path 15% longer than the true optimum; run for 100,000 iterations produces 8% longer. Estimate the convergence rate and iterations needed for <2%.
10. **Kinodynamic vs. geometric.** A car-like robot (min turning radius 3 m) must parallel-park. A geometric RRT finds a path; explain why it may be infeasible dynamically and what state lattice primitives would be needed.
11. **Smoothing trade-off.** Given an RRT path with 200 waypoints in a cluttered environment, compare shortcut smoothing, B-spline fitting, and CHOMP initialization: which preserves clearance guarantees, and which produces the smoothest result?
