---
title: "PHYS-D50 EMERGENT PHYSICS AND COMPLEX SYSTEMS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D50-emergent-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D50-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (10–12 installments)"
---
# PHYS-D50 EMERGENT PHYSICS AND COMPLEX SYSTEMS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D50-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (10–12 installments)

## 1. Discipline identity

Emergent physics and complex systems is the study of collective phenomena that arise from the interaction of many components whose individual dynamics are comparatively simple — and which cannot be understood by studying the components alone. The discipline asks how macroscopic order, patterns, power laws, networks, and adaptive behavior arise from local rules, and under what conditions the collective description is more fundamental than the microscopic one (emergence), more predictive than it (causal emergence), or more tractable than it (self-organization). Its subject matter spans physical systems (sandpiles, flocking, percolation, turbulence-adjacent collective states), biological systems (gene networks, morphogenesis, ecology), social and economic systems (opinion dynamics, markets, cities), and artificial systems (cellular automata, agent-based models, artificial life).

D50 is defined by its *methodological stance* — composition of many interacting units, nonlinear feedback, far-from-equilibrium conditions, and the search for universal behavior across microscopically different systems — rather than by a single level of physical description. Where D49 studies chaos as the breakdown of predictability in low-dimensional deterministic systems, D50 studies the emergence of organization in high-dimensional, often stochastic or adaptive, systems.

## 2. Scope

**In scope (authoritative in this treatise):**
- Emergence taxonomy: weak/strong/ontological/diachronic emergence; downward causation; reduction vs emergence (concepts only — philosophical foundations → D05).
- Self-organization and self-organized criticality (SOC): sandpile, forest-fire, earthquake (Olami–Feder–Christensen), sandpile universality, absorbing-state transitions (concept level → D26 for equilibrium absorbing-state classification).
- Cellular automata: rules, Wolfram classes, universality (Rule 110), Life (conway Game of Life, gliders, Gosper gun), lattice gases (HPP intro → D08 for hydrodynamic limit detail).
- Network science: random graphs (Erdős–Rényi), small-world (Watts–Strogatz), scale-free (Barabási–Albert), percolation on networks, centrality, community detection, multilayer/temporal networks/hypergraphs.
- Percolation theory: lattice percolation (Broadbent–Hammersley), continuum percolation, critical exponents, explosive percolation; universality with equilibrium critical phenomena (cross-ref D26).
- Epidemic dynamics on networks: SIS/SIR, epidemic thresholds, heterogeneous-network effects, temporal networks.
- Agent-based modeling methodology: Schelling segregation, Sugarscape, ODD protocol, ABM for epidemiology/economy/ecology (application detail cross-ref domain treatises).
- Sociophysics: opinion dynamics (voter, Deffuant, bounded confidence, Hegselmann–Krause, Axelrod culture model), social contagion thresholds (Granovetter, Centola complex contagion), rumor spreading, Schelling, Galam minority games.
- Econophysics: stylized facts, agent-based financial markets, minority game, power-law wealth (Pareto/Zipf), urban scaling (Bettencourt–West), Santa Fe artificial stock market, Sornette crash models (theory level).
- Collective behavior of active matter: flocking (Reynolds boids, Vicsek model, Toner–Tu hydrodynamics), active phase separation phenomenology (MIPS biophysical detail → D38), run-and-tumble, hydrodynamic theories of active systems.
- Morphogenesis and pattern formation as emergent dynamics: Turing instability, reaction–diffusion patterns, positional information phenomenology (chemical kinetics → D39, biological instantiation → D38).
- Evolutionary game dynamics: replicator equation, ESS (Maynard Smith), spatial games, Nowak's five rules of cooperation (theory level; kin selection detail → D38).
- Artificial life and evolutionary computation: von Neumann self-reproduction, Langton self-replication, Tierra/Avida/PolyWorld, Echo; CA universality and computational emergence (computational formalism → D42/D03).
- Information-theoretic measures of emergence: effective information, causal emergence (Hoel), integrated information boundary (IIT → D25), algorithmic complexity boundary (Kolmogorov/Chaitin → D03/D42).
- Power-law distributions and heavy tails: Zipf, Pareto, Gutenberg–Richter (cross-ref D37), Omori law (cross-ref D37), crackling noise scaling (cross-ref D49).

