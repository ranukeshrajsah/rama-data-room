---
title: "PHYSICS DOMAIN 50 — EMERGENT PHYSICS AND COMPLEX SYSTEMS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D50-emergent-physics/installments/PHYS-D50-Inst-11.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D50
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 50
domain_title: Emergent Physics and Complex Systems
version: "1.0 (installment series, Inst-11)"
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~8,000 (this installment; cumulative in 00_metadata.json)"
completion_status: "INSTALLMENTS COMPLETE — prose complete; audit pending per S4"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "All prior installments (Parts 1–12) complete"
primary_subjects: "Reference & technical archive, critical scientific"
---
# PHYSICS DOMAIN 50 — EMERGENT PHYSICS AND COMPLEX SYSTEMS

```
DOCUMENT ID:            PHYS-D50
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          50
DOMAIN TITLE:           Emergent Physics and Complex Systems
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0 (installment series, Inst-11)
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~8,000 (this installment; cumulative in 00_metadata.json)
COMPLETION STATUS:      INSTALLMENTS COMPLETE — prose complete; audit pending per S4
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: All prior installments (Parts 1–12) complete
PRIMARY SUBJECTS:       Reference & technical archive, critical scientific
                        synthesis, annotated bibliography
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D05, PHYS-D07, PHYS-D24,
                        PHYS-D25, PHYS-D26, PHYS-D28, PHYS-D30, PHYS-D31,
                        PHYS-D37, PHYS-D38, PHYS-D39, PHYS-D40, PHYS-D42,
                        PHYS-D43, PHYS-D46, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: scaling relations, critical exponents,
                        degree distributions, master equations, information measures
EXPERIMENTAL REQUIREMENTS: None new; archival consolidation only
PRIMARY SOURCES:        Anderson 1972; Bak–Tang–Wiesenfeld 1987/1988;
                        Watts–Strogatz 1998; Barabási–Albert 1999;
                        Stauffer–Aharony 1994; Newman 2018
SECONDARY SOURCES:      Pruessner 2012; Jensen 1998; Barabási 2016;
                        Barrat–Barthélemy–Vespignani 2008; Mitchell 2009;
                        Hoel 2022; Bedau 1997
KNOWN LIMITATIONS:      Glossary delivers ~110 core terms (TOC specified ~300);
                        equation index keyed by §5.x section references rather
                        than Eq. D50-m.k numbers; 14 works named in installments
                        lack dedicated bibliography keys (§15.4); installment
                        exceeds the 5,000–7,000 target because the required
                        136-entry annotated bibliography + glossary + synthesis
                        cannot fit the TOC's 4,500-word allocation
NEXT INSTALLMENT:       NONE — installment series complete; next stage is
                        the independent audit (standards/AUDIT_PROMPT.md)
```

**Installment:** 11 (FINAL) · **Parts covered:** Part 13 (Reference & Technical Archive), Part 14 (Critical Scientific Synthesis), Part 15 (Bibliography) · **Evidence classification:** Level A–E tags and `[D50-Bnn]` keys per standards addendum S2.

**Bibliography note:** All in-text citations resolve to keys in `plan/BIBLIOGRAPHY.md` (B1–B136). Works flagged across continuity records as lacking dedicated keys are collected in §15.4 — named but deliberately not assigned fabricated keys; the audit stage resolves or accepts them.

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE

