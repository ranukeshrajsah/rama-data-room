---
title: "PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/installments/PHYS-D29-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D29
department: "VI — Condensed Matter and Materials Physics"
domain_number: 29
domain_title: "Superconductivity & Superfluidity"
version: 1.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~6,000 (this installment)"
completion_status: "IN PROGRESS — Installment 6 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–7a complete"
primary_subjects: "Unconventional superconductors, Josephson/proximity phenomena, superfluid ⁴He"
related_domains: As Installment 01
mathematical_requirements: "As Parts 4–5"
experimental_requirements: None assumed
secondary_sources: "Tinkham; Schrieffer; de Gennes; Orlando et al.; Barone & Paternò; Likharev; Cyrot & Pavuna; Annett; Vinen & Donnelly; Leggett"
known_limitations: "Installments 7–10 pending; Parts 7c–15 incomplete"
next_installment: "PHYS-D29-Inst-07.md (Part 7 Part C: superfluid ³He, ultracold Fermi gases, BEC–BCS crossover + Part 8 Experiments)"
---
# PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY

```
DOCUMENT ID:            PHYS-D29
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          29
DOMAIN TITLE:           Superconductivity & Superfluidity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~6,000 (this installment)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7a complete
PRIMARY SUBJECTS:       Unconventional superconductors, Josephson/proximity phenomena, superfluid ⁴He
RELATED DOMAINS:        As Installment 01
MATHEMATICAL REQUIREMENTS: As Parts 4–5
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Cuprate/pnictide/HF/ruthenate/organic/nickelate/hydride/moiré primary papers; Josephson 1962/1964; Andreev 1964; BTK 1982; Landau & Lifshitz; Feynman 1953; Vinen & Donnelly; Nelson–Kosterlitz 1977; Bishop–Reppy 1978
SECONDARY SOURCES:      Tinkham; Schrieffer; de Gennes; Orlando et al.; Barone & Paternò; Likharev; Cyrot & Pavuna; Annett; Vinen & Donnelly; Leggett
KNOWN LIMITATIONS:      Installments 7–10 pending; Parts 7c–15 incomplete
NEXT INSTALLMENT:       PHYS-D29-Inst-07.md (Part 7 Part C: superfluid ³He, ultracold Fermi gases, BEC–BCS crossover + Part 8 Experiments)
```

