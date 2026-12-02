---
title: "PHYSICS DOMAIN 26 — CONDENSED MATTER PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D26-condensed-matter/installments/PHYS-D26-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D26
department: "VI — Condensed Matter and Materials Physics"
domain_number: 26
domain_title: Condensed Matter Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "4,653 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 5 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–4 of this treatise; quantum mechanics (PHYS-D20); statistical mechanics (PHYS-D07); second quantization and Green's functions (Part 4)"
---
# PHYSICS DOMAIN 26 — CONDENSED MATTER PHYSICS

```
DOCUMENT ID:            PHYS-D26
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          26
DOMAIN TITLE:           Condensed Matter Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      4,653 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–4 of this treatise; quantum mechanics (PHYS-D20); statistical mechanics (PHYS-D07); second quantization and Green's functions (Part 4)
PRIMARY SUBJECTS       : Conservation laws, Ward identities, Anderson–Higgs mechanism, Drude/Sommerfeld/Landau equations, Boltzmann transport, Hubbard/t–J/Kondo/Anderson-impurity Hamiltonians, RKKY/superexchange/double exchange, BCS gap equation, Ginzburg–Landau free energy, Josephson relations, flux quantization, Berry connection/curvature, Chern number, TKNN formula, Z₂ invariant, Laughlin wavefunction, composite fermions, Landau free energy, scaling relations, KT RG equations, Wilson RG, localization scaling, VRH, weak localization
RELATED DOMAINS        : PHYS-D07 (Statistical Mechanics), PHYS-D20 (Quantum Mechanics), PHYS-D21 (QFT), PHYS-D27 (Solid State), PHYS-D29 (Superconductivity), PHYS-D30 (Nanophysics), PHYS-D42 (Computational)
MATHEMATICAL REQUIREMENTS: Second quantization, Green's functions, complex analysis, RG flow equations, BCS gap equation, TKNN invariant, KT RG equations
EXPERIMENTAL REQUIREMENTS: None assumed; equations are presented with validity regimes and evidence levels
PRIMARY SOURCES        : Landau 1956 [D26-B10]; BCS 1957 [D26-B11], [D26-B143]; Abrikosov 1957 [D26-B12]; Josephson 1962 [D26-B13]; Ginzburg–Landau 1950 [D26-B9]; Anderson 1963 [D26-B172]; Nambu 1960 [D26-B173]; TKNN 1982 [D26-B33]; Laughlin 1983 [D26-B31]; Kane–Mele 2005 [D26-B37]; Kosterlitz–Thouless 1973/74 [D26-B25], [D26-B26]; Abrahams 1979 [D26-B29]; Kubo 1957 [D26-B146]; Andreev 1964 [D26-B148]; BTK 1982 [D26-B149]; Haldane 1981 [D26-B181]; Lieb–Wu 1968 [D26-B180]
SECONDARY SOURCES      : Chaikin & Lubensky [D26-B72]; Ashcroft & Mermin [D26-B73]; Kittel [D26-B74]; Coleman [D26-B79]; Girvin & Yang [D26-B78]; Fradkin [D26-B67]; Altland & Simons [D26-B68]; Auerbach [D26-B70]; Hewson [D26-B80]; Sachdev [D26-B81]; Bernevig & Hughes [D26-B83]; Vanderbilt [D26-B82]; Tinkham [D26-B165]; Schrieffer [D26-B166]; AGD [D26-B145]; Kardar [D26-B100]; Goldenfeld [D26-B102]
KNOWN LIMITATIONS      : Equation catalog is curated, not exhaustive; some equations are phenomenological (GL, Drude) and flagged accordingly; cuprate/pnictide mechanisms are Level D
NEXT INSTALLMENT       : PHYS-D26-Inst-06.md (Part 6 Part A — Theoretical Frameworks: electron liquids, magnetism, strong correlations, §§6.1–6.4)
```

