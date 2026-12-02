---
title: "PHYSICS DOMAIN 50 — EMERGENT PHYSICS AND COMPLEX SYSTEMS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D50-emergent-physics/installments/PHYS-D50-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D50
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 50
domain_title: Emergent Physics and Complex Systems
version: "1.0 (installment series, Inst-05)"
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~9,000 (this installment; true count recorded in continuity record)"
completion_status: "IN PROGRESS — Installment 5 of 11 (per TOC_AND_ALLOCATION)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Graduate-level classical mechanics, statistical mechanics,"
---
# PHYSICS DOMAIN 50 — EMERGENT PHYSICS AND COMPLEX SYSTEMS

```
DOCUMENT ID:            PHYS-D50
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          50
DOMAIN TITLE:           Emergent Physics and Complex Systems
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0 (installment series, Inst-05)
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~9,000 (this installment; true count recorded in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 11 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Graduate-level classical mechanics, statistical mechanics,
                        ordinary differential equations, elementary probability,
                        and linear algebra; graph theory and percolation are
                        developed inside the treatise as needed
PRIMARY SUBJECTS:       emergence, self-organization, SOC, cellular automata,
                        network science, percolation, ABM, sociophysics,
                        econophysics, collective motion, pattern formation
RELATED DOMAINS:        PHYS-D03, PHYS-D05, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D26,
                        PHYS-D38, PHYS-D39, PHYS-D42, PHYS-D49 (plus D24/D25/D31/D37 boundary)
MATHEMATICAL REQUIREMENTS: Graph theory, probability and stochastic processes,
                        master equations, critical phenomena scaling, information theory
EXPERIMENTAL REQUIREMENTS: None assumed; experimental foundations in Part 8
PRIMARY SOURCES:        Wolfram RMP 1983; Cook Complex Systems 2004; Newman
                        SIAM Review 2003; Stauffer–Aharony 1994; Granovetter 1978;
                        Centola–Macy 2007; Vespignani review lineage
SECONDARY SOURCES      Mitchell 2009; Bar-Yam 1997; Newman Networks 2018;
                        Stauffer–Aharony 1994; Mantegna–Stanley 2000; Nowak 2006
KNOWN LIMITATIONS:      Installments 6–11 pending; Parts 6b–15 incomplete
NEXT INSTALLMENT:       PHYS-D50-Inst-06.md (Part 6 Part B: network, ABM,
                        collective-motion, pattern-formation, game-dynamic
                        frameworks — Ch. 6.4–6.8)
```

**Installment:** 05 · **Parts covered:** Part 5 (Ch. 5.1–5.8: the equations catalog — SOC equations and scaling laws, percolation equations, network equations, CA/agent-update equations, collective-motion equations, pattern-formation equations, sociophysical and game-dynamic equations, econophysics equations); Part 6 Part A (Ch. 6.1 emergence frameworks, 6.2 SOC frameworks, 6.3 percolation frameworks) · **Evidence classification:** claims carry Level A–E tags and `[D50-Bnn]` bibliography keys per standards addendum S2.

**Bibliography note:** The Hoshen–Kopelman and Newman–Ziff algorithms (Installment 04 §4.8.3) and transfer entropy (§4.7.1) remain without dedicated `[D50-Bnn]` keys — still flagged as Part-15 bibliography additions. No uncited descriptive references are introduced in this installment.

**Errata carried forward:** Installment 01 §2.7.1 misremembered the title of the 1988 SFI proceedings volume as "The Santa Fe Institute Papers in the Emerging Sciences of Complexity"; the real 1988 volume is *Emerging Syntheses in the Sciences of Complex Systems* (Santa Fe Institute Studies in the Sciences of Complexity, Addison-Wesley), keyed as `[D50-B123]`. The Inst-01 wording is left unedited pending the audit pass (standards S4 — no silent edits); any future citation of that volume must use the B123 title.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

*(The equations catalog. Each subsection collects the defining relations of one subdiscipline cluster in the style of a reference chapter: statement of the governing equation(s), the scaling or stability condition that matters, evidence level, and sources. Worked examples with real numbers and unit checks appear at §5.1.5, §5.3.7, and §5.7.8. Detailed derivations were given in Part 4 where applicable; this part is the consolidated equation layer, cross-referenced rather than repeated.)*

## 5.1 SOC equations and scaling laws

### 5.1.1 Sandpile model: height variable, threshold, toppling rule

The Bak–Tang–Wiesenfeld (BTW) sandpile is defined on a d-dimensional lattice of sites carrying integer grain heights z_i(t) ∈ ℤ⁺ (Level A; src: [D50-B02], [D50-B03], [D50-B30], [D50-B31]). The microscopic law is a threshold rule: whenever z_i ≥ z_c the site *topples*, transferring grains to its neighbors and resetting its own height; in the canonical 2D square-lattice version z_c = 4 and each toppling moves one grain to each of the four nearest neighbors (Level A; src: [D50-B02], [D50-B03]). Slow driving adds one grain at a randomly chosen site per step, separating the driving timescale from the avalanche timescale — the timescale separation that is the defining dynamical assumption of SOC (Level A; src: [D50-B02], [D50-B30]). Two variants matter in the literature: *fixed-energy* sandpiles conserve grain number during avalanches (boundary dissipation only), while *fixed-gradient* versions allow bulk dissipation; conservative vs. nonconservative dynamics is the single most consequential modeling choice, since nonconservative sandpiles can fail to reach criticality at all (Level B; src: [D50-B31], [D50-B32]). The macroscopic claim — that the driven steady state self-tunes to a critical point without any tuned parameter — is the SOC hypothesis proper, whose status is treated in §6.2 and whose failure modes were catalogued in §2.8 (Level B; src: [D50-B30], [D50-B31], [D50-B136]).

### 5.1.2 Avalanche distributions and finite-size scaling

The observable is the avalanche size s (number of toppling events), duration t, and radius R; the SOC hypothesis predicts power laws

P(s) ~ s^(−τ),   P(t) ~ t^(−α),   P(R) ~ R^(−d_f-scale),

truncated by an exponential or stretched-exponential cutoff at system-size-dependent scales (Level B for the ansatz; exponents are model-dependent and, for the original BTW model, still debated — see §6.2.5; src: [D50-B30], [D50-B31], [D50-B32]). The finite-size scaling ansatz organizes the cutoff:

P(s; L) = s^(−τ) f(s / L^D),

where D is the avalanche dimension relating s to L; data collapse of P(s)L^(τD) vs. s/L^D across system sizes is the diagnostic of true scaling (Level B; src: [D50-B31], [D50-B32]). A cleaner, less assumption-laden diagnostic is the **moment-ratio method** of crackling-noise analysis (§5.1.5): ratios ⟨s^m⟩⟨s^{m−2}⟩/⟨s^{m−1}⟩² are predicted to be universal functions of τ and the cutoff exponent, allowing exponent estimation without assuming a pure power law over finite data (Level B; src: [D50-B31], [D50-B32]).

### 5.1.3 OFC earthquake model: force variable, threshold, redistribution

The Olami–Feder–Christensen (OFC) model replaces grains with forces F_ij on lattice sites; when F_ij ≥ F_th the site "fails," its force drops to a residual (commonly zero), and a fraction α of the released force is redistributed to each of the z neighbors (Level A; src: [D50-B05], [D50-B30]). Force conservation requires zα ≤ 1; the canonical conservative choice is α = 1/z (Level A; src: [D50-B05], [D50-B30]). Nonconservative variants (zα < 1) were introduced to model real fault dissipation but lose exact SOC; the model's event statistics — power-law size distributions qualitatively resembling the Gutenberg–Richter law log N(≥m) = a − b log m — are the basis of the earthquake–SOC analogy (Level C for quantitative agreement; the Gutenberg–Richter catalog itself is treated at D37 boundary; src: [D50-B05], [D50-B30], [D50-B80]). The honest status: OFC produces crackling-noise statistics, but reproducing realistic seismicity requires spatial heterogeneity, velocity-weakening friction, and long-range elasticity that the lattice model lacks (Level C; src: [D50-B30], [D50-B80]).

### 5.1.4 Forest-fire model: growth, lightning, percolation mapping

