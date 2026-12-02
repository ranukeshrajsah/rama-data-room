---
title: "Condensed Matter Physics — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/condensed_matter.md
document_type: document
last_reviewed: 2026-11-30
---
# Condensed Matter Physics — Corpus Notes

> **record_id:** PHYS-ART-CM-001
> **record_type:** physics.article
> **topic:** condensed_matter
> **subtopic:** bands_superconductivity_topology
> **tags:** band-theory, bcs, superconductivity, topology, emergent
> **confidence:** 0.95
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-005]], [[cite:PHYS-DS-CONST-006]]

## 1. Band theory — why solids conduct or don't

In a periodic lattice of ions, the single-electron Schrödinger equation becomes Bloch's theorem: eigenstates are $\psi_{n\vec{k}}(\vec{r}) = e^{i\vec{k}\cdot\vec{r}} u_{n\vec{k}}(\vec{r})$ with lattice-periodic $u$. Allowed energies form bands separated by gaps.

> **[VERIFIED LAW]** A material is a metal iff the Fermi level cuts through a band; an insulator/semiconductor iff it sits in a gap. Silicon's gap $E_g \approx 1.12$ eV (see `assets/diagrams/band_structure.svg`) is what makes it a semiconductor rather than a conductor — and a terrible conductor at absolute zero.

Band filling follows Pauli exclusion: each $\vec{k}$-state holds 2 electrons (spin). Conductivity requires *empty adjacent states* at the Fermi surface — hence metals conduct, filled-band insulators don't.

## 2. BCS theory of superconductivity

> **[DERIVED]** Bardeen–Cooper–Schrieffer (1957): electrons near the Fermi surface form Cooper pairs via phonon-mediated attraction, condensing into a macroscopic quantum state. The gap equation gives:

$$\Delta(0) \approx 2\hbar\omega_D e^{-1/N(0)V}, \qquad k_B T_c \approx 1.13\,\hbar\omega_D e^{-1/N(0)V}$$

so $2\Delta(0)/k_B T_c \approx 3.53$ — verified to ~1% across conventional superconductors.

> **[VERIFIED LAW]** The Meissner effect (perfect diamagnetism, $B = 0$ inside) and flux quantization $\Phi = n\,h/2e$ (charge $2e$ = Cooper pair) are direct experimental confirmations.

> **[APPROXIMATION]** BCS is a weak-coupling phonon theory; it fails for high-$T_c$ cuprates ($T_c$ up to ~160 K) and heavy-fermion superconductors where the pairing mechanism is still debated — see [[cite:PHYS-ART-QM-001]] for the interpretational layer.

## 3. Topology and the quantum Hall effect

> **[VERIFIED LAW]** The integer quantum Hall effect shows $\sigma_{xy} = \nu e^2/h$ with $\nu$ integer to ~10⁻⁹ precision — a *topological invariant* (Chern number), not a material detail. Disorder can't change it; only closing the gap can.

> **[CONTESTED]** The fractional QHE ($\nu = p/q$) hosts anyons — quasiparticles with fractional charge and braid statistics. Whether non-Abelian anyons (e.g., at $\nu = 5/2$) are truly non-Abelian is experimentally unresolved despite decades of effort; topological quantum computing hinges on this.

## 4. Emergence — Anderson's "More is Different"

> **[CONTESTED]** Condensed matter's central claim — that phases are *emergent* and not reducible to microscopic laws — is philosophically contested (see [[cite:PHYS-ART-STATMECH-001]]). Practically, it means effective field theories (Landau–Ginzburg, Chern–Simons) succeed where microscopic calculation fails: universality makes details irrelevant near critical points.

## 5. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-CONST-005]] | PHYS-DS-CONST-005 | physical_constants | electron mass |
| [[cite:PHYS-DS-CONST-006]] | PHYS-DS-CONST-006 | physical_constants | fine structure |
| [[cite:PHYS-DS-MAT-001]] | PHYS-DS-MAT-001 | materials | copper |
| [[cite:PHYS-DS-SERIES-ISING-001]] | PHYS-DS-SERIES-ISING-001 | charts | phase transition analog |
| [[cite:PHYS-ASSET-META-013]] | assets/diagrams/band_structure.svg | condensed_matter | band diagram |
| [[cite:PHYS-ART-QM-001]] | PHYS-ART-QM-001 | quantum_mechanics | interpretation |
