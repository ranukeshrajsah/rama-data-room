---
title: "PHYSICS DOMAIN 07 — STATISTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D07-statistical-mechanics/installments/PHYS-D07-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D07
department: "II — Classical and Continuum Physics"
domain_number: 07
domain_title: Statistical Mechanics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~10,500 (this installment, per wc -w; cumulative"
---
# PHYSICS DOMAIN 07 — STATISTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D07
DEPARTMENT:             II — Classical and Continuum Physics
DOMAIN NUMBER:          07
DOMAIN TITLE:           Statistical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~10,500 (this installment, per wc -w; cumulative
                        updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 8 of 9 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Installments 01–07 content (ensembles, partition
                        functions, distribution functions, kinetic equations,
                        density matrices, special functions, generating
                        functions, response theory, fluctuation theorems,
                        critical scaling, stochastic conventions, information
                        equations, theoretical frameworks, ideal/quantum/
                        interacting gases, fluctuations & response, transport,
                        nonequilibrium steady states, stochastic phenomena,
                        critical phenomena, negative temperatures, chemical
                        equilibrium, experimental foundations)
PRIMARY SUBJECTS:       Part 9 Applications & Technology — plasma/fusion,
                        semiconductors, chemical engineering, astrophysics,
                        soft matter, information technologies, simulation,
                        biophysics, future directions; Part 10 Advanced Topics —
                        rigorous ergodic results, quantum chaos/ETH, exactly
                        solvable models, field-theoretic RG, stochastic
                        thermodynamics, dynamic critical phenomena, large
                        deviations, glasses, topological defects, entanglement
                        entropy
RELATED DOMAINS:        PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D13, PHYS-D20,
                        PHYS-D21, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D27,
                        PHYS-D28, PHYS-D29, PHYS-D32, PHYS-D33, PHYS-D34,
                        PHYS-D36, PHYS-D38, PHYS-D39, PHYS-D42, PHYS-D49,
                        PHYS-D50
MATHEMATICAL REQUIREMENTS: Vlasov equation; Fermi–Dirac in devices; equilibrium
                        constants; virial theorem; degenerate matter; Landauer
                        bound; Monte Carlo/MD; ETH; Bethe ansatz; ε-expansion;
                        Jarzynski/Crooks derivations; dynamic scaling; large-
                        deviation theory; Edwards measure; topological defects;
                        entanglement entropy
EXPERIMENTAL REQUIREMENTS: Plasma diagnostics; semiconductor transport;
                        chemical reactor measurements; astrophysical
                        observations; colloid/polymer experiments; Landauer
                        experiments; simulation benchmarks; single-molecule
                        experiments; neutron/X-ray scattering
PRIMARY SOURCES:        Vlasov J. Phys. (1938); Fermi Rend. Lincei (1926);
                        Sommerfeld Z. Phys. (1928); Onsager Phys. Rev. (1944);
                        Baxter Exactly Solved Models (1982); Wilson Rev. Mod.
                        Phys. (1975); Kardar Statistical Physics of Fields
                        (2007); Cardy Scaling and Renormalization (1996);
                        Sethna Statistical Mechanics (2021); Jarzynski Phys.
                        Rev. Lett. (1997); Crooks Phys. Rev. E (1999)
SECONDARY SOURCES:      Pathria & Beale; Huang; Chandler; Reichl; Kubo I–II;
                        van Kampen; Gardiner; Risken; Landau–Lifshitz;
                        Sethna; Kardar; Cardy; Stanley; Yeomans; Baxter;
                        Chaikin–Lubensky; Binder–Heermann; Evans–Morriss; Ruelle
KNOWN LIMITATIONS:      Parts 11–15 pending; Part 10 covers advanced topics at
                        introductory depth, deferring rigorous treatments
NEXT INSTALLMENT:       PHYS-D07-Inst-09.md (Parts 11–15: Comparative
                        Analysis, Open Problems, Reference Archive,
                        Critical Synthesis, Bibliography)
```

**Installment:** 08 · **Parts covered:** Part 9 §§9.1–9.9 (Applications & Technology) + Part 10 §§10.1–10.10 (Advanced & Specialized Topics) · **Evidence classification:** Level A (established), B (strongly supported), C (models with known limitations), D (active research), E (speculative) marked inline per directive §7.

---

# PART 9 — APPLICATIONS & TECHNOLOGY

Statistical mechanics is not an abstract formalism — it is the working theory behind plasma physics, semiconductor devices, chemical engineering, astrophysics, soft matter, information technology, simulation, and biophysics. This part surveys these applications, noting where statistical mechanics provides exact results, where it provides models, and where it is still developing.

## 9.1 Plasma physics and fusion

Plasmas are ionized gases where collective electromagnetic effects dominate. The kinetic theory is the Vlasov equation:
$$\frac{\partial f_s}{\partial t} + \mathbf{v}\cdot\nabla f_s + \frac{q_s}{m_s}\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right)\cdot\nabla_v f_s = \left(\frac{\partial f_s}{\partial t}\right)_{\rm coll},$$
for each species $s$ (electrons, ions), coupled self-consistently to Maxwell's equations. In the collisionless limit, this is the Vlasov equation — a mean-field kinetic theory. Level C as a model (neglects correlations); Level A as the foundation of plasma physics (→ D36).

**Fusion applications.** Magnetic confinement fusion (tokamaks, stellarators) requires understanding plasma transport, instabilities, and confinement — all statistical mechanics problems. The Lawson criterion for fusion ignition is a statement about the product of density, temperature, and confinement time — all determined by kinetic theory. Level C as a design tool; Level A as the physical basis.

**Worked example — Debye shielding in a plasma.** For a plasma with electron density $n_e = 10^{20}$ m⁻³ and temperature $T_e = 10^7$ K (fusion-relevant), the Debye length is:
$$\lambda_D = \sqrt{\frac{\epsilon_0 k_BT_e}{n_e e^2}} = \sqrt{\frac{(8.85\times10^{-12})(1.381\times10^{-23})(10^7)}{10^{20}(1.602\times10^{-19})^2}}.$$
Compute: numerator $= 8.85\times10^{-12} \times 1.381\times10^{-16} = 1.222\times10^{-27}$; denominator $= 10^{20} \times 2.566\times10^{-38} = 2.566\times10^{-18}$; ratio $= 4.76\times10^{-10}$ m²; $\lambda_D = 2.18\times10^{-5}$ m = 21.8 µm. This is the screening length for electric fields in the plasma — perturbations are shielded beyond $\lambda_D$. Level A; this is why plasmas are quasineutral.

**Figure description.** *Figure 9.1 (plasma physics)*: a schematic of a tokamak plasma with magnetic field lines, showing the nested flux surfaces and the plasma boundary. An inset shows the Debye shielding — a test charge $q$ surrounded by a cloud of opposite charges within $\lambda_D$, screening the field.

## 9.2 Semiconductor physics

Semiconductors are materials where the Fermi–Dirac distribution determines carrier concentrations.

**Doping and carrier statistics.** In an n-type semiconductor, donor impurities provide electrons; in a p-type, acceptors provide holes. The carrier concentrations are:
$$n = N_c e^{-(E_c - E_F)/k_BT}, \quad p = N_v e^{-(E_F - E_v)/k_BT},$$
where $N_c$ and $N_v$ are the effective densities of states in the conduction and valence bands. Level A as formulas; Level C for the evaluation of $N_c$, $N_v$ (requires band structure).

**pn junctions.** The pn junction — the basis of diodes and transistors — is a nonequilibrium device where the Fermi level is split into quasi-Fermi levels for electrons and holes. The current-voltage characteristic is:
$$I = I_0\left(e^{eV/k_BT} - 1\right),$$
the Shockley diode equation. Level A as a model; Level C for real devices (recombination, series resistance).

**Worked example — carrier concentration in silicon.** For silicon at $T = 300$ K, $E_g = 1.12$ eV, $N_c = 2.8\times10^{19}$ cm⁻³, $N_v = 1.04\times10^{19}$ cm⁻³, intrinsic carrier concentration $n_i = 1.0\times10^{10}$ cm⁻³. For an n-type sample with donor concentration $N_D = 10^{16}$ cm⁻³: $n \approx N_D = 10^{16}$ cm⁻³, $p = n_i^2/n = 10^{20}/10^{16} = 10^4$ cm⁻³ — the minority carrier concentration is tiny. The Fermi level is $E_F - E_i = k_BT\ln(n/n_i) = 0.0259 \times \ln(10^{16}/10^{10}) = 0.0259 \times 13.8 = 0.357$ eV above the intrinsic level. Level A; this is the basis of semiconductor device physics (→ D13/D27).

**Figure description.** *Figure 9.2 (semiconductor physics)*: three panels showing (a) the band structure of silicon with conduction band $E_c$, valence band $E_v$, and Fermi level $E_F$; (b) the pn junction band diagram showing the depletion region and built-in potential; (c) the I–V characteristic of a diode showing the exponential turn-on at $V \approx 0.7$ V.

## 9.3 Chemical equilibrium and reaction engineering

**Equilibrium constants** (§7.10). The equilibrium constant $K = e^{-\Delta G^\circ/RT}$ determines the composition of a reaction mixture at equilibrium. In chemical engineering, this is used to design reactors and separation processes. Level A.

**Reaction rates.** The rate of a reaction is determined by transition state theory: $k = \frac{k_BT}{h}e^{-\Delta G^\ddagger/RT}$ where $\Delta G^\ddagger$ is the activation free energy. This connects statistical mechanics to chemical kinetics. Level A as a formula; Level C for the evaluation of $\Delta G^\ddagger$.

**Worked example — equilibrium constant for ammonia synthesis.** For N₂ + 3H₂ ⇌ 2NH₃ at $T = 700$ K, the experimental $K_p \approx 0.15$ (with $P$ in bar). The statistical mechanics calculation requires the partition functions of N₂, H₂, and NH₃ — a complex calculation involving rotational, vibrational, and electronic states. The Haber process uses high pressure and a catalyst to shift equilibrium toward NH₃ (Le Chatelier's principle). Level A as a method; Level C for the specific calculation. → D39.

**Figure description.** *Figure 9.3 (chemical equilibrium)*: a reaction coordinate diagram for ammonia synthesis showing the free energy vs reaction coordinate, with the transition state and the equilibrium position marked. An inset shows the equilibrium composition vs pressure, illustrating Le Chatelier's principle.

## 9.4 Astrophysics

**Stellar structure.** The virial theorem relates the kinetic and potential energies of a self-gravitating system: $2K + U = 0$ for a stable system. This determines the temperature of a star: $k_BT \sim GMm/R$ where $M$ is the stellar mass, $R$ the radius, and $m$ the particle mass. Level A as a theorem; Level C for detailed models.

**Degenerate matter.** In white dwarfs and neutron stars, electrons (or neutrons) are degenerate — the Fermi energy exceeds the thermal energy. The pressure is $P \propto n^{5/3}$ (nonrelativistic) or $P \propto n^{4/3}$ (relativistic), independent of temperature. This supports the star against gravitational collapse until the Chandrasekhar limit. Level A (Fermi gas); Level B for neutron-star matter (strong interactions).

**Worked example — Chandrasekhar limit.** For a white dwarf supported by electron degeneracy pressure, the maximum mass is:
$$M_{\rm Ch} = 1.44\,M_\odot \approx 2.87\times10^{30}\text{ kg},$$
independent of composition (to leading order). This is the mass above which electron degeneracy pressure cannot support the star — it collapses to a neutron star or black hole. Level A; this is one of the most important results of statistical mechanics in astrophysics (→ D32/D34).

**Figure description.** *Figure 9.4 (astrophysics)*: two panels showing (a) the mass–radius relation for white dwarfs, showing the $R \propto M^{-1/3}$ scaling and the Chandrasekhar limit; (b) the internal structure of a neutron star showing the crust, outer core, and inner core with different phases of matter.

## 9.5 Soft matter, colloids, polymers

**Colloids.** Colloidal particles (1 nm–1 µm) in a solvent exhibit Brownian motion, sedimentation, and phase transitions. The effective interactions (van der Waals, electrostatic, steric) determine the phase behavior — crystallization, gelation, glass formation. Level C as models; Level A as phenomena.

**Polymers.** Polymer chains in solution exhibit scaling behavior described by the Flory–Huggins theory and the renormalization group. The radius of gyration $R_g \propto N^\nu$ with $\nu = 0.588$ (3D self-avoiding walk) — a critical exponent of the polymer universality class. Level A for the exponent; Level C for the theory.

**Active matter.** Self-propelled particles (bacteria, synthetic microswimmers) are driven far from equilibrium. They exhibit collective motion (flocking), phase separation (motility-induced), and effective temperatures. This is an active research area (→ D50). Level D.

**Worked example — Flory–Huggins free energy.** For a polymer solution, the Flory–Huggins free energy per site is:
$$\frac{F}{k_BT} = \frac{\phi}{N}\ln\phi + (1-\phi)\ln(1-\phi) + \chi\phi(1-\phi),$$
where $\phi$ is the polymer volume fraction, $N$ the degree of polymerization, and $\chi$ the Flory–Huggins interaction parameter. The critical point is at $\phi_c = 1/(1+\sqrt{N})$ and $\chi_c = \frac{1}{2}(1 + 1/\sqrt{N})^2$. For $N = 100$: $\phi_c = 1/(1+10) = 0.091$, $\chi_c = \frac{1}{2}(1 + 0.1)^2 = 0.605$. Level A as a mean-field theory; Level C for quantitative predictions (fluctuations modify the exponents).

**Figure description.** *Figure 9.5 (soft matter)*: three panels showing (a) a colloidal crystal — a real-space image of colloidal particles arranged in a face-centered cubic lattice; (b) a polymer chain with radius of gyration $R_g$; (c) active matter — a swarm of bacteria showing collective motion.

## 9.6 Information technologies and Landauer

**Landauer bound** (§5.10). The minimum energy to erase one bit is $k_BT\ln 2 \approx 2.87\times10^{-21}$ J at 300 K. This is a fundamental limit on the energy efficiency of computation. Level A as a bound; Level B for practical achievability.

**Maxwell's demon.** The demon — a hypothetical being that sorts molecules by speed — appears to violate the second law. The resolution (Szilard, Landauer, Bennett) is that the demon must store and erase information, costing at least $k_BT\ln 2$ per bit — exactly compensating the entropy reduction. Level A as a resolution; Level B for the details of information thermodynamics.

**Stochastic computing.** Probabilistic computing uses stochastic bits (p-bits) that are 0 or 1 with tunable probability. This is a natural fit for statistical mechanics and may offer energy advantages for certain computations. Level D as a technology.

**Worked example — Landauer limit for a modern CPU.** A modern CPU performs $\sim10^{10}$ operations per second, each involving $\sim10^3$ bit operations. The minimum energy per operation is $10^3 \times k_BT\ln 2 = 10^3 \times 2.87\times10^{-21} = 2.87\times10^{-18}$ J. At $10^{10}$ ops/s, the minimum power is $2.87\times10^{-8}$ W = 28.7 nW — far below the actual power consumption ($\sim100$ W). Current technology operates $\sim10^{12}$ times above the Landauer limit. Level A as a bound; Level B for practical limits.

**Figure description.** *Figure 9.6 (information technologies)*: two panels showing (a) Maxwell's demon — a demon sorting molecules through a trapdoor, with the information cost of measurement and erasure; (b) the Landauer bound — a bit being erased, with the energy $k_BT\ln 2$ dissipated as heat.

## 9.7 Monte Carlo and molecular dynamics simulation foundations

**Monte Carlo methods.** The Metropolis algorithm [D07-B35] generates configurations with probability $\propto e^{-\beta E}$ by proposing random moves and accepting them with probability $\min(1, e^{-\beta\Delta E})$. This is exact in the limit of infinite samples — no approximation beyond statistical error. Level A as a method; implementation → D42.

**Molecular dynamics.** MD integrates Newton's equations for all particles, giving exact trajectories for a classical system. The ergodic hypothesis (if valid) ensures that time averages equal ensemble averages. Level A as a method; Level C for the ergodic assumption.

**Worked example — Metropolis acceptance rate.** For a system with energy change $\Delta E = k_BT$ (typical for a local move), the acceptance probability is $\min(1, e^{-1}) = 0.368$. For $\Delta E = 0.1k_BT$: $\min(1, e^{-0.1}) = 0.905$. For $\Delta E = 10k_BT$: $\min(1, e^{-10}) = 4.5\times10^{-5}$ — such moves are essentially never accepted. Level A; this is why Monte Carlo is efficient for local moves but struggles with large energy barriers.

**Figure description.** *Figure 9.7 (simulation foundations)*: two panels showing (a) a Monte Carlo simulation of the 2D Ising model — spin configurations at different temperatures showing the phase transition; (b) a molecular dynamics simulation of a Lennard-Jones fluid — particle trajectories showing diffusion and collisions.

## 9.8 Biophysics applications

**Protein folding.** The folding of a protein is a nonequilibrium process described by a free-energy landscape. The folded state is the global minimum; folding pathways go through intermediate states. Statistical mechanics provides the framework for analyzing folding kinetics and thermodynamics (→ D38). Level C as a model; Level A as the physical basis.

**Single-molecule force spectroscopy.** Optical tweezers and AFM pull on single molecules, measuring force-extension curves and work distributions. The Jarzynski and Crooks theorems allow extraction of free energies from nonequilibrium pulling. Level A.

**Motor proteins.** Molecular motors (myosin, kinesin, dynein) convert chemical energy (ATP hydrolysis) into mechanical work. They are stochastic machines operating far from equilibrium — their stepping is described by master equations with driven transition rates. Level C as a model; Level A as the physical basis (→ D38).

**Worked example — motor protein stepping.** For kinesin walking on microtubules, the step size is $8.2$ nm and the stall force is $\sim6$ pN. The work per step is $W = F \times d = 6\times10^{-12} \times 8.2\times10^{-9} = 4.9\times10^{-20}$ J $\approx 12k_BT$ at 300 K. The ATP hydrolysis free energy is $\Delta G \approx 20k_BT$ — so the motor operates at $\sim60\%$ efficiency. Level A; this is a remarkable example of a nanoscale machine operating near the thermodynamic limit.

**Figure description.** *Figure 9.8 (biophysics)*: three panels showing (a) a protein folding free-energy landscape with the folded state, unfolded state, and transition state; (b) an optical tweezer pulling a protein with force-extension curve; (c) a kinesin motor stepping on a microtubule with ATP hydrolysis driving the motion.

## 9.9 Future directions

**Quantum simulation.** Quantum computers and simulators may simulate quantum statistical mechanics problems (lattice gauge theory, high-temperature superconductivity) that are intractable classically. Level D.

**Tensor-network methods.** Tensor networks (MPS, PEPS) efficiently represent low-entanglement quantum states and may solve strongly correlated statistical mechanics problems. Level D (→ D42/D50).

**Machine learning.** Machine learning is being applied to discover order parameters, classify phases, and accelerate Monte Carlo sampling. Level D.

**Active matter.** The statistical mechanics of active matter is an emerging field with applications to biology, robotics, and materials science. Level D (→ D50).

**Figure description.** *Figure 9.9 (future directions)*: a schematic showing the intersection of statistical mechanics with quantum computing, tensor networks, machine learning, and active matter, with arrows indicating the flow of ideas and methods.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS

## 10.1 Rigorous ergodic results

**Ruelle–Sinai results.** For hard-sphere systems, rigorous proofs of ergodicity exist (Sinai 1963, 1970; Chernov–Sinai). For generic Hamiltonian systems, ergodicity is not proven — KAM islands of regular motion coexist with chaotic seas. Level A for hard spheres; Level C for generic systems (→ D49).

**KAM theorem.** The Kolmogorov–Arnold–Moser theorem states that for sufficiently small perturbations of integrable systems, most invariant tori survive — the system is *not* ergodic. The measure of chaotic trajectories increases with perturbation strength, but complete ergodicity requires the perturbation to exceed a threshold. Level A as a theorem; Level C for its implications for statistical mechanics.

**Worked example — KAM islands in a pendulum.** For a pendulum with weak damping and driving, the phase space shows a mixture of regular islands (periodic orbits) and chaotic seas. The islands correspond to resonant orbits; the chaotic sea is where ergodicity holds. As the driving strength increases, the islands shrink and the chaotic sea grows. Level A; this is why "effective ergodicity" — ergodicity on the chaotic component — is the relevant concept for statistical mechanics.

**Figure description.** *Figure 10.1 (ergodic results)*: a Poincaré section of a perturbed pendulum showing (a) regular islands (closed curves) and chaotic seas (scattered points); (b) the same section at higher perturbation showing larger chaotic regions; (c) a schematic of the KAM theorem — invariant tori surviving under perturbation.

## 10.2 Quantum chaos and eigenstate thermalization hypothesis (ETH)

**Quantum chaos.** Quantum systems with classically chaotic counterparts exhibit level repulsion (Wigner–Dyson statistics) and eigenfunction delocalization. The Bohigas–Giannoni–Schmit conjecture states that the spectral statistics of quantum chaotic systems match those of random matrix theory. Level B as a conjecture; Level A for specific systems.

**ETH.** The eigenstate thermalization hypothesis states that for a chaotic quantum system, individual energy eigenstates $|n\rangle$ satisfy:
$$\langle n|A|n\rangle = A_{\rm micro}(E_n), \quad \langle n|A|m\rangle \sim e^{-S(E)/2} \text{ for } n \neq m,$$
where $A_{\rm micro}$ is the microcanonical average and $S(E)$ the entropy. This implies that a single eigenstate encodes thermal equilibrium — no ensemble needed. Level D as a hypothesis (strongly supported numerically); Level B for rigorous results in specific models.

**Worked example — ETH in a spin chain.** For a 1D spin chain with $N = 10$ spins (Hilbert space dimension $2^{10} = 1024$), the ETH predicts that the diagonal matrix elements $\langle n|\sigma^z_i|n\rangle$ fluctuate around the microcanonical average with variance $\sim e^{-S}$. Numerical studies confirm this for chaotic spin chains but find violations for integrable systems (where conserved quantities prevent thermalization). Level D; this is an active research area (→ D26).

**Figure description.** *Figure 10.2 (quantum chaos and ETH)*: two panels showing (a) the energy level spacing distribution $P(s)$ for a chaotic system (Wigner–Dyson, $P(s) \propto s e^{-s^2}$) vs integrable system (Poisson, $P(s) \propto e^{-s}$); (b) the diagonal matrix elements $\langle n|A|n\rangle$ vs energy $E_n$ for a chaotic system, showing the smooth microcanonical average with small fluctuations.

## 10.3 Exactly solvable models

**1D Ising model.** The 1D Ising model with nearest-neighbor interactions is exactly solvable by transfer matrix methods. The partition function is $Z = \lambda_+^N + \lambda_-^N$ where $\lambda_\pm = e^K \pm e^{-K}$ and $K = \beta J$. There is no phase transition at finite $T$ in 1D — the correlation length $\xi = -1/\ln(\tanh K)$ diverges only as $T \to 0$. Level A (Onsager 1944 for 2D; Kaufman 1949 [D07-B92]; Baxter [D07-B67]).

**Hard rods (Tonks gas).** A 1D gas of hard rods of length $\sigma$ is exactly solvable — the partition function is that of a lattice gas with exclusion. The equation of state is $P = \frac{nk_BT}{1 - n\sigma}$ — diverging as $n \to 1/\sigma$ (close packing). Level A; this is the 1D analogue of the van der Waals equation.

**Bethe ansatz.** For integrable quantum systems (1D Bose gas with delta-function interactions, XXZ spin chain), the Bethe ansatz gives exact eigenstates and thermodynamics. The Lieb–Liniger model (1D Bose gas) is exactly solvable and shows a crossover from ideal gas to impenetrable bosons (Tonks–Girardeau limit). Level A for the solution; Level D for extensions to non-integrable systems.

**Worked example — 1D Ising model.** For the 1D Ising model with $J = 1$ meV, $N = 1000$ spins, $T = 10$ K: $K = J/(k_BT) = 10^{-3}/(1.381\times10^{-23} \times 10) = 10^{-3}/1.381\times10^{-22} = 7.24\times10^{18}$ — essentially infinite, so the system is fully ordered. At $T = 100$ K: $K = 7.24\times10^{17}$ — still ordered. At $T = 10^4$ K: $K = 7.24\times10^{15}$ — still ordered. The 1D Ising model has $T_c = 0$ — no finite-temperature phase transition. Level A; this is why 1D systems are qualitatively different from 2D and 3D.

**Figure description.** *Figure 10.3 (exactly solvable models)*: three panels showing (a) the 1D Ising model — a chain of spins with nearest-neighbor interactions, showing the transfer matrix $T$ and its eigenvalues; (b) hard rods — a 1D gas of rods with excluded volume, showing the equation of state $P = nk_BT/(1 - n\sigma)$; (c) the Bethe ansatz — a schematic of the rapidity variables and the Bethe equations for the Lieb–Liniger model.

## 10.4 Field-theoretic methods and ε-expansion

**Landau–Ginzburg–Wilson functional.** The partition function is written as a functional integral over the order parameter $\phi(\mathbf{r})$:
$$Z = \int\mathcal{D}\phi\,\exp\left(-\int d^dr\left[\frac{1}{2}(\nabla\phi)^2 + \frac{r}{2}\phi^2 + \frac{u}{4!}\phi^4\right]\right),$$
where $r \propto T - T_c$ and $u$ is the interaction strength. This is the foundation of field-theoretic RG. Level A as a formalism; Level C for specific calculations.

**ε-expansion.** The RG flow equations for $r$ and $u$ are solved perturbatively in $\epsilon = 4 - d$. The fixed point is at $u^* \propto \epsilon$ and $r^* \propto \epsilon$; the critical exponents are expanded in powers of $\epsilon$. For $d = 3$ ($\epsilon = 1$), the expansion is asymptotic — the optimal truncation gives approximate values. Level B (Level A for $d = 4 - \epsilon$ with $\epsilon \ll 1$).

**Worked example — ε-expansion for 3D Ising.** The correlation length exponent to first order in $\epsilon$:
$$\nu = \frac{1}{2} + \frac{\epsilon}{12} + O(\epsilon^2).$$
For $d = 3$ ($\epsilon = 1$): $\nu \approx 0.583$. To second order: $\nu \approx 0.540$. The exact value (conformal bootstrap) is $\nu = 0.630$. The ε-expansion is asymptotic — it does not converge, but the optimal truncation gives a reasonable estimate. Level B; this shows both the power and limitation of perturbative RG.

**Figure description.** *Figure 10.4 (field-theoretic RG)*: a diagram showing the RG flow in the $(r, u)$ plane, with the Gaussian fixed point at $(0,0)$ and the Wilson–Fisher fixed point at $(r^*, u^*)$. Flow lines converge to the Wilson–Fisher fixed point for $d < 4$; the critical surface is marked.

## 10.5 Stochastic thermodynamics: derivations

**Jarzynski equality derivation.** For a system driven by a protocol $\lambda(t)$ from $0$ to $\tau$, the work done is $W = \int_0^\tau dt\,\dot\lambda\,\partial H/\partial\lambda$. The Jarzynski equality $\langle e^{-\beta W}\rangle = e^{-\beta\Delta F}$ follows from the detailed balance of the underlying dynamics. Level A as a theorem; the derivation requires the fluctuation theorem for entropy production.

**Crooks theorem derivation.** The Crooks theorem $P_F(W)/P_R(-W) = e^{\beta(W - \Delta F)}$ follows from the time-reversal symmetry of the dynamics. Integrating over $W$ gives the Jarzynski equality. Level A.

**Sagawa–Ueda generalization.** For feedback control (Maxwell's demon), the generalized Jarzynski equality is $\langle e^{-\beta(W - \Delta F - k_BT I)}\rangle = 1$ where $I$ is the mutual information gained by the demon. This shows that information can be used to extract work, but the cost of acquiring the information compensates. Level A as a theorem; Level B for experimental verification.

**Worked example — Sagawa–Ueda for a feedback-controlled particle.** For a particle in a harmonic trap with feedback that measures its position and applies a force, the mutual information $I$ between measurement and state is $I = \frac{1}{2}\ln(1 + \sigma_m^2/\sigma_x^2)$ where $\sigma_m$ is the measurement noise and $\sigma_x$ the position variance. For $\sigma_m = \sigma_x$: $I = \frac{1}{2}\ln 2 = 0.35$ bits. The maximum work extractable is $W_{\max} = k_BT I = 0.35k_BT$ — the Landauer bound for the information gained. Level A; this is the quantitative link between information and work.

**Figure description.** *Figure 10.5 (stochastic thermodynamics)*: a diagram showing the Jarzynski equality as a "bridge" between nonequilibrium work $W$ and equilibrium free energy $\Delta F$. The Crooks theorem is shown as a ratio of forward and reverse work distributions crossing at $W = \Delta F$. The Sagawa–Ueda generalization adds the information term $k_BT I$.

## 10.6 Dynamic critical phenomena

**Dynamic scaling.** Near $T_c$, the dynamics slows down — the relaxation time $\tau \propto |t|^{-z\nu}$ where $z$ is the dynamic critical exponent. This is *critical slowing down*. Level A as a definition; Level B for the values of $z$.

**Model A/B/H.** Hohenberg–Halperin classification of dynamical universality classes: Model A (non-conserved order parameter, e.g., Ising model with Glauber dynamics), Model B (conserved order parameter, e.g., binary alloy with Kawasaki dynamics), Model H (coupled to conserved momentum, e.g., liquid–vapor critical point). Each has a different $z$. Level A as a classification; Level B for the values.

**Worked example — critical slowing down for 3D Ising.** For the 3D Ising model with Model A dynamics, $z \approx 2.02$ and $\nu \approx 0.630$. At $t = 10^{-3}$: $\tau = \tau_0 |t|^{-z\nu} = \tau_0 (10^{-3})^{-1.27} = \tau_0 \times 6300$. If $\tau_0 \sim 10^{-12}$ s (microscopic time), $\tau \sim 6$ µs — measurable. At $t = 10^{-6}$: $\tau \sim 6$ ms — critical slowing down is dramatic. Level B; this is why critical dynamics is hard to simulate.

**Figure description.** *Figure 10.6 (dynamic critical phenomena)*: two panels showing (a) the relaxation time $\tau$ vs $|t|$ on a log-log plot with slope $-z\nu$; (b) the dynamic structure factor $S(k,\omega)$ vs $\omega$ for different $k$, showing the scaling collapse $S(k,\omega) = k^{-2+\eta}f(\omega/k^z)$.

## 10.7 Large-deviation theory and fluctuation theorems

**Large deviations.** The probability of a rare fluctuation of an observable $A$ is $P(A = a) \sim e^{-N I(a)}$ where $I(a)$ is the rate function. The scaled cumulant generating function (SCGF) is $\lambda(k) = \lim_{N\to\infty}\frac{1}{N}\ln\langle e^{kNA}\rangle$, and $I(a) = \sup_k[ka - \lambda(k)]$ (Legendre transform). Level A as a framework; Level B for specific systems.

**Fluctuation theorems as large deviations.** The Jarzynski, Crooks, and Gallavotti–Cohen theorems are large-deviation relations for the work or entropy production. The SCGF of the entropy production is $\lambda(s) = \ln\langle e^{s\Sigma}\rangle$, and the fluctuation theorem states $\lambda(s) = \lambda(1-s)$ — a symmetry of the SCGF. Level A as a theorem; Level B for its regime of validity.

**Worked example — large deviations for coin flips.** For $N$ fair coin flips, the probability of getting $n$ heads is $P(n) = \binom{N}{n}2^{-N}$. The rate function for the fraction $x = n/N$ is $I(x) = x\ln(2x) + (1-x)\ln(2(1-x))$ — the binary entropy function. At $x = 0.5$: $I = 0$ (typical); at $x = 0.6$: $I = 0.6\ln 1.2 + 0.4\ln 0.8 = 0.109$; at $x = 0.7$: $I = 0.7\ln 1.4 + 0.3\ln 0.6 = 0.367$. The probability of $x = 0.7$ is $e^{-NI(0.7)} = e^{-0.367N}$ — exponentially small. Level A; this is the simplest example of large-deviation theory.

**Figure description.** *Figure 10.7 (large deviations)*: two panels showing (a) the rate function $I(x)$ vs $x$ for coin flips, showing the minimum at $x = 0.5$ and the convex shape; (b) the SCGF $\lambda(k)$ vs $k$ for the entropy production, showing the symmetry $\lambda(s) = \lambda(1-s)$.

## 10.8 Glasses and disordered systems

**Glass transition.** Glasses are amorphous solids formed by rapid cooling. The glass transition is not a true phase transition — it is a dynamical crossover where the relaxation time exceeds the experimental timescale. The mode-coupling theory (MCT) describes the approach to the glass transition as a dynamical critical phenomenon with $z = 2$ (or $z \approx 2.5$ in practice). Level C as a theory; Level D for the fundamental mechanism (RFOT vs dynamic facilitation).

**Edwards measure.** For granular materials and glasses, the Edwards measure assumes that all mechanically stable configurations are equally probable — a microcanonical-like ensemble for jammed states. This is a Level-C hypothesis with mixed success.

**Spin glasses.** Disordered magnetic systems with random couplings exhibit frustration and a complex energy landscape. The Sherrington–Kirkpatrick model is exactly solvable in the mean-field limit (Parisi solution), showing replica symmetry breaking. Level A for the solution; Level C for finite-dimensional systems.

**Worked example — mode-coupling theory for glass transition.** For a hard-sphere glass, MCT predicts a critical packing fraction $\phi_c \approx 0.516$ where the relaxation time diverges as $\tau \propto (\phi_c - \phi)^{-\gamma}$ with $\gamma \approx 2.5$. In practice, glasses form at $\phi \approx 0.58$–$0.60$ (random close packing) — above the MCT prediction. This discrepancy is one of the open problems in glass theory. Level C; → D26/D50.

**Figure description.** *Figure 10.8 (glasses and disordered systems)*: three panels showing (a) the glass transition — a plot of relaxation time $\tau$ vs temperature $T$ showing the super-Arrhenius divergence at $T_g$; (b) the energy landscape of a spin glass — a complex landscape with many local minima; (c) the Edwards measure — a schematic of mechanically stable configurations (jammed states) in a granular system.

## 10.9 Topological and geometric phases; topological defects

**Topological defects.** Phase transitions can create topological defects — vortices, domain walls, dislocations, monopoles — that are stable because they cannot be removed by local deformations. The Kibble–Zurek mechanism predicts the density of defects formed during a rapid quench through $T_c$: $n_{\rm defect} \propto \tau_Q^{-d\nu/(1+z\nu)}$ where $\tau_Q$ is the quench time. Level A as a mechanism; Level B for quantitative predictions.

**Worked example — Kibble–Zurek for superfluid helium.** For $^4$He quenched through $T_\lambda$ at rate $dT/dt = 10^6$ K/s, the defect density is $n \sim \xi_0^{-3}(\tau_Q/\tau_0)^{-3\nu/(1+z\nu)}$ where $\tau_Q = T_c/(dT/dt) = 2.17/10^6 = 2.17\times10^{-6}$ s, $\nu \approx 0.671$, $z \approx 2$. $n \sim (10^{-10})^{-3}(2.17\times10^{-6}/10^{-12})^{-1.6} = 10^{30}(2.17\times10^6)^{-1.6} = 10^{30} \times 4.3\times10^{-11} = 4.3\times10^{19}$ m⁻³ — about $4\times10^{19}$ vortices per m³. Level B; this is consistent with experimental observations of vortex formation in quenched helium.

**Figure description.** *Figure 10.9 (topological defects)*: three panels showing (a) a vortex in a superfluid — a quantized circulation around a core; (b) a domain wall in an Ising model — a line separating up and down domains; (c) the Kibble–Zurek mechanism — domains forming during a quench, with defects at the boundaries.

## 10.10 Quantum information link: entanglement entropy

**Entanglement entropy.** For a quantum system divided into subsystems $A$ and $B$, the entanglement entropy is $S_A = -\mathrm{Tr}\rho_A\ln\rho_A$ where $\rho_A = \mathrm{Tr}_B\rho$ is the reduced density matrix. At a quantum critical point, $S_A$ scales as $S_A \propto \ln L$ (1D) or $S_A \propto L^{d-1}$ (higher-D area law). Level A as a definition; Level B for the scaling (conformal field theory).

**Thermofield double.** The thermofield double is a purification of the thermal density matrix $\rho_\beta = e^{-\beta H}/Z$ — a pure state in a doubled Hilbert space that encodes thermal equilibrium as entanglement. This connects quantum information to thermal physics (→ D24/D25). Level B as a framework.

**Worked example — entanglement entropy for a 1D critical system.** For a 1D conformal field theory at a critical point, the entanglement entropy of a segment of length $L$ is $S_A = \frac{c}{3}\ln(L/a) + \text{const}$ where $c$ is the central charge and $a$ the lattice spacing. For the Ising model ($c = 1/2$) with $L = 100a$: $S_A = \frac{1}{6}\ln(100) = \frac{1}{6} \times 4.6 = 0.77$ — a small but nonzero entanglement. For $L = 10^4a$: $S_A = \frac{1}{6}\ln(10^4) = \frac{1}{6} \times 9.2 = 1.53$. Level A for the formula; Level B for the central charge values.

**Figure description.** *Figure 10.10 (entanglement entropy)*: two panels showing (a) a quantum system divided into subsystems $A$ and $B$ with the entanglement entropy $S_A$; (b) the scaling of $S_A$ vs $L$ for a 1D critical system, showing the logarithmic scaling $S_A \propto \ln L$.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        07 — Statistical Mechanics
CURRENT DOCUMENT ID:   PHYS-D07
CURRENT PART:          9 complete + Part 10 complete; Parts 1–10 done
CURRENT CHAPTER:       Part 9 Applications & Technology +
                       Part 10 Advanced & Specialized Topics
COMPLETED SECTIONS:    Part 9 §§9.1–9.9 (plasma & fusion: Vlasov equation,
                       Debye shielding worked example; semiconductors:
                       doping, pn junction, Shockley diode, Si carrier
                       concentration worked; chemical equilibrium & reaction
                       engineering; astrophysics: virial theorem, degenerate
                       matter, Chandrasekhar limit; soft matter/colloids/
                       polymers: Flory–Huggins worked example; information
                       technologies & Landauer: Maxwell's demon, Landauer
                       limit for CPU worked example; simulation foundations:
                       Metropolis acceptance worked example; biophysics:
                       protein folding, single-molecule, motor proteins with
                       kinesin worked example; future directions); Part 10
                       §§10.1–10.10 (rigorous ergodic results: Ruelle–Sinai,
                       KAM; quantum chaos/ETH; exactly solvable models: 1D
                       Ising, hard rods, Bethe ansatz; field-theoretic RG &
                       ε-expansion worked example; stochastic thermodynamics
                       derivations: Jarzynski, Crooks, Sagawa–Ueda with
                       worked feedback example; dynamic critical phenomena:
                       model A/B/H, critical slowing down worked example;
                       large-deviation theory & SCGF with coin-flip worked
                       example; glasses & disordered systems: MCT, Edwards
                       measure, spin glasses with worked φ_c; topological
                       defects: Kibble–Zurek worked example for He-4;
                       entanglement entropy & thermofield double)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 11–15 (see TOC_AND_ALLOCATION.md):
                       Part 11 Comparative Analysis; Part 12 Open Problems;
                       Part 13 Reference Archive; Part 14 Critical Synthesis;
                       Part 15 Bibliography
APPROXIMATE WORD COUNT: ~10,500 this installment; cumulative ~55,444 of 75,000
                       (~74%) — verified with wc -w
SOURCES CONSULTED:     Tier-1: [D07-B08], [D07-B13]–[D07-B16], [D07-B28]–
                       [D07-B29], [D07-B35]–[D07-B42], [D07-B44]–[D07-B49],
                       [D07-B57], [D07-B60], [D07-B63]–[D07-B67], [D07-B71],
                       [D07-B73]–[D07-B80], [D07-B84]–[D07-B90],
                       [D07-B92]–[D07-B94]; textbooks [D07-B52]–[D07-B56],
                       [D07-B60]–[D07-B66], [D07-B68]–[D07-B71],
                       [D07-B73]–[D07-B90]
EQUATIONS DOCUMENTED:  Vlasov equation; Debye length λ_D (worked: fusion
                       plasma, 21.8 µm); semiconductor n/p carrier formulas;
                       Shockley diode I = I₀(e^{eV/kT}−1); Si carrier
                       concentration (worked: n = 10¹⁶ cm⁻³, p = 10⁴ cm⁻³);
                       chemical equilibrium K = e^{−ΔG°/RT}; reaction rate
                       k = (k_BT/h)e^{−ΔG‡/RT}; virial theorem 2K + U = 0;
                       Chandrasekhar limit M_Ch = 1.44 M_⊙; Flory–Huggins
                       free energy (worked: N = 100, φ_c = 0.091, χ_c = 0.605);
                       Landauer E = k_BT ln 2 (worked: CPU, 28.7 nW minimum);
                       Metropolis acceptance min(1, e^{−βΔE}) (worked:
                       ΔE = k_BT → 0.368); Ruelle–Sinai ergodicity; KAM
                       theorem; ETH ⟨n|A|n⟩ = A_micro(E_n); 1D Ising transfer
                       matrix; hard rods P = nk_BT/(1−nσ); Bethe ansatz;
                       LGW functional; ε-expansion ν (worked: 3D Ising,
                       ν ≈ 0.583 first order vs exact 0.630); Jarzynski
                       derivation; Crooks derivation; Sagawa–Ueda
                       ⟨e^{−β(W−ΔF−kTMI)}⟩ = 1 (worked: I = 0.35 bits →
                       W_max = 0.35k_BT); dynamic scaling τ ∝ |t|^{−zν}
                       (worked: 3D Ising Model A, z ≈ 2.02); model A/B/H;
                       large-deviation P(A=a) ~ e^{−NI(a)}; SCGF λ(k);
                       fluctuation theorem λ(s) = λ(1−s) (worked: coin flips,
                       I(0.7) = 0.367); MCT τ ∝ (φ_c−φ)^{−γ} (worked:
                       φ_c ≈ 0.516 vs RCP 0.58–0.60); Kibble–Zurek
                       n_defect ∝ τ_Q^{−dν/(1+zν)} (worked: He-4 quench,
                       4×10¹⁹ m⁻³); entanglement entropy S_A = (c/3)ln(L/a)
                       (worked: Ising c = 1/2, L = 100a → S_A = 0.77)
IMPORTANT CONCEPTS ESTABLISHED: plasma kinetic theory & fusion; semiconductor
                       device physics; chemical engineering; astrophysical
                       applications (virial, degenerate matter, Chandrasekhar);
                       soft matter & polymers; information thermodynamics &
                       Landauer; simulation methods; biophysics; rigorous
                       ergodic results & KAM; quantum chaos & ETH; exactly
                       solvable models; field-theoretic RG & ε-expansion;
                       stochastic thermodynamics derivations; dynamic critical
                       phenomena; large-deviation theory; glasses & spin
                       glasses; topological defects & Kibble–Zurek;
                       entanglement entropy
CROSS-REFERENCES CREATED: D03 (math), D04/D41 (measurement), D06
                       (thermodynamics), D13/D27 (semiconductor/phonon),
                       D20/D21/D24/D25 (quantum mechanics, field theory,
                       quantum info), D26 (condensed matter), D28/D29 (materials/
                       superconductivity), D32/D33/D34 (astrophysics/cosmology),
                       D36 (plasma), D38 (biophysics), D39 (chemical),
                       D42 (simulation), D49 (chaos), D50 (active matter)
UNRESOLVED RESEARCH QUESTIONS: rigorous ETH proofs; RG beyond ε-expansion
                       (conformal bootstrap); glass transition theory; active
                       matter statistical mechanics; quantum simulation of
                       statistical systems
KNOWN ERRORS REQUIRING REVIEW: Part 3 section numbering — content sections were
                       numbered §3.1–§3.13 in Installment 02 while TOC §3.11 is
                       the misconceptions catalog; this installment labels the
                       catalog "§3.11" per TOC, producing a duplicate section
                       number with Installment 02's §3.11 (correlation/response).
                       Renumbering deferred to Part 13 archive pass.
EXACT NEXT GENERATION TASK: Write PHYS-D07-Inst-09.md — Parts 11–15
                       (Comparative Analysis vs D06/D02/D20/D26/D49/D42/D50;
                       Open Problems & Research Frontiers; Reference &
                       Technical Archive; Critical Synthesis; Bibliography)
```