The Bak–Chen–Tang forest-fire model (1987) has three processes on a lattice: trees appear at empty sites at rate p, lightning strikes a random site at rate f ≪ p, and a struck tree burns its entire connected flammable cluster instantaneously (Level A; src: [D50-B04], [D50-B30]). In the limit p → 0 with f/p → 0 the model maps onto **static percolation**: the tree density tunes through the percolation threshold p_c, and the fire-size distribution inherits the percolation cluster-size distribution — making this the cleanest analytically tractable SOC–percolation bridge (Level A for the mapping in the limit; Level B for finite-rate corrections; src: [D50-B04], [D50-B30], [D50-B39]). The Clar–Drossel–Schwabl critique [D50-B136] showed that for the model's natural parameter choices the separation of timescales fails and true scaling is not achieved — the canonical cautionary case for SOC claims (§2.8, §6.2.5; Level B).

### 5.1.5 Crackling-noise scaling and worked example

Crackling noise — the jerky, avalanche-like response of driven disordered systems — obeys scaling relations connecting size s, duration T, and the avalanche shape function. The central prediction is a power-law size–duration relation

⟨s⟩(T) ~ T^(1/(σνz)),

with σ, ν the percolation/critical exponents and z the dynamic exponent, plus a universal scaling form for the average avalanche temporal profile V(t,T) = T^(−1/(σνz)) f(t/T) (Level B; the exponents σνz are model-specific and moment-ratio analysis is the recommended estimator; src: [D50-B31], [D50-B32], [D50-B80]). Barkhausen noise in ferromagnets (→ D27 boundary) and acoustic emission in materials are the canonical experimental crackling systems; the treatise-level claim is that the *framework* is established while individual exponent values are model- and material-dependent (Level B).

**Worked example 5.1 (avalanche scaling — real numbers and unit checks).** Consider a sandpile simulation reporting, at two system sizes, cutoff scales s_max(L): the standard finite-size hypothesis gives s_max ~ L^D. Suppose measurements give s_max(L₁=64) = 2.0×10³ and s_max(L₂=128) = 1.15×10⁴ (avalanche size in toppling-event units, dimensionless). Then D = ln(s_max,2/s_max,1)/ln(L₂/L₁) = ln(5.75)/ln 2 ≈ 1.749/0.693 ≈ 2.52 — i.e., the avalanche "volume" grows faster than the area L², reflecting that large avalanches are compact-ish clusters with fractal dimension d_f > 2 is impossible on a 2D lattice of *sites*, but s counts topplings and each site can topple multiple times per avalanche, so s_max ~ L^{d_f}·(mean topplings per site) need not obey d_f ≤ 2; this is exactly why the exponent D extracted this way must be interpreted carefully — a worked caution, not just arithmetic (Level B for method). Unit check: s and L are both dimensionless counts, so D is dimensionless; no physical units enter, which is itself the point — SOC exponents are pure numbers of the model class. For the OFC model the analogous check is force units: F_th in newtons, α dimensionless, redistributed force α(F_ij − F_th) in newtons ✓.

**Figure 5.1 (avalanche size–duration scaling schematic).** Log–log plot of mean avalanche size ⟨s⟩ versus duration T for a driven sandpile/OFC model: a straight line of slope 1/(σνz) at small T, bending over at the finite-size cutoff T_max ~ L^z. Inset: scaling collapse of avalanche profiles V(t,T)/T^(−1/(σνz)) versus t/T for three durations, demonstrating the predicted data collapse. The epistemic point: the collapse — not the raw power law — is the evidence for crackling-noise universality, since power-law-looking histograms arise from many non-critical mechanisms (cf. the fitting cautions of §4.2.5 and [D50-B47]).

## 5.2 Percolation equations

### 5.2.1 Order parameter, susceptibility, correlation length

For bond or site percolation on a lattice with occupation probability p, the order parameter is the fraction of sites in the infinite (spanning) cluster,

P∞(p) ~ (p − p_c)^β,   p → p_c⁺,

while the mean finite-cluster size (susceptibility) and the connectedness length diverge as

χ(p) ~ |p − p_c|^(−γ),   ξ(p) ~ |p − p_c|^(−ν),

with distinct amplitudes above and below p_c (Level A; src: [D50-B39], [D50-B40]). The cluster-number density at criticality obeys n_s ~ s^(−τ) with exponential cutoff s_ξ ~ ξ^(d_f), where d_f is the fractal dimension of the incipient spanning cluster (Level A; src: [D50-B39]).

### 5.2.2 Hyperscaling relations

The exponents are not independent. The standard scaling relations (Rushbrooke, Widom, Griffiths, and the cluster-number relations) are

2 − α = dν,    γ + 2β = β(δ + 1),    (τ − 1)/σ = γ + 2β,    σν d_f = 1,    τ = 1 + d/d_f,

with α the specific-heat exponent, δ the critical-isotherm exponent, σ the cutoff exponent, and d the spatial dimension (Level A for the relations as scaling hypotheses; Level B for their rigorous status — they hold exactly in 2D percolation and are believed but less certain in 3D; src: [D50-B39], [D50-B40]). The practical corollary: measuring any two independent exponents predicts the rest — which is why exponent consistency checks are the standard internal validation of percolation claims (§4.8.3).

### 5.2.3 Exact 2D results

Two-dimensional percolation is the only dimension with exact results. Known exact thresholds: bond percolation on the square lattice p_c = 1/2 (Kesten 1980), site percolation on the triangular lattice p_c = 1/2, bond percolation on the triangular lattice p_c = 2 sin(π/18) ≈ 0.347296, and bond percolation on the honeycomb lattice p_c = 1 − 2 sin(π/18) ≈ 0.652704 (Level A; src: [D50-B39], [D50-B40]). The critical exponents are known exactly via conformal field theory / Cardy's formulas: β = 5/36, γ = 43/18, ν = 4/3, δ = 91/5, σ = 36/91, τ = 187/91, d_f = 91/48, giving dν = 8/3 and hyperscaling exactly satisfied (Level A; src: [D50-B39]). The square-lattice *site* threshold p_c ≈ 0.592746 is numerical only — no exact value is known — and remains a benchmark for simulation methods (Level A as numerical consensus; src: [D50-B39]).

### 5.2.4 Cluster-size distribution and cutoff

At p_c the cluster-size distribution follows n_s(p_c) ~ s^(−τ) over all s up to the system cutoff; away from criticality the cutoff is s_ξ ~ |p − p_c|^(−1/σ). The scaling function is conventionally written n_s(p) = s^(−τ) f((p−p_c) s^σ) (Level A; src: [D50-B39]). This distribution is directly measurable by Hoshen–Kopelman cluster labeling (§4.8.3) — the algorithm produces the raw n_s histogram that the scaling ansatz organizes.

### 5.2.5 Network giant-component threshold

On the configuration model (degree distribution P(k), arbitrary correlations absent), a giant component exists iff the Molloy–Reed condition ⟨k²⟩ − 2⟨k⟩ > 0 holds, i.e., the percolation threshold for random edge occupation is

p_c = ⟨k⟩ / (⟨k²⟩ − ⟨k⟩),

for the fraction of edges retained (Level A; src: [D50-B33], [D50-B126], [D50-B38]). For Erdős–Rényi G(N, p_edge) this reduces to ⟨k⟩ = 1, recovering p_edge,c = 1/(N−1) (Worked check 4.3, §4.8.2). For heavy-tailed P(k) ~ k^(−γ_sf) the second moment diverges for γ_sf ≤ 3, and the threshold vanishes in the thermodynamic limit — the network-percolation analog of the epidemic result of §5.3.6 (Level A; src: [D50-B33], [D50-B132]).

**Worked example 5.2 (percolation exponents — unit checks and hyperscaling verification).** Take the exact 2D values and verify two scaling relations numerically. (a) σν d_f = (36/91)(4/3)(91/48) = (36·4·91)/(91·3·48) = 144/144 = 1 ✓ exactly. (b) τ = 1 + d/d_f = 1 + 2/(91/48) = 1 + 96/91 = 187/91 ≈ 2.0549 ✓ consistent with the quoted τ. (c) Correlation length: at reduced distance |p − p_c| = 0.01 with ν = 4/3, ξ ≈ 0.01^(−4/3) = 10^(8/3) ≈ 464 lattice spacings — i.e., correlations extend ~464 bond lengths when p is within 1% of p_c, which is why simulations need L ≫ ξ ≈ 10³ to avoid finite-size rounding of the transition (unit check: ξ has units of lattice spacing; |p−p_c| is dimensionless; the amplitude is set to 1 in scaling units — real amplitudes are non-universal and must be measured, not assumed). (d) Susceptibility scaling: χ ~ |p−p_c|^(−γ) with γ = 43/18 ≈ 2.389 predicts χ(0.01)/χ(0.1) = (10)^(2.389) ≈ 245 — the mean cluster size grows ~245-fold for a tenfold approach to p_c (Level A for the arithmetic; amplitudes omitted as non-universal).

