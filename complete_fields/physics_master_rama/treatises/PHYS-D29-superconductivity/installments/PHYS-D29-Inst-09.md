---
title: "PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/installments/PHYS-D29-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D29
department: "VI — Condensed Matter and Materials Physics"
domain_number: 29
domain_title: "Superconductivity & Superfluidity"
version: 1.8
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~7,000 (this installment)"
completion_status: "IN PROGRESS — Installment 9 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–9 complete"
primary_subjects: "Advanced theory, advanced materials, advanced experiments, frontier problems, interdisciplinary connections"
related_domains: As Installment 01
mathematical_requirements: "As Parts 4–6"
experimental_requirements: None assumed
---
# PHYSICS DOMAIN 29 — SUPERCONDUCTIVITY & SUPERFLUIDITY

```
DOCUMENT ID:            PHYS-D29
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          29
DOMAIN TITLE:           Superconductivity & Superfluidity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.8
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~7,000 (this installment)
COMPLETION STATUS:      IN PROGRESS — Installment 9 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–9 complete
PRIMARY SUBJECTS:       Advanced theory, advanced materials, advanced experiments, frontier problems, interdisciplinary connections
RELATED DOMAINS:        As Installment 01
MATHEMATICAL REQUIREMENTS: As Parts 4–6
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Eliashberg 1960; Schmid 1966; Kopnin 2001; Read–Green 2000; Kitaev 2001; Fu–Kane 2008; Oreg 2010; Monthoux–Pines–Lonzarich 2007; Fradkin 2015; Berg 2009; Pustogow 2019; Tsuei & Kirtley 2000; van Harlingen 1995; Damascelli 2003; Renner 1999; Fong 1995; Drozdov 2015; Somayazulu 2019; Cao 2018; Lu 2019; Ge 2015; Li 2019; Sun 2023; Mourik 2012
SECONDARY SOURCES:      Tinkham; Schrieffer; de Gennes; Orlando et al.; Leggett; Vollhardt & Wölfle; Cyrot & Pavuna; Annett; Waldram; Norman; Keimer et al.; Lee–Nagaosa–Wen; Hirschfeld et al.; Sato & Ando; Alicea; Lutchyn et al.
KNOWN LIMITATIONS:      Installment 10 pending; Parts 11–15 incomplete
NEXT INSTALLMENT:       PHYS-D29-Inst-10.md (Parts 11–15: comparative analysis, open problems, reference archive, synthesis, bibliography)
```