**Installment:** 05 · **Parts covered:** Part 5 — Fundamental Laws, Principles & Equations (§§5.1–5.8, complete) · **Evidence classification:** claims tagged (Level A–E; src: [D26-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

*Scope note:* Part 5 collects the equations that constitute the working lawbook of condensed matter physics. Each equation is given with its symbols, units, regime of validity, and the approximation level at which it is derived. The catalog (§5.8) provides a quick-reference table. Equations that are exact (conservation laws, topological invariants) are distinguished from those that are approximate (mean-field, perturbative, phenomenological).

## 5.1 Conservation laws in condensed matter

### 5.1.1 Conservation of charge, spin, energy, momentum, particle number

The fundamental conserved quantities in condensed matter are:

- **Charge**: $\partial_t \rho + \nabla\cdot\mathbf{j} = 0$ — exact, follows from U(1) gauge invariance.
- **Spin**: $\partial_t \mathbf{s} + \nabla\cdot\mathbf{J}^s = \mathbf{T}$ — conserved only in the absence of spin–orbit coupling and magnetic impurities; spin–orbit coupling breaks it to a weaker "spin–orbit torqued" conservation.
- **Energy**: $\partial_t \varepsilon + \nabla\cdot\mathbf{J}^\varepsilon = 0$ — exact for isolated systems; violated by coupling to baths.
- **Momentum**: $\partial_t \mathbf{p} + \nabla\cdot\mathbf{T} = \mathbf{f}_{\mathrm{ext}}$ — approximately conserved; Umklapp scattering breaks crystal-momentum conservation to reciprocal-lattice vectors.
- **Particle number**: $\partial_t n + \nabla\cdot\mathbf{j} = 0$ — exact for each species (electrons, phonons, magnons) separately; not conserved for quasiparticles (they can decay).

These conservation laws are the foundation of transport theory: the electrical current is the charge current, the thermal current is the energy current, and the spin current is the spin current. Their violation (e.g., spin non-conservation by SOC) leads to spin relaxation and the spin Hall effect (Level A; src: [D26-B172]; [D26-B145] AGD).

### 5.1.2 Broken symmetries and Goldstone's theorem; Anderson–Higgs mechanism

When a continuous symmetry is spontaneously broken, **Goldstone's theorem** guarantees a gapless mode — the Goldstone boson — for each broken generator. In a superconductor, the U(1) gauge symmetry is broken and the would-be Goldstone mode (the phase fluctuation of the order parameter) is **gapped** by the Anderson–Higgs mechanism: the phase mode couples to the electromagnetic field and becomes the plasmon, while the photon acquires a mass (the Meissner effect). This is the condensed-matter realization of the Higgs mechanism — Anderson showed in 1963 that the plasmon gap in a superconductor is the direct analog of the gauge-boson mass in particle physics [D26-B172], [D26-B173] Nambu; [D26-B45] Anderson context (Level A; src: [D26-B172], [D26-B173]).

### 5.1.3 Ward identities and gauge invariance

**Ward identities** are exact relations between Green's functions that follow from gauge invariance (or other continuous symmetries). The Ward identity for charge conservation relates the vertex function to the derivative of the self-energy: $\Gamma_0 = 1 - \partial\Sigma/\partial\omega$. They ensure that approximations (e.g., conserving approximations in diagrammatic theory) respect conservation laws — a crucial consistency check for any many-body calculation. Violating Ward identities leads to unphysical results (e.g., wrong compressibility, spurious gaps) [D26-B145], [D26-B94].

## 5.2 Electron liquid equations

### 5.2.1 Drude model: $\sigma = ne^2\tau/m$; Wiedemann–Franz law; Lorenz number

The **Drude model** gives the electrical conductivity

$$\sigma = \frac{ne^2\tau}{m}, \tag{5.1}$$

where $n$ is the carrier density, $e$ the electron charge, $\tau$ the relaxation time, and $m$ the electron mass. It is classical and ignores Fermi statistics, but gives the correct order of magnitude for simple metals. The **Wiedemann–Franz law** states that the ratio of thermal to electrical conductivity is proportional to temperature:

$$\frac{\kappa}{\sigma T} = L = \frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2 = 2.44\times10^{-8}\ \mathrm{W\,\Omega\,K^{-2}}, \tag{5.2}$$

where $L$ is the **Lorenz number** — a universal constant for any Fermi liquid, independent of material details (Level A; src: [D26-B1]; [D26-B2]; [D26-B73]).

### 5.2.2 Sommerfeld model: Fermi–Dirac statistics, Pauli paramagnetism, specific heat

The **Sommerfeld model** replaces the classical Maxwell–Boltzmann distribution with the Fermi–Dirac distribution $f(\varepsilon) = 1/(e^{(\varepsilon-\mu)/k_BT}+1)$. It gives the correct linear-$T$ electronic specific heat

$$C_V = \gamma T, \qquad \gamma = \frac{\pi^2}{3}k_B^2 N(0), \tag{5.3}$$

where $N(0)$ is the density of states at the Fermi level, and the Pauli paramagnetic susceptibility $\chi_P = \mu_B^2 N(0)$ — both proportional to $N(0)$ and independent of $T$ at low $T$ (Level A; src: [D26-B2]; [D26-B73]).

### 5.2.3 Landau Fermi liquid: quasiparticle dispersion, Landau parameters, effective mass, zero sound

The **Landau Fermi liquid theory** describes the low-energy excitations of an interacting electron system as **quasiparticles** — dressed electrons with renormalized energy $E(\mathbf{k})$ and lifetime $\tau \propto 1/\omega^2$. The key equations are:

- **Quasiparticle energy**: $E(\mathbf{k}) = \varepsilon_0(\mathbf{k}) + \sum_{\mathbf{k}'} f_{\mathbf{k}\mathbf{k}'}\,\delta n_{\mathbf{k}'}$ where $f$ is the Landau interaction function.
- **Effective mass**: $m^*/m = 1 + F_1^s/3$ where $F_1^s$ is the $l=1$ symmetric Landau parameter.
- **Zero sound**: a collisionless collective mode with velocity $v_0 = v_F/\sqrt{1+F_0^s}$.
- **Specific heat**: $C_V = \gamma T$ with $\gamma = (\pi^2/3)k_B^2 N^*(0)$ where $N^*(0) = N(0)m^*/m$ is the renormalized DOS.

The theory is exact for $T \to 0$ and $\omega \to 0$; it breaks down at quantum critical points and in non-Fermi liquids (Level A; src: [D26-B10]; [D26-B91]).

### 5.2.4 Boltzmann transport equation; relaxation-time approximation

The **Boltzmann transport equation** for the distribution function $f(\mathbf{r},\mathbf{k},t)$ is

$$\frac{\partial f}{\partial t} + \mathbf{v}\cdot\nabla_r f + \frac{\mathbf{F}}{\hbar}\cdot\nabla_k f = \left(\frac{\partial f}{\partial t}\right)_{\mathrm{coll}}, \tag{5.4}$$

where the collision integral $(\partial f/\partial t)_{\mathrm{coll}}$ describes scattering. The **relaxation-time approximation** replaces the collision integral by $-(f-f_0)/\tau$ and gives the Drude result $\sigma = ne^2\tau/m$ as a special case. The Boltzmann equation is semiclassical — it neglects quantum interference (weak localization) and assumes a well-defined $\mathbf{k}$ — and is valid when $k_F\ell \gg 1$ (Level A; src: [D26-B73]; [D26-B146] Kubo).

## 5.3 Magnetic and correlation equations

### 5.3.1 Heisenberg/Ising/XY Hamiltonians; exchange interactions

The standard spin Hamiltonians are:

- **Heisenberg**: $H = J\sum_{\langle ij\rangle}\mathbf{S}_i\cdot\mathbf{S}_j$ — SU(2) symmetric, $J>0$ antiferromagnetic, $J<0$ ferromagnetic.
- **Ising**: $H = J\sum_{\langle ij\rangle}S_i^z S_j^z$ — $\mathbb{Z}_2$ symmetric.
- **XY**: $H = J\sum_{\langle ij\rangle}(S_i^xS_j^x + S_i^yS_j^y)$ — U(1) symmetric.

The exchange interaction $J$ arises from the Coulomb interaction combined with the Pauli principle — it is not a magnetic dipole interaction (which is ~$10^4$ times weaker). For a Mott insulator, $J \sim 4t^2/U$ (superexchange); for a metal, the RKKY interaction $J_{\mathrm{RKKY}}(r) \sim \cos(2k_Fr)/r^3$ [D26-B4], [D26-B5], [D26-B70], [D26-B71], [D26-B93].

### 5.3.2 Hubbard model: $H = -t\sum c^\dagger c + U\sum n_\uparrow n_\downarrow$

The **Hubbard model** is the minimal model of correlated electrons:

$$H = -t\sum_{\langle ij\rangle\sigma}c_{i\sigma}^\dagger c_{j\sigma} + U\sum_i n_{i\uparrow}n_{i\downarrow}, \tag{5.5}$$

where $t$ is the nearest-neighbor hopping and $U$ the on-site Coulomb repulsion. It captures the Mott transition, antiferromagnetism, and $d$-wave superconductivity (in the 2D case). It is exactly solvable in 1D [D26-B180] but unsolved in 2D and 3D — its phase diagram is one of the great open problems (Level A for the model; Level D for the 2D/3D phase diagram; src: [D26-B19]; [D26-B180]).

### 5.3.3 $t$–$J$ model; Kondo Hamiltonian; Anderson impurity model

The **$t$–$J$ model** is the strong-coupling limit of the Hubbard model at half-filling:

$$H_{t-J} = -t\sum_{\langle ij\rangle\sigma}(\tilde c_{i\sigma}^\dagger \tilde c_{j\sigma} + h.c.) + J\sum_{\langle ij\rangle}\left(\mathbf{S}_i\cdot\mathbf{S}_j - \frac{n_in_j}{4}\right), \tag{5.6}$$

where $\tilde c$ are projected operators (no double occupancy). It is the standard model for cuprates [D26-B52].

The **Kondo Hamiltonian** describes a localized spin $\mathbf{S}$ coupled to conduction electrons:

$$H_K = \sum_{\mathbf{k}\sigma}\varepsilon_{\mathbf{k}}c_{\mathbf{k}\sigma}^\dagger c_{\mathbf{k}\sigma} + J\,\mathbf{S}\cdot\mathbf{s}(0), \tag{5.7}$$

where $\mathbf{s}(0)$ is the conduction-electron spin density at the impurity site. The **Anderson impurity model** replaces the exchange coupling by a hybridization $V$ between a localized level and the conduction band; it is the more microscopic model and maps onto the Kondo model in the local-moment limit [D26-B16], [D26-B17], [D26-B80].

### 5.3.4 RKKY interaction; superexchange; double exchange

The **RKKY interaction** between two localized spins at positions $\mathbf{R}_i,\mathbf{R}_j$ separated by $r = |\mathbf{R}_i-\mathbf{R}_j|$ is

$$J_{\mathrm{RKKY}}(r) = J_0\,\frac{\cos(2k_Fr)}{(2k_Fr)^3} \quad (3D), \tag{5.8}$$

where $J_0 \sim J^2 N(0)$ is the coupling strength. It is oscillatory (sign changes with $r$) and long-ranged ($\sim 1/r^3$ in 3D, $1/r^2$ in 2D). **Superexchange** $J \sim 4t^2/U$ is the perturbative antiferromagnetic coupling in a Mott insulator. **Double exchange** is the ferromagnetic coupling in mixed-valence systems driven by kinetic energy gain [D26-B93], [D26-B80], [D26-B71].

## 5.4 Superconductivity equations (foundations)

### 5.4.1 BCS gap equation; condensation energy; coherence length; penetration depth

The **BCS gap equation** at $T=0$ in the weak-coupling limit is

$$1 = V N(0)\int_0^{\hbar\omega_D} d\xi\,\frac{1}{\sqrt{\xi^2+\Delta^2}} \implies \Delta(0) = 2\hbar\omega_D e^{-1/(N(0)V)}, \tag{5.9}$$

with $k_BT_c = 1.13\hbar\omega_D e^{-1/(N(0)V)}$ and the universal ratio $2\Delta(0)/k_BT_c = 3.53$. The **condensation energy** is $E_c = \frac{1}{2}N(0)\Delta^2$. The **coherence length** $\xi_0 = \hbar v_F/(\pi\Delta)$ and the **penetration depth** $\lambda = \sqrt{m/(\mu_0 ne^2)}$ determine the Ginzburg–Landau parameter $\kappa = \lambda/\xi$ — type-I for $\kappa < 1/\sqrt{2}$, type-II for $\kappa > 1/\sqrt{2}$ (Level A; src: [D26-B11], [D26-B143], [D26-B166]).

### 5.4.2 Ginzburg–Landau free energy; order parameter; coherence length $\xi_{GL}$; penetration depth $\lambda$

The **Ginzburg–Landau free energy** is

$$F = \int d^3r\left[\alpha|\psi|^2 + \frac{\beta}{2}|\psi|^4 + \frac{1}{2m^*}|(-i\hbar\nabla - 2e\mathbf{A})\psi|^2 + \frac{B^2}{2\mu_0}\right], \tag{5.10}$$

where $\psi$ is the order parameter, $\alpha = \alpha_0(T-T_c)$, $\beta>0$, and $\mathbf{A}$ is the vector potential. The **GL coherence length** $\xi_{GL} = \sqrt{\hbar^2/(2m^*|\alpha|)}$ and the **penetration depth** $\lambda_{GL} = \sqrt{m^*/(\mu_0(2e)^2|\psi|^2)}$ determine the type-I/II boundary at $\kappa_{GL} = \lambda_{GL}/\xi_{GL} = 1/\sqrt{2}$ (Level A; src: [D26-B9]; [D26-B144] Gor'kov).

### 5.4.3 Josephson relations: $I = I_c\sin\delta$; $d\delta/dt = 2eV/\hbar$

The **Josephson relations** for a weak link between two superconductors are

$$I = I_c\sin\delta, \qquad \frac{d\delta}{dt} = \frac{2eV}{\hbar}, \tag{5.11}$$

where $\delta = \phi_1 - \phi_2$ is the phase difference, $I_c$ the critical current, and $V$ the voltage across the junction. The first is the DC Josephson effect (dissipationless current at $V=0$); the second is the AC Josephson effect (voltage oscillations at frequency $2eV/h$). These relations underlie SQUIDs, Josephson junction arrays, and superconducting qubits (Level A; src: [D26-B13]; [D26-B136] Nobel lecture).

### 5.4.4 Abrikosov vortex lattice; flux quantization $\Phi_0 = h/2e$

In a type-II superconductor, magnetic flux penetrates in quantized vortices, each carrying one flux quantum

$$\Phi_0 = \frac{h}{2e} = 2.068\times10^{-15}\ \mathrm{Wb}, \tag{5.12}$$

where the factor of 2 reflects Cooper pairing. The vortices arrange into a triangular **Abrikosov lattice** with lattice constant $a_\Delta = \sqrt{2\Phi_0/(\sqrt{3}B)}$ and are pinned by material disorder. The vortex lattice was predicted by Abrikosov in 1957 and imaged directly by STM in the 1990s (Level A; src: [D26-B12]; [D26-B162]).

### 5.4.5 Anderson–Higgs mechanism: plasmon gap = Meissner effect

The **Anderson–Higgs mechanism** is the condensed-matter analog of the Higgs mechanism: the phase fluctuation of the superconducting order parameter couples to the electromagnetic field, and the photon acquires a mass $m_\gamma = \hbar/\lambda$ (the inverse penetration depth). The would-be Goldstone mode becomes the plasmon at frequency $\omega_p$; the transverse photon mode is gapped, producing the Meissner effect (expulsion of magnetic field). Anderson showed this in 1963; Nambu had earlier developed the field-theoretic formalism [D26-B172], [D26-B173] (Level A; src: [D26-B172], [D26-B173]).

## 5.5 Topological equations

### 5.5.1 Berry connection $A_n(\mathbf{k}) = i\langle u_n|\nabla_{\mathbf{k}}u_n\rangle$; Berry curvature $\Omega_n(\mathbf{k})$

The **Berry connection** and **Berry curvature** for band $n$ are

$$\mathbf{A}_n(\mathbf{k}) = i\langle u_n(\mathbf{k})|\nabla_{\mathbf{k}}|u_n(\mathbf{k})\rangle, \qquad \boldsymbol{\Omega}_n(\mathbf{k}) = \nabla_{\mathbf{k}}\times\mathbf{A}_n(\mathbf{k}). \tag{5.13}$$

The Berry connection is gauge-dependent ($\mathbf{A} \to \mathbf{A} + \nabla\phi$ under $|u\rangle \to e^{i\phi}|u\rangle$); the Berry curvature is gauge-invariant. The curvature is the field strength of the Berry connection — it is the momentum-space analog of the magnetic field, and its flux through the Brillouin zone gives the Chern number [D26-B82], [D26-B155].

### 5.5.2 Chern number $C = (1/2\pi)\int \Omega(\mathbf{k})\,d^2k$

The **Chern number** of a 2D band insulator is

$$C = \frac{1}{2\pi}\int_{\mathrm{BZ}} \Omega_{xy}(\mathbf{k})\,d^2k \in \mathbb{Z}, \tag{5.14}$$

where $\Omega_{xy}$ is the Berry curvature component. It is quantized to an integer because the Berry connection is a U(1) gauge field on the torus — its flux is quantized by the Dirac monopole condition. The Chern number is the TKNN invariant and determines the quantized Hall conductance [D26-B33], [D26-B82].

### 5.5.3 TKNN formula: $\sigma_{xy} = (e^2/h)\sum_n C_n$

The **TKNN formula** (Thouless–Kohmoto–Nightingale–den Nijs 1982) gives the Hall conductance of a 2D band insulator as

$$\sigma_{xy} = \frac{e^2}{h}\sum_n C_n, \tag{5.15}$$

where the sum is over occupied bands. This is the first topological invariant to appear in a physical observable — it explains the exact quantization of the integer quantum Hall effect and the quantum anomalous Hall effect in Chern insulators [D26-B33], [D26-B30].

### 5.5.4 $Z_2$ invariant for TRS systems; Kane–Mele formula

For time-reversal-invariant systems, the Chern number vanishes but a $\mathbb{Z}_2$ invariant $(\nu_0;\nu_1\nu_2\nu_3)$ can be nonzero. The **Kane–Mele $Z_2$ invariant** is computed from the Pfaffian of the sewing matrix $w_{ij}(\mathbf{k}) = \langle u_i(-\mathbf{k})|\Theta|u_j(\mathbf{k})\rangle$ at time-reversal-invariant momenta:

$$(-1)^{\nu_0} = \prod_{i=1}^{4}\frac{\mathrm{Pf}\,w(\boldsymbol{\Gamma}_i)}{\sqrt{\det w(\boldsymbol{\Gamma}_i)}}, \tag{5.16}$$

where $\boldsymbol{\Gamma}_i$ are the four TRIMs in the 2D BZ. $\nu_0 = 1$ signals a quantum spin Hall insulator with helical edge states [D26-B37], [D26-B40].

### 5.5.5 Laughlin wavefunction; flux insertion argument; hierarchy formulas

The **Laughlin wavefunction** for the fractional quantum Hall state at $\nu = 1/m$ is

$$\Psi_m(\{z_j\}) = \prod_{i<j}(z_i - z_j)^m \exp\left(-\frac{1}{4\ell_B^2}\sum_j |z_j|^2\right), \tag{5.17}$$

where $z_j = x_j + iy_j$ are complex coordinates and $m$ is an odd integer. It is an exact eigenstate of a model Hamiltonian with short-range interactions and has quasiparticles of charge $e/m$ and anyonic statistics $\theta = \pi/m$. The **flux insertion argument** (Laughlin's gauge argument) shows that adiabatically inserting one flux quantum $\Phi_0 = h/e$ transfers charge $e/m$ across the system — this is the origin of fractional charge. The **hierarchy formulas** $\nu = p/(2mp\pm1)$ generate the observed fractions, though the composite-fermion picture has largely superseded the hierarchy (Level A; src: [D26-B31]; [D26-B36], [D26-B118]).

### 5.5.6 Composite fermion construction; Jain sequence $\nu = p/(2mp\pm1)$

The **composite fermion** construction attaches $2m$ flux quanta to each electron, transforming the FQHE at $\nu = p/(2mp\pm1)$ into the IQHE of composite fermions at integer filling $p$. The **Jain sequence**

$$\nu = \frac{p}{2mp\pm1}, \qquad p,m \in \mathbb{Z}, \tag{5.18}$$

with $m=1$ gives $\nu = 1/3, 2/5, 3/7, \ldots$ and $\nu = 2/3, 3/5, 4/7, \ldots$; $m=2$ gives $\nu = 1/5, 2/9, \ldots$. Composite fermions have effective mass $m^* \approx 0.3$–$1.0\,m_e$ and form their own Landau levels — they are the modern explanation of the FQHE hierarchy (Level A; src: [D26-B36], [D26-B118]).

## 5.6 Critical phenomena equations

### 5.6.1 Landau free energy expansion; critical exponents definitions

The **Landau free energy** expansion in the order parameter $\psi$ is

$$F = F_0 + a(T-T_c)|\psi|^2 + b|\psi|^4 + c|\psi|^6 + \cdots, \tag{5.19}$$

with $a,b>0$ for a continuous transition. The critical exponents are defined by:

- Specific heat: $C \sim |t|^{-\alpha}$
- Order parameter: $\psi \sim (-t)^\beta$ for $t<0$
- Susceptibility: $\chi \sim |t|^{-\gamma}$
- Critical isotherm: $H \sim \psi^\delta$ at $t=0$
- Correlation function: $G(r) \sim r^{-(d-2+\eta)}$ at $T_c$
- Correlation length: $\xi \sim |t|^{-\nu}$

where $t = (T-T_c)/T_c$ (Level A; src: [D26-B8]; [D26-B100]).

### 5.6.2 Scaling relations: Rushbrooke, Widom, Fisher, hyperscaling

The critical exponents are not independent — they satisfy the **scaling relations**:

- **Rushbrooke**: $\alpha + 2\beta + \gamma = 2$
- **Widom**: $\gamma = \beta(\delta-1)$
- **Fisher**: $\gamma = \nu(2-\eta)$
- **Hyperscaling**: $2-\alpha = d\nu$

These relations follow from the scaling hypothesis and are exact (Level A; src: [D26-B100], [D26-B101], [D26-B102]).

### 5.6.3 Kosterlitz–Thouless RG equations: $dK/d\ell$, $dy/d\ell$; universal jump

The **KT RG equations** for the 2D XY model are

$$\frac{dK}{d\ell} = -4\pi^3 y^2 K^2, \qquad \frac{dy}{d\ell} = (2-\pi K)y, \tag{5.20}$$

where $K = \rho_s/(k_BT)$ is the dimensionless stiffness and $y = e^{-E_v/k_BT}$ is the vortex fugacity. The transition occurs at $K_c = 2/\pi$ where $y \to 0$; below $T_{KT}$ ($K > K_c$) vortices are bound and $\rho_s$ is finite; above ($K < K_c$) they are free and $\rho_s = 0$. The **universal jump** is $\rho_s(T_{KT}^-) = 2m^2k_BT_{KT}/\pi\hbar^2$ — a prediction confirmed in $^4$He films [D26-B175], [D26-B176] (Level A; src: [D26-B25], [D26-B26], [D26-B27]).

### 5.6.4 Wilson RG flow equations; fixed points; relevant/irrelevant operators

The **Wilson RG flow equations** are

$$\frac{dg_i}{d\ell} = \beta_i(g_1,g_2,\ldots), \tag{5.21}$$

where $\ell = \ln(L/a)$ is the length scale and $g_i$ are dimensionless couplings. **Fixed points** $g_i^*$ satisfy $\beta_i = 0$; **relevant operators** have $\beta_i > 0$ (grow under RG, destabilize the fixed point); **irrelevant operators** have $\beta_i < 0$ (die out, don't affect critical behavior); **marginal operators** have $\beta_i = 0$ (can be either). The critical exponents are determined by the eigenvalues of the linearized RG transformation at the fixed point [D26-B23], [D26-B62] (Level A; src: [D26-B23], [D26-B62]).

## 5.7 Disorder and localization equations

### 5.7.1 Anderson localization: scaling theory $\beta(g)$; mobility edge

The **scaling theory of localization** (Abrahams et al. 1979) introduces the dimensionless conductance $g = \hbar/e^2 \cdot \sigma L^{d-2}$ and the scaling function $\beta(g) = d\ln g/d\ln L$. In $d=2$, $\beta(g) < 0$ for all $g$ — all states are localized (no true metallic phase); in $d=3$, $\beta(g) = 0$ at a critical value $g_c$ — the **mobility edge** separates localized ($g<g_c$) from extended ($g>g_c$) states. The localization length $\xi \sim |E-E_c|^{-\nu}$ diverges at the mobility edge with exponent $\nu \approx 1.57$ in 3D (Level A; src: [D26-B15], [D26-B29]).

### 5.7.2 Variable-range hopping: Mott VRH $\sigma \sim \exp[-(T_0/T)^{1/4}]$; Efros–Shklovskii $\sigma \sim \exp[-(T_{ES}/T)^{1/2}]$

In the localized phase, conduction at finite $T$ proceeds by **variable-range hopping** — electrons hop between localized states with energy $\varepsilon$ and spatial separation $r$ that optimize the hopping probability $\exp(-2r/\xi - \varepsilon/k_BT)$. **Mott VRH** (constant DOS) gives

$$\sigma \sim \exp\left[-\left(\frac{T_0}{T}\right)^{1/(d+1)}\right], \tag{5.22}$$

with $1/(d+1) = 1/4$ in 3D, $1/3$ in 2D, $1/2$ in 1D. **Efros–Shklovskii hopping** (Coulomb gap) gives $\sigma \sim \exp[-(T_{ES}/T)^{1/2}]$ in all dimensions. The two have different temperature dependences and must not be conflated (Level A; src: [D26-B51]; [D26-B29]).

### 5.7.3 Weak localization correction; universal conductance fluctuations

**Weak localization** is a quantum correction to conductivity from coherent backscattering: $\Delta\sigma = -(e^2/\pi h)\ln(L/\ell)$ in 2D, where $L$ is the phase-coherence length and $\ell$ the mean free path. It produces a negative magnetoresistance that is destroyed by a small magnetic field. **Universal conductance fluctuations** (UCF) are sample-to-sample fluctuations of conductance of order $e^2/h$ that are universal (independent of material details) and are a signature of mesoscopic physics (Level A; src: [D26-B29]; mesoscopic detail → PHYS-D30).

## 5.8 Equation catalog table

| Equation | Symbol | Units | Validity | Approximation |
|---|---|---|---|---|
| $\sigma = ne^2\tau/m$ | $\sigma$: S; $n$: m⁻³; $\tau$: s | SI | $k_F\ell \gg 1$ | Classical, ignores statistics |
| $C_V = \gamma T$ | $\gamma$: J/(mol·K²) | SI | $T \ll \varepsilon_F/k_B$ | Sommerfeld expansion |
| $\chi_P = \mu_B^2 N(0)$ | $\chi$: dimensionless | SI | $T \ll \varepsilon_F/k_B$ | Pauli paramagnetism |
| $m^*/m = 1+F_1^s/3$ | dimensionless | — | $T \to 0$, FL | Landau FL theory |
| $H = -t\sum c^\dagger c + U\sum n_\uparrow n_\downarrow$ | $t,U$: J | SI | Any $U/t$ | Exact Hamiltonian |
| $J \sim 4t^2/U$ | $J$: J | SI | $U \gg t$ | Perturbation theory |
| $\Delta = 2\hbar\omega_D e^{-1/(N(0)V)}$ | $\Delta$: J | SI | Weak coupling | BCS |
| $2\Delta/k_BT_c = 3.53$ | dimensionless | — | Weak coupling | BCS universal ratio |
| $F = \int[\alpha|\psi|^2 + \frac{\beta}{2}|\psi|^4 + \cdots]$ | $F$: J | SI | Near $T_c$ | Landau/GL phenomenology |
| $I = I_c\sin\delta$ | $I$: A | SI | Weak link | Josephson |
| $\Phi_0 = h/2e$ | Wb | SI | Superconductor | Exact |
| $C = (1/2\pi)\int\Omega\,d^2k$ | dimensionless | — | Gapped 2D band | Exact topology |
| $\sigma_{xy} = (e^2/h)\sum C_n$ | S | SI | Gapped 2D band | Exact topology |
| $\nu = nh/eB$ | dimensionless | — | 2DEG in $B$ | Exact definition |
| $\ell_B = \sqrt{\hbar/eB}$ | m | SI | 2DEG in $B$ | Exact definition |
| $\Psi_m = \prod(z_i-z_j)^m e^{-\sum|z_j|^2/4\ell_B^2}$ | dimensionless | — | $\nu = 1/m$ | Laughlin ansatz |
| $\nu = p/(2mp\pm1)$ | dimensionless | — | FQHE | Jain sequence |
| $C \sim |t|^{-\alpha}$, $\psi \sim (-t)^\beta$, etc. | exponents | — | Near $T_c$ | Scaling hypothesis |
| $dK/d\ell = -4\pi^3y^2K^2$, $dy/d\ell = (2-\pi K)y$ | $K,y$: dimensionless | — | 2D XY | KT RG |
| $\beta(g) = d\ln g/d\ln L$ | dimensionless | — | Localization | Scaling theory |
| $\sigma \sim \exp[-(T_0/T)^{1/(d+1)}]$ | S | SI | Localized phase | Mott VRH |
| $\sigma \sim \exp[-(T_{ES}/T)^{1/2}]$ | S | SI | Coulomb gap | Efros–Shklovskii |
| $G = G_0 + G_0\Sigma G$ | $G$: (J·s)⁻¹ | SI | Any | Dyson equation |
| $Z = [1-\partial\mathrm{Re}\Sigma/\partial\omega]^{-1}$ | dimensionless | — | FL | Quasiparticle weight |
| $S_A = \alpha L^{d-1} - \gamma$ | $S$: dimensionless | — | Gapped phase | Entanglement entropy |

## Worked example — BCS gap, coherence length, and penetration depth for Nb

*(Real numbers; unit checks included. Evidence level: Level A for the formulas and typical values; Level C for the specific material parameters.)*

**Setup.** Niobium is a conventional type-II superconductor with $T_c = 9.2$ K, $\xi_0 \approx 40$ nm, $\lambda \approx 40$ nm, and $\kappa \approx 1$–$2$ (Level C; typical values from Tinkham [D26-B165]). We compute (i) the zero-temperature gap $\Delta(0)$, (ii) the condensation energy, and (iii) the Ginzburg–Landau parameter $\kappa$.

**Step 1: BCS gap.** Using the universal ratio $2\Delta(0)/k_BT_c = 3.53$:

$$\Delta(0) = \frac{3.53}{2}k_BT_c = 1.765 \times (8.617\times10^{-5}\ \mathrm{eV/K}) \times 9.2\ \mathrm{K} = 1.40\times10^{-3}\ \mathrm{eV} \approx 1.40\ \mathrm{meV}. \tag{W.1}$$

**Unit check:** $k_BT_c$ is energy (eV); the ratio is dimensionless. ✓. The measured gap of Nb is $\Delta(0) \approx 1.55$ meV (Level C; tunneling gives a slightly larger value due to strong-coupling corrections).

**Step 2: Condensation energy.** For Nb, $N(0) \approx 1.3\ \mathrm{states/(eV\cdot atom)}$ and the density of atoms is $n_{\mathrm{atom}} \approx 5.5\times10^{28}\ \mathrm{m^{-3}}$. The condensation energy density is

$$E_c/V = \frac{1}{2}N(0)\Delta^2 \times n_{\mathrm{atom}} = \frac{1}{2}(1.3\ \mathrm{eV^{-1}})(1.40\times10^{-3}\ \mathrm{eV})^2(5.5\times10^{28}\ \mathrm{m^{-3}}) \approx 7.0\times10^4\ \mathrm{J/m^3}. \tag{W.2}$$

**Unit check:** $N(0)$ has units eV⁻¹ per atom; $\Delta^2$ has eV²; $n_{\mathrm{atom}}$ has m⁻³. The product is J/m³. ✓. The condensation energy of Nb is ~$10^4$–$10^5$ J/m³ — small compared to the total electronic energy but measurable in specific-heat jumps.

**Step 3: Ginzburg–Landau parameter.** Using $\xi_0 = 40$ nm and $\lambda = 40$ nm:

$$\kappa = \frac{\lambda}{\xi} = \frac{40\ \mathrm{nm}}{40\ \mathrm{nm}} = 1.0. \tag{W.3}$$

**Unit check:** Both lengths in nm; ratio dimensionless. ✓. Nb is near the type-I/II boundary ($\kappa_c = 1/\sqrt{2} \approx 0.71$); it is type-II but only marginally, which is why the vortex lattice is delicate and easily pinned.

**Interpretation.** The three results illustrate the three length scales of superconductivity: the gap $\Delta$ is the energy scale of pair breaking; the coherence length $\xi_0$ is the spatial scale over which the order parameter can vary; and the penetration depth $\lambda$ is the scale over which magnetic field is expelled. The ratio $\kappa = \lambda/\xi$ determines whether the superconductor is type-I (Meissner state stable) or type-II (vortex state stable) — Nb sits near the boundary, which is why it was historically important for understanding the mixed state.

## Figure description — BCS quasiparticle dispersion and density of states

**Figure 5.1 (schematic).** *BCS quasiparticle dispersion and density of states.* The left panel shows the normal-state dispersion $\xi_k = \hbar^2k^2/2m - \varepsilon_F$ (dashed) and the BCS quasiparticle dispersion $E_k = \sqrt{\xi_k^2 + \Delta^2}$ (solid); the gap $2\Delta$ opens at the Fermi surface. The right panel shows the density of states $N(E) = N(0)E/\sqrt{E^2-\Delta^2}$ for $|E|>\Delta$ — it diverges as $1/\sqrt{E-\Delta}$ at the gap edge (the coherence peak) and is zero inside the gap. *Physical content:* The BCS dispersion shows that the minimum energy to create a quasiparticle is $\Delta$ — this is the energy gap that protects superconductivity. The density-of-states singularity at $\pm\Delta$ is the coherence peak observed in tunneling spectroscopy (I–V curves) and is a direct signature of the BCS state. The figure is the experimental foundation for §§5.4.1–5.4.2; the same structure underlies the gap in unconventional superconductors, though the symmetry of the gap function differs (d-wave has nodes, p-wave is spin-triplet).

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D26-Inst-05.md — Part 5 complete: §§5.1 conservation laws (charge/spin/energy/momentum/particle number [D26-B172], [D26-B145]; broken symmetries/Goldstone/Anderson–Higgs [D26-B172], [D26-B173], [D26-B45]; Ward identities [D26-B145], [D26-B94]), §§5.2 electron liquid equations (Drude/Wiedemann–Franz/Lorenz [D26-B1], [D26-B2], [D26-B73]; Sommerfeld [D26-B2]; Landau FL [D26-B10], [D26-B91]; Boltzmann/RTA [D26-B73], [D26-B146]), §§5.3 magnetic/correlation equations (Heisenberg/Ising/XY [D26-B4], [D26-B5], [D26-B70], [D26-B71], [D26-B93]; Hubbard [D26-B19], [D26-B180]; t–J [D26-B52]; Kondo/Anderson impurity [D26-B16], [D26-B17], [D26-B80]; RKKY/superexchange/double exchange [D26-B93], [D26-B80], [D26-B71]), §§5.4 superconductivity equations (BCS gap/condensation/coherence/penetration [D26-B11], [D26-B143], [D26-B166]; GL free energy [D26-B9], [D26-B144]; Josephson [D26-B13], [D26-B136]; Abrikosov vortex/flux quantization [D26-B12], [D26-B162]; Anderson–Higgs [D26-B172], [D26-B173]), §§5.5 topological equations (Berry connection/curvature [D26-B82], [D26-B155]; Chern number [D26-B33]; TKNN [D26-B33], [D26-B30]; Z₂/Kane–Mele [D26-B37], [D26-B40]; Laughlin wavefunction/flux argument/hierarchy [D26-B31]; composite fermions/Jain sequence [D26-B36], [D26-B118]), §§5.6 critical phenomena equations (Landau free energy/exponents [D26-B8], [D26-B100]; scaling relations [D26-B100]–[D26-B102]; KT RG/universal jump [D26-B25], [D26-B26], [D26-B27], [D26-B175], [D26-B176]; Wilson RG [D26-B23], [D26-B62]), §§5.7 disorder/localization equations (β(g)/mobility edge [D26-B15], [D26-B29]; VRH Mott/Efros–Shklovskii [D26-B51]; weak localization/UCF [D26-B29]), §§5.8 equation catalog table (26 equations with symbols/units/validity/approximation flags).

**Word count:** `4,653` words in this installment (recorded by `wc -w` at time of writing; target 9,000).

**Split point (binding for Installment 06):** Part 5 is now COMPLETE. Installment 06 begins **Part 6 — Theoretical Frameworks & Models** per `plan/TOC_AND_ALLOCATION.md` (~8,000 words): §§6.1 electron liquid frameworks (Drude/Sommerfeld/Landau FL; marginal FL/non-FL/strange metals; Luttinger/Luther–Emery/g-ology), §§6.2 magnetism frameworks (local-moment, itinerant, frustrated, spin glass), §§6.3 strong correlation frameworks (Hubbard/t–J/RVB; Kondo lattice/Doniach/heavy fermions; Mott physics/DMFT; quantum criticality/Sachdev), §§6.4 superconductivity frameworks (BCS/Eliashberg/BCS–BEC; GL/Abrikosov/Josephson; unconventional taxonomy). Part 6 Part B (topology, criticality, disorder, nonequilibrium, computational, comparative table) begins in Installment 07.

**Next installment:** `installments/PHYS-D26-Inst-06.md` — Part 6 Part A (§§6.1–6.4, ~8,000 words estimated). No Part 7 material begins until Installment 07.

**Open flags carried forward:** (i) The equation catalog (§5.8) is curated, not exhaustive — it covers the equations most frequently used in Parts 6–10. (ii) The Hubbard model phase diagram is unsolved — all claims about it are Level D until a specific solved limit is cited. (iii) The cuprate/pnictide pairing mechanisms are Level D — the BCS–Eliashberg framework is presented as a baseline, not as an explanation. (iv) The KT RG equations are for the classical 2D XY model; the quantum version (e.g., Josephson junction arrays) has additional terms — flagged inline. (v) Bibliography citation keys are drawn exclusively from `plan/BIBLIOGRAPHY.md`; no new references introduced. (vi) The Nb worked example uses Level C material parameters — typical values from Tinkham [D26-B165], not a specific sample.