## 5.3 Network equations

### 5.3.1 Degree-distribution forms

The working taxonomy of degree distributions (Level A for definitions; src: [D50-B33], [D50-B34], [D50-B87]):

- **Poisson** (Erdős–Rényi): P(k) = e^(−⟨k⟩) ⟨k⟩^k / k! — exponentially decaying, narrow around ⟨k⟩;
- **Power law** (scale-free): P(k) ~ k^(−γ_sf) — heavy tail, γ_sf typically 2–3 in claimed empirical fits;
- **Stretched exponential**: P(k) ~ exp[−(k/k₀)^β], 0 < β < 1 — intermediate between exponential and power law, common in spatially embedded networks;
- **Log-normal / truncated power law**: finite-size and cost corrections truncate pure power laws — the honest empirical form for most "scale-free" claims (Level B; src: [D50-B33], [D50-B47]).

The moments ⟨k⟩, ⟨k²⟩, ⟨kⁿ⟩ enter every threshold formula of §5.3.6 and §5.2.5 — the degree distribution is the network's "equation of state."

### 5.3.2 Preferential attachment rate and continuum solution

The Barabási–Albert growth rule attaches each new node by m edges with probability proportional to existing degree,

Π(k_i) = k_i / Σ_j k_j = k_i / (2mt),

giving the continuum equation dk_i/dt = mΠ(k_i) = k_i/(2t), whose solution k_i(t) = m(t/t_i)^(1/2) combined with the uniform birth-time distribution yields P(k) = 2m² k^(−3) — γ_sf = 3 exactly (Level A for the model and continuum solution; finite-size and initial-attractiveness corrections shift γ downward in simulations, Level B; src: [D50-B07], [D50-B33], [D50-B34]). Generalizing Π(k) ~ k^(γ_pref) gives γ_sf = 1 + 1/γ_pref for γ_pref > 0 in the continuum approximation (Level B; sublinear γ_pref < 1 destroys the scale-free regime — a known criticism of strict preferential attachment as the unique mechanism; src: [D50-B33], [D50-B34], [D50-B87]).

### 5.3.3 Small-world metrics

The Watts–Strogatz construction interpolates between a regular ring lattice (rewiring probability p = 0: clustering C(0) = 3(K−1)/(K+1), path length L(0) ~ N/2K) and a random graph (p = 1: C_rand ~ K/N, L_rand ~ log N/K) by rewiring each edge with probability p (Level A; src: [D50-B06], [D50-B33]). The characteristic signature is the *decoupling* of the two normalized metrics σ_C = C(p)/C(0) and σ_L = L(p)/L(0): for small p, σ_L collapses toward 1 while σ_C remains ≫ the random baseline — the "small-world regime." Quantitatively, for K ≫ 1, C(p)/C(0) ≈ (1−p)³ and L(p)/L(0) drops as ~(log N)/(N p) once shortcuts appear (Level B for the asymptotic forms; src: [D50-B33], [D50-B37]).

### 5.3.4 Modularity and the resolution limit

Community structure is quantified by Newman–Girvan modularity

Q = (1/2M) Σ_{ij} [A_ij − k_i k_j/(2M)] δ(c_i, c_j),

where M is the number of edges and the sum runs over node pairs in the same community (Level A; src: [D50-B33], [D50-B88]). Q ∈ [−1/2, 1] with Q ≈ 0 for degree-sequence-equivalent random partitions. The **resolution limit**: modularity cannot detect communities smaller than ~√(2M) nodes — a structural bias, not a numerical artifact (Fortunato–Barthelemy; the boundary is treated in §6.4.6, Level B; src: [D50-B88]). The Louvain method greedily maximizes Q by local node moves followed by network aggregation — fast in practice, with the resolution limit inherited (Level A for the algorithm; src: [D50-B33], [D50-B88]).

### 5.3.5 Centrality equations

The eigenvector centrality x is the Perron eigenvector of the adjacency matrix,

x_i = (1/λ₁) Σ_j A_ij x_j,

normalized so Σx_i = 1 (Level A; src: [D50-B33]). PageRank modifies this with teleportation and degree normalization:

p_i = (1 − d)/N + d Σ_{j→i} p_j / k_j^out,

with damping d ≈ 0.85 — the stationary distribution of a random walk with restart, computable by power iteration (Level A; src: [D50-B127], [D50-B33]). Betweenness centrality C_B(i) = Σ_{s≠t} σ_st(i)/σ_st sums over shortest paths; it is the standard bridge-detector but is O(VE) by Brandes' algorithm and fragile to sampling noise (Level B for practice; src: [D50-B33]).

### 5.3.6 Epidemic thresholds on heterogeneous networks

For SIS dynamics with infection rate β per edge and recovery rate μ, the heterogeneous mean-field (HMF) approximation gives the epidemic threshold

λ_c ≡ β_c/μ = ⟨k⟩ / ⟨k²⟩,

and for SIR the basic reproduction number R₀ = (β/μ)·⟨k²⟩/⟨k⟩ = (β/μ)/λ_c (Level A for the HMF result; exact for configuration-model networks via message passing/cavity methods; src: [D50-B132], [D50-B38], [D50-B43]). The striking corollary: for P(k) ~ k^(−γ_sf) with γ_sf ≤ 3, ⟨k²⟩ diverges and λ_c → 0 in the thermodynamic limit — scale-free networks have *no* epidemic threshold in the idealized limit, though finite-size and degree-cutoff effects restore an effective threshold (Level A for the math; Level B for real-network interpretation; src: [D50-B132], [D50-B38]).

**Worked example 5.3 (HMF threshold arithmetic).** Consider a network with ⟨k⟩ = 6.0 and ⟨k²⟩ = 60 (dimensionless degree moments). Then λ_c = 6/60 = 0.10, i.e., β_c = 0.10 μ: with recovery time 1/μ = 7 days (μ ≈ 0.143 day⁻¹), β_c ≈ 0.0143 per-contact-per-day (unit check: β has units of inverse time; λ_c is dimensionless). The corresponding R₀ = β/β_c·... precisely R₀ = (β/μ)(⟨k²⟩/⟨k⟩): if actual β = 0.02 day⁻¹, R₀ = (0.02/0.143)·(60/6) = 0.140·10 = 1.40 > 1 → epidemic possible. For a scale-free network with γ_sf = 2.5 and cutoff k_max = 10³, ⟨k²⟩ ~ k_max^(3−γ)·const diverges as k_max → ∞, so λ_c shrinks ~k_max^(γ−3); doubling k_max from 10³ to 2×10³ (factor 2^(−0.5) ≈ 0.71) reduces the effective threshold by ~29% — the finite-size effect that makes real scale-free thresholds small but nonzero (Level B; the cutoff-scaling statement is approximate — exponent depends on the precise degree model; flag as Level C for the 29% figure).

## 5.4 CA and agent-update equations

### 5.4.1 Local rule formalism and Wolfram encoding

An elementary 1D CA with binary alphabet and radius r = 1 is the map

x_i(t+1) = f(x_{i−1}(t), x_i(t), x_{i+1}(t)),   f: {0,1}³ → {0,1},

equivalently f: Q^(2r+1)^d → Q for alphabet size |Q|, neighborhood radius r, dimension d (Level A; src: [D50-B21], [D50-B77]). The 8-bit output table is packed into the Wolfram rule integer R = Σ_{n=0}^{7} f(n) 2^n over the 8 neighborhood indices n = 4x_{i−1} + 2x_i + x_{i+1} (Level A; src: [D50-B21]).

### 5.4.2 Game of Life: B3/S23, gliders, Gosper gun

Conway's Life on ℤ² with Moore neighborhood (8 neighbors) and binary states is defined by birth/survival rules B3/S23: a dead cell is born iff exactly 3 neighbors are alive; a live cell survives iff it has 2 or 3 live neighbors (Level A; src: [D50-B104]). The glider is a period-4 oscillator translating by (1,1) per 4 generations; the Gosper glider gun emits a glider every 30 generations; both are exact solutions verified by exhaustive enumeration of the finite patterns (Level A; src: [D50-B104]). Turing-universality via glider logic is established at Level B — a complete published emulation proof exists (Rendell 2000) but the construction is intricate and the status is recorded as strong-but-not-universally-reprinted (flagged in §4.6.3; src: [D50-B104], [D50-B77]).

