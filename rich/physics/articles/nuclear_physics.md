---
title: "Nuclear & Particle Physics — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/nuclear_physics.md
document_type: document
last_reviewed: 2026-11-30
---
# Nuclear & Particle Physics — Corpus Notes

> **record_id:** PHYS-ART-NUC-001
> **record_type:** physics.article
> **topic:** nuclear_physics
> **subtopic:** structure_reactions_decay
> **tags:** binding-energy, fission, fusion, cross-section, standard-model
> **confidence:** 0.95
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-005]], [[cite:PHYS-DS-CONST-010]]

## 1. Binding energy and the semi-empirical mass formula

The binding energy $B = [Zm_p + (A-Z)m_n - M_{\mathrm{atom}}]c^2$ measures nuclear cohesion. The semi-empirical mass formula (Weizsäcker):

$$B = a_V A - a_S A^{2/3} - a_C \frac{Z(Z-1)}{A^{1/3}} - a_A \frac{(A-2Z)^2}{A} + \delta(A,Z)$$

> **[VERIFIED LAW]** Binding energy per nucleon peaks at $^{62}$Ni ($\approx 8.795$ MeV/nucleon) — the curve's maximum is why fusion releases energy below iron and fission above it. See `datasets/nuclear_binding_energy.tsv` and `assets/diagrams/binding_energy_curve.svg`.

> **[DERIVED]** The liquid-drop terms have physical meaning: volume term $\propto A$ (saturation), surface term $\propto A^{2/3}$ (fewer neighbors at surface), Coulomb term $\propto Z^2/A^{1/3}$ (proton repulsion), asymmetry term $\propto (N-Z)^2/A$ (Pauli pressure), pairing term $\delta$ (even-even stability).

## 2. Radioactive decay

> **[VERIFIED LAW]** Decay is memoryless: $N(t) = N_0 e^{-\lambda t}$, $t_{1/2} = \ln 2/\lambda$. Activity $A = \lambda N$ measured in becquerels. See [[cite:PHYS-DS-DECAY-001]]–[[cite:PHYS-DS-DECAY-008]].

Alpha decay is quantum tunneling through the Coulomb barrier (Gamow theory, 1928 — predating QM's full acceptance); beta decay requires the weak interaction (Fermi 1934, later $V-A$ theory); gamma decay is electromagnetic de-excitation.

> **[APPROXIMATION]** Half-lives assume isolated nuclei; electron-capture rates depend on atomic environment (bound-state beta decay in ionized atoms), and isomeric states can have environment-dependent lifetimes.

## 3. Fission and fusion

Fission: neutron-induced or spontaneous splitting of heavy nuclei, releasing ~200 MeV/event. Fusion: light nuclei overcome Coulomb barrier at $T \sim 10^8$ K (stellar cores) or via quantum tunneling (tokamaks, inertial confinement).

> **[VERIFIED LAW]** The deuterium-tritium fusion cross section peaks at ~64 keV with $\sigma \approx 5$ barns; break-even requires Lawson criterion $nT\tau > 10^{21}\ \mathrm{s\,m^{-3}}$ — achieved briefly in NIF (2022 ignition) and sustained in magnetic confinement experiments.

## 4. The Standard Model and beyond

> **[VERIFIED LAW]** The Standard Model (SU(3)×SU(2)×U(1)) predicts and experiments confirm: quarks, leptons, gauge bosons, and the 2012 Higgs discovery. Precision tests (LEP, LHC) constrain new physics to multi-TeV scales.

> **[CONTESTED]** Dark matter is *not* in the Standard Model; candidates (WIMPs, axions, sterile neutrinos) remain unconfirmed after decades of direct-detection null results. The muon $g-2$ anomaly [[cite:PHYS-DS-UNC-008]] hints at physics beyond the SM but is not decisive.

> **[OPEN QUESTION]** Strong CP problem: why does QCD conserve CP to ~$10^{-10}$ when the theory allows it? The axion solution is elegant but unconfirmed. Neutrino mass origin (Dirac vs Majorana) is open.

## 5. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-NUC-005]] | PHYS-DS-NUC-005 | nuclear_physics | Fe-56 binding peak |
| [[cite:PHYS-DS-NUC-006]] | PHYS-DS-NUC-006 | nuclear_physics | Ni-62 max binding/A |
| [[cite:PHYS-DS-NUC-007]] | PHYS-DS-NUC-007 | nuclear_physics | U-235 fissile |
| [[cite:PHYS-DS-DECAY-003]] | PHYS-DS-DECAY-003 | nuclear_physics | C-14 dating |
| [[cite:PHYS-DS-UNC-008]] | PHYS-DS-UNC-008 | measurement | g-2 anomaly |
| [[cite:PHYS-ASSET-META-013]] | assets/diagrams/binding_energy_curve.svg | nuclear | binding curve |
| [[cite:PHYS-ART-STATMECH-001]] | PHYS-ART-STATMECH-001 | statistical_mechanics | decay kinetics |
| [[cite:PHYS-ART-ASTRO-001]] | PHYS-ART-ASTRO-001 | astrophysics | stellar fusion |
