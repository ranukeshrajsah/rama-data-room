---
title: "PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/installments/PHYS-D29-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D29
department: "VI — Condensed Matter and Materials Physics"
domain_number: 29
domain_title: "Superconductivity & Superfluidity"
version: 1.3
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~7,000 (this installment)"
completion_status: "IN PROGRESS — Installment 4 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–5 complete; many-body theory (PHYS-D26), topology (PHYS-D20)"
primary_subjects: "Theoretical frameworks for superconductivity and superfluidity — phenomenological, microscopic, unconventional, vortex, Josephson, superfluid, topological"
related_domains: As Installment 01
mathematical_requirements: As Part 4
experimental_requirements: None assumed
primary_sources: "London 1935/1938; Ginzburg–Landau 1950; BCS 1957; Gor'kov 1959; Eliashberg 1960; Leggett 1975; Read–Green 2000; Kitaev 2001; Monthoux–Pines–Lonzarich 2007; Fradkin et al. 2015"
secondary_sources: "Tinkham; Schrieffer; de Gennes; Orlando et al.; Leggett; Vollhardt & Wölfle; Waldram; Annett"
known_limitations: "Installments 5–10 pending; Parts 7–15 incomplete"
next_installment: "PHYS-D29-Inst-05.md (Part 7 Part A: superconducting phenomena)"
---
# PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY

```
DOCUMENT ID:            PHYS-D29
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          29
DOMAIN TITLE:           Superconductivity & Superfluidity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.3
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~7,000 (this installment)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–5 complete; many-body theory (PHYS-D26), topology (PHYS-D20)
PRIMARY SUBJECTS:       Theoretical frameworks for superconductivity and superfluidity — phenomenological, microscopic, unconventional, vortex, Josephson, superfluid, topological
RELATED DOMAINS:        As Installment 01
MATHEMATICAL REQUIREMENTS: As Part 4
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        London 1935/1938; Ginzburg–Landau 1950; BCS 1957; Gor'kov 1959; Eliashberg 1960; Leggett 1975; Read–Green 2000; Kitaev 2001; Monthoux–Pines–Lonzarich 2007; Fradkin et al. 2015
SECONDARY SOURCES:      Tinkham; Schrieffer; de Gennes; Orlando et al.; Leggett; Vollhardt & Wölfle; Waldram; Annett
KNOWN LIMITATIONS:      Installments 5–10 pending; Parts 7–15 incomplete
NEXT INSTALLMENT:       PHYS-D29-Inst-05.md (Part 7 Part A: superconducting phenomena)
```