### 5.4.3 Rule 110 universality statement

Cook's theorem (2004): elementary CA Rule 110 — table 01101110₂, defined by f(111)=0, f(110)=1, f(101)=1, f(100)=0, f(011)=1, f(010)=1, f(001)=1, f(000)=0 — is Turing-universal: there exist initial conditions whose orbit simulates any Turing machine (Level A for the theorem's existence and proof structure; src: [D50-B20]). The proof constructs gliders, periodic "ether" background, and collision-based logic gates within the CA's own dynamics (details §4.6.3). This remains the *only* proved universality result for an elementary (radius-1, binary) CA (Level A; src: [D50-B20], [D50-B21]).

### 5.4.4 ABM update map: synchronous vs. asynchronous

A synchronous ABM is the deterministic map on configuration space

x(t+1) = Φ(x(t)) = (φ₁(x(t)), …, φ_N(x(t))),

where φ_i is agent i's update rule applied to the time-t state; asynchronous updating replaces this by a Markov chain — either random-sequential (agent order randomized each sweep) or continuous-time (each agent has an exponential clock, giving a CTMC with rates q_{x→x′} = Σ_i r_i·1[φ_i flips state]) (Level A; src: [D50-B134], [D50-B53], [D50-B67]). The distinction is not cosmetic: synchronous maps can produce period-2 oscillations absent from any asynchronous realization, and the two paradigms answer different modeling questions (§4.8.1).

### 5.4.5 ODD protocol as formal specification

The ODD protocol [D50-B134] is the de facto standard for specifying an ABM: Overview (purpose, entities, scales), Design concepts (emergence, adaptation, objectives, learning, prediction, sensing, interaction, stochasticity, collectives, observation), Details (initialization, input, submodels). Its role in the equation layer is that the "submodels" section *is* the model's equation set — ODD compliance is therefore the ABM analog of providing governing equations plus parameters plus initial/boundary conditions in a physics paper (Level A for the protocol; Level B for community enforcement; src: [D50-B134]).

## 5.5 Collective-motion equations

### 5.5.1 Vicsek alignment model

N self-propelled particles at positions **r**_i with heading θ_i on a domain of size L (density ρ = N/L²) update by

θ_i(t+1) = arg[ Σ_{j∈N_i} e^{iθ_j(t)} ] + η ξ_i(t),   |**v**_i| = v₀,

where N_i is the metric neighborhood of radius R₀ (or Voronoi/nearest-K variant), ξ_i is a random variable uniform on [−π, π] or [−1/2, 1/2] depending on convention, and η ∈ [0,1] is the noise amplitude (Level A for the model definition; conventions for ξ vary across papers — flag; src: [D50-B16], [D50-B51]). The polar order parameter

φ = | (1/N) Σ_i e^{iθ_i} | ∈ [0, 1]

measures global alignment: φ ≈ 0 disordered, φ → 1 fully polarized (Level A; src: [D50-B16]). The model exhibits a disorder–order transition as η decreases below a critical η_c(ρ): φ rises continuously from ~0; the transition's order (continuous vs. first-order) was debated — Chate et al. found first-order signatures in certain regimes — and Toner–Tu theory predicts a continuous transition in the hydrodynamic limit for the polar class (Level B for the phase diagram; src: [D50-B16], [D50-B51]).

### 5.5.2 Toner–Tu hydrodynamic equations

Coarse-graining the Vicsek model yields Toner–Tu equations for density ρ(**r**,t) and velocity **v**(**r**,t) (taking v₀ = 1 units):

∂_t ρ + ∇·(ρ**v**) = 0,

ρ[∂_t **v** + λ₁(**v**·∇)**v**] = (a₂ρ − a₄|**v**|²...)**v** − ∇P(ρ) + λ₂∇²**v** + λ₃∇(**v**·∇...)**v** + noise,

schematically: the λ₁ coefficient of the convective derivative, the λ₂ diffusive/alignment term, and the λ₃ curvature term together determine stability; the key prediction is that the ordered phase is *true long-range order* in 2D — impossible for equilibrium systems with continuous symmetry by Mermin–Wagner, possible here because self-propulsion breaks detailed balance (Level A for the equation structure and the long-range-order prediction; the full coefficient expressions are lengthy and reproduced in the review [D50-B51]; src: [D50-B51], [D50-B49]). Density fluctuations couple to orientational order, producing the propagating sound-like modes observed in simulations (Level B; src: [D50-B51]).

### 5.5.3 MIPS onset condition (boundary → D38)

Motility-induced phase separation arises when particles with purely repulsive interactions phase-separate because slowing-down increases local density, which further slows particles — a feedback requiring no attractions. The onset is captured by an effective free-energy or Cahn–Hilliard-type description with density-dependent swim speed v(ρ); the detailed biophysical derivation (run-and-tumble statistics, Peclet number) belongs to D38, and the collective-physics statement here is only that MIPS is a bona fide phase transition of active matter with a well-defined binodal (Level B; src: [D50-B49], [D50-B50], [D50-B51]).

### 5.5.4 Reynolds boids: heuristic specification

Craig Reynolds' 1987 boids model specifies three steering rules — separation (avoid crowding), alignment (match neighbors' headings), cohesion (move toward local center of mass) — as heuristic steering-force combinations, not as equations (Level A for the rules as published; Level C for any claim of theoretical status — it is a generative algorithm, not a derived model; src: [D50-B17]). The distinction matters: boids produce flock-like visuals without claiming to derive flocking physics; the Vicsek/Toner–Tu line is the physics claim proper (Level B; methodological judgment; src: [D50-B17], [D50-B16]).

## 5.6 Pattern-formation equations

*(Catalog form — full derivations are in §4.5; this subsection fixes the equation set and the conditions that select patterns.)*

### 5.6.1 General reaction–diffusion system and Turing conditions

∂u/∂t = D_u ∇²u + f(u,v),   ∂v/∂t = D_v ∇²v + g(u,v).

Turing instability about homogeneous steady state requires: tr **J** < 0, det **J** > 0 (stability without diffusion), D_v f_u + D_u g_v > 0, and (D_v f_u + D_u g_v)² > 4 D_u D_v det **J** — the last pair forcing D_v ≠ D_u and, in the standard activator–inhibitor reading, D_v > D_u (Level A; derivation §4.5.1; src: [D50-B10], [D50-B55], [D50-B56]).

### 5.6.2 Gierer–Meinhardt kinetics

Activator u autocatalytic with saturation, inhibitor v linear decay:

ρ_u = ρ₀ u²/v − μ_u u,   ρ_v = ρ₁ u² − μ_v v,

where ρ_u, ρ_v are production rates and μ's decay rates; the u²/v term gives activator self-enhancement suppressed by inhibitor, producing stable localized peaks (spots) rather than extended patterns (Level A for the model; Level B for biological fits; src: [D50-B11], [D50-B57]).

### 5.6.3 Schnakenberg and Gray–Scott kinetics

Schnakenberg trimolecular scheme reduces to ∂u/∂t = a − u + u²v + D_u∇²u, ∂v/∂t = b − u²v + D_v∇²v (dimensionless form; Level A; src: [D50-B112], [D50-B56]). Gray–Scott: ∂u/∂t = D_u∇²u − uv² + F(1−u), ∂v/∂t = D_v∇²v + uv² − (F+k)v, with F, k the feed and kill parameters spanning the pattern zoo (Level A; src: [D50-B113]).

### 5.6.4 Dispersion relation and wavelength selection

Linearizing about steady state gives growth rate σ(k) as the largest eigenvalue of the 2×2 matrix M(k²) = **J** − k²**D**; the fastest-growing mode k* = argmax σ(k) sets λ* = 2π/k* — the Turing-selected wavelength; worked numbers in Worked Example 4.1 (§4.5.1) (Level A; src: [D50-B10], [D50-B58]).

### 5.6.5 Amplitude equations near onset

Near the Turing bifurcation, amplitude equations of Ginzburg–Landau type govern slow modulation; coefficients are computed by perturbation theory and determine Eckhaus stability boundaries (§4.5.3, §4.5.5); detailed treatment → D49 boundary (Level A as method; src: [D50-B58]).

## 5.7 Sociophysical and game-dynamic equations

### 5.7.1 Voter model