**Out of scope (deferred):**
- Classical and quantum chaos theory: bifurcations, strange attractors, Lyapunov theory, KAM → **D49**; D50 consumes their results (edge of chaos, spatiotemporal chaos phenomenology).
- Equilibrium critical phenomena: Landau theory, renormalization group, universality classes, conformal field theory → **D26**; percolation criticality is treated in D50 with RG machinery cited from D26/D49.
- Quantum many-body complexity: ETH, many-body localization, Hilbert-space fragmentation detail, Krylov complexity, circuit complexity → **D24/D26/D49/D46/D47**; D50 covers only the emergent-complexity perspective at survey level.
- Reaction–diffusion chemical kinetics and BZ reaction mechanism → **D39**; Turing patterns' chemical detail → D39, pattern-formation-as-emergence → D50.
- Active-matter biophysics detail (membranes, molecular motors, cell mechanics) → **D38**; MIPS detailed biophysics → D38 (D50 covers the collective-physics/hydrodynamic side).
- Neural network dynamics, connectomics, critical brain hypothesis → **D38** (D25 for consciousness-adjacent theory).
- Consciousness theories, IIT, free-energy principle, predictive coding → **D25/D38**.
- Optimization algorithms proper: genetic algorithms, ACO, PSO, simulated annealing → **D42**; D50 covers the emergent collective behavior underlying swarm methods only.
- Distributed systems engineering: Paxos/Raft, Byzantine consensus, blockchain detail → **D42**; epidemic-style information propagation → D50 (concept level).
- Stochastic thermodynamics, fluctuation theorems, large-deviation theory foundations → **D07**; D50 uses NESS and hydrodynamic-limit results as tools.
- Hydrodynamics and turbulence proper → **D08/D49**; D50 treats only collective/self-organized states (lattice gases intro, flocking hydrodynamics).
- Graph theory as pure mathematics → **D03**; D50 treats graphs as physical models.
- Computation theory: Turing machines, halting problem, P vs NP detail → **D42/D03**; CA universality treated at the physics-of-emergence level.

## 3. Branch/subdiscipline map

1. Emergence and self-organization: definitions, taxonomy, weak/strong emergence, downward causation, order parameters for emergent states.
2. Self-organized criticality: sandpile models, forest fires, earthquakes, crackling noise, absorbing-state transitions (boundary), SOC universality.
3. Cellular automata: rules, Wolfram classification, edge of chaos, universality (Rule 110), Game of Life and gliders, lattice gases.
4. Network science: random/small-world/scale-free graphs, percolation on networks, centrality, communities, multilayer/temporal/hypergraph networks.
5. Percolation: lattice, continuum, network, explosive; critical exponents; universality; applications.
6. Epidemic and spreading dynamics on networks: SIS/SIR, thresholds, heterogeneous mixing, temporal networks, rumor/complex contagion.
7. Collective motion: flocking models (Reynolds, Vicsek), Toner–Tu theory, active matter emergent phases.
8. Morphogenesis and pattern formation: Turing mechanism, reaction–diffusion patterns, positional information, developmental emergence.
9. Agent-based modeling: methodology, Schelling, Sugarscape, ODD protocol, epidemic/economic/ecological ABMs.
10. Sociophysics and opinion dynamics: voter/Deffuant/HK/Deffuant–Weisbuch, Axelrod, Granovetter/Centola contagion, Galam.
11. Econophysics: stylized facts, artificial stock markets, minority game, wealth distributions, urban scaling, crashes (Sornette).
12. Evolutionary game dynamics: replicator equation, ESS, spatial/public-goods games, cooperation rules.
13. Artificial life and evolutionary computation: self-replication, Tierra/Avida, digital evolution, emergence of computation.
14. Information-theoretic emergence: causal emergence, effective information, complexity measures (algorithmic → D03 boundary).
15. Cross-cutting: power-law statistics, heavy tails, Zipf, scaling laws, universality across domains.
16. Historical development: cybernetics → SFI → NKS → network science → modern frontiers.

## 4. Mathematical prerequisites

Consumers of: ODEs and difference equations (D01/D49), probability and stochastic processes incl. Markov chains and master equations (D07), graph theory basics (D03), linear algebra (adjacency spectra, Perron–Frobenius), statistical mechanics ensemble logic (D07), Landau/mean-field machinery (D26), renormalization-group scaling concepts (D26/D49), information theory (D03/D24-light), agent-based simulation methodology (D42-light).

