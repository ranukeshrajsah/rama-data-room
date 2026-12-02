---
title: "PHYSICS DOMAIN 07 — STATISTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D07-statistical-mechanics/installments/PHYS-D07-Inst-06.md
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
actual_word_count: "~4,700 (this installment, per wc -w; cumulative"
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
ACTUAL WORD COUNT:      ~4,700 (this installment, per wc -w; cumulative
                        updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 9 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Installments 01–05 content (ensembles, partition
                        functions, distribution functions, Liouville measure,
                        kinetic equations, density matrices, special functions,
                        generating functions, response theory, fluctuation
                        theorems, critical scaling, stochastic conventions,
                        information equations, theoretical frameworks)
PRIMARY SUBJECTS:       Part 7A Phenomena & Mechanisms — §7.1 Ideal gases;
                        §7.2 Quantum gases; §7.3 Interacting classical systems;
                        §7.4 Fluctuations and response; §7.5 Transport phenomena
RELATED DOMAINS:        PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D13, PHYS-D20,
                        PHYS-D26, PHYS-D27, PHYS-D32, PHYS-D34, PHYS-D36,
                        PHYS-D38, PHYS-D42, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Virial expansion; Mayer f-function; cluster
                        expansion; Debye model; Bose–Einstein condensation;
                        Sommerfeld expansion; compressibility sum rule;
                        Chapman–Enskog theory; Knudsen number
EXPERIMENTAL REQUIREMENTS: Gas-law measurements; specific heats; blackbody
                        radiometry; critical opalescence; light scattering;
                        Johnson–Nyquist noise; BEC imaging; electronic specific
                        heat; viscosity/conductivity/diffusion measurements
PRIMARY SOURCES:        Boltzmann Sitzungsber. Wien (1872, 1877); Gibbs
                        Elementary Principles (1902); Planck Ann. Phys. (1901);
                        Einstein Ann. Phys. (1905); Bose Z. Phys. (1924);
                        Fermi Rend. Lincei (1926); Debye Ann. Phys. (1912);
                        Sommerfeld Z. Phys. (1928); Perrin C. R. Acad. Sci.
                        (1909); Onsager Phys. Rev. (1944)
SECONDARY SOURCES:      Pathria & Beale; Huang; Chandler; Reichl; Kubo I;
                        Kac; van Kampen; Landau–Lifshitz; Mayer & Mayer;
                        Chapman & Cowling; Hirschfelder–Curtiss–Bird;
                        Bird–Stewart–Lightfoot; Cornell–Wieman Rev. Mod. Phys.
                        (2002)
KNOWN LIMITATIONS:      Part 7B (nonequilibrium, stochastic, critical
                        phenomena) and Parts 8–15 pending; this installment
                        covers equilibrium and near-equilibrium phenomena
NEXT INSTALLMENT:       PHYS-D07-Inst-07.md (Part 7B §7.6–7.10 + Part 8
                        Experiments §§8.1–8.7)
```

**Installment:** 06 · **Parts covered:** Part 7A §§7.1–7.5 (Phenomena & Mechanisms: ideal gases, quantum gases, interacting systems, fluctuations & response, transport) · **Evidence classification:** Level A (established), B (strongly supported), C (models with known limitations), D (active research), E (speculative) marked inline per directive §7.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (Part A)

Part 7 examines the *phenomena* that statistical mechanics explains — the observable consequences of the equations and frameworks developed in Parts 4–6. Part 7A (this installment) covers equilibrium and near-equilibrium phenomena: ideal and quantum gases, interacting classical systems, fluctuations and response, and transport. Part 7B (Installment 07) covers nonequilibrium steady states, stochastic phenomena, critical phenomena, negative temperatures, and chemical equilibrium. Part 8 then examines the experimental evidence.

## 7.1 Ideal gases

The ideal gas is the foundational exactly-solvable model: $N$ noninteracting point particles in volume $V$ at temperature $T$.

**Sackur–Tetrode equation** (§5.2). The absolute entropy of a monatomic ideal gas:
$$S = Nk_B\left[\ln\left(\frac{V}{N\lambda_T^3}\right) + \frac{5}{2}\right], \quad \lambda_T = \frac{h}{\sqrt{2\pi m k_BT}}.$$
This is the *only* classical result that gives absolute entropy — it requires quantum mechanics (through $h$) to fix the constant of integration. Level A (worked example in §5.2: Ar at 298 K, 1 atm, $S_m \approx 154.7$ J/mol·K).

**Mayer relation.** The Mayer $f$-function $f(r) = e^{-\beta u(r)} - 1$ measures the deviation from ideality. For a dilute gas, the second virial coefficient is:
$$B_2(T) = -\frac{1}{2}\int f(r)\,d^3r = -2\pi\int_0^\infty \left(e^{-\beta u(r)} - 1\right)r^2dr.$$
Units: m³/mol (after multiplying by $N_A$). The equation of state is $PV = Nk_BT(1 + B_2(T)n + \dots)$ where $n = N/V$. Level A as a definition; Level C for the evaluation of $B_2$ (requires the interatomic potential $u(r)$).

**Joule–Thomson effect.** The temperature change on adiabatic expansion at constant enthalpy:
$$\mu_{JT} = \left(\frac{\partial T}{\partial P}\right)_H = \frac{1}{C_P}\left[T\left(\frac{\partial V}{\partial T}\right)_P - V\right].$$
For an ideal gas, $(\partial V/\partial T)_P = V/T$, so $\mu_{JT} = 0$ — ideal gases have no Joule–Thomson effect. Real gases deviate due to intermolecular forces; the inversion temperature (where $\mu_{JT} = 0$) is approximately $T_{\rm inv} \approx 2a/(Rb)$ for a van der Waals gas. Level A as a thermodynamic identity; Level C for specific gases.

**Heat capacities.** For a monatomic ideal gas, $C_V = \tfrac{3}{2}Nk_B$ and $C_P = \tfrac{5}{2}Nk_B$ (equipartition: 3 translational degrees of freedom). For diatomic gases at moderate $T$, rotation adds 2 degrees of freedom: $C_V = \tfrac{5}{2}Nk_B$. At high $T$, vibration adds more. Quantum mechanics modifies this: at low $T$, rotational and vibrational modes freeze out (Dulong–Petit fails). Level A for classical ideal gas; Level B for quantum corrections.

**Worked example — Dulong–Petit vs quantum specific heat.** For copper at $T = 300$ K, the classical Dulong–Petit prediction is $C_V = 3Nk_B = 3R = 24.94$ J/(mol·K). The experimental value is $C_V \approx 24.5$ J/(mol·K) — close to classical because $T \gg \Theta_D$ (Debye temperature $\Theta_D \approx 315$ K for Cu). At $T = 30$ K ($T \ll \Theta_D$), the quantum prediction is $C_V \approx \frac{12\pi^4}{5}Nk_B(T/\Theta_D)^3 \approx 0.03 \times 24.94 \approx 0.75$ J/(mol·K) — a 33-fold reduction. Level A; this is the quantum specific heat of solids (→ D27).

**Figure description.** *Figure 7.1 (ideal gas properties)*: three panels showing (a) the Maxwell–Boltzmann velocity distribution $f(v) \propto v^2 e^{-mv^2/2k_BT}$ with most probable, mean, and rms velocities marked; (b) the second virial coefficient $B_2(T)$ vs $T$ for a Lennard-Jones gas, showing the Boyle temperature where $B_2 = 0$; (c) the specific heat $C_V$ vs $T$ for a diatomic gas, showing the classical plateau at $\tfrac{5}{2}R$ and quantum freeze-out at low $T$.

**Misconception.** *Ideal gases are a good approximation for all gases.* They are exact only in the limit $n\sigma^3 \to 0$. Real gases at STP have $n\sigma^3 \sim 10^{-3}$ — small but measurable; at high pressure or low temperature, the ideal gas approximation fails quantitatively.

## 7.2 Quantum gases

Quantum statistics produces phenomena with no classical analogue.

**Blackbody radiation** (§5.4). The Planck spectrum $u(\nu,T) = \frac{8\pi h\nu^3}{c^3}\frac{1}{e^{h\nu/k_BT}-1}$ describes the equilibrium radiation field. Integrating gives the Stefan–Boltzmann law $u = aT^4$ with $a = 4\sigma/c = 7.566\times10^{-16}$ J·m⁻³·K⁻⁴. Level A (worked example in §5.4: at 300 K, peak at 17.6 THz, $u = 6.13\times10^{-6}$ J/m³).

**Phonon gas (Debye model).** In a crystal, the vibrational modes are quantized as phonons — bosons with linear dispersion $\omega = ck$ (Debye approximation). The phonon contribution to the specific heat is:
$$C_V^{\rm ph} = 9Nk_B\left(\frac{T}{\Theta_D}\right)^3\int_0^{\Theta_D/T}\frac{x^4e^x}{(e^x-1)^2}dx,$$
where $\Theta_D = \hbar\omega_D/k_B$ is the Debye temperature. At low $T$ ($T \ll \Theta_D$), $C_V^{\rm ph} \approx \frac{12\pi^4}{5}Nk_B(T/\Theta_D)^3$ — the famous $T^3$ law. At high $T$ ($T \gg \Theta_D$), $C_V^{\rm ph} \to 3Nk_B$ — recovering Dulong–Petit. Level A (Debye 1912); the $T^3$ law is exact for acoustic phonons in 3D.

**Bose–Einstein condensation.** For an ideal Bose gas below the critical temperature:
$$T_c = \frac{2\pi\hbar^2}{mk_B}\left(\frac{n}{\zeta(3/2)}\right)^{2/3}, \quad \zeta(3/2) \approx 2.612,$$
where $n$ is the density. Below $T_c$, a macroscopic fraction $N_0/N = 1 - (T/T_c)^{3/2}$ occupies the ground state — the condensate. Level A as a prediction (Einstein 1924–25 [D07-B13]); Level A as an experimental fact (BEC observed in 1995, Cornell–Wieman, Ketterle; Nobel Prize 2001).

**Worked example — BEC critical temperature for $^{87}$Rb.** For $^{87}$Rb atoms ($m = 1.44\times10^{-25}$ kg) at density $n = 10^{20}$ m⁻³ (typical magnetic trap):
$$T_c = \frac{2\pi(1.055\times10^{-34})^2}{(1.44\times10^{-25})(1.381\times10^{-23})}\left(\frac{10^{20}}{2.612}\right)^{2/3}.$$
Compute: numerator $2\pi\hbar^2 = 2\pi(1.113\times10^{-68}) = 6.99\times10^{-68}$ J·s²·kg⁻¹... more precisely $\hbar^2 = 1.113\times10^{-68}$ J²·s²; $2\pi\hbar^2 = 6.99\times10^{-68}$; denominator $mk_B = 1.44\times10^{-25} \times 1.381\times10^{-23} = 1.989\times10^{-48}$ J·kg. Ratio: $6.99\times10^{-68}/1.989\times10^{-48} = 3.51\times10^{-20}$ K·m². $(10^{20}/2.612)^{2/3} = (3.828\times10^{19})^{2/3} = (3.828)^{2/3}\times10^{12.67} = 2.45\times10^{12.67} = 2.45\times10^{12}\times10^{0.67} = 2.45\times10^{12}\times4.68 = 1.147\times10^{13}$ m⁻². $T_c = 3.51\times10^{-20} \times 1.147\times10^{13} = 4.03\times10^{-7}$ K = 403 nK. Level A; typical BEC experiments achieve $T_c \sim 100$–$1000$ nK. ✓

**Degenerate Fermi gas.** For a free Fermi gas at $T \ll T_F$ (Fermi temperature), the specific heat is linear in $T$:
$$C_V \approx \frac{\pi^2}{2}Nk_B\frac{T}{T_F},$$
electronic specific heat in metals (Sommerfeld 1928). The Pauli paramagnetism and Landau diamagnetism are also Fermi-gas phenomena. Level A (Sommerfeld expansion); experimental verification in metals is Level A.

**Figure description.** *Figure 7.2 (quantum gases)*: four panels showing (a) the Planck spectrum $u(\nu,T)$ vs $\nu$ for $T = 300$, 600, 1000 K, with Wien peaks marked; (b) the phonon specific heat $C_V$ vs $T/\Theta_D$, showing the $T^3$ low-$T$ regime and Dulong–Petit high-$T$ plateau; (c) the BEC fraction $N_0/N = 1 - (T/T_c)^{3/2}$ vs $T/T_c$, showing the sharp onset at $T_c$; (d) the Fermi–Dirac distribution $f(\epsilon)$ vs $\epsilon$ for $T = 0$, $0.1T_F$, $0.5T_F$, showing the smearing of the Fermi surface.

**Misconception.** *BEC is just a classical condensation.* It is a quantum phenomenon: the condensate is a single quantum state occupied by $\sim10^6$ atoms, described by a macroscopic wavefunction (Gross–Pitaevskii equation, → D26/D29). No classical analogue exists.

## 7.3 Interacting classical systems

Interactions modify the ideal-gas picture in systematic ways.

**Virial expansion.** The equation of state is expanded in powers of density:
$$\frac{PV}{Nk_BT} = 1 + B_2(T)n + B_3(T)n^2 + \dots,$$
where $B_2$, $B_3$, ... are the virial coefficients. $B_2$ is exact (given $u(r)$); higher coefficients require cluster integrals. Level A as a definition; Level C for evaluation.

**van der Waals equation.** The phenomenological equation:
$$\left(P + \frac{a}{v^2}\right)(v - b) = RT, \quad v = V/N,$$
where $a$ measures attractive forces and $b$ the excluded volume. Derivation: $b = 2\pi\sigma^3 N_A/3$ (excluded volume per mole for hard spheres of diameter $\sigma$); $a$ is related to the attractive part of $u(r)$. The van der Waals equation predicts a liquid–vapor critical point with mean-field exponents ($\beta = 1/2$, $\delta = 3$) — correct qualitatively but quantitatively wrong (true exponents are Ising-like). Level C (mean-field theory).

**Mayer cluster expansion.** The systematic expansion of $\ln Z$ in powers of the Mayer $f$-function:
$$\ln Z = \ln Z_0 + \sum_{l=1}^\infty \frac{1}{l!}\int\cdots\int \prod_{i<j} f_{ij}\,d\mathbf{r}_1\cdots d\mathbf{r}_N,$$
where the integrals are over connected clusters. This is the rigorous foundation of the virial expansion. Level A as a formalism; Level C for convergence (the expansion converges only at low density).

**Lattice gas ↔ Ising equivalence.** The lattice gas model — particles on a lattice with nearest-neighbor attraction — is *exactly* equivalent to the Ising model via the transformation $n_i = (1 + s_i)/2$ where $n_i \in \{0,1\}$ is the occupation and $s_i \in \{-1,+1\}$ the spin. This equivalence means that liquid–vapor critical phenomena belong to the Ising universality class. Level A (exact mapping); this is why the critical exponents of liquid–vapor transitions match those of magnetic transitions.

**Worked example — van der Waals constants for CO₂.** For CO₂, the experimental van der Waals constants are $a = 0.364$ Pa·m⁶/mol² and $b = 4.27\times10^{-5}$ m³/mol. The critical point is at $T_c = 8a/(27Rb) = 8(0.364)/(27 \times 8.314 \times 4.27\times10^{-5}) = 2.912/(9.584\times10^{-3}) = 303.9$ K and $P_c = a/(27b^2) = 0.364/(27 \times (4.27\times10^{-5})^2) = 0.364/(27 \times 1.823\times10^{-9}) = 0.364/4.922\times10^{-8} = 7.40\times10^6$ Pa = 73.0 atm. The experimental values are $T_c = 304.1$ K, $P_c = 72.9$ atm — agreement within 0.1%. Level C; this shows that van der Waals theory, despite being mean-field, gives accurate critical *temperatures* and *pressures* (though not exponents).

**Figure description.** *Figure 7.3 (interacting systems)*: three panels showing (a) the Mayer $f$-function $f(r) = e^{-\beta u(r)} - 1$ vs $r$ for a Lennard-Jones potential, showing the attractive well and repulsive core; (b) the van der Waals isotherms $P(v)$ vs $v$ for $T < T_c$, $T = T_c$, $T > T_c$, showing the loop (unstable region) below $T_c$; (c) the lattice gas–Ising mapping, showing particles (occupied sites) and holes (empty sites) mapping to spin-up and spin-down states.

**Misconception.** *van der Waals theory is exact.* It is a mean-field approximation that happens to give accurate critical temperatures but wrong critical exponents. The correct exponents come from RG (Part 6.7).

## 7.4 Fluctuations and response

Fluctuations are not noise to be averaged away — they are physical phenomena with measurable consequences.

**Density fluctuations and compressibility sum rule.** The mean-square density fluctuation is:
$$\langle(\delta n)^2\rangle = \frac{k_BT}{V}\kappa_T n^2,$$
where $\kappa_T = -\frac{1}{V}(\partial V/\partial P)_T$ is the isothermal compressibility. This is the *compressibility sum rule*: density fluctuations are directly proportional to compressibility. Near the critical point, $\kappa_T \to \infty$, so density fluctuations diverge — the origin of critical opalescence. Level A.

**Critical opalescence.** Near the critical point, the correlation length $\xi$ diverges, so density fluctuations occur on all length scales up to $\xi$. Light scattering from these fluctuations causes the critical opalescence — the milky appearance of a fluid near its critical point. The scattered intensity is proportional to the structure factor $S(k) \propto \xi^2/(1 + k^2\xi^2)$ (Ornstein–Zernike form). Level A as a phenomenon; Level B for the precise form (crossover to Fisher–Burford at large $k$).

**Light scattering.** The differential scattering cross section for light from density fluctuations is:
$$\frac{d\sigma}{d\Omega} = \frac{k^4}{16\pi^2}(\Delta\epsilon)^2 S(k),$$
where $k$ is the scattering wavevector and $\Delta\epsilon$ the dielectric contrast. This is the basis of dynamic light scattering (DLS), which measures the correlation function $g^{(1)}(\tau) = e^{-Dk^2\tau}$ for Brownian particles. Level A.

**Johnson–Nyquist noise** (§5.5). The voltage noise across a resistor is $S_V = 4k_BTR$ — a direct measurement of thermal fluctuations. Level A (worked example in §5.5: 1 kΩ at 300 K gives 4.07 nV/√Hz).

**Brownian motion.** The random motion of a particle in a fluid is described by the Langevin equation (§5.9). Einstein's 1905 analysis [D07-B11] gave the mean-square displacement $\langle x^2\rangle = 2Dt$ and the relation $D = \mu k_BT$ (Einstein relation). Perrin's 1908–09 experiments [D07-B18] verified this quantitatively and determined Avogadro's number. Level A.

**Worked example — compressibility sum rule for water.** For water at 300 K, $\kappa_T = 4.6\times10^{-10}$ Pa⁻¹, $n = 3.3\times10^{28}$ m⁻³. The density fluctuation in a volume $V = 1$ µm³ $= 10^{-18}$ m³:
$$\langle(\delta n)^2\rangle = \frac{k_BT}{V}\kappa_T n^2 = \frac{4.14\times10^{-21}}{10^{-18}}(4.6\times10^{-10})(3.3\times10^{28})^2.$$
Compute: $(3.3\times10^{28})^2 = 1.089\times10^{57}$; $\kappa_T n^2 = 4.6\times10^{-10} \times 1.089\times10^{57} = 5.01\times10^{47}$ Pa⁻¹·m⁻⁶; $k_BT/V = 4.14\times10^{-3}$ J/m³; product: $4.14\times10^{-3} \times 5.01\times10^{47} = 2.07\times10^{45}$ m⁻⁶. $\sqrt{\langle(\delta n)^2\rangle} = 4.55\times10^{22}$ m⁻³. Relative fluctuation: $\delta n/n = 4.55\times10^{22}/3.3\times10^{28} = 1.38\times10^{-6}$ — about 1 part per million. Level A; this is why density fluctuations are negligible in bulk water but diverge near the critical point.

**Figure description.** *Figure 7.4 (fluctuations and response)*: four panels showing (a) the compressibility sum rule — $\langle(\delta n)^2\rangle$ vs $\kappa_T$ with the linear relation; (b) critical opalescence — a schematic of light scattering from density fluctuations with correlation length $\xi$; (c) the structure factor $S(k)$ vs $k$ showing the Ornstein–Zernike form $S(k) \propto 1/(1 + k^2\xi^2)$; (d) Brownian motion trajectory with mean-square displacement $\langle x^2\rangle = 2Dt$.

**Misconception.** *Fluctuations are just noise.* They are physical: they determine transport coefficients (Green–Kubo), cause critical opalescence, produce Johnson–Nyquist noise, and are the basis of Brownian motion. Averaging them away loses essential physics.

## 7.5 Transport phenomena

Transport — the flow of particles, momentum, and energy — is the nonequilibrium consequence of microscopic dynamics.

**Viscosity.** The shear viscosity $\eta$ relates stress to velocity gradient: $\sigma_{xy} = \eta\,\partial v_x/\partial y$. For a dilute gas, the Chapman–Enskog theory gives:
$$\eta = \frac{5}{16}\frac{\sqrt{\pi m k_BT}}{\pi\sigma^2\Omega^{(2,2)*}},$$
where $\sigma$ is the molecular diameter and $\Omega^{(2,2)*}$ the collision integral. Units: Pa·s. Level C (requires the interatomic potential); Level A for hard-sphere gases.

**Thermal conductivity.** The heat flux is $\mathbf{J}_Q = -\kappa\nabla T$. For a dilute gas:
$$\kappa = \frac{15}{4}\frac{k_B}{m}\eta \quad \text{(monatomic gas)},$$
the Eucken relation. Units: W/(m·K). Level C.

**Diffusion.** The particle flux is $\mathbf{J} = -D\nabla n$. For a Brownian particle, $D = k_BT/(6\pi\eta r)$ (Stokes–Einstein). For a gas, $D \sim \bar v\lambda/3$ where $\bar v$ is the mean speed and $\lambda$ the mean free path. Units: m²/s. Level A for Brownian motion; Level C for gases.

**Knudsen regime.** When the mean free path $\lambda$ exceeds the system size $L$ (Knudsen number $Kn = \lambda/L > 1$), the continuum description fails and transport is ballistic, not diffusive. This occurs in rarefied gases, microfluidics, and vacuum systems. Level A as a criterion; Level B for quantitative predictions.

**Worked example — transport coefficients for air at STP.** For air ($m \approx 4.8\times10^{-26}$ kg, $\sigma \approx 3.7\times10^{-10}$ m, $n = 2.69\times10^{25}$ m⁻³, $T = 300$ K):
- Mean free path: $\lambda = 1/(\sqrt{2}\pi\sigma^2 n) = 1/(1.414 \times \pi \times (3.7\times10^{-10})^2 \times 2.69\times10^{25}) = 1/(1.414 \times 3.142 \times 1.369\times10^{-19} \times 2.69\times10^{25}) = 1/(1.634\times10^7) = 6.12\times10^{-8}$ m = 61 nm.
- Viscosity: $\eta \approx \frac{1}{3}\rho\bar v\lambda$ where $\rho = nm = 1.29$ kg/m³, $\bar v = \sqrt{8k_BT/\pi m} = \sqrt{8 \times 4.14\times10^{-21}/(\pi \times 4.8\times10^{-26})} = \sqrt{2.20\times10^5} = 469$ m/s. $\eta \approx \frac{1}{3}(1.29)(469)(6.12\times10^{-8}) = 1.23\times10^{-5}$ Pa·s. Experimental: $1.85\times10^{-5}$ Pa·s — the simple estimate underestimates by ~30% (Level C; Chapman–Enskog gives the correct prefactor).
- Thermal conductivity: $\kappa \approx \frac{15}{4}(k_B/m)\eta = \frac{15}{4}(1.381\times10^{-23}/4.8\times10^{-26})(1.85\times10^{-5}) = 3.75 \times 2.877\times10^2 \times 1.85\times10^{-5} = 0.0199$ W/(m·K). Experimental: $0.026$ W/(m·K) — agreement within 25%. Level C.
- Diffusion: $D \approx \frac{1}{3}\bar v\lambda = \frac{1}{3}(469)(6.12\times10^{-8}) = 9.56\times10^{-6}$ m²/s. For air, $D_{\rm O_2-N_2} \approx 2\times10^{-5}$ m²/s — same order. Level C.

**Figure description.** *Figure 7.5 (transport phenomena)*: three panels showing (a) shear viscosity — layered fluid with velocity gradient $\partial v_x/\partial y$ and momentum transfer across layers; (b) thermal conductivity — temperature gradient $\nabla T$ and heat flux $\mathbf{J}_Q = -\kappa\nabla T$; (c) diffusion — concentration gradient $\nabla n$ and particle flux $\mathbf{J} = -D\nabla n$. Each panel shows the microscopic mechanism (molecular collisions) and the macroscopic law (Fick's, Fourier's, Newton's).

**Misconception.** *Transport coefficients are material constants.* They depend on temperature, density, and state (gas vs liquid). For gases, $\eta$ increases with $\sqrt{T}$ (hard-sphere model); for liquids, $\eta$ decreases with $T$ (activated hopping). The temperature dependence is a diagnostic of the underlying mechanism.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        07 — Statistical Mechanics
CURRENT DOCUMENT ID:   PHYS-D07
CURRENT PART:          7A complete (Part 7 first half); Parts 1–7A done
CURRENT CHAPTER:       Part 7 Phenomena & Mechanisms — Part A
                       (Ideal gases, quantum gases, interacting systems,
                       fluctuations & response, transport)
COMPLETED SECTIONS:    Part 7A §§7.1–7.5 (ideal gases: Sackur–Tetrode, Mayer
                       relation, Joule–Thomson, heat capacities; quantum gases:
                       blackbody, phonons/Debye T³, BEC with worked T_c for
                       Rb-87, degenerate Fermi gas; interacting systems: virial
                       expansion, van der Waals with worked CO₂ critical point,
                       Mayer cluster expansion, lattice gas–Ising equivalence;
                       fluctuations & response: compressibility sum rule,
                       critical opalescence, light scattering, Johnson–Nyquist,
                       Brownian motion with worked water fluctuation; transport:
                       viscosity, thermal conductivity, diffusion, Knudsen
                       regime with worked air transport coefficients)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7B §7.6–7.10 (Installment 07); Part 8 Experiments
                       (§§8.1–8.7, Installment 07); Parts 9–15
APPROXIMATE WORD COUNT: ~4,700 this installment; cumulative ~38,944 of 75,000
                       (~52%) — verified with wc -w
SOURCES CONSULTED:     Tier-1: [D07-B06], [D07-B08], [D07-B09]–[D07-B11],
                       [D07-B13]–[D07-B14], [D07-B18], [D07-B23]–[D07-B25],
                       [D07-B36], [D07-B44]–[D07-B49], [D07-B57],
                       [D07-B60], [D07-B67], [D07-B73]–[D07-B79], [D07-B85],
                       [D07-B93]–[D07-B94]; textbooks [D07-B52]–[D07-B56],
                       [D07-B60]–[D07-B66], [D07-B68]–[D07-B71],
                       [D07-B73]–[D07-B90]
EQUATIONS DOCUMENTED:  Sackur–Tetrode (repeated); B₂(T) Mayer f-function
                       integral; μ_JT Joule–Thomson coefficient; C_V quantum
                       corrections (Dulong–Petit vs Debye); Planck spectrum
                       (repeated); Debye C_V phonon formula; T_c BEC formula
                       (worked: Rb-87 at n = 10²⁰ m⁻³ → 403 nK); Sommerfeld
                       C_V ≈ (π²/2)Nk_BT/T_F; virial expansion; van der Waals
                       equation (worked: CO₂ T_c = 303.9 K, P_c = 73.0 atm);
                       Mayer cluster expansion; lattice gas–Ising mapping;
                       compressibility sum rule ⟨δn²⟩ = (k_BT/V)κ_Tn² (worked:
                       water, δn/n ≈ 1.4×10⁻⁶); Ornstein–Zernike S(k);
                       light scattering dσ/dΩ; Einstein D = μk_BT; Chapman–
                       Enskog η; Eucken κ = (15/4)(k_B/m)η; Knudsen number;
                       Stokes–Einstein D = k_BT/6πηr; air transport worked
                       example (λ = 61 nm, η ≈ 1.23×10⁻⁵ Pa·s vs exp
                       1.85×10⁻⁵, κ ≈ 0.020 W/m·K vs exp 0.026)
IMPORTANT CONCEPTS ESTABLISHED: ideal gas as exactly solvable model;
                       quantum statistics (Planck, Debye, BEC, Fermi gas);
                       interacting systems (virial, van der Waals, cluster
                       expansion); fluctuations as physical phenomena;
                       compressibility sum rule; critical opalescence;
                       transport coefficients and their microscopic origins;
                       Knudsen regime as breakdown of continuum
CROSS-REFERENCES CREATED: D03 (math), D06 (thermodynamics), D13/D27
                       (semiconductor/phonon), D20/D26/D29 (quantum/condensed
                       matter/BEC), D32/D34 (astrophysics), D36 (plasma),
                       D38 (biophysics), D42 (simulation), D49 (chaos), D50
                       (active matter)
UNRESOLVED RESEARCH QUESTIONS: quantitative liquid-state theory (Percus–
                       Yevick, DFT); anomalous transport in low dimensions;
                       Knudsen regime quantitative predictions
KNOWN ERRORS REQUIRING REVIEW: Part 3 section numbering — content sections were
                       numbered §3.1–§3.13 in Installment 02 while TOC §3.11 is
                       the misconceptions catalog; this installment labels the
                       catalog "§3.11" per TOC, producing a duplicate section
                       number with Installment 02's §3.11 (correlation/response).
                       Renumbering deferred to Part 13 archive pass.
EXACT NEXT GENERATION TASK: Write PHYS-D07-Inst-07.md — Part 7B §7.6–7.10
                       (nonequilibrium steady states; stochastic phenomena;
                       critical phenomena; negative temperatures; chemical
                       equilibrium) + Part 8 Experiments §§8.1–8.7
```