Each node holds opinion σ_i ∈ {±1} (or q states); at each step a random node adopts the opinion of a random neighbor. On the complete graph the consensus time scales as T ~ N (up to constants; mean fixation time for two opinions is N·H-type sums, Level B; src: [D50-B62], [D50-B33]). On low-dimensional lattices consensus is reached by coarsening — domains of the majority opinion grow with characteristic length ξ(t) ~ t^(1/2) in the voter model (interface dynamics with z = 2) until finite-size cutoff — so consensus times are dramatically longer and the mechanism is curvature-driven coarsening rather than direct copying (Level B; the voter model is exactly solvable via duality to coalescing random walks, §4.4.3; src: [D50-B62], [D50-B33]).

### 5.7.2 Deffuant–Weisbuch bounded confidence

Two agents with opinions x_i, x_j ∈ [0,1] interact only if |x_i − x_j| < ε (confidence bound); on interaction they compromise:

x_i′ = x_i + μ(x_j − x_i),   x_j′ = x_j + μ(x_i − x_j),   μ ∈ (0, ½],

with μ = ½ giving full averaging (Level A; src: [D50-B128]). Repeated random pairwise interactions produce opinion clusters whose number and width depend on ε — fragmentation for small ε, consensus for large (Level B; src: [D50-B128]).

### 5.7.3 Hegselmann–Krause synchronous bounded confidence

In the synchronous variant, at each time step every agent averages the opinions of all neighbors within its confidence bound:

x_i(t+1) = (1/|N_i(x(t))|) Σ_{j∈N_i(x(t))} x_j(t),   N_i = {j : |x_i − x_j| ≤ ε},

producing deterministic cluster formation in finite time — the "bounded confidence" mechanism shared with Deffuant but with synchronous (Jacobi) rather than sequential updates (Level A; src: [D50-B129]).

### 5.7.4 Axelrod culture model

Agents carry F cultural features each with q possible traits. At each step a random pair interacts with probability proportional to their cultural overlap (fraction of shared traits); if they interact, either one adopts a trait from the other on a randomly chosen feature (convergence, probability weighted by trait dissimilarity) or — in the original model — agents with zero overlap may repel (divergence), producing polarization (Level A for the model; Level B for the polarization phase diagram; src: [D50-B130]).

### 5.7.5 Replicator equation and ESS

For a well-mixed population with strategy frequencies x_i and fitnesses f_i(x),

ẋ_i = x_i (f_i(x) − f̄),   f̄ = Σ_j x_j f_j.

An evolutionarily stable strategy (ESS) x̂ satisfies: f(x̂) ≥ f(x) for all x, with strict inequality unless x = x̂, and if equality holds then f(x̂, y) > f(x, y) for the second-order condition — i.e., x̂ resists invasion by any rare mutant y (Level A; src: [D50-B18], [D50-B59], [D50-B60]). ESS is weaker than convergence stability: a population need not converge to an ESS even if one exists (Level A; src: [D50-B60]).

### 5.7.6 Minority game

N agents each choose buy (+1) or sell (−1) each round; the minority side wins. Each agent holds s strategies mapping the last m outcomes to actions; the best-scoring strategy is played (inductive reasoning). The control parameter α = 2^m/N separates a symmetric "crowd" phase (α > α_c) from an asymmetric coordinated phase (α < α_c) with volatility clustering emerging near α_c (Level B; src: [D50-B82], [D50-B46]).

### 5.7.7 Schelling utility function and tipping

In Schelling's segregation model each agent's utility depends on the fraction of same-type neighbors; agents move when local same-fraction falls below threshold τ. The utility u_i = −|f_i^same − τ| (or step-function variants) yields individual satisfaction producing macro segregation — the canonical weak-emergence example of §6.1 (Level A for the model; Level B for threshold values in real housing data; src: [D50-B12], [D50-B13]).

### 5.7.8 Galam minority game (boundary)

Galam's model treats opinion formation as an anti-coordination minority game on a hierarchical voting geometry; small committed minorities can flip majority outcomes through sequential majority-rule updates — a model of how local majorities amplify (Level B; sociological status contested; src: [D50-B131]).

**Worked example 5.4 (Hawk–Dove ESS — real numbers).** Resource value V = 4, fighting cost C = 8 (payoff units arbitrary but consistent). Payoff matrix: Hawk–Hawk = (V−C)/2 = −2 (each fights, winner gets V, both pay C/2 averaged); Hawk–Dove = V = 4; Dove–Hawk = 0; Dove–Dove = V/2 = 2. Let p = frequency of hawks. Fitnesses: f_H = p(−2) + (1−p)(4) = 4 − 6p; f_D = p(0) + (1−p)(2) = 2 − 2p. ESS condition f_H = f_D: 4 − 6p = 2 − 2p → p* = 0.5. Check stability: at p = 0.4, f_H = 1.6 < f_D = 1.2? f_H = 4−2.4 = 1.6, f_D = 2−0.8 = 1.2 — f_H > f_D, so hawks increase toward 0.5 ✓; at p = 0.6, f_H = 0.4, f_D = 0.8 — doves increase back ✓. So p* = 0.5 is a convergence-stable ESS: half the population fights, half shares, despite every individual preferring to be a Hawk against a Dove — the textbook illustration of emergence in game theory (Level A for the math; src: [D50-B18], [D50-B59]).

## 5.8 Econophysics equations

### 5.8.1 Returns and stylized facts

Log returns r_t = ln(P_t/P_{t−1}) = ln P_t − ln P_{t−1}; the stylized facts — fat tails with tail exponent α ≈ 3 for equity indices (Level B as empirical consensus, with the fitting caveats of [D50-B47]: the "α = 3" figure depends on estimator and tail range), volatility clustering (GARCH-type autocorrelation in |r_t|), and the leverage effect (Level B; src: [D50-B45], [D50-B47]).

### 5.8.2 GARCH(1,1)

σ²_t = ω + α ε²_{t−1} + β σ²_{t−1}, ε_t = r_t (mean ~0), with α, β ≥ 0 and stationarity requiring α + β < 1; unconditional variance σ̄² = ω/(1 − α − β) (Level A as model; Level B for typical fitted values α ≈ 0.05–0.15, α+β ≈ 0.97–0.995 for daily equity returns — unit check: σ²_t has units of return²/day, ω same, α, β dimensionless; src: [D50-B45], [D50-B46]). GARCH is a reduced-form econometric model — its microfoundation in agent heterogeneity is an open econophysics question, and full treatment → D42/econometrics boundary (Level C for physical interpretation; src: [D50-B45]).

### 5.8.3 Zipf/Pareto and urban scaling

Pareto/Zipf law P(s) ~ s^(−α) (or rank-frequency s(r) ~ r^(−1/(α−1))) describes city sizes, firm sizes, word frequencies (Level B; fitting pitfalls → §4.2.5; src: [D50-B47], [D50-B33]). Urban scaling: infrastructure quantities Y ~ N^β with β ≈ 0.85 (sublinear — economies of scale) and socioeconomic outputs (patents, wages, crime) β ≈ 1.15 (superlinear — increasing returns per capita), with N city population (Level B for the empirical exponents; the derivation from network geometry is an open problem, §12; src: [D50-B48], [D50-B135]).

### 5.8.4 Bak–Sneppen model