## 5. Notation conventions (fixed for this treatise)

- Graphs: G = (V, E); N = |V| nodes, M = |E| edges; degree k_i; adjacency A_ij ∈ {0,1} (weighted Â_ij generalization); degree distribution P(k); clustering C_i; path length ℓ.
- Percolation: occupation probability p; threshold p_c; order parameter P∞ (giant-component fraction); correlation length ξ; exponents β, γ, ν, τ, σ, d_f.
- SOC: control parameter (e.g., slope), avalanche size s and duration t distributions P(s) ~ s^−τ, P(t) ~ t^−α; finite-size scaling.
- Networks: degree exponent γ_sf (scale-free), exponent λ for degree distribution P(k) ~ k^−γ_sf; small-world σ ratio; modularity Q.
- Epidemic: infection rate β (or λ), recovery rate μ, basic reproduction R0 = β⟨k²⟩/(μ⟨k⟩) on heterogeneous networks (heterogeneous mean-field, Pastor-Satorras–Vespignani form); order parameters ρ_I (infected density).
- CA: lattice Λ, neighborhood radius r, state alphabet Q (usually Z_2), local rule f: Q^{(2r+1)^d} → Q; Wolfram class 1–4.
- ABM: agents i = 1..N on state space Σ; update rule φ: Σ^N → Σ^N; synchronous vs asynchronous update; ODD protocol fields.
- Pattern formation: activator–inhibitor fields u(**x**,t), v(**x**,t); diffusion D_u, D_v; Turing condition D_v > D_u with suitable kinetics.
- Power laws: P(x) ~ x^−α; complementary cumulative C(x) ~ x^−(α−1) — always state which form is plotted.
- SI units throughout; time in consistent units per model (simulation time vs physical time flagged).

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D01 Classical Mechanics | Provides deterministic trajectories, central forces, oscillators used as ABM/collective-motion elements; D50 treats emergent aggregates only. |
| D03 Mathematical Physics | Owns graph theory proofs, probability foundations, algorithmic information theory (Kolmogorov/Chaitin/Solomonoff), Green's functions. D50 uses these as tools; emergence-measure *applications* stay here. |
| D05 Foundations & Philosophy | Owns philosophical emergence taxonomy debate framing, reductionism, emergence vs supervenience. D50 presents the physics content; philosophical adjudication cross-ref D05. |
| D06 Thermodynamics / D07 Statistical Mechanics | Own entropy, ensembles, fluctuation theorems, NESS foundations, hydrodynamic limits. D50 builds on them for far-from-equilibrium systems; does not re-derive. |
| D08 Fluids / D09 Continuum | Own Navier–Stokes, elasticity, fracture. D50 treats continuum *emergent* states (flocking hydrodynamics, pattern fields) without re-deriving fluid mechanics. |
| D26 Condensed Matter | Owns equilibrium critical phenomena, universality classes, RG, CFT at criticality, absorbing-state classification (DP/contact process). D50 owns percolation criticality, SOC, and uses universality as concept. |
| D38 Biophysics | Owns molecular/cellular biophysics, MIPS detailed biophysics, neural dynamics, connectome. D50 owns biological *collective* phenomena (morphogenesis patterns, gene-network Boolean dynamics, food webs as networks, ecological networks). |
| D39 Chemical Physics | Owns reaction kinetics, BZ mechanism, chemical thermodynamics. D50 owns Turing/Gray-Scott/Schnakenberg pattern-formation phenomenology and reaction–diffusion as an emergence paradigm (kinetics cited, not re-derived). |
| D42 Computational Physics | Owns numerical methods, HPC, simulation infrastructure, genetic algorithms/ACO/PSO/swarm-intelligence-as-optimization, Turing-machine/complexity-class formalism. D50 owns CA/ABM/artificial-life as scientific objects. |
| D49 Nonlinear Dynamics & Chaos | Owns chaos, bifurcations, KAM, strange attractors, spatiotemporal chaos methods, synchronization theory. D50 consumes edge-of-chaos results; CA class-4 universality is shared boundary — CA universality → D50, dynamical-systems analysis of CA → D49 (cross-ref both ways). |
| D24 Quantum Information | Owns qubits, entanglement measures, QECC, algorithms. D50 owns only the classical-complexity/emergence perspective on quantum many-body systems (survey level). |
| D25 Foundations of Quantum Theory | Owns measurement problem, interpretations, IIT/Φ, quantum Darwinism. D50 treats causal emergence measures as physics tools; consciousness-adjacent content → D25. |
| D31 Astrophysics / D37 Geophysics | Own earthquake catalogs, Gutenberg–Richter law detail, Omori law, solar flares. D50 treats crackling-noise/SOC scaling *theory*; observational catalog physics → D37/D31. |
| D46/D47 Quantum Gravity / String | Own holographic complexity (CV/CA conjectures detail), black-hole complexity growth. D50 notes complexity measures only. |

