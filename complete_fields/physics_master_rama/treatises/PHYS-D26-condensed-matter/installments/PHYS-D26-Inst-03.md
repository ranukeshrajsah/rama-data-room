---
title: "PHYSICS DOMAIN 26 — CONDENSED MATTER PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D26-condensed-matter/installments/PHYS-D26-Inst-03.md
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
actual_word_count: "6,496 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics at the level of PHYS-D20; statistical mechanics at the level of PHYS-D07; Parts 1–2 of this treatise (history of electron theory, superconductivity, localization, topology)"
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
ACTUAL WORD COUNT:      6,496 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics at the level of PHYS-D20; statistical mechanics at the level of PHYS-D07; Parts 1–2 of this treatise (history of electron theory, superconductivity, localization, topology)
PRIMARY SUBJECTS:       Quasiparticles, spectral functions, Fermi surface, effective mass, order parameters, filling factor, critical exponents, universality, quantum phase transitions, Berry phase, Chern number, Z₂ invariant, topological order, anyons, SPT/SET phases, insulator taxonomy, Kondo physics, spin models, spin liquids, transport and collective excitations
RELATED DOMAINS:        PHYS-D07 (Statistical Mechanics), PHYS-D20 (Quantum Mechanics), PHYS-D21 (QFT), PHYS-D24 (Quantum Information), PHYS-D27 (Solid State), PHYS-D29 (Superconductivity), PHYS-D30 (Nanophysics), PHYS-D42 (Computational), PHYS-D49/D50 (Chaos/Emergence)
MATHEMATICAL REQUIREMENTS: Second quantization, Green's functions, complex analysis, topology (homotopy, Chern numbers, Berry phases); RG scaling
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented with evidence levels in Part 8 and per-installment
PRIMARY SOURCES:        Landau Fermi liquid 1956 [D26-B10]; TKNN 1982 [D26-B33]; Laughlin 1983 [D26-B31]; Kane–Mele 2005 [D26-B37]; Kitaev 2003 [D26-B44]; Kondo 1964 [D26-B17]; Anderson 1958 [D26-B15]; BCS 1957 [D26-B11]; Haldane 1988 [D26-B35]
SECONDARY SOURCES:      Chaikin & Lubensky [D26-B72]; Ashcroft & Mermin [D26-B73]; Kittel [D26-B74]; Coleman [D26-B79]; Girvin & Yang [D26-B78]; Fradkin [D26-B67]; Altland & Simons [D26-B68]; Auerbach [D26-B70]; Hewson [D26-B80]; Sachdev [D26-B81]; Bernevig & Hughes [D26-B83]; Vanderbilt [D26-B82]; Zaanen/Fradkin stripe reviews [D26-B47]–[D26-B50]; Blundell [D26-B110]; Moessner–Sondhi [D26-B111]
KNOWN LIMITATIONS:      Parts 4–15 incomplete; all citations drawn from plan/BIBLIOGRAPHY.md ([D26-B01]–[D26-B183]); terminology table entries are conceptual, not exhaustive
NEXT INSTALLMENT:       PHYS-D26-Inst-04.md (Part 4 — Mathematical Foundations, §§4.1–4.7)
```

**Installment:** 03 · **Parts covered:** Part 3 — Fundamental Concepts & Terminology (§§3.1–3.7, complete) · **Evidence classification:** claims tagged (Level A–E; src: [D26-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*Scope note:* Part 3 defines the working vocabulary of the discipline. Each subsection pairs the mathematical definition with the physical picture and flags the distinctions that are routinely conflated in the literature. Where a concept is model-dependent or unsettled, the appropriate evidence level is stated inline.

## 3.1 Basic quantities

### 3.1.1 Quasiparticles and quasiparticle residue Z; spectral function A(k,ω)

In an interacting many-body system the low-energy excitations are almost never bare particles. The **quasiparticle** is the long-lived, particle-like excitation whose dispersion relation $E(\mathbf{k})$ adiabatically connects to that of a noninteracting electron as interactions are switched on. Its existence is encoded in the single-particle Green's function

$$G(\mathbf{k},\omega) = \frac{Z}{\omega - \xi_{\mathbf{k}} + i\,\mathrm{sgn}(\omega)\Gamma} + G_{\mathrm{inc}}, \tag{3.1}$$

where $Z \in (0,1]$ is the **quasiparticle residue** — the overlap between the bare electron and the dressed quasiparticle — $\xi_{\mathbf{k}} = E(\mathbf{k}) - \mu$ is the quasiparticle dispersion measured from the chemical potential, $\Gamma$ is the quasiparticle scattering rate (inverse lifetime), and $G_{\mathrm{inc}}$ is the incoherent background. In a Fermi liquid $Z$ is finite and the lifetime diverges as $1/\Gamma \propto 1/\omega^2$ near the Fermi surface, so quasiparticles are well-defined at low energy (Level A; src: [D26-B10] Landau 1956; [D26-B91] Abrikosov).

The **spectral function**

$$A(\mathbf{k},\omega) = -\frac{1}{\pi}\,\mathrm{Im}\,G^R(\mathbf{k},\omega) \tag{3.2}$$

is the positive-definite quantity measured directly by angle-resolved photoemission spectroscopy (ARPES): $A(\mathbf{k},\omega)$ is the probability density for removing an electron of momentum $\mathbf{k}$ and energy $\omega$. In a Fermi liquid it has a sharp quasiparticle peak of weight $Z$ riding on a broad incoherent continuum; the peak position gives the band dispersion and the peak width gives $\Gamma$. When $Z \to 0$ the quasiparticle ceases to exist as a sharp excitation — this is the hallmark of a Mott insulator or a non-Fermi liquid (Level A; src: [D26-B161] Tanaka ARPES review; [D26-B51] Imada et al.).

### 3.1.2 Fermi surface, Fermi sea, Fermi energy; Luttinger theorem

The **Fermi sea** is the filled set of single-particle states at zero temperature; its boundary, the **Fermi surface**, is the $(d-1)$-dimensional manifold in momentum space where the occupation drops from 1 to 0. The **Fermi energy** $\varepsilon_F$ is the energy of the highest occupied state in a noninteracting system; in an interacting Fermi liquid it generalizes to the chemical potential at which the quasiparticle occupation vanishes (Level A; src: [D26-B73] Ashcroft & Mermin; [D26-B79] Coleman).

The **Luttinger theorem** states that the volume enclosed by the Fermi surface — counted with spin — equals the electron density $n$, independent of interaction strength, *provided* the system is a Landau Fermi liquid with no phase transition between the noninteracting and interacting limits. This is a statement about the *topology* of the Fermi surface, not its shape: interactions can deform the surface arbitrarily but cannot change its enclosed volume without breaking a symmetry or undergoing a transition (Level A; src: [D26-B10]; [D26-B79]). The theorem fails in fractionalized phases — a spin liquid has no Fermi surface at all, and a Fermi surface reconstructed by density-wave order encloses a different volume (Level B; src: [D26-B60] Balents; [D26-B129] Wen).

### 3.1.3 Effective mass (band vs renormalized); Landau parameters $F_l^s$, $F_l^a$

Two distinct notions of **effective mass** must be kept separate:

- **Band effective mass** $m^*_{\mathrm{band}} = \hbar^2 / (\partial^2 \varepsilon_k / \partial k^2)$ arises from the curvature of the noninteracting band structure and is a property of the lattice potential alone.
- **Renormalized (quasiparticle) effective mass** $m^*_{\mathrm{QP}} = m / Z \cdot (1 + F_1^s/3)$ in a Fermi liquid combines the quasiparticle residue $Z$ with the Landau parameter $F_1^s$, which encodes the current carried by the quasiparticle's interaction cloud. In heavy-fermion systems $m^*_{\mathrm{QP}}$ can exceed $1000\,m_e$ while $m^*_{\mathrm{band}}$ remains of order $m_e$ — the enhancement is entirely interaction-driven (Level A; src: [D26-B10]; [D26-B65] Gegenwart et al.; [D26-B80] Hewson).

The **Landau parameters** $F_l^s$ (symmetric, spin-independent) and $F_l^a$ (antisymmetric, spin-dependent) are the expansion coefficients of the quasiparticle interaction in Legendre polynomials on the Fermi surface. $F_0^s$ controls the compressibility, $F_0^a$ the spin susceptibility, and $F_1^s$ the effective mass. Instabilities of the Fermi liquid — ferromagnetism when $1+F_0^a < 0$, Pomeranchuk instabilities when $F_l^{s,a} < -(2l+1)$ — are signaled by Landau parameters crossing these thresholds (Level A; src: [D26-B10]; [D26-B79]).

### 3.1.4 Order parameters

An **order parameter** is a quantity that is zero in the disordered phase and nonzero in the ordered phase, transforming under the broken symmetry. Standard examples: magnetization $\mathbf{M}$ (rotational symmetry breaking), staggered magnetization $\mathbf{N}$ (antiferromagnetism / translation symmetry breaking), pairing amplitude $\Delta = \langle c_{\mathbf{k}\uparrow} c_{-\mathbf{k}\downarrow}\rangle$ (U(1) gauge symmetry breaking in superconductors), nematic order parameter (rotational but not translational symmetry breaking), and the superfluid order parameter $\psi$ (U(1) breaking in Bose liquids). The order parameter is not unique — different choices can describe the same phase — and its symmetry content, not its magnitude, determines the universality class (Level A; src: [D26-B8] Landau 1937; [D26-B114] Fradkin & Kivelson symmetry breaking review).

### 3.1.5 Filling factor $\nu$, magnetic length $\ell_B$, flux quantum $\Phi_0 = h/e$

In a two-dimensional electron gas (2DEG) under a perpendicular magnetic field $B$, the single-particle states collapse into **Landau levels** with spacing $\hbar\omega_c = \hbar eB/m^*$ and degeneracy per unit area $eB/h$. The **filling factor**

$$\nu = \frac{n h}{eB} \tag{3.3}$$

is the ratio of electron density to flux-quantum density — equivalently, the number of filled Landau levels (in the integer case) or the inverse of the quasiparticle charge in units of $e$ (in the fractional case). The **magnetic length**

$$\ell_B = \sqrt{\frac{\hbar}{eB}} \tag{3.4}$$

sets the spatial scale of the cyclotron orbit and, at high field, the characteristic size of quantum-Hall quasiparticles. The **flux quantum** $\Phi_0 = h/e \approx 4.136\times10^{-15}$ Wb is the magnetic flux through a unit cell that produces one flux quantum per electron; in superconductors the relevant quantum is $\Phi_0^{\mathrm{SC}} = h/2e$ because the condensate carries charge $2e$ (Level A; src: [D26-B30]–[B34]; worked example in Inst-02, §W.1–W.3).

## 3.2 Phase and transition concepts

### 3.2.1 Phase diagrams

A **phase diagram** maps the equilibrium phase as a function of control parameters — temperature $T$, pressure $P$, doping $x$, magnetic field $B$, twist angle $\theta$, or chemical potential $\mu$. Condensed-matter phase diagrams are famously rich: the cuprate diagram contains antiferromagnetic, pseudogap, stripe, superconducting, and strange-metal regions in the $(T, x)$ plane [D26-B52]; the heavy-fermion diagram contains paramagnetic, antiferromagnetic, and superconducting phases separated by a quantum critical point [D26-B65]; the moiré graphene diagram contains correlated insulators, superconductors, and Chern insulators tunable by twist angle and displacement field [D26-B86], [D26-B87]. The topology of a phase diagram — which phases meet at which multicritical points — is itself a subject of study (Level B; src: [D26-B52], [D26-B65], [D26-B86]).

### 3.2.2 Continuous vs first-order transitions; critical exponents

A **first-order transition** has a discontinuous order parameter and a latent heat; a **continuous (second-order) transition** has a continuous order parameter but diverging correlation length $\xi \sim |T-T_c|^{-\nu}$ and diverging susceptibility. Near a continuous transition, physical quantities obey power laws characterized by **critical exponents**: specific heat $C \sim |t|^{-\alpha}$, order parameter $\psi \sim (-t)^{\beta}$, susceptibility $\chi \sim |t|^{-\gamma}$, equation of state $H \sim \psi^\delta$ at $t=0$, correlation function $G(r) \sim r^{-(d-2+\eta)}$ at $T_c$, and correlation length $\xi \sim |t|^{-\nu}$, where $t = (T-T_c)/T_c$ (Level A; src: [D26-B8]; [D26-B100] Kardar; [D26-B102] Goldenfeld).

### 3.2.3 Universality classes; upper critical dimension $d_c$

Systems with the same spatial dimension $d$, order-parameter symmetry, and range of interactions share the same critical exponents — they belong to the same **universality class**. The Ising, XY, and Heisenberg universality classes differ by the symmetry of the order parameter (discrete $\mathbb{Z}_2$, continuous U(1), continuous SO(3)); the classification is given by the Landau–Ginzburg–Wilson theory. The **upper critical dimension** $d_c$ is the dimension above which mean-field exponents are exact: $d_c = 4$ for the Ising model, $d_c = 4$ for most short-range models, and $d_c = 2$ for the spherical model (Level A; src: [D26-B100], [D26-B101] Cardy, [D26-B103] Binney et al.). Below $d_c$, fluctuations modify the exponents and the RG is required.

### 3.2.4 Quantum phase transitions at $T=0$; quantum critical points

A **quantum phase transition** occurs at $T = 0$ as a nonthermal parameter (pressure, doping, magnetic field) is tuned through a critical value $g_c$. Unlike thermal transitions, it is driven by quantum fluctuations rather than thermal fluctuations, and the "temperature" axis of the phase diagram is replaced by a crossover region where quantum critical scaling holds out to $T \gg 0$. The **quantum critical point** (QCP) controls the anomalous properties of a wide swath of the phase diagram — the "quantum critical fan" — and is invoked to explain non-Fermi-liquid behavior in heavy fermions and cuprates (Level A; src: [D26-B81] Sachdev; [D26-B64] Lohneysen et al.; [D26-B65] Gegenwart et al.).

### 3.2.5 Kosterlitz–Thouless transition

The **Kosterlitz–Thouless (KT) transition** is a topological phase transition in two dimensions driven by the unbinding of vortex–antivortex pairs. It has no local order parameter, no Landau free-energy description, and an **essential singularity** in the correlation length $\xi \sim \exp(b/\sqrt{T_{KT}-T})$ — all critical exponents are formally infinite. The superfluid density jumps universally at $T_{KT}$: $\rho_s(T_{KT}^-) = 2m^2k_BT_{KT}/\pi\hbar^2$ (Nelson–Kosterlitz universal jump). The same RG structure governs thin-film superconductors, Josephson junction arrays, and the 2D XY model (Level A; src: [D26-B24]–[D26-B28]; [D26-B175] Bishop & Reppy; [D26-B176] Agnolet et al.).

## 3.3 Topological concepts

### 3.3.1 Berry phase, Berry curvature, Zak phase, Wilson loop

When a quantum state $|u_n(\mathbf{k})\rangle$ depends on a parameter $\mathbf{k}$ (typically crystal momentum), adiabatic transport around a closed loop $\mathcal{C}$ acquires a geometric phase — the **Berry phase** $\gamma_n = \oint_{\mathcal{C}} \mathbf{A}_n(\mathbf{k}) \cdot d\mathbf{k}$, where $\mathbf{A}_n(\mathbf{k}) = i\langle u_n|\nabla_{\mathbf{k}} u_n\rangle$ is the **Berry connection**. The **Berry curvature** $\boldsymbol{\Omega}_n = \nabla \times \mathbf{A}_n$ is the gauge-invariant field strength; its integral over a closed surface gives the Chern number. The **Zak phase** is the Berry phase across the one-dimensional Brillouin zone — a $\mathbb{Z}_2$ invariant for inversion-symmetric 1D systems that distinguishes topological from trivial insulators. The **Wilson loop** $W(\mathbf{k}_\parallel) = \mathcal{P}\exp\left(i\oint A_n(k_\perp)\,dk_\perp\right)$ is the non-Abelian generalization, whose eigenvalues (the Wilson loop spectrum) reveal the topology of the occupied subspace and the existence of protected edge states (Level A; src: [D26-B82] Vanderbilt; [D26-B155] Chern 1946).

### 3.3.2 Chern number, TKNN invariant; Z₂ invariant; winding numbers

The **Chern number**

$$C_n = \frac{1}{2\pi}\int_{\mathrm{BZ}} \Omega_n(\mathbf{k})\,d^2k \in \mathbb{Z} \tag{3.5}$$

is the integer-valued topological invariant of a 2D band insulator. For a filled band, $C$ counts the number of times the Bloch wavefunction wraps around the Bloch sphere as $\mathbf{k}$ traverses the Brillouin zone. The **TKNN invariant** is the same integer appearing in the quantized Hall conductance $\sigma_{xy} = (e^2/h)\sum_n C_n$ [D26-B33]. The **Z₂ invariant** $(\nu_0; \nu_1\nu_2\nu_3) \in \mathbb{Z}_2^4$ classifies 3D time-reversal-invariant topological insulators; the strong index $\nu_0 = 1$ guarantees an odd number of Dirac cones on every surface. **Winding numbers** $\nu = (1/2\pi)\oint d\mathbf{k}\cdot\nabla\phi$ classify 1D topological phases (SSH model, Kitaev chain) and point defects in higher dimensions (Level A; src: [D26-B33]; [D26-B37]; [D26-B40]; [D26-B150]).

### 3.3.3 Topological order: long-range entanglement, ground-state degeneracy, emergent gauge fields

**Topological order** is a pattern of long-range quantum entanglement that cannot be detected by any local order parameter or symmetry breaking. Its hallmarks are: (i) a topologically degenerate ground-state manifold whose degeneracy depends on the topology of the manifold on which the system lives (e.g., $4^g$ for the toric code on a genus-$g$ surface); (ii) emergent gauge fields and fractionalized excitations (anyons) with nontrivial braiding statistics; (iii) a universal topological entanglement entropy $\gamma$ that is robust against local perturbations. The toric code [D26-B44] and the string-net models of Levin and Wen [D26-B153] are canonical exactly solvable examples. Topological order is *intrinsic* — it does not require any symmetry, unlike SPT phases (Level A; src: [D26-B44], [D26-B129], [D26-B130], [D26-B153], [D26-B154]).

### 3.3.4 Anyons: Abelian vs non-Abelian; braiding statistics; topological spin

In two dimensions, particle exchange is described by the **braid group** rather than the permutation group, allowing for statistics beyond bosonic and fermionic. **Abelian anyons** acquire a phase $e^{i\theta}$ under exchange, with $\theta$ a continuous parameter (e.g., Laughlin quasiparticles have $\theta = \pi/3$ at $\nu = 1/3$). **Non-Abelian anyons** have a degenerate multiplet of states, and exchange acts as a unitary matrix on this degenerate subspace — the matrices for different exchanges need not commute. This non-commutativity is the resource for topological quantum computation: braiding non-Abelian anyons implements unitary gates that are robust against local perturbations. The **topological spin** $h$ of an anyon is related to its exchange phase by $\theta = 2\pi h$; for the Ising anyon $h = 1/16$, for the Fibonacci anyon $h = 2/5$ (Level A for theory; Level D for experimental confirmation; src: [D26-B42], [D26-B43], [D26-B57], [D26-B58], [D26-B152]).

### 3.3.5 SPT phases: symmetry-protected edge states; bulk-boundary correspondence

A **symmetry-protected topological (SPT) phase** is a gapped phase with short-range entanglement that is topologically trivial in the absence of symmetry but cannot be adiabatically connected to a trivial insulator without breaking the protecting symmetry or closing the bulk gap. The canonical examples are the 1D Haldane phase (protected by time-reversal or inversion symmetry, with a hidden $\mathbb{Z}_2 \times \mathbb{Z}_2$ symmetry) and the 2D quantum spin Hall insulator (protected by time-reversal symmetry, with helical edge states). The **bulk-boundary correspondence** states that a nontrivial bulk invariant guarantees protected gapless edge states — the number and chirality of edge modes are fixed by the bulk topology (Level A; src: [D26-B179] AKLT; [D26-B37]; [D26-B53], [D26-B54]).

### 3.3.6 SET phases: symmetry-enriched topological order

A **symmetry-enriched topological (SET) phase** combines intrinsic topological order with a global symmetry. The symmetry can act projectively on the anyons — anyons may carry fractional quantum numbers of the symmetry, or symmetry operations may permute anyon types. SET phases are classified by group cohomology and have been systematically enumerated for the toric code and string-net models. The physical consequence is that the same topological order can support different symmetry-protected edge states or different responses to symmetry-breaking perturbations (Level A; src: [D26-B129], [D26-B154]).

### 3.3.7 Higher-order topology; multipole insulators

**Higher-order topological insulators** have protected states on boundaries of codimension higher than one: a 2D second-order TI has zero-dimensional corner states; a 3D second-order TI has one-dimensional hinge states; a 3D third-order TI has zero-dimensional corner states. The bulk invariants are quantized multipole moments — dipole, quadrupole, octupole — rather than the Chern number. **Multipole insulators** are a subclass where the higher-order topology arises from quantized bulk multipole moments protected by crystalline symmetries. These phases have been predicted in bismuth, twisted bilayer graphene, and photonic lattices, but experimental confirmation remains limited (Level B–D; src: [D26-B127] Fu TCI; [D26-B154]; bibliography gap: no dedicated higher-order-topology primary source — flagged for Part 15).

## 3.4 Correlation and magnetism concepts

### 3.4.1 Mott insulator vs band insulator vs Anderson insulator vs Peierls insulator

Four distinct mechanisms can produce an insulator, and conflating them is a common error:

- **Band insulator**: completely filled bands separated by a gap from empty bands; the gap is a single-particle property of the band structure.
- **Mott insulator**: a half-filled band that would be metallic in band theory but is insulating because of strong electron–electron repulsion $U$; the gap is a *many-body* correlation gap (NiO, V₂O₃) [D26-B18], [D26-B51].
- **Anderson insulator**: all states localized by disorder; the gap is a mobility gap, not an energy gap; conduction occurs by variable-range hopping at finite $T$ [D26-B15], [D26-B29].
- **Peierls insulator**: a 1D metal unstable to a lattice distortion that opens a gap at the Fermi surface; the distortion is driven by electron–phonon coupling (TTF-TCNQ, KCP) [D26-B20].

### 3.4.2 Kondo effect, Kondo temperature $T_K$, Kondo lattice, Doniach diagram

The **Kondo effect** is the screening of a localized magnetic impurity spin by the conduction electrons of a metal, producing a narrow resonance at the Fermi level and a characteristic minimum in the resistivity at $T \sim T_K$ [D26-B17]. The **Kondo temperature**

$$T_K = D \exp\!\left(-\frac{1}{2N(0)J}\right) \tag{3.6}$$

(with $D$ the bandwidth, $N(0)$ the density of states, $J$ the exchange coupling) is exponentially small in the coupling — this is why Kondo physics is invisible above $T_K$ and why heavy-fermion behavior emerges only at low temperature. In a **Kondo lattice** — a periodic array of local moments — the competition between the Kondo screening temperature $T_K$ and the RKKY interaction temperature $T_{\mathrm{RKKY}} \sim J^2 N(0)$ determines whether the ground state is a heavy-fermion Fermi liquid or an antiferromagnet; this is the **Doniach diagram** [D26-B80], [D26-B65].

### 3.4.3 Superexchange $J \sim 4t^2/U$; double exchange; RKKY interaction

Three distinct mechanisms generate effective spin–spin interactions in correlated electron systems:

- **Superexchange**: virtual hopping of electrons between neighboring sites in a Mott insulator generates an antiferromagnetic coupling $J \sim 4t^2/U$ between neighboring spins. This is perturbative and fails when $U \sim t$ [D26-B71] Fazekas.
- **Double exchange**: in mixed-valence systems (e.g., manganites), an electron hops between sites with different spin orientations, favoring ferromagnetic alignment to maximize kinetic energy gain; it produces metallic ferromagnetism [D26-B93] Yosida.
- **RKKY interaction**: conduction electrons mediate an oscillatory, long-range coupling $J_{\mathrm{RKKY}}(r) \sim \cos(2k_F r)/r^3$ between localized spins; it underlies the Doniach competition and the magnetic ordering of rare-earth intermetallics [D26-B80], [D26-B93].

### 3.4.4 Spin models: Heisenberg, Ising, XY, Potts, clock, Ashkin–Teller

The **Heisenberg model** $H = J\sum_{\langle ij\rangle} \mathbf{S}_i\cdot\mathbf{S}_j$ has continuous SU(2) spin-rotation symmetry; **Ising** $H = J\sum S_i^z S_j^z$ has discrete $\mathbb{Z}_2$ symmetry; **XY** $H = J\sum (S_i^x S_j^x + S_i^y S_j^y)$ has U(1) symmetry. These belong to different universality classes with different critical exponents. Generalizations include the $q$-state **Potts model** (discrete $S_q$ symmetry), the **clock model** (discrete U(1)), and the **Ashkin–Teller model** (two coupled Ising models with a four-spin coupling) [D26-B5], [D26-B4], [D26-B100].

### 3.4.5 Spin liquids: quantum vs classical; gapped vs gapless; fractionalization

A **quantum spin liquid** is a zero-temperature phase of interacting spins that does not break any symmetry and does not order, even at $T = 0$ — it is a "liquid" in the sense that it has no crystalline order and supports fractionalized excitations. It can be **gapped** (with topological order and anyonic excitations, e.g., the $\mathbb{Z}_2$ spin liquid) or **gapless** (an algebraic spin liquid with a Fermi surface of spinons). **Fractionalization** — the decomposition of the electron into spinon (spin $1/2$, charge 0) and holon (charge $e$, spin 0) — is the defining feature; it requires topological order or a deconfined gauge theory. Candidate materials include herbertsmithite, $\alpha$-RuCl₃, and $\kappa$-(BEDT-TTF)₂Cu₂(CN)₃, but experimental confirmation remains incomplete (Level D; src: [D26-B60], [D26-B61], [D26-B111] Moessner–Sondhi). A *classical* spin liquid is a paramagnet with strong short-range correlations but no quantum coherence — the distinction matters.

### 3.4.6 Spin ice: Coulomb phase, emergent monopoles, Pauling rules

**Spin ice** (Dy₂Ti₂O₇, Ho₂Ti₂O₇) is a pyrochlore magnet where the local Ising anisotropy and ferromagnetic interactions produce a highly degenerate ground state obeying the **Pauling ice rules**: two spins point in, two point out of each tetrahedron. The low-energy excitations are magnetic monopoles — sources and sinks of the emergent magnetic field — connected by Dirac strings. The monopoles are *emergent* quasiparticles of the Coulomb phase, not fundamental Dirac monopoles; their existence was confirmed by neutron scattering in 2009 [D26-B177], [D26-B178] (Level A for the Pauling rules and the Coulomb phase; Level B for the monopole interpretation).

### 3.4.7 Stripe order, nematic order, orbital ordering, charge/spin density waves

**Stripe order** is a unidirectional modulation of charge and spin density with a period of several lattice constants, observed in cuprates and nickelates; it is intertwined with superconductivity and may compete or cooperate with it [D26-B47]–[D26-B50], [D26-B170]. **Nematic order** breaks rotational symmetry without breaking translational symmetry — it can be electronic (from interactions) or structural (from lattice distortions). **Orbital ordering** is the spontaneous breaking of orbital degeneracy, common in transition-metal oxides. **Charge-density wave (CDW)** and **spin-density wave (SDW)** are modulations of charge and spin density with wavevector $\mathbf{Q}$, often nesting-driven; the Peierls distortion is the 1D CDW limit [D26-B20], [D26-B48].

## 3.5 Transport and excitation concepts

### 3.5.1 Drude conductivity $\sigma = ne^2\tau/m$; Boltzmann transport; Matthiessen's rule

The **Drude conductivity** $\sigma = ne^2\tau/m$ expresses the classical result that conductivity is proportional to carrier density and mean free time. It is *not* derivable from the relaxation-time approximation alone — the Boltzmann equation $\partial f/\partial t + \mathbf{v}\cdot\nabla f + \mathbf{F}\cdot\nabla_p f = (\partial f/\partial t)_{\mathrm{coll}}$ is required, and the collision integral determines $\tau$. **Matthiessen's rule** states that resistivities from independent scattering mechanisms add: $\rho = \rho_0 + \rho_{\mathrm{ph}}(T) + \rho_{\mathrm{imp}} + \cdots$ (Level A; src: [D26-B1] Drude; [D26-B73]; [D26-B146] Kubo).

### 3.5.2 Weak/strong localization; mobility edge; variable-range hopping

**Weak localization** is a quantum correction to conductivity from coherent backscattering of electrons in disordered systems; it produces a negative magnetoresistance that is destroyed by a small magnetic field [D26-B29]. **Strong (Anderson) localization** occurs when all states are exponentially localized by disorder; the **mobility edge** separates localized from extended states in energy space. In the localized phase, conduction at finite temperature proceeds by **variable-range hopping**: Mott VRH gives $\sigma \sim \exp[-(T_0/T)^{1/4}]$ in 3D (and $1/3$ in 2D, $1/2$ in 1D), while Efros–Shklovskii hopping gives $\sigma \sim \exp[-(T_{ES}/T)^{1/2}]$ when the Coulomb gap is present (Level A; src: [D26-B15], [D26-B29]; [D26-B51]).

### 3.5.3 Zero sound vs first sound; Landau parameters; effective mass

In a Fermi liquid, **first sound** is the ordinary hydrodynamic sound mode — an oscillation of total density at speed $v_F/\sqrt{3}$; **zero sound** is a collisionless collective mode that exists at $T \to 0$ because the quasiparticle lifetime diverges — it propagates at speed $v_0 = v_F/\sqrt{1+F_0^s}$ and is observed in ultrasound attenuation at MHz frequencies (Level A; src: [D26-B10]; [D26-B91]).

### 3.5.4 Plasmons, particle–hole continuum, magnons, spin waves, excitons, polarons

The elementary excitations of condensed matter span a wide range: **plasmons** are collective charge-density oscillations at the plasma frequency $\omega_p = \sqrt{ne^2/(\varepsilon_0 m^*)}$; the **particle–hole continuum** is the spectrum of incoherent electron–hole pair excitations that Landau damping requires the plasmon to avoid; **magnons** and **spin waves** are the quantized spin-wave excitations of ordered magnets; **excitons** are bound electron–hole pairs in semiconductors; **polarons** are electrons dressed by a cloud of phonons or other bosons (Level A; src: [D26-B172] Anderson plasmon; [D26-B70] Auerbach; [D26-B93] Yosida).

### 3.5.5 Josephson effects, Andreev reflection, Majorana zero modes

The **Josephson effects** are the DC and AC tunneling phenomena in weak links between superconductors: $I = I_c \sin\delta$ and $d\delta/dt = 2eV/\hbar$ [D26-B13]. **Andreev reflection** is the retroreflection of an electron as a hole at a normal-metal/superconductor interface, converting charge $e$ into charge $2e$ and enabling excess current [D26-B148], [D26-B149] BTK. **Majorana zero modes** are self-conjugate excitations ($\gamma = \gamma^\dagger$) that appear at the ends of topological superconductors and obey non-Abelian statistics; their experimental confirmation in solid-state systems remains incomplete (Level D; src: [D26-B59], [D26-B150], [D26-B151]).

## 3.6 Terminology distinctions table

| Pair | Distinction |
|---|---|
| **Fermi liquid vs Luttinger liquid vs non-Fermi liquid** | FL: quasiparticles with $Z>0$, Landau parameters, $T^2$ resistivity. LL: 1D bosonized liquid, spin-charge separation, no quasiparticles, power-law correlations. NFL: breakdown of FL (strange metal, QCP) — no sharp quasiparticle peak. |
| **Mott vs Anderson vs Peierls vs band insulator** | Mott: correlation gap from $U$. Anderson: disorder-localized states, mobility gap. Peierls: lattice-distortion gap at $2k_F$. Band: single-particle band gap. |
| **Topological insulator vs topological superconductor vs topological semimetal** | TI: gapped bulk, gapless surface states protected by symmetry. TSC: gapped bulk, Majorana surface states. TSM: gapless bulk (Weyl/Dirac points), protected by topology or symmetry. |
| **Abelian vs non-Abelian anyons** | Abelian: exchange gives a phase; non-Abelian: exchange gives a unitary matrix on a degenerate subspace. |
| **SPT vs SET vs intrinsic topological order** | SPT: short-range entanglement, needs symmetry. SET: long-range entanglement + symmetry. Intrinsic TO: long-range entanglement, no symmetry needed. |
| **Quasiparticle vs elementary excitation vs collective mode** | QP: dressed single-particle-like excitation. Elementary excitation: any low-energy excitation (includes QP). Collective mode: coherent many-body oscillation (plasmons, phonons, magnons). |
| **Spin liquid vs spin glass vs paramagnet** | QSL: no order, quantum fluctuations, fractionalization. Spin glass: frozen disorder, no unique ground state. Paramagnet: no order, thermal disorder, no fractionalization. |

## 3.7 Common misconceptions catalog

The following misconceptions recur in the literature and are cataloged here for reference (each cross-referenced to RECON §10 where applicable):

1. **"The Drude model is correct"** — it gives the right $\sigma = ne^2\tau/m$ but fails quantitatively on specific heat (predicts $C_V \propto T$ with the wrong coefficient) and on the mean free path paradox. It is a historical stepping stone, not a theory of metals (Level A; src: [D26-B1], [D26-B2]).
2. **"Fermi liquid = noninteracting electrons"** — the FL is an interacting theory with $Z<1$, renormalized mass, and Landau parameters; it reduces to free electrons only as $U \to 0$ (Level A; src: [D26-B10]).
3. **"Mott insulator = band insulator"** — the Mott gap is a correlation gap, not a band gap; the two have different pressure/doping dependence (Level A; src: [D26-B18], [D26-B51]).
4. **"Anderson insulator = Mott insulator"** — Anderson localization is a wave phenomenon from disorder; Mott is from interactions; they can coexist but are distinct (Level A; src: [D26-B15], [D26-B18]).
5. **"Mean-field theory works in low dimensions"** — Mermin–Wagner forbids continuous symmetry breaking at $T>0$ in $d\le2$; mean-field exponents are wrong below $d_c$ (Level A; src: [D26-B100]).
6. **"BCS describes cuprates"** — BCS is weak-coupling phonon-mediated $s$-wave; cuprates are $d$-wave with a different mechanism (Level D; src: [D26-B52]).
7. **"FQHE is a single-particle effect"** — it is a strongly correlated many-body state with fractional charge and anyonic statistics (Level A; src: [D26-B31], [D26-B32]).
8. **"Topological insulator = any insulator with spin-orbit coupling"** — it requires a nontrivial bulk invariant; SOC alone is insufficient (Level A; src: [D26-B37], [D26-B40]).
9. **"Kondo temperature is a phase transition"** — $T_K$ is a crossover scale, not a sharp transition; there is no symmetry breaking (Level A; src: [D26-B17], [D26-B80]).
10. **"Anderson localization is classical trapping"** — it is quantum interference; it requires phase coherence and is destroyed by dephasing (Level A; src: [D26-B15], [D26-B29]).
11. **"Quantum critical point = finite-T critical point"** — QCP is at $T=0$; the finite-$T$ crossover is the quantum critical fan (Level A; src: [D26-B81]).
12. **"Heavy-fermion mass is the band mass"** — it is the renormalized mass, enhanced by $1/Z$ up to $10^3$ (Level A; src: [D26-B65]).
13. **"Spin liquid = paramagnet"** — QSL has fractionalization and entanglement; paramagnet does not (Level A; src: [D26-B60], [D26-B61]).
14. **"TBG superconductivity mechanism is known"** — it is under active debate (Level D; src: [D26-B86], [D26-B87]).
15. **"Non-Abelian anyons are confirmed"** — they are theoretically predicted; experimental confirmation is incomplete (Level D/E; src: [D26-B42], [D26-B58]).
16. **"Berry phase is gauge-dependent"** — the Berry phase itself is gauge-dependent, but the Berry curvature and Chern number are gauge-invariant (Level A; src: [D26-B82]).
17. **"Drude $\tau$ is derivable"** — it is a phenomenological parameter; the Boltzmann equation or Kubo formula is needed (Level A; src: [D26-B146]).
18. **"Effective mass is unique"** — band mass, cyclotron mass, DOS mass, and renormalized mass are different quantities (Level A; src: [D26-B10], [D26-B73]).
19. **"Mermin–Wagner forbids all order in 2D"** — it forbids *continuous* symmetry breaking; discrete (Ising) order is allowed (Level A; src: [D26-B100]).
20. **"QHE quantization is approximate"** — it is exact to ~$10^{-9}$ relative precision; it is a topological invariant (Level A; src: [D26-B30], [D26-B33]).
21. **"Landau theory works at criticality"** — fluctuations diverge; RG is required (Level A; src: [D26-B100], [D26-B102]).
22. **"Wilson loops are basis-independent"** — they depend on the choice of unit cell and occupied subspace; gauge-fixing matters (Level A; src: [D26-B82]).
23. **"KT transition has power-law exponents"** — it has an essential singularity; exponents are formally infinite (Level A; src: [D26-B24], [D26-B25]).
24. **"Spin-ice monopoles are Dirac monopoles"** — they are emergent quasiparticles of the Coulomb phase (Level A; src: [D26-B177], [D26-B178]).
25. **"FQHE hierarchy is the current picture"** — it has been largely superseded by composite fermions (Level A; src: [D26-B31], [D26-B36], [D26-B118]).
26. **"STM/ARPES measure quasiparticles directly"** — they measure spectral functions; extracting $Z$ requires self-energy analysis (Level B; src: [D26-B161], [D26-B162]).
27. **"Mott VRH and Efros–Shklovskii hopping are the same"** — they have different $T$-dependences ($1/4$ vs $1/2$ exponent) (Level A; src: [D26-B51]).
28. **"Superexchange $J \sim 4t^2/U$ is exact"** — it is perturbative; it fails when $U \sim t$ (Level A; src: [D26-B71]).
29. **"GL theory parameters are microscopic"** — they are phenomenological; they must be derived from BCS or experiment (Level A; src: [D26-B9], [D26-B144]).
30. **"Emergent gauge field = fundamental gauge field"** — compact vs non-compact and confined vs deconfined phases must be distinguished (Level B; src: [D26-B129], [D26-B153]).
31. **"Fractionalization occurs in band insulators"** — it requires topological order or deconfinement (Level A; src: [D26-B60], [D26-B129]).
32. **"Gapped and gapless spin liquids are the same"** — they have different entanglement and excitation spectra (Level A; src: [D26-B60], [D26-B61]).
33. **"Kondo lattice always gives heavy fermions"** — it can give antiferromagnetism if $T_{\mathrm{RKKY}} > T_K$ (Level A; src: [D26-B80]).
34. **"Stripe order and superconductivity are independent"** — they are intertwined; separating them is an open problem (Level D; src: [D26-B47]–[D26-B50]).
35. **"Pseudogap has a known explanation"** — it is one of the most debated phenomena in the field (Level D/E; src: [D26-B52]).
36. **"ν=5/2 non-Abelian state is confirmed"** — it is sample-dependent and debated (Level D; src: [D26-B42], [D26-B43]).
37. **"Weyl points can exist alone"** — they must come in pairs of opposite chirality (Nielsen–Ninomiya theorem) (Level A; src: [D26-B154]).
38. **"Skyrmions are generic to magnets"** — they require Dzyaloshinskii–Moriya interaction or frustration (Level B; src: [D26-B70]).
39. **"Excitonic insulator is confirmed"** — it is theoretically possible but experimentally unconfirmed in most candidates (Level D; src: [D26-B154]).
40. **"BCS–BEC crossover is always smooth"** — it can have quantum phase transitions for p-wave or imbalanced systems (Level C/D; src: [D26-B166]).
41. **"Spin-charge separation is exact in 2D"** — it is exact only in 1D (Luttinger liquid); in 2D it requires topological order (Level A; src: [D26-B181]).
42. **"Strange-metal linear-T is understood"** — the mechanism is debated across cuprates and heavy fermions (Level D; src: [D26-B63], [D26-B52]).
43. **"Quantum critical scaling is naive"** — dangerously irrelevant variables can invalidate simple scaling (Level B; src: [D26-B81]).
44. **"Topological protection is absolute"** — it protects against *local* perturbations preserving symmetry; it does not protect against magnetic impurities or surface reconstruction (Level A; src: [D26-B54]).
45. **"Quantum oscillation frequencies give the full Fermi surface"** — they measure extremal areas; multi-band systems require careful analysis (Level A; src: [D26-B164]).
46. **"Luttinger theorem always holds"** — it holds in Fermi liquids but fails in fractionalized phases (Level A; src: [D26-B10], [D26-B129]).
47. **"Marginal Fermi liquid is established"** — it is a phenomenological model for cuprates (Level D; src: [D26-B52]).
48. **"CDW and superconductivity are independent"** — they can coexist or compete; phase diagrams are material-specific (Level B; src: [D26-B52]).
49. **"Toric-code degeneracy is exact in real systems"** — it is exact only in the thermodynamic limit and absence of perturbations (Level A; src: [D26-B44]).
50. **"Floquet driving is harmless"** — driven systems can heat to infinite temperature unless prethermalization or MBL intervenes (Level B; src: [D26-B121]).

## Worked example — filling factor, magnetic length, and Chern number for a 2DEG

*(Real numbers; unit checks included. Evidence level: Level A for the formulas and typical values; Level C for the specific material parameters.)*

**Setup.** Consider a GaAs/AlGaAs 2DEG with electron density $n = 2.0\times10^{15}$ m⁻² in a perpendicular magnetic field $B = 10$ T. We compute (i) the filling factor $\nu$, (ii) the magnetic length $\ell_B$, and (iii) the TKNN Hall conductance for a system with Chern number $C = 1$.

**Step 1: Filling factor.** Using $\nu = nh/(eB)$:

$$\nu = \frac{(2.0\times10^{15}\ \mathrm{m^{-2}})(6.62607015\times10^{-34}\ \mathrm{J\,s})}{(1.602176634\times10^{-19}\ \mathrm{C})(10\ \mathrm{T})} = \frac{1.3252\times10^{-18}}{1.6022\times10^{-18}} \approx 0.83. \tag{W.1}$$

**Unit check:** $n$ has units m⁻², $h$ has J·s = Wb·C, $eB$ has C·T = C·Wb/m². The ratio is dimensionless. ✓. A filling factor of 0.83 places the system just below $\nu = 1$ — in the fractional quantum Hall regime if interactions dominate (Level B; typical GaAs 2DEG parameters).

**Step 2: Magnetic length.** Using $\ell_B = \sqrt{\hbar/(eB)}$:

$$\ell_B = \sqrt{\frac{1.054571817\times10^{-34}\ \mathrm{J\,s}}{(1.602176634\times10^{-19}\ \mathrm{C})(10\ \mathrm{T})}} = \sqrt{\frac{1.0546\times10^{-34}}{1.6022\times10^{-18}}} = \sqrt{6.583\times10^{-17}} = 8.11\times10^{-9}\ \mathrm{m} \approx 8.1\ \mathrm{nm}. \tag{W.2}$$

**Unit check:** $\hbar$ has J·s, $eB$ has C·T = C·Wb/m² = J·s/m²·(1/C)·C = J·s/m². The ratio has units m²; the square root gives m. ✓. At 10 T, the magnetic length is ~8 nm — comparable to the mean free path in high-mobility samples.

**Step 3: TKNN Hall conductance.** For a Chern insulator with $C = 1$:

$$\sigma_{xy} = \frac{e^2}{h} C = \frac{(1.602176634\times10^{-19}\ \mathrm{C})^2}{6.62607015\times10^{-34}\ \mathrm{J\,s}} = \frac{2.56697\times10^{-38}}{6.62607\times10^{-34}} = 3.874\times10^{-5}\ \mathrm{S} \approx 38.7\ \mu\mathrm{S}. \tag{W.3}$$

**Unit check:** $e^2/h$ has units C²/(J·s) = C²/(Wb·C) = C/Wb = A/V = S (siemens). ✓. The value $e^2/h = 3.874\times10^{-5}$ S is the von Klitzing constant — the quantum of Hall conductance, defined exactly since 2019 by the SI redefinition of $h$ and $e$ (Level A; src: [D26-B30]).

**Interpretation.** The three results illustrate the three faces of quantum Hall physics: $\nu$ is the filling factor that determines which Landau levels are occupied; $\ell_B$ is the magnetic length that sets the size of quantum-Hall quasiparticles; and $C$ is the topological invariant that quantizes the Hall conductance. The fact that $\sigma_{xy}$ is exactly $e^2/h$ — independent of material details, disorder, or interactions — is the deepest result in condensed matter physics: it is a topological invariant, not an accident (Level A; src: [D26-B30], [D26-B33]).

## Figure description — Landau-level fan diagram and the quantum Hall staircase

**Figure 3.1 (schematic).** *Landau-level fan diagram and quantum Hall staircase.* The horizontal axis is the filling factor $\nu = nh/eB$ (or equivalently $1/B$ at fixed density); the vertical axis is the Hall resistance $R_{xy}$ (or conductance $\sigma_{xy}$). *Structure:* As $B$ increases (or $\nu$ decreases), the Fermi level passes through successive Landau levels. Whenever $\nu$ is an integer (or a rational fraction in the FQHE), the Fermi level lies in a mobility gap and $R_{xy}$ is pinned to a plateau at $R_K/\nu = h/(\nu e^2)$, while $R_{xx}$ vanishes. Between plateaus, $R_{xx}$ peaks as the Fermi level crosses extended states at the Landau-level center. *Physical content:* The plateaus are the experimental signature of the TKNN invariant — each plateau corresponds to a different Chern number, and the quantization is exact because it is topological. The fan diagram also shows the spin and valley splitting of Landau levels at high field, which produces additional plateaus at odd and even filling factors. This figure is the experimental foundation for §§3.1.5, 7.5.1, and 7.5.2; the same structure underlies the quantum anomalous Hall effect in Chern insulators and the fractional quantum anomalous Hall effect in moiré materials.

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D26-Inst-03.md — Part 3 complete: §§3.1 basic quantities (quasiparticles [D26-B10], [D26-B91]; spectral function [D26-B161]; Fermi surface/Luttinger theorem [D26-B10], [D26-B79]; effective mass and Landau parameters [D26-B10], [D26-B65], [D26-B80]; order parameters [D26-B8], [D26-B114]; filling factor/magnetic length/flux quantum [D26-B30]–[D26-B34]), §§3.2 phase/transition (phase diagrams [D26-B52], [D26-B65], [D26-B86]; critical exponents [D26-B8], [D26-B100]; universality classes [D26-B100]–[D26-B103]; quantum phase transitions [D26-B81], [D26-B64], [D26-B65]; KT transition [D26-B24]–[D26-B28]), §§3.3 topological (Berry phase/Chern/Z₂/Wilson loop [D26-B82], [D26-B155]; Chern number/TKNN [D26-B33]; topological order [D26-B44], [D26-B129], [D26-B130], [D26-B153], [D26-B154]; anyons [D26-B42], [D26-B43], [D26-B57], [D26-B58], [D26-B152]; SPT [D26-B179], [D26-B37]; SET [D26-B129]; higher-order topology [D26-B127], [D26-B154] — bibliography gap noted), §§3.4 correlation/magnetism (insulator taxonomy [D26-B18], [D26-B51], [D26-B15], [D26-B29], [D26-B20]; Kondo/Doniach [D26-B17], [D26-B80], [D26-B65]; superexchange/double exchange/RKKY [D26-B71], [D26-B93], [D26-B80]; spin models [D26-B5], [D26-B4], [D26-B100]; spin liquids [D26-B60], [D26-B61], [D26-B111]; spin ice [D26-B177], [D26-B178]; stripes/nematic/CDW/SDW [D26-B47]–[D26-B50], [D26-B170]), §§3.5 transport/excitation (Drude/Boltzmann/Matthiessen [D26-B1], [D26-B73], [D26-B146]; localization/VRH [D26-B15], [D26-B29], [D26-B51]; zero/first sound [D26-B10], [D26-B91]; collective modes [D26-B172], [D26-B70], [D26-B93]; Josephson/Andreev/Majorana [D26-B13], [D26-B148], [D26-B149], [D26-B59], [D26-B150], [D26-B151]), §§3.6 terminology table (7 pairs), §§3.7 misconceptions catalog (50 items, cross-referenced to RECON §10).

**Word count:** `6,496` words in this installment (recorded by `wc -w` at time of writing; target 9,000).

**Split point (binding for Installment 04):** Part 3 is now COMPLETE. Installment 04 begins **Part 4 — Mathematical Foundations** per `plan/TOC_AND_ALLOCATION.md` (~9,000 words): §§4.1 mathematical toolkit (Hilbert space/Fock space, second quantization, Green's functions, path integrals, complex analysis), §§4.2 group theory and representation theory (point/space groups, Lie groups, representation theory, Altland–Zirnbauer), §§4.3 topology and geometry (homotopy, Chern numbers, Berry phase, Wilson loops, fiber bundles), §§4.4 statistical mechanics and field theory (partition functions, Landau mean-field, RG, ε-expansion, CFT), §§4.5 many-body mathematics (Feynman diagrams, Bethe ansatz, bosonization, DMFT, ED/DMRG/QMC/tensor networks), §§4.6 topology of quantum states (band invariants, entanglement entropy, string-net, anyon fusion/braiding), §§4.7 numerical methods landscape.

**Next installment:** `installments/PHYS-D26-Inst-04.md` — Part 4 only (~9,000 words estimated). No Part 5 material begins until Installment 05.

**Open flags carried forward:** (i) The higher-order topology subsection (§3.3.7) cites only reviews [D26-B127], [D26-B154]; a dedicated primary source (e.g., Benalcazar–Bernevig–Hughes 2017) is absent from the bibliography — flagged as a bibliography gap for Part 15. (ii) The Luttinger theorem failure in fractionalized phases is stated as Level B; a dedicated primary source for this specific claim would strengthen it. (iii) The 50-item misconceptions catalog draws on RECON §10 pitfalls plus standard textbook material; each item is tagged with evidence level inline. (iv) Bibliography citation keys are drawn exclusively from `plan/BIBLIOGRAPHY.md`; no new references introduced. (v) The terminology table (§3.6) is conceptual, not exhaustive — it is intended as a working reference, not a complete classification.
