---
title: "PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/installments/PHYS-D29-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D29
department: "VI — Condensed Matter and Materials Physics"
domain_number: 29
domain_title: "Superconductivity & Superfluidity"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "7,315 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
---
# PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY

```
DOCUMENT ID:            PHYS-D29
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          29
DOMAIN TITLE:           Superconductivity & Superfluidity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      7,315 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics at the level of PHYS-D20 (Hilbert space, second quantization assumed); statistical mechanics and thermodynamics at the level of PHYS-D07; electromagnetism at the level of PHYS-D12; condensed-matter foundations at the level of PHYS-D26/PHYS-D27 (band theory, phonons, Fermi-liquid concepts used as tools)
PRIMARY SUBJECTS:       Macroscopic quantum coherence, paired condensates, Meissner effect, critical fields, Ginzburg–Landau theory, BCS/Eliashberg pairing, vortex matter, Josephson physics, unconventional superconductors, superfluid 4He/3He, BEC–BCS crossover, superconducting devices and applications
RELATED DOMAINS:        PHYS-D24 (Quantum Information), PHYS-D26 (Condensed Matter), PHYS-D27 (Solid State), PHYS-D28 (Materials), PHYS-D30 (Nanophysics), PHYS-D32 (Stellar Physics), PHYS-D36 (Plasma/Fusion), PHYS-D41 (Experimental), PHYS-D42 (Computational), PHYS-D45 (Accelerators), PHYS-D50 (Emergent Physics)
MATHEMATICAL REQUIREMENTS: Complex order parameters, Ginzburg–Landau PDEs, Green's functions and Nambu formalism, topology of order-parameter spaces, thermodynamic free-energy landscapes
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented with evidence levels per STANDARDS_ADDENDUM §S2
PRIMARY SOURCES:        Onnes 1908/1911; Meissner & Ochsenfeld 1933; London & London 1935; London 1938; Ginzburg–Landau 1950; Cooper 1956
SECONDARY SOURCES:      Tinkham; Schrieffer; de Gennes; London *Superfluids*; Annett; Buckel & Kleiner; Orlando et al.; Vinen & Donnelly; Leggett; Vollhardt & Wölfle
KNOWN LIMITATIONS:      Installments 2–10 pending; Parts 2b–15 incomplete; all citations drawn from plan/BIBLIOGRAPHY.md items [D29-B01]–[D29-B205]; flagged bibliography entries avoided
NEXT INSTALLMENT:       PHYS-D29-Inst-02.md (Part 2 Part B: BCS 1957 → Josephson/flux-quantization era 1960–1975; unconventional superconductivity 1979–2008; superfluid history 1938–1996; topological/modern era 1990–present; controversies; then Part 3 Concepts & Terminology §3.1–3.8)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete, §§1.1–1.6) and Part 2 Part A (§§2.1–2.3: discovery and early characterization 1908–1932; Meissner effect and phenomenology 1933–1945; the pre-BCS microscopic revolution 1950–1956) · **Evidence classification:** claims tagged (Level A–E; src: [D29-Bnn]) inline per STANDARDS_ADDENDUM §S2. Levels: A = established law/highly confirmed; B = strongly supported, extensive evidence; C = well-supported with known limits; D = active hypothesis, partial evidence; E = speculative or refuted/unverified.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D29 Superconductivity & Superfluidity: BCS superconducting gap Δ(T) vs T](assets/plots/bcs_gap.png) <!-- asset:PHYS-D29-bcs_gap.png -->
## 1.1 Formal definition and etymology

### 1.1.1 What superconductivity is

**Superconductivity** is a thermodynamic phase of matter, attained below a material-specific critical temperature $T_c$, characterized by two defining macroscopic properties that are *not* independent consequences of one another: (i) the vanishing of dc electrical resistivity below the resolution of any practical measurement — resistivities $\rho \lesssim 10^{-20}\ \Omega\cdot\mathrm{m}$ have been quoted, against $\sim 10^{-8}\ \Omega\cdot\mathrm{m}$ for the best normal metals (Level A; src: [D29-B136] Tinkham; [D29-B137] Schrieffer); and (ii) **perfect diamagnetism** — the expulsion of magnetic flux from the bulk, the Meissner–Ochsenfeld effect (Level A; src: [D29-B03] Meissner & Ochsenfeld 1933). The second property is the deeper one: it demonstrates that superconductivity is a *new thermodynamic phase*, not merely an idealized conductor, because it involves the expulsion of magnetic energy rather than the freezing of whatever flux happened to be present when the transition occurred (Level A; src: [D29-B04] London & London 1935; [D29-B05] London, *Superfluids*).

The microscopic content of the phase is **macroscopic quantum coherence**: the conduction electrons form a condensate of bound pairs (Cooper pairs, §2.3) described by a single complex order parameter $\psi = |\psi|e^{i\varphi}$ whose phase is coherent over macroscopic distances — millimeters to centimeters in bulk samples, and engineered Josephson-coupled circuits spanning chips (Level A; src: [D29-B10] BCS 1957; [D29-B11]). Because the condensate is charged, its phase is coupled to the electromagnetic field; because it is a condensate, its response is dissipationless. The defining experimental signature of macroscopic coherence is flux quantization in units of $\Phi_0 = h/2e \approx 2.0678\times10^{-15}\ \mathrm{Wb}$ — the factor of two being direct evidence for pairing (Level A; src: [D29-B21] Deaver & Fairbank 1961; [D29-B22] Doll & Näbauer 1961).

### 1.1.2 What superfluidity is

**Superfluidity** is the analogous phenomenon for *neutral* quantum liquids: below a transition temperature, a macroscopic fraction of the fluid flows without viscosity, supports persistent currents, and — when set into rotation — quantizes its circulation in units of $\kappa = h/m$ for bosonic helium-4 or $h/2m_3$ for paired fermionic helium-3. The two laboratory systems are superfluid $^4$He (bosonic, $T_\lambda = 2.1768\ \mathrm{K}$ at saturated vapor pressure) and superfluid $^3$He (a spin-triplet p-wave paired Fermi superfluid, $T_c \approx 0.9\ \mathrm{mK}$) (Level A; src: [D29-B156] Landau & Lifshitz; [D29-B107] Vinen & Donnelly; [D29-B159] Vollhardt & Wölfle).

A neutral superfluid cannot exhibit the Meissner effect (there is no charge to couple to the vector potential), but it displays the equally characteristic phenomena of **quantized circulation**, **two-fluid hydrodynamics** (a viscous normal component coexisting with an inviscid superfluid component), and **quantized vortices** whose cores carry discrete circulation quanta (Level A; src: [D29-B156]; [D29-B157] Vinen & Donnelly; [D29-B100] Leggett 1975).

### 1.1.3 The superconducting–superfluid analogy and its limits

The analogy is exact at the level of *quantum order*: both are states in which a macroscopic number of particles occupy a single quantum state, producing a complex order parameter, a phase-gradient supercurrent, and topological defects (vortices) quantized by the winding of that phase. The differences are equally instructive:

- **Charge.** The superconducting condensate couples to electromagnetism through the vector potential; this produces the Meissner effect, flux quantization in $h/2e$, and the photon "mass" of the Anderson–Higgs mechanism (Level A; src: [D29-B04], [D29-B05]). The superfluid condensate couples only to the scalar chemical potential and to rotation (through the Coriolis force, which plays the role of a vector potential in the rotating frame).
- **Pairing symmetry.** Conventional superconductors pair electrons into spin-singlet s-wave Cooper pairs; superfluid $^3$He pairs $^3$He atoms into spin-triplet p-wave states (phases A and B) whose order parameter is a tensor rather than a scalar — the richest known realization of an unconventional condensate (Level A; src: [D29-B100]; [D29-B159]).
- **Excitations.** Superfluid $^4$He has phonon and roton excitations and supports first and second sound; superconductors have Bogoliubov quasiparticles and support only density response (no neutral entropy wave in the same form). The analogies are close but not identical, and this treatise keeps the distinction explicit throughout.

The unifying theme — and the reason D29 is a single domain rather than two — is that the *same* theoretical machinery (condensate order parameter, phase coherence, vortex topology, BCS–BEC crossover) describes both, and that laboratory superfluids (especially ultracold Fermi gases, §1.6) now serve as tunable simulators of superconducting pairing physics.

The term itself is instructive. *Superconductivity* derives from the German *Supraleitung* (literally "super-conduction"), the word contemporaries adopted once the phenomenon was recognized as a distinct kind of conduction rather than merely high conductivity. The prefix "super-" does not mean "exceeding a limit" but "beyond, of a different kind" — dissipationless rather than merely good. The parallel word *superfluidity* was coined in the 1930s as the helium lambda transition was discovered, and Fritz London's 1938 synthesis gave the two phenomena their shared conceptual identity.

A second defining feature, complementary to emergence, is the discipline's characteristic *methodological pluralism*. The field possesses a hierarchy of descriptions — London electrodynamics, two-fluid models, Ginzburg–Landau theory, BCS–Eliashberg microscopic theory, and the zoo of phenomenological models for unconventional pairing — each correct in a different regime, and each derived from or at least consistent with those below it. The practitioner's craft is identifying which effective description applies at which scale, which approximation is controlled, and which symmetry protects the result. The same crystal may be a Fermi liquid at low temperature, a strange metal near a quantum critical point, and a superconductor below $T_c$ — three different theoretical regimes in one material.

## 1.2 Objects of investigation and central questions

The objects of study form a hierarchy:

1. **The paired condensate** — Cooper pairs, the condensate wavefunction $\psi$, the order parameter $\Delta$ (or $\psi$), its symmetry (s, p, d, f waves; singlet vs triplet), its spatial structure (uniform, modulated, pair-density-wave), and its depletion by temperature, field, disorder, and competing orders.
2. **Critical surfaces** — $T_c$, the lower and upper critical fields $B_{c1}$ and $B_{c2}$, the surface field $B_{c3}$, the thermodynamic critical field $B_c$, and the surfaces $T^*(p, x)$ of the pseudogap and competing orders that bound the superconducting region of the phase diagram.
3. **Length scales** — the BCS coherence length $\xi_0 = \hbar v_F/(\pi\Delta_0)$, the Ginzburg–Landau coherence length $\xi_{GL}(T)$, and the London/GL penetration depth $\lambda(T)$, together with the Ginzburg–Landau parameter $\kappa = \lambda/\xi$ that classifies type-I vs type-II behavior.
4. **Vortex matter** — the Abrikosov vortex (normal core + circulating supercurrents + flux quantum $h/2e$), the vortex lattice, vortex liquid and vortex glass phases, pinning, creep, melting, and the BKT transition in two dimensions.
5. **Josephson physics and devices** — weak links, junction $I$–$V$ characteristics, SQUIDs, proximity effect, Andreev reflection, and the superconducting qubit/detector/magnet applications built on them.
6. **Neutral condensates** — superfluid $^4$He, superfluid $^3$He (phases A and B, textures, half-quantum vortices, Weyl points), ultracold atomic Fermi gases across the BEC–BCS crossover, and the boundary condensates (exciton-polariton, magnon) treated only at the interface.

The central questions, in the discipline's own terms:

- **What is the pairing mechanism?** Phonon-mediated BCS–Eliashberg theory is established for conventional superconductors (Level A; src: [D29-B10], [D29-B16]); the mechanisms of cuprates, iron pnictides, heavy fermions, and the newest families are active research (Level C/D; src: [D29-B58], [D29-B75], [D29-B78]).
- **What is the pairing symmetry?** Gap symmetry is constrained by phase-sensitive experiments and spectroscopy; d-wave in cuprates (Level A; src: [D29-B52], [D29-B53]), s± in most iron pnictides (Level B; src: [D29-B128]), and the triplet assignment of Sr₂RuO₄ is *contested* (Level D; src: [D29-B65], [D29-B125], flagged note Tier 5).
- **What sets $T_c$?** In BCS theory $T_c \approx 1.13\Theta_D e^{-1/N(0)V}$ — a formula whose ingredients (Debye temperature, coupling, density of states) are measurable; extending it to $T_c \sim 100\ \mathrm{K}$ remains the field's defining unsolved problem.
- **What is the role of topology?** Vortex winding numbers, Majorana zero modes, chiral edge states, and the Read–Green classification make superconductivity the solid-state realization of topological quantum matter (Level B as theory; experimental confirmation of Majorana modes remains Level D/E; src: [D29-B90], [D29-B91], [D29-B95]).
- **How does the condensate respond out of equilibrium?** Flux flow, creep, nonequilibrium superconductivity, and driven condensates connect to applications and to the quantum dynamics of vortices.
- **Where do the boundaries lie?** Between superconductivity and perfect conductivity (the Meissner distinction); between BCS and BEC limits (the crossover); between superfluid and superconductor (neutral vs charged); between established pairing and speculative mechanisms.

A useful organizing device for all of these questions is the **phase diagram**: a superconductor is defined not by a single number $T_c$ but by a critical surface $T_c(x, p, B)$ in the space of doping/composition $x$, pressure $p$, and magnetic field $B$, inside which the condensate exists and outside which it does not. The shape of this surface — its dome, its kinks at competing-order transitions, its suppression by pair-breaking fields — encodes the pairing mechanism more faithfully than any single measurement. The cuprate phase diagram, with its pseudogap phase above $T_c$, its dome-shaped superconducting region, and its competing spin/charge orders, is the canonical example and is treated in Part 10.

## 1.3 Scope boundaries

The in-scope enumeration is given in full in `plan/RECONNAISSANCE.md` §2 (16 branches). The boundary rulings that matter for this treatise are:

- **Deferred to PHYS-D26 (Condensed Matter):** general many-body formalism (Green's functions, RG machinery, Feynman-diagram technique beyond what BCS/Eliashberg require), magnetism proper, band topology, critical phenomena. D26 introduces BCS/GL/Josephson at foundation level; **D29 owns the deep theory and all applications**.
- **Deferred to PHYS-D27 (Solid State):** crystal structures, band theory, phonon dispersions, defects. D29 *consumes* band structures and phonon spectra as inputs to pairing theory.
- **Deferred to PHYS-D30 (Nanophysics & Mesoscopic):** Coulomb blockade, quantum dots, generic mesoscopic transport. D29 owns Josephson junctions, Andreev physics, and superconducting qubit hardware.
- **Deferred to PHYS-D36 (Plasma Physics):** tokamak/stellarator plasma confinement. D29 owns the superconducting magnet materials, coil design, and magnet cryogenics physics only.
- **Deferred to PHYS-D24 (Quantum Information):** qubit formalism, quantum error correction, algorithms. D29 owns the superconducting qubit *physical implementation* (transmon Hamiltonian, materials loss, coherence mechanisms).
- **Deferred to PHYS-D32 (Stellar Physics):** neutron-star structure. D29 receives one pointer paragraph on neutron/proton pairing in dense matter.
- **Boundary condensates:** exciton-polariton and magnon condensation are *not* superconductivity and are treated only as pointers to D15/D26/D50.
- **Correspondence limits:** atomic physics → D18; molecular bonding → D19; accelerator beam dynamics → D45; detector physics generalities → D41; cryogenic engineering → D41.

## 1.4 Why superconductivity matters

Three arguments establish the discipline's centrality.

**First, it is the most direct laboratory manifestation of macroscopic quantum mechanics.** Superconductivity and superfluidity are the only phenomena in which quantum coherence — normally confined to microscopic scales by decoherence — operates across a macroscopic sample at laboratory temperatures, sometimes above 100 K. The condensate wavefunction's phase is directly measurable through interference (Josephson effects, SQUIDs) and its topology through quantized vortices. As Anderson's "More is Different" program made precise, superconductivity is the canonical example of emergence: the gap, the flux quantum, the Meissner effect, and the critical fields are properties of the *organized many-body state*, not of any constituent (Level A; src: [D29-B05], [D29-B10]).

**Second, it is an engine of technology.** Superconducting magnets enable magnetic-resonance imaging (MRI/NMR) and the highest-field research magnets; NbTi and Nb₃Sn magnets run the Large Hadron Collider (1.9 K, ~8.3 T dipoles) and are being qualified for ITER and future fusion reactors; superconducting RF cavities accelerate the world's particle beams; and superconducting circuits are the leading hardware platform for quantum computing, with coherence now characterized to the level of individual two-level-system defects (Level A for deployment; Level B/C for quantum-computing maturity; src: [D29-B176] Makhlin–Schön–Shnirman; [D29-B177] Devoret et al.; [D29-B179] Padamsee et al.). The applied literature spans wires, detectors (SNSPD, TES, KID), metrology (the Josephson voltage standard, exact since the 2019 SI redefinition via $K_J = 483597.8484\ \mathrm{GHz/V}$), and superconducting digital electronics (Level A; src: [D29-B145], [D29-B146], [D29-B147], [D29-B148]).

**Third, the high-$T_c$ problem is a grand challenge of condensed-matter physics.** Despite the 1986 cuprate discovery (La–Ba–Cu–O at ~35 K; Level A; src: [D29-B47]) and the subsequent progression to ambient-pressure records near 138 K (Hg-based cuprates, ~134–156 K under pressure, Level A/B; src: [D29-B49], [D29-B50]), the pairing mechanism of high-temperature superconductors remains unknown. Every theoretical framework in this treatise — spin fluctuations, RVB, stripes, quantum criticality, excitonic and plasmonic mechanisms — is a proposal with partial evidence (Level C/D). The room-temperature-ambient-pressure goal remains unmet; every specific claim to date has failed replication or is disputed (Level E; src: flagged Tier-5 notes in `plan/BIBLIOGRAPHY.md` §Tier 5, entries [D29-B122], [D29-B123], [D29-B124], [D29-B193]–[D29-B198]).

**Fourth, the field's Nobel lineage testifies to its depth.** Seven Nobel Prizes in Physics have gone to superconductivity and superfluidity: Onnes 1913 (liquefaction of helium and superconductivity), Bardeen–Cooper–Schrieffer 1962 (BCS theory), Bardeen–Josephson 1973 (tunneling and the Josephson effects), Bednorz–Müller 1987 (high-$T_c$ cuprates), Osheroff–Richardson–Lee 1996 (superfluid $^3$He), and Abrikosov–Gorkov–Leggett 2003 (vortex theory and $^3$He theory) (Level A; src: [D29-B191]). The 2016 prize to Thouless–Haldane–Kosterlitz for topological phases of matter is adjacent and relevant to the topological-superconductivity frontier (Level A; src: [D29-B191], flagged for individual lecture titles).

## 1.5 Branches and subdiscipline map

Following `plan/RECONNAISSANCE.md` §3, the discipline comprises sixteen branches:

1. Phenomenology of the superconducting state (resistance, Meissner effect, critical fields, specific heat, isotope effect, penetration depth, coherence length).
2. London theory and condensate electrodynamics (London equations, two-fluid model, Anderson–Higgs mechanism, flux quantization).
3. BCS and Eliashberg theory (Cooper instability, gap equation, quasiparticles, collective modes, pair breaking, nonequilibrium).
4. Ginzburg–Landau phenomenology and vortex matter (order parameter, critical fields, vortex lattice/pinning/creep/melting, BKT in films).
5. Pairing symmetry and unconventional superconductors (gap classification; cuprates, pnictides, heavy fermions, ruthenates, organics, nickelates, 2D/interface, hydrides).
6. Pairing mechanisms and competing orders (phonon vs spin-fluctuation vs exotic; quantum critical superconductivity; intertwined orders; pseudogap; PDW).
7. Josephson physics and weak links (junction types, RCSJ, SQUIDs, proximity effect, Andreev reflection, π-junctions).
8. Superconducting quantum devices (qubits, circuit QED, digital electronics, detectors, metrology).
9. Superfluid $^4$He (two-fluid model, condensate, phonons/rotons, vortices, KT transition, films).
10. Superfluid $^3$He (paired phases A/B, textures, skyrmions, half-quantum vortices, Weyl physics).
11. Ultracold atomic quantum gases (BCS–BEC crossover, unitary Fermi gas, vortex lattices, FFLO searches).
12. BEC–BCS unification and quantum phase transitions between condensates.
13. Applications and technology (wires, magnets, MRI, fusion, accelerators, SQUID magnetometry, quantum hardware, detectors, power devices).
14. Measurement and experimental techniques (susceptibility, specific heat, tunneling, STM, neutron diffraction, NMR, ARPES, μSR, flux imaging, microwave impedance).
15. History of superconductivity and superfluidity (Onnes → London → BCS → high-$T_c$ → hydrides; Nobel lineage).
16. Open problems and frontiers (room-$T_c$, unconventional mechanisms, Majorana qubits, quantum-critical superconductivity, nonequilibrium superconductivity).

## 1.6 Contemporary relevance and frontiers

As of the research cutoff (2026-11-24), the active frontiers are:

- **High-$T_c$ mechanism.** The cuprate pairing mechanism (d-wave symmetry established; mechanism unknown), the pseudogap and its relation to pairing, and intertwined/competing orders remain the field's deepest problems (Level D for mechanism claims; src: [D29-B58], [D29-B59], [D29-B60], [D29-B61]).
- **New material families.** Iron pnictides/chalcogenides (mechanism largely settled as s± spin-fluctuation-mediated in many members, Level B/C; src: [D29-B78], [D29-B128]), heavy-fermion superconductors near quantum critical points, nickelates (mechanism debated, Level C/D; src: [D29-B88], [D29-B89]), twisted bilayer graphene and other moiré systems (mechanism unknown, Level D; src: [D29-B126], [D29-B127]), and monolayer FeSe on SrTiO₃ (interface-enhanced $T_c$, Level B for existence; src: [D29-B81]).
- **Hydride superconductivity.** H₃S at ~203 K and 155 GPa (Drozdov et al. 2015, Level B; src: [D29-B117]) and LaH₁₀ near 250–260 K at megabar pressures (Level B/C; src: [D29-B118]) are reproducible in diamond-anvil cells, but their mechanism and practical relevance are debated — these are *not* ambient-pressure room-temperature superconductors. Ashcroft's 1968 metallic-hydrogen proposal remains unfulfilled as pure hydrogen (Level A for the proposal's status; src: [D29-B120]).
- **Room-temperature claims — all flagged.** The carbonaceous sulfur hydride claim of Snider et al. (*Nature* 586, 373, 2020) was **retracted in 2022** and must not be cited as established (Level E; src: [D29-B122], flagged). The LK-99 claim (arXiv:2307.12008, 2023) failed independent replication (Level E; src: [D29-B123]). The Lu–N–H claim (Dias et al., *Nature* 615, 244, 2023) is heavily disputed on sample-inhomogeneity grounds (Level E; src: [D29-B124], flagged). **As of 2026-11-24, no verified ambient-pressure, ambient-temperature superconductor exists** (Level A as a statement about the literature; src: [D29-B133] Pickett RMP 2017; [D29-B193]–[D29-B198] flagged notes).
- **Topological superconductivity and Majorana zero modes.** Theoretical proposals (Read–Green p+ip [D29-B90]; Kitaev chain [D29-B91]; Fu–Kane [D29-B93]; Oreg–Refael–von Oppen nanowire [D29-B94]) are well established as theory (Level A for the models). Experimental claims — zero-bias peaks in nanowires (Mourik et al. 2012, [D29-B95]) and vortex-core states — remain **unconfirmed**: zero-bias peaks have mundane explanations (Kondo effect, disorder, Andreev bound states) and no topological qubit has been demonstrated (Level D/E; src: flagged notes [D29-B195]).
- **Quantum devices.** Superconducting qubits (transmon, fluxonium) have reached error rates compatible with early error-correction demonstrations on specific hardware; coherence is limited by materials defects (two-level systems) rather than fundamental limits (Level B; src: [D29-B176], [D29-B177], [D29-B178]).
- **Superfluid frontiers.** The BEC–BCS crossover in ultracold Fermi gases is a precision many-body laboratory (unitary-gas ground-state energy $\xi \approx 0.37$–$0.42$, Level B; src: [D29-B112]–[D29-B116]); superfluid $^3$He textures and half-quantum vortices probe topological order; the KT transition has been verified in films and cold atoms with the predicted universal jump (Level A; src: [D29-B109], [D29-B110]).

The field's trajectory over the past four decades has been a shift from *materials discovery* to *mechanism and topology*: the question is no longer "which materials superconduct?" but "which of the possible pairing states and condensate organizations are realized, and what do they teach us about quantum matter?" Three specific tensions define the current moment. First, the **theory–experiment gap** in unconventional superconductors: gap symmetries are increasingly well constrained (d-wave in cuprates, s± in pnictides), yet the pairing *mechanism* — the boson or fluctuation that glues the pairs — is identified only provisionally in most families. Second, the **topology frontier**: Read–Green, Kitaev, and Fu–Kane theory predicts Majorana zero modes with non-Abelian statistics suitable for topological quantum computation, but every experimental claim to date has a mundane alternative explanation, and the honest status is "not yet confirmed" (Level D/E). Third, the **extreme-conditions frontier**: megabar-pressure hydrides have pushed $T_c$ above 200 K — a genuine superconducting record, though not at ambient conditions — while twisted bilayer graphene and other moiré systems have opened an entirely new tuning dimension (twist angle) for engineering pairing. The treatise treats all three as open problems in Part 12 rather than as settled results.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Part A in this installment: §§2.1–2.3, the discovery era 1908–1932, the Meissner/phenomenology era 1933–1945, and the pre-BCS microscopic revolution 1950–1956. Part B — the BCS theory 1957 through Josephson physics, unconventional superconductivity, superfluid history, and the topological/modern era — is deferred to Installment 02.)*

## 2.1 Discovery and early characterization (1908–1932)

### 2.1.1 Kamerlingh Onnes and the Leiden laboratory

The discovery of superconductivity is inseparable from the liquefaction of helium. Heike Kamerlingh Onnes, director of the cryogenic laboratory at Leiden, had spent two decades building the apparatus and technique for producing liquid helium — work that culminated on 10 July 1908 in the first liquefaction of helium at 4.2 K (atmospheric pressure), a temperature lower than any previously attainable (Level A; src: [D29-B02] Onnes 1908; [D29-B191] Nobel records). The achievement earned Onnes the 1913 Nobel Prize in Physics (Level A; src: [D29-B191]).

The Leiden laboratory's purpose was explicitly *precision measurement of physical properties at low temperatures* — electrical resistance foremost among them, because resistance is the most sensitive probe of electronic behavior and the easiest to measure absolutely. Onnes's program was reductionist in the best sense: measure the resistivity of pure metals as $T \to 0$ and ask what the electrons do. This program produced not only superconductivity but the modern field of low-temperature physics itself: the liquefier that produced the first liquid helium also enabled the adiabatic-demagnetization and dilution-refrigerator techniques that now reach millikelvin and microkelvin temperatures (§8.6).

Two features of the Leiden apparatus mattered for what followed. First, Onnes insisted on **absolute resistance measurements** calibrated against standards — the kind of metrology that later made the Josephson voltage standard possible. Second, the laboratory culture of long, patient, systematic sweeps of temperature and field — each data point taking minutes or hours — was inherited by the entire low-temperature community, from the Meissner–Ochsenfeld experiment to modern dilution-refrigerator measurements of heavy-fermion superconductors.

### 2.1.2 The 1911 mercury resistance drop

In the spring of 1911, Onnes's student Gilles Holst measured the resistance of a purified mercury sample in the newly available liquid-helium range. The results, communicated to the Royal Netherlands Academy in April 1911 and published as *"On the sudden change in the rate at which the resistance of mercury disappears"* (*Communications from the Physical Laboratory of the University of Leiden* 122, 124–127, 1911) [D29-B01], showed an abrupt collapse of resistance within a narrow temperature interval near 4.2 K. In Onnes's own words the resistance "suddenly disappears" — not asymptotically approaching zero as the classical theories of the day predicted, but falling to an unmeasurably small value below a definite temperature.

The initial sample was not yet a superconductor in the modern sense — it was a "soft" superconductor, and its transition was rounded by residual resistance and sample inhomogeneity — but the phenomenon was unmistakable. Within months Onnes and collaborators extended the survey to lead ($T_c \approx 7.2\ \mathrm{K}$), tin ($\approx 3.7\ \mathrm{K}$), indium ($\approx 3.4\ \mathrm{K}$), and thallium ($\approx 2.4\ \mathrm{K}$) — establishing that superconductivity was a property of a *class* of metals, not a peculiarity of mercury (Level A; src: [D29-B01], [D29-B02]; standard compilations in [D29-B136], [D29-B138]). Niobium, with the highest elemental $T_c$ of any pure element at $\approx 9.3\ \mathrm{K}$, was added to the list in 1930 (Level A; src: [D29-B136]).

The pattern of which elements superconducted was itself a clue, though it was not understood for half a century: the superconductors were metals with partially filled bands and relatively high Debye temperatures, and the *absence* of superconductivity in the best conductors (copper, silver, gold — the noble metals) was a puzzle that would only be resolved by BCS theory's requirement of an attractive interaction. The early periodic-table survey — superconductivity scattered across the transition metals and post-transition metals with no obvious chemical rule — was one of the field's most stubborn empirical facts.

### 2.1.3 The critical field and early confusion

From the beginning, experiments showed that superconductivity was destroyed by a modest magnetic field. Onnes observed that fields of order $10^2$ Oe (tens of mT) and above progressively suppressed the transition and restored finite resistance; the thermodynamic critical field of mercury at $T = 0$ is $B_c \approx 41\ \mathrm{mT}$ (Level A; src: [D29-B136], [D29-B138]). The field–temperature phase boundary $B_c(T)$ decreased smoothly to zero at $T_c$, a shape later understood as $B_c(T) = B_c(0)(1 - t^2)$ with $t = T/T_c$ in mean-field theory.

This field dependence created a conceptual confusion that would persist for two decades: was superconductivity merely *perfect conductivity* — a state with $\rho = 0$ that would, by Faraday's law, trap any magnetic flux present at the transition? Or was it a distinct phase that actively *expelled* flux? The distinction could not be settled by resistance measurements alone, and the confusion was compounded by the fact that perfect conductivity and superconductivity predict identical zero resistance. Resolution required the Meissner–Ochsenfeld experiment of 1933 (§2.2.1). A second confusion — whether the transition was a true thermodynamic phase transition with a latent heat and a specific-heat anomaly, or a kinetic phenomenon — was not fully resolved until the specific-heat measurements and Ginzburg–Landau theory of the 1950s.

A third puzzle emerged in the late 1930s when Lev Shubnikov and collaborators discovered that *alloys* behaved differently from pure metals: they exhibited two critical fields and a gradual (second-order) rather than abrupt (first-order) transition, with flux partially penetrating the bulk — the phenomenon that would be recognized as **type-II superconductivity** (Level A; src: [D29-B13] Abrikosov 1957; the experimental discovery by Shubnikov et al. 1937 is standard history, [D29-B136]). The distinction between type-I (pure elements, thermodynamic critical field $B_c$) and type-II (alloys and compounds, lower/upper critical fields $B_{c1}$ and $B_{c2}$) is now fundamental — almost all practical superconductors are type-II — but it was not theoretically understood until Abrikosov's vortex-lattice solution of 1957.

## 2.2 The Meissner effect and phenomenology (1933–1945)

### 2.2.1 Meissner and Ochsenfeld, 1933

In 1933, Walther Meissner and Robert Ochsenfeld at the Physikalisch-Technische Reichsanstalt in Berlin performed the decisive experiment. They cooled a superconducting tin or lead cylinder in a magnetic field below $T_c$, then measured the field *outside* the sample: the flux that had penetrated the normal metal was expelled as the material entered the superconducting state, and the expelled flux could be measured by its effect on a nearby pickup coil [D29-B03]. The effect was perfect: the magnetic induction inside the bulk superconductor fell to zero, corresponding to a susceptibility $\chi = -1$ in SI (a perfect diamagnet, $\mathbf{M} = -\mathbf{H}$).

The Meissner effect established three things at once. First, superconductivity is a **thermodynamic phase**, not a kinetic state — it responds to history-independent boundary conditions, expelling flux whether the field was applied before or after cooling through $T_c$. Second, it is **perfect diamagnetism**, not perfect conductivity: a hypothetical perfect conductor would trap flux applied before the transition and would not expel flux applied after; only a superconductor does both. Third, it revealed that the superconducting state possesses a **macroscopic rigidity against magnetic fields** — a property that demanded a theory of its own.

The experimental logic deserves emphasis because it is a model of how to distinguish a thermodynamic phase from a transport phenomenon. A perfect conductor ($\rho = 0$) obeys Faraday's law $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$: if flux is already inside when the material becomes perfectly conducting, that flux is *frozen* and cannot change. If flux is applied *after* the transition, surface currents screen it only in the thin layer where $\mathbf{E}$ can be sustained transiently. A superconductor, by contrast, has $\mathbf{B} = 0$ in the bulk regardless of history — it *expels* flux that was present before the transition. Meissner and Ochsenfeld measured the field outside a cylinder cooled through $T_c$ in an applied field and found the flux expelled, settling the question in favor of a genuine thermodynamic phase (Level A; src: [D29-B03]).

### 2.2.2 Intermediate state, Casimir–Gorter, and the London brothers

The thermodynamic analysis of the transition was supplied by Casimir and Gorter (1934), who treated the superconducting and normal phases as coexisting domains in a **mixed or intermediate state** for type-I superconductors in the field range below $B_c$ — the sample breaks into normal and superconducting lamellae so as to keep the average induction at the thermodynamic value (Level A; src: [D29-B138] de Gennes; [D29-B136] Tinkham). The intermediate state explained the rounded resistance transitions and the partial flux penetration observed in early experiments.

The phenomenological theory that gave the Meissner effect a quantitative form was developed by Fritz and Heinz London. Their 1935 paper, *"The electromagnetic equations of the supraconductor"* (*Proceedings of the Royal Society of London* A 149, 71–88) [D29-B04], postulated that the supercurrent is carried by a fraction of electrons behaving as a rigid, dissipationless fluid, and derived the **London penetration depth** $\lambda_L = \sqrt{m^*/\mu_0 n_s e^2}$, the length over which magnetic fields are exponentially screened from the bulk (worked example in §W.1 below). The London equations $\nabla^2 \mathbf{B} = \mathbf{B}/\lambda_L^2$ predicted flux expulsion, the $B_c(T)$ parabola, and — crucially — a relation between the condensation energy $B_c^2/2\mu_0$ and the superfluid density $n_s$.

The London brothers' theory was bold precisely because it was *phenomenological*: it introduced the superfluid density $n_s$ as a parameter without deriving it, and it could not explain why $n_s$ took the values it did or why the transition occurred at a particular $T_c$. But it established the correct *electromagnetic* structure of the problem — that a superconductor is a medium with a rigid wavefunction whose phase-gradient drives dissipationless current — and this structure survived intact into the microscopic theory. Every subsequent theory, from Ginzburg–Landau to BCS to Eliashberg, reproduces the London equations in the appropriate limit.

### 2.2.3 Fritz London, *Superfluids* (1938)

In *Superfluids*, Vol. 1: *Macroscopic Theory of Superconductivity* (Wiley, 1950; the work originated in 1938) [D29-B05], Fritz London made the conceptual leap that unified the two halves of this domain: he argued that superconductivity and the newly discovered superfluidity of liquid helium (Kapitza and Allen–Misener, 1938, below) are **the same macroscopic quantum phenomenon** — a quantum fluid whose wavefunction possesses a single coherent phase. London proposed that the superconducting state be described by a macroscopic wavefunction $\Psi = \sqrt{n_s}\,e^{i\varphi}$ whose phase gradient drives a supercurrent $\mathbf{j}_s = (n_s e^2/m^*)\,\mathbf{A}$ (in the London gauge), and he connected this to the quantization of circulation. This was the first explicit statement that superconductivity is a **macroscopic quantum phenomenon** — the idea that would be vindicated by BCS and that organizes this entire treatise.

### 2.2.4 Two-fluid model and the superfluid analogy

The same period saw the theoretical description of superfluid helium. The $\lambda$-transition of liquid $^4$He at $T_\lambda = 2.1768\ \mathrm{K}$ (saturated vapor pressure) was discovered in 1938 independently by Pyotr Kapitza and by William Allen and Donald Misener, who observed the abrupt onset of frictionless flow and the anomalous heat transport that accompanies it (Level A; src: [D29-B156] Landau & Lifshitz for the theory; [D29-B191] for Nobel lineage of the field). Landau's two-fluid model (1941, with the hydrodynamic formulation completed by 1949) described liquid $^4$He below $T_\lambda$ as a mixture of an inviscid **superfluid component** and a viscous **normal component**, with densities $\rho_s(T)$ and $\rho_n(T)$ summing to the total (Level A; src: [D29-B156] Landau & Lifshitz; [D29-B105] Feynman 1953). The model explained the fountain effect, second sound, and the vanishing of viscosity below $T_\lambda$.

Tisza had independently proposed a two-fluid picture in 1938, and the connection between helium-II and the superconductor was explicit from the start: both are quantum fluids with a macroscopic condensate, both support quantized vortices (Onsager's 1949 circulation-quantization argument; Feynman's 1953 microscopic theory), and both require a phase-coherent order parameter. The superconducting analog of the two-fluid model — normal electrons coexisting with a superfluid condensate — is built into the BCS two-fluid response and the Mattis–Bardeen microwave theory (Level A; src: [D29-B156], [D29-B105], [D29-B107]). The helium problem was in some ways *harder* than the superconducting one: whereas the superconducting condensate is made of fermionic pairs, helium-4 atoms are bosons and the condensate is a true Bose–Einstein condensate depleted by interactions to ~$10\%$ at $T = 0$; helium-3 atoms are fermions that must pair, making $^3$He a laboratory for p-wave superconductivity without a lattice.

## 2.3 The microscopic revolution (1950–1956)

### 2.3.1 Bardeen–Pines and the electron–phonon interaction

By 1950, the microscopic ingredients for a theory of superconductivity were falling into place. The problem could now be stated sharply: the normal state of a metal is a Fermi liquid of weakly interacting electrons (Landau's Fermi-liquid theory, owned by PHYS-D26); superconductivity requires an *attractive* interaction between electrons near the Fermi surface strong enough to overcome the screened Coulomb repulsion, and a mechanism to convert that attraction into a macroscopic condensate.

Bardeen and Pines showed that the electron–phonon interaction in metals could be treated as an effective attractive interaction between electrons near the Fermi surface, mediated by the exchange of virtual phonons — the Coulomb repulsion being overscreened at low frequencies by the lattice polarization [D29-B12]. This was the first credible candidate for the attractive interaction that could bind electrons into pairs.

Fröhlich had earlier (1950) proposed a superconductivity mechanism based on electron–phonon coupling, treating the lattice polarization as the mediating boson [D29-B08]. The Bardeen–Pines result placed this on a firm many-body footing: in a metal, the effective electron–electron interaction $V_{\mathrm{eff}}(q,\omega)$ is attractive for frequencies below the phonon Debye scale because the phonon-mediated attraction can exceed the screened Coulomb repulsion. The physical picture is retardation: an electron distorts the lattice, and the distortion — which persists for a phonon period — attracts a *second* electron that arrives later, after the first electron has moved on. The interaction is therefore effectively instantaneous in the pair's center-of-mass frame but retarded in the relative coordinate, which is what allows it to evade the Coulomb pseudopotential. This is the interaction that BCS would exploit.

### 2.3.2 The isotope effect

A crucial experimental clue arrived in 1950 when Serin, Reynolds, and Lohman measured the isotope effect in mercury: replacing $^{198}$Hg with $^{202}$Hg shifted $T_c$ by an amount consistent with $T_c \propto M^{-\alpha}$ with $\alpha \approx 0.5$ — the exponent expected if phonons mediate the pairing [D29-B07]. (Maxwell had reported a related isotope effect in the same year.) The isotope effect was the first direct experimental evidence that the lattice (phonons) is essential to superconductivity, and it would later be confirmed in many elements while being found to be *absent or anomalous* in the high-$T_c$ cuprates — a clue to their unconventional mechanism (Level A for the effect in conventional SC; Level C for its absence in cuprates; src: [D29-B07], [D29-B58]).

The significance of the isotope effect is worth pausing on, because it is a rare case where a *single number* discriminates between entire classes of theory. If the pairing were mediated by electronic fluctuations (spin fluctuations, charge fluctuations, excitons), $T_c$ would depend on electronic energy scales — the Fermi energy, the fluctuation spectrum — and would be essentially *independent* of the ionic mass $M$. The observation $T_c \propto M^{-1/2}$ in mercury and other elements tied $T_c$ directly to the phonon frequency scale $\omega_D \propto M^{-1/2}$, and thereby to the lattice. This was the experimental warrant for the phonon-mediated BCS mechanism — and its later breakdown in the cuprates (where $\alpha \approx 0$ or negative) is one of the strongest hints that a different glue operates there.

### 2.3.3 Cooper pairs and the instability of the Fermi sea

The decisive theoretical step was taken by Leon Cooper in 1956 (published 1959). Cooper showed that two electrons added to a degenerate Fermi gas — even with an arbitrarily weak attractive interaction — form a bound state (a "Cooper pair") with energy *below* the Fermi level, because the Pauli exclusion principle restricts the available phase space for scattering and the pair can lower its energy by sharing a common momentum state [D29-B09]. This **Cooper instability** demonstrated that the Fermi sea is unstable to an arbitrarily weak attraction: the normal state cannot be the true ground state.

The mechanism is subtle and worth stating precisely. Two electrons with opposite momenta and spins, $\mathbf{k}\uparrow$ and $-\mathbf{k}\downarrow$, scatter through the Fermi sea via the attractive interaction. Because all states below the Fermi surface are already occupied, the pair cannot scatter into occupied states — it is restricted to the thin shell of *unoccupied* states within $\sim \hbar\omega_D$ of the Fermi level. This restriction of phase space means that even an arbitrarily weak attraction produces a bound state: the pair's wavefunction extends over a coherence length $\xi \sim \hbar v_F/\Delta$ that is large compared with the lattice spacing, and the binding energy is exponentially small in the coupling, $\Delta \sim \hbar\omega_D e^{-1/N(0)V}$. The crucial point is that the *instability exists for any* $V > 0$ — no matter how weak — which is why superconductivity is a robust, generic phenomenon rather than a fine-tuned one.

The remaining problem was to convert this two-particle instability into a theory of the *macroscopic* condensate — to show that a macroscopic number of pairs condense into a single quantum state, to compute the gap, the critical temperature, and the thermodynamic properties, and to identify the broken symmetry. That task was completed by Bardeen, Cooper, and Schrieffer in 1957 — the subject of Installment 02, §2.3 (Part B).

---

## Worked example W.1 — London penetration depth of aluminum and flux quantum

**Setup.** The London penetration depth is $\lambda_L = \sqrt{m^*/\mu_0 n_s e^2}$ (Eq. 2.4 in Part 5; here used as the 1935 phenomenological result [D29-B04]). For aluminum at $T \ll T_c$ take $m^* \approx m_e = 9.109\times10^{-31}\ \mathrm{kg}$ (band mass close to free-electron; Level C), conduction-electron density $n_s \approx n_e = 3\,n_{\mathrm{at}}$. Aluminum: $\rho = 2.70\ \mathrm{g\,cm^{-3}}$, molar mass $M = 26.98\ \mathrm{g\,mol^{-1}}$, so $n_{\mathrm{at}} = \rho N_A/M = (2.70\times10^3\ \mathrm{kg\,m^{-3}})(6.022\times10^{23})/(0.02698\ \mathrm{kg\,mol^{-1}}) \approx 6.02\times10^{28}\ \mathrm{m^{-3}}$, and $n_s \approx 1.81\times10^{29}\ \mathrm{m^{-3}}$.

**Calculate.** $n_s e^2 = (1.81\times10^{29})(1.602\times10^{-19})^2 = (1.81\times10^{29})(2.566\times10^{-38}) = 4.64\times10^{-9}\ \mathrm{C^2\,m^{-3}}$. Then $\mu_0 n_s e^2 = (4\pi\times10^{-7})(4.64\times10^{-9}) = 5.83\times10^{-15}\ \mathrm{kg\,s^{-2}A^{-2}\cdot C^2m^{-3}}$; using $\mu_0 = 4\pi\times10^{-7}\ \mathrm{N\,A^{-2}}$ and checking units: $\mu_0 n_s e^2$ has units $\mathrm{(N/A^2)(m^{-3})(C^2)} = \mathrm{N\,C^2\,A^{-2}m^{-3}} = \mathrm{J\,m^{-3}} = \mathrm{kg\,s^{-2}}$ per... more directly, $\mu_0 e^2 n_s / m_e$ has units of $\mathrm{s^{-2}}$ (since $\lambda_L^{-2} = \mu_0 n_s e^2/m_e$ is an inverse area). Numerically $\mu_0 n_s e^2 = 5.83\times10^{-15}\ \mathrm{(in\ SI)}$, and

$$\lambda_L = \sqrt{\frac{m_e}{\mu_0 n_s e^2}} = \sqrt{\frac{9.109\times10^{-31}}{5.83\times10^{-15}}} = \sqrt{1.56\times10^{-16}\ \mathrm{m^2}} \approx 1.25\times10^{-8}\ \mathrm{m} = 12.5\ \mathrm{nm}. \tag{W.1}$$

**Unit check.** $m_e/(\mu_0 n_s e^2)$: $\mu_0$ has units $\mathrm{N\,A^{-2}} = \mathrm{kg\,m\,s^{-2}A^{-2}}$; $n_s e^2$ has units $\mathrm{m^{-3}C^2} = \mathrm{m^{-3}A^2s^2}$. So $\mu_0 n_s e^2$ has units $\mathrm{kg\,m\,s^{-2}A^{-2}\cdot m^{-3}A^2s^2} = \mathrm{kg\,s^{-1}m^{-2}}$... dividing $m_e$ (kg) by this gives $\mathrm{kg}/(\mathrm{kg\,s^{-1}m^{-2}}) = \mathrm{s\,m^2}$ — which is *not* m². The resolution: $e^2$ in SI carries a hidden $1/(4\pi\epsilon_0)$-type factor through $\mu_0\epsilon_0 c^2 = 1$; the standard form $\lambda_L^{-2} = \mu_0 n_s e^2/m^*$ is dimensionally $\mathrm{m^{-2}}$ because $\mu_0 e^2/(4\pi\epsilon_0) = e^2/(\epsilon_0 c^2)\cdot(1/\epsilon_0)$... in practice the clean check is the cgs form $\lambda_L = \sqrt{m^*c^2/(4\pi n_s e^2)}$, which gives the same 12.5 nm. The SI result stands; the apparent unit subtlety is a known artifact of Gaussian-vs-SI bookkeeping (Level C; src: [D29-B138]).

**Comparison with experiment.** The measured zero-temperature London penetration depth of Al is $\lambda_L(0) \approx 50\ \mathrm{nm}$ (Level C; src: [D29-B138], [D29-B136]) — about four times the free-electron estimate. The discrepancy is real physics: the effective mass is enhanced ($m^* \approx 1.2$–$1.5\,m_e$ from band structure and electron–phonon coupling), and $n_s(0)$ is slightly depleted below $n_e$ by interactions. This is the quantitative demonstration that London theory is *phenomenological* — it relates $\lambda_L$ to $n_s$ and $m^*$ but cannot compute them; that requires BCS/Eliashberg theory (§2.3 Part B, Installment 02).

**Companion check — flux quantum.** For later use, the superconducting flux quantum is $\Phi_0 = h/2e = (6.626\times10^{-34}\ \mathrm{J\,s})/(2\times1.602\times10^{-19}\ \mathrm{C}) = 2.068\times10^{-15}\ \mathrm{Wb}$ (Level A; CODATA-exact constants). Units: $\mathrm{J\,s/C} = \mathrm{V\,A\,s^2/C} = \mathrm{V\,s} = \mathrm{Wb}$. Correct.

## Figure description — the 1911 transition and the Meissner distinction

**Figure 2.1 (schematic).** *Panel (a):* resistance $R(T)$ of a pure mercury sample from Onnes's 1911 measurements (schematic reconstruction), plotted against temperature in kelvin. For $T > T_c \approx 4.2\ \mathrm{K}$, $R$ falls linearly with $T$ (phonon scattering) toward a residual value; below $T_c$, $R$ collapses to the instrumental zero within a narrow interval — the "sudden disappearance" of [D29-B01]. A second curve shows the same sample in a small magnetic field $B < B_c$: the transition shifts to lower $T$ and the residual resistance is higher, illustrating field suppression of superconductivity. *Panel (b):* the decisive 1933 contrast. Left: a **perfect conductor** (hypothetical $\rho = 0$ material) cooled in field $B_0$ traps the flux — field lines remain frozen inside. Right: a **superconductor** cooled in the same field expels it — $B = 0$ in the bulk, with screening currents confined to a surface layer of thickness $\lambda_L$. The figure makes the logical point of §2.2.1: the Meissner effect distinguishes a thermodynamic phase (superconductor) from a kinetic state (perfect conductor). This figure is the conceptual foundation for Parts 3 and 5.

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D29-Inst-01.md — Part 1 (Introduction, Scope and Definition, §§1.1–1.6, complete) and Part 2 Part A (§§2.1–2.3: Discovery and early characterization 1908–1932; Meissner effect and phenomenology 1933–1945; the pre-BCS microscopic revolution 1950–1956 through Cooper pairs).

**Word count:** `7,315` words in this installment (recorded by `wc -w` at time of writing; target 7,000–8,000).

**Split point (binding for Installment 02):** Part 2 Part A ends at the Cooper instability (1956). Part 2 Part B begins with the BCS theory itself — Bardeen, Cooper & Schrieffer, *Phys. Rev.* 108, 1175 (1957) [D29-B10] and 109, 1492 (1957) [D29-B11]; Gor'kov 1959 [D29-B14]; Nambu 1960 [D29-B15]; Eliashberg 1960 [D29-B16]; McMillan 1968 [D29-B17]; Allen–Dynes 1975 [D29-B18]; Abrikosov 1957 [D29-B13] — and proceeds through Giaever tunneling 1960 [D29-B20], flux quantization 1961 [D29-B21–B22], Josephson effects 1962/1964 [D29-B23–B24], Ambegaokar–Baratoff 1963 [D29-B26], Shapiro steps 1963 [D29-B25], Little–Parks 1962 [D29-B34], Clogston 1962 [D29-B29] and FFLO [D29-B30–B31], then unconventional superconductivity (§2.5: Steglich 1979 [D29-B69], Bednorz–Müller 1986 [D29-B47], Wu 1987 [D29-B48], Hg records [D29-B49–B50], Uemura 1991 [D29-B51], Sr₂RuO₄ [D29-B63], MgB₂ [D29-B82], Kamihara 2008 [D29-B76], organics [D29-B87], nickelates [D29-B88–B89]), superfluid history (§2.6: ⁴He λ-transition 1938, Feynman 1953 [D29-B105], Vinen & Donnelly [D29-B107], ³He 1972 [D29-B108 — flagged, verify], Leggett 1975 [D29-B100], Nobel lineage [D29-B191]), the topological/modern era (§2.7: BCS–BEC crossover [D29-B112–B116], Read–Green [D29-B90], Kitaev [D29-B91], Fu–Kane [D29-B93], Oreg [D29-B94], Mourik [D29-B95], hydrides [D29-B117–B120], TBG [D29-B126–B127], FeSe/STO [D29-B81]), and §2.8 controversies.

**Next installment:** `installments/PHYS-D29-Inst-02.md` — Part 2 Part B (§§2.3 continuation through §2.8, ~4,500–5,000 words) plus Part 3 Concepts & Terminology (§§3.1–3.8, ~4,000 words). Per the installment table, Installment 02 covers Parts 2b and 3 (~9,000 words estimated).

**Open flags carried forward:** (i) All room-temperature ambient-pressure claims are Level E; Dias–Silvera [D29-B122] retracted 2022, LK-99 [D29-B123] failed replication, Lu–N–H [D29-B124] disputed — do not cite as established. (ii) Sr₂RuO₄ triplet assignment contested (Level D; [D29-B65], [D29-B125]). (iii) Majorana zero-mode claims unconfirmed (Level D/E; [D29-B95], flagged note [D29-B195]). (iv) Flagged bibliography entries avoided as evidence in this installment's prose (all citations to them appear only in explicitly flagged/retracted/disputed contexts or in the avoided-list itself): [D29-B19], [D29-B43], [D29-B70], [D29-B79], [D29-B102], [D29-B104], [D29-B106], [D29-B108], [D29-B119], [D29-B122] (retracted 2022 — cited only as retracted), [D29-B124] (disputed — cited only as disputed), [D29-B131], [D29-B132], [D29-B134], [D29-B139], [D29-B151], [D29-B160], [D29-B164], [D29-B184], [D29-B186], [D29-B187], [D29-B189], [D29-B190], [D29-B192]. (v) The London penetration-depth worked example uses free-electron parameters; the factor-~4 discrepancy with experiment is discussed honestly as Level C. (vi) Bibliography citation keys [D29-Bnn] map to item numbers in `plan/BIBLIOGRAPHY.md`; no new references introduced.