## 7. Key figures and canonical contributions (verified)

- Foundations of self-organization: Prigogine (dissipative structures — detailed → D06/D39); Haken synergetics; Nicolis & Prigogine *Self-Organization* (1977).
- Cybernetics era: Wiener *Cybernetics* (1948); Ashby *Design for a Brain* (1952), homeostat; von Foerster second-order cybernetics.
- Santa Fe Institute era: founded 1984 (Gell-Mann, Anderson, Crutchfield, Farmer, Packard); proceedings *Evolution of Complexity* (1985); Arthur, Holland.
- Emergence vocabulary: Anderson "More is Different" (Science 177:393, 1972); Laughlin & Pines "The Theory of Everything" (PNAS 97:28, 2000); Anderson "More Different than You Know"; Bedau weak emergence (1997); Chalmers strong emergence (2006); Laughlin *A Different Universe* (2005); Weinberg "Reductionism Redux"; Shalizi *Causal Emergence* (2022).
- SOC: Bak, Tang & Wiesenfeld sandpile (PRL 59:381, 1987; PRL 60:509, 1988); Bak, Chen & Tang self-organized criticality review (PRL 1990); Bak *How Nature Works* (1996); Jensen *Self-Organized Criticality* (1998); Olami, Feder & Christensen earthquake model (PRL 61:2047, 1988); Drossel & Schwabl forest fires; clarifying critiques (Dickman, Vespignani, Zapperi on SOC-as-finite-size; Pruessner *Self-Organised Criticality* 2012).
- Cellular automata: von Neumann self-reproducing automata (1948–66); Conway Game of Life (1970, Gardner columns); Langton (edge of chaos 1990, self-replication 1984); Wolfram (CA theory 1983–86, NKS 2002, Rule 110 universality with Cook 2004); Gardner columns; HPP lattice gas (1975) → D08; FHP → D08/D42.
- Artificial life: Langton ed. *Artificial Life* proceedings (1989/1995/1996); Ray Tierra (1991–92); Adami *Introduction to Artificial Life* (1998); Sayama *Introduction to the Modeling and Analysis of Complex Systems* (2015); Kauffman *At Home in the Universe* (1995).
- Kauffman: *The Origins of Order* (1993) — NK model, Boolean networks, order–chaos transition; morphogenesis ideas; autopoiesis boundary.
- Holland: *Hidden Order* (1995), *Emergence* (1998) — CAS, classifier systems; Echo.
- Network science: Erdős–Rényi (1959); Watts & Strogatz small-world (Nature 393:440, 1998); Barabási & Albert preferential attachment (Science 286:509, 1999); Newman's reviews (Rev. Mod. Phys. 74:47, 2002; *Networks* 2018); Dorogovtsev & Mendes *Evolution of Networks* (2003); Pastor-Satorras & Vespignani *Evolution and Structure of the Internet* (2004); Easley & Kleinberg *Networks, Crowds, and Markets* (2010); Barabási *Network Science* (2016); Strogatz *Sync* (2003/2018 — sync detail → D49).
- Percolation: Broadbent & Hammersley (1957); Stauffer & Aharony *Introduction to Percolation Theory* (1994); Sahimi *Applications of Percolation Theory* (1994); Achlioptas et al. explosive percolation (Science 323:1453, 2009); D'Souza & Nagler review (Adv. Phys. 2011).
- Epidemic/spreading: Anderson & May *Infectious Diseases of Humans* (1991); Pastor-Satorras & Vespignani epidemic thresholds on scale-free nets (PRL 86:3200, 2001); Barrat, Barthélemy & Vespignani *Dynamical Processes on Complex Networks* (2008); Newman *Networks* ch. on epidemics.
- Collective motion: Reynolds boids (1987); Vicsek et al. (PRL 75:1226, 1995); Toner & Tu hydrodynamic flocking theory (PRL 1995/1998); Ramaswamy active-matter review (Mod. Phys. Lett. B / arXiv 2010); Marchetti, Joanny, Ramaswamy, Liverpool, Prost *Rev. Mod. Phys.* 85:1143 (2013); Cates & Tailleur MIPS (Annu. Rev. Condens. Matter Phys. 2015 — detail → D38); Toner, Tu & Ramaswamy *Annals of Physics* 318:170 (2005).
- Pattern formation: Turing "The Chemical Basis of Morphogenesis" (Phil. Trans. R. Soc. B 237:37, 1952); Gierer & Meinhardt (1972); Meinhardt *Models of Biological Pattern Formation* (1982); Murray *Mathematical Biology*; Edelstein-Keshet *Mathematical Models in Biology* (2005); Cross & Hohenberg *Rev. Mod. Phys.* 65:851 (1993) — pattern formation review; Gray & Scott; Schnakenberg (1979); Belousov–Zhabotinsky mechanism → D39.
- ABM/sociophysics: Schelling segregation (J. Math. Sociol. 1971; AJS 88:119, 1978); Epstein & Axtell *Growing Artificial Societies* (1996); Axelrod *Complexity of Governance* / *Evolution of Cooperation* (1984/1997); Granovetter threshold model (AJS 83:1420, 1978); Centola & Macy complex contagion (Am. J. Sociol. 113:702, 2007); Watts two-step flow (PNAS 2002); Deffuant–Weisbuch (2000); Hegselmann–Krause bounded confidence (2002); Galam minority game (2008); Castellano, Fortunato & Loreto *Rev. Mod. Phys.* 81:591 (2009); Perc et al. *J. Phys. A* 50:01LT01 (2017) review.
- Econophysics: Mantegna & Stanley *An Introduction to Econophysics* (2000); Stanley et al. review (Physics Reports 2000/1999); Sornette *Why Stock Markets Crash* (2003); Bouchaud et al. minority-game/order-book papers; Bak–Sneppen (1993); Chakraborti & Chakrabarian *Economic Dynamics* (2007); Maslov (2004) income distributions; Clauset, Shalizi & Newman power-law estimation (SIAM Rev. 51:661, 2009); Bettencourt, Lobo et al. urban scaling (PNAS 2007/2010); West *Scale* (2017).
- Game theory/EGT: Maynard Smith & Price ESS (Nature 1973); Maynard Smith *Evolution and the Theory of Games* (1982); Hofbauer & Sigmund *Evolutionary Games and Population Dynamics* (1998); Nowak *Evolutionary Dynamics* (2006); Szabó & Fáth *Phys. Rep.* 446:97 (2007); Perc, Gómez-Gardeñes et al. *J. Phys. A* 47:373001 (2014); Perc *Physics of Human Behavior* (2023).
- Artificial life/digital evolution: von Neumann *Theory of Self-Reproducing Automata* (1966 posthumous); Langton "Self-reproduction in cellular automata" (Physica D 10:135, 1984); Ray Tierra (1991/1992); Adami & Brown Avida (1994); Christensen & Killenberg PolyWorld (2003); Banzhaf artificial chemistries; Fontana & Buss "The arrival of the fittest" (PNAS 1994).
- Complexity/info measures: Cover & Thomas *Elements of Information Theory*; MacKay *Information Theory, Inference, and Learning Algorithms* (2003); Li & Vitányi *An Introduction to Kolmogorov Complexity and Its Applications* (2008/2019); Crutchfield & Young *Nat. Phys.* 5:357 (2009) "computational mechanics"; Hoel *Causal Emergence* (2022); Hoel et al. effective information papers; Tononi Φ → D25.
- Reviews/synthesis: Mitchell *Complexity: A Guided Tour* (2009); Holland *Emergence* (1998); Sayama (2015); Bar-Yam *Dynamics of Complex Systems* (1997/2003); Parisi *Statistical Field Theory* (1988); Mézard & Montanari *Information, Physics, and Computation* (2009) (spin-glass/complexity bridge → D26/D49).

