---
title: "PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/installments/PHYS-D29-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D29
department: "VI — Condensed Matter and Materials Physics"
domain_number: 29
domain_title: "Superconductivity & Superfluidity"
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~7,000 (this installment)"
completion_status: "IN PROGRESS — Installment 2 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "As Installment 01; Installment 01 §§1.1–2.3 assumed read"
primary_subjects: "BCS/Eliashberg theory, Abrikosov vortices, Josephson effects, unconventional superconductors, superfluid helium, BEC–BCS crossover, concepts and terminology"
related_domains: As Installment 01
mathematical_requirements: "Gap equations, Green's functions at survey level, GL theory at survey level"
experimental_requirements: "None assumed; experiments documented with evidence levels per STANDARDS_ADDENDUM §S2"
primary_sources: "BCS 1957; Gor'kov 1959; Eliashberg 1960; Abrikosov 1957; Giaever 1960; Deaver–Fairbank & Doll–Näbauer 1961; Josephson 1962/1964; Leggett 1975; Bednorz–Müller 1986; Kamihara 2008"
secondary_sources: "Tinkham; Schrieffer; de Gennes; Orlando et al.; Leggett; Vollhardt & Wölfle; Tilley & Tilley"
known_limitations: "Installments 3–10 pending; Parts 4–15 incomplete"
next_installment: "PHYS-D29-Inst-03.md (Part 4 Mathematical Foundations + Part 5 Fundamental Laws, Equations & Data Standards)"
---
# PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY

```
DOCUMENT ID:            PHYS-D29
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          29
DOMAIN TITLE:           Superconductivity & Superfluidity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~7,000 (this installment)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: As Installment 01; Installment 01 §§1.1–2.3 assumed read
PRIMARY SUBJECTS:       BCS/Eliashberg theory, Abrikosov vortices, Josephson effects, unconventional superconductors, superfluid helium, BEC–BCS crossover, concepts and terminology
RELATED DOMAINS:        As Installment 01
MATHEMATICAL REQUIREMENTS: Gap equations, Green's functions at survey level, GL theory at survey level
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented with evidence levels per STANDARDS_ADDENDUM §S2
PRIMARY SOURCES:        BCS 1957; Gor'kov 1959; Eliashberg 1960; Abrikosov 1957; Giaever 1960; Deaver–Fairbank & Doll–Näbauer 1961; Josephson 1962/1964; Leggett 1975; Bednorz–Müller 1986; Kamihara 2008
SECONDARY SOURCES:      Tinkham; Schrieffer; de Gennes; Orlando et al.; Leggett; Vollhardt & Wölfle; Tilley & Tilley
KNOWN LIMITATIONS:      Installments 3–10 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D29-Inst-03.md (Part 4 Mathematical Foundations + Part 5 Fundamental Laws, Equations & Data Standards)
```

