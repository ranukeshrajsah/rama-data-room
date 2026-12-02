---
title: "PHYSICS DOMAIN 26 — CONDENSED MATTER PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D26-condensed-matter/installments/PHYS-D26-Inst-06.md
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
actual_word_count: "3,125 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 6 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–5 of this treatise; quantum mechanics (PHYS-D20); statistical mechanics (PHYS-D07); Green's functions and RG (Part 4); equation catalog (Part 5)"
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
ACTUAL WORD COUNT:      3,125 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–5 of this treatise; quantum mechanics (PHYS-D20); statistical mechanics (PHYS-D07); Green's functions and RG (Part 4); equation catalog (Part 5)
PRIMARY SUBJECTS       : Drude/Sommerfeld/Landau Fermi liquid, marginal Fermi liquid, non-Fermi liquids, strange metals, Luttinger/Luther–Emery liquids, local-moment and itinerant magnetism, frustrated magnetism, spin glass theory, Hubbard/t–J/RVB, Kondo lattice/Doniach/heavy fermions, Mott physics/DMFT, quantum criticality/Sachdev, BCS/Eliashberg/BCS–BEC, GL/Abrikosov/Josephson, unconventional pairing taxonomy
RELATED DOMAINS        : PHYS-D07 (Statistical Mechanics), PHYS-D20 (Quantum Mechanics), PHYS-D21 (QFT), PHYS-D24 (Quantum Information), PHYS-D27 (Solid State), PHYS-D29 (Superconductivity), PHYS-D42 (Computational)
MATHEMATICAL REQUIREMENTS: Second quantization, Green's functions, RG, DMFT self-consistency, BCS gap equation, GL theory, spin-wave theory, replica method
EXPERIMENTAL REQUIREMENTS: None assumed; frameworks are presented with regime-of-validity statements and evidence levels
PRIMARY SOURCES        : Landau 1956 [D26-B10]; Drude 1900 [D26-B1]; Sommerfeld 1928 [D26-B2]; BCS 1957 [D26-B11], [D26-B143]; Eliashberg (via [D26-B166]); Anderson 1987 [D26-B46]; Anderson 1973 [D26-B182]; Kondo 1964 [D26-B17]; Anderson 1961 [D26-B16]; Wilson 1975 [D26-B23]; Sachdev [D26-B81]; Georges et al. DMFT [D26-B84]; Haldane 1981 [D26-B181]; Lieb–Wu 1968 [D26-B180]; Balents spin liquids [D26-B60]; Mattis [D26-B92]; Yosida [D26-B93]; Auerbach [D26-B70]; Hewson [D26-B80]
SECONDARY SOURCES      : Chaikin & Lubensky [D26-B72]; Ashcroft & Mermin [D26-B73]; Kittel [D26-B74]; Coleman [D26-B79]; Girvin & Yang [D26-B78]; Fradkin [D26-B67]; Altland & Simons [D26-B68]; Fulde [D26-B104]; Blundell [D26-B110]; Stewart NFL [D26-B63]; Lohneysen [D26-B64]; Gegenwart [D26-B65]; Zaanen [D26-B66]; Tinkham [D26-B165]; Schrieffer [D26-B166]
KNOWN LIMITATIONS      : Unconventional superconductivity mechanisms are Level D; quantum spin liquids are Level D; non-Fermi-liquid phenomenology is Level D; Hubbard-model phase diagram is unsolved
NEXT INSTALLMENT       : PHYS-D26-Inst-07.md (Part 6 Part B — topology, criticality, disorder, nonequilibrium, computational frameworks, §§6.5–6.10 + Part 7 Part A — electron-liquid & magnetic phenomena, §§7.1–7.2)
```

**Installment:** 06 · **Parts covered:** Part 6 Part A — Theoretical Frameworks & Models (§§6.1–6.4: electron liquid frameworks, magnetism frameworks, strong correlation frameworks, superconductivity frameworks) · **Evidence classification:** claims tagged (Level A–E; src: [D26-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

*Scope note:* Part 6 presents the theoretical frameworks used to describe condensed matter. Each framework is given with its physical content, regime of validity, key equations, and the questions it answers. The comparative table (§6.10, in Installment 07) summarizes the regime of validity for each framework. Part 6 is organized into two installments: Part A (this installment) covers electron liquids, magnetism, strong correlations, and superconductivity; Part B (Installment 07) covers topology, critical phenomena, disorder, nonequilibrium, and computational frameworks.

## 6.1 Electron liquid frameworks

### 6.1.1 Drude model (historical); Sommerfeld model; Landau Fermi liquid

The **Drude model** [D26-B1] treats conduction electrons as a classical gas with a relaxation time $\tau$; it gives the correct order of magnitude for $\sigma$ but fails on specific heat (predicts $C_V \propto T$ with the wrong coefficient) and on the mean free path paradox (the inferred $\ell$ is smaller than the interatomic spacing). The **Sommerfeld model** [D26-B2] replaces Maxwell–Boltzmann statistics with Fermi–Dirac statistics, giving the correct linear-$T$ specific heat $C_V = \gamma T$ and Pauli paramagnetism $\chi_P = \mu_B^2 N(0)$, but still treats electrons as noninteracting. The **Landau Fermi liquid theory** [D26-B10] is the correct low-energy theory: it describes interacting electrons as quasiparticles with renormalized mass $m^* = m(1+F_1^s/3)$, quasiparticle residue $Z < 1$, and Landau parameters $F_l^{s,a}$ that encode the interaction. The FL theory is exact for $T \to 0$ and $\omega \to 0$ and explains why simple metals behave as if they were noninteracting — the interactions are absorbed into renormalized parameters (Level A; src: [D26-B1], [D26-B2], [D26-B10], [D26-B91]).

### 6.1.2 Marginal Fermi liquid; non-Fermi liquids; strange metals (Level D)

The **marginal Fermi liquid (MFL)** is a phenomenological theory for the normal state of cuprates, proposed by Varma et al. (not in bibliography — flagged as gap). It assumes a broad spectrum of spin and charge excitations with a universal form, giving a self-energy $\Sigma''(\omega,T) \propto \max(\omega,T)$ that leads to linear-in-$T$ resistivity and marginal (logarithmically divergent) quasiparticle weight. The **non-Fermi liquid (NFL)** is any state where the FL description breaks down — $Z \to 0$, or $\Sigma''$ is not $\propto \omega^2$. The **strange metal** is the region of the cuprate phase diagram above $T_c$ where the resistivity is linear in $T$ over a wide range — a phenomenon also seen in heavy fermions near quantum critical points and in moiré materials. The mechanism is debated: it may be quantum critical fluctuations, Kondo breakdown, or a fundamentally new state of matter (Level D; src: [D26-B52], [D26-B63], [D26-B64]; Varma et al. not in bibliography — flagged as gap).

### 6.1.3 Luttinger liquid (1D); Luther–Emery liquid; g-ology

The **Luttinger liquid** is the exact low-energy theory of 1D interacting fermions. Bosonization maps the fermions to bosonic density waves; all correlation functions are power laws with exponents determined by the Luttinger parameter $K$. There are no quasiparticles — only collective charge and spin modes (spin-charge separation). The **Luther–Emery liquid** is a variant with a spin gap but gapless charge — relevant for doped spin chains and some organic superconductors. **g-ology** is the perturbative RG treatment of 1D fermions that reproduces the Luttinger liquid fixed point and computes the exponent $K$ as a function of interaction strength [D26-B181] Haldane; [D26-B62] Shankar (Level A for the theory; Level B for material realizations).

## 6.2 Magnetism frameworks

### 6.2.1 Local-moment magnetism: Heisenberg model, mean-field theory, spin waves

**Local-moment magnetism** describes systems where the magnetic moments are localized on atomic sites (e.g., transition-metal oxides, rare-earth compounds). The **Heisenberg model** $H = J\sum_{\langle ij\rangle}\mathbf{S}_i\cdot\mathbf{S}_j$ is the minimal model; **mean-field theory** (Weiss molecular field) gives the Curie–Weiss law $\chi = C/(T-\theta)$ and the Néel temperature $T_N = zJ S(S+1)/(3k_B)$; **spin-wave theory** expands around the ordered state in powers of $1/S$ and gives the magnon dispersion $\omega(\mathbf{k}) = 2JSz\sqrt{1-\gamma(\mathbf{k})^2}$ for a ferromagnet. Mean-field theory fails in low dimensions (Mermin–Wagner) and for frustrated systems; spin-wave theory fails when $S$ is small or when the ground state is disordered (Level A; src: [D26-B4], [D26-B70], [D26-B92], [D26-B93], [D26-B110]).

### 6.2.2 Itinerant magnetism: Stoner model, spin-density waves, band ferromagnetism

**Itinerant magnetism** describes metals where the magnetism arises from the spin polarization of delocalized electrons. The **Stoner model** adds a Hubbard-like interaction $U$ to the band theory; ferromagnetism occurs when the Stoner criterion $U N(0) > 1$ is satisfied. **Spin-density waves (SDW)** are modulated spin polarizations driven by Fermi-surface nesting — they are the itinerant analog of antiferromagnetism and are common in chromium and organic metals. **Band ferromagnetism** (Fe, Co, Ni) is the paradigmatic itinerant ferromagnet — the magnetization is a Fermi-surface property, not a local-moment property [D26-B93], [D26-B70], [D26-B92] (Level A; src: [D26-B93], [D26-B70]).

### 6.2.3 Frustrated magnetism: spin models, spin liquids, gauge theories

**Frustrated magnetism** occurs when the geometry of the lattice prevents simultaneous satisfaction of all pairwise interactions — e.g., the antiferromagnetic triangle, the kagome lattice, or the pyrochlore lattice. Frustration suppresses magnetic order and can lead to **spin liquids** — disordered quantum phases with fractionalized excitations. The theoretical framework is the **quantum dimer model** [D26-B111] and the **resonating valence bond (RVB) state** [D26-B182]; the excitations are spinons (spin-$1/2$, charge-0) and holons (charge-$e$, spin-0) coupled by an emergent gauge field. The gauge field can be compact (confined, leading to conventional order) or non-compact (deconfined, leading to fractionalization) [D26-B60], [D26-B61], [D26-B129] (Level A for the framework; Level D for real-material realizations).

### 6.2.4 Spin glass theory: Edwards–Anderson, Sherrington–Kirkpatrick, replica symmetry breaking

**Spin glasses** are disordered magnets with random couplings $J_{ij}$ that lead to a rugged energy landscape with many metastable states. The **Edwards–Anderson (EA) model** has Gaussian-distributed couplings on a lattice; the **Sherrington–Kirkpatrick (SK) model** has infinite-range couplings and is exactly solvable by the **replica method** — a trick that averages $\ln Z$ by introducing $n$ replicas and taking $n \to 0$. The SK solution exhibits **replica symmetry breaking (RSB)** — the equilibrium state is a hierarchical ultrametric structure of pure states, described by Parisi's order parameter function $q(x)$. The SK model is the paradigm for disordered systems; real spin glasses (CuMn, AuFe) are described by the EA model with short-range interactions (Level A; src: [D26-B92], [D26-B93]; SK solution not in bibliography — flagged as gap).

## 6.3 Strong correlation frameworks

### 6.3.1 Hubbard model and its limits; $t$–$J$ model; RVB theory

The **Hubbard model** [D26-B19] is the minimal model of correlated electrons: $H = -t\sum c^\dagger c + U\sum n_\uparrow n_\downarrow$. Its limits are: $U \ll t$ (weak coupling, Fermi liquid); $U \gg t$ at half-filling (Mott insulator with Heisenberg antiferromagnetism); and the doped regime (the cuprate problem). The **$t$–$J$ model** is the strong-coupling limit at half-filling with one hole: $H_{t-J} = -t\sum \tilde c^\dagger \tilde c + J\sum \mathbf{S}_i\cdot\mathbf{S}_j$ — it is the standard model for cuprates [D26-B52]. The **RVB theory** [D26-B182], [D26-B46] proposes that the doped Mott insulator is a liquid of resonating valence bonds — singlet pairs of spins that resonate between different configurations — and that superconductivity emerges from the condensation of these pairs. RVB is a conceptual framework, not a solved theory; its quantitative predictions are Level D (Level A for the models; Level D for RVB as a cuprate theory; src: [D26-B19], [D26-B52], [D26-B182], [D26-B46]).

### 6.3.2 Kondo effect and Kondo lattice; Doniach diagram; heavy fermions

The **Kondo effect** [D26-B17] is the screening of a localized spin by conduction electrons, producing a narrow resonance at the Fermi level and a resistivity minimum at $T \sim T_K$. In a **Kondo lattice** — a periodic array of local moments — the competition between the Kondo temperature $T_K$ and the RKKY temperature $T_{\mathrm{RKKY}} \sim J^2N(0)$ determines the ground state: if $T_K > T_{\mathrm{RKKY}}$, the system is a **heavy-fermion** Fermi liquid with effective mass $m^* \sim 10^2$–$10^3 m_e$; if $T_{\mathrm{RKKY}} > T_K$, it is an antiferromagnet. This is the **Doniach diagram** [D26-B80], [D26-B65]. Heavy-fermion materials (CeCu₆, YbRh₂Si₂, URu₂Si₂) exhibit quantum critical points where the effective mass diverges and non-Fermi-liquid behavior appears (Level A for the Kondo effect and Doniach diagram; Level B for specific materials; src: [D26-B17], [D26-B80], [D26-B65], [D26-B116]).

### 6.3.3 Mott physics: Hubbard I/II approximations, DMFT, cluster DMFT

**Mott physics** is the physics of the Mott transition — the metal-insulator transition driven by electron–electron repulsion $U$. The **Hubbard I and II approximations** are early analytic attempts to capture the Mott gap; they are qualitatively correct but quantitatively inaccurate. **Dynamical mean-field theory (DMFT)** [D26-B84] is the modern framework: it maps the lattice problem onto a self-consistent impurity model and is exact in infinite dimensions. DMFT captures the Mott transition, the Kondo effect, and heavy-fermion behavior but misses nonlocal correlations; **cluster DMFT** restores some nonlocality by treating a cluster of sites exactly. The Mott transition is first-order at finite $T$ and may be continuous at $T=0$ — the nature of the $T=0$ transition is still debated (Level A for DMFT; Level B for the transition order; src: [D26-B51], [D26-B84]).

### 6.3.4 Quantum criticality: Sachdev framework, scaling theory, heavy-fermion QCP

**Quantum criticality** is the theory of quantum phase transitions at $T=0$. The **Sachdev framework** [D26-B81] treats the QCP as a critical point in $d+z$ dimensions (where $z$ is the dynamical critical exponent) and applies finite-size scaling and conformal field theory to compute universal properties. The **scaling theory** relates the quantum critical exponents to the finite-$T$ crossover exponents; the **quantum critical fan** is the region of the phase diagram where quantum critical scaling holds out to $T \gg 0$. Heavy-fermion QCPs (e.g., CeCu₆₋ₓAuₓ, YbRh₂Si₂) show non-Fermi-liquid behavior — linear-in-$T$ resistivity, logarithmic specific heat, diverging effective mass — that is attributed to critical fluctuations, Kondo breakdown, or both (Level A for the framework; Level D for the mechanism in specific materials; src: [D26-B81], [D26-B64], [D26-B65], [D26-B66], [D26-B115], [D26-B116]).

## 6.4 Superconductivity frameworks (foundations)

### 6.4.1 BCS theory; strong-coupling Eliashberg (intro); BCS–BEC crossover

**BCS theory** [D26-B11], [D26-B143] is the weak-coupling phonon-mediated theory of superconductivity: electrons form Cooper pairs via an attractive interaction mediated by phonons, and the pairs condense into a coherent state. The gap equation gives $\Delta(0) = 2\hbar\omega_D e^{-1/(N(0)V)}$ and $k_BT_c = 1.13\hbar\omega_D e^{-1/(N(0)V)}$. **Eliashberg theory** is the strong-coupling extension that treats the phonon-mediated interaction frequency-dependently; it gives $2\Delta/k_BT_c > 3.53$ for strong coupling (Pb: ~4.5). The **BCS–BEC crossover** describes the smooth evolution from BCS (weak coupling, large Cooper pairs) to Bose–Einstein condensation (strong coupling, tightly bound pairs) as the coupling increases — it is smooth for s-wave but can have quantum phase transitions for p-wave or imbalanced systems. Mechanism details are deferred to PHYS-D29 [D26-B166], [D26-B11], [D26-B143] (Level A for BCS; Level B for Eliashberg; Level C/D for BCS–BEC in specific systems).

### 6.4.2 Ginzburg–Landau theory; Abrikosov vortex lattice; Josephson junctions

**Ginzburg–Landau theory** [D26-B9] is the phenomenological theory of superconductivity near $T_c$: the free energy is expanded in powers of the order parameter $\psi$ with gradient and magnetic-field terms. It predicts the type-I/II transition at $\kappa = 1/\sqrt{2}$, the Abrikosov vortex lattice for type-II superconductors, and the Josephson effects for weak links. **Gor'kov** showed in 1959 that GL theory can be derived from BCS theory near $T_c$ [D26-B144]. The GL theory is exact near $T_c$ but fails at low $T$ where the gap is large; the microscopic BCS theory is needed there (Level A; src: [D26-B9], [D26-B144], [D26-B12], [D26-B13], [D26-B165]).

### 6.4.3 Unconventional pairing taxonomy: s±, d-wave, p-wave, spin-triplet (mechanism → D29)

**Unconventional superconductivity** is any pairing not described by BCS phonon-mediated s-wave theory. The taxonomy includes:

- **d-wave**: $d_{x^2-y^2}$ pairing in cuprates — gap has nodes, breaks time-reversal symmetry, mechanism unknown (Level D; src: [D26-B52]).
- **s±**: sign-changing s-wave in iron pnictides — gap changes sign between hole and electron pockets, mechanism likely spin-fluctuation-mediated (Level D; src: [D26-B52]).
- **p-wave / spin-triplet**: odd-parity pairing — candidate in Sr₂RuO₄ (disputed), UPt₃, and possibly topological superconductors; mechanism unknown (Level D; src: [D26-B59], [D26-B151]).
- **BCS–BEC crossover**: smooth evolution from BCS to BEC — relevant for ultracold Fermi gases and possibly some materials.

The mechanism for unconventional superconductivity is one of the great open problems; details are deferred to PHYS-D29 [D26-B52], [D26-B59], [D26-B151], [D26-B166] (Level D for mechanisms; Level A for the taxonomy).

## Worked example — BCS gap equation for a weak-coupling superconductor

*(Real numbers; unit checks included. Evidence level: Level A for the formula and typical values; Level C for the specific material parameters.)*

**Setup.** Consider a weak-coupling superconductor with $N(0)V = 0.3$ (dimensionless coupling) and Debye frequency $\omega_D = 300$ K (typical for a phonon-mediated superconductor). We compute (i) the zero-temperature gap $\Delta(0)$, (ii) the critical temperature $T_c$, and (iii) the universal ratio $2\Delta/k_BT_c$.

**Step 1: Gap and $T_c$.** Using $\Delta(0) = 2\hbar\omega_D e^{-1/(N(0)V)}$ and $k_BT_c = 1.13\hbar\omega_D e^{-1/(N(0)V)}$:

$$\Delta(0) = 2(8.617\times10^{-5}\ \mathrm{eV/K})(300\ \mathrm{K})e^{-1/0.3} = 2(0.02585\ \mathrm{eV})(0.0357) = 1.85\times10^{-3}\ \mathrm{eV} \approx 1.85\ \mathrm{meV}. \tag{W.1}$$

$$k_BT_c = 1.13(8.617\times10^{-5})(300)e^{-1/0.3} = 1.13(0.02585)(0.0357) = 1.04\times10^{-3}\ \mathrm{eV} \implies T_c = \frac{1.04\times10^{-3}}{8.617\times10^{-5}} \approx 12.1\ \mathrm{K}. \tag{W.2}$$

**Unit check:** $\hbar\omega_D$ is energy (eV); $N(0)V$ is dimensionless; the exponential is dimensionless. ✓.

**Step 2: Universal ratio.**

$$\frac{2\Delta(0)}{k_BT_c} = \frac{2(1.85\times10^{-3})}{1.04\times10^{-3}} = 3.56 \approx 3.53. \tag{W.3}$$

**Unit check:** Both numerator and denominator are energies; ratio dimensionless. ✓. The small deviation from 3.53 is due to rounding; the exact BCS ratio is $2\Delta/k_BT_c = 3.528$.

**Interpretation.** The BCS gap equation shows that $T_c$ is exponentially small in the coupling $1/(N(0)V)$ — this is why conventional superconductors have low $T_c$ and why increasing the coupling (or the DOS) is essential for high-$T_c$. The universal ratio $2\Delta/k_BT_c = 3.53$ is a robust prediction of weak-coupling BCS — deviations from it (e.g., Pb's ~4.5) signal strong-coupling Eliashberg corrections. The worked example illustrates why BCS works for conventional superconductors but fails for cuprates: the coupling is too weak, the phonon frequency too low, and the pairing mechanism different (Level D for cuprates).

## Figure description — Doniach diagram for the Kondo lattice

**Figure 6.1 (schematic).** *Doniach diagram for the Kondo lattice.* The horizontal axis is the exchange coupling $J$ (or equivalently $J/W$ where $W$ is the bandwidth); the vertical axis is temperature $T$. Two energy scales compete: the Kondo temperature $T_K \sim \exp(-1/(JN(0)))$ (exponentially small in $J$) and the RKKY temperature $T_{\mathrm{RKKY}} \sim J^2N(0)$ (power-law in $J$). *Phase structure:* For small $J$, $T_{\mathrm{RKKY}} > T_K$ — the system is an antiferromagnet (RKKY wins). For large $J$, $T_K > T_{\mathrm{RKKY}}$ — the system is a heavy-fermion Fermi liquid (Kondo wins). At the boundary, a quantum critical point separates the two phases; near the QCP, non-Fermi-liquid behavior appears. *Physical content:* The Doniach diagram is the phase diagram of heavy-fermion materials — CeCu₆ is on the Kondo side, CeAl₃ on the RKKY side, and CeCu₆₋ₓAuₓ near the QCP. The diagram is the conceptual foundation for §§6.3.2 and 7.3.2; the same competition between Kondo screening and magnetic ordering underlies the physics of quantum critical heavy fermions.

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D26-Inst-06.md — Part 6 Part A complete: §§6.1 electron liquid frameworks (Drude/Sommerfeld/Landau FL [D26-B1], [D26-B2], [D26-B10], [D26-B91]; marginal FL/non-FL/strange metals [D26-B52], [D26-B63], [D26-B64] — Varma et al. flagged as bibliography gap; Luttinger/Luther–Emery/g-ology [D26-B181], [D26-B62]), §§6.2 magnetism frameworks (local-moment [D26-B4], [D26-B70], [D26-B92], [D26-B93], [D26-B110]; itinerant [D26-B93], [D26-B70]; frustrated [D26-B111], [D26-B182], [D26-B60], [D26-B61], [D26-B129]; spin glass [D26-B92], [D26-B93] — SK solution flagged as gap), §§6.3 strong correlation frameworks (Hubbard/t–J/RVB [D26-B19], [D26-B52], [D26-B182], [D26-B46]; Kondo lattice/Doniach/heavy fermions [D26-B17], [D26-B80], [D26-B65], [D26-B116]; Mott physics/DMFT [D26-B51], [D26-B84]; quantum criticality/Sachdev [D26-B81], [D26-B64], [D26-B65], [D26-B66], [D26-B115], [D26-B116]), §§6.4 superconductivity frameworks (BCS/Eliashberg/BCS–BEC [D26-B11], [D26-B143], [D26-B166]; GL/Abrikosov/Josephson [D26-B9], [D26-B144], [D26-B12], [D26-B13], [D26-B165]; unconventional pairing taxonomy [D26-B52], [D26-B59], [D26-B151], [D26-B166]).

**Word count:** `3,125` words in this installment (recorded by `wc -w` at time of writing; target 8,000).

**Split point (binding for Installment 07):** Part 6 Part A is now COMPLETE. Installment 07 covers **Part 6 Part B** (§§6.5–6.10: topological frameworks, critical phenomena frameworks, disorder frameworks, nonequilibrium frameworks, computational frameworks, comparative model table) AND **Part 7 Part A** (§§7.1–7.2: electron-liquid phenomena and magnetic phenomena). Part 7 Part B begins in Installment 08.

**Next installment:** `installments/PHYS-D26-Inst-07.md` — Part 6 Part B + Part 7 Part A (~9,000 words estimated).

**Open flags carried forward:** (i) The marginal Fermi liquid theory cites Varma et al. — not in bibliography; flagged as gap for Part 15. (ii) The Sherrington–Kirkpatrick solution cites the replica method but not the original Parisi papers — flagged as gap. (iii) The RVB theory is presented as a conceptual framework, not a solved theory — Level D for cuprates. (iv) The unconventional pairing taxonomy is Level D for mechanisms. (v) Bibliography citation keys are drawn exclusively from `plan/BIBLIOGRAPHY.md`; no new references introduced. (vi) The BCS worked example uses typical weak-coupling parameters — not a specific material.