## 8. Landmark experiments/evidence

- Bénard convection cells and Turing-pattern chemical systems (CIMA reaction — Castets et al. 1990; Nature 1990) — pattern formation laboratory evidence.
- BZ reaction spatiotemporal patterns (Winfree 1972; Zaikin & Zhabotinsky 1970) — chemical detail → D39, pattern phenomenology → D50.
- Flocking: starling murmuration kinematic studies (Cavagna et al., PNAS 2010; STARFLAG project); locust marching-band experiments (Buhl et al., Science 2006); fish school polarization (Viscido et al.).
- Percolation: conductivity of composites, porous-media flow (experimental percolation); explosive percolation simulations + colloidal experiments.
- SOC: sandpile granular experiments (Jaeger, Liu & Nagel, PRL 1989; Phys. Rev. A 1989); magnetic Barkhausen noise crackling (→ D27/D49 boundary); OFC earthquake model comparisons with catalogs (cross-ref D37).
- Epidemic spreading: school/online-network contact-tracing data (Salathé et al., PNAS 2010); percolation mapping validated in sexual-contact networks.
- ABM validation: Schelling model vs census segregation data (e.g., Clark & Fossett 2008); Sugarscape critiques (Guerrien); epidemiological ABMs vs COVID-era forecasts (cross-ref D40/D37 boundary).
- Econophysics: fat-tail returns (Mandelbrot cotton prices 1963; GARCH — Engle 1982); minority-game experiments (Challet et al.); Zipf urban scaling (Bettencourt et al. PNAS 2007).
- Opinion dynamics: online social experiments (Muchnik et al., Science 2013 — social influence bias); Deffuant bounded-confidence calibration.