N species on a ring each carry fitness f_i ∈ [0,1]; each step removes the least-fit species and its K nearest neighbors, replacing all with new random fitness values. Extinction avalanches — cascades of subsequent least-fit replacements — exhibit power-law statistics, and the model self-organizes to a critical fitness threshold f_c below which almost no species remain (Level B; reviewed in Bak's synthesis [D50-B30]; original paper not separately keyed — flag for Part-15 consideration).

### 5.8.5 Sornette dragon-kings and log-periodic corrections

Sornette's proposal that some extreme events (crashes, earthquakes) are "dragon-kings" — outliers of a power-law distribution generated by a distinct amplification mechanism — comes with log-periodic corrections to the pure power law, reflecting discrete-scale hierarchy in the underlying cascade (Level D–E; contested: the statistical evidence for log-periodicity is disputed, and dragon-king status is claimed for few systems; src: [D50-B46]).

**Worked example 5.5 (GARCH forecast — real numbers and unit checks).** Parameters ω = 1.0×10⁻⁵, α = 0.08, β = 0.91 (returns measured in daily log-return units). Stationarity: α+β = 0.99 < 1 ✓; σ̄² = 10⁻⁵/(1−0.99) = 10⁻⁵/0.01 = 10⁻³ → σ̄ ≈ 0.0316, i.e., ~3.2% daily volatility — plausible for an equity index. Yesterday's squared shock ε²_{t−1} = 0.002 (|ε| ≈ 4.5%, a ~1.4σ event). Forecast: σ²_t = 10⁻⁵ + 0.08(0.002) + 0.91(0.001) = 10⁻⁵ + 1.6×10⁻⁴ + 9.1×10⁻⁴ = 1.08×10⁻³ → σ_t ≈ 3.29%. Interpretation: the shock raised forecast vol from 3.16% to 3.29%; with α+β = 0.99 the half-life of a vol shock is ln 0.5/ln(β+α·decay)... more precisely the AR(1)-like persistence in σ² has decay factor (α+β) = 0.99 per day, giving a half-life of ln(0.5)/ln(0.99) ≈ 68.97 days — volatility shocks in this calibration persist ~10 weeks (unit check: t in trading days; the 68.97 figure is in days; Level B for parameter realism — these are illustrative values, not a fit to a named dataset).

---

# PART 6 (Part A) — THEORETICAL FRAMEWORKS & MODELS

*(Chapters 6.1–6.3: emergence, SOC, and percolation frameworks. Chapters 6.4–6.8 — network, ABM, collective-motion, pattern-formation, and game-dynamic frameworks — are deferred to Installment 6.)*

## 6.1 Emergence frameworks

### 6.1.1 Weak-emergence framework (Bedau)

Bedau's weak emergence [D50-B73]: a macro-property of a system is weakly emergent iff it is derivable from the system's micro-dynamics only by simulation — no finite deduction from the micro-level equations suffices, yet the property is fully consistent with (entailed by) those micro-laws. The criterion is *derivational* not *ontological*: weakly emergent properties are real and causally efficacious, just not analytically compressible. Canonical examples: traffic jams from car-following rules, gliders in Conway's Life, polarization in opinion models. Weak emergence is the working concept for most of this treatise; it is also precisely the regime where simulation (Part 4 Ch. 4.8) is not optional but constitutive (Level B; src: [D50-B73], [D50-B52]).

### 6.1.2 Strong-emergence claims: status survey

Strong emergence (Chalmers [D50-B74]) holds that some macro-facts are *not even derivable in principle* from micro-facts — requiring irreducible downward causation or proto-mental properties. Survey of status: no physical example is accepted; every candidate (life, mind, measurement outcomes) either reduces to weak emergence on analysis or is deferred to other domains (consciousness → D25/D05; quantum measurement → D26). In D50's usage, "strong emergence" is a Level-E claim category — flagged whenever invoked (Level E; src: [D50-B74], [D50-B73]).

### 6.1.3 Causal-emergence framework (Hoel)

Hoel's framework [D50-B64] asks a different question than Bedau's: not "can the macro be derived?" but "does the macro *do more causal work* than the micro?" For a macro-variable M = f(micro-state), effective information EI(M) = I(M; intervention outcomes) under a maximum-entropy intervention distribution measures how much a macro-state tells you about the system's causal response. A macro-behavior is causally emergent if some coarse-graining has EI exceeding that of every finer description at comparable grain — a quantitative, in-principle computable candidate for strong emergence (Level B for the framework; Level D for prevalence in real systems — the measure is defined for finite systems under intervention ensembles and few empirical applications exist; src: [D50-B64], [D50-B68]). The significance for D50: it converts the strongest emergence claim into a measurement problem, the same move that made weak emergence respectable — while its current limitation is that EI requires enumerating interventions, restricting applications to small or heavily coarse-grained systems (Level D; src: [D50-B64]).

### 6.1.4 Computational-mechanics framework (Crutchfield–Young)

The ε-machine/causal-state framework [D50-B65] (developed in §4.7.4) reframes emergence questions in terms of *predictive sufficiency*: the emergent macro-description is the minimal sufficient statistic of the micro-dynamics — the causal states partition histories by future-equivalence, and statistical complexity C_μ measures the memory the emergent level must store. In this framework, "emergence" is the existence of a compressed representation that retains all predictive power — a definition that is simultaneously a complexity measure and an emergence criterion (Level B; src: [D50-B65], [D50-B66]).

### 6.1.5 The Anderson–Laughlin–Pines "more is different" program

Anderson's 1972 essay [D50-B01] argued that each level of complexity has its own laws not deducible from the level below — symmetry breaking generates new conserved quantities and new quasiparticles that are real objects of their own theory. Laughlin and Pines [D50-B71], [D50-B72] extended this into a research program: at each emergent level, a "protected" effective theory operates that is exact for all practical purposes within its domain, and the microscopic details are genuinely irrelevant — not merely inconvenient. The counter-position (implicit in much of physics) is that effective theories are approximations whose breakdown at sufficiently fine resolution re-exposes the micro-level; both positions agree that emergence is *real* at the level of the effective theory, disagreeing only about whether the micro-level retains any explanatory priority (Level B for the program's status as a live research stance; the boundary with philosophy of physics → D05; src: [D50-B01], [D50-B71], [D50-B72], [D50-B75]).

**Figure 6.1 (emergence-frameworks map, schematic).** A two-axis diagram: horizontal axis = derivability (analytically derivable ←→ simulation-only), vertical axis = causal novelty (epiphenomenal ←→ downward-causal). Quadrants: (lower-left) mere complexity — reducible and causally inert; (lower-right) weak emergence — Bedau's regime, simulation-necessary but micro-entailed (traffic, Life gliders, SOC avalanches); (upper-right) causal emergence — Hoel's regime, macro-levels that do more causal work than micro (candidate: neural avalanches, contested); (upper-left) strong emergence — Chalmers' regime, no accepted examples (Level E). The ε-machine framework cuts across as an alternative axis measuring predictive sufficiency rather than derivability. The figure's point: the frameworks are not competitors but answers to different questions — derivability, causal efficacy, and compressibility — and a complete account of any emergent system should locate it in all three.

## 6.2 SOC frameworks

### 6.2.1 Canonical sandpile framework

The canonical SOC framework [D50-B02], [D50-B03], [D50-B30]: (i) a locally conserved or approximately conserved quantity is added slowly; (ii) a local threshold rule redistributes it when exceeded; (iii) dissipation occurs only at boundaries or through rare bulk losses; (iv) the steady state self-tunes to the critical point separating subcritical (all activity dies) from supercritical (activity never dies) regimes. The framework's three pillars — timescale separation, threshold dynamics, boundary dissipation — are individually necessary; remove any one and scaling disappears (Level B; src: [D50-B30], [D50-B31], [D50-B32]).

### 6.2.2 OFC earthquake and forest-fire frameworks

OFC [D50-B05] replaces the conserved scalar with a force field and elastic-like redistribution α; forest-fire [D50-B04] replaces thresholds with percolation-cluster burning. Both are "SOC frameworks" in the sense that they instantiate the canonical pillars on different state variables; both also demonstrate the framework's fragility — OFC requires fine-tuned α and conservation for clean scaling, forest-fire requires p → 0 limits that real systems never reach (Level B; src: [D50-B05], [D50-B04], [D50-B30]).

### 6.2.3 Absorbing-state/DP framework as SOC neighbor

The absorbing-state phase transition — the contact process and its universality class directed percolation (DP) — is the equilibrium-criticality *neighbor* of SOC: it has a true phase transition at a tuned control parameter λ_c, exhibits power-law cluster statistics at criticality, and is described by the same scaling machinery, but the critical point must be tuned rather than self-organized (Level A for the classification; detailed exponents → D26 boundary; src: [D50-B38], [D50-B39]). Several SOC models are *believed* to be governed by DP exponents in appropriate limits — sandpile models with fixed energy are DP-like — which is why the SOC/DP distinction is a classification question, not a sharp boundary (Level B; src: [D50-B31], [D50-B32]).

### 6.2.4 Crackling-noise universality framework

Sethna's crackling-noise program (as synthesized in [D50-B31], [D50-B32], [D50-B80]) proposes that *all* crackling systems — magnets, earthquakes, granular media, superconductors — share a common scaling framework described by the exponents (τ, σνz, and the avalanche-shape function) regardless of microscopic details, with moment-ratio analysis as the diagnostic tool. The framework's strength is its model-independence: it makes predictions (universal moment ratios, scaling collapses) that can be tested on any crackling dataset without knowing the microphysics (Level B; src: [D50-B31], [D50-B32]).