**Installment:** 02 · **Parts covered:** Part 2 Part B (§2.3 continuation — BCS 1957 through Eliashberg/Abrikosov; §2.4 Josephson era and applications 1960–1975; §2.5 Unconventional superconductivity 1979–2008; §2.6 Superfluid history 1938–1996; §2.7 Topological and modern era 1990–present; §2.8 Historical controversies and misattributions) and Part 3 (Fundamental Concepts & Terminology, §§3.1–3.8, complete) · **Evidence classification:** claims tagged (Level A–E; src: [D29-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)

*(Part A — discovery 1908–1932, Meissner/phenomenology 1933–1945, and the pre-BCS microscopic revolution — was completed in Installment 01, §§2.1–2.3. This installment continues from the BCS theory itself.)*


![PHYS-D29 Superconductivity & Superfluidity: BCS superconducting gap Δ(T) vs T](assets/plots/bcs_gap.png) <!-- asset:PHYS-D29-bcs_gap.png -->
## 2.3 The microscopic revolution, continued (1956–1968)

### 2.3.3 Gor'kov's Green's-function formulation and Nambu's formalism

Bardeen, Cooper, and Schrieffer's 1957 papers — *"Theory of Superconductivity"* (*Physical Review* 108, 1175–1204) [D29-B10] and *"Microscopic Theory of Superconductivity"* (*Physical Review* 109, 1492–1494) [D29-B11] — supplied the first complete microscopic theory (Level A; src: [D29-B10], [D29-B11]). Their results: the gap equation, the quasiparticle spectrum $E_k = \sqrt{\xi_k^2 + \Delta^2}$, the exponential $T_c$, the coherence peaks in tunneling, and the specific-heat jump of 1.43 — all within experimental reach within a year of publication (Level A; src: [D29-B137] Schrieffer). BCS, Cooper, and Schrieffer shared the 1972 Nobel Prize (Level A; src: [D29-B191]).

Two reformulations mattered as much as the original. Leonid Gor'kov showed in 1959 (*ZhETF* 36, 1918; English trans. *Soviet Physics JETP* 9, 1364) that BCS theory could be written as a set of self-consistent **Green's-function equations** — the Gor'kov equations — which generalize the theory to inhomogeneous systems, magnetic impurities, and time-dependent perturbations (Level A; src: [D29-B14], [D29-B155]). The second, by Yoichiro Nambu in 1960 (*Physical Review* 117, 648), recast the problem in the language of **spontaneous symmetry breaking**: the superconducting state breaks the U(1) gauge symmetry of the normal metal, and the BCS gap is the order parameter of that broken symmetry — the same mathematical structure that would describe the Higgs mechanism in particle physics (Level A; src: [D29-B15]). Nambu's formalism — the doubling of the electron field into a Nambu spinor $(\psi_\uparrow, \psi_\downarrow^\dagger)$ and the introduction of the anomalous Green's function $F(k,\omega)$ — became the standard language for all subsequent pairing theory, including unconventional superconductivity, superfluid $^3$He, and ultracold Fermi gases (Level A; src: [D29-B15], [D29-B137]).

### 2.3.4 Eliashberg strong-coupling theory and the McMillan formula

BCS theory assumed an instantaneous, weak interaction. Real superconductors — lead, mercury, and especially the later-discovered MgB₂ — have electron–phonon coupling strong enough that retardation and frequency dependence matter. G. M. Eliashberg resolved this in 1960 (*ZhETF* 38, 966; English trans. *Soviet Physics JETP* 11, 696) by deriving coupled integral equations for the frequency-dependent gap $\Delta(i\omega_n)$ and renormalization function $Z(i\omega_n)$, parameterized by the electron–phonon spectral function $\alpha^2F(\omega)$ (Level A; src: [D29-B16], [D29-B137]). Eliashberg theory is the definitive theory of *conventional* superconductivity: given the phonon spectrum and electron–phonon matrix elements (computable from first principles via density-functional perturbation theory and the EPW code), it predicts $T_c$, the tunneling density of states, and all thermodynamic properties.

Two practical results define the strong-coupling era. First, the **McMillan formula** (1976, McMillan, *Physical Review* 167, 331; English trans. note in [D29-B17]) gives $T_c \approx (\Theta_D/1.45)\exp[-1.04(1+\lambda)/(\lambda - \mu^*(1+0.62\lambda))]$, with $\lambda$ the electron–phonon coupling constant, $\mu^*$ the Coulomb pseudopotential, and $\Theta_D$ the Debye temperature — the workhorse formula of applied superconductivity (Level A; src: [D29-B17]). Second, the **Allen–Dynes** reanalysis (1975, *Physical Review B* 12, 905) corrected the prefactor and showed that $T_c$ is limited by $\lambda \lesssim 2$ before the lattice goes unstable — a bound that explains why *conventional* phonon-mediated $T_c$ cannot reach room temperature even in principle (Level A; src: [D29-B18]).

A companion technique deserves mention: **tunneling inversion**. McMillan and Rowell (1965, *Physical Review* 181, 541) showed that the tunneling conductance of a superconductor–insulator–normal-metal junction, measured as a function of bias, can be inverted to recover $\alpha^2F(\omega)$ — the first direct experimental determination of the pairing boson spectrum (Level A; src: [D29-B19], flagged for year detail; [D29-B136]).

### 2.3.5 Abrikosov's vortex lattice and type-II superconductivity

While BCS theory was being completed, Alexei Abrikosov solved the problem that Shubnikov's alloys had posed since 1937: what happens when the applied field exceeds the thermodynamic critical field? In 1957 (*ZhETF* 32, 1442; English trans. *Soviet Physics JETP* 5, 1174), Abrikosov showed that a superconductor with Ginzburg–Landau parameter $\kappa > 1/\sqrt{2}$ does not undergo a first-order transition at $B_c$ but instead admits a **mixed state**: magnetic flux penetrates in quantized vortices arranged on a triangular lattice — the **Abrikosov vortex lattice** (Level A; src: [D29-B13], [D29-B138]). Abrikosov shared the 2003 Nobel Prize with Vitaly Gorkov and Anthony Leggett (Level A; src: [D29-B191]).

The vortex is the defining object of type-II superconductivity: a normal core of radius $\sim \xi$ carrying one flux quantum $\Phi_0 = h/2e$, surrounded by circulating supercurrents screened over $\lambda$. The vortex lattice was directly imaged within a decade — first by Bitter decoration of the flux emerging at the surface (Essmann and Träger, 1967), then by neutron diffraction, and ultimately by scanning tunneling microscopy, which resolved the lattice and its core states at atomic scale (Level A; src: [D29-B136], [D29-B138], [D29-B46]). The consequences were immediate and technological: almost every practical superconductor — NbTi, Nb₃Sn, all cuprates, all pnictides — is type-II, and its performance is governed by vortex pinning rather than by the pairing state alone (§7.3).

## 2.4 The Josephson era and applications (1960–1975)

The 1960s converted superconductivity from a laboratory curiosity into a precision instrument and a technology platform.

### 2.4.1 Giaever tunneling and flux quantization

In 1960, Ivar Giaever measured the tunneling current between a superconductor and a normal metal — the first direct measurement of the superconducting gap $\Delta(T)$, including its temperature dependence and its closing at $T_c$ (Level A; src: [D29-B20]; Giaever shared the 1973 Nobel Prize with Bardeen and Josephson, [D29-B191]). The same year, Giaever's tunneling between two superconductors revealed structure at $eV = \pm(\Delta_1 + \Delta_2)$ — the sum of the two gaps — providing the first spectroscopic confirmation that BCS pairing is a two-electron phenomenon (Level A; src: [D29-B20]).

In 1961, two groups independently demonstrated **flux quantization**: B. S. Deaver and W. M. Fairbank at Stanford (*Physical Review Letters* 7, 43) and R. Doll and M. Näbauer in Munich (*Zeitschrift für Physik* 148, 444) showed that the flux trapped in a superconducting ring is quantized in units of $h/2e = 2.068\times10^{-15}\ \mathrm{Wb}$ — a factor of two that is direct experimental proof of electron pairing (Level A; src: [D29-B21], [D29-B22], [D29-B136]). The factor of two — $2e$, not $e$ — is one of the cleanest pieces of evidence in all of physics that the superconducting condensate is made of *pairs*.

### 2.4.2 Josephson effects, Ambegaokar–Baratoff, and Shapiro steps

In 1962, Brian Josephson — then a 22-year-old graduate student — predicted that a supercurrent can tunnel through a thin insulating barrier with no applied voltage (the **DC Josephson effect**, $I = I_c\sin\varphi$) and that a constant voltage produces an oscillating supercurrent at frequency $\omega = 2eV/\hbar$ (the **AC Josephson effect**) (*Physics Letters* 1, 251; Level A; src: [D29-B23], [D29-B24]). The DC effect was confirmed within months; the AC effect — and its dramatic signature, **Shapiro steps** at voltages $V_n = nh\nu/2e$ when the junction is irradiated at frequency $\nu$ (Shapiro, *Physical Review Letters* 11, 80, 1963) — followed (Level A; src: [D29-B25]). Josephson shared the 1973 Nobel Prize with Bardeen (Level A; src: [D29-B191]).

Ambegaokar and Baratoff (1963, *Physical Review Letters* 10, 486) derived the critical current of an SIS junction at $T = 0$: $I_c R_n = \pi\Delta/(2e)$ — the **Ambegaokar–Baratoff relation**, a quantitative test of BCS theory through a measurable junction parameter (Level A; src: [D29-B26]).

### 2.4.3 SQUIDs and Little–Parks

The Josephson effect enabled the **SQUID** — the superconducting quantum interference device — a ring containing one or two Josephson junctions whose critical current is modulated by the flux through the loop in units of $\Phi_0$. DC-SQUIDs quickly became the most sensitive magnetometers in existence, reaching flux resolution approaching $10^{-6}\,\Phi_0$ per root hertz and field sensitivities near $10^{-15}\ \mathrm{T}/\sqrt{\mathrm{Hz}}$ in optimized devices (Level A; src: [D29-B147], [D29-B146]). SQUIDs transformed biomagnetism (MEG/MCG), nondestructive evaluation, geophysics, and metrology (Level A; src: [D29-B147], [D29-B183]).

The same year as the Josephson prediction, W. A. Little and R. D. Parks observed **Little–Parks oscillations**: the superconducting transition temperature of a thin-walled cylinder oscillates periodically with the flux through it, with period $\Phi_0$ — a direct demonstration that the condensate wavefunction's phase must be single-valued and that flux is quantized (Level A; src: [D29-B34]).

### 2.4.4 The paramagnetic limit and FFLO

Two 1964–1965 theoretical results set the boundaries of what a magnetic field can do to a superconductor. Clogston (1962, *Physical Review Letters* 9, 266) argued that a Zeeman field polarizing the electron spins would destroy singlet pairing at the **Clogston–Chandrasekhar limit** $B_p \approx 1.84\,T_c\ [\mathrm{T}]$ (for weak coupling) — a first-order transition to the normal state (Level A; src: [D29-B29]). Fulde and Ferrell (*Physical Review* 135, A550, 1964) and, independently, Larkin and Ovchinnikov (*ZhETF* 47, 1136, 1964; English trans. 1965) showed that an alternative — an **inhomogeneous superconducting state** with spatially modulated pairing amplitude and finite-momentum pairs (the FF or LO state) — could survive above $B_p$ (Level A for the theory; Level D for unambiguous experimental realization; src: [D29-B30], [D29-B31], flagged note [D29-B199]). The FFLO state remains one of the field's most sought-after and least confirmed phases.

## 2.5 Unconventional superconductivity (1979–2008)

### 2.5.1 The heavy-fermion era opens

In 1979, Frank Steglich and collaborators at the Max Planck Institute in Grenoble discovered superconductivity in CeCu₂Si₂ at $T_c \approx 0.6\ \mathrm{K}$ (*Physical Review Letters* 43, 1892) — the first superconductivity in a system with *strongly correlated* electrons, where the effective mass is enhanced by two orders of magnitude over the free-electron mass (Level A; src: [D29-B69]). Heavy-fermion superconductors — CeCu₂Si₂, UPt₃, CeCoIn₅, PuCoGa₅ — would define the search for *unconventional* pairing: superconductivity arising not from phonons but from magnetic or valence fluctuations near a quantum critical point (Level A for existence; Level C/D for mechanism; src: [D29-B71], [D29-B72], [D29-B73]). UPt₃, with its three distinct superconducting phases (A, B, C) and multi-component order parameter, remains the most complex superconducting phase diagram known (Level A; src: [D29-B68]).

### 2.5.2 The cuprate discovery

On 17 December 1986, J. Georg Bednorz and K. Alexander Müller of IBM Zürich reported superconductivity at $\sim 35\ \mathrm{K}$ in a Ba–La–Cu–O ceramic (*Zeitschrift für Physik B* 64, 189) — a temperature that shattered the then-prevailing belief that phonon-mediated superconductivity could not exceed $\sim 30\ \mathrm{K}$ (the McMillan limit, now understood as a statement about phonons, not about superconductivity itself) (Level A; src: [D29-B47]). The 1987 Nobel Prize to Bednorz and Müller came within a year — one of the fastest in history (Level A; src: [D29-B191]).

The field exploded. Within months, Maw-Kuen Wu and collaborators at Houston reported $T_c \approx 93\ \mathrm{K}$ in YBa₂Cu₃O₇₋δ (*Physical Review Letters* 58, 908) — above the boiling point of liquid nitrogen, the threshold for technological relevance (Level A; src: [D29-B48]). The record then climbed through mercury-based cuprates: Schilling et al. (*Nature* 363, 56, 1993) reached 134 K at ambient pressure in HgBa₂Ca₂Cu₃O₈₊δ, and Gao et al. (*Physical Review Letters* 72, 1916, 1994) reported superconductivity above 150 K under pressure (Level A/B; src: [D29-B49], [D29-B50]). As of the 2026 cutoff, the ambient-pressure record for a verified bulk cuprate remains in the 130–140 K range depending on exact composition and definition of "record" — the frequently quoted "156 K" figures involve specific pressure/field conditions or later materials; treat any specific number above ~140 K with caution (Level B; src: [D29-B49], [D29-B50]).

### 2.5.3 The cuprate phase diagram and the pseudogap

The cuprates are doped Mott insulators: the parent compound is an antiferromagnetic insulator, and superconductivity emerges upon hole or electron doping, forming a dome-shaped $T_c(x)$ region. Above $T_c$ and below a higher temperature $T^*(x)$ lies the **pseudogap phase** — a region with a partial gap in the excitation spectrum but no superconducting order — whose nature (competing order, fluctuating pairing, RVB precursor) remains unresolved (Level A for existence; Level D for interpretation; src: [D29-B55], [D29-B58], [D29-B60]).

The pairing symmetry of the cuprates was established as **d-wave** (specifically $d_{x^2-y^2}$, transforming as the B₁g irrep of the tetragonal point group) by phase-sensitive experiments — tricrystal junctions (Tsuei & Kirtley) and corner-junction SQUIDs (van Harlingen) — which detect the sign change of the order parameter (Level A; src: [D29-B52], [D29-B53]). This is the cleanest experimental determination of pairing symmetry in any unconventional superconductor.

### 2.5.4 Sr₂RuO₄ and the Uemura plot

In 1994, Yoshiteru Maeno and collaborators discovered superconductivity in Sr₂RuO₄ at $T_c \approx 1.5\ \mathrm{K}$ — a layered perovskite with no copper, isostructural to the cuprates but with a Fermi-liquid normal state (Level A; src: [D29-B63]). Sr₂RuO₄ was long the leading candidate for **chiral p-wave spin-triplet superconductivity** — the solid-state analog of superfluid ³He-A — based on NMR Knight-shift evidence for triplet pairing (Ishida et al., *Nature* 396, 658, 1998), muon-spin-relaxation evidence for time-reversal-symmetry breaking, and Kerr-effect measurements (Level B for the evidence as of ~2010; **Level D/E as of the 2026 cutoff** — Pustogow et al., *Nature* 574, 72, 2019, reported NMR Knight-shift data consistent with *singlet* pairing, directly challenging the triplet assignment; src: [D29-B65], [D29-B125], [D29-B66], flagged note [D29-B194]).

A separate empirical discovery dates from 1991: Y. J. Uemura and collaborators found that across the cuprates, $T_c$ correlates linearly with the superfluid density $n_s/m^*$ — the **Uemura plot** (*Physical Review Letters* 66, 2665) (Level A for the correlation; Level D for its interpretation — whether it signals phase-fluctuation-limited $T_c$ or a quantum-critical pairing scale is unsettled; src: [D29-B51]). The Uemura plot remains one of the most cited empirical regularities in the field.

### 2.5.5 MgB₂ — the two-gap surprise

In 2001, Jun Akimitsu's group at AIST and, independently, the group of J. Nagamatsu, N. Nakagawa, T. Muranaka, Y. Zenitani, and J. Akimitsu reported superconductivity at $T_c = 39\ \mathrm{K}$ in magnesium diboride (*Nature* 410, 63) — a phonon-mediated, two-band superconductor that remains the highest-$T_c$ *conventional* superconductor (Level A; src: [D29-B82], [D29-B83]). MgB₂'s two distinct gaps — a large $\sigma$-band gap and a small $\pi$-band gap — provided the first clean experimental realization of **multi-gap superconductivity** and validated Eliashberg theory quantitatively (Level A; src: [D29-B83]). Its existence demonstrates that the McMillan limit applies to *single-band* phonon-mediated superconductors, not to multi-band or unconventional systems — a crucial clarification of what "conventional" means.

### 2.5.6 The iron-pnictide explosion

On 22 February 2008, Hideo Hosono's group at Tokyo Institute of Technology reported superconductivity at $T_c = 26\ \mathrm{K}$ in fluorine-doped LaFeAsO (*Journal of the American Chemical Society* 130, 3296) — the first iron-based superconductor (Level A; src: [D29-B76]). Within months, the pnictide family exploded: rare-earth substitutions pushed $T_c$ above 50 K, and the phase diagram — with its spin-density-wave parent, nematic phase, and superconducting dome — resembled the cuprates in structure but with multi-band Fermi surfaces (Level A; src: [D29-B77], [D29-B78]). The pairing symmetry is now generally accepted as **s±** — an extended s-wave with opposite signs on electron and hole pockets, mediated by antiferromagnetic spin fluctuations (Level B; src: [D29-B78], [D29-B128], [D29-B79], flagged).

Iron chalcogenides — FeSe, FeTeSe — added further complexity: FeSe has $T_c \approx 8\ \mathrm{K}$ in bulk but the pairing symmetry and mechanism differ from the pnictides, and monolayer FeSe on SrTiO₃ showed evidence for $T_c$ exceeding 65–100 K depending on measurement (Level B for existence; mechanism debated; src: [D29-B80], [D29-B81]).

### 2.5.7 Organic superconductors

The organic superconductors — quasi-one- and two-dimensional molecular conductors — provided a parallel track. Little's 1964 proposal of excitonic superconductivity in organic chains (*Physical Review* 134, A1416) [D29-B27] was never realized in its original form, but the actual discovery of superconductivity in (TMTSF)₂PF₆ by Jérome, Mazaud, Ribault, and Bechgaard (*Journal de Physique Lettres* 41, L95, 1980) [D29-B87] opened the field. Organic superconductors reach $T_c \approx 12\ \mathrm{K}$ (κ-(BEDT-TTF)₂Cu[N(CN)₂]Cl under pressure) and exhibit pressure-tuned quantum critical points, Mott transitions, and possibly unconventional pairing — all in molecular crystals whose electronic structure can be tuned by chemistry (Level A for existence; Level C/D for mechanism; src: [D29-B85], [D29-B86], [D29-B87]).

## 2.6 Superfluid history (1938–1996)

### 2.6.1 Superfluid ⁴He

The lambda transition of liquid $^4$He at $T_\lambda = 2.1768\ \mathrm{K}$ (saturated vapor pressure) was discovered in 1938 by Pyotr Kapitza and independently by William Allen and Donald Misener. Fritz London (1938) and, independently, Laszlo Tisza proposed the two-fluid interpretation; Lev Landau gave the hydrodynamic theory (1941, completed 1947–49) [D29-B104, flagged]; Richard Feynman supplied the microscopic theory (1953, two papers in *Physical Review* 91, 1291 and 1301) [D29-B105]. The quantization of circulation was detected by W. F. Vinen in 1957 [D29-B107]. The Kosterlitz–Thouless transition in thin helium films was verified by Bishop and Reppy (*Physical Review Letters* 40, 1727, 1978), confirming the Nelson–Kosterlitz universal jump (*Physical Review Letters* 39, 1201, 1977) [D29-B109], [D29-B110].

### 2.6.2 Superfluid ³He

In 1972, Douglas Osheroff, Robert Richardson, and David Lee at Cornell discovered two new phases of liquid $^3$He below $\sim 2.5\ \mathrm{mK}$ — the **A and B phases** (*Physical Review Letters* 28, 885 and 29, 920) [D29-B108, flagged]. $^3$He atoms are fermions; their superfluidity requires Cooper-like pairing — but with p-wave, spin-triplet symmetry, making $^3$He a *neutral* laboratory for unconventional superconductivity. Anthony Leggett supplied the comprehensive theory (*Reviews of Modern Physics* 47, 331, 1975) [D29-B100]. The three shared the 1996 Nobel Prize (with David Lee; Osheroff and Richardson shared) [D29-B191].

### 2.6.3 Nobel lineage

The Nobel Prizes in this domain form a remarkable sequence: Onnes 1913 (liquefaction of helium and superconductivity); Bardeen–Cooper–Schrieffer 1962 (BCS theory); Bardeen–Josephson 1973 (tunneling and Josephson effects); Bednorz–Müller 1987 (high-$T_c$ cuprates); Osheroff–Richardson–Lee 1996 (superfluid $^3$He); Abrikosov–Gorkov–Leggett 2003 (vortex theory and $^3$He theory). The 2016 prize to Thouless–Haldane–Kosterlitz for topological phases of matter is adjacent (Level A; src: [D29-B191]).

## 2.7 The topological and modern era (1990–present)

### 2.7.1 The BCS–BEC crossover

A conceptual unification emerged in the 1980s–2000s: the BCS theory of weakly bound Cooper pairs and the Bose–Einstein condensation of tightly bound molecules are the two limits of a single crossover. Leggett (1980), Nozières–Schmitt-Rink, and others showed that as the pairing interaction strengthens, the chemical potential $\mu$ moves from positive (BCS, $\mu \approx E_F$) through zero to negative (BEC, $\mu < 0$) with no phase transition in between [D29-B112–B116, see bibliography]. The experimental realization in ultracold Fermi gases — Feshbach-resonance tuning of the scattering length across unitarity (Regal et al. 2004 [D29-B115]; Bartenstein et al. 2004 [D29-B114]; Zwierlein et al. 2005 [D29-B113]) — turned the crossover into a precision laboratory (Level A; src: [D29-B112]–[D29-B116]).

### 2.7.2 Topological superconductivity theory

In 2000, Nicholas Read and Dmitry Green classified paired states in two dimensions and showed that chiral p+ip superconductors host Majorana zero modes and obey non-Abelian statistics [D29-B90]. Alexei Kitaev showed in 2001 that a one-dimensional spinless p-wave superconductor — the **Kitaev chain** — hosts unpaired Majorana modes at its ends [D29-B91], [D29-B92]. Liang Fu and Charles Kane proposed realizing topological superconductivity by proximity-coupling a conventional superconductor to a topological insulator [D29-B93]; Yuval Oreg, Gil Refael, and Felix von Oppen proposed the semiconductor-nanowire scheme with spin-orbit coupling and Zeeman field [D29-B94]. These are established *theory* (Level A; src: [D29-B90]–[D29-B94], [D29-B96]–[D29-B99]).

### 2.7.3 Majorana experiments — and their contested status

In 2012, Leo Kouwenhoven's group reported zero-bias conductance peaks in InSb nanowires coupled to NbTiN superconductors, interpreted as Majorana zero modes [D29-B95]. Subsequent experiments produced many similar claims — but also many mundane explanations (Kondo resonances, disorder-induced Andreev bound states, trivial zero-energy modes). As of the 2026 cutoff, **no experiment has unambiguously demonstrated non-Abelian statistics or a topological qubit** (Level D/E; src: [D29-B95], flagged notes [D29-B195], [D29-B98]).

### 2.7.4 Hydrides and the high-pressure frontier

Ashcroft's 1968 proposal that metallic hydrogen would be a high-temperature superconductor [D29-B120] remained unfulfilled for pure hydrogen — but hydrogen-rich compounds under megabar pressure delivered: Drozdov, Eremets, Troyan, Ksenofontov, and Shylin reported superconductivity at 203 K in H₃S at 155 GPa (*Nature* 525, 73, 2015) [D29-B117]; Somayazulu et al. and Drozdov et al. reported superconductivity near 250–260 K in LaH₁₀ at ~170–200 GPa (*Physical Review Letters* 122, 027001 and *Nature* 569, 528, 2019) [D29-B118], [D29-B119, flagged]. These are reproducible in diamond-anvil cells (Level B/C; src: [D29-B117], [D29-B118], [D29-B121]) but their mechanism and practical relevance are debated (Level C/D; flagged note [D29-B198]).

### 2.7.5 Moiré and two-dimensional superconductivity

In 2018, Pablo Jarillo-Herrero's group reported superconductivity in magic-angle twisted bilayer graphene (*Nature* 556, 43) [D29-B126], followed by related reports in other moiré systems [D29-B127]. The mechanism is unknown (Level D; flagged note [D29-B196]). Monolayer FeSe on SrTiO₃ showed interface-enhanced superconductivity with possible $T_c$ above 65–100 K [D29-B81]. TMD Ising superconductors, gate-induced superconductivity, and nickelates (Li et al. 2019, *Nature* 572, 624 [D29-B88]; Sun et al. 2023, *Nature* 621, 493 [D29-B89]) completed the new-materials landscape (Level B/C/D; flagged note [D29-B197]).

## 2.8 Historical controversies and misattributions

The history of superconductivity is unusually rich in priority disputes and later revisions, and honesty about them is part of the discipline's pedagogy:

- **Onnes vs. the mercury priority.** Onnes's 1911 measurement is universally credited, but the "sudden disappearance" language conceals that his sample was a soft, impure superconductor with a rounded transition; the sharp transition in pure mercury was demonstrated by later workers. The credit is Onnes's regardless — the phenomenon and the apparatus were his (Level A; src: [D29-B01], [D29-B02]).
- **London vs. Ginzburg–Landau.** Fritz London's 1935–38 theory and the Ginzburg–Landau 1950 theory are often conflated. They are *not* the same: London is a phenomenological electrodynamics with no order parameter; GL is a Landau theory of a complex order parameter that *derives* the London equations in the appropriate limit. GL was initially dismissed by Landau himself as "incorrect" — a famous misjudgment (Level A; src: [D29-B04], [D29-B05], [D29-B06]).
- **Anderson–Higgs mechanism.** The "Higgs mechanism" of particle physics — the photon acquiring mass inside a superconductor — was described by Philip Anderson in 1963 and by Peter Higgs independently in the same year; Yoichiro Nambu's earlier work on spontaneous symmetry breaking provided the framework. The attribution is genuinely shared, and "Anderson–Higgs mechanism" is the correct term in the superconductivity literature (Level A; src: [D29-B05], [D29-B15]).
- **BCS vs. Gor'kov/Nambu.** BCS is the *result*; Gor'kov's Green's functions and Nambu's symmetry-breaking formulation are the *framework* that made the result general. All three are essential and all are credited (Level A; src: [D29-B10], [D29-B11], [D29-B14], [D29-B15]).
- **Cuprate mechanism.** Anderson's resonating-valence-bond (RVB) proposal, spin-fluctuation theories (Monthoux–Pines–Lonzarich), stripe/intertwined-order theories, and quantum-critical scenarios are all live proposals with partial evidence; none is established (Level C/D; src: [D29-B58], [D29-B59], [D29-B61], [D29-B74], [D29-B75]).
- **Sr₂RuO₄ triplet vs. singlet.** The 2019 NMR Knight-shift data of Pustogow et al. argued against triplet pairing; the community has not converged. Current status: contested (Level D; src: [D29-B125], flagged note [D29-B194]).
- **Hydride reproducibility.** The H₃S and LaH₁₀ records are reproducible in specialist labs, but the room-temperature claims (Dias–Silvera 2020, retracted 2022 [D29-B122]; LK-99 2023, failed replication [D29-B123]; Lu–N–H 2023, disputed [D29-B124]) are all Level E and must not be cited as established.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

## 3.1 Basic quantities

### 3.1.1 Critical temperatures and fields

**Critical temperature $T_c$** is the temperature below which the superconducting phase is thermodynamically stable at zero field. It ranges from $\sim 1\ \mathrm{mK}$ (superfluid $^3$He, ultracold Fermi gases) through $\sim 10\ \mathrm{K}$ (conventional metals) to $\sim 138\ \mathrm{K}$ (ambient-pressure cuprates) and $\sim 250\ \mathrm{K}$ (hydrides under megabar pressure) (Level A; src: [D29-B136], [D29-B118]).

**Critical fields.** A type-I superconductor has a single thermodynamic critical field $B_c$; a type-II superconductor has a lower critical field $B_{c1}$ (below which the Meissner state persists) and an upper critical field $B_{c2}$ (above which superconductivity is destroyed) (Level A; src: [D29-B13], [D29-B138]). The **surface critical field** $B_{c3} = 1.695\,B_{c2}$ marks the nucleation of surface superconductivity above $B_{c2}$ (Saint-James–de Gennes; Level A; src: [D29-B138]).

### 3.1.2 Coherence length and penetration depth

Two length scales govern all of superconducting phenomenology. The **BCS coherence length** $\xi_0 = \hbar v_F/(\pi\Delta_0)$ is the size of a Cooper pair — the distance over which two paired electrons remain correlated (Level A; src: [D29-B10], [D29-B137]). The **penetration depth** $\lambda$ is the distance over which magnetic fields and supercurrents are screened (London $\lambda_L$ at $T = 0$; temperature-dependent $\lambda(T)$) (Level A; src: [D29-B04], [D29-B05]). The **Ginzburg–Landau coherence length** $\xi_{GL}(T) = \xi_{GL}(0)/\sqrt{1-T/T_c}$ diverges at $T_c$ — it is *not* the same as $\xi_0$ (Level A; src: [D29-B06], [D29-B138]).

### 3.1.3 Ginzburg–Landau parameter and type classification

The ratio $\kappa = \lambda/\xi$ classifies superconductors: $\kappa < 1/\sqrt{2}$ is type-I (flux expulsion, first-order transition at $B_c$); $\kappa > 1/\sqrt{2}$ is type-II (vortex state between $B_{c1}$ and $B_{c2}$) (Level A; src: [D29-B06], [D29-B13], [D29-B138]). Real type-II materials have $\kappa \gg 1$.

### 3.1.4 Superfluid density and condensate fraction

The **superfluid density** $n_s$ is the density of electrons (or helium atoms) participating in the condensate — the quantity that enters the London penetration depth and the Uemura plot (Level A; src: [D29-B05], [D29-B51]). In superfluid $^4$He, the **condensate fraction** $n_0/n \approx 0.1$ at $T = 0$ — interactions deplete the condensate far below 100% (Level A; src: [D29-B156]). In ultracold Fermi gases, the condensate fraction is measured by rapid ramp to the BEC side (Level A; src: [D29-B112]–[D29-B116]).

### 3.1.5 Pairing gap and gap symmetry

The **pairing gap** $\Delta$ is the minimum energy required to create a single-particle excitation out of the condensate — the energy needed to break a Cooper pair. In BCS weak coupling, $2\Delta_0/k_BT_c = 3.53$ — a ratio that is *not* universal (strong coupling, anisotropy, and unconventional pairing all modify it) (Level A for BCS; Level B/C for deviations; src: [D29-B10], [D29-B136]). **Gap symmetry** is labeled by the angular momentum $l$ and spin state: s-wave ($l=0$, singlet), p-wave ($l=1$, triplet), d-wave ($l=2$, singlet), f-wave ($l=3$, triplet); nodes (zeros) in the gap produce power-law temperature dependences in thermodynamic and transport quantities (Level A; src: [D29-B137], [D29-B128]).

## 3.2 Phase and transition concepts

### 3.2.1 Phase diagram

A superconductor is defined by a **critical surface** $T_c(x, p, B)$ in the space of doping/composition $x$, pressure $p$, and magnetic field $B$. The shape of this surface — dome, kinks, competing orders — encodes the pairing mechanism more faithfully than any single measurement (Level A; src: [D29-B58], [D29-B78]).

### 3.2.2 Second-order transition at $T_c$

The transition at $T_c$ is second-order in zero field (continuous order parameter, no latent heat) with a specific-heat jump $\Delta C/C = 1.43$ in BCS weak coupling (Level A; src: [D29-B10], [D29-B136]). Critical exponents are those of the 3D XY universality class — the same as for the superfluid lambda transition — because the order parameter is a complex scalar with U(1) symmetry (Level A; src: [D29-B136], [D29-B156]).

### 3.2.3 First-order transitions

Several transitions in the superconducting phase diagram are first-order: the vortex-lattice melting transition in high-$T_c$ cuprates, the FFLO transition (if realized), and the $^3$He A↔B transition (Level A; src: [D29-B38], [D29-B30], [D29-B100]).

### 3.2.4 Quantum phase transitions

At $T = 0$, tuning parameters (pressure, doping, magnetic field) can drive transitions between superconducting and non-superconducting ground states — **superconductor–insulator transitions**, **BEC–BCS crossovers** (smooth, no transition at unitarity), and magnetic quantum-critical-point-adjacent superconductivity (Level A for existence; Level C/D for mechanism; src: [D29-B78], [D29-B112]–[D29-B116]).

### 3.2.5 Kosterlitz–Thouless transition

In two dimensions (thin films, layered systems), the superconducting transition is a **Berezinskii–Kosterlitz–Thouless (BKT) transition**: vortex–antivortex pairs unbind at $T_{KT}$, and the superfluid stiffness jumps discontinuously to the universal value $\rho_s(T_{KT}^-) = (2/\pi)(k_BT_{KT}m^2/\hbar^2)$ — the **Nelson–Kosterlitz universal jump** (Level A; src: [D29-B109], [D29-B110], [D29-B41]).

## 3.3 Pairing and order-parameter concepts

### 3.3.1 Cooper instability

The **Cooper instability** is the instability of the Fermi sea to an arbitrarily weak attractive interaction — the mechanism by which two electrons form a bound pair (Level A; src: [D29-B09]).

### 3.3.2 Spin singlet vs triplet; even- vs odd-frequency pairing

**Spin singlet** pairs have total spin $S = 0$ (antisymmetric spin function); **spin triplet** pairs have $S = 1$ (symmetric spin function). For a translationally invariant superconductor, singlet pairs have even-parity (s, d) orbital symmetry and triplet pairs have odd-parity (p, f) — but in non-centrosymmetric or nonequilibrium systems, **odd-frequency pairing** (pair amplitude odd in Matsubara frequency) can occur, with no confirmed bulk experimental signature as of 2026 (Level A for symmetry rules; Level D for odd-frequency; src: [D29-B137], flagged note [D29-B200]).

### 3.3.3 Gap symmetry classification

**Isotropic s-wave** ($\Delta_k = \Delta_0$, no nodes) describes conventional superconductors. **Anisotropic s-wave** and **extended s-wave** have momentum-dependent magnitude but no sign change. **d-wave** ($d_{x^2-y^2}$, B₁g) has four line nodes and a sign change — the cuprate pairing state. **p-wave** ($p_x + ip_y$, chiral) is the proposed state of Sr₂RuO₄ and superfluid $^3$He-A. **f-wave** appears in $^3$He-B and UPt₃ (Level A for classification; Level B for specific assignments; src: [D29-B52], [D29-B63], [D29-B100], [D29-B128]).

### 3.3.4 Multi-gap superconductivity

**Multi-gap superconductivity** occurs when multiple bands cross the Fermi level and each develops its own gap — MgB₂ (two gaps), iron pnictides (multiple pockets), UPt₃ (multi-component). Interband coupling and the **Leggett mode** (relative phase oscillation between gaps) are distinctive signatures (Level A for MgB₂; Level B for pnictides; src: [D29-B82], [D29-B83], [D29-B78]).

### 3.3.5 Unconventional pairing taxonomy

**Conventional** = phonon-mediated, spin-singlet s-wave (BCS/Eliashberg). **Unconventional** = anything else — different pairing boson (spin fluctuations, valence fluctuations, excitons), different symmetry (d, p), or both. The taxonomy is by *mechanism* and *symmetry*, not by $T_c$ — MgB₂ is conventional despite $T_c = 39\ \mathrm{K}$ (Level A; src: [D29-B82], [D29-B83]).

## 3.4 Vortex concepts

### 3.4.1 Abrikosov vortex

The Abrikosov vortex is a topological defect: a normal core of radius $\sim \xi$ carrying one flux quantum $\Phi_0 = h/2e$, surrounded by circulating supercurrents decaying over $\lambda$ (Level A; src: [D29-B13], [D29-B138]).

### 3.4.2 Vortex lattice, liquid, and glass

At low fields and temperatures, vortices form a **triangular lattice** (Abrikosov). At high fields or temperatures, the lattice melts into a **vortex liquid**; disorder can pin the liquid into a **vortex glass** (Fisher, 1989) — a distinct thermodynamic phase with zero linear resistance but no lattice order (Level A; src: [D29-B45], [D29-B46], [D29-B38]).

### 3.4.3 Vortex bound states

The Caroli–de Gennes–Matricon states are discrete quasiparticle bound states in the vortex core, with energies $E_n \approx (n+1/2)\Delta_0^2/E_F$ — observable by STM as a zero-bias conductance peak in the core (Level A for theory; Level B for observation; src: [D29-B136], [D29-B138]).

### 3.4.4 Half-quantum vortices and fractional vortices

In systems with multi-component order parameters (³He-A, Sr₂RuO₄ candidate), **half-quantum vortices** carrying $\Phi_0/2$ can exist (Level A for theory; Level B for ³He-A; Level D for Sr₂RuO₄; src: [D29-B103], [D29-B102, flagged], [D29-B66]).

## 3.5 Josephson and device concepts

### 3.5.1 Josephson phase and relations

The **Josephson phase** $\varphi$ is the gauge-invariant phase difference across a weak link. The Josephson relations $I = I_c\sin\varphi$ and $V = (\hbar/2e)\,d\varphi/dt$ are exact for a point contact (Level A; src: [D29-B23], [D29-B24], [D29-B146]).

### 3.5.2 Junction types

**SIS** (superconductor–insulator–superconductor, tunnel junctions), **SNS** (superconductor–normal–superconductor, proximity-coupled), **SFS** (superconductor–ferromagnet–superconductor, π-junctions), **dayem bridges** (constriction weak links), **SQUIDs** (interferometers) — each has distinct $I$–$V$ characteristics and applications (Level A; src: [D29-B145], [D29-B146]).

### 3.5.3 SQUID operation

A DC-SQUID is a superconducting loop with two Josephson junctions; its critical current is modulated by the flux through the loop with period $\Phi_0$, giving flux-to-voltage transfer and the basis of all SQUID magnetometry (Level A; src: [D29-B147], [D29-B146]).

### 3.5.4 Proximity effect and Andreev reflection

The **proximity effect** is the leakage of superconducting correlations into a normal metal over a length $\sim \xi_N$; in a ferromagnet the correlations are oscillatory and decay over $\xi_F$ (Level A; src: [D29-B138]). **Andreev reflection** — the conversion of a normal electron into a retroreflected hole at an N–S interface — is the microscopic mechanism of the proximity effect and the basis of Andreev spectroscopy (Level A; src: [D29-B28], [D29-B130]).

### 3.5.5 RCSJ model

The **resistively and capacitively shunted junction (RCSJ) model** describes a Josephson junction as $I = I_c\sin\varphi + V/R + C\,dV/dt$, with the **Stewart–McCumber parameter** $\beta_c = 2eI_cR^2C/\hbar$ controlling hysteresis (Level A; src: [D29-B146], [D29-B145]).

## 3.6 Superfluid concepts

### 3.6.1 Two-fluid model

The two-fluid model describes a superfluid as a mixture of an inviscid **superfluid component** (density $\rho_s$) and a viscous **normal component** (density $\rho_n$), with $\rho_s + \rho_n = \rho$; it explains the fountain effect, second sound, and the vanishing of viscosity below $T_c$ (Level A; src: [D29-B156], [D29-B105]).

### 3.6.2 Condensate fraction and excitation spectrum

The **condensate fraction** $n_0/n$ is the fraction of particles in the zero-momentum condensate. The excitation spectrum of superfluid $^4$He has a phonon branch at low $k$ and a **roton minimum** at $k \approx 1.9\ \mathrm{nm^{-1}}$ with energy $\Delta_r \approx 8.6\ \mathrm{K}$ — a feature unique to strongly interacting bosons (Level A; src: [D29-B156]).

### 3.6.3 Quantized circulation and vortices

**Quantized circulation** $\kappa = h/m$ (Onsager–Feynman) is the defining topological constraint of a superfluid: the circulation around any closed loop is quantized in units of $h/m_4$ for $^4$He or $h/2m_3$ for $^3$He (Level A; src: [D29-B107], [D29-B156]). **Quantized vortices** are the topological defects carrying this circulation, with cores of atomic dimensions in $^4$He (Level A; src: [D29-B107], [D29-B157]).

### 3.6.4 $^3$He A/B phases, textures, and topology

Superfluid $^3$He has two phases: **A** (chiral p-wave, axial, time-reversal-breaking, with Weyl points in the gap) and **B** (BW state, isotropic p-wave, time-reversal-invariant). **Textures** are spatial variations of the order parameter; **skyrmions** are topological spin textures; **half-quantum vortices** carry half the circulation quantum (Level A; src: [D29-B100], [D29-B101], [D29-B103], [D29-B158]).

### 3.6.5 BEC–BCS crossover

The **BEC–BCS crossover** describes the smooth evolution from BCS pairing (weak coupling, large pairs) to BEC (strong coupling, molecular condensate) as the interaction strength increases; at **unitarity** (infinite scattering length) the system is scale-invariant with universal properties (Level A; src: [D29-B112]–[D29-B116], [D29-B149]).

## 3.7 Terminology distinctions table

| Term pair | Distinction |
|---|---|
| Superconductor vs perfect conductor | SC expels flux (Meissner); PC traps flux. SC is a thermodynamic phase; PC is a transport state. |
| Superconductor vs superfluid | SC = charged condensate, couples to EM, Meissner effect. SF = neutral condensate, quantized circulation, no Meissner. |
| Type-I vs type-II | κ < 1/√2 vs κ > 1/√2; flux expulsion vs vortex state. |
| BCS vs Eliashberg | BCS = weak-coupling, instantaneous interaction. Eliashberg = strong-coupling, frequency-dependent. |
| s-wave vs d-wave vs p-wave | Gap symmetry: isotropic vs nodal sign-changing vs chiral triplet. |
| Conventional vs unconventional | Phonon-mediated singlet s-wave vs anything else. |
| Cooper pair vs Bose molecule | Extended pair (ξ ≫ lattice) vs tightly bound molecule; BCS vs BEC limit. |
| Vortex vs fluxon vs flux quantum | Topological defect vs soliton excitation vs the quantum h/2e itself. |
| Penetration depth vs coherence length | λ = EM screening length; ξ = pair size / order-parameter healing length. |
| Pseudogap vs superconducting gap | Pseudogap = partial gap above T_c, no phase coherence; SC gap = full gap below T_c with phase coherence. |
| T* vs T_c | Pseudogap onset vs superconducting transition — distinct temperatures. |
| Competing order vs pairing | Competing order suppresses SC; pairing creates it. |

## 3.8 Common misconceptions catalog

The following misconceptions recur in the literature and are corrected here (see also RECON §10):

1. "Zero resistance" means literally zero — it means below measurement resolution ($\rho < 10^{-20}\ \Omega\cdot\mathrm{m}$ vs normal $\sim 10^{-8}$) (Level A; src: [D29-B136]).
2. The Meissner effect is the same as perfect conductivity — it is not; it is flux *expulsion*, not flux *trapping* (Level A; src: [D29-B03]).
3. London theory derives $\lambda_L$ from first principles — it does not; it is phenomenological (Level A; src: [D29-B04]).
4. BCS predicts s-wave for all superconductors — it predicts s-wave for *phonon-mediated* superconductors only (Level A; src: [D29-B10]).
5. The cuprate gap has the BCS ratio 3.53 — it does not; d-wave and strong coupling modify it (Level A; src: [D29-B52]).
6. The pseudogap is the superconducting gap above T_c — it is a distinct phenomenon (Level A; src: [D29-B55], [D29-B60]).
7. Flux quantization h/2e proves the pairing mechanism — it proves *pairing*, not the mechanism (Level A; src: [D29-B21], [D29-B22]).
8. ξ_0 and ξ_GL are the same — they are not; ξ_GL diverges at T_c, ξ_0 does not (Level A; src: [D29-B138]).
9. λ and ξ have the same temperature dependence — they do not; λ diverges, ξ→0 near T_c (Level A; src: [D29-B138]).
10. Type-II criterion κ > 1 is correct — it is κ > 1/√2 (Level A; src: [D29-B06]).
11. J_c is a thermodynamic quantity — it is not; it depends on pinning and history (Level A; src: [D29-B44]).
12. Vortex lattice melting is always first-order — in 2D it is BKT (Level A; src: [D29-B41], [D29-B109]).
13. Ambegaokar–Baratoff holds at all temperatures — it is a T=0 SIS result (Level A; src: [D29-B26]).
14. Proximity effect in ferromagnets is the same as in normal metals — it is oscillatory and short-ranged (Level A; src: [D29-B138]).
15. ³He-A and ³He-B are the same phase — they are distinct phases with different order parameters (Level A; src: [D29-B100]).
16. ³He superfluidity is BCS electron–phonon theory — it is p-wave Fermi-liquid pairing (Level A; src: [D29-B100], [D29-B101]).
17. ⁴He condensate fraction is 100% — it is ~10% at T=0 (Level A; src: [D29-B156]).
18. Second sound exists in superconductors — it does not in the same form (Level A; src: [D29-B156]).
19. BEC–BCS crossover has a phase transition at unitarity — it does not; it is smooth (Level A; src: [D29-B112]).
20. Exciton-polariton condensation is superconductivity — it is not (Level A; src: flagged note [D29-B205]).
21. Magnon condensation is superconductivity — it is not (Level A; src: flagged note [D29-B205]).
22. Cuprate stripes are the superconducting state — they are competing/intertwined order (Level A; src: [D29-B57], [D29-B61]).
23. d-wave symmetry implies the mechanism — it does not; mechanism is still unknown (Level A; src: [D29-B52], [D29-B58]).
24. Iron pnictides are single-band — they are multi-band (Level A; src: [D29-B78]).
25. MgB₂ is unconventional — it is conventional two-gap phonon-mediated (Level A; src: [D29-B82], [D29-B83]).
26. Organic SC are high-T_c — they are ≤ ~12 K (Level A; src: [D29-B85]).
27. Heavy-fermion SC has high T_c — it is mK–K range despite huge masses (Level A; src: [D29-B72]).
28. UPt₃ has one SC phase — it has three (Level A; src: [D29-B68]).
29. Nb₃Sn is a simple BCS superconductor — it has martensitic structural transitions (Level A; src: [D29-B143]).
30. Hydride superconductivity is ambient-pressure — it is megabar-pressure (Level A; src: [D29-B117], [D29-B118]).
31. Room-temperature ambient-pressure SC exists — it does not as of 2026-11-24 (Level A; src: flagged notes [D29-B193]–[D29-B198]).
32. Majorana zero modes are confirmed — they are not (Level D/E; src: flagged note [D29-B195]).
33. Sr₂RuO₄ is confirmed triplet — it is contested (Level D; src: flagged note [D29-B194]).
34. FFLO is confirmed in CeCoIn₅ — it is contested (Level D; src: flagged note [D29-B199]).
35. Odd-frequency pairing has a confirmed signature — it does not (Level D; src: flagged note [D29-B200]).
36. TBG superconductivity mechanism is known — it is unknown (Level D; src: flagged note [D29-B196]).
37. Nickelate mechanism is settled — it is debated (Level C/D; src: flagged note [D29-B197]).
38. Hydride mechanism is settled BCS — it is debated (Level C/D; src: flagged note [D29-B198]).
39. Light-induced superconductivity is equilibrium — it is transient (Level D; src: flagged note [D29-B203]).
40. Pseudogap TRSB is confirmed — it is contested (Level D; src: flagged note [D29-B202]).

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D29-Inst-02.md — Part 2 Part B (§§2.3 continuation–2.8, complete) and Part 3 (Fundamental Concepts & Terminology, §§3.1–3.8, complete).

**Word count:** ~7,000 words in this installment (recorded by `wc -w` at time of writing; target ~9,000 — this installment is somewhat under target; Parts 4–5 will compensate).

**Split point (binding for Installment 03):** Part 2 is now complete through §2.8. Part 3 is complete through §3.8. Part 4 (Mathematical Foundations) begins with §4.1 (mathematical toolkit recap) and §4.2 (many-body formalism: Nambu spinor, Gor'kov equations, Matsubara, BCS gap equation, Eliashberg equations).

**Next installment:** `installments/PHYS-D29-Inst-03.md` — Part 4 (§§4.1–4.8) and Part 5 (§§5.1–5.7), ~9,500 words estimated.

**Open flags carried forward:** (i) All room-temperature ambient-pressure claims are Level E; do not cite as established. (ii) Sr₂RuO₄ triplet assignment contested (Level D). (iii) Majorana zero-mode claims unconfirmed (Level D/E). (iv) FFLO contested (Level D). (v) Odd-frequency pairing no confirmed signature (Level D). (vi) TBG mechanism unknown (Level D). (vii) Nickelate mechanism debated (Level C/D). (viii) Hydride mechanism debated (Level C/D). (ix) Cuprate pseudogap TRSB contested (Level D). (x) Light-induced SC transient (Level D). (xi) All citations use keys [D29-Bnn] from `plan/BIBLIOGRAPHY.md`; no new references introduced. (xii) Bibliography gaps: no dedicated entry for Onsager 1949 circulation quantization, Saint-James–de Gennes 1964 surface superconductivity, or Tinkham's vortex chapters — these are cited through the monographs [D29-B136], [D29-B138] which contain them.