## 9. Research literature (primary anchors)

Tier-1 primary: Anderson 1972; Bak–Tang–Wiesenfeld 1987/1988; Turing 1952; Watts–Strogatz 1998; Barabási–Albert 1999; Schelling 1971/1978; Granovetter 1978; Centola–Macy 2007; Vicsek et al. 1995; Gierer–Meinhardt 1972; Reynolds 1987 (SIGGRAPH); von Neumann 1966; Wolfram 1983–86 papers; Kauffman NK papers (1969, 1993 book); Maynard Smith & Price 1973; Nowak & May 1992/1993 spatial games; Mantegna–Stanley 2000; Sornette 2003; Clauset–Shalizi–Newman 2009; Marchetti et al. 2013 RMP; Hoel causal emergence papers; Edelstein-Keshet 2005; Newman 2018 *Networks* (Oxford).
Tier-2 texts (candidate core set, verified real): Newman *Networks: An Introduction* (2010/2018); Barabási *Network Science* (2016); Strogatz *Sync* (2003/2018) & *Nonlinear Dynamics and Chaos* (2015, → D49); Newman *Dynamical Systems and the Theory of Turbulence* no—*Dynamical Systems* different; use Newman 2018; Dorogovtsev & Mendes *Evolution of Networks* (2003); Pastor-Satorras & Vespignani *Evolution and Structure of the Internet* (2004); Easley & Kleinberg *Networks, Crowds, and Markets* (2010); Barrat, Barthélemy & Vespignani *Dynamical Processes on Complex Networks* (2008); Albert & Barabási RMP 74:47 (2002); Stauffer & Aharony *Introduction to Percolation Theory* (1994/2018 2nd ed.); Sahimi *Applications of Percolation Theory* (1994/2003); D'Souza & Nagler *Adv. Phys.* 60:551 (2011); Pruessner *Self-Organised Criticality* (2012); Jensen *Self-Organized Criticality* (1998); Bak *How Nature Works* (1996); Bak, Tang & Wiesenfeld chapter reviews; Turcotte *Fractals and Chaos in Geology and Geophysics* (1992, → D37); Sornette *Why Stock Markets Crash* (2003); Mantegna & Stanley *An Introduction to Econophysics* (2000); Stanley et al. Physics Reports review; Bouchaud *Theory of Financial Risk* (2013); Chakraborti & Chakrabarian *Economic Dynamics* (2007); Epstein & Axtell *Growing Artificial Societies* (1996); Sayama *Introduction to the Modeling and Analysis of Complex Systems* (2015); Mitchell *Complexity: A Guided Tour* (2009); Holland *Emergence* (1998); Kauffman *The Origins of Order* (1993), *At Home in the Universe* (1995), *Investigations* (2000); Gleick *Chaos* (1987, → D49 history); Wolfram *A New Kind of Science* (2002); Deutsch *The Beginning of Infinity* (2011); Laughlin *A Different Universe* (2005); Laughlin & Pines PNAS 1997/2000; Bedau 1997; Chalmers 2006; Hoel *Causal Emergence* (2022); Crutchfield & Young 2009; Adami *Introduction to Artificial Life* (1998); Langton ed. *Artificial Life* proceedings; Turing 1952; Murray *Mathematical Biology I/II* (2002/2003); Edelstein-Keshet (2005); Meinhardt (1982); Cross & Hohenberg RMP 1993; Vicsek *The Physics of the Microswimmer and the Microswimmer's Physics*? — use Vicsek collective-motion reviews; Toner, Tu & Ramaswamy Ann. Phys. 2005; Ramaswamy review (2010); Marchetti et al. RMP 2013; Cates & Tailleur 2015; Nowak *Evolutionary Dynamics* (2006/2007); Hofbauer & Sigmund (1998); Szabó & Fáth Phys Rep 2007; Perc et al. J Phys A 2017/2014; Castellano, Fortunato & Loreto RMP 2009; Granovetter 1978; Watts 2004 *Six Degrees*; Kleinberg navigation; Centola *How Behavior Spreads* (2018); Anderson & May 1991; Anderson *Infectious Diseases of Humans* 2nd ed. 1992; Past...; Clauset power-law fitting; Newman 2005 *Contemporary Physics* power laws; Mitzenmacher & Upfal *Probability and Computing* (2005); Levin, Peres & Wilmer *Markov Chains and Mixing Times* (2009/2017); Aldous & Fill (2002); Roughgarden *Twenty Lectures on Algorithmic Game Theory* (2016); Cover & Thomas (2006/2019); MacKay (2003); Li & Vitányi (2008/2019); Bar-Yam *Dynamics of Complex Systems* (1997); Heylighen complexity science reviews; "Complexity Explorer" Santa Fe materials.