### 6.2.5 SOC failure modes

The documented failure modes [D50-B136], [D50-B30], [D50-B31]: (i) **timescale separation failure** — driving not slow compared to avalanches destroys scaling; (ii) **finite-size artifacts** — apparent power laws over limited ranges mimic criticality; (iii) **parameter sensitivity** — exponents drift with dissipation/conservation choices; (iv) **crossover contamination** — multiple mechanisms produce different scaling regimes, and naive fitting averages them; (v) **the Clar–Drossel–Schwabl critique** — forest-fire SOC fails strict criteria for reasonable parameters. The methodological rule: SOC claims require finite-size scaling collapse plus exponent consistency checks, not just log-log linearity (Level B; src: [D50-B136], [D50-B30], [D50-B31], [D50-B47]).

## 6.3 Percolation frameworks

### 6.3.1 Lattice percolation: site/bond and exact 2D

Site percolation (sites occupied with probability p, clusters = connected occupied regions) and bond percolation (edges open with probability p) are the two canonical lattice frameworks; on the square lattice bond p_c = 1/2 exactly, triangular-lattice bond p_c = 2 sin(π/18), and all 2D critical exponents are exact via conformal invariance (Level A; src: [D50-B39], [D50-B40]). The framework's mathematical maturity — exact thresholds, exact exponents, Cardy crossing formulas — makes 2D percolation the reference standard against which all other percolation claims are calibrated (Level A; src: [D50-B39]).

### 6.3.2 Continuum percolation

Continuum (off-lattice) percolation replaces the lattice with randomly placed objects — overlapping discs of radius R with number density ρ, excluded-volume models, Swiss-cheese models — where the control parameter is the covered fraction or η = ρπR² (Level A; src: [D50-B40]). Continuum percolation has no exact solutions even in 2D; thresholds are numerical (overlapping discs: η_c ≈ 1.436 for the standard model), and the exponents are believed to be in the same universality class as lattice percolation — a universality hypothesis supported by simulations but not proven (Level B; src: [D50-B40], [D50-B39]). The Swiss-cheese model (insulating discs in conducting matrix, or vice versa) connects percolation to effective-medium transport — the bridge to conductor–insulator composites treated at D28/D37 boundaries (Level B; src: [D50-B40]).

### 6.3.3 Network percolation: configuration model and degree-correlation corrections

On the configuration model, the giant-component threshold is p_c = ⟨k⟩/(⟨k²⟩ − ⟨k⟩) for random edge occupation, equivalently the Molloy–Reed criterion ⟨k²⟩ = 2⟨k⟩ for the existence of a giant component in the unperturbed network (Level A; src: [D50-B33], [D50-B126]). Degree correlations (assortativity) and clustering shift the threshold: assortative mixing *raises* the threshold (hubs connect to hubs, wasting edges within the core), disassortative mixing lowers it; clustered networks have reduced effective connectivity because triangles waste edges on redundant paths (Level B; the quantitative corrections are model-dependent; src: [D50-B33], [D50-B38]). The framework's modern extension — percolation on temporal and multilayer networks — changes the very definition of "cluster" (time-respecting paths, interdependent cascades) and is treated in §10.2 and Part 7 (Level B; src: [D50-B133]).

### 6.3.4 Explosive percolation

Achlioptas processes [D50-B42] delay giant-component formation by choosing which edge to add based on a product/sum rule that suppresses merging large clusters — producing an abrupt, seemingly first-order transition. The subsequent debate [D50-B41] established that the transition is actually *continuous* in the thermodynamic limit but with anomalously small exponents and a diverging-length-scale crossover so extreme that finite systems mimic discontinuity — "explosive" is a finite-size phenomenon, not a true first-order transition (Level A for the resolution; the scaling subtleties are frontier — see §12; src: [D50-B41], [D50-B42]).

### 6.3.5 Percolation as epidemic threshold and interdependent cascading

The SIR epidemic final size equals the giant-component fraction of a bond-percolated network — epidemic spreading is exactly bond percolation with occupation probability T = 1 − e^(−β/μ) (transmissibility); this is the precise sense in which percolation is the epidemic threshold's special case (Level A; src: [D50-B38], [D50-B44]). Interdependent networks — where nodes in one layer depend on nodes in another — cascade failures multiplicatively: a fraction 1−p of failures in layer A triggers failures in layer B, which feedback to A; the coupled system can collapse entirely at failure fractions where each layer alone would survive — the framework underlying infrastructure-cascade modeling (§7.4, Part 9; Level B; src: [D50-B133]).

---

*Installment 5 ends at §6.3.5, completing Part 5 (Ch. 5.1–5.8) and Part 6 Part A (Ch. 6.1–6.3). Installment 6 covers Part 6 Part B (Ch. 6.4–6.8: network, ABM, collective-motion, pattern-formation, and game-dynamic frameworks).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        50 — Emergent Physics and Complex Systems
CURRENT DOCUMENT ID:   PHYS-D50
CURRENT PART:          Parts 1–5 complete; Part 6 Part A complete (Ch. 6.1–6.3)
CURRENT CHAPTER:       Ch. 5.1–5.8 (Part 5) and Ch. 6.1–6.3 (Part 6 Part A)
COMPLETED SECTIONS:    Part 5 complete: Ch. 5.1 (SOC equations: sandpile height/
                       threshold/toppling, avalanche distributions P(s)~s^−τ,
                       P(t)~t^−α, finite-size scaling ansatz, OFC force model
                       with α-redistribution and conservation zα≤1, forest-fire
                       percolation mapping, crackling-noise size–duration
                       scaling ⟨s⟩~T^{1/σνz}); Ch. 5.2 (percolation equations:
                       P∞~(p−p_c)^β, χ~|p−p_c|^−γ, ξ~|p−p_c|^−ν, n_s~s^−τ,
                       hyperscaling 2−α=dν, γ+2β=β(δ+1), (τ−1)/σ=γ+2β,
                       σνd_f=1, τ=1+d/d_f, exact 2D thresholds/exponents,
                       network threshold p_c=⟨k⟩/(⟨k²⟩−⟨k⟩)); Ch. 5.3 (network
                       equations: P(k) taxonomy, Π(k)~k preferential
                       attachment → γ_sf=1+1/γ_pref, WS metrics C(p)/C(0),
                       L(p)/L(0), modularity Q + resolution limit √(2M),
                       eigenvector/PageRank/betweenness, HMF threshold
                       λ_c=⟨k⟩/⟨k²⟩, R0=(β/μ)⟨k²⟩/⟨k⟩); Ch. 5.4 (CA/agent
                       equations: local rule f:Q^{(2r+1)^d}→Q, Wolfram
                       encoding, Life B3/S23 + glider/gun periods, Rule 110
                       universality statement, ABM synchronous map vs
                       asynchronous CTMC, ODD as formal spec); Ch. 5.5
                       (collective motion: Vicsek alignment equation + noise,
                       order parameter φ, Toner–Tu hydrodynamic equations with
                       λ1,λ2,λ3 coefficients and long-range-order prediction,
                       MIPS boundary →D38, Reynolds boids as heuristic);
                       Ch. 5.6 (pattern-formation equations catalog:
                       RD/Turing conditions, GM ρ_u=ρ₀u²/v−μ_u u,
                       Schnakenberg/Gray-Scott, dispersion σ(k), amplitude
                       equations →D49); Ch. 5.7 (sociophysical/game equations:
                       voter model T~N + coarsening ξ~t^{1/2}, Deffuant–
                       Weisbuch bounded confidence, Hegselmann–Krause
                       synchronous averaging, Axelrod culture model,
                       replicator ẋ_i=x_i(f_i−f̄) + ESS conditions,
                       minority game α=2^m/N, Schelling utility, Galam
                       minority game); Ch. 5.8 (econophysics equations:
                       returns r_t=ln(P_t/P_{t−1}), fat-tail α≈3, GARCH(1,1)
                       σ²_t=ω+αε²_{t−1}+βσ²_{t−1} + stationarity α+β<1,
                       urban scaling β≈0.85/1.15, Bak–Snephen, Sornette
                       dragon-kings); Part 6 Part A: Ch. 6.1 (emergence
                       frameworks: Bedau weak emergence, Chalmers strong
                       emergence Level E, Hoel causal emergence EI, ε-machine
                       computational mechanics, Anderson–Laughlin–Pines
                       more-is-different program); Ch. 6.2 (SOC frameworks:
                       canonical sandpile pillars, OFC/forest-fire variants,
                       absorbing-state/DP neighbor, crackling-noise
                       universality, SOC failure modes); Ch. 6.3
                       (percolation frameworks: 2D lattice exact results,
                       continuum percolation, network percolation +
                       degree-correlation corrections, explosive percolation
                       resolution, percolation-as-epidemic + interdependent
                       cascading)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 Part B (Ch. 6.4–6.8); Parts 7–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~9,000 this installment; cumulative ~40,800 of 75,000
                       target (~54%)
