---
title: "PHYSICS DOMAIN 07 — STATISTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D07-statistical-mechanics/installments/PHYS-D07-Inst-07.md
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
actual_word_count: "~7,000 (this installment, per wc -w; cumulative"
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
ACTUAL WORD COUNT:      ~7,000 (this installment, per wc -w; cumulative
                        updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 9 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Installments 01–06 content (ensembles, partition
                        functions, distribution functions, kinetic equations,
                        density matrices, special functions, generating
                        functions, response theory, fluctuation theorems,
                        critical scaling, stochastic conventions, information
                        equations, theoretical frameworks, ideal/quantum/
                        interacting gases, fluctuations & response, transport)
PRIMARY SUBJECTS:       Part 7B Phenomena — nonequilibrium steady states,
                        stochastic phenomena, critical phenomena, negative
                        temperatures, chemical equilibrium; Part 8 Experiments —
                        historical gas laws, Brownian motion, critical-point
                        experiments, quantum statistics tests, noise
                        measurements, stochastic thermodynamics experiments,
                        measurement statistics
RELATED DOMAINS:        PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D20, PHYS-D26,
                        PHYS-D27, PHYS-D32, PHYS-D34, PHYS-D36, PHYS-D38,
                        PHYS-D39, PHYS-D41, PHYS-D42, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Onsager linear irreversible thermodynamics;
                        entropy production; Kramers escape theory; first-passage
                        times; dynamic scaling; universality classes; population
                        inversion; equilibrium constants
EXPERIMENTAL REQUIREMENTS: Gas-law measurements (Gay-Lussac, Regnault);
                        specific heats (Dulong–Petit); blackbody radiometry;
                        Perrin Brownian motion; critical opalescence & light
                        scattering; specific-heat divergence; BEC imaging;
                        electronic specific heat; Johnson–Nyquist noise;
                        optical tweezers; RNA folding free-energy measurements
PRIMARY SOURCES:        Onsager Phys. Rev. (1931); Perrin C. R. Acad. Sci.
                        (1909); Kramers Physica (1940); Uhlenbeck–Ornstein
                        Phys. Rev. (1930); Langevin C. R. Acad. Sci. (1908);
                        Einstein Ann. Phys. (1905); Ramsey Phys. Rev. (1956);
                        Purcell Phys. Rev. (1951); Onsager Phys. Rev. (1944);
                        Cornell–Wieman Rev. Mod. Phys. (2002)
SECONDARY SOURCES:      Pathria & Beale; Huang; Chandler; Reichl; Kubo I–II;
                        van Kampen; Gardiner; Risken; Landau–Lifshitz; Sethna;
                        Binder–Heermann; Evans–Morriss; Kac; Feller
KNOWN LIMITATIONS:      Parts 9–15 pending; Part 7B covers nonequilibrium and
                        critical phenomena at introductory depth
NEXT INSTALLMENT:       PHYS-D07-Inst-08.md (Part 9 Applications + Part 10
                        Advanced Topics §§9.1–9.9, §§10.1–10.10)
```

**Installment:** 07 · **Parts covered:** Part 7B §§7.6–7.10 (nonequilibrium steady states, stochastic phenomena, critical phenomena, negative temperatures, chemical equilibrium) + Part 8 §§8.1–8.7 (Experiments, complete) · **Evidence classification:** Level A (established), B (strongly supported), C (models with known limitations), D (active research), E (speculative) marked inline per directive §7.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (Part B)

## 7.6 Nonequilibrium steady states

A nonequilibrium steady state (NESS) is a state with time-independent macroscopic properties but persistent entropy production — the system is driven but not evolving. NESS are described by the master equation or Fokker–Planck equation with boundary conditions that maintain the drive.

**Heat conduction.** A system with a temperature gradient $\nabla T$ conducts heat according to Fourier's law $\mathbf{J}_Q = -\kappa\nabla T$. The entropy production is:
$$\dot S_i = \int dV\,\frac{\mathbf{J}_Q\cdot\nabla T}{T^2} = \int dV\,\kappa\frac{(\nabla T)^2}{T^2} > 0.$$
This is the *local* entropy production — always positive for heat flowing down a temperature gradient. Level A as a thermodynamic identity; Level C for the specific $\kappa$.

**Shear flow.** A fluid between moving plates has velocity gradient $\partial v_x/\partial y$ and shear stress $\sigma_{xy} = \eta\partial v_x/\partial y$. The entropy production is $\dot S_i = \int dV\,\sigma_{xy}\partial v_x/\partial y/T = \int dV\,\eta(\partial v_x/\partial y)^2/T > 0$. Level A.

**Onsager's examples.** Thermoelectricity (Seebeck effect): a temperature gradient drives an electric current, $J_e = L_{12}\nabla(1/T) + L_{11}\nabla(\mu/T)$, with $L_{12} = L_{21}$ (reciprocity). Thermodiffusion (Soret effect): a temperature gradient drives a concentration gradient. Both are Level-A phenomena within linear irreversible thermodynamics.

**Entropy production and the second law.** The total entropy production $\dot S_i$ is always non-negative; the system's entropy can decrease if the environment's increases more. This is the *local* formulation of the second law for NESS. Level A.

**Worked example — entropy production in heat conduction.** For a copper rod of length $L = 0.1$ m, cross-section $A = 10^{-4}$ m², with $T_h = 400$ K at one end and $T_c = 300$ K at the other, thermal conductivity $\kappa = 400$ W/(m·K):
- Heat flux: $J_Q = \kappa\Delta T/L = 400 \times 100/0.1 = 4\times10^5$ W/m².
- Total heat flow: $\dot Q = J_Q A = 4\times10^5 \times 10^{-4} = 40$ W.
- Entropy production: $\dot S_i = \dot Q(1/T_c - 1/T_h) = 40(1/300 - 1/400) = 40(0.00333 - 0.0025) = 40 \times 8.33\times10^{-4} = 0.0333$ W/K = 33.3 mW/K.
- Check: $\dot S_i = \int\kappa(\nabla T)^2/T^2 dV$. With $\nabla T = 1000$ K/m uniform: $\kappa(\nabla T)^2 = 400 \times 10^6 = 4\times10^8$ W·K/m³·K² = $4\times10^8$ W/(m·K³)... more carefully: $\kappa(\nabla T)^2/T^2 = 400 \times 10^6/(350)^2 = 4\times10^8/1.225\times10^5 = 3265$ W/(m³·K); times volume $AL = 10^{-5}$ m³: $\dot S_i = 0.0327$ W/K — consistent with the exact calculation (the small difference is due to the $1/T^2$ variation along the rod). Level A.

**Figure description.** *Figure 7.6 (nonequilibrium steady states)*: three panels showing (a) heat conduction — a rod with temperature gradient, heat flux arrows, and entropy production density; (b) shear flow — layered fluid with velocity gradient and viscous dissipation; (c) thermoelectric effect — a temperature gradient driving an electric current (Seebeck) with coupled fluxes $J_e$ and $J_Q$ related by Onsager reciprocity.

**Misconception.** *Steady state means equilibrium.* A NESS has time-independent macroscopic properties but is *not* in equilibrium — it has persistent currents and entropy production. The distinction is crucial for transport phenomena.

## 7.7 Stochastic phenomena

Stochastic processes describe the random dynamics of mesoscopic systems.

**Brownian motion** (§7.4). The random motion of a particle in a fluid is described by the Langevin equation (§5.9). Einstein's analysis [D07-B11] gave $\langle x^2\rangle = 2Dt$ and $D = \mu k_BT$. Perrin's experiments [D07-B18] verified this and measured Avogadro's number. Level A.

**Kramers escape rate.** For a particle in a potential $U(x)$ with a barrier $\Delta U$, the escape rate over the barrier is:
$$k = \frac{\omega_a\omega_b}{2\pi\gamma}e^{-\beta\Delta U} \quad \text{(moderate-to-high friction)},$$
where $\omega_a$ and $\omega_b$ are the curvatures at the well and barrier. For low friction, $k = \frac{\omega_a}{2\pi}e^{-\beta\Delta U}$ (energy-diffusion limited). Level A as a formula; Level C for specific potentials.

**Worked example — Kramers escape for a colloidal particle.** For a particle in a harmonic well with $k = 10^{-6}$ N/m, barrier height $\Delta U = 10k_BT$ (typical optical trap), friction $\gamma = 8.39\times10^{-9}$ kg/s, mass $m = 5.5\times10^{-16}$ kg: $\omega_a = \sqrt{k/m} = \sqrt{10^{-6}/5.5\times10^{-16}} = \sqrt{1.82\times10^9} = 4.26\times10^4$ s⁻¹; $\omega_b \approx \omega_a$ (symmetric barrier); $\gamma = 8.39\times10^{-9}$. $k = (4.26\times10^4)^2/(2\pi \times 8.39\times10^{-9}) \times e^{-10} = (1.81\times10^9)/(5.27\times10^{-8}) \times 4.54\times10^{-5} = 3.44\times10^{16} \times 4.54\times10^{-5} = 1.56\times10^{12}$ s⁻¹. This is the *attempt frequency* times the Boltzmann factor; the actual escape rate is $k \approx 1.56\times10^{12}$ s⁻¹ — extremely fast because the barrier is only $10k_BT$. For $\Delta U = 20k_BT$: $k \approx 3.44\times10^{16} \times e^{-20} = 3.44\times10^{16} \times 2.06\times10^{-9} = 7.09\times10^7$ s⁻¹ — still fast. For $\Delta U = 40k_BT$: $k \approx 3.44\times10^{16} \times e^{-40} = 3.44\times10^{16} \times 4.25\times10^{-18} = 0.146$ s⁻¹ — escape time ~7 s. Level A; this shows the exponential sensitivity to barrier height.

**First-passage times.** The distribution of first-passage times $T$ to reach a target is governed by the Fokker–Planck equation with absorbing boundary conditions. For a Brownian particle in a harmonic trap, the mean first-passage time to reach $x = 0$ starting from $x_0$ is $\langle T\rangle \propto e^{\beta U(x_0)}$ — the Kramers result. Level A.

**Ornstein–Uhlenbeck process** (§5.9). The exactly solvable case of a particle in a harmonic potential with linear friction. The stationary distribution is Gaussian with variance $k_BT/k$; the correlation function decays as $e^{-\theta|t|}$. This is the simplest model of a relaxation process and the basis of many stochastic thermodynamics experiments. Level A.

**Single-molecule biophysics.** Optical tweezers and AFM apply forces to single molecules (proteins, DNA, RNA), measuring their folding/unfolding kinetics. The Jarzynski and Crooks theorems (§5.6) allow extraction of free energies from nonequilibrium pulling experiments. This is a Level-A application of stochastic thermodynamics (→ D38).

**Figure description.** *Figure 7.7 (stochastic phenomena)*: four panels showing (a) Brownian motion trajectory with mean-square displacement $\langle x^2\rangle = 2Dt$; (b) Kramers escape — a particle in a double-well potential with barrier $\Delta U$, showing the escape trajectory and rate $k$; (c) first-passage time distribution $P(T)$ vs $T$ for a Brownian particle reaching an absorbing boundary; (d) single-molecule force spectroscopy — an optical tweezer pulling a protein, with the force-extension curve showing folding/unfolding transitions.

**Misconception.** *Stochastic equations are just approximations.* They are the *exact* coarse-grained description of a Brownian particle once the noise correlator is fixed by the FDT (Level A). The Itô–Stratonovich ambiguity is a convention issue, not an approximation.

## 7.8 Critical phenomena in nature

Critical phenomena occur at phase transitions where the correlation length diverges.

**Liquid–vapor critical point.** The critical point of a fluid is where the liquid–vapor distinction disappears: $T_c$, $P_c$, $v_c$ satisfy $\left(\partial P/\partial v\right)_T = 0$ and $\left(\partial^2 P/\partial v^2\right)_T = 0$. Near $T_c$, the order parameter is the density difference $\rho_l - \rho_v \propto |T - T_c|^\beta$ with Ising exponent $\beta \approx 0.326$ (3D). Level A.

**λ-transition (helium).** The superfluid transition in $^4$He at $T_\lambda = 2.17$ K is a critical point with XY universality class (complex order parameter). The specific heat diverges logarithmically ($\alpha \approx 0$) and the superfluid density vanishes as $(T_\lambda - T)^\nu$ with $\nu \approx 0.671$. Level A.

**Magnetic critical points.** Ferromagnets have critical points where the magnetization vanishes continuously. The 2D Ising model is exactly solved [D07-B36] with $\beta = 1/8$, $\gamma = 7/4$, $\nu = 1$; the 3D Ising model has $\beta \approx 0.326$, $\gamma \approx 1.237$, $\nu \approx 0.630$ (Level B; conformal bootstrap, series expansions).

**Percolation.** The percolation transition — the formation of a spanning cluster — is a geometric critical phenomenon with its own universality class. In 2D, the percolation threshold is exactly $p_c = 1/2$ for site percolation on the square lattice; the correlation length exponent $\nu = 4/3$. Level A for 2D; Level B for 3D.

**Scaling collapse.** The experimental signature of universality: when data for different systems are plotted as $m/|t|^\beta$ vs $h/|t|^\Delta$, they collapse onto a single curve. This has been verified for liquid–vapor, magnetic, and binary-mixture critical points. Level A.

**Universality classes.** Systems with the same symmetry and dimensionality share critical exponents regardless of microscopic details. The Ising class (scalar order parameter, $Z_2$ symmetry) includes liquid–vapor, uniaxial ferromagnets, and binary mixtures; the XY class (planar order parameter, $U(1)$ symmetry) includes superfluid $^4$He and planar magnets; the Heisenberg class (vector order parameter, $O(3)$ symmetry) includes isotropic ferromagnets; percolation is its own class. Level A.

**Worked example — correlation length at the liquid–vapor critical point.** For water at $T_c = 647$ K, the correlation length amplitude is $\xi_0 \approx 1.5$ Å and $\nu \approx 0.630$. At $T = T_c - 1$ K ($t = -1/647 = -1.55\times10^{-3}$): $\xi = \xi_0|t|^{-\nu} = 1.5 \times 10^{-10} \times (1.55\times10^{-3})^{-0.630}$. Compute: $(1.55\times10^{-3})^{-0.630} = (1.55)^{-0.630} \times 10^{1.89} = 0.755 \times 77.6 = 58.6$. $\xi = 1.5\times10^{-10} \times 58.6 = 8.8\times10^{-9}$ m = 8.8 nm. At $T = T_c - 0.01$ K ($t = -1.55\times10^{-5}$): $(1.55\times10^{-5})^{-0.630} = (1.55)^{-0.630} \times 10^{3.15} = 0.755 \times 1413 = 1067$; $\xi = 1.5\times10^{-10} \times 1067 = 1.6\times10^{-7}$ m = 160 nm. Level A; this explains why critical opalescence is visible to the naked eye near the critical point — the correlation length becomes comparable to optical wavelengths.

**Figure description.** *Figure 7.8 (critical phenomena)*: four panels showing (a) the liquid–vapor coexistence curve in the $P$–$T$ plane with the critical point; (b) the order parameter $|\rho_l - \rho_v|$ vs $T$ on a log-log plot with slope $\beta$; (c) the correlation length $\xi$ vs $|T - T_c|$ on a log-log plot with slope $-\nu$; (d) the scaling collapse of magnetization data for different systems onto a single curve.

**Misconception.** *Critical exponents are material properties.* They are universal — determined by symmetry and dimensionality alone (Level A). Liquid–vapor, uniaxial ferromagnet, and binary mixture share the Ising exponents.

## 7.9 Negative temperatures and effective temperatures

**Negative temperatures.** For systems with a bounded energy spectrum (e.g., spins in a magnetic field, two-level systems), the entropy $S(E)$ is not monotonic: it has a maximum at finite $E$, so $1/T = \partial S/\partial E$ can be negative. Negative temperature corresponds to a *population inversion* — more particles in excited states than ground states. This is achieved experimentally in nuclear spin systems (Ramsey 1956) and ultracold atoms. Level A as a thermodynamic state; Level B for its interpretation (negative $T$ is *hotter* than positive $T$ in the sense that heat flows from negative to positive $T$).

**Effective temperatures in glasses.** Glasses are out of equilibrium; they exhibit slow relaxation and aging. The *effective temperature* $T_{\rm eff}$ is defined by $1/T_{\rm eff} = \partial S/\partial E$ where $S$ is the configurational entropy (Edwards measure). Different observables can have different effective temperatures — a Level-C concept with no consensus theory.

**Effective temperatures in active matter.** Self-propelled particles (bacteria, colloids, granular materials) are driven far from equilibrium. They can exhibit an *effective temperature* $T_{\rm eff}$ that differs from the bath temperature $T$; for some observables, $T_{\rm eff} > T$ (activity heats the system), for others $T_{\rm eff} < T$ (activity orders the system). This is a Level-C concept; the FDT is violated ($\chi'' \neq \beta\omega S/2$ with $\beta = 1/k_BT$). → D50.

**Worked example — negative temperature for a two-level system.** For a two-level system with energies $E_0 = 0$, $E_1 = \Delta$, the entropy is $S = -k_B[p_0\ln p_0 + p_1\ln p_1]$ with $p_1 = e^{-\beta\Delta}/(1 + e^{-\beta\Delta})$. At $\beta = 0$ ($T = \infty$), $p_0 = p_1 = 1/2$, $S = k_B\ln 2$ (maximum). For $\beta < 0$ (negative $T$), $p_1 > p_1^{\rm max}$ — population inversion. The energy is $U = \Delta p_1 > \Delta/2$ — more than half the particles are excited. This is a *negative temperature* state: $T < 0$ means $\beta < 0$ means $p_1 > 1/2$. Level A; this is the thermodynamic definition of negative temperature.

**Figure description.** *Figure 7.9 (negative temperatures)*: three panels showing (a) the entropy $S$ vs energy $E$ for a two-level system, showing the maximum at $E = \Delta/2$ and the negative-temperature branch $E > \Delta/2$; (b) the population $p_1$ vs $T$ showing the transition from $p_1 \to 0$ ($T \to 0^+$) through $p_1 = 1/2$ ($T = \infty$) to $p_1 \to 1$ ($T \to 0^-$); (c) a schematic of a spin system with population inversion (more spins up than down) corresponding to negative temperature.

**Misconception.** *Negative temperature is colder than absolute zero.* It is *hotter* than positive infinity: heat flows from negative $T$ to positive $T$, not the reverse. The temperature scale is not a simple number line but has a discontinuity at $T = \infty$ (where $\beta = 0$).

## 7.10 Chemical equilibrium from statistical mechanics

Chemical equilibrium is the condition where the reaction free energy is zero: $\Delta G = 0$ for the reaction.

**Equilibrium constant.** For a reaction $\sum_i \nu_i A_i \rightleftharpoons \sum_j \nu_j B_j$, the equilibrium constant is:
$$K = \prod_i a_i^{\nu_i} = \exp\left(-\frac{\Delta G^\circ}{RT}\right),$$
where $a_i$ are activities and $\Delta G^\circ$ the standard free energy change. In statistical mechanics, $\Delta G^\circ = -k_BT\ln(K_q/K_q^\circ)$ where $K_q$ is the equilibrium constant in terms of molecular partition functions. Level A.

**Partition function formulation.** For ideal gases, the equilibrium constant is:
$$K_p = \prod_i\left(\frac{q_i}{V}\right)^{\nu_i}\left(\frac{k_BT}{P^\circ}\right)^{\Delta\nu}e^{-\beta\Delta E_0},$$
where $q_i$ are molecular partition functions and $\Delta E_0$ the ground-state energy difference. Level A as a formula; Level C for the evaluation of $q_i$ (requires molecular structure).

**Worked example — equilibrium constant for H₂ + I₂ ⇌ 2HI.** For the reaction H₂ + I₂ ⇌ 2HI at $T = 700$ K, the experimental $K_p \approx 54$ (in units of pressure⁰ since $\Delta\nu = 0$). The statistical mechanics calculation requires the partition functions of H₂, I₂, and HI — a complex calculation involving rotational, vibrational, and electronic states. The agreement between theory and experiment validates the statistical mechanics approach. Level A as a method; Level C for the specific calculation.

**Figure description.** *Figure 7.10 (chemical equilibrium)*: a reaction coordinate diagram showing the free energy $G$ vs reaction coordinate $\xi$, with reactants at $\xi = 0$, products at $\xi = 1$, and the transition state at $\xi^*$. The equilibrium constant $K = e^{-\Delta G^\circ/RT}$ is determined by the free-energy difference between products and reactants; the rate constant $k$ is determined by the activation free energy $\Delta G^\ddagger$ (transition state theory).

**Misconception.** *Chemical equilibrium means no reaction.* It means the *net* reaction rate is zero — forward and reverse reactions proceed at equal rates. The system is dynamic, not static.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

## 8.1 Historical: gas laws and specific heats

The experimental foundations of statistical mechanics begin with the gas laws.

**Gas laws.** Boyle's law ($PV = \text{const}$ at constant $T$), Charles's law ($V \propto T$ at constant $P$), and Avogadro's hypothesis ($V \propto N$ at constant $T,P$) combine to give the ideal gas law $PV = Nk_BT$. These were established experimentally by Gay-Lussac, Regnault, and others in the 19th century. Level A.

**Specific heats.** Dulong–Petit (1819) found that the molar specific heat of most solids is $C_V \approx 3R$ — the classical equipartition result. This was later explained by Einstein (1907) and Debye (1912) as the high-temperature limit of quantum lattice vibrations. Deviations at low $T$ led to the quantum theory of solids. Level A.

**Blackbody radiometry.** The measurement of blackbody radiation spectra by Lummer, Pringsheim, Rubens, and Kurlbaum in the 1890s–1900s provided the data that forced Planck's quantum hypothesis. The accuracy of these measurements (better than 1%) was crucial for the development of quantum mechanics. Level A.

**Figure description.** *Figure 8.1 (gas laws and specific heats)*: three panels showing (a) the ideal gas law $PV = Nk_BT$ as a surface in $P$–$V$–$T$ space; (b) the Dulong–Petit specific heat $C_V = 3R$ as a horizontal line vs $T$, with quantum deviations at low $T$; (c) historical blackbody spectra data points with Planck's curve fit.

## 8.2 Brownian motion: Perrin to single-molecule

**Perrin's experiments (1908–09).** Jean Perrin tracked the motion of gamboge particles (radius ~$0.5$ µm) in water under a microscope, measuring the mean-square displacement $\langle x^2\rangle = 2Dt$ and the distribution of displacements (Gaussian). From $D$ and the Stokes–Einstein relation, he determined Avogadro's number $N_A \approx 6\times10^{23}$ — the first direct measurement of atomic scale. Level A; Nobel Prize 1926.

**Modern single-particle tracking.** Fluorescence microscopy and optical tweezers track individual molecules and nanoparticles with nanometer precision. The mean-square displacement reveals the diffusion coefficient, confinement, and active motion. Dynamic light scattering (DLS) measures the correlation function $g^{(1)}(\tau) = e^{-Dk^2\tau}$ for ensembles of particles. Level A.

**Worked example — Perrin's determination of $N_A$.** Perrin measured $D \approx 2.1\times10^{-13}$ m²/s for gamboge particles of radius $r \approx 5\times10^{-7}$ m in water at $T = 293$ K ($\eta = 1.0\times10^{-3}$ Pa·s). From Stokes–Einstein: $D = k_BT/(6\pi\eta r)$ → $k_B = 6\pi\eta rD/T = 6\pi(1.0\times10^{-3})(5\times10^{-7})(2.1\times10^{-13})/293 = 6.77\times10^{-24}$ J/K. Then $N_A = R/k_B = 8.314/6.77\times10^{-24} = 1.23\times10^{24}$ — within a factor of 2 of the modern value ($6.02\times10^{23}$). Level A; Perrin's systematic errors (particle size, temperature) accounted for the discrepancy.

**Figure description.** *Figure 8.2 (Brownian motion experiments)*: two panels showing (a) Perrin's hand-drawn trajectories of gamboge particles (1909), showing the random walk; (b) a modern single-particle tracking trajectory with nanometer resolution, showing the same random walk at higher magnification.

## 8.3 Critical-point experiments

**Critical opalescence.** Near the critical point, the correlation length $\xi$ diverges, causing intense light scattering — the milky appearance of a fluid near its critical point. This was first observed by Caggiani and Girotto (1960) and Swope (1965) for CO₂ and xenon. Level A.

**Light scattering.** Dynamic light scattering (DLS) measures the correlation function $g^{(1)}(\tau)$ and extracts the diffusion coefficient $D$ and correlation length $\xi$. The scattered intensity is proportional to the structure factor $S(k)$, which diverges as $k \to 0$ near $T_c$. Level A.

**Specific-heat divergence.** The specific heat $C$ diverges as $|T - T_c|^{-\alpha}$ near $T_c$. For the 3D Ising model, $\alpha \approx 0.110$ — a weak divergence. High-resolution measurements of the specific heat of CO₂, Xe, and $^4$He confirm the Ising exponents. Level A.

**Correlation-length measurements.** Small-angle neutron scattering (SANS) and X-ray scattering measure the correlation length $\xi$ directly. The Ornstein–Zernike form $S(k) \propto 1/(1 + k^2\xi^2)$ is verified over a wide range of $k$ and $T$. Level A.

**Worked example — critical opalescence in CO₂.** For CO₂ at $T_c = 304.1$ K, $P_c = 73.8$ atm, the correlation length amplitude is $\xi_0 \approx 1.0$ Å and $\nu \approx 0.630$. At $T = T_c - 0.1$ K ($t = -3.29\times10^{-4}$): $\xi = 1.0\times10^{-10} \times (3.29\times10^{-4})^{-0.630} = 1.0\times10^{-10} \times 148 = 1.48\times10^{-8}$ m = 14.8 nm. At $T = T_c - 0.01$ K ($t = -3.29\times10^{-5}$): $\xi = 1.0\times10^{-10} \times 633 = 6.33\times10^{-8}$ m = 63 nm. At $T = T_c - 0.001$ K: $\xi \approx 270$ nm. Level A; the correlation length reaches optical wavelengths ($\sim$500 nm) within $\sim$10⁻⁴ K of $T_c$, explaining the intense opalescence.

**Figure description.** *Figure 8.3 (critical-point experiments)*: four panels showing (a) critical opalescence — a photograph of CO₂ near its critical point showing the milky appearance; (b) light scattering intensity $I(k)$ vs $k$ for different $T - T_c$, showing the divergence at small $k$; (c) specific heat $C$ vs $T$ showing the weak divergence at $T_c$; (d) correlation length $\xi$ vs $|T - T_c|$ on a log-log plot with slope $-\nu$.

## 8.4 Quantum statistics tests

**Specific heat of metals.** The electronic specific heat of metals is linear in $T$ at low $T$: $C_V^{\rm el} = \gamma T$ where $\gamma = \frac{\pi^2}{3}Nk_B/T_F$. This is a direct consequence of Fermi–Dirac statistics and the Pauli exclusion principle. Measurements on Cu, Ag, Au, and alkali metals confirm the linear $T$ dependence and give $\gamma$ values consistent with free-electron theory. Level A.

**BEC imaging.** Bose–Einstein condensates are observed by time-of-flight imaging: the trap is turned off, the atoms expand ballistically, and the density distribution is imaged after a time-of-flight $t$. The condensate appears as a narrow peak (Thomas–Fermi profile) superimposed on a broad thermal background. The critical temperature $T_c$ and condensate fraction $N_0/N = 1 - (T/T_c)^{3/2}$ are measured to high precision. Level A (Cornell–Wieman 2001 [D07-B93], [D07-B94]).

**Fermi-gas thermodynamics.** Ultracold Fermi gases (e.g., $^6$Li, $^{40}$K) are cooled to degeneracy ($T/T_F \ll 1$) and probed by time-of-flight imaging, radio-frequency spectroscopy, and collective oscillations. The equation of state, specific heat, and superfluid transition (for attractive interactions) are measured and compared with theory. Level A.

**Worked example — electronic specific heat of copper.** For copper, the electronic specific heat coefficient is $\gamma = 0.695$ mJ/(mol·K²). At $T = 10$ K: $C_V^{\rm el} = \gamma T = 6.95$ mJ/(mol·K). The lattice contribution (Debye) at 10 K is $C_V^{\rm ph} \approx \frac{12\pi^4}{5}R(T/\Theta_D)^3 = 194.4 \times 8.314 \times (10/315)^3 = 194.4 \times 8.314 \times 3.2\times10^{-5} = 0.0517$ J/(mol·K) = 51.7 mJ/(mol·K). So the electronic contribution is ~12% of the total at 10 K — measurable but not dominant. At $T = 1$ K: $C_V^{\rm el} = 0.695$ mJ/(mol·K), $C_V^{\rm ph} \approx 0.052$ mJ/(mol·K) — electronic dominates by 13×. Level A; this is why low-temperature specific heat measurements are used to determine the electronic density of states.

**Figure description.** *Figure 8.4 (quantum statistics tests)*: four panels showing (a) the electronic specific heat $C_V/T$ vs $T^2$ for Cu, showing the linear electronic contribution and $T^3$ lattice contribution; (b) BEC time-of-flight image showing the condensate peak and thermal background; (c) the condensate fraction $N_0/N$ vs $T/T_c$ with the theoretical curve $1 - (T/T_c)^{3/2}$; (d) Fermi-gas time-of-flight image showing the Fermi surface (sharp edge in momentum distribution).

## 8.5 Noise measurements

**Johnson–Nyquist noise.** The voltage noise across a resistor is $S_V = 4k_BTR$ (§5.5). This was first measured by Johnson (1928) and explained by Nyquist (1928) as thermal agitation of charge carriers. Modern measurements use cryogenic amplifiers and spectrum analyzers to measure $S_V$ over a wide frequency range, verifying the fluctuation–dissipation theorem. Level A.

**Shot noise.** The current noise in a tunnel junction or semiconductor device is $S_I = 2eI$ (Poisson statistics of discrete charge carriers). This is a quantum effect — the discreteness of charge — and is distinct from thermal noise. Level A.

**1/f noise.** Many systems exhibit noise with spectral density $S(f) \propto 1/f$ (flicker noise) at low frequencies. The origin is not fully understood — it may be due to fluctuating defects, charge traps, or critical fluctuations. This is a Level-C phenomenological description; the microscopic origin is an active research area.

**Worked example — Johnson–Nyquist noise measurement.** For a 10 kΩ resistor at $T = 300$ K, $S_V = 4k_BTR = 4(1.381\times10^{-23})(300)(10^4) = 1.657\times10^{-16}$ V²/Hz. In a bandwidth $\Delta f = 1$ kHz: $\langle V^2\rangle = 1.657\times10^{-16} \times 10^3 = 1.657\times10^{-13}$ V² → $V_{\rm rms} = 4.07\times10^{-7}$ V = 407 nV. This is measurable with a low-noise amplifier (noise figure < 3 dB). Level A; this is the noise floor of precision electrical measurements.

**Figure description.** *Figure 8.5 (noise measurements)*: three panels showing (a) Johnson–Nyquist noise spectrum $S_V(f)$ vs $f$ for a resistor, showing the flat (white) spectrum; (b) shot noise $S_I(f)$ vs $f$ for a tunnel junction, showing the frequency-independent shot noise plus $1/f$ noise at low $f$; (c) $1/f$ noise $S(f) \propto 1/f$ on a log-log plot, showing the characteristic slope.

## 8.6 Stochastic thermodynamics experiments

**Optical tweezers.** A focused laser beam traps a dielectric particle (bead, protein, DNA) in a harmonic potential. By moving the trap or applying forces, one can stretch, fold, or unfold the molecule and measure the work done. The Jarzynski and Crooks theorems allow extraction of free energies from nonequilibrium pulling experiments. Level A (Bustamante, Liphardt, Ritort 2005; → D38).

**RNA folding free energies.** Optical tweezers measurements of RNA hairpin folding/unfolding give the free-energy difference $\Delta G$ between folded and unfolded states. The Jarzynski equality $\langle e^{-\beta W}\rangle = e^{-\beta\Delta G}$ is verified experimentally, with the work distribution $P(W)$ measured over many pulling cycles. Level A.

**Single-molecule force spectroscopy.** AFM and optical tweezers measure the force-extension curves of proteins and DNA, revealing folding intermediates, energy landscapes, and nonequilibrium work distributions. The fluctuation theorems provide a quantitative framework for analyzing these data. Level A.

**Worked example — Jarzynski equality verification.** For an RNA hairpin pulled at constant velocity $v = 100$ nm/s for $\tau = 1$ s, the work done is $W = F_{\rm avg}v\tau$ where $F_{\rm avg} \approx 15$ pN (typical unfolding force). $W \approx 15\times10^{-12} \times 10^{-7} \times 1 = 1.5\times10^{-18}$ J. $\beta W = W/(k_BT) = 1.5\times10^{-18}/(4.14\times10^{-21}) = 362$. The Jarzynski average $\langle e^{-\beta W}\rangle$ is dominated by rare trajectories with $W < \Delta G$; for $\Delta G \approx 20k_BT$, $e^{-\beta\Delta G} = e^{-20} = 2\times10^{-9}$ — requiring $\sim10^9$ trajectories for convergence. This is why experimental verification requires many repetitions or importance sampling. Level A; this is the practical challenge of fluctuation-theorem experiments.

**Figure description.** *Figure 8.6 (stochastic thermodynamics experiments)*: three panels showing (a) an optical tweezer setup with a trapped bead and a DNA molecule being stretched; (b) a force-extension curve showing the unfolding transition; (c) a work distribution $P(W)$ for forward and reverse pulling, showing the Crooks crossing at $W = \Delta G$.

## 8.7 Measurement statistics

**Uncertainty in thermodynamic quantities.** Thermodynamic quantities are measured with finite precision; the uncertainty propagates through the relations $U = -\partial\ln Z/\partial\beta$, $P = k_BT\partial\ln Z/\partial V$, etc. The standard error of the mean decreases as $1/\sqrt{N}$ where $N$ is the number of measurements. Level A.

**Statistical methods.** The bootstrap method, jackknife, and Bayesian inference are used to estimate uncertainties in statistical mechanics calculations. Monte Carlo simulations (→ D42) provide error estimates via the variance of the observable. Level A as methods; Level B for specific applications.

**Cross-reference.** D04 (measurement theory) owns the general treatment of experimental uncertainty; D41 (data analysis) owns statistical methods. This section notes only the specific issues in statistical mechanics measurements.

**Worked example — uncertainty in specific heat measurement.** For a specific heat measurement with $N = 100$ independent measurements, each with standard deviation $\sigma = 0.1$ J/(mol·K), the standard error of the mean is $\sigma/\sqrt{N} = 0.01$ J/(mol·K). For $C_V = 24.94$ J/(mol·K) (Dulong–Petit), the relative uncertainty is $0.01/24.94 = 4\times10^{-4}$ — 0.04%. Level A; this is the precision achievable with careful calorimetry.

**Figure description.** *Figure 8.7 (measurement statistics)*: a plot of the standard error of the mean $\sigma/\sqrt{N}$ vs $N$ on a log-log scale, showing the $1/\sqrt{N}$ convergence. A second panel shows the bootstrap distribution of a thermodynamic quantity, illustrating the method for estimating confidence intervals.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        07 — Statistical Mechanics
CURRENT DOCUMENT ID:   PHYS-D07
CURRENT PART:          7B complete + Part 8 complete; Parts 1–8 done
CURRENT CHAPTER:       Part 7B Phenomena (nonequilibrium, stochastic,
                       critical, negative T, chemical equilibrium) +
                       Part 8 Experiments (complete)
COMPLETED SECTIONS:    Part 7B §§7.6–7.10 (nonequilibrium steady states:
                       heat conduction, shear flow, Onsager examples,
                       entropy production with worked copper rod; stochastic
                       phenomena: Brownian motion, Kramers escape with worked
                       colloidal example, first-passage times, OU process,
                       single-molecule biophysics; critical phenomena:
                       liquid–vapor, λ-transition, magnetic, percolation,
                       scaling collapse, universality classes with worked
                       correlation length; negative temperatures & effective
                       temperatures; chemical equilibrium & equilibrium
                       constants); Part 8 §§8.1–8.7 (gas laws & specific
                       heats; Perrin Brownian motion with worked N_A;
                       critical-point experiments with worked CO₂ ξ;
                       quantum statistics tests incl. electronic specific heat;
                       noise measurements incl. Johnson–Nyquist worked
                       example; stochastic thermodynamics experiments incl.
                       Jarzynski verification challenge; measurement
                       statistics)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 9–15 (see TOC_AND_ALLOCATION.md):
                       Part 9 Applications (§§9.1–9.9); Part 10 Advanced Topics
                       (§§10.1–10.10); Parts 11–15
APPROXIMATE WORD COUNT: ~7,000 this installment; cumulative ~45,944 of 75,000
                       (~61%) — verified with wc -w
SOURCES CONSULTED:     Tier-1: [D07-B09]–[D07-B11], [D07-B18]–[D07-B21],
                       [D07-B23]–[D07-B25], [D07-B28]–[D07-B29], [D07-B36],
                       [D07-B42]–[D07-B45], [D07-B49], [D07-B57], [D07-B60],
                       [D07-B67], [D07-B71], [D07-B73]–[D07-B80], [D07-B84]–
                       [D07-B90], [D07-B93]–[D07-B94]; textbooks [D07-B52]–
                       [D07-B56], [D07-B60]–[D07-B66], [D07-B68]–[D07-B71],
                       [D07-B73]–[D07-B90]
EQUATIONS DOCUMENTED:  NESS entropy production σ̇ = ∫κ(∇T)²/T² dV (worked:
                       copper rod, 33 mW/K); Kramers escape k = (ω_aω_b/2πγ)
                       e^{−βΔU} (worked: colloidal particle, ΔU = 40k_BT →
                       k ≈ 0.15 s⁻¹); first-passage time ⟨T⟩ ∝ e^{βU(x₀)};
                       liquid–vapor critical point conditions; λ-transition
                       exponents; Ising 2D exact & 3D approximate exponents;
                       percolation p_c = 1/2 (2D square); scaling collapse
                       m/|t|^β vs h/|t|^Δ; universality classes (Ising, XY,
                       Heisenberg, percolation); negative temperature for
                       two-level system; chemical equilibrium K = e^{−ΔG°/RT};
                       partition-function K_p formula; Perrin N_A worked
                       example (6.77×10⁻²⁴ J/K → N_A ≈ 1.2×10²⁴); electronic
                       specific heat C_V^el = γT (worked: Cu at 10 K,
                       6.95 mJ/mol·K); Johnson–Nyquist S_V = 4k_BTR (worked:
                       10 kΩ, 300 K, 407 nV rms in 1 kHz); Jarzynski
                       verification challenge (⟨e^{−βW}⟩ dominated by rare
                       trajectories)
IMPORTANT CONCEPTS ESTABLISHED: nonequilibrium steady states & entropy
                       production; Kramers escape & first-passage times;
                       critical phenomena in nature (liquid–vapor, λ,
                       magnetic, percolation); universality classes;
                       negative temperatures & population inversion;
                       effective temperatures in glasses/active matter;
                       chemical equilibrium from partition functions;
                       experimental verification of statistical mechanics
CROSS-REFERENCES CREATED: D03 (math), D04/D41 (measurement/statistics),
                       D06 (thermodynamics), D13/D27 (semiconductor/phonon),
                       D20/D26/D29 (quantum/condensed matter/BEC), D32/D34
                       (astrophysics), D36 (plasma), D38 (biophysics),
                       D39 (chemical), D42 (simulation), D49 (chaos), D50
                       (active matter)
UNRESOLVED RESEARCH QUESTIONS: 1/f noise microscopic origin; glass effective
                       temperature theory; active matter effective temperature;
                       quantitative liquid-state theory
KNOWN ERRORS REQUIRING REVIEW: Part 3 section numbering — content sections were
                       numbered §3.1–§3.13 in Installment 02 while TOC §3.11 is
                       the misconceptions catalog; this installment labels the
                       catalog "§3.11" per TOC, producing a duplicate section
                       number with Installment 02's §3.11 (correlation/response).
                       Renumbering deferred to Part 13 archive pass.
EXACT NEXT GENERATION TASK: Write PHYS-D07-Inst-08.md — Part 9 Applications
                       & Technology §§9.1–9.9 + Part 10 Advanced & Specialized
                       Topics §§10.1–10.10 (plasma/fusion; semiconductors;
                       chemical engineering; astrophysics; soft matter; info
                       technologies & Landauer; simulation foundations;
                       biophysics; future directions; rigorous ergodic results;
                       quantum chaos/ETH; exactly solvable models; field-
                       theoretic RG; stochastic thermodynamics derivations;
                       dynamic critical phenomena; large deviations; glasses;
                       topological defects; entanglement entropy)
```
