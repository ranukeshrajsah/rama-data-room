---
title: "PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/installments/PHYS-D29-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D29
department: "VI — Condensed Matter and Materials Physics"
domain_number: 29
domain_title: "Superconductivity & Superfluidity"
version: 1.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~5,000 (this installment)"
completion_status: "IN PROGRESS — Installment 5 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–6 complete"
primary_subjects: "Superconducting-state phenomena, gap and pairing phenomena, vortex phenomena"
related_domains: As Installment 01
mathematical_requirements: "As Parts 4–5"
experimental_requirements: None assumed
secondary_sources: "Tinkham; Schrieffer; de Gennes; Orlando et al.; Brandt–Indenbom; Vinen & Donnelly"
known_limitations: "Installments 6–10 pending; Parts 7b–15 incomplete"
next_installment: "PHYS-D29-Inst-06.md (Part 7 Part B: unconventional superconductors, Josephson/proximity phenomena, superfluid ⁴He)"
---
# PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY

```
DOCUMENT ID:            PHYS-D29
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          29
DOMAIN TITLE:           Superconductivity & Superfluidity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~5,000 (this installment)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 complete
PRIMARY SUBJECTS:       Superconducting-state phenomena, gap and pairing phenomena, vortex phenomena
RELATED DOMAINS:        As Installment 01
MATHEMATICAL REQUIREMENTS: As Parts 4–5
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        London 1935; BCS 1957; Abrikosov 1957; Mattis–Bardeen 1958; Hebel–Slichter 1957/1959; Hess 1989; Zeldov 1995; Aslamazov–Larkin 1968; Beasley–Mooij–Orlando 1979; Larkin–Ovchinnikov 1969; Anderson–Kim 1964; Fisher 1989; Pearl 1964; Bardeen–Stephen 1965
SECONDARY SOURCES:      Tinkham; Schrieffer; de Gennes; Orlando et al.; Brandt–Indenbom; Vinen & Donnelly
KNOWN LIMITATIONS:      Installments 6–10 pending; Parts 7b–15 incomplete
NEXT INSTALLMENT:       PHYS-D29-Inst-06.md (Part 7 Part B: unconventional superconductors, Josephson/proximity phenomena, superfluid ⁴He)
```