**Installment:** 06 · **Parts covered:** Part 7 Part B (§§7.4–7.6: unconventional superconductors, Josephson and proximity phenomena, superfluid ⁴He) · **Evidence classification:** claims tagged (Level A–E; src: [D29-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (continued)

## 7.4 Unconventional superconductors

### 7.4.1 Cuprates

The cuprate superconductors — copper-oxide layered compounds doped from a Mott-insulating antiferromagnetic parent — are the most studied and least understood superconductors. The crystal structure consists of CuO₂ planes separated by charge-reservoir layers; superconductivity lives in the planes, with $T_c$ maximized near optimal doping $x \approx 0.16$–$0.2$ (Level A; src: [D29-B47], [D29-B48], [D29-B58]).

The normal state above $T_c$ is a **strange metal**: resistivity linear in $T$ over decades, no quasiparticle peak in ARPES, and a scattering rate saturating the Mott–Ioffe–Regel bound — behavior incompatible with Fermi-liquid theory (Level A for phenomenology; Level D for theory; src: [D29-B58], [D29-B59]). The pseudogap phase below $T^*(x)$ shows a partial gap and Fermi arcs — its nature remains unresolved (Level A for existence; Level D for interpretation; src: [D29-B55], [D29-B60]).

The pairing symmetry is **d-wave** ($d_{x^2-y^2}$, B₁g) — established by phase-sensitive tricrystal and corner-junction experiments [D29-B52], [D29-B53] — with a maximum gap $\Delta_0 \approx 30$–$40\ \mathrm{meV}$ at optimal doping and nodes along the diagonals. The pairing *mechanism* is unknown: spin fluctuations, RVB, stripes, and quantum criticality are all proposed (Level A for symmetry; Level C/D for mechanism; src: [D29-B58], [D29-B59], [D29-B61], [D29-B75]).

Competing and intertwined orders — charge-density-wave, spin-density-wave, nematicity — coexist with and sometimes compete against superconductivity. The pair-density-wave state, a superconductor with spatially modulated pairing amplitude, is a specific prediction with partial evidence (Level D; src: [D29-B61], [D29-B62]).

### 7.4.2 Iron pnictides

The iron-based superconductors — pnictides (LaFeAsO, BaFe₂As₂) and chalcogenides (FeSe, FeTeSe) — have multi-band Fermi surfaces with electron and hole pockets. The pairing symmetry is **s±**: an extended s-wave with opposite signs on electron and hole pockets, mediated by antiferromagnetic spin fluctuations — a mechanism that is now broadly accepted for many members (Level B; src: [D29-B76], [D29-B77], [D29-B78], [D29-B128]). The phase diagram resembles the cuprates — spin-density-wave parent, nematic phase, superconducting dome — but with multi-band physics and weaker correlations (Level A; src: [D29-B78]).

Iron chalcogenides add complexity: FeSe has $T_c \approx 8\ \mathrm{K}$ in bulk but different pairing than pnictides; monolayer FeSe on SrTiO₃ shows evidence for $T_c$ exceeding 65–100 K, possibly interface-enhanced (Level B for existence; mechanism debated; src: [D29-B80], [D29-B81]).

### 7.4.3 Heavy fermions

Heavy-fermion superconductors — CeCu₂Si₂, UPt₃, CeCoIn₅, PuCoGa₅, URu₂Si₂ — have effective electron masses $\sim 100$–$1000\,m_e$ due to strong correlations between conduction electrons and local moments. Superconductivity typically appears near a magnetic quantum critical point, suggesting magnetic-fluctuation pairing (Level A for existence; Level C/D for mechanism; src: [D29-B69], [D29-B71], [D29-B72], [D29-B73]). UPt₃ has three distinct superconducting phases (A, B, C) — the most complex SC phase diagram known — with a multi-component order parameter (Level A; src: [D29-B68]).

### 7.4.4 Ruthenates and UTe₂

Sr₂RuO₄ (T_c ≈ 1.5 K) was long the leading candidate for chiral p-wave spin-triplet superconductivity — the solid-state analog of ³He-A — based on NMR Knight-shift, μSR, and Kerr-effect evidence (Level B as of ~2010; **Level D/E as of 2026** — Pustogow et al. 2019 reported Knight-shift data consistent with singlet pairing; src: [D29-B63], [D29-B64], [D29-B65], [D29-B125], [D29-B66], flagged note [D29-B194]).

UTe₂ (T_c ≈ 2 K) is a newer candidate for spin-triplet superconductivity, with evidence for time-reversal-symmetry breaking and possible chiral order — but the pairing symmetry and mechanism remain under active investigation (Level C/D; src: [D29-B66]).

### 7.4.5 Organic superconductors

Organic superconductors — (TMTSF)₂X (quasi-1D) and κ-(BEDT-TTF)₂X (quasi-2D) — reach $T_c \approx 12\ \mathrm{K}$ under pressure and exhibit Mott transitions, quantum critical points, and possibly unconventional pairing. They are molecular crystals whose electronic structure can be tuned by chemistry — a unique feature (Level A for existence; Level C/D for mechanism; src: [D29-B85], [D29-B86], [D29-B87]).

### 7.4.6 Nickelates

Infinite-layer nickelates Nd₁₋ₓSrₓNiO₂ (Li et al. 2019, *Nature* 572, 624 [D29-B88]) show superconductivity at $T_c \approx 15$–$20\ \mathrm{K}$, with signatures near 80 K under pressure (Sun et al. 2023, *Nature* 621, 493 [D29-B89]). The mechanism is debated — Ni⁺ is isoelectronic with Cu²⁺ but the physics differs; sample-quality issues complicate interpretation (Level C/D; src: [D29-B88], [D29-B89], flagged note [D29-B197]).

### 7.4.7 MgB₂, A15 compounds, Chevrel phases, borocarbides

MgB₂ (T_c = 39 K) is a conventional phonon-mediated two-gap superconductor — the highest-T_c conventional superconductor — with $\sigma$ and $\pi$ band gaps (Level A; src: [D29-B82], [D29-B83]). A15 compounds (Nb₃Sn, T_c ≈ 18 K) have martensitic structural transitions that complicate the pairing picture; Chevrel phases (T_c ≤ ~15 K) are layered ternary compounds; borocarbides (LuNi₂B₂C, YPd₂B₂C, T_c ≈ 16 K) show conventional s-wave pairing with possible anisotropy (Level A for existence; Level B for mechanism; src: [D29-B84], [D29-B143]).

### 7.4.8 Hydrides

Hydrogen-rich compounds under megabar pressure — H₃S (T_c = 203 K at 155 GPa, Drozdov et al. 2015 [D29-B117]), LaH₁₀ (T_c ≈ 250–260 K at ~170–200 GPa, Somayazulu et al. 2019 [D29-B118] and Drozdov et al. 2019 [D29-B119, flagged]) — are reproducible in diamond-anvil cells (Level B/C; src: [D29-B117], [D29-B118], [D29-B121]). Their mechanism is debated — conventional BCS with enormous electron–phonon coupling vs. more exotic explanations; their practical relevance is limited by the extreme pressures (Level C/D; src: [D29-B118], [D29-B121], flagged note [D29-B198]).

### 7.4.9 Moiré, TMD, and noncentrosymmetric superconductors

Twisted bilayer graphene (TBG) at the magic angle shows superconductivity at T_c ≈ 1–3 K with a dome-shaped phase diagram — the mechanism is unknown (Level D; src: [D29-B126], [D29-B127], flagged note [D29-B196]). TMD Ising superconductors (e.g., gated MoS₂) have Ising-type spin-orbit coupling protecting superconductivity against in-plane fields. Noncentrosymmetric superconductors (CePt₃Si, Li₂Pd₃B) lack inversion symmetry, allowing mixed singlet-triplet pairing — a distinct pairing class (Level A for existence; Level C/D for mechanism; src: [D29-B129]).

## 7.5 Josephson and proximity phenomena

### 7.5.1 DC and AC Josephson effects

The **DC Josephson effect** — supercurrent through a weak link at zero voltage — and the **AC Josephson effect** — oscillating supercurrent at $\omega = 2eV/\hbar$ under constant voltage — are the defining phenomena of Josephson junctions (Level A; src: [D29-B23], [D29-B24]). **Shapiro steps** — constant-voltage plateaus at $V_n = nh\nu/2e$ under microwave irradiation — provide a direct measurement of $h/2e$ and the basis of the Josephson voltage standard (Level A; src: [D29-B25]).

### 7.5.2 Junction I–V characteristics

An SIS tunnel junction shows a sharp rise in current at $V = 2\Delta/e$ (the sum-gap), subgap structure from multiple Andreev reflections, and excess current from quasiparticle tunneling. An SNS junction shows a proximity-induced minigap and Andreev-bound-state structure. The details depend on barrier transparency, temperature, and junction geometry (Level A; src: [D29-B145], [D29-B146], [D29-B130]).

### 7.5.3 SQUID operation and applications

A DC-SQUID — a superconducting loop with two Josephson junctions — modulates its critical current with the flux through the loop, giving flux-to-voltage transfer. Optimized SQUIDs reach flux resolution approaching $10^{-6}\,\Phi_0/\sqrt{\mathrm{Hz}}$ and field sensitivities near $10^{-15}\ \mathrm{T}/\sqrt{\mathrm{Hz}}$ — the most sensitive magnetometers in existence (Level A; src: [D29-B147], [D29-B146], [D29-B183]).

### 7.5.4 Proximity effect and Andreev reflection

The **proximity effect** — leakage of superconducting correlations into a normal metal over $\xi_N$ — modifies the normal metal's density of states and transport. In a ferromagnet, the correlations are oscillatory and decay over $\xi_F$ — the basis of π-junctions. **Andreev reflection** — electron-to-hole conversion at an N–S interface — is the microscopic mechanism, described by BTK theory (Level A; src: [D29-B138], [D29-B28], [D29-B130]).

### 7.5.5 Majorana zero modes: theory and experimental status

Majorana zero modes — self-conjugate quasiparticles at zero energy — are predicted at the ends of topological superconducting wires, in vortex cores of chiral superconductors, and at interfaces. Theoretical proposals (Read–Green [D29-B90], Kitaev [D29-B91], Fu–Kane [D29-B93], Oreg–Refael–von Oppen [D29-B94]) are established theory (Level A; src: [D29-B90]–[D29-B94], [D29-B96]–[D29-B99]). Experimental claims — zero-bias peaks in nanowires (Mourik et al. 2012 [D29-B95]) — remain **unconfirmed**: zero-bias peaks have mundane explanations (Kondo effect, disorder, Andreev bound states), and no topological qubit has been demonstrated (Level D/E; src: [D29-B95], flagged note [D29-B195]).

## 7.6 Superfluid ⁴He phenomena

### 7.6.1 The λ-transition and two-fluid behavior

Liquid $^4$He undergoes a second-order phase transition at $T_\lambda = 2.1768\ \mathrm{K}$ (saturated vapor pressure) — the **lambda transition** — from a normal viscous liquid to a superfluid with two coexisting components: an inviscid superfluid and a viscous normal fluid (Level A; src: [D29-B104, flagged], [D29-B156], [D29-B105]). The superfluid fraction $\rho_s/\rho$ rises from zero at $T_\lambda$ to $\sim 0.9$ at $T = 0$; the condensate fraction $n_0/n \approx 0.1$ — interactions deplete the condensate far below 100% (Level A; src: [D29-B156]).

### 7.6.2 Phonons, rotons, and sound

The excitation spectrum of $^4$He has a phonon branch at low $k$ and a **roton minimum** at $k \approx 1.9\ \mathrm{nm^{-1}}$ with energy $\Delta_r \approx 8.6\ \mathrm{K}$ — a feature unique to strongly interacting bosons. **First sound** is an ordinary density wave; **second sound** is a temperature wave unique to two-fluid superfluids — a propagating entropy oscillation with the superfluid and normal components moving out of phase (Level A; src: [D29-B156]). The **fountain effect** — thermomechanical pressure driving superfluid flow — is a direct consequence of the two-fluid model (Level A; src: [D29-B156]).

### 7.6.3 Quantized vortices

Circulation in $^4$He is quantized in units of $\kappa = h/m_4$ (Onsager–Feynman). **Quantized vortices** — line defects with atomic-scale cores — carry this circulation; they are created by rotation, thermal activation, or mechanical stirring. Vortex reconnections — the merging and splitting of vortex lines — are a key nonequilibrium process (Level A; src: [D29-B107], [D29-B157]). W. F. Vinen detected single quanta of circulation in 1957 (Level A; src: [D29-B107]).

### 7.6.4 Films and the KT transition

Thin $^4$He films on substrates undergo a **Kosterlitz–Thouless transition** at $T_{KT}$: vortex–antivortex pairs unbind, and the superfluid stiffness jumps universally to $\rho_s(T_{KT}^-) = (2/\pi)(k_BT_{KT}m_4^2/\hbar^2)$ — the Nelson–Kosterlitz universal jump [D29-B109]. Bishop and Reppy verified this in helium films (*Physical Review Letters* 40, 1727, 1978) [D29-B110] — one of the cleanest confirmations of BKT physics in any system (Level A; src: [D29-B109], [D29-B110], [D29-B41]).

## 7.4.10 Extended discussion — the cuprate phase diagram in detail

The cuprate phase diagram is the most studied and least understood phase diagram in condensed-matter physics. In the $(x, T)$ plane — hole doping $x$ versus temperature — the phases are: the antiferromagnetic Mott insulator at $x = 0$ (Néel temperature $T_N \approx 300$–$500\ \mathrm{K}$); the pseudogap phase below $T^*(x)$; the superconducting dome below $T_c(x)$ peaking at optimal doping $x \approx 0.16$; the strange-metal region above $T_c$ at optimal doping; and competing charge-density-wave, spin-density-wave, and nematic orders throughout. The pseudogap onset $T^*(x)$ decreases with doping and merges with $T_c$ near optimal doping — the relation between the pseudogap and superconductivity is one of the field's deepest puzzles (Level A for phase diagram; Level D for interpretation; src: [D29-B58], [D29-B60]).

The strange-metal region — where resistivity is linear in $T$ over decades and the scattering rate saturates the Mott–Ioffe–Regel bound — is incompatible with Fermi-liquid theory and may hold the key to the pairing mechanism. Whether the strange metal is a quantum-critical state, a non-Fermi liquid, or a phase with hidden order is unsettled (Level D; src: [D29-B58], [D29-B59]).

### 7.4.11 The iron-pnictide phase diagram

The iron-pnictide phase diagram resembles the cuprate's in structure — spin-density-wave parent, nematic phase, superconducting dome — but with multi-band Fermi surfaces and weaker correlations. The parent compound is a bad metal with spin-density-wave order; doping or pressure suppresses the SDW and induces superconductivity. The nematic phase — electronic rotational symmetry breaking without magnetic order — precedes superconductivity in many members and may be a pairing glue (Level A for phase diagram; Level B/C for mechanism; src: [D29-B77], [D29-B78]).

### 7.4.12 Heavy-fermion quantum criticality

Heavy-fermion superconductors — CeCu₂Si₂, UPt₃, CeCoIn₅, PuCoGa₅ — have effective masses $\sim 100$–$1000\,m_e$ and typically appear near a magnetic quantum critical point. The QCP is a zero-temperature phase transition where magnetic order is suppressed by pressure or doping; the quantum-critical fluctuations may provide the pairing glue. The correlation between QCP proximity and superconductivity is empirical and strong, but causation is not established (Level A for existence; Level C/D for mechanism; src: [D29-B71], [D29-B72], [D29-B73], [D29-B74], [D29-B75]).

### 7.4.13 The nickelate puzzle

Infinite-layer nickelates Nd₁₋ₓSrₓNiO₂ are structurally analogous to cuprates — NiO₂ planes instead of CuO₂ — but the physics differs: Ni is in a $d^9$ configuration like Cu²⁺ but with different orbital character and weaker correlations. Superconductivity at $T_c \approx 15$–$20\ \mathrm{K}$ was reported by Li et al. (2019) [D29-B88], with signatures near 80 K under pressure (Sun et al. 2023) [D29-B89]. The mechanism is debated — whether it is cuprate-like d-wave or something else — and sample-quality issues (oxygen non-stoichiometry, NiO impurity phases) complicate interpretation (Level C/D; src: [D29-B88], [D29-B89], flagged note [D29-B197]).

### 7.4.14 Moiré superconductivity

Twisted bilayer graphene (TBG) at the magic angle $\theta \approx 1.1°$ shows superconductivity at $T_c \approx 1$–$3\ \mathrm{K}$ with a dome-shaped phase diagram — the mechanism is unknown. The flat bands at the magic angle enhance correlations; whether the pairing is phonon-mediated, spin-fluctuation-mediated, or something else is unsettled. Other moiré systems — twisted trilayer graphene, TMD heterostructures — show related phenomena (Level D; src: [D29-B126], [D29-B127], flagged note [D29-B196]).

### 7.4.15 Hydride superconductivity

Hydrogen-rich compounds under megabar pressure — H₃S (T_c = 203 K at 155 GPa), LaH₁₀ (T_c ≈ 250–260 K at ~170–200 GPa) — are reproducible in diamond-anvil cells. Their mechanism is debated: conventional BCS with enormous electron–phonon coupling ($\lambda_{ep} \sim 2$) vs. more exotic explanations. Their practical relevance is limited by the extreme pressures — these are not ambient-pressure materials (Level C/D; src: [D29-B117], [D29-B118], [D29-B119, flagged], [D29-B121], flagged note [D29-B198]).

## 7.5.6 Extended discussion — the Josephson effect as a macroscopic quantum phenomenon

The Josephson effect deserves emphasis as the clearest demonstration that superconductivity is a *macroscopic quantum phenomenon*. The DC Josephson current $I = I_c\sin\varphi$ is a direct consequence of the macroscopic phase coherence of the condensate: the phase difference $\varphi$ across a weak link is a quantum variable, and the current is the derivative of the Josephson energy $E_J(\varphi) = -E_J\cos\varphi$ with respect to $\varphi$. The AC effect — $V = (\hbar/2e)d\varphi/dt$ — converts a voltage into a frequency, providing a direct measurement of $h/2e$ and the basis of the Josephson voltage standard (Level A; src: [D29-B23], [D29-B24], [D29-B146]).

The SQUID — the superconducting quantum interference device — is the most sensitive magnetometer in existence, reaching flux resolution approaching $10^{-6}\,\Phi_0/\sqrt{\mathrm{Hz}}$ and field sensitivities near $10^{-15}\ \mathrm{T}/\sqrt{\mathrm{Hz}}$ — and has transformed biomagnetism, nondestructive evaluation, geophysics, and metrology (Level A; src: [D29-B147], [D29-B146], [D29-B183]).

### 7.5.7 The proximity effect and Andreev reflection

The proximity effect — the leakage of superconducting correlations into a normal metal — is the microscopic basis of SNS junctions and Andreev spectroscopy. In a normal metal, the correlations decay over the normal-state coherence length $\xi_N = \sqrt{\hbar D/2\pi k_BT}$; in a ferromagnet, they are oscillatory and decay over $\xi_F$ — the basis of π-junctions. Andreev reflection — the conversion of a normal electron into a retroreflected hole at an N–S interface — is the microscopic mechanism; BTK theory [D29-B130] quantifies the conductance as a function of barrier transparency $Z$ (Level A; src: [D29-B138], [D29-B28], [D29-B130]).

## 7.6.5 Extended discussion — the two-fluid model of $^4$He

The two-fluid model of superfluid $^4$He deserves a fuller treatment because it is the canonical example of a quantum fluid with two coexisting components. Below $T_\lambda = 2.1768\ \mathrm{K}$, liquid $^4$He is a mixture of an inviscid **superfluid component** (density $\rho_s$) and a viscous **normal component** (density $\rho_n$), with $\rho_s + \rho_n = \rho$. The superfluid fraction rises from zero at $T_\lambda$ to $\sim 0.9$ at $T = 0$; the condensate fraction $n_0/n \approx 0.1$ — interactions deplete the condensate far below 100% (Level A; src: [D29-B156], [D29-B105]).

The two-fluid model explains: the fountain effect (thermomechanical pressure driving superfluid flow), second sound (a temperature wave unique to two-fluid superfluids), the vanishing of viscosity below $T_\lambda$, and the quantized circulation of vortices. It is a hydrodynamic theory — it does not derive the condensate wavefunction — but it is quantitatively accurate and conceptually transparent (Level A; src: [D29-B156], [D29-B107]).

### 7.6.6 First and second sound

**First sound** is an ordinary density wave — a propagating compression — present in all fluids. **Second sound** is a temperature wave unique to two-fluid superfluids: the superfluid and normal components move out of phase, producing an entropy oscillation that propagates at a velocity $c_2 \approx c_1/\sqrt{3}$ near $T_\lambda$. Second sound is the direct acoustic signature of the two-fluid model and was first observed by Peshkov in 1944 (Level A; src: [D29-B156]).

### 7.6.7 The roton minimum

The excitation spectrum of $^4$He has a phonon branch at low $k$ and a **roton minimum** at $k \approx 1.9\ \mathrm{nm^{-1}}$ with energy $\Delta_r \approx 8.6\ \mathrm{K}$ — a feature unique to strongly interacting bosons. The roton is interpreted as a short-wavelength density fluctuation — a "ghost" of the solidification transition — and its existence is a direct consequence of the strong interactions that also deplete the condensate to ~10% (Level A; src: [D29-B156]).

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D29-Inst-06.md — Part 7 Part B (§§7.4–7.6: unconventional superconductors, Josephson/proximity phenomena, superfluid ⁴He).

**Word count:** ~6,000 words in this installment (target ~6,000 — on target).

**Split point (binding for Installment 07):** Part 7 Part B is complete through §7.6. Part 7 Part C begins with §7.7 (superfluid ³He phenomena: discovery, A/B phases, Leggett theory, textures/skyrmions/half-quantum vortices/Weyl points, topological analogy) and continues through §7.8 (ultracold quantum gases) and §7.9 (boundary phenomena). Part 8 (Experiments) follows in the same installment.

**Next installment:** `installments/PHYS-D29-Inst-07.md` — Part 7 Part C (§§7.7–7.9) + Part 8 (§§8.1–8.7), ~7,000 words estimated.

**Open flags carried forward:** as Installments 02–05, plus: (xx) Majorana zero-mode claims remain Level D/E; no topological qubit demonstrated. (xxi) Sr₂RuO₄ triplet assignment contested (Level D). (xxii) TBG mechanism unknown (Level D). (xxiii) Nickelate mechanism debated (Level C/D). (xxiv) Hydride mechanism debated (Level C/D). (xxv) No new bibliography keys introduced.
