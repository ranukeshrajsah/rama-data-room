---
title: "PHYSICS DOMAIN 50 — EMERGENT PHYSICS AND COMPLEX SYSTEMS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D50-emergent-physics/installments/PHYS-D50-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D50
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 50
domain_title: Emergent Physics and Complex Systems
version: "1.0 (installment series, Inst-06)"
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~6,800 (this installment; true count recorded in continuity record)"
completion_status: "IN PROGRESS — Installment 6 of 11 (per TOC_AND_ALLOCATION)"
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
VERSION:                1.0 (installment series, Inst-06)
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~6,800 (this installment; true count recorded in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 11 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Graduate-level classical mechanics, statistical mechanics,
                        ordinary differential equations, elementary probability,
                        graph theory, and linear algebra (developed in Parts 3–4)
PRIMARY SUBJECTS:       network dynamics, ABM frameworks, collective motion,
                        active matter, pattern formation, evolutionary game theory
RELATED DOMAINS:        PHYS-D03, PHYS-D05, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D26,
                        PHYS-D38, PHYS-D39, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Spectral graph theory, stochastic processes, ODE
                        systems and linear stability, hydrodynamic coarse-graining,
                        reaction–diffusion theory, evolutionary game theory
EXPERIMENTAL REQUIREMENTS: None assumed; experimental foundations in Part 8
PRIMARY SOURCES:        Newman Networks 2018; Barrat–Barthélemy–Vespignani 2008;
                        Szabó–Fáth Phys. Rep. 2007; Nowak 2006; Vicsek et al.
                        PRL 1995; Toner–Tu Ann. Phys. 2005; Turing 1952;
                        Cross–Hohenberg RMP 1993
SECONDARY SOURCES      Epstein–Axtell 1996; Schelling 1971; LeBaron et al. 1999;
                        Castellano–Fortunato–Loreto RMP 2009; Marchetti RMP 2013;
                        Challet–Marsili–Zhang 2005; Grimm ODD 2006
KNOWN LIMITATIONS:      Installments 7–11 pending; Parts 7–15 incomplete
NEXT INSTALLMENT:       PHYS-D50-Inst-07.md (Part 7 Part A: SOC, percolation,
                        epidemic, and network-structure phenomena — Ch. 7.1–7.4)
```

**Installment:** 06 · **Parts covered:** Part 6 Part B (Ch. 6.4 network frameworks, 6.5 ABM frameworks, 6.6 collective-motion and active-matter frameworks, 6.7 pattern-formation frameworks, 6.8 game-dynamic and evolutionary frameworks — completing Part 6) · **Evidence classification:** claims carry Level A–E tags and `[D50-Bnn]` bibliography keys per standards addendum S2.

**Bibliography note:** All citations resolve to keys in `plan/BIBLIOGRAPHY.md`. Carried flags remain open: Hoshen–Kopelman and Newman–Ziff algorithms (§4.8.3), transfer entropy (§4.7.1), and the Bak–Sneppen original paper (Inst-05 §5.8.4) still lack dedicated `[D50-Bnn]` keys — Part-15 additions. The Inst-01 §2.7.1 SFI-proceedings title erratum (`[D50-B123]`) is unchanged; no silent edits per S4.

---

# PART 6 (Part B) — THEORETICAL FRAMEWORKS & MODELS (continued)

*(Chapters 6.4–6.8 complete Part 6. These are the framework chapters: for each framework we state the model class, its defining equations or rules (cataloged in Part 5), its regime of validity, its known failure modes, and its relationship to neighboring frameworks. Phenomenological detail — what these frameworks predict for real systems — is deferred to Part 7.)*

## 6.4 Network frameworks

### 6.4.1 Random-graph framework: ER and configuration model

The Erdős–Rényi random graph G(N, p_edge) [D50-B08] is the null framework of network science: N nodes, each pair connected independently with probability p_edge, giving a Poisson degree distribution with mean ⟨k⟩ = p_edge(N−1) and exponentially decaying tails. Its central result is the percolation transition at ⟨k⟩ = 1: below it the graph is a forest of small components; above it a giant component of order N coexists with finite components, with the giant fraction solving the self-consistency S = 1 − e^(−⟨k⟩S) (Level A; src: [D50-B08], [D50-B89]). The **configuration model** [D50-B126] generalizes this to arbitrary degree distribution P(k) by wiring stubs randomly, preserving ⟨k⟩ but allowing heavy tails; its giant-component condition is the Molloy–Reed criterion ⟨k²⟩ = 2⟨k⟩ (§5.2.5, Level A; src: [D50-B126], [D50-B33]). The framework's role is deliberately negative: every structured network must be compared against the appropriate null — ER for homogeneous networks, configuration model for degree-heterogeneous ones — because degree sequence alone produces many "surprising" features that are not surprising at all (Level A for methodology; src: [D50-B33], [D50-B47]).

### 6.4.2 Small-world framework: Watts–Strogatz interpolation

The Watts–Strogatz framework [D50-B06] constructs networks interpolating between a regular ring lattice (high clustering C₀, long paths L₀ ~ N/2K) and an ER random graph (low C, short L ~ log N) by rewiring each edge with probability p. Its central empirical claim — that real networks occupy the intermediate regime where clustering stays near C₀ while L collapses toward L_rand — is supported qualitatively across social, technological, and biological networks, though quantitative fits require the K ≫ 1 asymptotic regime and real networks often deviate from the model's specific rewiring geometry (Level B; src: [D50-B06], [D50-B33], [D50-B83]). Mechanistically the framework teaches that *few* long-range shortcuts suffice: ~NpK/2 rewired edges produce logarithmic path lengths while leaving most triangles intact — the structural explanation for the "six degrees" phenomenon (Level B; src: [D50-B06], [D50-B83]). The framework's limitation is that real small-world networks are not generated by uniform random rewiring; spatial embedding, community structure, and degree heterogeneity all modify the interpolation curve, so WS is best used as a diagnostic device (normalized σ_C, σ_L plots, §5.3.3) rather than a generative model of any specific system (Level B; src: [D50-B37]).

### 6.4.3 Scale-free framework: preferential attachment, fitness, and hidden variables

The Barabási–Albert framework [D50-B07] generates power-law degree distributions through growth plus preferential attachment Π(k) ~ k, yielding P(k) = 2m²k^(−3) in the continuum approximation (Level A for the model; Level B for the continuum solution's accuracy against simulations and finite-size corrections; src: [D50-B07], [D50-B34]). Two refinements complete the framework. **Fitness models** (Bianconi–Barabási lineage) attach preferentially proportional to k·η_i where η_i is a quenched node fitness, allowing γ_sf < 3 and explaining why observed exponents scatter below the BA value of 3 (Level B; src: [D50-B87], [D50-B33]). **Hidden-variable models** generalize further: nodes carry latent variables x_i, connection probability r(x_i, x_j), and the degree distribution is an induced ensemble — the framework that unifies configuration model, Chung–Lu, and spatial-network models as special cases (Level B; src: [D50-B33], [D50-B34]). The framework's critical caveat, established by Clauset–Shalizi–Newman [D50-B47], is that claimed power laws in empirical data are frequently better fit by log-normal, stretched-exponential, or truncated power-law distributions; the "scale-free" label should therefore be treated as a hypothesis requiring the CSN fitting protocol, not a default description (Level B; src: [D50-B47], [D50-B87]).

### 6.4.4 Temporal-network framework: time-respecting paths and non-Markovian reachability

The temporal-network framework treats edges as existing only at specific times, so reachability is defined not by paths in a static graph but by **time-respecting paths** — sequences of edges (i,j,t₁), (j,k,t₂), … with strictly increasing times. This changes every downstream result: epidemic thresholds computed on the time-aggregated static network are wrong when burstiness and temporal ordering matter; the relevant object is the time-respecting reachability (vector centrality / reachability time) rather than static betweenness (Level B; src: [D50-B133], [D50-B38]). The framework's two organizing axes are **burstiness** (inter-event times far from Poisson, typically heavy-tailed, which slows spreading relative to randomized-null temporal networks) and **causal ordering** (edges arriving in causal sequences create reachability that no static projection can capture). Temporal networks also host genuinely non-Markovian dynamics: the state of a node depends on its full interaction history, requiring non-Markovian master equations or effective-memory approximations (Level B; the approximation hierarchy is frontier — see §12; src: [D50-B133]). Applications span epidemiology (contact-tracing data), communication networks, and financial transaction networks (Level B; src: [D50-B133], [D50-B37]).

### 6.4.5 Multilayer and hypergraph framework: tensor representations and higher-order contagion

The multilayer framework [D50-B133] represents a system as a tensor M_{ij}^{αβ}: node i in layer α connects to node j in layer β. Three sub-classes matter: **multiplex networks** (same nodes, different edge types — e.g., friendship vs. communication), **interdependent networks** (failure in one layer cascades to another — §5.2.5, §6.3.5), and **temporal multilayer networks** (time as an additional layer coordinate). The mathematical payoff is that percolation, diffusion, and synchronization thresholds on multilayer systems are not functions of any single layer's spectrum but of coupled spectra, producing cascade phenomena absent in monolayer projections (Level B; src: [D50-B133]). The **hypergraph framework** goes further: a hyperedge connects an arbitrary subset of nodes, modeling group interactions (meetings, co-authorship, protein complexes) that pairwise projections destroy. Simplicial contagion [D50-B93] — where infection requires exposure to multiple members of the same simplex — demonstrates that hypergraph topology qualitatively changes thresholds: complex contagion on simplicial complexes can have *lower* effective thresholds than pairwise models because a single group exposure counts multiple times (Level B; src: [D50-B93], [D50-B133]). The frontier status: empirical hypergraph datasets are still sparse, and most theoretical results are on synthetic ensembles (Level D for real-system generality; src: [D50-B133]).

### 6.4.6 Community-detection frameworks: modularity, SBM, and spectral methods

Three framework families organize community detection. **Modularity maximization** (Newman–Girvan [D50-B88], Louvain/Leiden implementations [D50-B33]) partitions the network to maximize Q = (1/2M)Σ[A_ij − k_i k_j/2M]δ(c_i,c_j), with the resolution limit γ√(2M) that merges small communities (§5.3.4; Level B; src: [D50-B88]). **Stochastic block models** (SBM) take a generative approach: nodes belong to latent blocks, edge probabilities depend only on block membership, and inference proceeds by likelihood maximization (belief propagation, spectral clustering, or MCMC); SBMs overcome modularity's resolution limit and provide a principled null model, at the cost of assuming a block structure (Level B; src: [D50-B33], [D50-B88]). **Spectral methods** embed nodes via the eigenvectors of the adjacency, Laplacian, or non-backtracking/Bethe-Hessian matrix and cluster in embedding space; the non-backtracking approach has provably better detectability thresholds than naive spectral clustering near the detectability limit (Level B; src: [D50-B33], [D50-B88]). The framework-level lesson: no detector is universally correct — modularity is fast but biased, SBM is principled but parametric, spectral is flexible but needs care near thresholds — and validation requires comparing partitions across methods plus held-out likelihood (Level B; src: [D50-B33], [D50-B88]).

**Figure 6.2 (network-framework taxonomy, schematic).** A four-quadrant diagram with horizontal axis = generative mechanism (random/preferential/spatial/temporal) and vertical axis = structural heterogeneity (homogeneous ←→ heavy-tailed). Plotted frameworks: ER G(N,p) (bottom-left), configuration model with power-law P(k) (top-left), Watts–Strogatz small-world (bottom-center), Barabási–Albert preferential attachment (top-center), hidden-variable/fitness models (top-right), temporal networks (right edge, orthogonal axis), multilayer/hypergraph frameworks (top-right corner, highest complexity). Arrows show nesting: configuration model ⊃ ER ⊃ regular lattice; BA ⊂ fitness model ⊂ hidden-variable model; static ⊂ temporal ⊂ temporal-multilayer ⊂ hypergraph. The figure's point: these frameworks are not alternatives but a hierarchy of increasingly realistic null hypotheses, and choosing the right null determines whether an observed network feature is evidence or artifact (Level B; src: [D50-B33], [D50-B34], [D50-B133]).

## 6.5 ABM frameworks

### 6.5.1 Schelling segregation framework and descendants

The Schelling framework [D50-B12] models residential segregation as the outcome of individually mild preferences: each agent on a lattice has a utility equal to the fraction of same-type neighbors, moves if below a tolerance threshold ε (typically ε ≈ 0.3–0.5), and the system is iterated to equilibrium. The framework's striking result — near-complete segregation emerges even when agents are only mildly averse to being a minority (ε well below 0.5), and segregation is robust to agent heterogeneity — established that macro-inequality need not reflect macro-prejudice, the canonical demonstration of weak emergence in social systems (Level B for the model; Level C for its quantitative relevance to real housing segregation — real preferences are multidimensional and constrained by income, not just neighbor composition; src: [D50-B12], [D50-B13], [D50-B62]). Descendants include Sakoda's spatial game framework, Clark's Schelling-type tipping models, and the general class of threshold-driven spatial ABMs; the framework also anticipated the modern literature on belief-homophily and echo chambers (§7.7) (Level B; src: [D50-B62], [D50-B128]).

### 6.5.2 Sugarscape framework: resource landscape and emergent inequality

Epstein and Axtell's Sugarscape [D50-B26] is the canonical "growing artificial society" ABM: agents inhabit a two-dimensional lattice carrying a renewable resource (sugar), harvest it according to metabolic and movement rules, reproduce when capital exceeds a threshold, and transmit traits hereditarily. The framework demonstrates that simple local rules generate macro-patterns — wealth distributions approximating Pareto tails, migration waves, cultural differentiation, and demographic transitions — without any top-down control (Level B for the model's internal consistency; Level C for its external validity — Sugarscape is deliberately schematic, its "sugar" is a stand-in for any renewable resource, and its parameters are not calibrated to any real economy; src: [D50-B26]). Critiques note that many of its celebrated emergent patterns are sensitive to parameter choices and initial conditions, and that some results (e.g., the exact wealth-distribution shape) are artifacts of the specific utility and reproduction rules rather than robust features of the framework (Level C; src: [D50-B26], [D50-B52]). Its enduring contribution is methodological: Sugarscape established ABM as a legitimate tool for exploring how micro-rules could produce macro-social regularities, and it remains the reference implementation for ODD-style model documentation (Level B; src: [D50-B26], [D50-B134]).

### 6.5.3 Epidemic ABM framework: contact networks and behavioral adaptation

Epidemic ABMs extend the compartmental/contact-process models of §5.3.6 by placing agents on explicit contact networks (households, workplaces, schools) and allowing behavior — mobility, compliance, vaccination — to respond to epidemic state. The framework's distinctive contribution is the **adaptive-behavior channel**: when agents change their contact patterns in response to perceived risk, the effective transmission network itself becomes dynamic, producing feedback loops (more cases → more avoidance → fewer contacts → fewer cases) that static-network models cannot capture (Level B; src: [D50-B38], [D50-B44]). The COVID-19 era produced a surge of such models, with mixed validation results: ABMs calibrated to mobility and seroprevalence data reproduced broad qualitative dynamics but struggled with quantitative prediction across variants and interventions — the framework is best understood as a scenario-exploration tool rather than a forecasting instrument (Level C; src: [D50-B38], [D50-B44]). The methodological distinction from Gillespie simulation (§4.8.4) is that ABMs allow heterogeneous agents with individual state variables, whereas Gillespie simulates a well-mixed compartmental model; the ABM's added realism costs interpretability (Level B; src: [D50-B38]).

### 6.5.4 Economic ABM: Santa Fe ASM, minority-game agents, and market microstructure

The Santa Fe Artificial Stock Market [D50-B121] is the canonical economic ABM: agents hold heterogeneous forecasting rules (technical, fundamental, random), select among them by past profitability, and trade through a double-auction market-clearing mechanism; the framework demonstrated that adaptive learning plus heterogeneous expectations generates endogenous price volatility, fat tails, and regime shifts *without* any exogenous shock process — the microfoundation GARCH lacks (§5.8.2) (Level B for the model; Level D for the claim that it uniquely explains real market stylized facts, since many ABM variants can reproduce the same statistics; src: [D50-B121], [D50-B45], [D50-B46]). The minority-game framework [D50-B82] offers a complementary agent design: inductive agents choose among 2^m strategies based on recent minority outcomes, and the collective produces volatility clustering and fat tails as emergent properties — a cleaner mapping between agent heterogeneity and market statistics than the ASM (Level B; src: [D50-B82]). The framework's limitation is validation: economic ABMs can match stylized facts without being structurally correct, and no consensus exists on which micro-mechanism is responsible for which stylized fact — the field's central open problem (§12; Level D; src: [D50-B45], [D50-B46]).

### 6.5.5 Ecological ABM: individual-based ecology and the D38 boundary

Individual-based ecological models (IBMs) — the ecological instantiation of ABM — simulate organisms as autonomous agents with explicit energy budgets, life histories, and spatial locations, letting population- and community-level patterns emerge from individual decisions. The framework's strength is mechanistic transparency: unlike differential-equation population models, IBMs can incorporate spatial heterogeneity, individual variation, and behavioral rules that violate mean-field assumptions; their weakness is parameter proliferation — every individual trait is a parameter, and the model's behavior can be exquisitely sensitive to choices that are poorly constrained by data (Level B; src: [D50-B26], [D50-B134]). The boundary ruling places biological detail — foraging theory, life-history evolution, trophic ecology — in D38; D50 treats IBMs as a *methodology* for emergence, not as a theory of ecology (Level B; src: [D50-B134], [D50-B26]). The ODD protocol [D50-B134] is the field's standard documentation format precisely because IBM complexity demands explicit, structured description (Level A for the protocol's existence and adoption; Level C for its sufficiency in ensuring reproducibility; src: [D50-B134]).

### 6.5.6 ODD protocol as standard specification

The ODD protocol [D50-B134] standardizes ABM documentation into three blocks: **Overview** (purpose, entities, state variables, process overview), **Design Concepts** (emergence, adaptation, objectives, learning, prediction, sensing, interaction, stochasticity, collectives, observation), and **Details** (initialization, input data, submodels). The framework's significance is epistemic, not computational: by forcing modelers to declare every design concept explicitly, ODD makes implicit assumptions visible and enables independent replication — the closest the ABM field has to a standardization regime (Level A for the protocol's existence; Level B for its effectiveness in improving reproducibility; src: [D50-B134]). Its limitation is that ODD describes *what* a model does, not *whether* it is correct: a perfectly documented ABM can still be empirically vacuous, and the protocol does not prescribe validation standards — that remains the field's open methodological problem (Level C; src: [D50-B134], [D50-B52]).

## 6.6 Collective-motion and active-matter frameworks

### 6.6.1 Vicsek alignment framework and phase diagram

The Vicsek model [D50-B16] is the minimal framework for collective motion: N self-propelled particles move at constant speed v₀, align their heading to the average direction of neighbors within radius r₀, and add angular noise η; the order parameter φ = |Σe^{iθ_i}|/N measures polarization. Its phase diagram in the (η, ρ) plane shows a disordered phase at high noise/low density and a polar-ordered phase at low noise/high density, separated by a transition that is continuous in d ≥ 2 but with anomalous finite-size scaling — the model's most important theoretical result is that it violates the Mermin–Wagner theorem (which forbids continuous symmetry breaking in 2D equilibrium systems) because self-propulsion drives the system far from equilibrium (Level B; src: [D50-B16], [D50-B50], [D50-B51]). The framework's limitation is that Vicsek is a dry, alignment-only model: real flocks have cohesion, gravity, predation pressure, and anisotropic interactions, so the model is best understood as the Ising-model-equivalent of flocking — the simplest system exhibiting the phenomenon, not a realistic description of any particular animal group (Level B; src: [D50-B16], [D50-B49]).

### 6.6.2 Toner–Tu hydrodynamic framework

The Toner–Tu framework [D50-B51] coarse-grains the Vicsek model (and its generalizations) into hydrodynamic equations for the density ρ(r,t) and velocity v(r,t) fields: a continuity equation ∂_tρ + ∇·(ρv) = 0 and a momentum equation with coefficients λ₁ (convective), λ₂ (pressure-like), λ₃ (self-propulsion/damping) that encode the microscopic alignment and noise. The framework's central prediction — that polar flocks in d ≥ 2 exhibit *true long-range order* (φ → const > 0 as N → ∞) with anomalous number fluctuations ΔN ~ L^α, α < d — was derived analytically and confirmed numerically, establishing flocking as a genuine non-equilibrium phase of matter rather than a finite-size artifact (Level B; src: [D50-B51], [D50-B49], [D50-B50]). The framework's power is universality: any system of self-propelled aligning particles, regardless of microscopic details, should fall into the Toner–Tu universality class with the same hydrodynamic coefficients up to rescaling (Level B; src: [D50-B51]). Its limitation is that the derivation assumes weak noise and smooth fields; strongly nonlinear regimes (dense flocks, disorder, external fields) require extensions that are still under development (Level B; src: [D50-B49]).

### 6.6.3 Active-nematic and polar frameworks: defect-mediated dynamics

Active nematics [D50-B49], [D50-B50] are systems of elongated self-propelled particles (or apolar particles with nematic alignment) that form a liquid-crystal-like phase with orientational but not polar order. The framework's distinctive feature is **topological defects**: ±1/2 disclinations in the nematic director field are not static imperfections but dynamical entities that self-propel, annihilate, and mediate the phase transition — the system's macroscopic behavior is governed by defect density and motion, not by the constituent particles directly (Level B; src: [D50-B49], [D50-B50]). This is a genuinely new theoretical structure with no equilibrium counterpart: in equilibrium nematics defects are pinned by boundaries or impurities, while in active nematics they are motile and their dynamics determine the bulk rheology (Level B; src: [D50-B49]). Experimental realizations include bacterial suspensions, cytoskeletal extracts, and synthetic active colloids; the framework is one of the most active areas of soft-matter physics (Level B; src: [D50-B49], [D50-B50]).

### 6.6.4 MIPS framework: motility-induced phase separation (physics side)

Motility-induced phase separation (MIPS) [D50-B49], [D50-B50] is the framework for how purely repulsive, self-propelled particles phase-separate into dense and dilute regions *without* any attractive interaction — the particles' persistence length creates an effective attraction through collisional slowing. The framework's minimal model is run-and-tumble or active Brownian particles with excluded volume; the phase diagram shows a critical point and binodal/spinodal curves qualitatively similar to equilibrium liquid-vapor coexistence, but with genuinely non-equilibrium features: the dense phase is a dynamic cluster with internal currents, and the interface is stabilized by particle flux rather than surface tension (Level B; src: [D50-B49], [D50-B50]). The framework's significance is that it demonstrates phase separation can be *generated* by activity rather than imposed by interactions — a genuinely new mechanism for self-organization (Level B; src: [D50-B49]). The boundary ruling places biological instantiation — bacterial colonies, cell sorting, tissue mechanics — in D38; D50 treats MIPS as a physical mechanism (Level B; src: [D50-B49]).

### 6.6.5 Run-and-tumble and self-propelled-particle frameworks

The run-and-tumble framework models bacterial motility as alternating straight "runs" at speed v₀ and randomizing "tumbles" at rate α (Poisson); in d dimensions with isotropic reorientation, the long-time effective diffusivity is D_eff ~ v₀²/(d·α) up to O(1) convention factors — the particle performs a persistent random walk with persistence time τ = 1/α (Level B; src: [D50-B50], [D50-B49]). This is the minimal framework for active matter: it contains only self-propulsion and noise, yet generates MIPS, clustering, and anomalous transport when combined with interactions. The active Brownian particle (ABP) framework is the overdamped-Langevin generalization with continuous rotational diffusion; the two frameworks are equivalent at long times but differ in their short-time statistics and response to external fields (Level B; src: [D50-B49], [D50-B50]). The framework's limitation is that it treats the particle as a point with prescribed speed; real swimmers have hydrodynamic interactions, shape anisotropy, and internal energy consumption that can qualitatively modify collective behavior (Level B; src: [D50-B49]).

## 6.7 Pattern-formation frameworks

### 6.7.1 Turing reaction–diffusion framework

The Turing framework [D50-B10] explains spatial pattern formation as a **diffusion-driven instability**: a system of reacting chemicals with local kinetics that are stable in the homogeneous state can become unstable to spatial perturbations when the inhibitor diffuses faster than the activator, because the inhibitor cannot keep up with local activator peaks. The linear stability conditions (§4.5.1, §5.6.1) require D_inhibitor > D_activator, a positive feedback in the activator's self-coupling, and a negative feedback in the inhibitor's self-coupling; the fastest-growing mode k* sets the pattern wavelength λ* = 2π/k* (Level A for the mathematics; Level B for its application to real chemical and biological systems; src: [D50-B10], [D50-B58]). The framework's power is its universality: any activator-inhibitor system satisfying the conditions will produce patterns with wavelengths set by diffusion lengths, independent of the detailed chemistry — which is why Turing's 1952 paper remains the foundational reference for morphogenesis despite its speculative chemical basis (Level B; src: [D50-B10], [D50-B114]).

**Worked example 6.1 (Turing wavelength — real numbers and unit checks).** Consider an activator–inhibitor system whose local kinetics, linearized about the homogeneous steady state, give the Jacobian (units s⁻¹, concentrations nondimensionalized or expressed in units of the steady-state value)

J = [[f_u, f_v],[g_u, g_v]] = [[+1.0, −4.0],[+1.0, −3.0]] s⁻¹,

with diffusion coefficients D_u = 1.0 µm²/s (activator) and D_v = 20.0 µm²/s (inhibitor). The homogeneous state is stable: tr J = −2.0 s⁻¹ < 0 and det J = (1.0)(−3.0) − (−4.0)(1.0) = −3.0 + 4.0 = +1.0 s⁻² > 0 ✓. The Turing conditions: (i) D_v f_u + D_u g_v = 20·1.0 + 1·(−3.0) = +17.0 µm²/s² > 0 ✓; (ii) the discriminant condition (D_v f_u + D_u g_v)² = 289 > 4 D_u D_v det J = 4·1·20·1 = 80 ✓ — both satisfied, so a finite band of wavenumbers is unstable. Numerically maximizing the growth rate σ(k) = largest eigenvalue of J − Dk² over k gives k* ≈ 0.533 µm⁻¹ with σ_max ≈ 0.27 s⁻¹, hence pattern wavelength λ* = 2π/k* ≈ 11.8 µm and growth timescale τ* ≈ 1/σ_max ≈ 3.7 s. **Unit checks:** k has units of inverse length (µm⁻¹) because Dk² must have units of s⁻¹ (µm²/s · µm⁻² = s⁻¹ ✓); λ* is in µm ✓; σ_max in s⁻¹ gives a growth time in seconds ✓; the Jacobian entries carry s⁻¹ because concentrations were nondimensionalized — for dimensional concentrations the entries would be s⁻¹·(concentration units) and the dispersion relation would still close consistently. The honest caveat: the numerical values above are *illustrative* — chosen to satisfy the Turing conditions cleanly — not fitted to any specific chemical system; the procedure (check stability → check Turing inequalities → maximize σ(k)) is the content, and the arithmetic is exact (Level B for the method; Level C for the specific parameter values).

### 6.7.2 Gierer–Meinhardt activator–inhibitor framework

The Gierer–Meinhardt framework [D50-B11] is the canonical *biological* implementation of Turing patterning: an activator u and inhibitor v with nonlinear kinetics ρ_u = ρ_0 u²/v − μ_u u (activator production enhanced by activator, suppressed by inhibitor) and ρ_v = ρ_1 u² − μ_v v (inhibitor production proportional to activator squared). The u²/v nonlinearity produces sharp, localized activator peaks — spots rather than stripes — because the inhibitor suppresses activator everywhere except where u is already high, creating self-reinforcing peaks (Level B; src: [D50-B11], [D50-B57]). The framework's advantage over generic Turing is that it produces *biologically plausible* patterns — digit spacing, hair-follicle spacing, pigmentation stripes — with parameters that can be estimated from developmental biology (Level B; src: [D50-B11], [D50-B114]). Its limitation is that it is one of many possible activator-inhibitor models; the Schnakenberg and Gray–Scott models (§6.7.3) produce different pattern morphologies from similar Turing instabilities, so GM is best understood as a representative member of the class rather than the unique mechanism (Level B; src: [D50-B11], [D50-B56]).

### 6.7.3 Schnakenberg/Gray–Scott frameworks and parameter-space maps

The Schnakenberg framework [D50-B112] uses trimolecular kinetics (∂u/∂t = a − u + u²v + D_u∇²u, ∂v/∂t = b − u²v + D_v∇²v) that produce Turing patterns with parameters (a, b, D ratio) that map onto experimentally accessible chemical concentrations; it is the standard *mathematical* model for Turing pattern formation because its kinetics are simple enough for bifurcation analysis yet rich enough to produce spots, stripes, and mixed states (Level B; src: [D50-B112], [D50-B58]). The Gray–Scott framework [D50-B113] uses a different reaction scheme (U + 2V → 3V autocatalysis, V → P decay) that produces an astonishing diversity of patterns — coral, labyrinth, spots, stripes, pulsating spots, mitosis-like division — as two parameters (feed rate F, kill rate k) are varied, making it the canonical model for *exploring* pattern-forming parameter space rather than modeling any specific system (Level B; src: [D50-B113], [D50-B56]). Both frameworks are Turing-type instabilities; their difference is in the *nonlinear* regime — the patterns that emerge far from onset, where amplitude equations fail and only numerical simulation or weakly nonlinear analysis can proceed (Level B; src: [D50-B58]).

### 6.7.4 Positional-information and French-flag framework

The positional-information framework [D50-B114] (Wolpert's French-flag model) explains cell-fate specification without invoking Turing instabilities: a morphogen gradient provides positional information, cells read their position from the local concentration, and fate is determined by concentration thresholds — the "French flag" analogy of blue-white-red bands along a gradient. The framework's key insight is that *robust* patterning requires the gradient to be self-adjusting — size-invariant scaling where the gradient shape adapts to embryo size — which is an active area of research distinct from Turing mechanisms (Level B; src: [D50-B114]). The two frameworks are complementary, not competing: Turing patterns provide *periodic* spatial organization (spots, stripes), while positional information provides *global* coordinate systems that can then be modulated by local interactions; many real systems use both (Level B; src: [D50-B114], [D50-B10]).

### 6.7.5 BZ/CIMA chemical-pattern frameworks

The Belousov–Zhabotinsky (BZ) framework models the oscillatory chemical reaction that produces spiral waves, target patterns, and chemical turbulence; its mechanism involves a nonlinear feedback loop with an activator (bromous acid) and inhibitor (cerium catalyst), described by the Oregonator model [D50-B108], [D50-B109] (Level B; mechanism detail → D39). The CIMA (chlorite–iodide–malonic acid) framework [D50-B110], [D50-B111] was the first *unambiguous* experimental realization of Turing patterns: a gel reactor with carefully controlled diffusion coefficients produced stationary hexagonal and striped patterns that matched Turing's predictions quantitatively — the landmark experimental confirmation that diffusion-driven instabilities are real, not just mathematical curiosities (Level A for the experimental result; Level B for its interpretation as Turing patterning; src: [D50-B110], [D50-B111]). Both frameworks demonstrate that pattern formation is a genuine physical phenomenon — chemical patterns are self-organized structures sustained far from equilibrium by continuous energy and matter flux — not merely a metaphor for biological morphogenesis (Level B; src: [D50-B110], [D50-B58]).

## 6.8 Game-dynamic and evolutionary frameworks

### 6.8.1 Replicator-dynamics framework: well-mixed populations

The replicator framework [D50-B59], [D50-B60] describes evolution in a well-mixed population where strategies i have frequencies x_i and payoffs f_i(x); the replicator equation ẋ_i = x_i(f_i − f̄) (with f̄ = Σx_jf_j the mean payoff) is the gradient-ascent dynamics on the simplex, equivalent to a Lotka–Volterra system after logarithmic transformation. Its central results: pure strategies are stable iff they are strict Nash equilibria; interior fixed points can be stable (coexistence), unstable (cycles), or center-like (rock-paper-scissors); and the framework's limitation is that it assumes infinite populations, random mixing, and no mutation — all of which fail in real biological and social systems (Level B; src: [D50-B59], [D50-B60]). The framework's power is its generality: any game with a payoff matrix can be analyzed, and the replicator equation is the unique dynamics satisfying certain axioms (payoff monotonicity, invariance under payoff transformation) that make it a natural default (Level B; src: [D50-B60]).

### 6.8.2 Spatial-game framework: lattice games and cooperation emergence

The spatial-game framework [D50-B19] places agents on a lattice or network and restricts interactions to neighbors, letting spatial structure generate evolutionary dynamics impossible in well-mixed populations. The canonical result — Nowak and May's 1992 demonstration that cooperators and defectors can coexist in *spatial chaos* on a 2D lattice — showed that spatial structure alone can sustain cooperation without kin selection, reciprocity, or group selection, because cooperators cluster and defectors at cluster boundaries exploit them less effectively than in well-mixed populations (Level B; src: [D50-B19], [D50-B61]). The framework's generalization — public-goods games on lattices and networks — showed that cooperation is enhanced when agents interact repeatedly with the same neighbors (network reciprocity), and that the topology of the interaction network determines whether cooperation or defection dominates (Level B; src: [D50-B61]). The framework's limitation is that real spatial games have mobile agents, variable neighborhood sizes, and multi-strategy interactions that simple lattice models cannot capture (Level B; src: [D50-B61]).

### 6.8.3 Network-game framework: games on graphs and heterogeneous updating

The network-game framework [D50-B61] generalizes spatial games to arbitrary graph topology: agents occupy nodes, interact along edges, and update strategies by comparing payoffs with neighbors. Its central result — that *heterogeneity in degree* promotes cooperation because high-degree hubs, once cooperative, influence many neighbors and create cooperative clusters that resist invasion — established that network structure is a first-order determinant of evolutionary outcomes, not a perturbation (Level B; src: [D50-B61]). The framework's mathematical tools are the same spectral and generating-function methods as network science (§6.4), but the payoff structure adds a game-theoretic layer: the replicator equation becomes a set of coupled ODEs on the graph, and the stability analysis depends on the graph's spectral properties (Level B; src: [D50-B61], [D50-B60]). Its limitation is that most results are for static networks with fixed topology; coevolutionary models where the network itself changes with strategy success are a frontier area (§10.7; Level D; src: [D50-B61]).

### 6.8.4 ESS framework: evolutionary stability vs convergence stability

The ESS (evolutionarily stable strategy) framework [D50-B18], [D50-B59] formalizes the notion of a strategy that, once common in the population, cannot be invaded by any rare mutant. The mathematical conditions: a strategy x* is an ESS iff it is a Nash equilibrium (x*·f(x*) ≥ x·f(x*) for all x) and, for all x ≠ x*, either x*·f(x*) > x·f(x*) or x*·f(x) > x·f(x) — the second condition ensures that even a small mutant frequency cannot grow (Level A for the definition; Level B for its application; src: [D50-B18], [D50-B59]). The framework's subtlety is the distinction between **evolutionary stability** (cannot be invaded) and **convergence stability** (dynamics move toward it): a strategy can be ESS but not convergence-stable, or vice versa, and the replicator dynamics may converge to a non-ESS equilibrium — a result that complicates the naive "ESS = outcome" identification (Level B; src: [D50-B59], [D50-B60]).

### 6.8.5 Nowak's five rules of cooperation

Nowak's framework [D50-B59] organizes the mechanisms that can sustain cooperation against the temptation to defect into five categories: (i) **kin selection** (Hamilton's rule, rB > C — boundary → D38 for biological detail), (ii) **direct reciprocity** (iterated prisoner's dilemma, tit-for-tat), (iii) **indirect reciprocity** (reputation-based cooperation), (iv) **network reciprocity** (spatial structure, §6.8.2–6.8.3), and (v) **group selection** (between-group competition overcoming within-group defection). The framework's contribution is taxonomic: it shows that cooperation is not a single phenomenon but a family of mechanisms with different conditions, timescales, and evolutionary histories; the five rules are not mutually exclusive and real systems typically use several simultaneously (Level B; src: [D50-B59], [D50-B61]). Its limitation is that the rules are defined for pairwise or small-group interactions; multi-player public-goods games, which are more realistic for human cooperation, require extensions that are still being developed (Level B; src: [D50-B59]).

### 6.8.6 Minority-game framework: inductive agents and market impact

The minority-game framework [D50-B82] models a population of inductive agents who must choose between two actions (e.g., buy/sell) with the minority action winning; each agent has 2^m strategies mapping the last m outcomes to actions, and agents select strategies based on recent virtual payoffs. The framework's phase diagram is controlled by α = 2^m/N: for α > α_c agents are in the "crowded" phase with herding behavior and large fluctuations; for α < α_c they are in the "uncrowded" phase with efficient aggregation of information and small fluctuations — a genuine phase transition in a game-theoretic system (Level B; src: [D50-B82]). The framework's significance is that it produces volatility clustering and fat tails as *emergent* properties of agent heterogeneity and inductive learning, providing a microfoundation for market statistics that GARCH lacks (§5.8.2, §6.5.4) (Level B; src: [D50-B82]). Its limitation is that the minority rule is a caricature of real markets, and the model's parameters (m, N, memory) are not directly measurable — it is best understood as a proof of principle that simple agent rules can generate complex market statistics, not as a calibrated model of any specific market (Level C; src: [D50-B82]).

---

*Installment 6 ends at §6.8.6, completing Part 6 (Ch. 6.1–6.8). Installment 7 covers Part 7 Part A (Ch. 7.1–7.4: SOC, percolation, epidemic, and network-structure phenomena).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        50 — Emergent Physics and Complex Systems
CURRENT DOCUMENT ID:   PHYS-D50
CURRENT PART:          Parts 1–6 complete; Part 7 not yet started
CURRENT CHAPTER:       Ch. 6.4–6.8 (Part 6 Part B, completing Part 6)
COMPLETED SECTIONS:    Part 6 Part B: Ch. 6.4 (network frameworks: ER/
                       configuration model, WS small-world, BA/f fitness/
                       hidden-variable scale-free, temporal networks with
                       time-respecting paths, multilayer/hypergraph with
                       simplicial contagion, community detection modularity/
                       SBM/spectral); Ch. 6.5 (ABM frameworks: Schelling
                       segregation, Sugarscape, epidemic ABM with adaptive
                       behavior, Santa Fe ASM + minority-game agents, ecological
                       IBM with D38 boundary, ODD protocol); Ch. 6.6
                       (collective-motion frameworks: Vicsek alignment +
                       phase diagram + Mermin-Wagner violation, Toner–Tu
                       hydrodynamics with λ1,λ2,λ3, active nematics with ±1/2
                       defects, MIPS physics side, run-and-tumble/ABP);
                       Ch. 6.7 (pattern-formation frameworks: Turing conditions
                       + worked example 6.1, GM activator-inhibitor,
                       Schnakenberg/Gray-Scott parameter maps, positional
                       information/French flag, BZ/CIMA experiments);
                       Ch. 6.8 (game-dynamic frameworks: replicator equation
                       well-mixed, spatial games Nowak-May, network games,
                       ESS vs convergence stability, Nowak's five rules,
                       minority game phase diagram α=2^m/N)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 Part A (Ch. 7.1–7.4: SOC, percolation,
                       epidemic, network-structure phenomena); Part 7 Part B
                       (Ch. 7.5–7.9); Parts 8–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~6,800 this installment; cumulative ~47,600 of 75,000
                       target (~63%)
SOURCES CONSULTED:     Bibliography keys [D50-B06], [D50-B07], [D50-B08],
                       [D50-B10], [D50-B11], [D50-B12], [D50-B13], [D50-B16],
                       [D50-B18], [D50-B19], [D50-B26], [D50-B33], [D50-B34],
                       [D50-B37], [D50-B38], [D50-B44], [D50-B45], [D50-B46],
                       [D50-B47], [D50-B49], [D50-B50], [D50-B51], [D50-B52],
                       [D50-B56], [D50-B57], [D50-B58], [D50-B59], [D50-B60],
                       [D50-B61], [D50-B62], [D50-B82], [D50-B83], [D50-B87],
                       [D50-B88], [D50-B89], [D50-B93], [D50-B108],
                       [D50-B109], [D50-B110], [D50-B111], [D50-B112],
                       [D50-B113], [D50-B114], [D50-B121], [D50-B126],
                       [D50-B128], [D50-B133], [D50-B134]
EQUATIONS DOCUMENTED:  ER giant-component self-consistency S=1−e^{−⟨k⟩S};
                       configuration-model Molloy–Reed criterion ⟨k²⟩=2⟨k⟩;
                       modularity Q = (1/2M)Σ[A_ij−k_ik_j/2M]δ(c_i,c_j);
                       Vicsek order parameter φ=|Σe^{iθ}|/N; Toner–Tu
                       hydrodynamic coefficients λ1,λ2,λ3; active-nematic
                       ±1/2 defects; MIPS effective attraction; run-and-tumble
                       D_eff~v₀²/(dα); Turing dispersion σ(k) and worked
                       example 6.1 (k*=0.533 µm⁻¹, λ*=11.8 µm, σ_max=0.27
                       s⁻¹); GM kinetics ρ_u=ρ_0u²/v−μ_uu, ρ_v=ρ_1u²−μ_vv;
                       Schnakenberg/Gray–Scott kinetics; positional-information
                       French-flag thresholds; replicator ẋ_i=x_i(f_i−f̄);
                       ESS invasion conditions; spatial-game lattice
                       cooperation; network-game spectral analysis; Nowak's
                       five rules taxonomy; minority-game α=2^m/N phase
                       transition
IMPORTANT CONCEPTS ESTABLISHED: network-framework hierarchy (ER ⊂
                       configuration ⊂ hidden-variable; static ⊂ temporal ⊂
                       multilayer ⊂ hypergraph); temporal-network time-
                       respecting paths; simplicial contagion; community-
                       detection method triad (modularity/SBM/spectral);
                       Schelling mild-preference → macro-segregation;
                       Sugarscape resource landscape; epidemic ABM adaptive-
                       behavior channel; Santa Fe ASM endogenous volatility;
                       minority-game market microstructure; ecological IBM
                       parameter proliferation; ODD as epistemic standard;
                       Vicsek Mermin-Wagner violation; Toner–Tu long-range
                       order + anomalous fluctuations; active nematic defect
                       dynamics; MIPS mechanism; run-and-tumble persistence;
                       Turing diffusion-driven instability + worked example;
                       GM spot-forming nonlinearity; Schnakenberg/Gray–Scott
                       parameter-space maps; positional information vs Turing
                       complementarity; CIMA as first experimental Turing
                       pattern; replicator dynamics axioms; spatial chaos;
                       network reciprocity; ESS vs convergence stability;
                       Nowak's five rules; minority-game phase transition
CROSS-REFERENCES CREATED: D26, D38, D39, D42, D49 (boundary rulings per
                       recon §6); D08 for lattice-gas hydrodynamics; D25 for
                       Φ boundary in emergence discussion
UNRESOLVED RESEARCH QUESTIONS: scale-free fitting artifacts (Clauset–
                       Shalizi–Newman) — which real networks are genuinely
                       scale-free; temporal-network non-Markovian dynamics
                       approximation hierarchy; hypergraph empirical datasets
                       sparsity; ABM validation standards beyond ODD;
                       econophysics mechanism identification (which ABM
                       micro-rule produces which stylized fact); Toner–Tu
                       breakdown in dense/disordered regimes; MIPS beyond
                       minimal models; Turing patterns on growing domains;
                       ESS vs convergence-stability reconciliation in finite
                       populations; minority-game empirical calibration
KNOWN ERRORS REQUIRING REVIEW: (1) Inst-01 §2.7.1 SFI proceedings title
                       misremembered — correct title is B123 *Emerging
                       Syntheses in the Sciences of Complex Systems* (1988);
                       left unedited pending audit per S4. (2) Hoshen–Kopelman,
                       Newman–Ziff, and transfer entropy still lack dedicated
                       bibliography keys — flagged as Part-15 additions.
                       (3) Bak–Sneppen original 1993 paper still lacks a
                       dedicated key — Part-15 candidate. (4) Worked example
                       6.1 uses illustrative (not fitted) parameters — flagged
                       in-text as Level C for the specific values; method is
                       Level B. (5) Run-and-tumble D_eff formula has O(1)
                       convention dependence across literature — flagged in
                       §6.6.5. (6) Life glider-logic universality remains
                       Level B. (7) Hoel causal emergence remains Level D
                       for prevalence claims.
EXACT NEXT GENERATION TASK: Write PHYS-D50-Inst-07.md — Part 7 Part A
                       (Ch. 7.1 SOC phenomena: granular piles, forest fires,
                       earthquakes at model level, Barkhausen crackling,
                       solar-flare candidates, neural avalanches; Ch. 7.2
                       percolation phenomena: conductor-insulator composites,
                       porous media, colloids, explosive percolation
                       experiments, epidemic percolation/herd immunity;
                       Ch. 7.3 network phenomena: small-world phenomenology,
                       scale-free structure in citation/web/protein graphs,
                       robustness vs attack, community structure, multilayer
                       infrastructure, temporal reachability; Ch. 7.4 epidemic
                       phenomena: SIS/SIR thresholds, complex contagion,
                       rumor spreading, temporal-network epidemics, cascading
                       failures). Target ~7,500 words per TOC allocation.
```