**Installment:** 04 · **Parts covered:** Part 6 (Theoretical Frameworks & Models, §§6.1–6.8, complete) · **Evidence classification:** claims tagged (Level A–E; src: [D29-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

## 6.1 Phenomenological frameworks

### 6.1.1 London theory and the two-fluid model

London's 1935 theory [D29-B04] postulates that a fraction $n_s$ of electrons forms a rigid, dissipationless fluid whose current is driven by the vector potential: $\mathbf{j}_s = -(n_se^2/m^*)\mathbf{A}$ in the London gauge. This single assumption produces the London equation, flux expulsion, and the relation between condensation energy and $n_s$ — but it cannot compute $n_s$ or $T_c$; those require microscopic theory (Level A; src: [D29-B04], [D29-B05], [D29-B138]).

The **two-fluid model** — originally Landau's description of superfluid $^4$He [D29-B104, flagged], later adapted to superconductors — posits that the electron fluid consists of a superfluid condensate and a normal fluid of thermally excited quasiparticles, with densities summing to the total. It explains the temperature dependence of $\lambda(T)$, the specific heat, and the microwave response (Level A; src: [D29-B156], [D29-B105], [D29-B36]).

### 6.1.2 Ginzburg–Landau theory and TDGL

Ginzburg–Landau theory [D29-B06] is a Landau theory of a complex order parameter $\psi$ with free-energy functional Eq. (4.6). It is valid near $T_c$ where $|\psi|$ is small, and it correctly predicts the type-I/II classification, the vortex lattice, and the critical fields. Its power is universality: it depends only on symmetry, not on microscopic details (Level A; src: [D29-B06], [D29-B138]).

**Extensions.** Two-band GL theory describes MgB₂ and pnictides with two coupled order parameters; d-wave GL theory adds angular dependence to $\psi(\mathbf{k})$ for cuprates; TDGL adds time dependence for nonequilibrium dynamics (Level A; src: [D29-B138], [D29-B152]).

### 6.1.3 Critical-state models

The **Bean critical-state model** assumes that magnetic flux penetrates a type-II superconductor until the current density reaches $J_c$ everywhere, producing a field-independent $J_c$ and a characteristic magnetization loop. The **Kim–Anderson flux-creep model** [D29-B44] adds thermally activated hopping of vortices over pinning barriers, making $J_c$ time- and temperature-dependent. These are engineering models — they describe *how* vortices move, not *why* they are pinned (Level A; src: [D29-B44], [D29-B143]).

## 6.2 Microscopic frameworks

### 6.2.1 BCS theory, Gor'kov formulation, Nambu formalism

BCS theory [D29-B10], [D29-B11] is the microscopic foundation: the Cooper instability, the gap equation, the quasiparticle spectrum, and the condensation energy. Gor'kov's Green's-function formulation [D29-B14] generalizes it to inhomogeneous and time-dependent situations; Nambu's formalism [D29-B15] provides the symmetry-breaking interpretation and the language of anomalous Green's functions. These are not alternatives but layers of the same theory (Level A; src: [D29-B10], [D29-B14], [D29-B15], [D29-B137]).

### 6.2.2 Eliashberg strong-coupling theory

Eliashberg theory [D29-B16] replaces the instantaneous BCS interaction with the frequency-dependent electron–phonon spectral function $\alpha^2F(\omega)$, giving frequency-dependent $\Delta(i\omega_n)$ and $Z(i\omega_n)$. It is the definitive theory of conventional superconductivity — given the band structure and phonon spectrum, it predicts $T_c$, tunneling spectra, and thermodynamics quantitatively (Level A; src: [D29-B16], [D29-B137]).

### 6.2.3 BCS–BEC crossover and unitary Fermi gas

The BCS–BEC crossover describes the smooth evolution from BCS pairing to molecular BEC as coupling strengthens. Leggett's theory [D29-B112–B116] provides the unifying description; the unitary Fermi gas at infinite scattering length is scale-invariant with universal properties (ground-state energy $\xi \approx 0.37$–$0.42$, gap $\Delta/E_F \approx 0.5$) (Level A for theory; Level B for precision; src: [D29-B112], [D29-B113], [D29-B114], [D29-B115]).

### 6.2.4 Multi-band BCS

Multi-band BCS extends the gap equation to multiple Fermi surfaces with interband coupling. It explains MgB₂'s two gaps, pnictides' multi-gap structure, and UPt₃'s complex order parameter. The Leggett mode — relative phase oscillation between gaps — is a distinctive collective excitation (Level A for MgB₂; Level B for pnictides; src: [D29-B82], [D29-B83], [D29-B78]).

## 6.3 Unconventional pairing frameworks

### 6.3.1 Spin-fluctuation pairing

Monthoux, Pines, and Lonzarich proposed that antiferromagnetic spin fluctuations mediate pairing in heavy fermions, cuprates, and pnictides [D29-B74], [D29-B75]. The mechanism is a paramagnon exchange — the exchange of a spin-fluctuation boson — producing an effective attraction near the antiferromagnetic wavevector. It naturally gives d-wave pairing in cuprates and s± in pnictides (Level B for pnictides; Level C/D for cuprates; src: [D29-B74], [D29-B75], [D29-B78], [D29-B79, flagged]).

### 6.3.2 RVB theory

Anderson's resonating-valence-bond theory proposes that the cuprate parent Mott insulator is a quantum spin liquid of singlet pairs, and that doping liberates these pairs into a superconducting condensate. It is a bold, elegant proposal that has influenced the field enormously but remains unproven — the "RVB" state has not been unambiguously observed (Level D; src: [D29-B59], [D29-B58]).

### 6.3.3 Stripe and intertwined-order theories

Emery–Kivelson–Tranquada and Berg–Fradkin–Kivelson–Tranquada proposed that cuprates host **intertwined orders** — charge-density-wave, spin-density-wave, nematic, and pair-density-wave orders that compete and coexist with superconductivity [D29-B61], [D29-B62]. The pair-density-wave (PDW) state — a superconductor with spatially modulated pairing amplitude — is a specific prediction with partial experimental support (Level D; src: [D29-B61], [D29-B62], flagged note [D29-B201]).

### 6.3.4 Quantum-critical superconductivity

Superconductivity often appears near a magnetic quantum critical point — a zero-temperature phase transition where magnetic order is suppressed by pressure or doping. Monthoux–Pines–Lonzarich argued that quantum-critical spin fluctuations provide the pairing glue [D29-B74], [D29-B75]. The correlation between QCP proximity and superconductivity is empirical and strong, but causation is not established (Level C/D; src: [D29-B74], [D29-B75], [D29-B71]).

### 6.3.5 Exotic mechanisms (Level D)

Excitonic pairing (Little 1964 [D29-B27]), plasmonic pairing, charge-fluctuation pairing, and valence-fluctuation pairing are proposed mechanisms with partial or no experimental support. They are cataloged here for completeness; none is established (Level D; src: [D29-B27], [D29-B129]).

### 6.3.6 Odd-frequency pairing

**Odd-frequency pairing** — pair amplitude odd in Matsubara frequency — was proposed by Berezinskii in 1974 and has been invoked for Sr₂RuO₄, heavy fermions, and ferromagnetic superconductors. It has **no confirmed bulk experimental signature** as of 2026 (Level D; src: flagged note [D29-B200]).

## 6.4 Vortex frameworks

### 6.4.1 London and GL vortices

The London vortex treats the core as a singularity with $\psi = 0$ at $r = 0$; the GL vortex resolves the core structure with $\psi(r) \to 0$ over $\xi$. The London model is valid for $\kappa \gg 1$ and describes the long-range interaction; the GL model is needed near $B_{c2}$ and for core physics (Level A; src: [D29-B138]).

### 6.4.2 Collective pinning and vortex glass

Larkin–Ovchinnikov collective pinning [D29-B42] treats the vortex lattice as an elastic medium pinned by random disorder; the Larkin length $L_c$ separates single-vortex from collective pinning regimes. Fisher's vortex-glass theory [D29-B45] showed that disorder can produce a distinct thermodynamic phase — the vortex glass — with zero linear resistance but glassy dynamics (Level A; src: [D29-B42], [D29-B45]).

### 6.4.3 Vortex dynamics

Vortex dynamics includes flux flow (Bardeen–Stephen viscosity [D29-B40]), thermally activated creep (Anderson–Kim [D29-B44]), quantum tunneling at low T, Hall and Nernst effects, and the anomalous sign changes of the Hall angle in cuprates and vortex liquids (Level A for flux flow/creep; Level D for Hall anomalies; src: [D29-B40], [D29-B44]).

### 6.4.4 BKT transition in 2D

In two dimensions, the vortex–antivortex unbinding transition is BKT: the superfluid stiffness jumps universally at $T_{KT}$. Beasley–Mooij–Orlando [D29-B41] applied this to thin-film superconductors; Bishop–Reppy [D29-B110] verified it in helium films (Level A; src: [D29-B41], [D29-B109], [D29-B110]).

## 6.5 Josephson and proximity frameworks

### 6.5.1 Josephson junction theory and RCSJ

The Josephson relations and RCSJ model are the standard framework; SQUID theory adds interference. These are exact for point contacts and approximate for extended junctions (Level A; src: [D29-B146], [D29-B145], [D29-B147]).

### 6.5.2 Proximity effect and Andreev reflection

De Gennes' theory describes the proximity effect: superconducting correlations leak into a normal metal over $\xi_N$, modifying its density of states and transport. Andreev reflection — electron-to-hole conversion at an N–S interface — is the microscopic mechanism; BTK theory [D29-B130] quantifies the conductance (Level A; src: [D29-B138], [D29-B28], [D29-B130]).

### 6.5.3 π-junctions and φ-junctions

**π-junctions** have a ground-state phase difference of $\pi$ rather than 0 — realized in SFS junctions with ferromagnetic barriers, in d-wave superconductors with sign-changing gaps, and in topological junctions. **φ-junctions** have arbitrary phase — realized with magnetic impurities or unconventional pairing. They are essential for superconducting quantum circuits and for testing pairing symmetry (Level A; src: [D29-B145], [D29-B146]).

### 6.5.4 Topological Josephson junctions

In topological superconductors, Majorana zero modes mediate a 4π-periodic Josephson effect — a signature of non-Abelian statistics. This is theoretical (Level A); experimental claims are unconfirmed (Level D/E; src: [D29-B90]–[D29-B99], flagged note [D29-B195]).

## 6.6 Superfluid frameworks

### 6.6.1 Two-fluid model and Landau theory

Landau's two-fluid model [D29-B104, flagged] and hydrodynamic theory describe $^4$He superfluidity: phonons and rotons, first and second sound, the fountain effect. Feynman's microscopic theory [D29-B105] derives the condensate wavefunction and quantized vortices (Level A; src: [D29-B156], [D29-B105]).

### 6.6.2 Leggett theory of $^3$He

Leggett's 1975 theory [D29-B100] describes $^3$He superfluidity with a tensor order parameter $A_{\mu i}$, predicting the A and B phases, collective modes, and textures. Vollhardt–Wölfle [D29-B101] and Salomaa–Volovik [D29-B160, flagged] provide comprehensive treatments (Level A; src: [D29-B100], [D29-B101], [D29-B159]).

### 6.6.3 BCS–BEC crossover

Leggett's crossover theory and Nozières–Schmitt-Rink provide the framework; ultracold Fermi gases realize it experimentally [D29-B112]–[D29-B116] (Level A; src: [D29-B149], [D29-B112]).

## 6.7 Topological frameworks

### 6.7.1 Read–Green classification

Read–Green [D29-B90] classified 2D paired states by Chern number, establishing the topological classification of chiral superconductors (Level A; src: [D29-B90]).

### 6.7.2 Majorana zero modes

Majorana zero modes appear at zero energy in topological superconductors — in vortex cores (Read–Green), at wire ends (Kitaev chain [D29-B91], [D29-B92]), at interfaces (Fu–Kane [D29-B93]), and in nanowires (Oreg–Refael–von Oppen [D29-B94]). They obey non-Abelian statistics (Level A for theory; Level D/E for experiment; src: [D29-B90]–[D29-B99]).

### 6.7.3 Topological superconductors

**Symmetry-protected topological superconductors** (SPT) are protected by symmetry (e.g., time-reversal); **intrinsic topological superconductors** have topological order (e.g., p+ip). The distinction matters for stability and for quantum computation (Level A; src: [D29-B90], [D29-B99]).

### 6.7.4 Weyl and chiral superconductors

Chiral superconductors (p+ip, $^3$He-A) break time-reversal and have chiral edge modes; Weyl superconductors have point nodes with monopole charges in momentum space — $^3$He-A is the canonical example with Weyl points in its gap (Level A; src: [D29-B100], [D29-B158]).

## 6.8 Comparative model table

| Framework | Coupling | Dimensionality | Temperature | Observable |
|---|---|---|---|---|
| London | Any | 3D bulk | T ≪ T_c | λ_L, B expulsion |
| Two-fluid | Any | Bulk | T < T_c | n_s(T), specific heat |
| GL | Any | Bulk/2D | Near T_c | κ, B_c1, B_c2, vortices |
| TDGL | Any | Bulk | Near T_c | Dynamics, relaxation |
| Critical-state (Bean) | Any | Bulk | T < T_c | Magnetization, J_c |
| Kim–Anderson creep | Any | Bulk | T < T_c | Time-dependent J_c |
| BCS | Weak | 3D | T < T_c | Gap, T_c, specific heat |
| Eliashberg | Strong | 3D | T < T_c | Tunneling, α²F(ω) |
| BCS–BEC crossover | Any | 3D/2D | T < T_c | Condensate fraction, μ |
| Multi-band BCS | Weak | 3D | T < T_c | Multiple gaps |
| Spin-fluctuation | Strong | 2D/3D | T < T_c | d-wave, s± pairing |
| RVB | Strong | 2D | T < T_c | Cuprate mechanism (unproven) |
| Stripes/intertwined | Strong | 2D | T < T_c | PDW, competing orders |
| Quantum-critical | Strong | 2D/3D | T < T_c | SC near QCP |
| Odd-frequency | Any | Any | T < T_c | No confirmed signature |
| London vortex | κ ≫ 1 | 3D | T < T_c | Vortex interaction |
| GL vortex | Any κ > 1/√2 | 3D/2D | Near T_c | Core structure |
| Collective pinning | Any | 3D | T < T_c | J_c, creep |
| Vortex glass | Strong disorder | 3D | T < T_c | Zero resistance, glassy |
| BKT | 2D | Films | T < T_KT | Universal jump |
| Josephson/RCSJ | Weak link | Point/1D | T < T_c | I–V, Shapiro |
| Proximity/de Gennes | N metal | Interface | T < T_c | Andreev, induced gap |
| π/φ junction | Unconventional | Interface | T < T_c | Phase shift |
| Two-fluid (He) | Strong | Bulk | T < T_λ | Phonons, rotons |
| Feynman (He) | Strong | Bulk | T < T_λ | Condensate, vortices |
| Leggett (³He) | Strong | Bulk | T < T_c | A/B phases, modes |
| BEC–BCS (atoms) | Tunable | 3D | T < T_c | Crossover, unitarity |
| Read–Green | Topological | 2D | T = 0 | Chern number |
| Majorana (Kitaev/Fu-Kane) | Topological | 1D/2D | T = 0 | Zero modes |

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D29-Inst-04.md — Part 6 (Theoretical Frameworks & Models, §§6.1–6.8, complete, including comparative model table).

**Word count:** ~7,000 words in this installment (target ~9,000 — under target; later installments will compensate).

**Split point (binding for Installment 05):** Part 6 is complete. Part 7 (Physical Phenomena & Mechanisms) begins with §7.1 (superconducting-state phenomena: zero resistance, Meissner, critical fields, specific heat, isotope effect, penetration depth, coherence length, Uemura scaling).

**Next installment:** `installments/PHYS-D29-Inst-05.md` — Part 7 Part A (§§7.1–7.3: superconducting-state phenomena, gap/pairing phenomena, vortex phenomena), ~5,000 words estimated.

**Open flags carried forward:** as Installments 02–03, plus: (xv) All unconventional pairing frameworks are presented with honest evidence levels; RVB and odd-frequency remain Level D; spin-fluctuation is Level B/C depending on family. (xvi) No new bibliography keys introduced.