## 10. Known pitfalls to avoid

- **Misusing "emergence"**: flag weak vs strong emergence explicitly; avoid claiming strong emergence where reductionist many-body physics suffices.
- **Power-law hype**: distinguish true power laws from lognormal/exponential tails; always note fitting method (Clauset–Shalizi–Newman) and sample-size caveats.
- **SOC overreach**: sandpile universality ≠ all 1/f or power-law phenomena; many "SOC" claims fail finite-size/parameter checks (Pruessner, Dickman critiques).
- **Percolation conflation**: lattice vs continuum vs network percolation have different exponents; don't mix universality classes.
- **Network model conflation**: ER vs configuration model vs BA give different threshold behavior; heterogeneous-mean-field threshold vanishing for γ_sf ≤ 3 must be stated precisely.
- **CA oversell**: Rule 110 universality is proven but its "physics" interpretation is contested; Game of Life glider-gun universality is conjectural-status in parts — flag Level D/E where appropriate.
- **Econophysics caution**: ABM markets can fit anything; distinguish demonstrated stylized facts (fat tails, vol clustering) from contested mechanisms.
- **Attribution errors**: Turing patterns precede/survive critiques of Turing's own chemistry; Vicsek vs Toner–Tu distinction; Reynolds boids are a heuristic, not a theory.
- **Boundary leaks**: don't re-derive RG (D26), chaos (D49), reaction kinetics (D39), neural biophysics (D38), optimization algorithms (D42). Cite, don't duplicate.
- **Quantum complexity confusion**: distinguish classical Kolmogorov complexity, quantum circuit complexity, holographic complexity — three different objects; none is "the" complexity of a system.
- **Sociophysics normativity**: descriptive models (voter model) must not be presented as endorsements of outcomes; Schelling's point is mechanism, not fate.
- **Temporal drift**: fast-moving fields (hypergraph contagion, causal emergence measures, urban scaling updates) — record research cutoff dates.

## 11. Completion criteria for this treatise

All 15 parts developed; ≥50k words (target 75k); audit file `audit/PHYS-D50_AUDIT.md` signed off before COMPLETE status; cross-reference table in Part 11 verified against neighbor treatises where they exist.