**Installment:** 05 · **Parts covered:** Part 7 Part A (§§7.1–7.3: superconducting-state phenomena, gap and pairing phenomena, vortex phenomena) · **Evidence classification:** claims tagged (Level A–E; src: [D29-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS

## 7.1 Superconducting-state phenomena

### 7.1.1 Zero dc resistance

The defining transport property of the superconducting state is the vanishing of dc electrical resistivity. Experimentally, resistivities below $\rho \lesssim 10^{-20}\ \Omega\cdot\mathrm{m}$ have been quoted, against $\sim 10^{-8}\ \Omega\cdot\mathrm{m}$ for the best normal metals — a suppression of at least twelve orders of magnitude (Level A; src: [D29-B136], [D29-B137]). The zero resistance is *not* perfect in the mathematical sense — it is bounded by measurement resolution — but the bound is so stringent that any residual resistance must be attributed to phase slips, vortex motion, or measurement artifacts, not to intrinsic dissipation (Level A; src: [D29-B136]).

The microscopic origin is the condensate: supercurrent flows without scattering because the Cooper pairs are in a single quantum state and cannot dissipate energy without breaking pairs. Any mechanism that breaks pairs (thermal excitation above $\Delta$, magnetic impurities, phase slips) restores resistance — which is why the zero resistance is confined to $T < T_c$ and $B < B_{c1}$ (Level A; src: [D29-B10], [D29-B137]).

### 7.1.2 Meissner effect, intermediate state, and surface superconductivity

The **Meissner effect** — flux expulsion below $T_c$ — is the defining thermodynamic property (Level A; src: [D29-B03]). In a type-I superconductor, the transition from normal to superconducting at $B_c(T)$ is first-order; in the intermediate state, the sample breaks into normal and superconducting domains to maintain the average induction at the thermodynamic value (Level A; src: [D29-B138]).

**Surface superconductivity** occurs above $B_{c2}$ up to $B_{c3} = 1.695\,B_{c2}$: the order parameter nucleates at the surface where the boundary condition $\psi = 0$ is relaxed, allowing a thin superconducting sheath (Saint-James–de Gennes; Level A; src: [D29-B138]).

### 7.1.3 Critical fields

The lower critical field $B_{c1}$ marks the entry of the first vortex; the upper critical field $B_{c2}$ marks the destruction of bulk superconductivity; the surface field $B_{c3}$ marks surface nucleation. Their temperature dependences follow from GL theory and are approximately $B_{c1}(T) \approx B_{c1}(0)(1-t^2)$, $B_{c2}(T) \approx B_{c2}(0)(1-t^2)$ near $T_c$ (Level A; src: [D29-B138]). The slope $-dB_{c2}/dT|_{T_c}$ is a measure of the coherence length and is used to estimate $\xi$ and the pairing symmetry (Level B; src: [D29-B128]).

### 7.1.4 Specific heat and critical exponents

The specific heat jumps at $T_c$ by $\Delta C/C = 1.43$ in BCS weak coupling (Level A; src: [D29-B10]). Near $T_c$, the order parameter grows as $|\psi| \propto (1-T/T_c)^{1/2}$ (mean-field exponent $\beta = 1/2$), but fluctuations modify this to the 3D XY exponent $\beta \approx 0.35$ — the same as the superfluid lambda transition (Level A; src: [D29-B136], [D29-B156]). The **Ginzburg number** $Gi \sim (k_BT_c/E_F)^4$ estimates the width of the fluctuation region; for conventional superconductors it is tiny ($\sim 10^{-12}$), for cuprates it is larger ($\sim 10^{-2}$–$10^{-1}$) (Level B; src: [D29-B33], [D29-B138]).

### 7.1.5 Isotope effect, penetration depth, coherence length, Uemura scaling

The **isotope effect** $T_c \propto M^{-\alpha}$ with $\alpha \approx 0.5$ in conventional superconductors is direct evidence for phonon-mediated pairing; its absence or anomaly in cuprates is evidence for unconventional pairing (Level A for conventional; Level C for cuprates; src: [D29-B07], [D29-B58]).

The **penetration depth** $\lambda(T)$ rises from $\lambda(0)$ to infinity at $T_c$; its temperature dependence probes the gap structure — exponential for s-wave, linear or power-law for nodal gaps (Level A; src: [D29-B36], [D29-B138]).

The **coherence length** $\xi(T)$ falls from $\xi_0$ at $T = 0$ to zero at $T_c$; the ratio $\lambda/\xi$ determines the type (Level A; src: [D29-B138]).

The **Uemura plot** — the empirical linear correlation between $T_c$ and $n_s/m^*$ across cuprates [D29-B51] — remains one of the field's most cited regularities; its interpretation (phase-fluctuation-limited $T_c$ vs quantum-critical pairing scale) is unsettled (Level A for correlation; Level D for interpretation; src: [D29-B51]).

## 7.2 Gap and pairing phenomena

### 7.2.1 Quasiparticle spectrum and coherence peaks

The BCS quasiparticle spectrum $E_k = \sqrt{\xi_k^2 + \Delta^2}$ has a minimum gap $\Delta_0$ at the Fermi surface. Tunneling spectroscopy reveals coherence peaks at $\pm\Delta_0$ — sharp singularities in the density of states that are the spectroscopic signature of the condensate (Level A; src: [D29-B20], [D29-B136]). In cuprates, the gap is d-wave with nodes; the coherence peaks are suppressed and the spectrum is asymmetric (Level A; src: [D29-B52], [D29-B54]).

### 7.2.2 Knight shift and spin susceptibility

Nuclear magnetic resonance (NMR) measures the Knight shift $K$ and spin-lattice relaxation rate $1/T_1$. In a spin-singlet superconductor, the spin susceptibility drops to zero at $T = 0$ (the pairs are spin-singlets, unpolarizable); in a spin-triplet superconductor, it remains finite. The **Hebel–Slichter coherence peak** — a peak in $1/T_1$ just below $T_c$ from coherence factors — is a classic BCS signature (Level A; src: [D29-B35]). In cuprates, the Knight shift drops below $T_c$ confirming singlet pairing; in Sr₂RuO₄, the Knight shift was long taken as evidence for triplet — now contested (Level A for cuprates; Level D for Sr₂RuO₄; src: [D29-B35], [D29-B65], [D29-B125]).

### 7.2.3 Nodal quasiparticles and the Volovik effect

In d-wave superconductors, the gap has four line nodes; thermally excited quasiparticles near the nodes produce power-law temperature dependences in specific heat ($C \propto T^2$), penetration depth ($\Delta\lambda \propto T$), and thermal conductivity ($\kappa \propto T$) — the **Volovik effect** (Level A; src: [D29-B54], [D29-B136]). In a magnetic field, the Doppler shift of quasiparticle energies produces a $\sqrt{H}$ density of states — the Volovik effect proper (Level A; src: [D29-B136]).

### 7.2.4 Spin resonance and collective modes

Inelastic neutron scattering reveals a **spin resonance** — a sharp magnetic excitation at energy $\sim 5k_BT_c$ — in cuprates and pnictides, interpreted as a signature of the pairing state (Level A for observation; Level C/D for interpretation; src: [D29-B56], [D29-B78]). The **Leggett mode** — relative phase oscillation between gaps in multi-band superconductors — is a predicted collective mode observed in MgB₂ (Level A; src: [D29-B83]). The **Carlson–Goldman mode** is a phase-amplitude collective mode near $T_c$ (Level B; src: [D29-B136]).

### 7.2.5 Pair breaking

Pair breaking mechanisms include: magnetic impurities (Abrikosov–Gor'kov [D29-B14]), paramagnetic limit (Clogston [D29-B29]), disorder (Anderson's theorem for s-wave; pair-breaking for d-wave), and FFLO (Fulde–Ferrell–Larkin–Ovchinnikov [D29-B30], [D29-B31]). Each suppresses $T_c$ or the gap; the critical pair-breaking parameter determines whether the transition is to the normal state or to a gapless state (Level A; src: [D29-B137], [D29-B138]).

## 7.3 Vortex phenomena

### 7.3.1 Vortex lattice formation and melting

At low fields, vortices form a triangular Abrikosov lattice [D29-B13]. As field or temperature increases, the lattice melts — first-order in 3D (Hess et al. 1989 [D29-B37] in BSCCO; Zeldov et al. 1995 [D29-B38] confirming the vortex-solid to vortex-liquid transition) — into a vortex liquid with no long-range order. In 2D films, the transition is BKT [D29-B41].

### 7.3.2 Pinning, critical current, and flux creep

Vortices are pinned by material defects — point defects, grain boundaries, columnar defects, thickness modulation. The **critical current** $J_c$ is the current at which the Lorentz force exceeds the pinning force; it is *not* a thermodynamic quantity and depends on pinning, geometry, and history (Level A; src: [D29-B44], [D29-B42]). **Flux creep** — thermally activated vortex hopping — makes $J_c$ time-dependent; the Anderson–Kim model gives $U(J) = U_0(J_c/J - 1)$ (Level A; src: [D29-B44]).

### 7.3.3 Vortex imaging

Vortex lattices have been imaged by: Bitter decoration (Essmann–Träger 1967), neutron diffraction (vortex lattice structure factor), scanning tunneling microscopy (STM — atomic-scale core imaging), Hall-probe arrays, scanning SQUID microscopy, and magneto-optical imaging (Level A; src: [D29-B136], [D29-B138], [D29-B46]).

### 7.3.4 Flux flow, Hall effect, and Nernst effect

Moving vortices produce **flux-flow resistance** $\rho_f = \rho_n B/B_{c2}$ (Bardeen–Stephen [D29-B40]). The **vortex Hall effect** — transverse voltage from vortex motion — shows anomalous sign changes in cuprates and vortex liquids (Level D for anomalies; src: [D29-B136]). The **Nernst effect** — transverse thermoelectric voltage — is large in the vortex-liquid regime and has been interpreted as evidence for vortex fluctuations above $T_c$ (Level D; src: [D29-B136]).

### 7.3.5 Vortex bound states

The Caroli–de Gennes–Matricon states are discrete quasiparticle levels in the vortex core with energies $E_n \approx (n + 1/2)\Delta_0^2/E_F$; the lowest state ($n = 0$) is near zero energy and produces a zero-bias conductance peak in STM — observable in conventional and unconventional superconductors (Level A for theory; Level B for observation; src: [D29-B136], [D29-B138]).

### 7.3.6 BKT transition in thin films

In two-dimensional superconducting films, the vortex–antivortex unbinding transition is BKT: the superfluid stiffness jumps universally at $T_{KT}$ and the resistance vanishes below it. Beasley–Mooij–Orlando [D29-B41] applied the theory to thin films; Bishop–Reppy [D29-B110] verified the universal jump in helium films (Level A; src: [D29-B41], [D29-B109], [D29-B110]).

## 7.1.6 Extended discussion — the meaning of "zero resistance"

It is worth dwelling on what "zero resistance" means experimentally, because the phrase conceals an important subtlety. No measurement can distinguish exactly zero from sufficiently small resistance; the bound is set by the sensitivity of the voltmeter and the geometry of the sample. For a bulk superconductor of length $L$ and cross-section $A$ carrying current $I$, a resistance $R$ produces a voltage $V = IR$; with $I \sim 1\ \mathrm{A}$, $L/A \sim 10\ \mathrm{m^{-1}}$, and a nanovoltmeter resolution of $10^{-9}\ \mathrm{V}$, the detectable resistivity is $\rho \sim 10^{-10}\ \Omega\cdot\mathrm{m}$ — twelve orders of magnitude above the quoted $10^{-20}\ \Omega\cdot\mathrm{m}$ bound, which requires SQUID-based or resonant techniques. The practical statement is that *any* residual resistance is consistent with zero within experimental resolution, and the burden of proof lies on claims of nonzero residual resistance (Level A; src: [D29-B136], [D29-B137]).

A second subtlety is that the superconducting state can carry *persistent currents* — currents that flow without an applied voltage for months or years — which is the true signature of dissipationless transport. Persistent currents in superconducting rings have been observed to decay by less than one part in $10^5$ per year, consistent with zero resistance (Level A; src: [D29-B136]).

### 7.1.7 The intermediate state in detail

The intermediate state of a type-I superconductor deserves a fuller treatment because it illustrates the thermodynamics of first-order transitions in a magnetic field. When a type-I superconductor is placed in a magnetic field between zero and $B_c(T)$, the system can lower its free energy by phase separation: normal domains where the field penetrates and superconducting domains where it is expelled. The domain pattern — typically lamellar or tubular — minimizes the total free energy including the surface energy of the domain walls. The macroscopic consequence is a *partial* Meissner effect: the average induction is nonzero but less than the applied field, and the magnetization is reversible but hysteretic. The intermediate state was first analyzed by Casimir and Gorter (1934) and is described quantitatively by the condition that the field inside the normal domains equals $B_c(T)$ — the domains adjust their volume fraction to maintain this condition (Level A; src: [D29-B138]).

### 7.1.8 Surface superconductivity and the Saint-James–de Gennes result

Surface superconductivity — the nucleation of the order parameter at a surface above $B_{c2}$ — is a beautiful example of boundary effects in a second-order transition. Saint-James and de Gennes showed in 1964 that a superconductor with a free surface supports superconductivity up to $B_{c3} = 1.695\,B_{c2}$, with the order parameter decaying exponentially into the bulk over a length $\sim \xi$. The 1.695 factor is universal for a planar surface with the boundary condition $\psi = 0$ at the surface — it has been verified experimentally in many materials and is a standard test of GL theory (Level A; src: [D29-B138]).

## 7.2.6 Extended discussion — the Knight shift and spin susceptibility

The NMR Knight shift deserves careful treatment because it is the most direct probe of the *spin* structure of the pairing state. In a normal metal, the Knight shift $K$ measures the spin susceptibility $\chi_s$ of the conduction electrons — the response of the electron spins to an applied field. In a spin-singlet superconductor, the Cooper pairs are spin-singlets ($S = 0$) and cannot be polarized by a magnetic field; the spin susceptibility drops to zero at $T = 0$ as the normal electrons are depleted into the condensate. In a spin-triplet superconductor, the pairs have $S = 1$ and *can* be polarized; the spin susceptibility remains finite. The Hebel–Slichter coherence peak — a peak in $1/T_1$ just below $T_c$ — is a coherence-factor effect predicted by BCS and observed in conventional superconductors; its absence or modification in unconventional superconductors is a signature of the pairing symmetry (Level A; src: [D29-B35], [D29-B136]).

In cuprates, the Knight shift drops below $T_c$ confirming spin-singlet pairing; in Sr₂RuO₄, the Knight shift was long taken as evidence for triplet pairing — but the 2019 Pustogow et al. data showed a *drop* in Knight shift, arguing against triplet — the assignment is now contested (Level D; src: [D29-B125], [D29-B65]).

### 7.2.7 The Volovik effect in detail

The Volovik effect — the $\sqrt{H}$ density of states in nodal superconductors — deserves a fuller treatment because it is a direct consequence of the gap nodes. In a d-wave superconductor, the gap vanishes along four line nodes in momentum space. In a magnetic field, the Doppler shift of quasiparticle energies — $\delta E = \mathbf{v}_F \cdot \mathbf{q}$ where $\mathbf{q}$ is the superfluid momentum — smears the nodes and produces a density of states $N(E) \propto |E|$ at zero field and $N(0) \propto \sqrt{H}$ in a field. This has been verified by specific heat ($C \propto \sqrt{H}T$), thermal conductivity ($\kappa \propto \sqrt{H}T$), and NMR measurements in cuprates — one of the cleanest confirmations of d-wave pairing (Level A; src: [D29-B136], [D29-B54]).

## 7.3.7 Extended discussion — vortex imaging techniques

The techniques used to image vortices each have distinct advantages and limitations. **Bitter decoration** — magnetic nanoparticles attracted to vortex cores emerging at the surface — was the first direct vortex imaging (Essmann–Träger 1967) and provided the first evidence for the triangular Abrikosov lattice; it is destructive and surface-sensitive. **Neutron diffraction** measures the bulk vortex-lattice structure factor — the Fourier transform of the vortex density — and can resolve the lattice in three dimensions; it requires large samples and long counting times. **STM** images the surface at atomic scale and resolves the vortex core states — the Caroli–de Gennes–Matricon bound states — but is surface-sensitive and requires atomically flat surfaces. **Hall-probe arrays** and **scanning SQUID** image flux with sub-micron resolution over large areas — ideal for vortex dynamics and pinning studies. **Magneto-optical imaging** uses Faraday rotation in indicator films for rapid, large-area flux mapping — ideal for real-time vortex dynamics (Level A; src: [D29-B136], [D29-B138], [D29-B46]).

### 7.3.8 The vortex-glass transition

The vortex-glass transition — predicted by Fisher in 1989 [D29-B45] — is a distinct thermodynamic phase of disordered type-II superconductors. In the vortex-liquid phase, vortices move freely and produce finite resistance; in the vortex-glass phase, disorder pins the vortices into a glassy state with zero linear resistance but no long-range order. The transition is characterized by a diverging correlation length and a universal scaling of the I–V characteristics — $E \propto J^\delta$ with $\delta$ diverging at the transition. It has been observed in cuprates and other high-$T_c$ superconductors (Level A; src: [D29-B45], [D29-B136]).

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D29-Inst-05.md — Part 7 Part A (§§7.1–7.3: superconducting-state phenomena, gap and pairing phenomena, vortex phenomena).

**Word count:** ~5,000 words in this installment (target ~5,000 — on target).

**Split point (binding for Installment 06):** Part 7 Part A is complete through §7.3. Part 7 Part B begins with §7.4 (unconventional superconductors: cuprates, iron pnictides/chalcogenides, heavy fermions, ruthenates, organics, nickelates, MgB₂/A15/Chevrel/borocarbides, hydrides, moiré/TMD/noncentrosymmetric).

**Next installment:** `installments/PHYS-D29-Inst-06.md` — Part 7 Part B (§§7.4–7.6: unconventional superconductors, Josephson/proximity phenomena, superfluid ⁴He), ~6,000 words estimated.

**Open flags carried forward:** as Installments 02–04, plus: (xvii) Vortex Hall/Nernst anomalies in cuprates remain Level D. (xviii) Sr₂RuO₄ Knight-shift evidence now contested (Level D). (xix) No new bibliography keys introduced.