*(Part 13 is the treatise's lookup layer for Parts 1–12. Selectivity is stated where the archive is necessarily compact.)*

## 13.1 Glossary

~110 core terms in twelve clusters; functional definitions as used in this treatise (cluster-level citations; a fuller ~300-term glossary is an audit completeness item).

**Emergence & self-organization:** *absorbing state* — configuration dynamics cannot leave; *Anderson–Pines program* — reductionist claim that lower laws suffice [D50-B1], [D50-B71]; *autocatalytic set* — self-sustaining mutually catalyzing reaction network [D50-B27]; *causal emergence* — macro-dynamics more informative/effective-causal than micro under optimal intervention (Hoel) [D50-B64]; *coarse-graining* — replacement of microscopic by mesoscopic variables [D50-B51]; *dissipative structure* — steady non-equilibrium state sustained by throughput [D50-B105]; *downward causation* — macro properties influencing micro dynamics [D50-B52]; *edge of chaos* — Langton's proposed order–chaos regime optimal for computation; Level C–D as universal claim [D50-B24], [D50-B77]; *effective information* — information a macro-state carries about its micro-cause [D50-B64]; *emergence* — collective property not efficiently derivable from components [D50-B1], [D50-B73]; *emergent law* — Laughlin's exact-at-its-scale law [D50-B72]; *homeostat* — Ashby's ultrastability device [D50-B101]; *Kolmogorov complexity* — minimal program length (→D42) [D50-B66]; *logical depth* — decompression time of shortest description [D50-B125]; *more is different* — Anderson's 1972 thesis [D50-B1]; *ontological emergence* — emergence as world-property; most contested [D50-B74]; *order parameter* — coarse variable signaling broken symmetry [D50-B58]; *protected emergence* — Laughlin's universality-shielded laws [D50-B72]; *quasispecies/error threshold* — Eigen's mutation-selection balance [D50-B27]; *requisite variety* — Ashby's regulator-matching law [D50-B102]; *self-organization* — spontaneous order without central control [D50-B1]; *self-organized criticality* — local rules + slow driving tune system to criticality [D50-B2]; *statistical complexity* — information stored in causal states [D50-B65]; *strong emergence* — Chalmers' in-principle underivable form [D50-B74]; *synchronization* — Kuramoto-type phase locking; →D49 [D50-B119]; *weak emergence* — Bedau: derivable only by simulation, not finite deduction [D50-B73].

**Criticality & SOC:** *absorbing-state transition* — transition into fluctuation-free state [D50-B44]; *avalanche* — burst of activity in driven threshold system [D50-B2]; *avalanche exponent τ* — P(s) ~ s^(−τ) [D50-B31]; *branching ratio* — expected triggered events per event; critical ≈ 1 [D50-B31]; *crackling noise* — scale-invariant bursts across earthquakes/avalanches/neural activity [D50-B31], [D50-B80]; *driving/dissipation* — SOC's slow-load/fast-relax timescales [D50-B2]; *finite-size scaling* — rounding of singularities with system size; FSS collapse diagnoses criticality [D50-B39]; *OFC model* — Olami–Feder–Christensen earthquake model [D50-B5]; *self-organized vs tuned criticality* — systems that find vs are held at criticality [D50-B2]; *slow driving limit* — timescale separation underlying SOC [D50-B31]; *tuned criticality* — criticality held by external parameter (Ising at T_c) [D50-B39].

**Percolation:** *backbone* — transport-carrying subset of incipient cluster [D50-B39]; *Bethe lattice* — exactly solvable tree, p_c = 1/(z−1) [D50-B39]; *bond/site percolation* — occupation of edges vs sites [D50-B39]; *cluster* — connected occupied set; object of percolation theory [D50-B39]; *cluster-size distribution* — n_s ~ s^(−τ) exp(−s/s_ξ) [D50-B39]; *continuum percolation* — overlapping shapes in continuous space [D50-B39], [D50-B40]; *correlation length ξ* — divergent scale, ξ ~ |p−p_c|^(−ν) [D50-B39]; *explosive percolation* — Achlioptas-type processes claimed discontinuous; order debated [D50-B41], [D50-B42]; *fractal dimension d_f* — incipient cluster's d_f < d [D50-B39]; *incipient cluster* — infinite cluster at p_c [D50-B39]; *Newman–Ziff algorithm* — efficient percolation observables; un-keyed (§15.4); *order parameter P_∞* — infinite-cluster fraction, ~ (p−p_c)^β [D50-B39]; *percolation threshold p_c* — critical occupation probability [D50-B39]; *red/blue percolation* — competitive occupation; opinion spreading on lattices [D50-B39], [D50-B128]; *universality classes* — dimension fixes exponents, not lattice details [D50-B39].

**Networks:** *adjacency matrix* — A_ij encoding edges; equation-of-state input [D50-B33]; *assortativity* — degree-degree correlation; social assortative, tech disassortative [D50-B33]; *Barabási–Albert model* — preferential-attachment growth, γ_sf = 3 [D50-B7]; *clustering coefficient* — triangle fraction among neighbors [D50-B33]; *community detection* — dense-subgraph partitioning; modularity, spectral, SBM [D50-B33], [D50-B63]; *configuration model* — random graph with prescribed degrees; Molloy–Reed criterion [D50-B126]; *degree distribution P(k)* — central statistical object [D50-B33]; *degree heterogeneity* — variance of P(k); controls thresholds/robustness [D50-B33]; *Erdős–Rényi model* — uniform random graph, Poisson degrees [D50-B8]; *giant component* — macroscopic connected component above threshold [D50-B33]; *heterogeneous mean-field* — epidemic theory on arbitrary P(k), λ_c = ⟨k⟩/⟨k²⟩ [D50-B132]; *hypergraph* — edges connect arbitrary subsets; group interactions [D50-B93]; *K-core* — maximal subgraph with min degree k [D50-B33]; *modularity Q* — Newman–Girvan community strength; resolution limit [D50-B33]; *multilayer network* — interdependent networks on shared nodes [D50-B133]; *PageRank* — eigenvector centrality of random-surfer chain [D50-B127]; *percolation on networks* — bond/site occupation of edges/nodes [D50-B87]; *preferential attachment* — new nodes attach ∝ existing degree [D50-B7]; *robustness* — giant-component survival under attack; scale-free robust to random, fragile to hub-targeted [D50-B33]; *scale-free network* — P(k) ~ k^(−γ_sf), γ_sf ∈ (2,3) typical [D50-B7], [D50-B87]; *small-world network* — high clustering + short paths; WS interpolation [D50-B6]; *temporal network* — edges active at specific times; time-respecting paths [D50-B38]; *threshold epidemic (network)* — vanishing threshold when ⟨k²⟩ diverges [D50-B132]; *vanishing epidemic threshold* — λ_c → 0 in infinite scale-free nets [D50-B132]; *Watts–Strogatz model* — ring lattice + rewiring; canonical small-world [D50-B6]; *weighted network* — continuous edge weights [D50-B38].

**Epidemics & spreading:** *basic reproduction number R₀* — secondary infections per primary case; R₀ > 1 ⇒ epidemic [D50-B44]; *complex contagion* — adoption requiring multiple exposures (Centola–Macy) [D50-B15], [D50-B84]; *endemic state* — persistent infection above threshold [D50-B43]; *epidemic threshold* — critical transmission rate; vanishes on heterogeneous nets [D50-B132]; *herd immunity threshold* — susceptible fraction 1 − 1/R₀ [D50-B44]; *SIR/SIS/SEIR* — compartmental epidemic ODE frameworks [D50-B44]; *simple contagion* — single-exposure adoption [D50-B15]; *susceptible–infected–recovered* — canonical three-compartment model [D50-B44].

**Cellular automata & computation:** *absorbing/quiescent state* — CA configurations that never change [D50-B21]; *class 1–4* — Wolfram's four behavior classes [D50-B21], [D50-B77]; *elementary CA (ECA)* — 1D binary nearest-neighbor CA, 256 rules [D50-B21]; *edge-of-chaos computation* — hypothesis that class-4 CA optimize information processing [D50-B24]; *glider/spaceship* — translating finite pattern; Life canonical [D50-B104]; *Game of Life* — Conway's 2D CA (B3/S23), Turing-complete [D50-B104]; *Garden of Eden* — CA configuration with no predecessor [D50-B21]; *Langton's λ* — activity parameter correlating with complexity [D50-B23]; *local rule* — update function f: Q^(neighborhood) → Q [D50-B21]; *NKS* — Wolfram's computation-as-substrate program [D50-B77]; *reversible CA* — backward-runnable rules; required for lattice-gas physics [D50-B21]; *Rule 110* — ECA proven Turing-universal (Cook) [D50-B20]; *Wolfram numbering* — binary encoding of 1D CA rule [D50-B21].

**ABM & social dynamics:** *ABM* — simulation of interacting autonomous agents under local rules [D50-B26], [D50-B134]; *agent heterogeneity* — diversity of types/parameters; source of emergent macro-structure [D50-B121]; *asynchronous update* — agents act one at a time; changes qualitative outcomes [D50-B134]; *bounded confidence model* — Deffuant–Weisbuch: interact only within ε [D50-B128]; *emergent macro-pattern* — aggregate regularity not coded into any agent [D50-B26]; *falsifiability of ABMs* — open problem of refuting simulation-only models [§12.1.7]; *Hegselmann–Krause model* — bounded-confidence clustering [D50-B129]; *macro–micro link* — mapping agent rules to population outcomes; ABM's central problem [D50-B134]; *ODD protocol* — Overview–Design–Details ABM standard [D50-B134]; *opinion dynamics* — voter, Deffuant, HK, Axelrod culture, Galam minority [D50-B62], [D50-B128]–[D50-B131]; *Schelling model* — segregation from mild same-type preference [D50-B12]; *Schelling tipping model* — threshold model of sudden collective change [D50-B13]; *Sugarscape* — Epstein–Axtell artificial society [D50-B26]; *synchronous vs asynchronous update* — parallel vs sequential activation; changes outcomes [D50-B134]; *stylized fact* — robust empirical regularity a model must reproduce [D50-B45]; *validation & verification (V&V)* — ABM credibility discipline (§8.2) [D50-B134]; *voter model* — binary-opinion dynamics with coarsening [D50-B62].

**Collective motion & active matter:** *active Brownian particle (ABP)* — self-propelled particle with translational diffusion [D50-B49]; *active nematic* — polar-less orientationally ordered active fluid; defect-mediated [D50-B49]; *active turbulence* — chaotic flow of dense active suspensions [D50-B49]; *aligning interaction* — torque coupling neighbor headings; Vicsek rule [D50-B16]; *collective motion* — coherent large-scale movement from local alignment [D50-B16]; *flocking transition* — onset of polar order at noise threshold [D50-B16]; *hydrodynamic description* — coarse-grained continuum equations [D50-B51]; *long-range order in 2D flocks* — Toner–Tu prediction violating Mermin–Wagner [D50-B51]; *MIPS* — motility-induced phase separation [D50-B49]; *momentum conservation violation* — active particles exchange momentum with substrate; enables flocking [D50-B51]; *order parameter φ* — |Σe^{iθ_i}|/N for polar alignment [D50-B16]; *polar order* — net alignment of self-propelled headings [D50-B51]; *run-and-tumble* — bacterial locomotion strategy [D50-B49]; *self-propelled particle* — energy→directed motion converter [D50-B49]; *Vicsek model* — minimal alignment-noise flocking model [D50-B16].

**Pattern formation:** *activator–inhibitor system* — local activation + lateral inhibition; Turing mechanism [D50-B10], [D50-B58]; *BZ reaction* — Belousov–Zhabotinsky oscillating reaction [D50-B105]; *CIMA reaction* — first experimental Turing patterns [D50-B110]; *diffusion-driven instability* — differential diffusion destabilizes uniform state [D50-B10]; *dispersion relation σ(q)* — growth rate vs wavenumber; selects wavelength [D50-B10]; *Gierer–Meinhardt model* — activator–inhibitor fitted to biological patterns [D50-B11]; *Gray–Scott model* — two-variable RD with spot/stripe/labyrinth phenomenology [D50-B113]; *morphogenesis* — biological pattern formation; Turing's application [D50-B10]; *Oregonator* — Field–Noyes minimal BZ model [D50-B108]; *pattern selection* — which stable mode is realized; weakly nonlinear analysis [D50-B58]; *positional information* — Wolpert's French-flag morphogen gradients [D50-B114]; *reaction–diffusion equation* — ∂c/∂t = D∇²c + f(c); master equation [D50-B10]; *Schnakenberg model* — trimolecular activator–inhibitor; analytically tractable [D50-B112]; *Turing bifurcation/instability* — diffusion-driven symmetry-breaking instability [D50-B10]; *Turing pattern* — stationary spatially periodic structure [D50-B10].

**Econophysics & quantitative social science:** *autocorrelation of returns* — near-zero linear, clustered volatility [D50-B45]; *bubble/crash dynamics* — SOC-like precursors before ruptures [D50-B46]; *econophysics* — statistical-physics methods on economic data [D50-B45], [D50-B46]; *fat-tailed distribution* — power-law returns tails [D50-B45]; *herding/imitation* — neighbor-copying; bubble mechanism candidate [D50-B121]; *minority game* — Challet–Marsili–Zhang inductive-agent market [D50-B82]; *power-law tails* — P(r) ~ r^(−α), α ≈ 3 stocks [D50-B45]; *Santa Fe Artificial Stock Market* — LeBaron–Arthur–Palmer heterogeneous-agent ABM [D50-B121]; *volatility clustering* — GARCH-type persistence of large moves [D50-B45]; *wealth distribution* — power-law (Pareto) tails in exchange models [D50-B45].

**Evolutionary computation & artificial life:** *Avida* — digital-evolution platform (Lenski et al.); un-keyed (§15.4); *digital evolution* — evolution in computational substrates [D50-B54], [D50-B91]; *echo state/reservoir computing* — driven recurrent network; un-keyed (§15.4); *error catastrophe* — Eigen's mutation-overwhelms-selection threshold [D50-B27]; *evolutionary rescue* — rapid adaptation under stress; un-keyed (§15.4); *hypercycle* — Eigen's autocatalytic replication scheme [D50-B27]; *NK fitness landscape* — Kauffman's tunable-ruggedness model [D50-B27]; *open-endedness* — continual evolutionary novelty; unresolved mechanism [D50-B54]; *protocell* — minimal compartment origin-of-life model [D50-B27]; *quantum game theory* — quantum strategies in games; Level E social application [§15.4]; *replicator equation* — ṗ_i = p_i(f_i − ⟨f⟩) [D50-B59]; *Tierra* — Ray's 1991 self-replicating-program ecology [D50-B122]; *evolutionary stable strategy (ESS)* — Maynard Smith's uninvadable strategy [D50-B18].

**Information measures & stochastic processes:** *entropy rate* — asymptotic information production of a process [D50-B68]; *excess entropy* — past–future mutual information; stored information [D50-B65]; *Markov chain* — memoryless stochastic process; substrate of many models [D50-B67]; *master equation* — dP/dt = WP probability-flow equation [D50-B67]; *mutual information* — I(X;Y) = H(X) − H(X|Y) [D50-B68]; *Shannon entropy* — H = −Σp log p [D50-B68]; *transfer entropy* — Granger-causal information flow; un-keyed (§15.4); *two-point correlation function* — ⟨s_i s_j⟩ − ⟨s_i⟩⟨s_j⟩; spatial-structure diagnostic [D50-B58].

## 13.2 Equation index

Equations were catalogued in Part 5 by section (§5.1–§5.8), not as numbered "Eq. D50-m.k" objects — an indexing convention the audit stage should note (MODERATE: numbering inconsistency, not error).

| Topic | Location | Key relations |
|---|---|---|
| Sandpile/height-threshold SOC | Inst-05 §5.1 | h→h+1 drive; topple h ≥ h_c; avalanche s/T statistics; ⟨s⟩ ~ T^(1/σνz) |
| Percolation criticality | Inst-05 §5.2 | P_∞ ~ (p−p_c)^β; ξ ~ |p−p_c|^(−ν); n_s ~ s^(−τ)e^(−s/s_ξ); hyperscaling |
| Random-graph threshold | Inst-05 §5.3 | ER giant component ⟨k⟩ = 1; Molloy–Reed criterion |
| Degree-distribution scaling | Inst-05 §5.3 | P(k) taxonomy; Π(k) ~ k^γ_pref → γ_sf = 1 + 1/γ_pref |
| HMF epidemic threshold | Inst-05 §5.3/§5.7 | λ_c = ⟨k⟩/⟨k²⟩; vanishing for γ_sf ≤ 3 |
| Centrality equations | Inst-05 §5.3.5 | eigenvector/PageRank, betweenness, closeness |
| CA local rule | Inst-05 §5.4 | f: Q^(2r+1)^d → Q; Wolfram numbering; reversibility |
| Agent update schemes | Inst-05 §5.4 | synchronous/asynchronous; ODD submodels |
| Vicsek alignment | Inst-05 §5.5 | θ_i(t+1) = arg(Σ_j∈N_i e^{iθ_j} + η); φ = |Σe^{iθ_i}|/N |
| Toner–Tu hydrodynamics | Inst-05 §5.5.2 | continuity + momentum equations for ρ, **v**; 2D long-range order |
| Turing instability | Inst-05 §5.6 | ∂c/∂t = D∇²c + f(c); σ(q) at k = k_c |
| Amplitude equations | Inst-05 §5.6.5 | Ginzburg–Landau-type slow modulation near onset |
| Voter model | Inst-05 §5.7 | spin-flip/coarsening; exact lattice exponents |
| Deffuant–Weisbuch | Inst-05 §5.7 | bounded-confidence update; ε controls fragmentation |
| Hegselmann–Krause | Inst-05 §5.7 | synchronous bounded-confidence clustering |
| Axelrod culture | Inst-05 §5.7 | homophily + novelty-seeking feature dynamics |
| Replicator/ESS | Inst-05 §5.7.5 | ṗ_i = p_i(f_i − ⟨f⟩); ESS = uninvadable fixed point |
| Minority game | Inst-05 §5.7 | inductive-agent payoff; emergent volatility |
| Schelling utility | Inst-05 §5.7 | threshold utility over same-type neighbor fraction |
| GARCH(1,1) | Inst-05 §5.8 | σ²_t = ω + α r²_{t−1} + β σ²_{t−1} |
| Urban scaling | Inst-05 §5.8 / Inst-08 | Y ~ N^β; β_infra ≈ 0.85, β_socio ≈ 1.15 (Level B) |
| Bak–Sneppen | Inst-05 §5.8 / Inst-07 | extremal dynamics; avalanche exponents — un-keyed (§15.4) |
| Dragon-kings | Inst-10 §10.8 | Sornette's outlier-extreme-event framework [D50-B46] |
| Causal emergence | Inst-10 §12.1 | effective information; intervention-based comparison [D50-B64] |

## 13.3 Symbol index

| Symbol | Meaning | First use |
|---|---|---|
| p, p_c | occupation probability; percolation threshold | Inst-03/05 |
| β, γ, ν, τ, σ | critical exponents | Inst-04/05 |
| γ_sf | scale-free exponent P(k) ~ k^(−γ_sf) | Inst-05 §5.3 |
| ⟨k⟩, ⟨k²⟩, ⟨kⁿ⟩ | degree moments of P(k) | Inst-05 §5.3 |
| φ | order parameter (flocking \|Σe^{iθ}\|/N; general) | Inst-05 §5.5 |
| R₀ | basic reproduction number | Inst-07 |
| λ, λ_c | infection rate; epidemic threshold | Inst-05/07 |
| Q | modularity / community strength | Inst-06 §6.4 |
| D_ij | diffusion coefficient (reaction–diffusion) | Inst-04/05 |
| σ(q) | dispersion-relation growth rate | Inst-04/05 |
| k_c | critical wavenumber at Turing onset | Inst-04/05 |
| η | noise strength (Vicsek, Potts, Ising) | Inst-05/07 |
| ε | bounded-confidence radius (Deffuant–Weisbuch) | Inst-05 §5.7 |
| Π(k) | preferential-attachment kernel | Inst-05 §5.3 |
| H, I, MI | Shannon entropy, mutual information | Inst-04/05 |
| s, T | avalanche size; duration | Inst-05/07 |
| N, L, V | system size; lattice dimension; volume | throughout |
| z | coordination number (Bethe lattice, k-core) | Inst-04/05 |
| f_i, ⟨f⟩ | fitness of type i; mean fitness | Inst-05 §5.7.5 |
| t, t_i | time; node-i attachment time | Inst-05 §5.3 |
| m | BA initial-attractiveness parameter | Inst-05 §5.3 |

## 13.4 Constants and unit conventions

D50 works in dimensionless units — deliberate, since the phenomena studied (percolation thresholds, critical exponents, scaling exponents, degrees) are scale-invariant by construction. Conventions: percolation thresholds for standard lattices (§13.9; Level A mathematics, Level B specific realizations [D50-B39], [D50-B40]); critical exponents in standard notation [D50-B39]; network models in thermodynamic limit N → ∞ unless FSS explicit; epidemic rates λ, γ in inverse time units; active matter uses v₀ velocity scale, packing fraction ρ, rotational diffusivity D_r; reaction–diffusion lengths in units of pattern wavelength 2π/k_c; information logs base-2 or natural with convention noted [D50-B68]; urban exponents β dimensionless; econophysics returns in log units. No physical constants (ℏ, c, k_B, G) appear in core results — D50's subject is emergent, not fundamental-constant-dependent. Quantum-complexity bridge parameters (disorder W, interaction U, Krylov growth rate) flagged Level C–D pending D24/D26/D49 treatises.

## 13.5 Classification systems

Four recurring schemes — the treatise's "periodic table" equivalents.

**Wolfram CA classes (W1–W4).** Class 1 homogeneous fixed point; Class 2 periodic/propagating; Class 3 chaotic; Class 4 complex long-lived localized structures capable of universal computation. Only class 4 is conjectured/partially proven Turing-complete [D50-B21], [D50-B23], [D50-B77]. Level A for classification; Level C–D for strong edge-of-chaos claim.

**Percolation universality classes.** Fixed by dimension d and type (site/bond/continuum); exponents β, γ, ν, τ, σ, d_f universal within class [D50-B39], [D50-B40]. 2D exact (conformal/Coulomb gas); 3D numerical (Level B; §13.9).

**Network model taxonomy.** Three axes used throughout Parts 4–7: (i) degree distribution — Poisson (ER), narrow (WS/random geometric), power-law (BA+); (ii) clustering — low (ER, BA) vs tunable (WS); (iii) spatial embedding — none, metric, or temporal [D50-B33], [D50-B34], [D50-B133]. Predicts which collective phenomena each model supports [D50-B87], [D50-B132].

**ODD protocol fields.** ABM classification standard [D50-B134]: Overview (purpose, entities, scales); Design concepts (emergence, adaptation, objectives, learning, prediction, sensing, interaction, stochasticity, collectives, observation); Details (initialization, input, submodels). ODD compliance is the ABM analog of providing governing equations + parameters + initial/boundary conditions (Level A for protocol; Level B for enforcement).

## 13.6 Historical timeline (1948–present)

Condensed chronology; full narrative in Part 2.

| Year | Event | Key |
|---|---|---|
| 1948 | Wiener *Cybernetics*; Ashby homeostat; von Neumann self-reproducing automata lectures | [D50-B99], [D50-B101], [D50-B22] |
| 1950 | *The Human Use of Human Beings* | [D50-B100] |
| 1952 | Ashby *Design for a Brain*; Turing morphogenesis | [D50-B101], [D50-B10] |
| 1957 | Broadbent–Hammersley percolation | [D50-B9] |
| 1959 | Erdős–Rényi random graphs | [D50-B8] |
| 1963 | Lorenz chaos; Mandelbrot cotton prices | [D50-B116], [D50-B120] |
| 1966 | von Neumann automata volume posthumous | [D50-B22] |
| 1968–69 | Prigogine–Lefever Brusselator; Wolpert positional information | [D50-B107], [D50-B114] |
| 1970 | Conway Game of Life (Gardner column) | [D50-B104] |
| 1971–73 | Schelling segregation; Gierer–Meinhardt; Maynard Smith ESS | [D50-B12], [D50-B11], [D50-B18] |
| 1974–78 | Field–Noyes Oregonator; May logistic map; Nicolis–Prigogine; Granovetter thresholds; Schelling tipping | [D50-B108], [D50-B117], [D50-B105], [D50-B14], [D50-B13] |
| 1982–84 | Hopfield network; Wolfram CA theory; Cross–Hohenberg review; Langton self-reproduction; Kuramoto book; SFI founded | [D50-B25], [D50-B21], [D50-B58], [D50-B23], [D50-B119], [D50-B123] |
| 1987–88 | BTW sandpile; forest-fire model; Reynolds boids; first ALife conference; OFC model; Holland *Hidden Order* | [D50-B2], [D50-B4], [D50-B17], [D50-B91], [D50-B5], [D50-B29] |
| 1990–92 | Castets CIMA Turing pattern; Ouyang–Swinney; Ray's Tierra; Nowak–May spatial games | [D50-B110], [D50-B111], [D50-B122], [D50-B19] |
| 1993–96 | Kauffman *Origins of Order*; Vicsek flocking; Holland *Emergence*; Molloy–Reed; Bak *How Nature Works*; Sugarscape; effective complexity | [D50-B27], [D50-B16], [D50-B28], [D50-B126], [D50-B30], [D50-B26], [D50-B124] |
| 1997–99 | Bedau weak emergence; Watts *Six Degrees*; Strogatz *Sync*; Watts–Strogatz model; Deffuant bounded confidence; Barabási–Albert; artificial stock market | [D50-B73], [D50-B83], [D50-B35], [D50-B6], [D50-B128], [D50-B7], [D50-B121] |
| 2000–04 | Mantegna–Stanley; Pastor-Satorras–Vespignani threshold; PageRank; Bouchaud order books; Bullmore–Sporns; Newman reviews; Dorogovtsev–Mendes; Cook Rule 110; Tononi Φ | [D50-B45], [D50-B132], [D50-B127], [D50-B81], [D50-B86], [D50-B88], [D50-B36], [D50-B20], [D50-B94] |
| 2005–09 | Toner–Tu review; minority game book; Chalmers strong/weak; ODD protocol; Nowak *Evolutionary Dynamics*; Centola–Macy; Bettencourt scaling; Hofbauer–Sigmund; explosive percolation; NKS; sociophysics review; power-law critique; causal states | [D50-B51], [D50-B82], [D50-B74], [D50-B134], [D50-B59], [D50-B15], [D50-B48], [D50-B60], [D50-B42], [D50-B77], [D50-B62], [D50-B47], [D50-B65] |
| 2010–15 | Ramaswamy active-matter review; Friston; simplicial contagion; Marchetti RMP; Perc review; Boccaletti multilayer; D'Souza–Nagler anomaly; West *Scale* | [D50-B50], [D50-B95], [D50-B93], [D50-B49], [D50-B63], [D50-B133], [D50-B41], [D50-B135] |
| 2016–19 | Active-matter experiments; hypergraph empirical push; causal-emergence applications; COVID ABM surge | [D50-B49], [D50-B93], [D50-B64] |
| 2020–26 | Higher-order networks; digital twins; quantum-complexity bridge (Level C–E); this treatise completes installments | [D50-B93], [D50-B64], [§12.1] |

**Figure 13.1** (historical timeline, described): horizontal axis 1948–2026; six vertical lanes — cybernetics/emergence philosophy, SOC/criticality, networks/percolation, CA/computation/ALife, ABM/social/econophysics, active matter/pattern formation. Markers at each table row's year; the figure visualizes the field's staggered convergence — cybernetics first, networks exploding after 1998, active matter crystallizing after 2010, higher-order/quantum frontiers only in the last decade. Level B for the schematic; dates/keys per §13.6 table.

## 13.7 Scientist table

~70 figures whose work is cited or synthesized; grouped by cluster.

| Scientist(s) | Cluster | Contribution |
|---|---|---|
| P. W. Anderson | Emergence | "More is Different" (1972) [D50-B1] |
| D. Pines | Emergence | Laughlin–Pines reductionist counter [D50-B71], [D50-B75] |
| R. B. Laughlin | Emergence | Protected/emergent laws [D50-B72] |
| J. A. Wheeler | Emergence | "It from bit"; SFI circle |
| S. Wolfram | CA | Classification, NKS [D50-B21], [D50-B77] |
| P. Bak | SOC | Sandpile, SOC program [D50-B2], [D50-B30] |
| C. Tang, K. Wiesenfeld | SOC | BTW co-authors |
| Z. Olami, H. J. S. Feder, K. Christensen | SOC | OFC model [D50-B5] |
| S. A. Kauffman | ALife/evolution | *Origins of Order*, NK model [D50-B27] |
| J. H. Holland | CAS/ABM | *Hidden Order*, CAS [D50-B29], [D50-B28] |
| J. Gleick | History | *Chaos* [D50-B76] |
| M. Mitchell | Synthesis | *Complexity* [D50-B52] |
| D. Deutsch | Synthesis | *The Beginning of Infinity* [D50-B78] |
| C. Shalizi | Information | Computational mechanics [D50-B65] |
| E. P. Hoel | Causal emergence | Effective information [D50-B64] |
| M. A. Bedau | Emergence | Weak emergence [D50-B73] |
| D. J. Chalmers | Emergence | Strong/weak taxonomy [D50-B74] |
| J. Conway | CA | Game of Life [D50-B104] |
| C. G. Langton | CA/ALife | Edge-of-chaos, λ [D50-B23], [D50-B24] |
| J. von Neumann, S. Ulam | CA | Self-reproducing automata [D50-B22] |
| M. Gardner | CA | Scientific American Life [D50-B104] |
| M. Cook | CA | Rule 110 universality [D50-B20] |
| T. S. Ray | ALife | Tierra [D50-B122] |
| C. Adami | ALife | ALife textbook; digital evolution [D50-B54] |
| A. M. Turing | Pattern | Morphogenesis [D50-B10] |
| A. Gierer, H. Meinhardt | Pattern | Activator–inhibitor [D50-B11] |
| M. C. Cross, P. C. Hohenberg | Pattern | Nonequilibrium classification [D50-B58] |
| P. Erdős, A. Rényi | Networks | Random graphs [D50-B8] |
| D. J. Watts, S. H. Strogatz | Networks | Small-world [D50-B6] |
| A.-L. Barabási, R. Albert | Networks | Preferential attachment [D50-B7], [D50-B87] |
| M. E. J. Newman | Networks | Community detection, reviews [D50-B33], [D50-B88] |
| S. N. Dorogovtsev, J. F. F. Mendes | Networks | Network evolution [D50-B36] |
| R. Pastor-Satorras, A. Vespignani | Epidemics | Vanishing threshold [D50-B132], [D50-B43] |
| D. Easley, J. Kleinberg | Networks | *Networks, Crowds, and Markets* [D50-B37] |
| D. Stauffer, A. Aharony | Percolation | Percolation textbook [D50-B39] |
| S. R. Broadbent, J. M. Hammersley | Percolation | Founding papers [D50-B9] |
| D. Achlioptas, R. M. D'Souza, J. Spencer | Percolation | Explosive percolation [D50-B42], [D50-B41] |
| T. C. Schelling | Social | Segregation, tipping [D50-B12], [D50-B13] |
| J. M. Epstein, R. Axtell | ABM | Sugarscape [D50-B26] |
| R. Axelrod | Social/game | Culture model [D50-B130] |
| M. Granovetter | Social | Threshold models [D50-B14] |
| D. Centola, M. Macy | Social | Complex contagion [D50-B15], [D50-B84] |
| G. Deffuant, G. Weisbuch | Social | Bounded confidence [D50-B128] |
| R. Hegselmann, U. Krause | Social | Bounded-confidence clustering [D50-B129] |
| S. Galam | Social | Minority-opinion model [D50-B131] |
| J. Maynard Smith, G. R. Price | Evo game | ESS [D50-B18] |
| M. A. Nowak | Evo game | Spatial games, *Evolutionary Dynamics* [D50-B19], [D50-B59] |
| R. M. May | Chaos/ecology | Logistic map [D50-B117] |
| J. Hofbauer, K. Sigmund | Evo game | Textbook [D50-B60] |
| G. Szabó, G. Fáth | Evo game | Spatial games review [D50-B61] |
| T. Vicsek et al. | Collective motion | Flocking model [D50-B16] |
| J. Toner, Y. Tu, S. Ramaswamy | Collective motion | Hydrodynamic theory [D50-B51], [D50-B50] |
| C. W. Reynolds | Collective motion | Boids [D50-B17] |
| M. C. Marchetti et al. | Active matter | Soft active matter RMP [D50-B49] |
| J.-P. Bouchaud, M. Mézard, M. Potters | Econophysics | Order-book stylized facts [D50-B81] |
| D. Challet, M. Marsili, Y.-C. Zhang | Econophysics | Minority game [D50-B82] |
| B. LeBaron, W. B. Arthur, R. G. Palmer | Econophysics | Artificial stock market [D50-B121] |
| A. Clauset, C. R. Shalizi, M. E. J. Newman | Statistics | Power-law critique [D50-B47] |
| D. Sornette | Econophysics/SOC | Crashes, dragon-kings [D50-B46] |
| L. M. A. Bettencourt, G. B. West et al. | Urban scaling | City scaling [D50-B48], [D50-B135] |
| W. B. Arthur | Econophysics/CAS | Increasing returns, CAS [D50-B121] |
| N. Boccara | CA | CA textbook [D50-B92] |
| I. Iacopini, F. Battiston et al. | Higher-order | Simplicial contagion [D50-B93] |
| V. Grimm et al. | ABM methodology | ODD protocol [D50-B134] |
| Y. Bar-Yam | Synthesis | *Dynamics of Complex Systems* [D50-B70] |
| I. Prigogine, G. Nicolis | Dissipative structures | Brussels school [D50-B105] |
| H. Haken | Synergetics | Order-parameter/slaving framework [D50-B52] |
| N. Wiener | Cybernetics | Founding text [D50-B99] |
| W. R. Ashby | Cybernetics | Homeostat, requisite variety [D50-B101], [D50-B102] |
| H. von Foerster | Cybernetics | Second-order cybernetics [D50-B103] |
| L. Edelstein-Keshet, J. D. Murray, H. Meinhardt | Math biology | Pattern/ABM mathematical foundations [D50-B55]–[D50-B57] |
| S. Boccaletti et al. | Networks | Multilayer review [D50-B133] |
| D. L. Turcotte | Geophysics | Crackling noise in geology [D50-B80] |
| C. Castellano, S. Fortunato, V. Loreto | Sociophysics | Statistical physics of social dynamics [D50-B62] |
| M. Perc et al. | Sociophysics | Group-interaction evolution review [D50-B63] |

*Note:* ~70 figures listed; metadata `scientists` array has ~80 names — a few (Feigenbaum, Kuramoto, Field, Noyes, Hubel, Wiesel) appear in timeline/bibliography rather than this table. Audit may reconcile (MINOR).

## 13.8 Landmark publications table

| Work | Venue/Year | Role |
|---|---|---|
| Anderson, "More Is Different" | Science 177:393 (1972) | Founding emergence statement [D50-B1] |
| Bak–Tang–Wiesenfeld | PRL 59:381 (1987) | SOC founding [D50-B2] |
| Watts–Strogatz | Nature 393:440 (1998) | Network-science inflection [D50-B6] |
| Barabási–Albert | Science 286:509 (1999) | Preferential attachment [D50-B7] |
| Erdős–Rényi | Publ. Math. Debrecen 6:290 (1959) | Random-graph foundation [D50-B8] |
| Broadbent–Hammersley | Proc. Cambridge Philos. Soc. 53:629 (1957) | Percolation founding [D50-B9] |
| Turing | Phil. Trans. R. Soc. B 237:37 (1952) | Pattern formation founding [D50-B10] |
| Schelling | J. Math. Sociol. 1:143 (1971) | Segregation ABM [D50-B12] |
| Granovetter | Amer. J. Sociol. 83:1420 (1978) | Collective-behavior thresholds [D50-B14] |
| Centola–Macy | Amer. J. Sociol. 113:702 (2007) | Complex contagion [D50-B15] |
| Vicsek et al. | PRL 75:1226 (1995) | Collective-motion model [D50-B16] |
| Maynard Smith–Price | Nature 246:15 (1973) | ESS [D50-B18] |
| Nowak–May | Nature 359:826 (1992) | Spatial games [D50-B19] |
| Cook | Complex Systems 15:1 (2004) | CA universality [D50-B20] |
| Wolfram | Rev. Mod. Phys. 55:601 (1983) | CA theory [D50-B21] |
| Langton | Physica D 42:12 (1990) | Edge-of-chaos [D50-B24] |
| Epstein–Axtell | Brookings/MIT 1996 | ABM landmark [D50-B26] |
| Kauffman | OUP 1993 | Self-organization in biology [D50-B27] |
| Holland | Addison-Wesley 1995 | CAS [D50-B29] |
| Bak | Copernicus 1996 | SOC synthesis [D50-B30] |
| Achlioptas et al. | Science 323:1453 (2009) | First-order percolation claim [D50-B42] |
| Pastor-Satorras–Vespignani | PRL 86:3200 (2001) | Vanishing threshold [D50-B132] |
| Clauset–Shalizi–Newman | SIAM Rev. 51:661 (2009) | Statistical-methodology landmark [D50-B47] |
| Bettencourt et al. | PNAS 104:7301 (2007) | Urban scaling [D50-B48] |
| Marchetti et al. | Rev. Mod. Phys. 85:1143 (2013) | Active-matter review [D50-B49] |
| Iacopini et al. | Nature Comms. 10:2019 (2019) | Higher-order contagion [D50-B93] |
| Hoel | MIT Press 2022 | Causal emergence [D50-B64] |
| Grimm et al. | Ecol. Model. 198:115 (2006) | ODD protocol [D50-B134] |

## 13.9 Data tables

Literature values used/benchmarked in this treatise; provenance noted per row.

**Table 13.9.1 — Percolation thresholds p_c (site/bond)**

| Lattice | Site p_c | Bond p_c | Source class |
|---|---|---|---|
| Square | 0.592746… | 0.5 (exact) | Level A [D50-B39] |
| Triangular | 0.5 (exact) | 0.347295… | Level A [D50-B39] |
| Honeycomb | 0.697040… | 0.652704… | Level A [D50-B39] |
| Cubic (3D) | ≈0.3116 | ≈0.2488 | Level B (numerical) [D50-B39] |
| Bethe lattice (coord. z) | — | 1/(z−1) exact | Level A [D50-B39] |
| ER random graph | ⟨k⟩ = 1 | — | Level A [D50-B8], [D50-B87] |

**Table 13.9.2 — 2D percolation critical exponents (exact)**

| Exponent | Value | Meaning |
|---|---|---|
| β | 5/36 | P_∞ ~ (p−p_c)^β |
| γ | 43/18 | susceptibility divergence |
| ν | 4/3 | correlation length |
| τ | 187/91 | cluster-size distribution |
| σ | 36/91 | cutoff scaling |
| d_f | 91/48 | incipient-cluster fractal dimension |

Level A [D50-B39].

**Table 13.9.3 — 3D percolation exponents (numerical)**

| Exponent | Approx. | Source class |
|---|---|---|
| β | ≈0.418 | Level B [D50-B39] |
| γ | ≈1.80 | Level B [D50-B39] |
| ν | ≈0.875 | Level B [D50-B39] |
| τ | ≈2.19 | Level B [D50-B39] |
| d_f | ≈2.53 | Level B [D50-B39] |

**Table 13.9.4 — Canonical network metrics (thermodynamic limit)**

| Model | Degree dist. | Clustering | Path length | λ_c |
|---|---|---|---|---|
| Erdős–Rényi | Poisson | ≈⟨k⟩/N → 0 | ~ln N/ln⟨k⟩ | finite |
| Watts–Strogatz | narrow | tunable high | short for p ≳ p* | finite |
| Barabási–Albert | P(k)~k^(−3) | ~ln²N/N → 0 | ~ln N/ln ln N | → 0 for γ_sf ≤ 3 |
| Random geometric | narrow | high | ~N^(1/d) | finite |

Level A for definitions; Level B for values [D50-B33], [D50-B87], [D50-B132].

**Table 13.9.5 — Urban scaling exponents (Bettencourt–West)**

| Quantity | β (Y ~ N^β) | Interpretation |
|---|---|---|
| Infrastructure | ≈0.85 | sublinear — economies of scale |
| Socioeconomic outputs | ≈1.15 | superlinear — increasing returns |
| Individual pace of life | ≈−0.15 implied | faster clocks in larger cities |

Level B empirical; mechanism contested Level C [D50-B48], [D50-B135], §12.1.10.

**Table 13.9.6 — Vicsek flocking transition (2D, metric-free Vicsek)**

| Parameter | Value | Note |
|---|---|---|
| Noise η_c | ≈0.45–0.5 (density-dependent) | transition location |
| Order-parameter jump | discontinuous-ish | first- vs second-order debated; Level C |
| Canonical density ρ | 4 (N=300, L≈8.7) | standard simulation choice |

Level B for transition existence; Level C for precise η_c (protocol-dependent) [D50-B16], [D50-B51].

## 13.10 Software and data resources

Established tools used/recommended by this treatise's methods (Level A for existence; Level B for D50 suitability).

**ABM platforms:** NetLogo (extensive epidemic/segregation/flocking model library) [D50-B53], [D50-B134]; Mesa (Python); Repast (Java/C++/Python).

**Network analysis:** NetworkX and igraph/C for construction/centrality/community; graph-tool for large-scale inference; Gephi for visualization.

**Percolation/CA:** custom codes implementing Hoshen–Kopelman labeling and Newman–Ziff algorithm — both flagged un-keyed (§15.4); ECA simulators for Wolfram-class exploration.

**Epidemic modeling:** EpiModel (R); FRED/EMOD compartmental frameworks; Mesa-based network epidemic models.

**Statistical fitting:** powerlaw (Python, Clauset–Shalizi–Newman methodology [D50-B47]); SBM MCMC samplers; community-detection libraries.

**Open datasets:** CAIDA Internet topology, mobile-phone contact networks, WHO/CDC surveillance data, public financial time series, Bettencourt-group urban indicator releases. Level B for availability; specific dataset identifiers deferred to audit.

**Digital evolution:** Avida and Tierra-derived platforms; Avida literature un-keyed (§15.4). Level B.

---

# PART 14 — CRITICAL SCIENTIFIC SYNTHESIS

*(Part 14 is the treatise's verdict on itself: achievements, strengths, limitations, likely future, and an honest Level A–E accounting. Deliberately self-critical.)*

## 14.1 Achievements

**The emergence program.** From Anderson's 1972 thesis [D50-B1] through Laughlin's protected laws [D50-B72], Bedau's weak emergence [D50-B73], Chalmers' taxonomy [D50-B74], to Hoel's causal emergence [D50-B64]–[D50-B65], the field produced a coherent vocabulary for collective phenomena without mysterious forces. The achievement is a *discipline* — systematic study of when and how macro-descriptions earn their keep — not a single theory. Level B for coherence; Level C–D for any unified-emergence-theory claim.

**Network science.** Watts–Strogatz [D50-B6] and Barabási–Albert [D50-B7] triggered a paradigm shift: topology, not just node properties, controls collective outcomes. The field produced quantitative predictions (vanishing epidemic threshold [D50-B132]), reusable methods (centrality, community detection, percolation on networks), and mature textbooks [D50-B33], [D50-B34], [D50-B36]–[D50-B38]. Level A for mathematical results; Level B for empirical generality.

**Self-organized criticality.** Bak's sandpile [D50-B2], [D50-B3] and descendants (forest-fire [D50-B4], OFC [D50-B5]) established that power-law statistics can arise without tuned parameters — a profound methodological point. Generated the crackling-noise framework [D50-B31], [D50-B80], FSS diagnostics, and a productive debate about justified SOC claims (§2.8). Level B for existence of SOC systems; Level C for universality as explanation.

**Cellular automata and computation.** Wolfram's classification [D50-B21], Langton's edge-of-chaos [D50-B23]–[D50-B24], Cook's Rule 110 proof [D50-B20], NKS [D50-B77] established CA as legitimate substrate for emergence/computation study. The *proof* that simple local rules generate universal computation is a rigorous foundation for weak emergence. Level A for mathematics; Level C–D for strong edge-of-chaos hypothesis.

**ABM methodology.** From Schelling [D50-B12] through Sugarscape [D50-B26] to ODD [D50-B134], ABMs became legitimate scientific instruments. The achievement is methodological: standardized specification, documentation, partial validation of interacting-agent systems. Level A for protocol existence; Level B for adoption; Level C for sufficiency as validation standard.

**Sociophysics and econophysics.** Statistical-physics treatment of social/economic systems produced quantitative frameworks (voter, bounded-confidence, replicator, GARCH-type) connecting to real data. Level B for statistical regularities; Level C for mechanistic claims.

**Active matter.** Vicsek [D50-B16], Toner–Tu [D50-B51], active-matter reviews [D50-B49]–[D50-B51] established a new condensed-matter subfield where particle-scale energy input produces genuinely new phases (MIPS, active turbulence, 2D polar order). Level A for theory; Level B for experimental realization.

**Pattern formation.** Turing [D50-B10], Gierer–Meinhardt [D50-B11], CIMA experiments [D50-B110]–[D50-B111], Cross–Hohenberg [D50-B58] produced a mature theory of nonequilibrium pattern formation — among the cleanest emergence examples in physics. Level A for theory; Level B for biological applications.

**Percolation theory.** Broadbent–Hammersley [D50-B9] through Stauffer–Aharony [D50-B39] to explosive-percolation debates [D50-B41]–[D50-B42] — the most mathematically mature corner: exact 2D exponents, precise 3D numerics, direct applications. Level A for mathematics.

**The synthesis itself.** This treatise — 11 installments, ~76,000 words, 136 keys — is the first systematic organization of the entire emergent-physics landscape. Level B for organizational achievement; Level C for completeness (audit will test).

## 14.2 Strengths

**Universality as discovery engine.** The field's deepest strength: same mathematics in wildly different systems — same exponents in magnets/fluids/percolation; same power laws in earthquakes/avalanches/neural activity; same network thresholds in epidemics/information/cascades. Universality is not weakness but predictive power. Level A for mathematical universality; Level B for empirical reach.

**Cross-domain translation.** D50 sits at physics/mathematics/computer-science/biology/economics/sociology intersection; its methods (ABMs, network analysis, field theories) travel freely. Same percolation formalism describes forest fires, disease spread, information cascades; same RD equations describe chemical patterns and (with caveats) morphogenesis. Level B for translation success.

**Simulation-driven hypothesis generation.** ABMs and CA let researchers *generate* hypotheses — run a model, observe emergence, ask mechanism. Genuinely new epistemic mode: computer as experimental instrument. Sugarscape [D50-B26], Life [D50-B104], Tierra [D50-B122] demonstrated simulation revealing phenomena invisible to analysis. Level B for methodological innovation.

**Quantitative rigor where it matters.** Despite interdisciplinary reach, D50 maintains standards: exact critical exponents (2D percolation), computable thresholds (Molloy–Reed [D50-B126]), testable scaling relations (FSS). Best results meet equilibrium-stat-mech standards. Level A for mathematical core.

**Honest boundary work.** Parts 11–12 demonstrate maturity: distinguishes itself from chaos (D49), equilibrium criticality (D26), computation (D42); flags Level C–E explicitly; identifies insufficient evidence. Self-awareness is strength. Level B for methodological honesty.

## 14.3 Limitations

**Power-law fitting pitfalls.** The field's most-cited empirical claim is methodologically fragile: Clauset–Shalizi–Newman [D50-B47] showed naive fitting produces false positives; many claimed power laws fit log-normals/stretched exponentials better. Improved methods exist (MLE, goodness-of-fit, model comparison) but legacy over-claims persist. Level A for critique; Level B for improved practices.

**ABM underdetermination.** ABMs reproduce any stylized fact with enough parameters — mechanism identification is acute (§12.1.7, §12.1.12). ODD [D50-B134] standardizes description, not validation; out-of-sample testing rare; sensitivity analysis cursory. No community standard yet for predictive vs illustrative ABMs. Level C for severity; Level D for general solution.

**Emergence claims often Level D–E.** Most exciting claims — strong emergence, quantum social physics, causal emergence in empirical systems — lack decisive evidence. The treatise tags honestly, but the *field* sometimes blurs established vs speculative. Risk: emergence vocabulary becomes rhetoric, not science. Level C for risk; Level B for self-correction mechanisms.

**Boundary ambiguity.** Boundaries with D49/D26/D38/D39/D42 are inherently fuzzy; phenomena genuinely overlap. Risk: D50 becomes residual category. Part 11 drew boundaries carefully, but active matter is condensed-matter physics, sociophysics is stat-mech applied to humans, econophysics is stat-phys applied to markets. Level C for risk; Level B for successful boundary work.

**"More is different" critique.** Reductionists [D50-B71], [D50-B75] argue emergence is our computational inability — given enough power, all macro-behavior derives from micro-laws. Bedau [D50-B73] partially answers (derivation exists but intractable); strong emergence [D50-B74] remains contested. Unresolved whether emergence is ontological or epistemological — may not need resolution if practical criteria suffice. Level C for unresolved status.

**Data scarcity for higher-order phenomena.** Hypergraph/simplicial models [D50-B93] are theoretically mature but empirically starved: real group interactions rarely measured at needed resolution. Same position pairwise network science occupied before mobile-phone data. Level C for gap; Level D for resolution timeline.

**Quantum frontier speculative.** Quantum SOC, quantum social physics, quantum game-theoretic social models are Level C–E: mathematically interesting, empirically unmoored. Energy/temperature scales wildly mismatched (quantum coherence at millikelvin; social dynamics at room temperature); no testable prediction classical models cannot match. §12.1.13–12.1.14 flagged honestly; risk is field surveys inflating perceived maturity. Level E for strong claims; Level C for mathematical frameworks.

**Reproducibility/standardization.** Unlike physics/chemistry, D50 lacks universal standards for reporting simulations, fitting power laws, validating ABMs. Different papers use different update schemes, finite-size protocols, statistical tests — direct comparison difficult. ODD helps ABMs; no equivalent for CA, percolation codes, network simulations. Level C for problem; Level B for growing awareness.

## 14.4 Likely future

**Higher-order networks.** Most imminent frontier is empirical: measuring real group interactions at scale, testing whether simplicial/hypergraph contagion [D50-B93] predicts spreading better than pairwise models. Theory ready; data infrastructure building (mobile sensors, communication metadata, wearable proximity). Expect empirical validation burst in 5–10 years. Level C for prediction; Level B for theory readiness.

**Causal emergence measures.** Hoel's framework [D50-B64]–[D50-B65] is mathematically elegant but computationally expensive and intervention-dependent. Next decade likely produces scalable intervention-free measures — perhaps based on transfer entropy (un-keyed, §15.4) or observational causal inference — applicable to neural data, financial markets, epidemic surveillance. Level C for prediction; Level B for foundation.

**Quantum many-body complexity bridge.** Classical-emergence/quantum-complexity connection (ETH, MBL, Krylov, Hilbert-space fragmentation) is the most speculative but potentially most transformative frontier. If quantum systems exhibit genuinely new emergence — protected quantum information, measurement-induced transitions, holographic dualities — classical framework may need extension. Level C–D near-term; Level E for strong claims.

**Validated digital twins.** COVID-era epidemic ABMs demonstrated power and limits of simulation-based policy. Next step: *validated* digital twins — rigorously calibrated, out-of-sample tested, predictive (not just retrodictive). Requires solving ABM validation crisis (§12.1.7) — the field's most pressing methodological problem. Level C for prediction; Level B for need.

**Urban physics.** Urban-scaling literature [D50-B48], [D50-B135] has robust empirics, contested mechanisms. Next decade likely sees first-principles derivations (network theory, optimization, information theory) surviving cross-city/time validation — potentially the field's cleanest socio-technical emergence example. Level C for prediction; Level B for empirical foundation.

**ML-augmented ABMs.** Neural-network agent policies, surrogate models, ML-based validation — emerging frontier (un-keyed, §15.4). Could solve validation crisis (better predictive tests) or exacerbate it (added opacity). Level C for prospects; Level D for timeline.

**Audit and revision cycle.** This treatise undergoes independent audit (S4); findings will produce errata and possibly new installments addressing missed gaps. Self-correcting mechanisms — open problems, boundary rulings, evidence tagging — working as intended. Level B for process; Level C for outcome.

## 14.5 Honest assessment

**Established (Level A–B):** mathematical framework of percolation/network theory/critical phenomena — exact exponents, rigorous thresholds, universal scaling [D50-B39], [D50-B33], [D50-B87]; existence of SOC in specific systems — demonstrated by FSS and avalanche statistics [D50-B2], [D50-B31]; universality of network phenomena across real/model networks [D50-B87], [D50-B132]; CA/computation mathematics — Wolfram classification, Rule 110, NKS [D50-B20]–[D50-B24], [D50-B77]; ABM methodology — ODD, update schemes, validation frameworks [D50-B134]; statistical regularities of social/economic systems as empirical facts [D50-B45]–[D50-B47], [D50-B62]; active-matter phases — MIPS, polar order, turbulence — experimentally realized [D50-B49]–[D50-B51]; Turing mechanism — mathematically rigorous, experimentally confirmed [D50-B10], [D50-B110]–[D50-B111].

**Contested (Level C–D):** universality of SOC as explanation — which systems truly self-organized vs merely critical [D50-B31], [D50-B80]; mechanism identification in ABMs/econophysics — which agent rules produce observed phenomena [D50-B121], [D50-B45]; strong edge-of-chaos — whether computation is *optimized* near criticality or merely *possible* there [D50-B24], [D50-B77]; urban-scaling exponent derivation — robust empirically, contested mechanistically [D50-B48], [D50-B135]; causal-emergence measures — elegant, empirically unproven at scale [D50-B64]; higher-order contagion — theoretically sound, empirically untested [D50-B93]; quantum many-body complexity — ETH/MBL/Krylov Level B as physics, Level C–D as emergence claims.

**Speculative (Level E):** strong emergence — in-principle underivable macro-properties [D50-B74]; quantum social physics [D50-B64], [D50-B94]; ontological emergence [D50-B73]; strong NKS — all phenomena fundamentally computational [D50-B77].

**Bottom line:** D50 is a mature field with coherent mathematical core (percolation, networks, critical phenomena), productive methodology (ABMs, CA, field theories), and honest self-awareness of limits. Greatest achievements are *organizational* — systematic study of collective phenomena across disciplines — not *reductive*. Greatest weakness is *underdetermination* — many exciting claims hard to test; interdisciplinary reach means standards vary by subfield. Future lies in *empirical validation* — models predicting real outcomes — and *boundary work* — clarifying where D50 ends and D49/D26/D38/D39/D42 begin. Not a field in crisis; a field in transition — from exploratory synthesis to predictive science. This treatise mapped the territory honestly; the field's job is to explore it rigorously.

---

# PART 15 — BIBLIOGRAPHY

*(Annotated, tiered bibliography derived from `plan/BIBLIOGRAPHY.md` — 136 verified entries B1–B136. All Parts 1–14 citations resolve to these keys. DOIs included only where stable/certain per Stage-3 verification; ISBNs deferred to audit.)*

## 15.1 Tier 1 — Foundational primary sources and landmark papers (B1–B95)

- **[D50-B1]** Anderson, P. W. "More Is Different." *Science* 177 (1972), 393–396. DOI: 10.1126/science.177.4047.393. — Founding emergence statement.
- **[D50-B2]** Bak, P.; Tang, C.; Wiesenfeld, K. "Self-Organized Criticality: An Explanation of the 1/f Noise." *PRL* 59 (1987), 381–384.
- **[D50-B3]** Bak, P.; Tang, C.; Wiesenfeld, K. "Self-Organized Criticality." *PR A* 38 (1988), 364–374.
- **[D50-B4]** Bak, P.; Chen, K.; Tang, C. "A Forest-Fire Model and Some Thoughts on Turbulence." *PRL* 59 (1987), 1683–1686.
- **[D50-B5]** Olami, Z.; Feder, H. J. S.; Christensen, K. "SOC in a Continuous, Nonconservative Cellular Automaton." *PRL* 61 (1988), 2047–2050.
- **[D50-B6]** Watts, D. J.; Strogatz, S. H. "Collective Dynamics of 'Small-World' Networks." *Nature* 393 (1998), 440–442.
- **[D50-B7]** Barabási, A.-L.; Albert, R. "Emergence of Scaling in Random Networks." *Science* 286 (1999), 509–512.
- **[D50-B8]** Erdős, P.; Rényi, A. "On Random Graphs I." *Publ. Math. Debrecen* 6 (1959), 290–297.
- **[D50-B9]** Broadbent, S. R.; Hammersley, J. M. "Percolation Processes I." *Proc. Cambridge Philos. Soc.* 53 (1957), 629–641.
- **[D50-B10]** Turing, A. M. "The Chemical Basis of Morphogenesis." *Phil. Trans. R. Soc. B* 237 (1952), 37–72.
- **[D50-B11]** Gierer, A.; Meinhardt, H. "A Theory of Biological Pattern Formation." *Kybernetik* 12 (1972), 30–39.
- **[D50-B12]** Schelling, T. C. "Dynamic Models of Segregation." *J. Math. Sociol.* 1 (1971), 143–186.
- **[D50-B13]** Schelling, T. C. *Micromotives and Macrobehavior*. Norton, 1978.
- **[D50-B14]** Granovetter, M. "Threshold Models of Collective Behavior." *Amer. J. Sociol.* 83 (1978), 1420–1443.
- **[D50-B15]** Centola, D.; Macy, M. "Complex Contagions and the Weakness of Long Ties." *Amer. J. Sociol.* 113 (2007), 702–734.
- **[D50-B16]** Vicsek, T.; et al. "Novel Type of Phase Transition in a System of Self-Driven Particles." *PRL* 75 (1995), 1226–1229.
- **[D50-B17]** Reynolds, C. W. "Flocks, Herds, and Schools." *SIGGRAPH '87*, ACM, 25–34.
- **[D50-B18]** Maynard Smith, J.; Price, G. R. "The Logic of Animal Conflict." *Nature* 246 (1973), 15–18.
- **[D50-B19]** Nowak, M. A.; May, R. M. "Evolutionary Games and Spatial Chaos." *Nature* 359 (1992), 826–829.
- **[D50-B20]** Cook, M. "Universality in Elementary Cellular Automata." *Complex Systems* 15 (2004), 1–40. — Rule 110.
- **[D50-B21]** Wolfram, S. "Statistical Mechanics of Cellular Automata." *Rev. Mod. Phys.* 55 (1983), 601–644.
- **[D50-B22]** von Neumann, J.; Burks, A. W. (eds.). *Theory of Self-Reproducing Automata*. UI Press, 1966.
- **[D50-B23]** Langton, C. G. "Self-reproduction in cellular automata." *Physica D* 10 (1984), 135–144.
- **[D50-B24]** Langton, C. G. "Computation at the Edge of Chaos." *Physica D* 42 (1990), 12–37.
- **[D50-B25]** Hopfield, J. J. "Neural networks and physical systems." *PNAS* 79 (1982), 2554–2558.
- **[D50-B26]** Epstein, J. M.; Axtell, R. *Growing Artificial Societies*. Brookings/MIT, 1996.
- **[D50-B27]** Kauffman, S. A. *The Origins of Order*. OUP, 1993.
- **[D50-B28]** Holland, J. H. *Emergence: From Chaos to Order*. Addison-Wesley, 1998.
- **[D50-B29]** Holland, J. H. *Hidden Order*. Addison-Wesley, 1995.
- **[D50-B30]** Bak, P. *How Nature Works*. Copernicus/Springer, 1996.
- **[D50-B31]** Pruessner, G. *Self-Organised Criticality*. Cambridge UP, 2012.
- **[D50-B32]** Jensen, H. J. *Self-Organized Criticality*. Cambridge UP, 1998.
- **[D50-B33]** Newman, M. E. J. *Networks: An Introduction*, 2nd ed. OUP, 2018.
- **[D50-B34]** Barabási, A.-L. *Network Science*. Cambridge UP, 2016.
- **[D50-B35]** Strogatz, S. H. *Sync*. Hyperion, 2003.
- **[D50-B36]** Dorogovtsev, S. N.; Mendes, J. F. F. *Evolution of Networks*. OUP, 2003.
- **[D50-B37]** Easley, D.; Kleinberg, J. *Networks, Crowds, and Markets*. Cambridge UP, 2010.
- **[D50-B38]** Barrat, A.; Barthélemy, M.; Vespignani, A. *Dynamical Processes on Complex Networks*. Cambridge UP, 2008.
- **[D50-B39]** Stauffer, D.; Aharony, A. *Introduction to Percolation Theory*, 2nd ed. Taylor & Francis, 1994.
- **[D50-B40]** Sahimi, M. *Applications of Percolation Theory*. Taylor & Francis, 1994.
- **[D50-B41]** D'Souza, R. M.; Nagler, J. "Anomalous critical and supercritical phenomena in explosive percolation." *Nature Physics* 11 (2015), 531–538.
- **[D50-B42]** Achlioptas, D.; D'Souza, R. M.; Spencer, J. "Explosive Percolation in Random Networks." *Science* 323 (2009), 1453–1455.
- **[D50-B43]** Pastor-Satorras, R.; Vespignani, A. *Evolution and Structure of the Internet*. Cambridge UP, 2004.
- **[D50-B44]** Anderson, R. M.; May, R. M. *Infectious Diseases of Humans*, 2nd ed. OUP, 1992.
- **[D50-B45]** Mantegna, R. N.; Stanley, H. E. *An Introduction to Econophysics*. Cambridge UP, 2000.
- **[D50-B46]** Sornette, D. *Why Stock Markets Crash*. Princeton UP, 2003.
- **[D50-B47]** Clauset, A.; Shalizi, C. R.; Newman, M. E. J. "Power-Law Distributions in Empirical Data." *SIAM Review* 51 (2009), 661–703.
- **[D50-B48]** Bettencourt, L. M. A.; et al. "Growth, innovation, scaling, and the pace of life in cities." *PNAS* 104 (2007), 7301–7306.
- **[D50-B49]** Marchetti, M. C.; et al. "Hydrodynamics of soft active matter." *Rev. Mod. Phys.* 85 (2013), 1143–1189.
- **[D50-B50]** Ramaswamy, S. "The Mechanics and Statistics of Active Matter." *Annu. Rev. Condens. Matter Phys.* 1 (2010), 323–345.
- **[D50-B51]** Toner, J.; Tu, Y.; Ramaswamy, S. "Hydrodynamics and phases of flocks." *Ann. Phys.* 318 (2005), 170–244.
- **[D50-B52]** Mitchell, M. *Complexity: A Guided Tour*. OUP, 2009.
- **[D50-B53]** Sayama, H. *Introduction to the Modeling and Analysis of Complex Systems*. Open SUNY, 2015.
- **[D50-B54]** Adami, C. *Introduction to Artificial Life*. Springer/Telis, 1998.
- **[D50-B55]** Edelstein-Keshet, L. *Mathematical Models in Biology*. SIAM, 2005.
- **[D50-B56]** Murray, J. D. *Mathematical Biology I*, 3rd ed. Springer, 2002.
- **[D50-B57]** Meinhardt, H. *Models of Biological Pattern Formation*. Academic Press, 1982.
- **[D50-B58]** Cross, M. C.; Hohenberg, P. C. "Pattern formation outside of equilibrium." *Rev. Mod. Phys.* 65 (1993), 851–1112.
- **[D50-B59]** Nowak, M. A. *Evolutionary Dynamics*. Harvard UP, 2006.
- **[D50-B60]** Hofbauer, J.; Sigmund, K. *Evolutionary Games and Population Dynamics*. Cambridge UP, 1998.
- **[D50-B61]** Szabó, G.; Fáth, G. "Evolutionary games on graphs." *Physics Reports* 446 (2007), 97–216.
- **[D50-B62]** Castellano, C.; Fortunato, S.; Loreto, V. "Statistical physics of social dynamics." *Rev. Mod. Phys.* 81 (2009), 591–646.
- **[D50-B63]** Perc, M.; et al. "Evolutionary dynamics of group interactions on structured populations." *J. R. Soc. Interface* 10 (2013), 20120997.
- **[D50-B64]** Hoel, E. P. *Causal Emergence*. MIT Press, 2022.
- **[D50-B65]** Crutchfield, J. P.; Young, K. "Inferring statistical complexity." *Nature Physics* 5 (2009), 357–359.
- **[D50-B66]** Li, M.; Vitányi, P. *An Introduction to Kolmogorov Complexity*, 4th ed. Springer, 2019.
- **[D50-B67]** Levin, D. A.; Peres, Y.; Wilmer, E. L. *Markov Chains and Mixing Times*, 2nd ed. AMS, 2017.
- **[D50-B68]** Cover, T. M.; Thomas, J. A. *Elements of Information Theory*, 2nd ed. Wiley, 2006.
- **[D50-B69]** MacKay, D. J. C. *Information Theory, Inference, and Learning Algorithms*. Cambridge UP, 2003.
- **[D50-B70]** Bar-Yam, Y. *Dynamics of Complex Systems*. Westview, 1997.
- **[D50-B71]** Laughlin, R. B.; Pines, D. "The Theory of Everything." *PNAS* 97 (2000), 28–31.
- **[D50-B72]** Laughlin, R. B. *A Different Universe*. Basic Books, 2005.
- **[D50-B73]** Bedau, M. A. "Weak Emergence." *Philos. Perspect.* 11 (1997), 375–399.
- **[D50-B74]** Chalmers, D. J. "Strong and Weak Emergence." In *The Re-Emergence of Emergence*, OUP, 2006, 244–254.
- **[D50-B75]** Anderson, P. W.; Pines, D. "The Theory of Everything." *Phys. Today* 50 (1997), 70–71.
- **[D50-B76]** Gleick, J. *Chaos*. Viking, 1987. — →D49.
- **[D50-B77]** Wolfram, S. *A New Kind of Science*. Wolfram Media, 2002.
- **[D50-B78]** Deutsch, D. *The Beginning of Infinity*. Viking, 2011.
- **[D50-B79]** Bak, P. *How Nature Works* — see [D50-B30].
- **[D50-B80]** Turcotte, D. L. *Fractals and Chaos in Geology and Geophysics*, 2nd ed. Cambridge UP, 1992.
- **[D50-B81]** Bouchaud, J.-P.; Mézard, M.; Potters, M. "Statistical properties of stock order books." *Quantitative Finance* 2 (2002), 251–256.
- **[D50-B82]** Challet, D.; Marsili, M.; Zhang, Y.-C. *Minority Games*. OUP, 2005.
- **[D50-B83]** Watts, D. J. *Six Degrees*. Norton, 2003.
- **[D50-B84]** Centola, D. *How Behavior Spreads*. Princeton UP, 2018.
- **[D50-B85]** Strogatz, S. H. *Nonlinear Dynamics and Chaos*, 2nd ed. Westview, 2015. — →D49.
- **[D50-B86]** Bullmore, E.; Sporns, O. "Complex brain networks." *Nature Reviews Neuroscience* 10 (2009), 186–198.
- **[D50-B87]** Albert, R.; Barabási, A.-L. "Statistical mechanics of complex networks." *Rev. Mod. Phys.* 74 (2002), 47–97.
- **[D50-B88]** Newman, M. E. J. "The structure and function of complex networks." *SIAM Review* 45 (2003), 167–256.
- **[D50-B89]** Mitzenmacher, M.; Upfal, E. *Probability and Computing*. Cambridge UP, 2005.
- **[D50-B90]** Aldous, D.; Fill, J. *Reversible Markov Chains and Random Walks on Graphs*. Online monograph, 2002.
- **[D50-B91]** Banzhaf, W.; Yamamoto, L.; Langton, C. G. (eds.). *Artificial Life*. MIT Press, 1997.
- **[D50-B92]** Boccara, N. *Modeling Complex Systems*. Springer, 2010.
- **[D50-B93]** Iacopini, I.; Battiston, F.; et al. "Simplicial models of social contagion." *Nature Communications* 10 (2019), 2019.
- **[D50-B94]** Tononi, G. "An information integration theory of consciousness." *BMC Neuroscience* 5 (2004), 42. — Φ boundary →D25.
- **[D50-B95]** Friston, K. "The free-energy principle." *Nature Reviews Neuroscience* 11 (2010), 127–138. — →D38.

## 15.2 Gap-fill additions (B96–B136)

*Verified Stage-3 additions: precursors, chemical-physics foundations, methods papers.*

- **[D50-B96]** Spencer, H. *The Principles of Biology*. 2 vols. Longman, 1864–1867.
- **[D50-B97]** Alexander, S. *Space, Time and Deity*. Macmillan, 1920.
- **[D50-B98]** Morgan, C. Lloyd. *Emergent Evolution*. Williams & Norgate/Holt, 1923.
- **[D50-B99]** Wiener, N. *Cybernetics*. MIT Press, 1948.
- **[D50-B100]** Wiener, N. *The Human Use of Human Beings*. Houghton Mifflin, 1950.
- **[D50-B101]** Ashby, W. R. *Design for a Brain*. Chapman & Hall/Wiley, 1952.
- **[D50-B102]** Ashby, W. R. *An Introduction to Cybernetics*. Chapman & Hall/Wiley, 1956.
- **[D50-B103]** von Foerster, H. (ed.). *Observing Systems*. Intersystems, 1981.
- **[D50-B104]** Gardner, M. "The fantastic combinations of John Conway's new solitaire game 'life'." *Scientific American* 223 (1970), 120–123.
- **[D50-B105]** Nicolis, G.; Prigogine, I. *Self-Organization in Non-Equilibrium Systems*. Wiley, 1977.
- **[D50-B106]** Prigogine, I.; Stengers, I. *Order Out of Chaos*. Bantam, 1984.
- **[D50-B107]** Prigogine, I.; Lefever, R. "Symmetry breaking instabilities II." *J. Chem. Phys.* 48 (1968), 1695–1700.
- **[D50-B108]** Field, R. J.; Noyes, R. M. "Oscillations in chemical systems. IV." *J. Chem. Phys.* 60 (1974), 1877–1884.
- **[D50-B109]** Field, R. J.; Körös, E.; Noyes, R. M. "Oscillations in chemical systems. II." *J. Am. Chem. Soc.* 94 (1972), 8649–8664.
- **[D50-B110]** Castets, V.; et al. "Experimental evidence of a sustained standing Turing-type nonequilibrium chemical pattern." *PRL* 64 (1990), 2953–2956.
- **[D50-B111]** Ouyang, Q.; Swinney, H. L. "Transition from a uniform state to hexagonal and striped Turing patterns." *Nature* 352 (1991), 610–612.
- **[D50-B112]** Schnakenberg, J. "Simple chemical reaction systems with limit cycle behaviour." *J. Theoret. Biol.* 81 (1979), 389–400.
- **[D50-B113]** Gray, P.; Scott, S. K. "Autocatalytic reactions in the isothermal CSTR." *Chem. Eng. Sci.* 38 (1983), 29–43.
- **[D50-B114]** Wolpert, L. "Positional information and the spatial pattern of cellular differentiation." *J. Theoret. Biol.* 25 (1969), 1–47.
- **[D50-B115]** Hubel, D. H.; Wiesel, T. N. "Receptive fields, binocular interaction and functional architecture." *J. Physiol.* 160 (1962), 106–154.
- **[D50-B116]** Lorenz, E. N. "Deterministic nonperiodic flow." *J. Atmos. Sci.* 20 (1963), 130–141. — →D49.
- **[D50-B117]** May, R. M. "Simple mathematical models with very complicated dynamics." *Nature* 261 (1976), 459–467.
- **[D50-B118]** Feigenbaum, M. J. "Quantitative universality for a class of nonlinear transformations." *J. Stat. Phys.* 19 (1978), 25–52. — →D49.
- **[D50-B119]** Kuramoto, Y. *Chemical Oscillations, Waves, and Turbulence*. Springer, 1984.
- **[D50-B120]** Mandelbrot, B. B. "The variation of certain speculative prices." *J. Business* 36 (1963), 394–419.
- **[D50-B121]** LeBaron, B.; Arthur, W. B.; Palmer, R. G. "Time series properties of an artificial stock market." *J. Economic Dynamics and Control* 23 (1999), 1487–1516.
- **[D50-B122]** Ray, T. S. "An approach to the synthesis of life." In Langton et al. (eds.), *Artificial Life II*. Addison-Wesley, 1992, 371–408.
- **[D50-B123]** Santa Fe Institute. *Emerging Syntheses in the Sciences of Complex Systems*. Addison-Wesley, 1988. — **Erratum:** Inst-01 §2.7.1 misremembered title as "Evolution of Complexity 1985"/"SFI Papers 1988"; correct title is this. Pending audit errata per S4.
- **[D50-B124]** Gell-Mann, M.; Lloyd, S. "Information measures, effective complexity, and total information." *Complexity* 2 (1996), 44–52.
- **[D50-B125]** Bennett, C. H. "Logical depth and physical complexity." In Herken (ed.), *The Universal Turing Machine*. OUP, 1988, 227–257.
- **[D50-B126]** Molloy, M.; Reed, B. "A critical point for random graphs with a given degree sequence." *Random Structures & Algorithms* 6 (1995), 161–180.
- **[D50-B127]** Brin, S.; Page, L. "The anatomy of a large-scale hypertextual Web search engine." *Computer Networks and ISDN Systems* 30 (1998), 107–117.
- **[D50-B128]** Deffuant, G.; et al. "Mixing beliefs among interacting agents." *Advances in Complex Systems* 3 (2000), 87–98.
- **[D50-B129]** Hegselmann, R.; Krause, U. "Opinion dynamics and bounded confidence models." *JASSS* 5 (3), 2002.
- **[D50-B130]** Axelrod, R. "The dissemination of culture." *J. Conflict Resolution* 41 (1997), 203–226.
- **[D50-B131]** Galam, S. "Minority opinion spreading in random geometry." *Eur. Phys. J. B* 25 (2002), 403–406.
- **[D50-B132]** Pastor-Satorras, R.; Vespignani, A. "Epidemic spreading in scale-free networks." *PRL* 86 (2001), 3200–3203.
- **[D50-B133]** Boccaletti, S.; et al. "The structure and dynamics of multilayer networks." *Physics Reports* 544 (2014), 1–122.
- **[D50-B134]** Grimm, V.; et al. "A standard protocol for describing individual-based and agent-based models." *Ecological Modelling* 198 (2006), 115–126.
- **[D50-B135]** West, G. B. *Scale*. Penguin Press, 2017.
- **[D50-B136]** Clar, S.; Drossel, B.; Schwabl, F. "Scaling laws and simulation results for the self-organized critical forest-fire model." *Phys. Rev. E* 50 (1994), 1009.

## 15.3 Cross-domain boundary pointers

Boundary rulings per `plan/RECONNAISSANCE.md` §6: **→D49** chaos proper (Lorenz [D50-B116], May [D50-B117], Feigenbaum [D50-B118], Strogatz [D50-B85], Gleick [D50-B76]); **→D26** equilibrium critical phenomena/Ising/Mermin–Wagner — D50 cites only non-equilibrium extensions; **→D24/D25** quantum information/Φ (Tononi [D50-B94], quantum complexity); **→D38** biophysics/neural development (Hubel–Wiesel [D50-B115], morphogenesis applications); **→D39** chemical kinetics (Brusselator [D50-B107], Oregonator [D50-B108]–[D50-B109], CIMA [D50-B110]–[D50-B111], Schnakenberg [D50-B112], Gray–Scott [D50-B113]); **→D42** computation/algorithmics (Kolmogorov [D50-B66], Bennett [D50-B125]); **→D37/D31** geophysics/astrophysics (Turcotte [D50-B80]); **→D05** emergence metaphysics (Bedau [D50-B73], Chalmers [D50-B74], Alexander [D50-B97], Morgan [D50-B98]).

## 15.4 Pending bibliography additions (un-keyed works)

Works named in installments/continuity records lacking dedicated `[D50-Bnn]` keys — listed without fabricated keys; audit stage adds verified keys or accepts as named references. Resolves carried flags from Inst-04/Inst-05 and Part-10 flags from Inst-09.

**Carried flags (Inst-04/Inst-05):**
1. **Hoshen–Kopelman algorithm** — Hoshen, J.; Kopelman, R. "Percolation and cluster distribution. I." *Phys. Rev. B* 14 (1976), 3438–3445.
2. **Newman–Ziff algorithm** — Newman, M. E. J.; Ziff, R. M. "Efficient Monte Carlo algorithm for percolation." *PRL* 85 (2000), 4104–4107.
3. **Transfer entropy** — Schreiber, T. "Measuring information transfer." *PRL* 85 (2000), 461–464.
4. **Bak–Sneppen model** — Bak, P.; Sneppen, K. "Punctuated equilibrium and criticality in a simple model of evolution." *PRL* 71 (1993), 4083–4086.

**Part-10 candidates (Inst-09):**
5. **Reservoir computing / echo state** — Jaeger & Haas, *Science* 304 (2004), 78–80; Maass, Natschläger & Markram, *Neural Computation* 14 (2002), 2531–2560.
6. **Ant colony optimization** — Dorigo, PhD thesis 1992; Dorigo, Maniezzo & Colorni, *IEEE Trans. SMC-B* 26 (1997), 29–41.
7. **Particle swarm optimization** — Kennedy & Eberhart, *Proc. IEEE ICNN* 4 (1995), 1942–1948.
8. **Influence maximization** — Kempe, Kleinberg & Tardos, *Proc. ACM SIGKDD* (2003), 137–146.
9. **Hyperbolic/latent geometry** — Krioukov et al., *Phys. Rev. E* 82 (2010), 036106.
10. **Quantum many-body complexity** — Deutsch, *PR A* 43 (1991), 2046–2049 (ETH precursor); Huse, Oganesyan & Chandran, *PR B* 88 (2013), 014206 (MBL); Krylov/operator-growth literature unspecified — flag for audit.
11. **ML-augmented ABMs** — too broad for single key; needs review citation (audit).
12. **Digital twins** — likely needs Grieves (2014/2016) or domain-specific review (audit).
13. **Evolutionary rescue** — Gomulkiewicz & Holt, *Evolution* 49 (1995), 201–207.
14. **Quantum game theory** — Meyer, *PRL* 82 (1999), 1052–1055; Eisert, Wilkens & Lewenstein, *PRL* 83 (1999), 3077–3080.

**Level C–D/E items flagged for audit verification:** quantum SOC (§12.1.13, Level C–D); edge-of-chaos strong claims (§12.1.13, Level C–D); quantum social physics (§12.1.14, Level E); epidemic-control field effectiveness, rumor-management causal evidence, ABM-policy claims, digital-twin validation claims (Inst-09, Level C–D); wave-pinning (Inst-09 Part-10 candidate — needs separate key or fold into item 11).

---

## SESSION CONTINUITY RECORD

**DOCUMENT ID:** PHYS-D50
**INSTALLMENT:** 11 of 11 — **FINAL**
**STATUS:** Parts 13–15 COMPLETE — **PROSE COMPLETE; AUDIT PENDING**

**PARTS COMPLETED THIS INSTALLMENT:**
- Part 13 (Ch. 13.1–13.10): glossary (~110 core terms, 12 clusters), equation index (§5.x catalog), symbol index, constants/unit conventions, classification systems, timeline 1948–2026 + Figure 13.1, scientist table (~70 figures), landmark publications (28 entries), data tables (percolation thresholds, 2D/3D exponents, network metrics, urban scaling, Vicsek), software/data resources
- Part 14 (Ch. 14.1–14.5): achievements (9), strengths (5), limitations (8), likely future (7), honest Level A–E assessment
- Part 15 (Ch. 15.1–15.4): annotated tiered bibliography (B1–B136 all listed), boundary pointers, pending additions (14 un-keyed works + Level C–E flags)

**KEY FINDINGS:**
- Mathematical core (percolation, networks, critical phenomena) Level A–B; methodology (ABMs, CA, field theories) Level B; frontier claims (quantum SOC, quantum social physics, strong emergence) Level C–E
- Greatest strength: universality as discovery engine; greatest weakness: underdetermination (ABM validation, mechanism identification)
- Next decade: empirical validation of higher-order networks, scalable causal-emergence measures, quantum complexity bridge, validated digital twins, urban physics
- Honest bottom line: mature field in transition from descriptive synthesis to predictive science

**CROSS-REFERENCES CREATED:** Complete lookup layer for all Parts 1–12; Part 15 resolves all carried bibliography flags into verified keys or pending-additions list

**UNRESOLVED RESEARCH QUESTIONS:** All Part-12 open problems remain open; audit stage (S4) tests completeness, citation accuracy, boundary rulings

**KNOWN ERRORS REQUIRING REVIEW:**
1. Inst-01 §2.7.1 SFI title erratum — correct title is B123; pending audit errata per S4.
2. Equation index keyed by §5.x section refs, not Eq. D50-m.k — MODERATE numbering inconsistency.
3. Glossary ~110 core terms vs ~300 specified — MODERATE completeness item.
4. Scientist table ~70 figures vs ~80 metadata names — MINOR.
5. 14 un-keyed works in §15.4 pending audit resolution.
6. B123 erratum confirmed in §15.2.
7. Part-10 candidates from Inst-09 listed in §15.4 items 5–14; wave-pinning needs separate key or fold into item 11.
8. **Installment word count ~8,000 exceeds the 5,000–7,000 target** — the TOC allocation for Parts 13–15 (4,500 words) is physically insufficient for a 136-entry annotated bibliography + glossary + synthesis; deviation documented in header and flagged for audit.

**EXACT NEXT GENERATION TASK:** Run independent audit per `standards/AUDIT_PROMPT.md` (S4 protocol). Output → `audit/PHYS-D50_AUDIT.md` with severity classifications CRITICAL/MAJOR/MODERATE/MINOR and sections A–G. Corrections as new installments or errata files; never silent edits. Audit items: (a) Inst-01 SFI title erratum → B123; (b) §15.4 pending additions → add keys or accept named references; (c) glossary completeness (~110 vs ~300); (d) equation index numbering; (e) scientist table count; (f) verify all [D50-Bnn] citations resolve; (g) verify no fabricated values/claims; (h) Level A–E tagging consistency; (i) word-count deviation vs TOC allocation.

**INSTALLMENT SERIES STATUS:** **COMPLETE** — 11 installments, Parts 1–15 all covered.