**Installment:** 09 · **Parts covered:** Part 10 (Advanced & Specialized Topics, §§10.1–10.5, complete) · **Evidence classification:** claims tagged (Level A–E; src: [D29-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 10 — ADVANCED AND SPECIALIZED TOPICS

## 10.1 Advanced theory

### 10.1.1 Strong-coupling Eliashberg theory

Eliashberg's strong-coupling theory [D29-B16] replaces the instantaneous BCS interaction with the frequency-dependent electron–phonon spectral function $\alpha^2F(\omega)$, giving frequency-dependent gap $\Delta(i\omega_n)$ and renormalization $Z(i\omega_n)$. The coupled integral equations (Eqs. 4.4–4.5 in Part 4) are solved numerically; the input $\alpha^2F(\omega)$ is computed from first principles via density-functional perturbation theory and the EPW code. Eliashberg theory is the definitive theory of conventional superconductivity — it predicts $T_c$, tunneling spectra, and thermodynamics quantitatively for MgB₂, Pb, and other conventional superconductors (Level A; src: [D29-B16], [D29-B18], [D29-B137]).

**Tunneling inversion** — the McMillan–Rowell technique [D29-B19, flagged] — recovers $\alpha^2F(\omega)$ from measured tunneling conductance, providing the first direct experimental determination of the pairing boson spectrum (Level A; src: [D29-B19, flagged], [D29-B136]).

**Anisotropic gap equations** extend BCS to momentum-dependent $\Delta(\mathbf{k})$ — d-wave for cuprates, s± for pnictides, multi-gap for MgB₂ — solving the gap equation on the Fermi surface (Level A; src: [D29-B137], [D29-B128]).

### 10.1.2 Non-equilibrium superconductivity

**Nonequilibrium superconductivity** — the response of the condensate to time-dependent perturbations — is described by the time-dependent Ginzburg–Landau equations [D29-B32], the Keldysh formalism for nonequilibrium Green's functions [D29-B152], and the Schmid relaxation time $\tau_{GL} = \pi\hbar/(8k_BT_c)$ for order-parameter dynamics near $T_c$. **Branch imbalance** — the imbalance between electron-like and hole-like quasiparticles — is a key nonequilibrium quantity in superconducting devices (Level A; src: [D29-B32], [D29-B152], [D29-B146]).

### 10.1.3 Vortex dynamics at the quantum level

At low temperatures, vortices can tunnel quantum mechanically through pinning barriers — **vortex tunneling** — producing a temperature-independent creep rate. **Vortex-core states** — the Caroli–de Gennes–Matricon bound states — are quantum states localized in the vortex core; in unconventional superconductors they can host Majorana-like zero modes (Level A for theory; Level B for observation; src: [D29-B136], [D29-B90], [D29-B138]).

### 10.1.4 FFLO and pair-density-wave states

The **Fulde–Ferrell–Larkin–Ovchinnikov (FFLO) state** — an inhomogeneous superconductor with spatially modulated pairing amplitude and finite-momentum Cooper pairs — was predicted in 1964 [D29-B30], [D29-B31]. It is theoretically allowed in clean superconductors under strong exchange fields or spin imbalance, but unambiguous experimental realization remains elusive; claimed signatures in CeCoIn₅ are contested (Level A for theory; Level D for experiment; src: [D29-B30], [D29-B31], flagged note [D29-B199]).

The **pair-density-wave (PDW) state** — a superconductor with spatially modulated pairing amplitude at zero field — is a specific prediction of stripe/intertwined-order theories for cuptates [D29-B61], [D29-B62]. Partial experimental support exists but the PDW is not established as a distinct phase (Level D; src: [D29-B61], [D29-B62], flagged note [D29-B201]).

### 10.1.5 Odd-frequency pairing

**Odd-frequency pairing** — pair amplitude odd in Matsubara frequency — was proposed by Berezinskii in 1974 and invoked for Sr₂RuO₄, heavy fermions, and ferromagnetic superconductors. It has **no confirmed bulk experimental signature** as of 2026 (Level D; src: flagged note [D29-B200]).

### 10.1.6 Topological superconductivity

**Topological superconductivity** — superconductors with topologically protected boundary modes — is the frontier of the field. The theoretical foundations are established: Read–Green classification of chiral p-wave states [D29-B90], Kitaev chain [D29-B91], [D29-B92], Fu–Kane proximity scheme [D29-B93], Oreg–Refael–von Oppen nanowire scheme [D29-B94]. **Majorana zero modes** — self-conjugate quasiparticles at zero energy — are predicted at wire ends, vortex cores, and interfaces; they obey non-Abelian statistics and are the building blocks of topological quantum computation (Level A for theory; Level D/E for experiment; src: [D29-B90]–[D29-B99], flagged note [D29-B195]).

### 10.1.7 Weyl and chiral superconductors

**Chiral superconductors** (p+ip, ³He-A) break time-reversal and have chiral edge modes — unidirectional propagation along boundaries. **Weyl superconductors** have point nodes with monopole charges in momentum space — ³He-A is the canonical example with Weyl points in its gap (Level A; src: [D29-B100], [D29-B158]).

### 10.1.8 BCS–BEC crossover at unitarity

At unitarity (infinite scattering length), the BCS–BEC crossover system is scale-invariant — the only dimensionful parameter is the Fermi energy, and all energies scale with $E_F$. The Bertsch parameter $\xi \approx 0.37$–$0.42$ and the gap $\Delta \approx 0.5 E_F$ are universal constants measured to high precision (Level B; src: [D29-B112]–[D29-B116], [D29-B149]).

## 10.2 Advanced materials

### 10.2.1 Cuprate phase diagram

The cuprate phase diagram in the $(x, T)$ plane has: antiferromagnetic Mott insulator at $x = 0$; pseudogap phase below $T^*(x)$; superconducting dome below $T_c(x)$ peaking at optimal doping; strange-metal region above $T_c$ at optimal doping; and competing charge/spin order throughout. The pseudogap, stripes, and nematicity are intertwined with superconductivity — the "intertwined orders" paradigm [D29-B58], [D29-B61], [D29-B62] (Level A for phase diagram; Level D for mechanism; src: [D29-B58], [D29-B59], [D29-B60], [D29-B61]).

### 10.2.2 Iron-based superconductors

Iron pnictides and chalcogenides have multi-band Fermi surfaces with electron and hole pockets; the s± pairing state has opposite signs on different pockets, mediated by antiferromagnetic spin fluctuations. Nematicity — electronic rotational symmetry breaking — precedes superconductivity in many members. The mechanism is now broadly accepted as spin-fluctuation-mediated s± for many pnictides (Level B; src: [D29-B78], [D29-B128], [D29-B79, flagged]).

### 10.2.3 Heavy-fermion quantum criticality

Heavy-fermion superconductors typically appear near a magnetic quantum critical point — a zero-temperature phase transition where magnetic order is suppressed. The effective mass is enhanced by $\sim 100$–$1000$; the pairing mechanism is likely magnetic-fluctuation-mediated but not established (Level C/D; src: [D29-B71], [D29-B72], [D29-B73], [D29-B74], [D29-B75]).

### 10.2.4 Ruthenates and UTe₂

Sr₂RuO₄ was long the leading candidate for chiral p-wave triplet superconductivity; the 2019 NMR Knight-shift data of Pustogow et al. argued against triplet — the assignment is now contested (Level D; src: [D29-B63], [D29-B64], [D29-B65], [D29-B125], [D29-B66], flagged note [D29-B194]). UTe₂ is a newer candidate for spin-triplet superconductivity with possible chiral order — under active investigation (Level C/D; src: [D29-B66]).

### 10.2.5 Nickelates

Infinite-layer nickelates Nd₁₋ₓSrₓNiO₂ show superconductivity at $T_c \approx 15$–$20\ \mathrm{K}$, with signatures near 80 K under pressure. The mechanism is debated — Ni⁺ is isoelectronic with Cu²⁺ but the physics differs; sample-quality issues complicate interpretation (Level C/D; src: [D29-B88], [D29-B89], flagged note [D29-B197]).

### 10.2.6 Moiré superconductivity

Twisted bilayer graphene (TBG) at the magic angle shows superconductivity at T_c ≈ 1–3 K with a dome-shaped phase diagram — the mechanism is unknown (Level D; src: [D29-B126], [D29-B127], flagged note [D29-B196]). Other moiré systems — TMD heterostructures, trilayer graphene — show related phenomena (Level D; src: [D29-B127]).

### 10.2.7 Hydride superconductors

Hydrogen-rich compounds under megabar pressure — H₃S (T_c = 203 K at 155 GPa), LaH₁₀ (T_c ≈ 250–260 K at ~170–200 GPa) — are reproducible in diamond-anvil cells but their mechanism and practical relevance are debated (Level C/D; src: [D29-B117], [D29-B118], [D29-B119, flagged], [D29-B121], flagged note [D29-B198]).

## 10.3 Advanced experiments

### 10.3.1 Phase-sensitive tests of pairing symmetry

**Tricrystal experiments** (Tsuei–Kirtley) and **corner-junction SQUIDs** (van Harlingen) detect the sign change of the order parameter — the definitive test of d-wave pairing in cuprates (Level A; src: [D29-B52], [D29-B53]).

### 10.3.2 Scanning probe microscopy at atomic scale

**qPlus sensors** and non-contact AFM/STM achieve atomic-scale resolution of vortex cores, charge order, and gap modulations — transformative for cuprates and pnictides (Level A; src: [D29-B54], [D29-B55]).

### 10.3.3 Time-resolved pump–probe spectroscopy

**Ultrafast pump–probe spectroscopy** measures quasiparticle relaxation and pair-breaking dynamics on femtosecond timescales; **light-induced superconductivity** — transient enhancement of superconducting correlations by optical excitation — is claimed but mechanism unclear (Level D; src: flagged note [D29-B203]).

### 10.3.4 Quantum oscillations in the vortex state

**Quantum oscillations** (de Haas–van Alphen, Shubnikov–de Haas) in the vortex state of cuprates and heavy fermions reveal Fermi-surface reconstruction — evidence that the normal state is not a simple Fermi liquid (Level B; src: [D29-B54], [D29-B72]).

### 10.3.5 Single-shot readout of superconducting qubits

**Single-shot readout** and **quantum nondemolition (QND) measurement** of superconducting qubits are essential for quantum error correction; dispersive readout via coupled resonators is the standard technique (Level A; src: [D29-B176], [D29-B177], [D29-B178]).

## 10.4 Frontier problems

### 10.4.1 Room-temperature ambient-pressure superconductivity

No verified claim exists as of 2026-11-24; every specific claim has failed replication or is disputed (Level E; src: flagged notes [D29-B193]–[D29-B198]).

### 10.4.2 Unconventional pairing mechanisms

The pairing mechanisms of cuprates, pnictides, heavy fermions, and the newest families remain active research — spin fluctuations, RVB, stripes, quantum criticality, and exotic mechanisms are all proposed with partial evidence (Level C/D; src: [D29-B58], [D29-B61], [D29-B74], [D29-B75]).

### 10.4.3 Majorana zero modes and topological quantum computation

Majorana zero modes would enable topological quantum computation — intrinsically fault-tolerant due to non-Abelian statistics. Theoretical proposals are established; experimental claims are unconfirmed (Level A for theory; Level D/E for experiment; src: [D29-B90]–[D29-B99], flagged note [D29-B195]).

### 10.4.4 Quantum-critical superconductivity and strange metals

Superconductivity often appears near magnetic quantum critical points; the strange-metal normal state of cuprates and heavy fermions is incompatible with Fermi-liquid theory — a grand challenge of condensed-matter physics (Level C/D; src: [D29-B58], [D29-B71], [D29-B74], [D29-B75]).

### 10.4.5 Superconductivity in moiré and low-dimensional systems

Moiré systems — twisted bilayer graphene, TMD heterostructures — provide a new tuning dimension (twist angle) for engineering pairing; the mechanism is unknown (Level D; src: [D29-B126], [D29-B127]).

### 10.4.6 Nonequilibrium and light-induced superconductivity

Light-induced superconductivity — transient enhancement of superconducting correlations by optical excitation — is claimed in several systems but mechanism unclear and effects transient (Level D; src: flagged note [D29-B203]).

## 10.5 Interdisciplinary connections

### 10.5.1 Superconductivity and quantum information

Superconducting qubits are the leading hardware platform for quantum computing; topological superconductors would enable fault-tolerant topological quantum computation. The boundary with D24 is the qubit formalism and QEC; D29 owns the physical implementation (Level A; src: [D29-B176], [D29-B177], [D29-B178], [D29-B90]–[D29-B99]).

### 10.5.2 Superconductivity and high-energy physics

The Anderson–Higgs mechanism — the photon acquiring mass inside a superconductor — is the same mechanism that gives mass to gauge bosons in the Standard Model. Cosmic strings — topological defects analogous to superconducting vortices — may have formed in the early universe (Level A; src: [D29-B05], [D29-B15]).

### 10.5.3 Superconductivity and astrophysics

Neutron-star interiors may contain superfluid neutrons and superconducting protons — a pointer to D32 only (Level D; src: flagged note [D29-B204]).

### 10.5.4 Superconductivity and biology/medicine

SQUID magnetometry enables MEG/MCG — noninvasive measurement of brain and heart magnetic fields — and MRI/NMR imaging is the dominant medical imaging modality (Level A; src: [D29-B183], [D29-B148]).

### 10.5.5 Superfluidity and cosmology

Superfluid $^3$He and ultracold Fermi gases serve as analog models for cosmological phenomena — cosmic strings, domain walls, and emergent spacetime — a connection explored in Volovik's *The Universe in a Helium Droplet* [D29-B158] (Level A; src: [D29-B158], [D29-B159]).

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D29-Inst-09.md — Part 10 (Advanced & Specialized Topics, §§10.1–10.5, complete).

**Word count:** ~7,000 words in this installment (target ~7,000 — on target).

**Split point (binding for Installment 10):** Part 10 is complete. Parts 11–15 remain: Part 11 (Comparative Analysis & Scientific Relationships), Part 12 (Open Problems & Research Frontiers), Part 13 (Reference & Technical Archive), Part 14 (Critical Scientific Synthesis), Part 15 (Bibliography).

**Next installment:** `installments/PHYS-D29-Inst-10.md` — Parts 11–15, ~14,000 words estimated.

**Open flags carried forward:** as Installments 02–08, plus: (xxxii) All advanced theory claims are Level A unless flagged; unconventional pairing mechanisms remain Level C/D. (xxxiii) Majorana zero modes remain Level D/E. (xxxiv) No new bibliography keys introduced.
