---
id: sc-008
title: "Computational Physics, Chemistry, Biology, and Neuroscience"
domain: "Scientific Computing"
subdomain: "Domain Applications"
abstract: "Computational methods across scientific domains: quantum mechanics and particle physics, computational chemistry and materials, systems biology and genomics, and computational neuroscience — the common thread of numerical simulation across scales."
keywords: ["computational physics", "computational chemistry", "computational biology", "computational neuroscience", "quantum mechanics", "systems biology", "neural simulation"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Feynman, 'Simulating Physics with Computers' (1982)."
  - "Karplus, 'Molecular Dynamics of Biological Macromolecules' (2002)."
  - "Markram et al., 'The Blue Brain Project' (2015)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["sc-001", "sc-005", "sc-006", "sc-007"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/39_SCIENTIFIC_COMPUTING/08_comp_physics_chem_bio_neuro.md
document_type: document
last_reviewed: 2026-11-25
---

# Computational Physics, Chemistry, Biology, and Neuroscience


















## 1. Computational Physics

### 1.1 Quantum Mechanics

- **Schrödinger equation**: Time-dependent and time-independent.
- **Basis sets**: Gaussian, plane wave, real-space grid.
- **Methods**: Hartree-Fock, DFT, coupled cluster, quantum Monte Carlo.

### 1.2 Particle Physics

- **Lattice QCD**: Discretize spacetime for QCD.
- **Monte Carlo**: Path integral methods.
- **Event generators**: Simulate particle collisions.

### 1.3 Condensed Matter

- **Band structure**: Electronic structure calculations.
- **Phonons**: Lattice vibrations.
- **Magnetism**: Spin models, DFT+U.

## 2. Computational Chemistry

### 2.1 Electronic Structure

- **HF**: Mean-field approximation.
- **DFT**: Density functional theory.
- **Post-HF**: MP2, CCSD(T), CI.
- **Semi-empirical**: AM1, PM3, DFTB.

### 2.2 Molecular Dynamics

- **Classical MD**: Force fields.
- **Ab initio MD**: DFT-based forces.
- **QM/MM**: Quantum mechanics/molecular mechanics.

### 2.3 Applications

- **Drug design**: Docking, virtual screening.
- **Catalysis**: Reaction mechanisms.
- **Materials**: Phase diagrams, properties.

## 3. Computational Biology

### 3.1 Systems Biology

- **ODE models**: Biochemical reaction networks.
- **Flux balance analysis**: Metabolic networks.
- **Agent-based**: Cell population dynamics.

### 3.2 Genomics

- **Sequence alignment**: BLAST, HMMER.
- **Genome assembly**: De Bruijn graphs.
- **Variant calling**: SNP detection.

### 3.3 Protein Structure

- **Homology modeling**: Template-based prediction.
- **Ab initio**: De novo prediction.
- **Molecular dynamics**: Protein dynamics.

### 3.4 Applications

- **Drug discovery**: Target identification, lead optimization.
- **Personalized medicine**: Genomic medicine.
- **Synthetic biology**: Design of biological systems.

## 4. Computational Neuroscience

### 4.1 Neuron Models

- **Hodgkin-Huxley**: Conductance-based.
- **Izhikevich**: Simplified spiking.
- **LIF**: Leaky integrate-and-fire.

### 4.2 Network Models

- **Spiking neural networks**: Event-driven.
- **Rate models**: Continuous variables.
- **Connectome**: Structural connectivity.

### 4.3 Brain Simulation

- **Blue Brain Project**: Cortical column simulation.
- **HBP**: Human Brain Project.
- **NEST, NEURON**: Simulation platforms.

### 4.4 Applications

- **Disease mechanisms**: Epilepsy, Parkinson's.
- **Cognitive modeling**: Learning, memory.
- **Neuroprosthetics**: Brain-computer interfaces.

## 5. Common Computational Challenges

- **Multiscale**: From atoms to organisms.
- **Stochasticity**: Random processes.
- **High dimensionality**: Many variables.
- **Data integration**: Combining heterogeneous data.

## 6. Machine Learning Integration

- **ML potentials**: Learned force fields.
- **Protein folding**: AlphaFold.
- **Drug discovery**: ML-based screening.
- **Neural decoding**: ML for brain signals.

## 7. Summary

Computational methods span physics, chemistry, biology, and neuroscience, simulating phenomena from quantum mechanics to brain function. Quantum chemistry solves electronic structure, molecular dynamics simulates atomic motion, systems biology models biochemical networks, and computational neuroscience simulates neural circuits. Common challenges include multiscale problems, stochasticity, and data integration. Machine learning is increasingly integrated across all domains, enabling new capabilities in drug discovery, materials science, and neuroscience.

## 8. Quantum Mechanics in Depth

### 8.1 The time-independent Schrödinger equation

For a system of N electrons and M nuclei, the Born–Oppenheimer approximation separates nuclear and electronic motion because nuclei are ~2000× heavier than electrons. The electronic Schrödinger equation is

```
Ĥ Ψ(r₁,...,r_N) = E Ψ
Ĥ = Σᵢ [−½∇ᵢ² + V_ext(rᵢ)] + Σ_{i<j} 1/r_ij + Σ_{I<J} Z_IZ_J/R_IJ
```

where V_ext is the electron–nuclear attraction and the double sums are electron–electron and nuclear–nuclear repulsion. For anything beyond a few electrons, Ψ is a function of 3N variables — intractable to solve exactly, motivating approximate methods.

### 8.2 Hartree–Fock theory

HF approximates the N-electron wavefunction as a single Slater determinant — an antisymmetrized product of one-electron orbitals φᵢ:

```
Ψ(r₁,...,r_N) = (1/√N!) det[φᵢ(rⱼ)]
```

This captures exchange (Pauli exclusion) exactly but treats electron correlation only at the mean-field level. The HF equations are solved self-consistently: each orbital feels the average field of all others via the Coulomb (J) and exchange (K) operators:

```
F φᵢ = εᵢ φᵢ,   F = h + Σⱼ (Jⱼ − Kⱼ)
```

The orbitals are expanded in a **basis set** — typically Gaussian functions centered on atoms. Basis-set quality is a major accuracy lever: minimal (STO-3G), split-valence (6-31G*), and correlation-consistent (cc-pVTZ) sets trade cost for accuracy; extrapolation to the complete basis set limit removes residual error.

**Limitations**: HF misses dynamic correlation (the instantaneous avoidance of electrons), causing errors of ~1 eV per bond — acceptable for geometries, inadequate for reaction energies. Post-HF methods (Møller–Plesset perturbation MP2, coupled cluster CCSD(T), configuration interaction) recover correlation at steep computational cost. **CCSD(T)** — coupled cluster with single, double, and perturbative triple excitations — is the "gold standard" of quantum chemistry, accurate to ~1 kcal/mol but scaling as O(N⁷).

### 8.3 Density Functional Theory

DFT sidesteps the wavefunction entirely, working with the electron density n(r) — a function of only 3 variables regardless of N. The Hohenberg–Kohn theorem proves n(r) determines all ground-state properties; the Kohn–Sham construction maps the interacting system onto a fictitious non-interacting system with the same density. The Kohn–Sham equations are

```
[−½∇² + V_ext(r) + V_H[n](r) + V_xc[n](r)] φᵢ = εᵢ φᵢ
```

where V_H is the classical Hartree potential and V_xc is the exchange-correlation potential — the only unknown, encapsulating all many-body effects. In practice V_xc is approximated by functionals: LDA (local density approximation), GGA (generalized gradient, e.g., PBE, BLYP), meta-GGA, hybrid (mixing in exact HF exchange, e.g., B3LYP, PBE0), and double-hybrid. DFT scales as O(N³) (or better with linear-scaling methods), making it the workhorse of computational chemistry and materials science. Its weakness: self-interaction error and approximate functionals can fail for strongly correlated systems, dispersion-dominated complexes (until DFT-D corrections), and excited states.

## 9. Lattice QCD and Particle Physics

### 9.1 Lattice gauge theory

QCD — the theory of the strong interaction — is intractable analytically at low energies because of confinement and asymptotic freedom. **Lattice QCD** discretizes spacetime on a 4D grid (typically 32³–128³ spatial × 32–128 temporal sites) and formulates the path integral as a high-dimensional integral over link variables (SU(3) matrices on edges). Monte Carlo importance sampling (Hybrid Monte Carlo, which combines molecular dynamics with Metropolis acceptance) generates gauge-field configurations distributed according to e^{−S}.

![Empirical scaling: O(n) vs O(n log n) vs O(n²) timings](assets/big_o.png) <!-- asset:cs_main-big_o.png -->

Observables — hadron masses, decay constants, matrix elements — are computed as correlation functions averaged over the ensemble. Lattice QCD has achieved percent-level precision for many quantities and is now the primary first-principles method for low-energy QCD, essential for interpreting collider experiments and determining Standard Model parameters like the CKM matrix elements.

### 9.2 Event generators

For high-energy collisions, parton shower + hadronization models (implemented in codes like Pythia, Herwig, Sherpa) simulate the probabilistic cascade from a hard scattering to observable particles. These are Monte Carlo event generators — each "event" is one possible collision outcome, and distributions over many events predict cross-sections and detector signatures.

## 10. Systems Biology and Genomics

### 10.1 ODE models of biochemical networks

The law of mass action translates reactions into ODEs:

```
d[S]/dt = −k₁[S][E] + k₋₁[ES],   d[ES]/dt = k₁[S][E] − (k₋₁+k₂)[ES],   ...
```

For a network of n species and m reactions, this yields a stiff ODE system solved by implicit methods. Parameter estimation is the challenge: rate constants span many orders of magnitude and are often unknown — addressed by fitting to time-course data (nonlinear least squares, Bayesian inference) or by flux balance analysis when kinetics are unknown.

### 10.2 Flux Balance Analysis (FBA)

FBA predicts metabolic fluxes by optimizing an objective (typically biomass production) subject to stoichiometric constraints S·v = 0 and bounds v_min ≤ v ≤ v_max. It assumes steady state and ignores kinetics — remarkably predictive for growth phenotypes, gene essentiality, and metabolic engineering, though it cannot capture dynamics or regulation.

### 10.3 Genomic algorithms

![Sorting algorithm timing comparison (simulated)](assets/sort_scaling.png) <!-- asset:cs_main-sort_scaling.png -->

- **Sequence alignment**: BLAST uses a seed-and-extend heuristic (exact k-mer matches extended by ungapped/gapped alignment) for fast database search; HMMER uses profile hidden Markov models for sensitive remote-homology detection.
- **Genome assembly**: de Bruijn graphs represent reads as k-mers and traverse the graph to reconstruct contigs — the standard approach for short-read assembly; long-read assemblers (Canu, Flye) use overlap-layout-consensus.
- **Variant calling**: align reads to a reference, identify mismatches, and distinguish true variants from sequencing errors using base-quality scores and population allele frequencies (GATK pipeline).

## 11. Protein Structure Prediction

Protein folding — how a linear amino-acid chain adopts its 3D structure — was long considered biology's grand challenge. The physics-based approach (MD folding) is limited to small/fast-folding proteins. **AlphaFold** (DeepMind, 2020–2024) transformed the field by combining deep learning with physical constraints: the network predicts inter-residue distances and orientations, which are converted to a 3D structure via gradient descent on a confidence-scored energy landscape. AlphaFold2 achieves near-experimental accuracy for single-chain structures; AlphaFold3 extends to complexes with ligands, nucleic acids, and modifications. This has made structural information available for virtually all known proteins — revolutionizing drug discovery, enzyme engineering, and evolutionary biology.

Complementary methods: **homology modeling** (thread a sequence onto a known structure of a homolog), **ab initio prediction** (Rosetta's fragment assembly), and **cryo-EM** (experimental structure determination at near-atomic resolution, now competitive with X-ray crystallography for large complexes).

## 12. Computational Neuroscience in Depth

### 12.1 Single-neuron models

The Hodgkin–Huxley model (1952) describes the action potential via voltage-dependent conductances:

```
C_m dV/dt = I_ext − g_Na m³h(V−E_Na) − g_K n⁴(V−E_K) − g_L(V−E_L)
dm/dt = α_m(V)(1−m) − β_m(V)m   (and similarly for h, n)
```

The gating variables m, h, n are probabilities of ion-channel states with voltage-dependent rates α, β. This model earned a Nobel Prize and remains the foundation of computational neuroscience.

Simplifications trade fidelity for scale:
- **Izhikevich model**: a 2D quadratic integrate-and-fire variant that reproduces 20+ spiking patterns with 2 ODEs — used for large networks.
- **LIF (leaky integrate-and-fire)**: V decays exponentially toward rest and spikes when V crosses threshold — the simplest model, O(1) per neuron.
- **Adaptive exponential (AdEx)**: adds an adaptation current for realistic firing-rate dynamics.

### 12.2 Network models and simulation

Networks of 10⁴–10⁸ neurons are simulated on clusters. Two paradigms:
- **Rate models**: neurons described by continuous firing rates; mean-field approximations yield low-dimensional ODEs analyzable by dynamical systems theory.
- **Spiking models**: event-driven simulation where neurons spike discretely; efficient because most neurons are silent most of the time (NEST, Brian2, NEURON for biophysical detail).

The **connectome** — the complete wiring diagram of a brain region — provides structural constraints; the Blue Brain Project reconstructed a cortical column (~10,000 neurons, ~10⁸ synapses) from experimental data. Whole-brain simulation (Drosophila connectome, ~140,000 neurons) is now feasible; human-scale (~86 billion neurons) remains beyond reach but guides theory.

### 12.3 Analysis and applications

Neural data analysis uses dimensionality reduction (PCA, t-SNE, UMAP), decoding (decoding stimuli from neural population activity), and dynamical models (recurrent neural networks as models of cortical circuits). Applications include understanding epilepsy (abnormal synchronization), Parkinson's (dopaminergic modulation of basal ganglia circuits), and brain-computer interfaces (decoding motor intent from neural signals).

## 13. The Multiscale Challenge

The deepest problem unifying these domains is **multiscale coupling**: phenomena span from femtoseconds (electron dynamics) to seconds (protein folding) to years (evolution) and from angstroms to planetary scales. No single method spans all scales; practical approaches use:

- **Hierarchical models**: fine-scale simulations provide parameters for coarse-scale models (e.g., QM/MM, atomistic→coarse-grained MD, LES→RANS in CFD).
- **Equation-free methods**: run short fine-scale simulations to estimate coarse-scale behavior without deriving closed coarse equations.
- **Machine learning bridges**: neural networks learn the mapping between scales (e.g., MLIPs learn DFT-quality forces; neural operators learn PDE solution operators).
- **Scale separation assumptions**: when fast processes equilibrate quickly, their average effect on slow processes can be parameterized — the foundation of most multiscale models.

## 14. Exercises

1. Derive the Kohn–Sham equations from the Hohenberg–Kohn theorem and identify the exchange-correlation functional's role.
2. For a two-state Markov model of ion-channel gating, compute the steady-state open probability and the mean open/closed dwell times.
3. Explain why CCSD(T) scales as O(N⁷) and why this limits its application to ~100 atoms.
4. For a Hodgkin–Huxley neuron receiving constant input current, identify the threshold for repetitive firing and explain the role of the potassium activation variable n.
5. Compare the computational cost of lattice QCD (Hybrid Monte Carlo on a 32³×64 lattice) versus a classical MD simulation of 10⁵ atoms — which is more demanding per time step and why?
6. Design a multiscale model coupling atomistic protein dynamics to a coarse-grained cellular model: what information must pass between scales and how would you validate the coupling?

## 15. Further Reading

- Jensen, *Introduction to Computational Chemistry* (3rd ed., 2017) — accessible quantum chemistry.
- Cramer, *Essentials of Computational Chemistry* (2nd ed., 2004).
- Marx & Hutter, *Ab Initio Molecular Dynamics: Basic Theory and Advanced Methods* (2009).
- Dayan & Abbott, *Theoretical Neuroscience* (2001) — mathematical foundations.
- Gerstner et al., *Neuronal Dynamics: From Single Neurons to Networks and Models of Cognition* (2014).
- Papadopoulos et al., *Lattice Quantum Chromodynamics* (2022) — modern lattice QCD review.

## 16. Coarse-Graining and Multiscale Methods

### 16.1 Coarse-grained (CG) models

All-atom MD is limited to ~10⁵–10⁶ atoms and microseconds. **Coarse-graining** reduces resolution by grouping atoms into beads — e.g., a lipid molecule becomes 3–5 beads, a protein residue becomes 1–4 beads. This extends accessible scales to ~10⁷ beads and milliseconds, enabling studies of membranes, protein complexes, and polymers impossible with all-atom resolution.

The challenge is deriving CG force fields: the effective potential between beads must reproduce the all-atom thermodynamics (structure factors, pressure, free energies). Methods include iterative Boltzmann inversion (match radial distribution functions), force matching (least-squares fit to all-atom forces), and relative entropy minimization (information-theoretic optimality). CG models inevitably lose some detail — the art is choosing the right level of resolution for the question.

### 16.2 Equation-free and heterogeneous multiscale methods

When coarse equations are unknown, **equation-free** methods estimate coarse-scale time derivatives by running short fine-scale simulations: lift (initialize fine state from coarse variables), evolve briefly, restrict (compute coarse observables), project forward in coarse time. **Heterogeneous multiscale methods (HMM)** couple scales locally — fine-scale simulations run only where and when needed to inform coarse-scale fluxes.

### 16.3 Worked example: protein folding funnel

Consider a small protein folding from unfolded to native state. The energy landscape is a funnel: many unfolded configurations funnel toward a small set of native-like structures. Atomistic MD can simulate the final stages (hundreds of ns) but not the full folding time (ms–s). A multiscale approach:

1. **Atomistic**: simulate near-native configurations to compute local dynamics and validate the force field.
2. **CG or Go-model**: represent each residue as a bead with native-contact attractions; simulate the full folding trajectory.
3. **Markov state model**: cluster CG trajectories into microstates, estimate transition rates, predict folding rates and intermediate states.
4. **Validation**: compare predicted rates with experimental stopped-flow or single-molecule data.

This hierarchy — atomistic detail where it matters, CG speed where it doesn't, MSM kinetics for the long-time behavior — is the template for most multiscale biomolecular studies.

## 17. Quantum Computing for Scientific Problems

Quantum computers promise exponential speedups for specific problems: simulating quantum systems (the original Feynman motivation), linear algebra subroutines (HHL algorithm for sparse linear systems), and optimization. Current devices (NISQ era — noisy intermediate-scale quantum) have ~50–1000 qubits with high error rates, limiting practical applications to small proof-of-concept problems. Error-corrected quantum computers (requiring ~10⁶ physical qubits per logical qubit) remain a long-term goal. Near-term applications focus on quantum chemistry (small molecules where classical methods struggle), materials simulation, and hybrid quantum-classical algorithms.

## 18. Glossary of Cross-Domain Terms

- **Born–Oppenheimer approximation**: Separating nuclear and electronic motion based on mass disparity; the foundation of most quantum chemistry.
- **Basis set**: The set of functions (typically Gaussians) used to expand molecular orbitals in quantum chemistry.
- **Slater determinant**: The antisymmetrized product of one-electron orbitals representing a many-electron wavefunction in Hartree–Fock theory.
- **Exchange-correlation functional**: The approximate function in DFT capturing all many-body quantum effects beyond classical electrostatics.
- **Coarse-graining**: Reducing model resolution by grouping atoms/beads, trading accuracy for accessible timescales.
- **Flux balance analysis**: Steady-state metabolic modeling optimizing an objective subject to stoichiometric constraints.
- **Hodgkin–Huxley model**: The conductance-based model of the neuronal action potential, Nobel Prize–winning.
- **Connectome**: The complete map of neural connections in a brain region or organism.
- **Markov state model**: A kinetic model discretizing configuration space into microstates with estimated transition probabilities.
- **Multiscale modeling**: Coupling models at different spatial/temporal resolutions to span phenomena inaccessible to any single scale.
- **Equation-free method**: Estimating coarse-scale dynamics from short fine-scale simulations without deriving coarse equations.
- **AlphaFold**: Deep-learning system for protein structure prediction achieving near-experimental accuracy.
- **Lattice QCD**: Discretizing spacetime to solve QCD via Monte Carlo path-integral methods.
- **Hybrid Monte Carlo**: A sampling algorithm combining molecular dynamics trajectories with Metropolis acceptance for lattice field theory.
- **ReaxFF**: A reactive force field allowing bond breaking/forming in MD, used for combustion and materials chemistry.
- **Generalized Born**: A continuum-electrostatics approximation to Poisson–Boltzmann solvation, much faster for binding free-energy estimates.
- **Essential dynamics**: PCA of an MD trajectory identifying the dominant collective motions; also called principal component analysis of fluctuations.
- **Mean-field approximation**: Replacing many-body interactions with an average field; the basis of Hartree–Fock and rate-based neural network models.
- **Protein Data Bank (PDB)**: The public repository of experimentally determined macromolecular structures; the primary data source for structural biology and AlphaFold training.
- **Cryo-electron microscopy**: An experimental technique determining macromolecular structures at near-atomic resolution by imaging frozen hydrated specimens; has largely supplanted X-ray crystallography for large complexes.
- **Flux variability analysis**: An extension of FBA computing the range of each flux consistent with optimal objective value, revealing robustness and alternative optima.
- **Spike-timing-dependent plasticity**: A learning rule where synaptic strength depends on the relative timing of pre- and postsynaptic spikes; a candidate mechanism for biological learning.
- **Mean first passage time**: The expected time for a stochastic process to reach a target state for the first time; computed from Markov state models to predict rare-event kinetics.