SOURCES CONSULTED:     Bibliography keys [D50-B01], [D50-B02], [D50-B03],
                       [D50-B04], [D50-B05], [D50-B06], [D50-B07], [D50-B10],
                       [D50-B11], [D50-B12], [D50-B13], [D50-B16], [D50-B17],
                       [D50-B18], [D50-B20], [D50-B21], [D50-B30], [D50-B31],
                       [D50-B32], [D50-B33], [D50-B34], [D50-B37], [D50-B38],
                       [D50-B39], [D50-B40], [D50-B41], [D50-B42], [D50-B43],
                       [D50-B44], [D50-B45], [D50-B46], [D50-B47], [D50-B48],
                       [D50-B49], [D50-B50], [D50-B51], [D50-B52], [D50-B53],
                       [D50-B55], [D50-B56], [D50-B57], [D50-B58], [D50-B59],
                       [D50-B60], [D50-B62], [D50-B64], [D50-B65], [D50-B66],
                       [D50-B67], [D50-B68], [D50-B71], [D50-B72], [D50-B73],
                       [D50-B74], [D50-B75], [D50-B77], [D50-B80], [D50-B82],
                       [D50-B87], [D50-B88], [D50-B104], [D50-B112],
                       [D50-B113], [D50-B126], [D50-B127], [D50-B128],
                       [D50-B129], [D50-B130], [D50-B131], [D50-B132],
                       [D50-B133], [D50-B134], [D50-B135], [D50-B136]
EQUATIONS DOCUMENTED:  sandpile toppling rule + z_c; P(s)~s^−τ, P(t)~t^−α;
                       finite-size scaling P(s;L)=s^−τ f(s/L^D); OFC
                       redistribution α(F−F_th), conservation zα≤1;
                       crackling ⟨s⟩~T^{1/(σνz)}; percolation P∞~(p−p_c)^β,
                       χ~|p−p_c|^−γ, ξ~|p−p_c|^−ν, n_s~s^−τ; hyperscaling
                       2−α=dν, γ+2β=β(δ+1), (τ−1)/σ=γ+2β, σνd_f=1,
                       τ=1+d/d_f; exact 2D p_c values (square bond 1/2,
                       triangular bond 2 sin(π/18), honeycomb bond
                       1−2 sin(π/18)); 2D exponents β=5/36, γ=43/18,
                       ν=4/3, σ=36/91, τ=187/91, d_f=91/48; network
                       threshold p_c=⟨k⟩/(⟨k²⟩−⟨k⟩); ER P(k) Poisson; BA
                       P(k)=2m²k^−3; Π(k)~k^γ_pref → γ_sf=1+1/γ_pref;
                       modularity Q; PageRank stationary eq; HMF λ_c=
                       ⟨k⟩/⟨k²⟩, R0=(β/μ)⟨k²⟩/⟨k⟩; CA rule f:
                       Q^{(2r+1)^d}→Q + Wolfram packing; Life B3/S23;
                       ABM synchronous map x(t+1)=Φ(x(t)) vs CTMC;
                       Vicsek θ-update + noise η; order parameter φ=
                       |Σe^{iθ}|/N; Toner–Tu continuity+momentum equations
                       (λ1,λ2,λ3 coefficients); RD/Turing conditions;
                       GM/Schnakenberg/Gray-Scott kinetics; voter T~N +
                       coarsening ξ~t^{1/2}; Deffuant compromise rule;
                       HK synchronous averaging; replicator ẋ_i=x_i(f_i−f̄);
                       ESS conditions; minority game α=2^m/N;
                       returns r_t=ln(P_t/P_{t−1}); GARCH(1,1)
                       σ²_t=ω+αε²_{t−1}+βσ²_{t−1}, σ̄²=ω/(1−α−β);
                       urban scaling Y~N^β β≈0.85/1.15
IMPORTANT CONCEPTS ESTABLISHED: SOC canonical pillars (timescale
                       separation, threshold, boundary dissipation);
                       avalanche finite-size scaling + moment ratios;
                       OFC conservation parameter α; forest-fire percolation
                       mapping + Clar–Drossel–Schwabl critique;
                       crackling-noise universality; hyperscaling relation
                       set; 2D percolation exact results (thresholds,
                       exponents, conformal invariance); continuum vs
                       lattice percolation; network percolation thresholds;
                       degree-distribution taxonomy; preferential attachment
                       exponent relation; small-world decoupling; modularity
                       resolution limit; centrality equations; HMF epidemic
                       threshold + vanishing threshold for γ_sf≤3;
                       Wolfram rule encoding; Life B3/S23/glider/gun;
                       Rule 110 universality statement; ABM sync/async
                       distinction; ODD as equation-level spec; Vicsek
                       model + order parameter; Toner–Tu hydrodynamics +
                       long-range order prediction; MIPS boundary;
                       boids-as-heuristic flag; Turing conditions catalog;
                       voter-model coarsening; bounded-confidence dynamics
                       (Deffuant/HK); Axelrod culture model; replicator
                       equation + ESS; minority game; Schelling utility;
                       Galam minority game; stylized facts; GARCH;
                       urban scaling; dragon-kings; weak/strong/causal
                       emergence frameworks; ε-machine emergence criterion;
                       Anderson–Laughlin–Pines program; SOC frameworks
                       (sandpile/OFC/forest-fire/DP-neighbor/crackling/
                       failure modes); percolation frameworks (lattice/
                       continuum/network/explosive/epidemic-cascade)
CROSS-REFERENCES CREATED: D03, D05, D25, D26, D27, D28, D37, D38, D42,
                       D43, D49 (boundary rulings per recon §6)
UNRESOLVED RESEARCH QUESTIONS: BTW sandpile exponent τ still debated
                       (finite-size + conservation subtleties); OFC α
                       fine-tuning vs real faults; explosive percolation
                       crossover scaling; urban scaling exponent
                       derivation; dragon-king statistical evidence;
                       causal emergence prevalence; Bak–Sneppen lacks
                       dedicated bibliography key (flag Part-15);
                       GARCH microfoundation
KNOWN ERRORS REQUIRING REVIEW: (1) Inst-01 §2.7.1 SFI proceedings title
                       misremembered — correct title is B123 *Emerging
                       Syntheses in the Sciences of Complex Systems* (1988);
                       left unedited pending audit per S4, future citations
                       must use B123. (2) Hoshen–Kopelman and Newman–Ziff
                       algorithms described without dedicated bibliography
                       keys — flagged as Part-15 additions. (3) Transfer
                       entropy lacks a dedicated bibliography key — flagged
                       as Part-15 addition. (4) 3D percolation exponents from
                       Inst-03 still flagged approximate pending Stauffer–
                       Aharony verification. (5) Bak–Sneppen model described
                       citing B30 synthesis only — original 1993 paper lacks
                       a dedicated key; flagged as Part-15 candidate.
                       (6) Life glider-logic universality remains Level B
                       (Rendell proof not reprinted in commonly cited
                       literature). (7) Hoel causal emergence framework
                       remains Level D for prevalence claims.
EXACT NEXT GENERATION TASK: Write PHYS-D50-Inst-06.md — Part 6 Part B
                       (Ch. 6.4 network frameworks: random-graph, small-
                       world, scale-free, temporal, multilayer/hypergraph,
                       community detection; Ch. 6.5 ABM frameworks:
                       Schelling, Sugarscape, epidemic ABM, economic ABM,
                       ecological ABM, ODD; Ch. 6.6 collective-motion
                       frameworks: Vicsek, Toner–Tu, active nematics, MIPS,
                       run-and-tumble; Ch. 6.7 pattern-formation frameworks:
                       Turing, GM, Schnakenberg/Gray-Scott, positional
                       information, BZ/CIMA; Ch. 6.8 game-dynamic
                       frameworks: replicator, spatial games, network
                       games, ESS, Nowak's five rules, minority game).
                       Target ~6,000 words per TOC allocation.
```
