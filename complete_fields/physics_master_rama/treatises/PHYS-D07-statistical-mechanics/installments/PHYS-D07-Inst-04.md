---
title: "PHYSICS DOMAIN 07 — STATISTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D07-statistical-mechanics/installments/PHYS-D07-Inst-04.md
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
actual_word_count: "~8,100 (this installment, per wc -w; cumulative"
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
ACTUAL WORD COUNT:      ~8,100 (this installment, per wc -w; cumulative
                        updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 9 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Installments 01–03 content (ensembles, partition
                        functions, β ≡ 1/k_BT, distribution functions, Liouville
                        measure, kinetic equations, density matrices, special
                        functions, generating functions); multivariable calculus
                        and basic probability theory assumed
PRIMARY SUBJECTS:       Part 5 Fundamental Laws, Principles & Equations —
                        equation catalog; partition functions and thermodynamic
                        potentials; statistical definitions of T, P, β;
                        quantum statistics and Planck spectrum; linear response
                        and fluctuation–dissipation; fluctuation theorems;
                        critical scaling relations; master equation and
                        detailed balance; stochastic conventions; information
                        equations; classification table
RELATED DOMAINS:        PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D20, PHYS-D21,
                        PHYS-D26, PHYS-D36, PHYS-D38, PHYS-D42, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Boltzmann/Liouville/master/Fokker–Planck equations;
                        partition-function formalism; Kubo/Green–Kubo response
                        integrals; fluctuation theorem statements; Landau
                        free-energy expansion; critical scaling relations;
                        Itô/Stratonovich calculus; Shannon entropy and
                        relative entropy
EXPERIMENTAL REQUIREMENTS: None assumed; experimental anchors deferred to
                        Part 8 (this part states the equations only)
PRIMARY SOURCES:        Boltzmann Sitzungsber. Wien (1872, 1877); Gibbs
                        Elementary Principles (1902); Fokker (1914); Onsager
                        Phys. Rev. (1931); Callen–Welton Phys. Rev. (1951);
                        Kubo J. Phys. Soc. Jpn. (1957); Johnson/Nyquist Phys.
                        Rev. (1928); Jarzynski Phys. Rev. Lett. (1997); Crooks
                        Phys. Rev. E (1999); Landau–Lifshitz Statistical
                        Physics; Schnakenberg Rev. Mod. Phys. (1976)
SECONDARY SOURCES:      Pathria & Beale; Huang; Chandler; Reichl; Kubo I–II;
                        van Kampen; Gardiner; Risken; Sethna; Baxter; Kac;
                        Feller; Cover–Thomas; Landau–Lifshitz
KNOWN LIMITATIONS:      Equation catalog states results at physical-use level;
                        derivations deferred to cited monographs; Parts 6–15
                        pending
NEXT INSTALLMENT:       PHYS-D07-Inst-05.md (Part 6 Theoretical Frameworks &
                        Models §§6.1–6.10)
```

**Installment:** 04 · **Parts covered:** Part 5 §§5.1–5.11 (Fundamental Laws, Principles & Equations, complete) · **Evidence classification:** Level A (established), B (strongly supported), C (models with known limitations), D (active research), E (speculative) marked inline per directive §7.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

The preceding parts established the *objects* of statistical mechanics — microstates, ensembles, partition functions, distributions — and the *mathematics* needed to manipulate them. Part 5 now collects the **equations**: the laws that relate these objects to measurable quantities, stated with their symbols, units, domains of validity, and level of establishment. The organizing principle is that every equation here is either (i) a *definition* (statistical temperature, entropy), (ii) a *consequence* of the ensemble postulate (fluctuation–dissipation, fluctuation theorems), or (iii) a *model* whose approximations must be stated (Boltzmann equation, Langevin equation, Landau theory). The final section (§5.11) tabulates this classification explicitly, because in applied work the single most dangerous error is treating a Level-C model as a Level-A law.

## 5.1 Equation catalog: the kinetic hierarchy

The kinetic equations of §4.5 form a hierarchy of descriptions at decreasing resolution. Each is stated here with symbols, units, and validity.

**Liouville equation** (exact, reversible; Level A). For the $N$-particle phase-space density $ho(\Gamma, t)$ with $\Gamma = (\mathbf{q}_1,\dots,\mathbf{q}_N;\mathbf{p}_1,\dots,\mathbf{p}_N)$:
$$\frac{\partial\rho}{\partial t} + \{\rho, H\} = 0, \qquad \{f,g\} = \sum_i\left(\frac{\partial f}{\partial q_i}\frac{\partial g}{\partial p_i} - \frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q_i}\right).$$
Units: $\rho$ has units of inverse phase-space volume; the Poisson bracket carries units of $[\text{quantity}]^2/([\text{action}]\cdot[\text{time}])$ such that each term of the equation has units of $\rho$/time. Validity: classical Hamiltonian systems, no dissipation; the quantum analogue is the von Neumann equation $\dot\rho = -i[H,\rho]/\hbar$ (§6.2). The Liouville equation conserves *every* functional $\int F(\rho)\,d\Gamma$, which is precisely why it cannot by itself produce irreversibility — the H-theorem must come from a coarse-grained descendant.

**Boltzmann equation** (Level C; exact only for dilute gases under molecular chaos). For the one-particle distribution $f(\mathbf{r},\mathbf{v},t)$, normalized so that $n(\mathbf{r},t) = \int f\,d^3v$ is the number density:
$$\frac{\partial f}{\partial t} + \mathbf{v}\cdot\nabla_{\mathbf{r}} f + \frac{\mathbf{F}}{m}\cdot\nabla_{\mathbf{v}} f = \left(\frac{\partial f}{\partial t}\right)_{\rm coll} = \int d^3v_1\int d\Omega\,|\mathbf{v}-\mathbf{v}_1|\,\frac{d\sigma}{d\Omega}\left[f'f_1' - f f_1\right].$$
Units: $f$ has units of number per (volume × velocity³); the collision integral has the same units as $\partial f/\partial t$, i.e., number/(volume·velocity³·time). The differential cross section $d\sigma/d\Omega$ has units of area per solid angle. Validity: $n\lambda^3 \ll 1$ where $\lambda$ is the interaction range; binary collisions only; molecular chaos (Stosszahlansatz) — the postulate that pre-collision velocities are uncorrelated. The Enskog correction [D07-B49] extends validity to moderate densities by accounting for excluded volume and collisional transfer; it remains a Level-C model.

**H-functional / H-theorem** (Level B as a theorem *given* the Stosszahlansatz; Level C as a derivation of the second law). With $H(t) = \int f\ln f\,d^3r\,d^3v$ (units: number/volume·velocity³ × dimensionless), Boltzmann showed $dH/dt \le 0$ for the *spatially homogeneous* case, with equality iff $f$ is Maxwellian. The statistical entropy is $S = -k_B H + \text{const}$, and $dS/dt \ge 0$ is the microscopic statement of the second law for dilute gases. Loschmidt's paradox (1876 [D07-B44]) and Zermelo's recurrence objection (1896 [D07-B45]) expose that the proof is time-asymmetric at exactly one point — the chaos assumption — and that no time-symmetric microdynamics can prove monotonic entropy increase for *all* initial conditions; the resolution (typicality, coarse-graining, chaotic mixing) is Level B and treated in Part 12.

**Master equation** (Level A as a Markov-process definition; Level C as a model of a given physical system). For probabilities $P_i(t)$ on discrete states:
$$\frac{dP_i}{dt} = \sum_j \left[W_{j\to i}P_j - W_{i\to j}P_i\right],$$
where $W_{i\to j}$ is the transition rate (units: 1/time). Validity: requires the Markov property (memoryless transitions) — exact for Poissonian baths, chemical reaction networks with well-mixed reactants, and effective descriptions after coarse-graining; approximate for systems with memory (glasses, biomolecular folding intermediates) where non-Markovian generalized master equations or memory kernels are required (Level C; Mori–Zwanzig, §6.4).

**Fokker–Planck equation** (Level A as a PDE for diffusive Markov processes; Level C for any specific physical derivation). For a probability density $P(x,t)$:
$$\frac{\partial P}{\partial t} = -\frac{\partial}{\partial x}\left[A(x)P\right] + \frac{\partial^2}{\partial x^2}\left[B(x)P\right],$$
with drift $A(x)$ (units: $x$/time) and diffusion $B(x)$ (units: $x^2$/time). It is the continuum limit of the master equation and the exact PDE obeyed by Brownian motion, birth–death processes, and overdamped Langevin dynamics (Level A; Risken [D07-B60]). For $x$ a position in $d$ dimensions, $B = 2D$ with $D$ the diffusion coefficient.

**Langevin equation** (Level A as a stochastic model once noise statistics are fixed; Level C as a derivation from first principles). For a particle of mass $m$ in a potential $U(x)$:
$$m\ddot{x} = -\gamma\dot{x} - \frac{dU}{dx} + \xi(t), \qquad \langle\xi(t)\xi(t')\rangle = 2\gamma k_BT\,\delta(t-t').$$
Units: $\gamma$ is the friction coefficient (kg/s); the noise correlator has units of (force)²·time = kg²·m²/s³, consistent with $\gamma k_BT$ having units (kg/s)(J) = kg²·m²/s³. The noise strength is fixed by the fluctuation–dissipation theorem (§5.5) — it is *not* a free parameter. Validity: Markovian bath, Gaussian white noise; fails for colored noise (non-Markovian baths, active particles) where the memory kernel must be retained (Level C; D50).

**Worked example — dimensional audit of the Langevin equation.** Take a 1-µm-diameter polystyrene bead in water at $T = 298$ K. Stokes friction: $\gamma = 6\pi\eta r$ with $\eta = 8.9\times10^{-4}$ Pa·s, $r = 5.0\times10^{-7}$ m → $\gamma = 6\pi(8.9\times10^{-4})(5.0\times10^{-7}) = 8.39\times10^{-9}$ kg/s. Check units: Pa·s × m = (kg/(m·s))·m = kg/s. ✓. Noise strength: $2\gamma k_BT = 2(8.39\times10^{-9})(1.380649\times10^{-23})(298) = 6.91\times10^{-29}$ (kg/s)(J) = 6.91×10⁻²⁹ kg²·m²/s³. ✓ (force²·time). The bead's inertial time $\tau = m/\gamma$: $m = \rho \cdot \tfrac{4}{3}\pi r^3 = 1050 \cdot \tfrac{4}{3}\pi(5\times10^{-7})^3 = 5.5\times10^{-16}$ kg → $\tau \approx 6.5\times10^{-8}$ s, so the overdamped limit ($\gamma\dot x$ dominates $m\ddot x$) is excellent for $t \gg 10^{-7}$ s — the regime of essentially all optical-tweezer experiments (§8.6). This is a Level-A calculation: Stokes drag and the FDT noise are both established.

**Figure description.** *Figure 5.1 (kinetic hierarchy)*: a vertical cascade diagram. At the top, the $N$-particle Liouville equation acting on $\rho_N(\Gamma)$; successive partial integrations over particle coordinates (BBGKY hierarchy, §4.5) reduce to the one-particle Boltzmann equation with a collision integral; coarse-graining in momentum yields the Fokker–Planck equation; discretizing position yields the master equation; and the stochastic trajectory level is the Langevin equation. Arrows point downward labeled "integrate out degrees of freedom"; each level is annotated with its information loss and its level of establishment (A/B/C).

**Misconception.** *The equations form a strict hierarchy of approximations.* They form a hierarchy of *descriptions*, but each is the exact equation *for its own level* — the Fokker–Planck equation is not an approximation to the master equation; it is its continuum limit, exact in the limit of small jumps (Level A). The approximation enters when one *derives* a lower-level equation from a higher one (e.g., Boltzmann from Liouville requires molecular chaos).

## 5.2 Partition functions and thermodynamic potentials

The partition functions are the generating functions from which every equilibrium quantity follows. All are Level-A definitions; their *evaluation* for interacting systems is Level-C (approximations) or Level-D (open).

**Microcanonical.** The density of states $\Omega(E,V,N)$ counts microstates with energy in $[E, E+dE]$; $S = k_B\ln\Omega$ (Boltzmann, 1877 [D07-B06]). The entropy is the fundamental potential: $1/T = \partial S/\partial E|_{V,N}$, $P/T = \partial S/\partial V|_{E,N}$, $-\mu/T = \partial S/\partial N|_{E,V}$.

**Canonical.** For a system at temperature $T$ in contact with a heat bath:
$$Z(T,V,N) = \sum_i e^{-\beta E_i} = \mathrm{Tr}\,e^{-\beta H}, \qquad \beta \equiv \frac{1}{k_BT},$$
with $H$ the Hamiltonian. Units: $Z$ is dimensionless; $\beta$ has units of inverse energy (J⁻¹). All thermodynamic quantities derive from $\ln Z$:
$$F = -k_BT\ln Z, \qquad U = -\frac{\partial\ln Z}{\partial\beta}\bigg|_{V,N}, \qquad S = k_B\ln Z + \frac{U}{T},$$
$$P = k_BT\frac{\partial\ln Z}{\partial V}\bigg|_{T,N}, \qquad \langle A\rangle = \frac{1}{Z}\mathrm{Tr}\left(A\,e^{-\beta H}\right).$$
The canonical weight $e^{-\beta E_i}$ is the *Boltzmann factor*; its normalization is the partition function.

**Grand canonical.** For a system at temperature $T$ and chemical potential $\mu$ exchanging particles:
$$\Xi(T,V,\mu) = \sum_{N,i} e^{-\beta(E_i - \mu N)} = \mathrm{Tr}\,e^{-\beta(H - \mu N)},$$
$$\Omega_G = -k_BT\ln\Xi \quad (\text{grand potential}), \qquad \langle N\rangle = k_BT\frac{\partial\ln\Xi}{\partial\mu}\bigg|_{T,V}.$$
Units: $\Xi$ dimensionless; $\Omega_G$ has units of energy; $\mu$ has units of energy per particle (J).

**Sackur–Tetrode equation.** For a monatomic ideal gas of $N$ indistinguishable particles of mass $m$ in volume $V$:
$$S = Nk_B\left[\ln\left(\frac{V}{N}\left(\frac{4\pi m U}{3Nh^2}\right)^{3/2}\right) + \frac{5}{2}\right] = Nk_B\left[\ln\left(\frac{V}{N\lambda_T^3}\right) + \frac{5}{2}\right],$$
where $\lambda_T = h/\sqrt{2\pi m k_BT}$ is the thermal de Broglie wavelength. Derived in Installment 03 (§4.4) by Stirling asymptotics; stated here as the canonical result for absolute entropy of a classical ideal gas (Level A within classical statistical mechanics; quantum corrections at high density/low $T$ are Level A via the Bose/Fermi integrals of §4.7).

**Worked example — Sackur–Tetrode for argon at STP.** Take $N = N_A = 6.02214076\times10^{23}$ atoms of $^{40}$Ar at $T = 298.15$ K, $P = 1$ atm. Molar mass $M = 39.948$ g/mol → $m = M/N_A = 6.634\times10^{-26}$ kg. Thermal wavelength: $\lambda_T = h/\sqrt{2\pi m k_BT}$. Compute: $2\pi m k_BT = 2\pi(6.634\times10^{-26})(1.380649\times10^{-23})(298.15) = 1.713\times10^{-45}$ J·kg; $\sqrt{\cdot} = 4.139\times10^{-23}$ kg·m/s; $\lambda_T = 6.626\times10^{-34}/4.139\times10^{-23} = 1.601\times10^{-11}$ m = 16.0 pm. Volume per atom: $V/N = k_BT/P = (1.380649\times10^{-23})(298.15)/(1.01325\times10^5) = 4.062\times10^{-26}$ m³. Then $V/(N\lambda_T^3) = 4.062\times10^{-26}/(1.601\times10^{-11})^3 = 4.062\times10^{-26}/4.105\times10^{-33} = 9.895\times10^6$. $\ln(9.895\times10^6) = 16.107$. Bracket: $16.107 + 2.5 = 18.607$. $S_m = R\times18.607 = 8.31446\times18.607 = 154.7$ J/(mol·K). Unit check: $R$ [J/(mol·K)] × dimensionless bracket → J/(mol·K). ✓ (Experimental absolute entropy of Ar gas at 298 K is ≈ 154.8 J/(mol·K) — agreement within 0.1%, Level A.)

**Figure description.** *Figure 5.2 (ensemble potentials)*: a triangle of ensembles. Microcanonical at the apex with variables $(E,V,N)$ and potential $S(E,V,N)$; canonical below with $(T,V,N)$ and $F(T,V,N) = E - TS$; grand canonical at the base with $(T,V,\mu)$ and $\Omega_G = E - TS - \mu N$. Arrows between levels labeled by Legendre transforms: $F = E - TS$ (microcanonical→canonical), $\Omega_G = F - \mu N$ (canonical→grand canonical). Each node lists its natural fluctuation: $\Delta E$ in canonical, $\Delta N$ in grand canonical.

**Misconception.** *The partition function is a normalization constant.* It is the *generating function* of all equilibrium thermodynamics: every potential, every fluctuation, and every response function is a derivative of $\ln Z$ or $\ln\Xi$ (Level A; see M13 of the Part-3 catalog).

## 5.3 Statistical definitions of temperature, pressure, and chemical potential

The thermodynamic quantities are *defined* statistically through entropy derivatives, then *computed* through partition functions. The chain is:

$$\frac{1}{T} = \left(\frac{\partial S}{\partial E}\right)_{V,N} = \frac{\partial \ln\Omega}{\partial E}\bigg|_{V,N} \quad \xrightarrow{\text{Stirling}} \quad \beta = \frac{\partial\ln Z}{\partial\langle E\rangle}\bigg|_{V,N}$$
$$P = T\left(\frac{\partial S}{\partial V}\right)_{E,N} = -\left(\frac{\partial F}{\partial V}\right)_{T,N} = k_BT\frac{\partial\ln Z}{\partial V}\bigg|_{T,N}$$
$$\mu = -T\left(\frac{\partial S}{\partial N}\right)_{E,V} = \left(\frac{\partial F}{\partial N}\right)_{T,V} = -k_BT\frac{\partial\ln\Xi}{\partial N}\bigg|_{T,V}.$$
Units: $1/T$ has units of inverse temperature (K⁻¹); $\beta$ inverse energy (J⁻¹); $P$ in Pa; $\mu$ in J. These are Level-A *definitions*; their *evaluation* requires $S$ or $Z$ for the specific system.

**Derivation of $\beta = \partial\ln Z/\partial E$.** In the canonical ensemble, $Z = \sum_i e^{-\beta E_i}$. The mean energy $\langle E\rangle = -\partial\ln Z/\partial\beta$. The entropy is $S = k_B(\ln Z + \beta\langle E\rangle)$. Then
$$\frac{1}{T} = \frac{1}{k_B}\frac{\partial S}{\partial \langle E\rangle} = \frac{\partial}{\partial\langle E\rangle}\left(\ln Z + \beta\langle E\rangle\right).$$
Using $\partial\ln Z/\partial\beta = -\langle E\rangle$ and the chain rule, this reduces to $\beta = \partial\ln Z/\partial\langle E\rangle$ — the canonical definition of temperature is consistent with the microcanonical one in the thermodynamic limit (Level A; equivalence of ensembles).

**Pressure from the partition function.** For a classical system, $Z \propto V^N$ for an ideal gas, so $\partial\ln Z/\partial V = N/V$ and $P = k_BT N/V = nk_BT$ — recovering the ideal-gas law from first principles (Level A). For interacting systems, $\partial\ln Z/\partial V$ includes the virial correction (see §5.7 and Part 7.3).

**Worked example — chemical potential of an ideal gas.** For a monatomic ideal gas, $\ln Z = N\ln(V/N) + N\ln(T^{3/2}) + N\ln(\text{const}) + N$ (Sackur–Tetrode form). Then $\mu = \partial F/\partial N|_{T,V} = -k_BT\partial\ln Z/\partial N|_{T,V}$. Compute: $F = -Nk_BT\ln(Z_1/N) - Nk_BT$ where $Z_1 = V/\lambda_T^3$ is the single-particle partition function. $\mu = -k_BT\ln(Z_1/N) = -k_BT\ln(V/(N\lambda_T^3))$. Units: $V/(N\lambda_T^3)$ dimensionless → $\mu$ in J. ✓. For Ar at 298 K, 1 atm: $V/(N\lambda_T^3) = 9.895\times10^6$ (from §5.2), so $\mu = -k_BT\ln(9.895\times10^6) = -(1.380649\times10^{-23})(298.15)(16.107) = -6.63\times10^{-20}$ J $= -4.0\times10^{4}$ J/mol $= -40$ kJ/mol. Level A; agrees with tabulated values.

**Figure description.** *Figure 5.3 (Legendre transform chain)*: a horizontal chain showing $S(E,V,N) \to F(T,V,N) \to \Omega_G(T,V,\mu)$ via Legendre transforms, with each step labeled by the variable exchanged ($E\leftrightarrow T$, $N\leftrightarrow\mu$) and the natural fluctuation introduced. A second row shows the statistical definitions ($1/T = \partial S/\partial E$ etc.) feeding into the partition-function derivatives ($\beta = \partial\ln Z/\partial E$, $P = k_BT\partial\ln Z/\partial V$, $\mu = -k_BT\partial\ln\Xi/\partial N$).

**Misconception.** *Temperature is a Lagrange multiplier, not a physical quantity.* $\beta$ *is* a Lagrange multiplier in the MaxEnt derivation (§5.10), but it is identified with $1/k_BT$ by matching to the thermodynamic definition $1/T = \partial S/\partial E$. The identification is Level-A exact in equilibrium; calling $\beta$ "just a multiplier" obscures that the multiplier *is* the physical temperature.

## 5.4 Quantum statistics and the Planck spectrum

The quantum distributions follow from symmetrization: bosons occupy states with unrestricted occupation numbers, fermions with $n_k \in \{0,1\}$. The mean occupation number of a single-particle state of energy $\epsilon$ is:

$$\bar n_{\rm MB} = e^{-\beta(\epsilon - \mu)} \quad \text{(classical limit, all three)}$$
$$\bar n_{\rm BE} = \frac{1}{e^{\beta(\epsilon - \mu)} - 1} \quad \text{(bosons, } \epsilon > \mu\text{)}$$
$$\bar n_{\rm FD} = \frac{1}{e^{\beta(\epsilon - \mu)} + 1} \quad \text{(fermions)}.$$
Units: $\bar n$ is dimensionless (a mean number). The BE distribution diverges as $\epsilon \to \mu^+$ — the mathematical origin of Bose–Einstein condensation (§7.2). The FD distribution has the step-function limit $\bar n \to \Theta(\mu - \epsilon)$ as $T\to 0$ — the Fermi surface.

**Planck spectrum.** For photons (massless bosons with $\mu = 0$, two polarizations), the spectral energy density per unit frequency is:
$$u(\nu, T) = \frac{8\pi h\nu^3}{c^3}\frac{1}{e^{h\nu/k_BT} - 1},$$
with units of J·m⁻³·Hz⁻¹. The prefactor $8\pi h\nu^3/c^3$ is the mode density (two polarizations × $4\pi\nu^2/c^2$ modes per unit volume per unit frequency × $h\nu$ energy per quantum). Integrating over $\nu$ gives the Stefan–Boltzmann law $u = aT^4$ with $a = 4\sigma/c = 7.566\times10^{-16}$ J·m⁻³·K⁻⁴ (Level A).

**Worked example — blackbody peak and energy density.** At $T = 300$ K, Wien's displacement law gives $\nu_{\rm max}$ where $h\nu/k_BT \approx 2.821$: $\nu_{\rm max} = 2.821 k_BT/h = 2.821(1.380649\times10^{-23})(300)/(6.626\times10^{-34}) = 1.762\times10^{13}$ Hz = 17.6 THz, corresponding to $\lambda = c/\nu = 17.0$ µm — mid-infrared. Energy density: $u = aT^4 = (7.566\times10^{-16})(300)^4 = 7.566\times10^{-16}\times8.1\times10^9 = 6.13\times10^{-6}$ J/m³. Per unit frequency at the peak: $u(\nu_{\rm max}) = \frac{8\pi h\nu^3}{c^3}\frac{1}{e^{2.821}-1}$. Compute: $8\pi h\nu^3/c^3 = 8\pi(6.626\times10^{-34})(1.762\times10^{13})^3/(3\times10^8)^3$. $(1.762\times10^{13})^3 = 5.468\times10^{39}$; numerator: $8\pi(6.626\times10^{-34})(5.468\times10^{39}) = 9.117\times10^7$; denominator $2.7\times10^{25}$; ratio = $3.376\times10^{-18}$ J·s/m³·Hz⁻¹·(dimensionless denominator factor). $e^{2.821}-1 = 16.78-1 = 15.78$. $u(\nu_{\rm max}) = 3.376\times10^{-18}/15.78 = 2.14\times10^{-19}$ J·m⁻³·Hz⁻¹. Unit check: J·m⁻³·Hz⁻¹ = J·m⁻³·s (since Hz⁻¹ = s). ✓ Level A.

**Figure description.** *Figure 5.4 (distribution functions)*: three panels on a log-linear plot of $\bar n$ vs $\epsilon - \mu$. (a) Maxwell–Boltzmann: straight line with slope $-\beta$, valid for $\bar n \ll 1$; (b) Bose–Einstein: curve diverging at $\epsilon = \mu$, shaded region $\bar n > 1$ where classical statistics fail; (c) Fermi–Dirac: sigmoid centered at $\epsilon = \mu$ with width $\sim k_BT$, saturating at $\bar n = 1$ for $\epsilon \ll \mu$. A horizontal dashed line at $\bar n = 1$ marks the quantum boundary.

**Misconception.** *The Planck spectrum is an empirical fit.* It is the *exact* equilibrium spectrum of a photon gas derived from Bose statistics plus the mode density of the electromagnetic field — no fitting parameters beyond $h$ and $c$ (Level A; Planck 1900/1901 [D07-B09], [D07-B10]). The "quantum hypothesis" was forced by the requirement that $u(\nu,T) \to 0$ as $\nu \to \infty$ (Rayleigh–Jeans catastrophe) while $u \propto T$ as $\nu \to 0$.

## 5.5 Response and transport: Kubo, Onsager, Green–Kubo, FDT

Linear response theory connects equilibrium fluctuations to nonequilibrium transport. The central results are Level A.

**Kubo formula.** For a perturbation $H' = -f(t)A$ coupling to observable $A$, the induced change in observable $B$ at time $t$ is:
$$\Delta\langle B(t)\rangle = \int_{-\infty}^{t} dt'\,\chi_{BA}(t-t')f(t'), \qquad \chi_{BA}(t) = \frac{i}{\hbar}\Theta(t)\langle[B(t),A(0)]\rangle_{\rm eq} \quad (\text{quantum})$$
$$\chi_{BA}(t) = -\beta\frac{d}{dt}\langle B(t)A(0)\rangle_{\rm eq} \quad (\text{classical, } t>0),$$
with $\chi$ the response function (units: $[B][A]/\text{energy}$ for the classical form). The classical form follows from the Liouville equation and is Level A; the quantum form requires $[B(t),A(0)]$ and is Level A for quantum systems (Kubo 1957 [D07-B26]).

**Onsager reciprocal relations.** For coupled irreversible fluxes $J_i$ driven by thermodynamic forces $X_j$:
$$J_i = \sum_j L_{ij}X_j, \qquad L_{ij} = L_{ji} \quad (\text{Onsager reciprocity, Level A for systems with time-reversal symmetry}).$$
The $L_{ij}$ are phenomenological coefficients (units depend on the flux/force pair); reciprocity follows from microscopic reversibility and is Level A *given* the linear regime. Examples: thermoelectric effect ($L_{12}$ couples heat and charge fluxes), thermodiffusion (Soret effect).

**Green–Kubo relations.** Transport coefficients are integrals of equilibrium time-correlation functions:
$$D = \int_0^\infty dt\,\langle v(0)v(t)\rangle, \qquad \sigma = \frac{1}{k_BT}\int_0^\infty dt\,\langle J(0)J(t)\rangle, \qquad \kappa = \frac{1}{k_BT^2}\int_0^\infty dt\,\langle J_Q(0)J_Q(t)\rangle,$$
for diffusion, electrical conductivity, and thermal conductivity respectively. Units check for $D$: $\langle vv\rangle$ has units m²/s², $dt$ has s → m²/s. ✓. Level A as exact relations in the linear-response regime; their *evaluation* requires the correlation functions (Level C for interacting systems).

**Einstein relation.** For a Brownian particle, $D = \mu k_BT$ where $\mu$ is the mobility (velocity per unit force, units s/kg). Derivation: in equilibrium, the drift velocity under force $F$ is $v_d = \mu F$; the diffusion coefficient from the same microscopic dynamics is $D$; the fluctuation–dissipation theorem (below) forces $D = \mu k_BT$. Level A (Einstein 1905 [D07-B11]).

**Johnson–Nyquist noise.** The voltage noise spectral density across a resistor $R$ at temperature $T$ is:
$$S_V(\omega) = 4k_BTR \quad \text{(V}^2/\text{Hz, classical limit } \hbar\omega \ll k_BT\text{)},$$
with quantum correction $S_V(\omega) = 4R\hbar\omega\left[n_B(\omega) + \tfrac{1}{2}\right]$ where $n_B = 1/(e^{\beta\hbar\omega}-1)$. Level A (Johnson 1928, Nyquist 1928 [D07-B25]).

**Worked example — Johnson–Nyquist noise in a 1 kΩ resistor at 300 K.** Classical regime requires $\hbar\omega \ll k_BT$: at $\omega/2\pi = 1$ GHz, $\hbar\omega = 6.6\times10^{-25}$ J vs $k_BT = 4.14\times10^{-21}$ J — ratio $1.6\times10^{-4}$, deeply classical. $S_V = 4k_BTR = 4(1.380649\times10^{-23})(300)(10^3) = 1.657\times10^{-17}$ V²/Hz. In a 1 Hz bandwidth, $\langle V^2\rangle = 1.657\times10^{-17}$ V² → $V_{\rm rms} = \sqrt{1.657\times10^{-17}} = 4.07\times10^{-9}$ V = 4.07 nV. Unit check: $k_BTR$ = J·Ω = J·(V/A) = J·(V²/W) = V²·s (since J/W = s); times Hz⁻¹ = s → V²/Hz × Hz = V². ✓. Level A; this is the noise floor of every precision electrical measurement.

**Fluctuation–dissipation theorem (FDT).** The general statement: the response of a system to a weak perturbation is determined by the *same* correlation functions that describe its equilibrium fluctuations. Classical form (Callen–Welton 1951 [D07-B24], Kubo 1957 [D07-B26]):
$$\chi''_{AB}(\omega) = \frac{\beta\omega}{2}\,S_{AB}(\omega),$$
where $\chi''$ is the imaginary (dissipative) part of the response and $S_{AB}$ is the symmetrized fluctuation spectrum. Level A for equilibrium systems; violations occur in driven steady states and active matter (Level B as a diagnostic).

**Figure description.** *Figure 5.5 (fluctuation–dissipation schematic)*: two panels. Left: a system with an applied force $F(t)$ (input) producing response $\langle x(t)\rangle$ (output) via the response function $\chi(t)$. Right: the same system at equilibrium showing spontaneous fluctuations $x(t)$ with correlation $C(t) = \langle x(0)x(t)\rangle$. An arrow labeled "FDT" connects them: the dissipative part of $\chi$ equals $\beta\dot C$ (classical) or $\beta\omega S/2$ (spectral form). The figure emphasizes that *the same microscopic dynamics* produces both panels.

**Misconception.** *Green–Kubo relations are approximations.* They are *exact* within linear response (Level A); the approximation is in *truncating* the correlation-function integral or modeling the dynamics (Level C). The Einstein relation $D = \mu k_BT$ is not an approximation — it is a theorem for systems in thermal equilibrium (Level A).

## 5.6 Fluctuation theorems

Fluctuation theorems are *exact* relations for entropy production and work in nonequilibrium processes, valid arbitrarily far from equilibrium (Level A as mathematical identities; their regime of applicability — Markovian vs Hamiltonian dynamics — is Level B).

**Jarzynski equality** (Jarzynski 1997 [D07-B28]). For a system driven from equilibrium at $\lambda = 0$ to $\lambda = \tau$ by a protocol, the nonequilibrium work $W$ satisfies:
$$\left\langle e^{-\beta W}\right\rangle = e^{-\beta\Delta F},$$
where $\Delta F = F(\tau) - F(0)$ is the equilibrium free-energy difference. Units: $W$ in J, $\beta W$ dimensionless, $\Delta F$ in J. Validity: initial equilibrium, Hamiltonian dynamics with thermal bath (stochastic or deterministic), $\beta$ fixed. Level A.

**Crooks fluctuation theorem** (Crooks 1999 [D07-B29]). For the same protocol and its time-reversal:
$$\frac{P_F(W)}{P_R(-W)} = e^{\beta(W - \Delta F)},$$
where $P_F(W)$ is the work distribution for the forward process and $P_R(-W)$ for the reverse. This is a stronger statement than Jarzynski (which follows by integration) and directly implies the second law on average: $\langle W\rangle \ge \Delta F$ (Level A).

**Evans–Searles / Gallavotti–Cohen fluctuation theorem.** For the entropy production $\Sigma$ over time $\tau$ in a nonequilibrium steady state:
$$\frac{P(+\Sigma)}{P(-\Sigma)} = e^{\Sigma}, \qquad \frac{P(+\sigma)}{P(-\sigma)} = e^{\tau\sigma} \quad (\text{Gallavotti–Cohen, large-deviation form)},$$
where $\sigma = \Sigma/\tau$ is the entropy production rate. Level A for systems satisfying the chaos hypothesis (Gallavotti–Cohen 1995 [D07-B31]); Level B for general nonequilibrium systems.

**Worked example — Crooks theorem and the second law.** Consider a colloidal particle dragged through water at constant velocity $v$ for time $\tau$. The work done by the trap is $W = \gamma v^2 \tau$ (Stokes drag). For $\gamma = 8.39\times10^{-9}$ kg/s (from §5.1), $v = 10$ µm/s, $\tau = 1$ s: $W = 8.39\times10^{-9}(10^{-5})^2(1) = 8.39\times10^{-19}$ J. $\beta W = W/(k_BT) = 8.39\times10^{-19}/(4.14\times10^{-21}) = 202.6$. The Crooks ratio at $W = \langle W\rangle$: $P_F(W)/P_R(-W) = e^{202.6 - \beta\Delta F}$. If $\Delta F = 0$ (cyclic protocol), the ratio is $e^{202.6} \approx 10^{88}$ — the reverse process is suppressed by 88 orders of magnitude. This is why the second law appears absolute in macroscopic systems: the probability of entropy-decreasing fluctuations is $e^{-\Sigma}$, which for $\Sigma \sim 10^{23}$ is astronomically small (Level A; the fluctuation theorems make this *quantitative*, not just qualitative).

**Figure description.** *Figure 5.6 (Crooks theorem)*: a plot of $\ln[P_F(W)/P_R(-W)]$ vs $W$, showing a straight line of slope $\beta$ and intercept $-\beta\Delta F$. The crossing point at $W = \Delta F$ is marked: for $W < \Delta F$, the reverse process is more likely than the forward (apparent second-law violation); for $W > \Delta F$, the forward dominates. The width of the distributions is $\sim\sqrt{2\beta\langle W\rangle}$ (Gaussian approximation); the crossing is a theorem, not an approximation.

**Misconception.** *Fluctuation theorems violate the second law.* They *quantify* the probability of second-law-violating fluctuations: $P(-\Sigma) \sim e^{-\Sigma}$ for large $\Sigma$ (Level A). For macroscopic systems $\Sigma \sim N \sim 10^{23}$, this probability is zero for all practical purposes; for nanoscale systems ($N \sim 10^2$–$10^4$), violations are measurable and have been observed in optical-tweezer experiments (§8.6).

## 5.7 Critical phenomena: scaling relations

Near a critical point, thermodynamic quantities diverge as power laws governed by universal exponents. The scaling relations are Level A (exact thermodynamic identities); the *values* of the exponents are Level A (exact solutions, experiments) or Level B (approximate theories).

**Order parameter and critical exponents.** Near $T_c$, the order parameter $m$ (e.g., magnetization, density difference) vanishes as:
$$m \sim |t|^\beta, \quad t = (T - T_c)/T_c, \quad \beta > 0.$$
Other exponents: specific heat $C \sim |t|^{-\alpha}$; susceptibility $\chi \sim |t|^{-\gamma}$; correlation length $\xi \sim |t|^{-\nu}$; equation of state $H \sim m^\delta$ at $t = 0$; correlation function $G(r) \sim r^{-(d-2+\eta)}$ at $T_c$. Level A definitions; values are universal (Level A).

**Rushbrooke scaling relation.** $\alpha + 2\beta + \gamma = 2$. Level A (thermodynamic identity, follows from the scaling hypothesis).

**Griffiths scaling relation.** $\beta(\delta - 1) = \gamma$. Level A.

**Fisher scaling relation.** $\gamma = \nu(2 - \eta)$. Level A.

**Hyperscaling relation.** $d\nu = 2 - \alpha$. Level A *below the upper critical dimension* $d_c$; fails for $d > d_c$ where mean-field exponents apply (Level B; the hyperscaling relation is a consequence of the singular part of the free energy scaling as $\xi^{-d}$).

**Widom scaling equation of state.** The singular part of the free energy is a generalized homogeneous function:
$$f_s(t, h) = |t|^{2-\alpha}\,g\left(\frac{h}{|t|^{\Delta}}\right), \quad \Delta = \beta + \gamma = \beta\delta,$$
where $h$ is the ordering field (e.g., magnetic field). Level A (scaling hypothesis); the function $g$ is universal up to metric factors (Level A).

**Worked example — Rushbrooke relation for 3D Ising.** The best estimates for the 3D Ising model are $\alpha \approx 0.110$, $\beta \approx 0.326$, $\gamma \approx 1.237$, $\nu \approx 0.630$, $\eta \approx 0.0364$ (Level B; conformal bootstrap and high-temperature series). Check Rushbrooke: $\alpha + 2\beta + \gamma = 0.110 + 2(0.326) + 1.237 = 0.110 + 0.652 + 1.237 = 1.999 \approx 2$. ✓ (within 0.1%, consistent with Level-B precision of the exponents). Check Griffiths: $\beta(\delta - 1) = \gamma$ requires $\delta = 1 + \gamma/\beta = 1 + 1.237/0.326 = 4.79$. The accepted value is $\delta \approx 4.789$. ✓. Check Fisher: $\nu(2-\eta) = 0.630(2 - 0.0364) = 0.630 \times 1.9636 = 1.237 = \gamma$. ✓. Check hyperscaling: $d\nu = 3(0.630) = 1.890$ vs $2 - \alpha = 1.890$. ✓. All four relations hold to the precision of the exponent estimates — a powerful consistency check on the scaling theory.

**Figure description.** *Figure 5.7 (critical exponents and scaling)*: log-log plots of (a) order parameter $m$ vs reduced temperature $t$ with slope $\beta$; (b) specific heat $C$ vs $t$ with slope $-\alpha$ (for $\alpha > 0$) or a logarithmic divergence (for $\alpha = 0$, as in 2D Ising); (c) susceptibility $\chi$ vs $t$ with slope $-\gamma$; (d) correlation length $\xi$ vs $t$ with slope $-\nu$. A fifth panel shows the scaling collapse: $m/|t|^\beta$ vs $h/|t|^\Delta$ for different $t$, demonstrating data collapse onto a single curve — the experimental signature of universality.

**Misconception.** *Critical exponents are material-specific.* They are universal — determined by symmetry and dimensionality alone (Level A; RG, Part 6.7). Liquid–vapor, uniaxial ferromagnet, and binary mixture share the Ising exponents. Material-specific quantities (critical temperature, amplitudes, metric factors) are non-universal; conflating the two is the most common error in critical-phenomena reporting.

## 5.8 Master equation, detailed balance, and Schnakenberg theory

The master equation (§5.1) governs discrete-state Markov processes. Its equilibrium condition is *detailed balance*; its nonequilibrium steady states are characterized by *probability currents* and *entropy production*.

**Detailed balance.** A Markov chain with transition rates $W_{i\to j}$ satisfies detailed balance if there exists a stationary distribution $p_i^{\rm eq}$ such that:
$$p_i^{\rm eq}W_{i\to j} = p_j^{\rm eq}W_{j\to i} \quad \forall\, i,j.$$
This is the *local* version of the second law: every elementary transition is balanced by its reverse, so there are no net probability currents. Level A as a definition; satisfied by equilibrium systems with time-reversal symmetry.

**Stationary distribution and the H-theorem for Markov chains.** The master equation $\dot p_i = \sum_j (W_{ji}p_j - W_{ij}p_i)$ has a stationary solution $p_i^{\rm st}$ satisfying $\sum_j W_{ji}p_j^{\rm st} = p_i^{\rm st}\sum_j W_{ij}$ (global balance). If detailed balance holds, $p_i^{\rm st} = p_i^{\rm eq} \propto e^{-\beta E_i}$ for a system with energies $E_i$ (Level A; the master equation with detailed balance *generates* the Boltzmann distribution).

**Schnakenberg network theory** (Schnakenberg 1976 [D07-B84]). For a Markov chain, the steady-state entropy production is:
$$\dot S_i = \frac{k_B}{2}\sum_{i,j} J_{ij}\ln\frac{J_{ij}}{J_{ji}}, \quad J_{ij} = p_i^{\rm st}W_{ij} - p_j^{\rm st}W_{ji},$$
where $J_{ij}$ is the probability current from $i$ to $j$. Detailed balance holds iff all $J_{ij} = 0$. For systems with cycles (e.g., biochemical reaction networks, molecular motors), the currents are nonzero and $\dot S_i > 0$ — a quantitative measure of nonequilibrium driving. Level A as a mathematical framework; Level B for specific physical applications.

**Worked example — two-state system with detailed balance.** Consider a two-state system with energies $E_1 = 0$, $E_2 = \Delta$, and transition rates satisfying detailed balance: $W_{12}/W_{21} = e^{-\beta\Delta}$. The stationary probabilities are $p_1^{\rm eq} = 1/(1 + e^{-\beta\Delta})$, $p_2^{\rm eq} = e^{-\beta\Delta}/(1 + e^{-\beta\Delta})$ — the Boltzmann distribution. Check: $p_1 W_{12} = p_2 W_{21}$ → $(1/(1+e^{-\beta\Delta}))W_{12} = (e^{-\beta\Delta}/(1+e^{-\beta\Delta}))W_{21}$ → $W_{12} = e^{-\beta\Delta}W_{21}$ → $W_{12}/W_{21} = e^{-\beta\Delta}$. ✓. Units: $W$ in s⁻¹, $\beta\Delta$ dimensionless. Level A.

**Figure description.** *Figure 5.8 (Markov chain networks)*: two panels. Left: a two-state system with bidirectional arrows of equal weight (detailed balance, no net current). Right: a three-state cycle with unidirectional arrows (broken detailed balance, nonzero current $J$ circulating clockwise). The entropy production $\dot S_i$ is zero for the left and positive for the right, proportional to the cycle affinity $\mathcal{A} = \ln(W_{12}W_{23}W_{31}/W_{13}W_{32}W_{21})$.

**Misconception.** *Detailed balance holds for all steady states.* It holds only for *equilibrium* steady states. Nonequilibrium steady states generically violate detailed balance, carrying persistent currents (Level A; Schnakenberg [D07-B84]). Driven systems — sheared fluids, active matter, chemical networks — live in this regime.

## 5.9 Stochastic equations: Langevin, Fokker–Planck, and the OU process

The stochastic equations of §5.1 are stated here with their conventions and domains of validity.

**Langevin equation** (repeated from §5.1 for completeness). For a particle of mass $m$:
$$m\ddot{x} = -\gamma\dot{x} - U'(x) + \xi(t), \qquad \langle\xi(t)\xi(t')\rangle = 2\gamma k_BT\delta(t-t').$$
The noise is *white* (delta-correlated), *Gaussian*, and *additive* (independent of $x$). Validity: Markovian bath, thermal equilibrium, $\gamma$ constant. Level A as a model; Level C as a derivation from first principles for specific systems.

**Itô vs Stratonovich conventions.** The Langevin equation $\dot x = a(x) + b(x)\xi(t)$ is ambiguous because $\xi$ is distribution-valued. Two conventions resolve it:
- **Itô**: $\int a(x)dt + \int b(x)dW_t$ where $dW_t$ is the Wiener increment; the integrand $b(x)$ is evaluated at the *beginning* of the interval.
- **Stratonovich**: the integrand is evaluated at the *midpoint*, preserving the ordinary chain rule.

The two give different results for multiplicative noise ($b(x)$ depending on $x$); they are related by a drift correction. For *additive* noise ($b$ constant, as in standard Langevin), they coincide. Level A as a mathematical distinction; Level B as a physical interpretation (Stratonovich preserves time-reversal symmetry for equilibrium systems; Itô is more natural for non-equilibrium and numerical integration).

**Fokker–Planck equation.** The PDE for the probability density $P(x,t)$ corresponding to the Langevin equation:
$$\frac{\partial P}{\partial t} = -\frac{\partial}{\partial x}\left[a(x)P\right] + \frac{1}{2}\frac{\partial^2}{\partial x^2}\left[b^2(x)P\right],$$
with $a(x)$ the drift and $b^2(x)$ the diffusion coefficient (units: $x^2$/time). For the standard Langevin equation with $U(x) = \tfrac{1}{2}kx^2$ (harmonic oscillator), $a(x) = -\gamma x/m$ (overdamped) or $-U'(x)/m$ (under damped), and $b^2 = 2\gamma k_BT/m^2$ (underdamped) or $2D$ (overdamped). Level A.

**Ornstein–Uhlenbeck (OU) process.** The exactly solvable case of a particle in a harmonic potential with linear friction:
$$\dot x = -\theta x + \xi(t), \qquad \theta = \gamma/m, \qquad \langle\xi(t)\xi(t')\rangle = 2D\delta(t-t'),$$
with stationary distribution $P_{\rm eq}(x) \propto e^{-\theta x^2/(2D)}$ — a Gaussian with variance $\langle x^2\rangle = D/\theta = k_BT/k$ (equipartition). The correlation function decays exponentially: $\langle x(0)x(t)\rangle = (D/\theta)e^{-\theta|t|}$ — the simplest model of a relaxation process. Level A (Uhlenbeck–Ornstein 1930 [D07-B21]).

**Worked example — OU process for a trapped bead.** For a bead in an optical trap with stiffness $k = 10^{-6}$ N/m (typical optical tweezers), $\gamma = 8.39\times10^{-9}$ kg/s, $m = 5.5\times10^{-16}$ kg: $\theta = \gamma/m = 1.53\times10^7$ s⁻¹. The relaxation time $\tau = 1/\theta = 6.5\times10^{-8}$ s — the bead equilibrates essentially instantaneously on experimental timescales. The position variance: $\langle x^2\rangle = k_BT/k = (4.14\times10^{-21})/(10^{-6}) = 4.14\times10^{-15}$ m² → $\sqrt{\langle x^2\rangle} = 6.4\times10^{-8}$ m = 64 nm — the thermal fluctuation of the bead in the trap. Level A; this is the calibration standard for optical tweezers.

**Figure description.** *Figure 5.9 (OU process)*: a plot of $x(t)$ for an OU process with $\theta = 1$, $D = 1$, showing (a) the trajectory with mean-reverting fluctuations; (b) the stationary Gaussian distribution $P_{\rm eq}(x)$; (c) the exponential correlation function $C(t) = \langle x(0)x(t)\rangle = e^{-|t|}$. The three panels illustrate that the OU process is the simplest model combining drift (mean reversion), diffusion (noise), and a known stationary state.

**Misconception.** *The Itô–Stratonovich ambiguity is an approximation issue.* It is a *convention* issue: both give identical physical predictions when applied consistently, and for additive noise they coincide exactly (Level A). The choice matters only for multiplicative noise, where the drift correction must be tracked.

## 5.10 Information equations: Shannon entropy, MaxEnt, relative entropy, Landauer

The information-theoretic formulation of statistical mechanics (Jaynes 1957 [D07-B33], [D07-B34]) treats the ensemble as an inference problem: maximize entropy subject to constraints.

**Shannon entropy.** For a probability distribution $p_i$ over microstates:
$$S_{\rm Sh} = -k_B\sum_i p_i\ln p_i \quad \text{(or } -\sum_i p_i\log_2 p_i \text{ in bits)}.$$
Units: J/K if $k_B$ included; dimensionless if not. This is *identical* to the Boltzmann entropy $S = k_B\ln\Omega$ for the microcanonical ensemble (all $p_i$ equal) and generalizes it to arbitrary ensembles (Level A).

**Maximum entropy (MaxEnt) principle.** Given constraints $\langle A_j\rangle = a_j$ (e.g., $\langle E\rangle = U$, $\langle N\rangle = N$), the distribution maximizing $S_{\rm Sh}$ is:
$$p_i = \frac{1}{Z}\exp\left(-\sum_j\lambda_j A_j(i)\right),$$
where $\lambda_j$ are Lagrange multipliers identified with thermodynamic variables ($\lambda_E = \beta$, $\lambda_N = -\beta\mu$). This *derives* the canonical and grand canonical distributions from the MaxEnt principle alone — no mechanics required. Level A as a mathematical theorem; Level B as a physical interpretation (Jaynes's "inference" view vs ensemble realism).

**Relative entropy (Kullback–Leibler divergence).** For two distributions $p$ and $q$:
$$D_{\rm KL}(p\|q) = \sum_i p_i\ln\frac{p_i}{q_i} \ge 0,$$
with equality iff $p = q$. Units: dimensionless (nats if $\ln$, bits if $\log_2$). This measures the "distance" between distributions (not a true metric — asymmetric). In statistical mechanics, $D_{\rm KL}(p_{\rm noneq}\|p_{\rm eq})$ quantifies the entropy production of a nonequilibrium distribution (Level A; used in stochastic thermodynamics, §10.5).

**Landauer bound.** The minimum energy required to erase one bit of information at temperature $T$ is:
$$E_{\rm min} = k_BT\ln 2 \approx 2.87\times10^{-21}\text{ J at } T = 298\text{ K}.$$
Derivation: erasing a bit reduces the number of accessible states by a factor of 2, so $\Delta S = k_B\ln 2$; by the second law, $\Delta E = T\Delta S = k_BT\ln 2$. Level A as a thermodynamic bound (Landauer 1961); experimentally verified to within a few percent in single-electron and optical-tweezer experiments (§9.6, §8.6).

**Worked example — Landauer bound for a 1 TB memory.** Erasing 1 terabyte = $8\times10^{12}$ bits. Minimum energy: $E = 8\times10^{12} \times k_BT\ln 2 = 8\times10^{12} \times 1.380649\times10^{-23} \times 298 \times 0.693 = 8\times10^{12} \times 2.853\times10^{-21} = 2.28\times10^{-8}$ J = 22.8 nJ. Unit check: bits × J/bit = J. ✓. This is the theoretical minimum; real erasure is orders of magnitude less efficient (Level B; current technology operates at $\sim10^3$–$10^6$ times the Landauer limit).

**Figure description.** *Figure 5.10 (MaxEnt and Landauer)*: two panels. Left: a schematic of the MaxEnt principle — a probability distribution $p_i$ over microstates, constraints $\langle E\rangle = U$, $\langle N\rangle = N$ (represented as "budget" constraints), and the resulting exponential family $p_i \propto e^{-\beta E_i - \alpha N_i}$. Right: the Landauer bound — a bit (two states) being reset to a standard state, with the energy cost $k_BT\ln 2$ shown as heat dumped into a bath at temperature $T$.

**Misconception.** *MaxEnt is just a mathematical trick.* It is the *unique* prescription for assigning probabilities given constraints and nothing else (Level A as a theorem of information theory). Whether it is "just inference" or "physical" is interpretational (Level B); its *predictions* are identical to those of the ensemble method.

## 5.11 Equation-index table and classification

The following table classifies every major equation of statistical mechanics by its status. This is the practical reference for applied work.

| Equation | Level | Domain | Key assumption |
|----------|-------|--------|----------------|
| Liouville equation | A | Classical Hamiltonian | Reversible, no dissipation |
| Boltzmann equation | C | Dilute gases | Molecular chaos, binary collisions |
| H-theorem | B | Dilute gases | Stosszahlansatz (time-asymmetric) |
| Master equation | A (def) / C (model) | Discrete states | Markov property |
| Fokker–Planck equation | A | Diffusive processes | Small jumps, Markovian |
| Langevin equation | A (model) / C (derivation) | Brownian motion | Gaussian white noise, Markovian bath |
| Partition functions $Z$, $\Xi$, $\Omega$ | A | All equilibrium | Ensemble postulate |
| Sackur–Tetrode | A | Classical ideal gas | Indistinguishability, Stirling limit |
| $1/T = \partial S/\partial E$ | A | All equilibrium | Thermodynamic definition |
| Kubo formula | A | Linear response | Weak perturbation, equilibrium |
| Onsager relations | A | Linear irreversible thermodynamics | Time-reversal symmetry |
| Green–Kubo relations | A | Transport coefficients | Linear response, equilibrium correlations |
| Einstein relation $D = \mu k_BT$ | A | Brownian motion | Thermal equilibrium |
| Johnson–Nyquist noise | A | Electrical circuits | Thermal equilibrium, classical limit |
| FDT (Callen–Welton) | A | Equilibrium systems | Fluctuation–dissipation balance |
| Jarzynski equality | A | Nonequilibrium work | Initial equilibrium, Hamiltonian dynamics |
| Crooks theorem | A | Nonequilibrium work | Time-reversal symmetry |
| Gallavotti–Cohen FT | A/B | Nonequilibrium steady states | Chaos hypothesis |
| Landau free energy | C | Phase transitions | Mean-field, small order parameter |
| Scaling relations (Rushbrooke etc.) | A | Critical phenomena | Scaling hypothesis |
| Critical exponents | A (values) | Universal | Symmetry + dimensionality |
| Detailed balance | A | Equilibrium Markov chains | Time-reversal symmetry |
| Schnakenberg entropy production | A | Nonequilibrium Markov chains | Steady state |
| Itô/Stratonovich | A (math) / B (physics) | Stochastic calculus | Convention choice |
| OU process | A | Harmonic + linear friction | Exactly solvable |
| Shannon entropy | A | Information theory | Probability distribution |
| MaxEnt principle | A (math) / B (interpretation) | Inference | Constraints only |
| Relative entropy $D_{\rm KL}$ | A | Information theory | Probability distributions |
| Landauer bound | A | Information thermodynamics | Second law |

**Classification summary.** Level A equations are *exact* within their stated domain; Level B are *strongly supported* but with interpretational or assumption caveats; Level C are *models* with known limitations (molecular chaos, mean-field, Markovian approximation); Level D are *active research* (rigorous derivations, ETH, glass transition); Level E are *speculative* (none in this part). The single most important practical rule: **never apply a Level-C equation outside its stated domain without checking the assumptions.**

**Figure description.** *Figure 5.11 (classification pyramid)*: a pyramid with Level A at the base (widest, most equations), Level B above, Level C near the top, and Level D/E at the apex. Each level is labeled with its epistemic status: "exact within domain," "strongly supported," "model with limitations," "active research," "speculative." The pyramid visually conveys that most of statistical mechanics rests on a small set of Level-A foundations, with Level-C models providing the working approximations for realistic systems.

**Misconception.** *All equations in this table are equally fundamental.* They are not. The partition functions and thermodynamic definitions are Level-A *definitions*; the Boltzmann equation and Landau theory are Level-C *models*; the fluctuation theorems are Level-A *theorems* but with Level-B regimes of applicability. Confusing these levels is the source of most quantitative errors in applied statistical mechanics.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        07 — Statistical Mechanics
CURRENT DOCUMENT ID:   PHYS-D07
CURRENT PART:          5 complete; Parts 1–5 done
CURRENT CHAPTER:       Part 5 Fundamental Laws, Principles & Equations (complete)
COMPLETED SECTIONS:    Part 5 §§5.1–5.11 (kinetic equation catalog; partition
                       functions & Sackur–Tetrode worked example; statistical
                       T/P/β definitions; quantum statistics & Planck spectrum;
                       Kubo/Onsager/Green–Kubo/FDT; Jarzynski/Crooks/Gallavotti–
                       Cohen; critical scaling relations; master equation &
                       detailed balance & Schnakenberg; Langevin/Fokker–Planck/
                       OU conventions; Shannon/MaxEnt/relative entropy/Landauer;
                       equation-index classification table)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see TOC_AND_ALLOCATION.md):
                       Part 6 Theoretical Frameworks (§§6.1–6.10);
                       Part 7 Phenomena (2 installments: 7a §7.1–7.5, 7b §7.6–7.10);
                       Part 8 Experiments (§§8.1–8.7); Part 9 Applications;
                       Part 10 Advanced Topics; Parts 11–15
APPROXIMATE WORD COUNT: ~8,100 this installment; cumulative ~26,844 of 75,000
                       (~36%) — verified with wc -w
SOURCES CONSULTED:     Tier-1: [D07-B05]–[D07-B06], [D07-B08]–[D07-B11],
                       [D07-B15]–[D07-B16], [D07-B19]–[D07-B31],
                       [D07-B33]–[D07-B34], [D07-B36]–[D07-B42],
                       [D07-B44]–[D07-B49], [D07-B57], [D07-B58]–[D07-B60],
                       [D07-B84], [D07-B85]–[D07-B87]; textbooks [D07-B52]–
                       [D07-B56], [D07-B60]–[D07-B71], [D07-B73]–[D07-B90];
                       constants [D07-B91]
EQUATIONS DOCUMENTED:  Liouville equation & Poisson bracket; Boltzmann collision
                       integral; H-functional; master equation; Fokker–Planck;
                       Langevin with noise correlator; Z = Tr e^{−βH}; Ξ grand
                       canonical; Sackur–Tetrode (worked example: Ar at 298 K,
                       1 atm, S_m ≈ 154.7 J/mol·K); μ_ideal gas (≈ −40 kJ/mol);
                       Planck spectrum u(ν,T) (worked example: T = 300 K,
                       ν_max ≈ 17.6 THz, u ≈ 6.13×10⁻⁶ J/m³); Kubo response
                       function; Onsager L_ij = L_ji; Green–Kubo D/σ/κ;
                       Einstein D = μk_BT; Johnson–Nyquist S_V = 4k_BTR
                       (worked example: 1 kΩ, 300 K, 4.07 nV/√Hz); FDT
                       χ″ = βωS/2; Jarzynski ⟨e^{−βW}⟩ = e^{−βΔF}; Crooks
                       P_F/P_R = e^{β(W−ΔF)} (worked example: γv²τ = 8.39×10⁻¹⁹ J,
                       βW ≈ 203); Gallavotti–Cohen P(+Σ)/P(−Σ) = e^Σ; Landau
                       exponents & Rushbrooke/Griffiths/Fisher/hyperscaling
                       (worked example: 3D Ising exponents verified to ~0.1%);
                       detailed balance p_iW_ij = p_jW_ji; Schnakenberg
                       entropy production; OU process (worked example: bead in
                       trap, τ ≈ 65 ns, σ_x ≈ 64 nm); Shannon entropy; MaxEnt
                       p_i ∝ e^{−Σλ_jA_j}; D_KL ≥ 0; Landauer E = k_BT ln 2
                       (worked example: 1 TB → 22.8 nJ)
IMPORTANT CONCEPTS ESTABLISHED: kinetic hierarchy Liouville→BBGKY→Boltzmann→
                       Fokker–Planck→master→Langevin; partition functions as
                       generating functions; statistical T/P/μ as entropy
                       derivatives; quantum statistics (MB/BE/FD) and Planck
                       spectrum; linear response & FDT; fluctuation theorems
                       as exact nonequilibrium identities; critical scaling
                       relations as thermodynamic identities; detailed balance
                       vs nonequilibrium steady states; Itô/Stratonovich
                       conventions; MaxEnt as inference; Landauer bound
CROSS-REFERENCES CREATED: D03 (proof-level math), D06 (thermodynamic laws),
                       D13/D27 (semiconductor/phonon applications), D20/D21
                       (quantum statistics, field theory), D26 (critical
                       phenomena materials), D32/D34 (degenerate matter),
                       D36 (plasma transport), D38 (single-molecule
                       thermodynamics), D39 (chemical equilibrium), D42
                       (simulation), D49 (chaos/ergodicity), D50 (active
                       matter, glassy effective temperatures)
UNRESOLVED RESEARCH QUESTIONS: rigorous derivation of Boltzmann equation from
                       Liouville (Hilbert's 6th problem); fluctuation theorems
                       beyond Markovian/Hamiltonian regimes; FDT violations in
                       active matter as a research frontier
KNOWN ERRORS REQUIRING REVIEW: Part 3 section numbering — content sections were
                       numbered §3.1–§3.13 in Installment 02 while TOC §3.11 is
                       the misconceptions catalog; this installment labels the
                       catalog "§3.11" per TOC, producing a duplicate section
                       number with Installment 02's §3.11 (correlation/response).
                       Renumbering deferred to Part 13 archive pass.
EXACT NEXT GENERATION TASK: Write PHYS-D07-Inst-05.md — Part 6 Theoretical
                       Frameworks & Models §§6.1–6.10 (classical ensembles &
                       ensemble realism; quantum statistical mechanics &
                       density matrix; kinetic frameworks incl. BGK/Grad/Mori–
                       Zwanzig; stochastic process theory; Landau–Ginzburg;
                       RG statistical version; information-theoretic framework;
                       model hierarchy; comparison table)
```
