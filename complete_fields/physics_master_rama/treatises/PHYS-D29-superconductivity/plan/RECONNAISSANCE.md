---
title: "PHYS-D29 SUPERCONDUCTIVITY & SUPERFLUIDITY — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D29-superconductivity/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D29-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "80,000 words (midpoint of the authorized 75,000–85,000 band; within Blueprint §13 standard-75k band with documented justification)"
research_cutoff: 2026-11-24
---
# PHYS-D29 SUPERCONDUCTIVITY & SUPERFLUIDITY — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D29-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 80,000 words (midpoint of the authorized 75,000–85,000 band; within Blueprint §13 standard-75k band with documented justification)
**Research cutoff:** 2026-11-24

## 1. Discipline identity

Superconductivity is the phenomenon of frictionless dc charge transport and perfect diamagnetism — the Meissner effect — observed when certain materials are cooled below a critical temperature T_c. Superfluidity is the analogous phenomenon for neutral quantum liquids, where a macroscopic fraction of bosonic or paired-fermionic particles condenses into a single quantum state capable of frictionless flow and quantized vortices. Both are *macroscopic quantum phenomena*: they are the most direct windows onto quantum mechanics operating at laboratory scale.

The discipline has three interlocking faces:

- **Microscopic theory:** how electron–electron and electron–boson interactions produce a macroscopic quantum coherent ground state. BCS–Eliashberg theory (phonon-mediated, spin-singlet s-wave) is the established paradigm for conventional superconductors; everything else — d-wave cuprates, s± pnictides, spin-triplet heavy fermions and ruthenates, odd-frequency pairing, topological pairing — is "unconventional," with mechanism still debated.
- **Phenomenology and devices:** Ginzburg–Landau theory, vortex matter, Josephson effects, SQUIDs, and the entire applied-superconductivity industry (MRI magnets, fusion magnets, accelerator cavities, quantum processors).
- **Superfluid quantum matter:** superfluid helium-3 and helium-4, ultracold atomic Fermi gases in the BEC–BCS crossover, and (mentioned at the boundary) exciton-polariton and magnon condensates — laboratory systems where pairing, topological defects, and quantum criticality can be studied with control impossible in solids.

D29 sits at the center of Department VI and is the deepest consumer of D20 (QM), D26 (many-body theory), D27 (bands/phonons), D30 (mesoscopics), and D24 (quantum devices). It is also the single most *application-dense* basic-science discipline in the corpus: superconductivity is simultaneously a Nobel-rich basic science and a multi-billion-dollar technology base.

## 2. Scope

**In scope:**

*Phenomenology and thermodynamics*
- The superconducting state: zero dc resistance, Meissner effect (perfect diamagnetism), flux expulsion, condensation energy; thermodynamic critical field H_c, specific-heat jump at T_c (BCS ratio ΔC/C ≈ 1.43), critical exponents of the transition.
- Critical fields H_c1, H_c2, H_c3 (surface superconductivity, Saint-James–de Gennes); the three critical surfaces H_c1(T), H_c2(T), H_c(T); Pauli/Clogston paramagnetic limit and the Fulde–Ferrell–Larkin–Ovchinnikov (FFLO) inhomogeneous state.
- Type-I vs type-II classification (κ = λ/ξ); Ginzburg number; fluctuation regime; vortex phases.
- Meissner vs intermediate vs mixed state; surface superconductivity; Little–Parks oscillations; flux quantization (Deaver–Fairbank, Doll–Näbauer).

*Microscopic and phenomenological theory*
- London equations and penetration depth λ_L; two-fluid model; London free energy; Anderson–Higgs mechanism as mass generation for the photon inside the condensate.
- BCS theory: Cooper instability, gap equation, quasiparticle spectrum E_k = √(ξ_k² + Δ²), coherence length ξ_0, condensation energy, isotope effect; Gor'kov Green's-function formulation; Nambu spinor formalism.
- Eliashberg strong-coupling theory: α²F(ω), gap function Δ(ω), renormalization factor Z, McMillan T_c formula, Allen–Dynes improvements; tunneling inversion (McMillan–Rowell); paramagnetic impurities (Abrikosov–Gor'kov), magnetic pair breaking, gapless superconductivity.
- Gap symmetries: s-wave, anisotropic s-wave, extended s-wave, d-wave (cuprates), p-wave and f-wave spin-triplet (³He-A, Sr₂RuO₄ candidates), s± (iron pnictides), nodal vs nodeless classification; phase-sensitive probes (SQUID interferometry, tricrystal experiments).
- Multi-gap superconductivity (MgB₂, LuNi₂B₂C, iron pnictides/chalcogenides); interband coupling; Leggett modes.
- Pair-density-wave and Fulde–Ferrell–Larkin–Ovchinnikov (FFLO) states; odd-frequency pairing (Berezinskii); noncentrosymmetric superconductors (CePt₃Si, Li₂Pd₃B); Ising superconductivity (monolayer TMDs); Rashba-coupled superconductors.
- BCS–BEC crossover: from weakly bound Cooper pairs to molecular Bose–Einstein condensate; unitary Fermi gas; Leggett's unifying description.
- Unconventional pairing mechanisms: phonon-mediated (conventional), spin fluctuations/paramagnons (heavy fermions, cuprates, pnictides), valence fluctuations, excitonic, plasmonic, charge/spin density-wave-assisted; quantum critical superconductivity (Monthoux–Pines–Lonzarich).
- Intertwined orders: competition/coexistence of superconductivity with charge order, spin order, nematicity, pseudogap (cuprates); PDW (Berg–Fradkin–Kivelson–Tranquada).
- Ginzburg–Landau theory proper: order parameter ψ, coherence length ξ_GL, penetration depth λ, Ginzburg–Landau parameter κ; time-dependent GL; fluctuation corrections; vortex lattice (Abrikosov).

*Unconventional superconductors*
- Cuprates (La₂₋ₓSrₓCuO₄, YBa₂Cu₃O₇₋δ, Bi₂Sr₂CaCu₂O₈₊δ, HgBa₂Ca₂Cu₃O₈₊δ): layered structure, Mott-insulator parent, d-wave pairing, pseudogap, stripes, maximum T_c ~156 K at ambient pressure (record under pressure flagged); ARPES/STM/NMR/NSE evidence.
- Iron-based superconductors (LaFeAsO₁₋ₓFₓ 2008, BaFe₂As₂, FeSe, FeTeSe, LiFeAs): pnictides and chalcogenides; s± pairing; nematicity; spin resonance.
- Heavy-fermion superconductors (CeCu₂Si₂ 1979 first HF SC, UPt₃ multi-phase, CeCoIn₅, PuCoGa₅, URu₂Si₂ "hidden order"): quantum criticality adjacency; effective mass ~1000 m_e.
- Ruthenates: Sr₂RuO₄ — long-hypothesized chiral p-wave triplet; chiral edge currents searched for; 2020s revision (Level D–E contested).
- Organic superconductors: (TMTSF)₂X, κ-(BEDT-TTF)₂X; quasi-1D/2D; pressure-tuned.
- Nickelates: infinite-layer Nd₁₋ₓSrₓNiO₂ (Li et al. 2019) — mechanism debated, sample-quality issues.
- Other: A15 compounds (Nb₃Sn, Nb₃Ge), Chevrel phases, borocarbides, MgB₂, hydride superconductors (H₃S ~203 K at 155 GPa; LaH₁₀ ~250 K; Lu–N–H disputed claims), hydrogen-rich "metallic hydrogen" program (Ashcroft 1968).
- 2D/vdW/interface superconductors: FeSe monolayers on SrTiO₃ (T_c ~65–100 K), twisted bilayer graphene (mechanism Level D), TMD Ising superconductors, FeTeSe, gate-induced SC.
- Topological superconductivity: Kitaev chain, Read–Green p+ip, Majorana zero modes, Fu–Kane proximity scheme, Oreg–Refael–von Oppen nanowire scheme; experimental claims (Mourik 2012; quantized ZBP reports) — Level D/E; Sr₂RuO₄, Cu-doped Bi₂Se₃, FeTe₀.₅₅Se₀.₄₅ candidates.

*Vortex physics and dynamics*
- Vortex structure: normal core, circulating supercurrents, characteristic field profile; coherence length vs penetration depth.
- Vortex lattice formation (Abrikosov 1957); decoration, Bitter patterns, neutron diffraction, STM imaging.
- Vortex pinning: point/line defects, grain boundaries, columnar defects, thickness modulation; collective vs strong pinning (Larkin–Ovchinnikov); critical current density J_c.
- Flux creep and thermally activated depinning (Anderson–Kim); creep exponent μ; vortex glass transition (Fisher 1989).
- Vortex melting and vortex liquid (2D BKT transition in thin films — Beasley–Mooij–Orlando); decoupling transitions in layered cuprates.
- Vortex dynamics: flux flow resistance (Bardeen–Stephen), Hall effect of vortices, Nernst effect, flux creep creep-rate theory; washboard pinning, Shapiro steps in J-V.
- Quantum tunneling of vortices at low T; vortex-core bound states (Caroli–de Gennes–Matricon).
- Vortex matter in unconventional superconductors: chiral edge currents, fractional vortices, half-quantum vortices in ³He and Sr₂RuO₄ (contested).

*Josephson effects and devices*
- DC Josephson effect (supercurrent through weak link); AC Josephson effect (phase–voltage relation); Josephson energy E_J; current–phase relation I = I_c sin φ.
- Junction types: SIS tunnel junctions, superconductor–normal–superconductor (SNS), superconductor–ferromagnet–superconductor (SFS), dayem bridges, SQUIDs (DC and RF), π-junctions, unconventional junctions.
- Ambegaokar–Baratoff relation; excess/shunt conductance; RCSJ model; Stewart–McCumber parameter β_c; hysteresis.
- Josephson voltage standard (K_J = 483597.8484 GHz/V exact since 2019 SI); ac Josephson effect; Shapiro steps.
- SQUIDs: DC-SQUID flux-to-voltage transfer, flux quantization in loops, SQUID noise (Johnson + 1/f), resolution ~10⁻¹⁵ T/√Hz; magnetometry, gradiometry, SQUID NDE; scanning SQUID microscopy; SQUID amplifiers.
- Superconducting quantum devices: Cooper-pair box, transmon, fluxonium, phase qubit, rf-SQUID qubit; circuit QED (Blais, Wallraff); qubit coherence limits (T₁, T₂, dielectric loss); quantum annealers (D-Wave) vs gate-model (IBM, Google); Majorana qubit proposals.
- RSFQ/SFQ digital electronics; Josephson arbitrary waveform synthesizers; single-photon detectors (SNSPD), TES bolometers, kinetic inductance detectors.
- Proximity effect: superconducting correlations in normal metals (de Gennes), Andreev reflection, Andreev bound states, proximity-induced topological superconductivity.

*Superfluidity*
- Superfluid ⁴He: λ-transition, two-fluid model (Landau), condensate fraction, phonons/rotons, first and second sound, fountain effect, quantized vortices (Feynman–Onsager circulation quantum h/m₄); ⁴He films and the Kosterlitz–Thouless transition (Nelson–Kosterlitz universal jump).
- Superfluid ³He: discovery (Osheroff, Richardson, Lee 1972), Fermi-liquid superfluidity, BCS-like pairing with p-wave spin-triplet states (A and B phases), multiple superconducting-like phases under pressure/field, Leggett's comprehensive theory; textures, skyrmions, half-quantum vortices, Weyl points in ³He-A.
- Ultracold atomic Fermi gases: BCS–BEC crossover at unitarity, observation of condensate fraction and vortex lattices (Ketterle/Zwierlein groups), collective modes, spin imbalance, FFLO searches; Bose gases and BEC as limit.
- BEC–BCS unification: Leggett theory, Nozières–Schmitt-Rink crossover, quantum phase transition between BEC and BCS regimes.
- Exciton-polariton and magnon condensation (brief; boundary with quantum optics and magnetism).
- He-4/He-3 in neutron-star interiors (brief pointer to D32).

*Applications*
- Low-T_c wires: NbTi (alloy, ~9 K), Nb₃Sn (A15, ~18 K) — ITER, LHC, accelerator magnets, MRI.
- High-T_c wires: BSCCO and REBCO coated conductors; cable-in-conduit, fusion magnets (ITER TF coils Nb₃Sn; future REBCO), compact high-field magnets (>30 T), tokamak and stellarator magnet systems (boundary: D36 plasma physics owns plasma; D29 owns the superconducting materials and magnet design).
- MRI/NMR magnets: persistent-current superconducting solenoids, homogeneous fields, helium bath/cryocooler operation.
- Maglev and high-speed transport: SCMaglev (Japan) levitation coils, beamline guideway field design.
- Fusion: ITER central solenoid and toroidal field coils, WEST/JET experience, future compact tokamaks and stellarators, high-temperature-superconductor magnet R&D.
- Particle accelerators: superconducting RF cavities (Nb), dipole/quadrupole magnets (LHC NbTi at 1.9 K, ~8.3 T), ILC Nb₃Sn cavities.
- SQUID magnetometry: biomagnetism (MEG/MCG), nondestructive evaluation, geophysics, archaeology.
- Quantum technology: superconducting qubits (D-Wave, IBM, Google), quantum annealing, superconducting nanowire single-photon detectors, transition-edge sensors, kinetic-inductance detectors, Josephson voltage standards (metrology), RF-SQUID amplifiers.
- Power applications (limited/experimental): fault-current limiters, SMES, superconducting motors/transformers — Level C, document honestly.
- Unconventional/skeptical: room-temperature superconductivity claims ( Dias–Silvera carbonaceous sulfur hydride 2020 — retracted 2022; LK-99 2023 — unverified; Lu–N–H 2023 — contested) — treated at Level D/E with explicit epistemic flags.

**Out of scope (deferred):**
- Many-body formalism generalities (Green's functions, Feynman diagrams, RG machinery) → **D26**; band theory, phonon dispersion, crystal structures → **D27**; strong-correlation models (Hubbard, t–J, RVB, Mott physics, stripes as a many-body phenomenon) → **D26** (D29 treats them *as they bear on pairing mechanism*).
- Topological band invariants, topological insulators proper → **D26**; Majorana physics formalism at the quantum-information level → **D24**; D29 treats Majorana zero modes *as superconducting quasiparticles* (Read–Green, nanowire theory, experiment status).
- Mesoscopic transport, Coulomb blockade details, quantum dots → **D30** (D29 treats Josephson junctions and proximity devices).
- Materials synthesis/characterization of superconducting compounds, metallurgy of wire fabrication → **D28** (D29 covers the physics and device-level performance).
- Plasma physics of tokamaks/stellarators, fusion plasma confinement → **D36** (D29 covers the superconducting magnet engineering physics only).
- Accelerator beam dynamics, RF system engineering → **D45** (D29 covers superconducting cavity/magnet physics).
- Detector physics generalities (photodetectors, calorimetry methods) → **D41**; D29 covers superconducting detector *physics*.
- General cryogenics and refrigeration engineering → **D41**; D29 states operating temperatures.
- Quantum information formalism (QEC, algorithms) → **D24**; D29 covers superconducting qubit *hardware physics* only.
- Neutron-star superconductivity/superfluidity deep astrophysics → **D32**; helium-3 in stars gets a pointer paragraph only.
- Exciton-polariton condensation physics proper → **D15/D50**; magnon condensation → **D26/D50**.
- History of superconductivity proper beyond the scientific narrative (e.g., patent history, industrial lore) → SUP-01 if needed.

## 3. Branch/subdiscipline map

1. Phenomenology of the superconducting state (resistance, Meissner, critical fields, specific heat, isotope effect, penetration depth, coherence length).
2. London theory and electrodynamics of the condensate (London equations, two-fluid model, Anderson–Higgs mechanism, flux quantization).
3. BCS theory and strong-coupling Eliashberg theory (Cooper instability, gap equation, quasiparticles, collective modes, paramagnetic impurities, nonequilibrium).
4. Ginzburg–Landau phenomenology and vortex matter (order parameter, critical fields, vortex lattice, pinning, creep, melting, BKT in films).
5. Pairing symmetry and unconventional superconductors (gap classification, cuprates, pnictides, heavy fermions, ruthenates, organics, nickelates, 2D/interface, hydrides).
6. Pairing mechanisms and competing orders (phonon vs spin-fluctuation vs exotic; quantum critical superconductivity; intertwined orders; pseudogap; PDW).
7. Josephson physics and weak links (junction types, RCSJ, SQUIDs, proximity effect, Andreev reflection, π-junctions).
8. Superconducting quantum devices (qubits, circuit QED, digital electronics, detectors, metrology standards).
9. Superfluid ⁴He (two-fluid model, condensate, phonons/rotons, vortices, KT transition, films).
10. Superfluid ³He (BCS-like pairing, A/B phases, textures, skyrmions, half-quantum vortices, Weyl physics).
11. Ultracold atomic quantum gases (BCS–BEC crossover, unitary Fermi gas, vortex lattices, FFLO searches).
12. BEC–BCS unification and quantum phase transitions between condensates.
13. Applications and technology (wires, magnets, MRI, fusion, accelerators, SQUID magnetometry, quantum computing hardware, detectors, power devices).
14. Measurement and experimental techniques (susceptibility, specific heat, tunneling, STM, neutron diffraction, NMR, ARPES, μSR, flux imaging, microwave impedance).
15. History of superconductivity and superfluidity (Onnes → London → BCS → high-T_c → hydrides; Nobel lineage).
16. Open problems and frontiers (room-temperature SC, unconventional mechanisms, Majorana qubits, quantum-critical SC, nonequilibrium SC).

## 4. Mathematical prerequisites

Vector calculus and electromagnetism (London equations are an EM boundary-value problem); thermodynamics and statistical mechanics (free-energy landscapes, ensembles → D06/D07); quantum mechanics at the level of BCS–Bogoliubov transformations (→ D20); many-body Green's functions and Nambu formalism (→ D26); Ginzburg–Landau PDEs; topology of order-parameter spaces (winding numbers, homotopy classes of maps S¹→U(1), half-quantum vortices); symmetry classification (point groups, irreducible representations for gap symmetry → D26/D27); BCS gap equation as nonlinear integral equation; Eliashberg equations as coupled frequency-dependent integral equations; path-integral and effective-action methods (→ D21 light); renormalization-group ideas for the KT transition and critical exponents; Bogoliubov–de Gennes formalism; Landau Fermi-liquid inputs for ³He and heavy fermions (→ D26); nonequilibrium Green's functions (Keldysh, → D26). D03 supplies PDE/complex-analysis tools; D04 supplies constants; D41 supplies metrology practice.

## 5. Notation conventions (fixed for this treatise)

- Critical temperatures: T_c (bulk), T_c1 (surface), T* (pseudogap — flagged as distinct), T_K (Kondo, when used).
- Lengths: coherence length ξ (BCS ξ_0 = ħv_F/(πΔ(0)); GL ξ(T)), penetration depth λ (London λ_L, GL λ(T)); κ = λ/ξ; Ginzburg number Gi.
- Fields: H (thermodynamic), B (induction); B_c1 = lower critical field, B_c2 = upper critical field, B_c = thermodynamic critical field; H_c2(0) often quoted in tesla.
- Order parameter: ψ (GL complex), Δ (BCS gap, possibly k-dependent Δ_k or Δ(ω) in Eliashberg), Δ_0 zero-temperature gap; 2Δ_0/k_BT_c ratio (~3.53 weak coupling).
- Couplings: electron–phonon coupling λ_ep (or λ, distinct from penetration depth — flag), Coulomb μ*, spin-fluctuation coupling; McMillan parameters λ, μ*, Θ_D.
- Flux quantum: Φ_0 = h/2e ≈ 2.067833848e-15 Wb (superconducting); Φ_0 = h/e ≈ 4.135667696e-15 Wb (normal-metal/QHE context); circulation quantum κ = h/m in superfluids.
- Josephson: critical current I_c, Josephson energy E_J = ħI_c/(2e) or ħI_c/e per convention stated; phase difference φ or δ; RCSJ parameters I_c, R, C, β_c.
- Green's functions: G(k,ω) Nambu matrix; anomalous F(k,ω); Matsubara ω_n.
- Pairing symmetry labels: s, p, d, f waves; spin singlet/triplet; irreps of point group (A1g, B1g=d-wave, Eu etc.).
- Materials: cuprates `La_{2-x}Sr_xCuO_4`, `YBa_2Cu_3O_{7-δ}`, `Bi_2Sr_2CaCu_2O_{8+δ}`, `HgBa_2Ca_2Cu_3O_{8+δ}`; pnictides `LaFeAsO_{1-x}F_x`, `BaFe_2As_2`, `FeSe`; heavy fermions `CeCu_2Si_2`, `UPt_3`, `CeCoIn_5`, `PuCoGa_5`; ruthenate `Sr_2RuO_4`; organics `κ-(BEDT-TTF)_2X`, `(TMTSF)_2PF_6`; hydrides `H_3S`, `LaH_{10}`, `Lu-N-H`; nickelate `Nd_{1-x}Sr_xNiO_2`; wires `NbTi`, `Nb_3Sn`, `Bi_2Sr_2Ca_2Cu_3O_{10}` (Bi-2223), `REBa_2Cu_3O_{7-δ}` (REBCO).
- Superfluids: helium-4 `⁴He`, helium-3 `³He`; phases `³He-A`, `³He-B`; condensate fraction n_0/n; roton energy Δ_r ≈ 8.6 K; λ-transition T_λ = 2.1768 K at SVP; ³He T_c ≈ 0.929 mK (B phase, ~0 bar).
- Constants (CODATA 2022, SI exact): e = 1.602176634e-19 C; ħ = 1.054571817e-34 J·s; k_B = 1.380649e-23 J/K; K_J = 483597.8484 GHz/V (exact, 2019 SI); Φ_0(SC) = h/2e = 2.067833848461e-15 Wb; μ_B = 9.2740100783e-24 J/T; m_e = 9.1093837015e-31 kg.
- Energy units: meV for gaps (Δ ≈ 1.76 k_BT_c BCS), tesla for B_c2, A/cm² or A/mm² for J_c, W/m·K for thermal conductivity.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D26 Condensed Matter | D26 owns general many-body theory, magnetism, band topology, critical phenomena; D26 introduces BCS/GL/Josephson at foundation level. D29 owns the *deep* theory and all application. |
| D27 Solid State | D27 owns crystal structure, band theory, phonon dispersion, defects. D29 cites band structures and phonon spectra as inputs; owns the *paired* state. |
| D28 Materials Physics | D28 owns synthesis, microstructure, metallurgy of conductors. D29 owns the superconducting physics and device performance specs. |
| D30 Nanophysics & Mesoscopic | D30 owns Coulomb blockade, quantum dots, generic mesoscopic transport. D29 owns Josephson junctions, Andreev physics, superconducting qubit hardware. |
| D36 Plasma Physics | D36 owns tokamak/stellarator plasma confinement and plasma-facing components. D29 owns the superconducting magnet materials, coil design, and cryogenics physics of the magnets. |
| D45 Accelerator Physics | D45 owns beam dynamics, RF systems engineering. D29 owns superconducting cavity physics (surface resistance, Q-factor) and superconducting magnet physics. |
| D24 Quantum Information | D24 owns qubit formalism, QEC, algorithms. D29 owns the superconducting qubit *physical implementation* (transmon Hamiltonian, materials loss, coherence mechanisms). |
| D41 Experimental Physics | D41 owns generic instrumentation, cryogenics engineering, detectors taxonomy. D29 owns superconductivity-specific measurement physics (susceptibility, tunneling spectroscopy, vortex imaging). |
| D42 Computational Physics | D42 owns numerical algorithms (DFT, QMC, ED). D29 describes what computations of SC predict (Eliashberg numerics, vortex dynamics simulations). |
| D32 Stellar Physics | D32 owns neutron-star structure; D29 gets one paragraph on neutron/proton pairing in dense matter as pointer. |
| D31 Astrophysics | D31 owns cosmic magnetic fields; D29 gets a pointer paragraph on Meissner screening in astrophysical contexts. |
| D50 Emergent Physics | D50 owns general emergence philosophy; D29 documents the condensate as the canonical example of macroscopic quantum emergence. |

## 7. Key figures and canonical contributions (verified)

### 7a. Historical timeline (for Part 2)

- **1908 Kamerlingh Onnes** — liquefaction of helium at 4.2 K (Leiden); low-temperature laboratory founded.
- **1911 Onnes** — observation of abrupt resistance drop in mercury at ~4.2 K; "sudden disappearance of the resistance" (H_k ≈ 0.05 T destroyed it — actually the field needed was higher; the 1911 paper reports zero resistance below ~4.2 K).
- **1913 Onnes Nobel Prize** — for low-temperature work including superconductivity.
- **1933 Meissner & Ochsenfeld** — discovery of the Meissner effect (perfect diamagnetism); distinguishes superconductivity from mere perfect conductivity.
- **1934–35 Casimir & Gorter; London & London** — intermediate-state thermodynamics; London brothers' phenomenological theory (London penetration depth, two-fluid precursor).
- **1938 Fritz London** — *Superfluids* Vol. 1; connection between superconductivity and superfluidity; quantum-mechanical basis of the London equations.
- **1946–48 Ginzburg–Landau** — order-parameter phenomenology (published 1950).
- **1950 Bardeen–Pines** — electron–phonon interaction; **1955 Fröhlich** mechanism for superconductivity; **1956 Cooper** bound electron pairs.
- **1957 BCS** — microscopic theory (Nobel 1972 with Cooper and Schrieffer).
- **1957 Abrikosov** — vortex-lattice solution (type-II superconductivity); Nobel 2003 (with Gorkov).
- **1958–60 Gor'kov** — Green's-function formulation; Gor'kov equations.
- **1959 Eliashberg** — strong-coupling theory including retardation (phonon frequency dependence).
- **1960 Giaever** — electron tunneling between superconductor and normal metal; direct measurement of the gap.
- **1961 Deaver & Fairbank; Doll & Näbauer** — flux quantization h/2e.
- **1962 Josephson** — DC/AC Josephson effects (Nobel 1973 with Bardeen).
- **1962 Little–Parks** — flux-quantum oscillations in thin-walled cylinders.
- **1962 Clogston; 1964 Fulde–Ferrell, Larkin–Ovchinnikov** — paramagnetic limit and FFLO state.
- **1963 Ambegaokar & Baratoff** — critical current of SIS junctions.
- **1964 Andreev** — Andreev reflection at N–S interfaces.
- **1964 Little** — organic (excitonic) superconductivity proposal.
- **1965 Schmid** — time-dependent GL; **1965 McMillan–Rowell** tunneling inversion.
- **1968 Ashcroft** — metallic hydrogen as high-T_c superconductor.
- **1968 McMillan** — strong-coupled T_c formula; **1975 Allen–Dynes** reanalysis.
- **1971 Kamihara et al.; 1979 Steglich et al.** — iron-based precursor (LaFePO) and first heavy-fermion superconductor CeCu₂Si₂.
- **1972 Osheroff, Richardson, Lee** — superfluid ³He A and B phases (Nobel 1996 with David Lee; Richardson shared).
- **1975 Leggett** — comprehensive theory of superfluid ³He (RMP); Nobel 2003.
- **1979–80 BEC–BCS crossover theory** — Leggett; Nozières–Schmitt-Rink; Eagles.
- **1985–86 Bednorz & Müller** — La–Ba–Cu–O superconductivity at ~35 K (Nobel 1987).
- **1987–88 Wu et al.; Tallon et al.** — YBCO ~92 K; subsequent record progression to Hg-based ~134–156 K.
- **1994 Maeno et al.** — Sr₂RuO₄ superconductivity (T_c ≈ 1.5 K).
- **1999 Li et al.** — infinite-layer nickelate superconductivity.
- **2001 Akimitsu; Nagamatsu et al.** — MgB₂ superconductivity at 39 K.
- **2008 Kamihara et al.** — LaFeAsO₁₋ₓFₓ iron-pnictide superconductivity at 26 K (pnictide era).
- **2012–13 Mourik et al.; Lutchyn et al.** — Majorana zero-mode claims in nanowires; review consolidation.
- **2015 Drozdov et al.; 2019 Somayazulu et al.; 2019 Drozdov et al.** — hydride superconductivity records (H₃S 203 K @155 GPa; LaH₁₀ ~250 K @170 GPa).
- **2018–23** — twisted bilayer graphene superconductivity (mechanism debated); LK-99 and Dias–Silvera claims (unverified/retracted); ongoing search for ambient-pressure room-T_c.

### 7b. Canonical contributions index (for Part 3/6)

- **Onnes 1911** — discovery of superconductivity.
- **Meissner & Ochsenfeld 1933** — Meissner effect.
- **London & London 1935** — London penetration depth phenomenology.
- **Fritz London 1938** — *Superfluids*; quantum theory of superconductivity.
- **Ginzburg & Landau 1950** — order-parameter theory.
- **Cooper 1956** — Cooper pairs.
- **BCS 1957** — microscopic theory.
- **Gor'kov 1959** — Green's-function formulation.
- **Eliashberg 1960** — strong-coupling theory.
- **Abrikosov 1957** — vortex lattice.
- **Giaever 1960** — tunneling spectroscopy of the gap.
- **Deaver & Fairbank 1961; Doll & Näbauer 1961** — flux quantization.
- **Josephson 1962/1964** — Josephson effects.
- **Ambegaokar & Baratoff 1963** — SIS critical current.
- **Little 1964** — organic superconductivity proposal.
- **Andreev 1964** — Andreev reflection.
- **Clogston 1962; Fulde & Ferrell 1964; Larkin & Ovchinnikov 1964** — paramagnetic limit, FFLO.
- **McMillan 1968; Allen & Dynes 1975** — strong-coupling T_c.
- **Landau 1941/1947** — two-fluid model of ⁴He.
- **Onsager 1949; Feynman 1953** — quantized circulation; two-fluid microscopic theory.
- **Leggett 1975** — superfluid ³He theory.
- **Nelson & Kosterlitz 1977** — universal jump in 2D superfluid density.
- **Kitaev 2001** — Majorana fermions in p-wave superconductors / 1D wires.
- **Read & Green 2000** — p+ip paired states and topological superconductivity.
- **Fu & Kane 2008; Oreg–Refael–von Oppen 2010** — Majorana realization proposals.
- **Monthoux, Pines & Lonzarich 2007** — spin-fluctuation pairing mechanism.
- **Bednorz & Müller 1986** — high-T_c cuprates.
- **Kamihara et al. 2008** — iron pnictides.
- **Steglich et al. 1979** — heavy-fermion superconductivity.
- **Maeno et al. 1994** — Sr₂RuO₄.
- **Ashcroft 1968** — metallic hydrogen proposal.
- **Drozdov et al. 2015** — H₃S high-pressure record.

## 8. Landmark experiments/evidence

- Onnes 1911 resistance measurements in Hg, Pb, Sn, etc. below 4.2 K.
- Meissner–Ochsenfeld 1933 diamagnetic shielding measurements.
- Specific-heat jump at T_c (e.g., Al: ΔC/C ≈ 1.4–1.5, consistent with BCS).
- NMR Knight-shift and spin-lattice relaxation (Hebel & Slichter 1957/1959): coherence-peak absence consistent with singlet pairing; later d-wave signatures in cuprates.
- Giaever 1960 tunneling: direct measurement of Δ(T) in Pb, Sn, In, Ta.
- Deaver–Fairbank 1961 and Doll–Näbauer 1961 flux-quantization experiments.
- Josephson 1962/1964 DC/AC effects; Shapiro 1963 microwave-induced steps.
- Little–Parks 1962 oscillations.
- Abrikosov vortex-lattice decoration (Essmann & Träger 1967); neutron diffraction of vortex lattices; STM vortex imaging (Hess et al. 1989).
- BCS coherence peaks in tunneling; paramagnetic impurity gaplessness (Abrikosov–Gor'kov).
- Critical-field measurements establishing H_c1, H_c2, H_c3; surface superconductivity (Saint-James–de Gennes).
- Fluctuation conductivity above T_c (Aslamazov–Larkin 1968).
- Isotope-effect measurements (Serin et al. 1950; Maxwell 1950).
- Microwave surface-impedance measurements (Mattis & Bardeen theory 1958; experiments by Pippard, and later by Boaknin, Taillefer groups).
- Point-contact and break-junction tunneling; Andreev reflection spectroscopy.
- SQUID-based magnetometry reaching ~10⁻¹⁵ T/√Hz; scanning SQUID and Hall-probe imaging of vortices.
- Phase-sensitive tests of cuprate pairing symmetry: tricrystal experiments (Tsuei & Kirtley), corner-junction SQUIDs (van Harlingen).
- ARPES: d-wave gap in Bi-2212 (Shen group); Fermi arcs and pseudogap; bilayer splitting.
- STM: spatially resolved gap maps, vortex-core bound states (Caroli–de Gennes–Matricon), charge-order modulations coexisting with superconductivity.
- Inelastic neutron scattering: spin-resonance mode at ~41 meV in YBCO (Fong et al. 1995); resonance in pnictides.
- μSR: time-reversal-symmetry-breaking searches (Sr₂RuO₄ Kerr effect — Xia et al. 2006; internal field in cuprate pseudogap — Sonier et al.).
- NMR in FeSC and heavy fermions: Knight shift, spin-lattice relaxation, FFLO candidate signatures in CeCoIn₅.
- Specific heat and thermal conductivity: nodal quasiparticle transport in d-wave cuprates; Volovik effect (√H density of states in nodal SC).
- Flux-flow, Hall, and Nernst measurements; vortex melting transitions (Zeldov et al. 1995).
- Josephson-junction I–V characteristics, Shapiro steps, switching-current distributions.
- Quantum oscillations (de Haas–van Alphen, Shubnikov–de Haas) in the vortex state of cuprates and heavy fermions — Fermi-surface reconstruction.
- Ultrafast pump–probe: quasiparticle relaxation, pair-breaking dynamics, light-induced superconductivity claims (Level D).
- Superfluid ⁴He: fountain effect, second sound, quantized-vortex detection (Vinen 1957), KT transition in films (Bishop & Reppy 1978), atomic-scale helium on graphite.
- Superfluid ³He: torsional-oscillator and NMR detection of A and B phases; textures; Leggett frequency; half-quantum vortices (Hakonen, Autti groups).
- Ultracold Fermi gases: radio-frequency spectroscopy of pairing gap, condensate fraction via rapid ramp, vortex lattices in rotating gases, collective modes, spin-imbalance phase separation.
- Hydride superconductivity: diamond-anvil-cell resistance drops and magnetic-susceptibility signals under megabar pressures (H₃S, LaH₁₀); reproducibility debates for room-temperature claims.

## 9. Research literature (primary anchors)

Tier-1 primary papers: Onnes 1911; Meissner & Ochsenfeld 1933; London & London 1935; London 1938; Ginzburg & Landau 1950; Serin et al. 1950; Cooper 1956; BCS 1957 (two papers); Abrikosov 1957; Gor'kov 1959; Eliashberg 1960; Giaever 1960; Deaver & Fairbank 1961; Doll & Näbauer 1961; Josephson 1962/1964; Ambegaokar & Baratoff 1963; Little 1964; Andreev 1964; Clogston 1962; Fulde & Ferrell 1964; Larkin & Ovchinnikov 1964/65; Schmid 1966; McMillan–Rowell 1965; McMillan 1968; Allen & Dynes 1975; Aslamazov & Larkin 1968; Landau 1941/1947; Onsager 1949; Feynman 1953; Vinen 1957; Nelson & Kosterlitz 1977; Osheroff et al. 1972; Leggett 1975; Bednorz & Müller 1986; Wu et al. 1987; Maeno et al. 1994; Steglich et al. 1979; Kamihara et al. 2008; Drozdov et al. 2015; Somayazulu et al. 2019; Drozdov et al. 2019; Mourik et al. 2012; Read & Green 2000; Fu & Kane 2008; Oreg et al. 2010.

Tier-2 texts: Tinkham *Introduction to Superconductivity* 2nd ed. 1996; Schrieffer *Theory of Superconductivity* 1964; Tilley & Tilley *Superfluidity and Superconductivity* 3rd ed. 1990; London *Superfluids* Vols. 1–2 1950; de Gennes *Superconductivity of Metals and Alloys* 1966; Cyrot & Pavuna *Introduction to Superconductivity and High-Tc Materials* 1992; Annett *Superconductivity, Superfluids and Condensates* 2004; Waldram *Theory of Superconductivity* 1996; Buckel & Kleiner *Superconductivity* 2nd ed. 2004; Van Duzer & Turner *Principles of Superconductive Devices and Circuits* 2nd ed. 1999; Orlando et al. *Foundations of Applied Superconductivity* 1991; Barone & Paternò *Physics and Applications of the Josephson Effect* 1982; Likharev *Dynamics of Josephson Junctions and Circuits* 1986; Clark & Braginski *The SQUID Handbook* 2004; Makhlin–Schön–Shnirman RMP 2001; Devoret et al. Annu. Rev. Condens. Matter Phys. 2013; Krantz et al. Appl. Phys. Rev. 2019; Padamsee–Knobloch–Hays *RF Superconductivity for Accelerators* 2008; Leggett *Quantum Liquids* 2006; Vollhardt & Wölfle *The Superfluid Phases of Helium 3* 1990; Salomaa & Volovik *Quantum Problems in Phase Theory and Superfluid Physics* 1992; Vinen & Donnelly *Quantized Vortices* 2007; Volovik *The Universe in a Helium Droplet* 2003; Pethick & Smith *Bose–Einstein Condensation in Dilute Gases* 2002; Pitaevskii & Stringari *Bose–Einstein Condensation* 2003; Giorgini–Pitaevskii–Stringari RMP 2008; Ketterle & Zwierlein review; Ishiguro–Yamaji–Saito *Organic Superconductors* 2nd ed. 1998; Lebed *Physics of Superconductivity in Layered Organic Superconductors* 2008; Stewart RMP 1984 (heavy fermions); Flouquet Physica B 2005; Monthoux–Pines–Lonzarich Nature 2007; Norman–Pines–Kallin Adv. Phys. 2005 (pseudogap); Lee–Nagaosa–Wen RMP 2006 (cuprates); Fradkin et al. Annu. Rev. 2015 (intertwined orders); Keimer et al. Nature 2015; Damascelli–Hussain–Shen RMP 2003 (ARPES); Tsuei & Kirtley RMP 2000 (phase-sensitive tests); van Harlingen RMP 1995; Mackenzie & Maeno RMP 2003 (Sr₂RuO₄); Joynt & Taillefer RMP 2002 (UPt₃); Yonezawa & Maeno JPSJ 2019; Kallin & Bergeman Rep. Prog. Phys. 2006 (chiral SC); Sato & Ando Rep. Prog. Phys. 2017 (topological SC review); Alicea Rep. Prog. Phys. 2012; Das Sarma–Freedman–Nayak RMP 2015; Lutchyn et al. Nat. Rev. Mater. 2018; Chubukov et al. Annu. Rev. Condens. Matter Phys. 2016 (FeSC pairing); Stewart RMP 2011 (iron compounds); Ishida et al. Nature 1998 (Sr₂RuO₄ Knight shift); Uemura et al. PRL 1991; Tallon & Loram Physica C 2001; Gao et al. PRL 1994 (Hg record); Schilling et al. Nature 1993 (Hg 130 K); Ashcroft PRL 1968; McMahon & Ceperley RMP 2011 (hydrogen); Eremets reviews; Ashcroft hydride reviews; Li et al. Nature 2019 (nickelate); Wang et al./Ge et al. FeSe monolayer papers; Cao et al. Nature 2018; Lu et al. Nature 2019 (TBG SC); Godeke et al. Supercond. Sci. Technol. 2006 (SC wires review); Lackner & Martynova Plasma Phys. Control. Fusion 2014 (fusion power plants); ITER Physics Basis Nuclear Fusion 2007 (flag page numbers); Hämäläinen et al. RMP 1993 (MEG); Hadfield Nat. Photon. 2009 (SNSPD); Irwin Appl. Phys. Lett. 1995 (TES); Day et al. Nature 2003 (KID); Blais et al. PRA 2004; Wallraff et al. Nature 2004; Vion et al. Science 2002; Nakamura et al. Nature 1999; Martinis et al. PRL 2002; Makhlin et al. RMP 2001.

## 10. Known pitfalls to avoid

- Resistivity "zero" is always within measurement resolution; distinguish "perfect" from "measurably zero" — superconductors show ρ < 10⁻²⁰ Ω·m vs normal ~10⁻⁸.
- Meissner effect ≠ perfect conductivity: a perfect conductor traps flux; only a superconductor expels it (Meissner 1933).
- London theory is phenomenological; λ_L is not derivable without microscopic input (BCS gives λ via n_s).
- BCS predicts s-wave singlet; cuprates are d-wave singlet; Sr₂RuO₄ was *hypothesized* p-wave triplet — the triplet assignment is now contested (Level D/E).
- The "energy gap" in cuprates has nodes (d-wave); STM/ARPES see a *maximum* gap that can exceed 2Δ/k_BT_c ≈ 3.5 — BCS ratio is not universal.
- Pseudogap T* ≠ T_c; do not conflate the pseudogap phase with superconductivity.
- Heavy-fermion T_c values are in the mK–K range despite huge effective masses; Uemura scaling T_c ∝ n_s/m* is empirical.
- FFLO is theoretically allowed but experimentally elusive; claimed CeCoIn₅ FFLO signatures are contested (Level D).
- Sr₂RuO₄ chiral p-wave: μSR and Kerr signals exist but recent NMR Knight-shift data (Pustogow et al. 2019) argued *against* triplet — flag Level D/E.
- Majorana zero modes in nanowires: zero-bias peaks have multiple mundane explanations (Kondo, disorder, Andreev bound states); no confirmed topological qubit yet (Level D/E).
- Hydride records are at megabar pressures inside diamond-anvil cells; they are *real* superconductors (if reproducible) but are not ambient-pressure, ambient-temperature materials.
- Dias–Silvera 2020 carbonaceous sulfur hydride: retracted by Nature in 2022 — do not cite as established.
- LK-99 (2023): unverified, failed replication — Level E.
- Lu–N–H claim (Dias et al. 2023): heavily disputed, sample inhomogeneity — Level E.
- Twisted bilayer graphene superconductivity mechanism is unknown; dome near magic angle, T_c ~1–3 K — Level D.
- "Room-temperature ambient-pressure superconductor" does not exist as of cutoff — every claim is disputed or unverified.
- Flux quantization in units of h/2e proves *pairing*, not the pairing mechanism.
- BCS coherence length ξ_0 vs GL ξ(T): GL ξ diverges near T_c; do not confuse them.
- Penetration depth λ and coherence length ξ have *opposite* temperature dependence near T_c (λ diverges, ξ→0).
- Type-II criterion κ > 1/√2 is a GL-level statement; real materials have κ ≫ 1.
- Critical current J_c is *not* a thermodynamic quantity — it depends on pinning, geometry, and history.
- Flux creep means J_c is time-dependent; "critical state" models (Bean) are approximations.
- Vortex lattice melting ≠ first-order transition in all cases; 2D films have BKT physics.
- SQUID resolution ~fT/√Hz requires careful noise budgeting; 1/f noise dominates at low frequency.
- Josephson voltage standard defines the volt via K_J — it is *exact*, not a measurement with uncertainty.
- Ambegaokar–Baratoff I_cR_n = πΔ/(2e) is a zero-temperature SIS result; real junctions deviate.
- RCSJ model is a lumped-element approximation; real junctions have spatial structure.
- Proximity effect decays over ~ξ_N in normal metals; ferromagnets are different (oscillatory, ~ξ_F).
- Andreev reflection requires a clean N–S interface; disorder changes the conductance signature.
- ³He-A is a chiral p-wave superfluid with Weyl points; ³He-B is BW (isotropic) — do not conflate.
- ³He superfluidity is *not* described by BCS electron–phonon theory; it is a Fermi-liquid p-wave paired state (Leggett).
- Helium-4 condensate fraction at T=0 is ~10% (not 100%); interactions deplete the condensate.
- Second sound is a temperature wave unique to two-fluid superfluids; not present in superconductors in the same form.
- BEC–BCS crossover is smooth (no phase transition at unitarity); the "unitary gas" is scale-invariant.
- Exciton-polariton condensation is *not* superconductivity; do not conflate.
- Magnon condensation is a different phenomenon (D26/D50 boundary).
- Cuprate "stripes" are charge/spin order that competes/coexists with SC — not the SC itself.
- Pseudogap has no accepted single explanation (competing orders, RVB, fluctuating pairing, etc.) — Level D/E.
- "d-wave" refers to gap symmetry; the pairing *mechanism* is still unknown — do not equate symmetry with mechanism.
- Iron pnictides are *multi-band*; single-band BCS intuition fails; s± has sign-changing gaps on different Fermi surfaces.
- MgB₂ is a *two-gap* conventional phonon-mediated superconductor — an exception to single-gap BCS.
- Organic superconductors are low-T_c (≤ ~12 K) and often quasi-1D; dimensionality matters (fluctuations suppress T_c).
- Heavy-fermion SC often appears *near* a magnetic quantum critical point — correlation between QCP and SC is empirical, not proof of mechanism.
- UPt₃ has *multiple* superconducting phases (A, B, C) — evidence for unconventional order parameter; texture-rich.
- Nb₃Sn A15 compounds have *structural* (martensitic) transitions that complicate the pairing picture.
- Chevrel phases T_c ≤ ~15 K (Mo₆S₈ under pressure higher); not high-T_c in the cuprate sense.
- "High-T_c" historically meant > ~30 K (liquid-hydrogen range); modern usage is ambiguous — define per context.
- Hydride T_c records require megabar pressures; Debye temperature and λ_ep are enormous; whether the mechanism is conventional BCS is debated.
- Metallic hydrogen remains unmade; all "hydrogen" SC is hydrogen-rich compounds, not pure H.
- Flux-flow Hall angle sign changes in cuprates/vortex liquid are anomalous — not understood.
- Nernst signal above T_c in cuprates has multiple interpretations (vortex fluctuations, quasiparticle transport) — Level D.
- Time-reversal-symmetry-breaking in cuprate pseudogap (μSR, Kerr) is contested — Level D.
- Light-induced superconductivity (pump-probe) claims are transient and mechanism unclear — Level D.
- "Room-temperature superconductivity" as of 2026-11-24: no verified ambient-pressure, ambient-temperature superconductor exists.
- Do not present retracted papers (Dias–Silvera 2020) as established.
- Do not fabricate numerical values; every T_c, B_c2, J_c must be sourced.
- The isotope effect exponent α = −d ln T_c/d ln M is ~0.5 for weak-coupling BCS but varies; do not assume universality.
- The BCS ratio 2Δ(0)/k_BT_c = 3.53 is weak-coupling; strong-coupling Eliashberg gives larger values (Pb ~4.5).
- Coherence peaks in tunneling are a BCS *s-wave* signature; their absence in cuprates is consistent with d-wave but not proof.
- Knight shift measures spin susceptibility; its T-dependence distinguishes singlet vs triplet pairing — but only if the hyperfine coupling is understood.
- SQUID flux sensitivity is limited by junction asymmetry and 1/f noise; absolute calibration requires flux quantization.
- Critical-state Bean model assumes J_c uniform; real materials have field-dependent J_c(B,T).
- Vortex-core bound states (Caroli–de Gennes–Matricon) have spacing ~Δ²/E_F — hard to resolve in cuprates (short ξ).
- Andreev bound states in unconventional SC can mimic Majorana zero modes — a major experimental pitfall.
- Kondo effect in superconducting devices can produce zero-bias peaks — must be excluded before claiming Majorana.
- Disorder can destroy topological protection; Majorana claims require clean, ballistic, single-channel conditions.
- ³He textures are complex; do not simplify to bulk phases.
- The "superfluid density" n_s in cuprates is doping-dependent and much smaller than carrier density — Uemura plot is empirical.
- BKT transition in thin films has *universal* jump in superfluid stiffness — a precision test.
- Do not confuse the superconducting transition with the *pairing* temperature T* in cuprates.
- The pseudogap is *not* a superconducting gap; it is a separate energy scale.
- "Unconventional" means non-phonon-mediated *or* non-s-wave symmetry *or* broken additional symmetries — the term is used loosely; define per case.
- BCS–BEC crossover is *not* a phase transition; it is a smooth evolution.
- The unitary Fermi gas has *no* small parameter; it is a strongly coupled quantum liquid.
- Exciton-polariton condensation is a *bosonic* condensate of light–matter quasiparticles — not a paired-fermion superfluid.
- Magnon condensation is a *bosonic* condensate of spin waves — not superconductivity.
- Neutron-star superconductivity involves protons (¹S₀ or ³P₂ pairing) and possibly quark matter — beyond D29 scope; pointer only.
- Do not confuse "superfluid" with "superconducting" — neutral vs charged condensate.
- Do not confuse "Cooper pair" (BCS instability) with "Bose molecule" (BEC limit) — the crossover connects them.
- The BCS gap equation is *not* valid for strong coupling; Eliashberg is required.
- Eliashberg theory is *still* a Fermi-liquid-based theory; it fails for non-Fermi liquids (cuprates' strange metal).
- Marginal Fermi liquid phenomenology (Varma) is a model, not established theory — Level D.
- RVB theory (Anderson) is a *proposal* for cuprates — Level D.
- Stripe order is *competing* order, not the SC mechanism — Level C/D.
- Quantum critical superconductivity (Monthoux–Pines–Lonzarich) is a *mechanism proposal* — Level D.
- Spin-fluctuation pairing is supported by neutron resonance but not proven — Level C/D.
- Valence-fluctuation pairing in heavy fermions is plausible but not proven — Level D.
- Excitonic mechanism (Little 1964) has *never* been confirmed in any bulk superconductor — Level D.
- Plasmon mechanism is theoretically possible but not established — Level D.
- "Unconventional" does not mean "unknown" — it means "outside BCS-phonon-s-wave paradigm."
- All T_c values must be quoted with material, pressure, and doping; "the highest T_c" is meaningless without context.
- The record ambient-pressure T_c is ~138 K (Hg-1223, Schilling 1993; some reports ~156 K under pressure — flag).
- The record high-pressure T_c is ~250–260 K (LaH₁₀, 2020s) — but at ~170–200 GPa.
- "Room temperature" means ~300 K; no verified claim reaches this at ambient pressure.
- The BCS–BEC crossover has been *observed* in ultracold gases; the "BEC of molecules" and "BCS of atoms" are the two limits.
- The unitary gas has a *universal* ground-state energy ξ ≈ 0.37–0.42 E_F — a precision many-body result.
- Vortex lattices in rotating Fermi gases have been *imaged* — direct evidence of superfluidity.
- The Leggett frequency in ³He is a *collisionless* collective mode — direct evidence of pair coherence.
- The ³He-A phase has *Weyl points* — topological superfluid with chiral edge modes.
- ³He-B is topologically *non-trivial* in a different way (BW state).
- Half-quantum vortices exist in ³He-A and possibly Sr₂RuO₄ — evidence for spin-triplet pairing.
- The "Majorana" in ³He is a *different* quasiparticle — do not conflate with solid-state Majorana zero modes.
- Topological superconductivity in solids is *predicted* by theory; experimental confirmation is incomplete.
- The Kitaev chain is a *theoretical* model; real nanowires are disordered and multi-channel.
- The Fu–Kane proposal requires a *topological insulator* surface — Cu_xBi₂Se₃ is a candidate but not confirmed.
- Sr₂RuO₄ is the *best* candidate for intrinsic topological SC but the triplet assignment is contested.
- FeTe₀.₅₅Se₀.₄₅ shows zero-bias peaks in vortex cores — possible Majorana, contested.
- Half-Heusler superconductors (YPtBi, LuPdBi) are candidates — Level D.
- UTe₂ is a *new* candidate for spin-triplet SC (T_c ~2 K) — heavily studied, mechanism unknown.
- LaNiGa₂, CeRh₂As₂ are *noncentrosymmetric* candidates — Level D.
- The field is *moving fast*; any claim must be dated.

## 11. Open problems flagged for Part 12

- Mechanism of high-T_c cuprate superconductivity (d-wave pairing, pseudogap, stripes).
- Mechanism of iron-pnictide superconductivity (s± vs d-wave, nematicity role).
- Mechanism of heavy-fermion superconductivity (spin fluctuations vs valence fluctuations vs quantum criticality).
- Triplet pairing in Sr₂RuO₄ and UTe₂ (chiral p-wave vs other).
- Topological superconductivity and Majorana zero modes (experimental confirmation).
- Room-temperature ambient-pressure superconductivity.
- Hydride superconductivity mechanism (conventional vs unconventional at megabar pressures).
- FFLO state (experimental confirmation).
- Odd-frequency pairing (experimental signatures).
- Pair-density-wave order (cuprates).
- Time-reversal-symmetry-breaking in cuprate pseudogap.
- Strange-metal transport and its relation to pairing.
- Superconductivity in twisted bilayer graphene and other moiré systems.
- Nonequilibrium and light-induced superconductivity.
- Quantum-critical superconductivity (unified theory).
- Superconductivity in nickelates (sample quality, mechanism).
- Interfacial/2D superconductivity (FeSe/STO, gate-induced).
- High-T_c wire engineering (REBCO, BSCCO) for fusion and power.
- Superconducting qubit coherence (materials loss, two-level systems).
- Topological quantum computation with Majorana qubits.
- Superfluid ³He textures and skyrmions (modern experiments).
- BEC–BCS crossover physics (precision tests at unitarity).
- Exciton-polariton and magnon condensation (boundary with D15/D50).

## 12. Data sources for Part 13

- CODATA 2022 constants (e, ħ, k_B, K_J, Φ_0, μ_B, m_e).
- Superconducting materials databases: Materials Project, AFLOW, SUPERCONDUCTORS.ORG (flag: community-maintained, verify).
- T_c databases: "Superconducting Materials Database" (flag), NIST cryogenic materials database.
- ITER technical basis documents (flag: evolving).
- Review articles in *Reviews of Modern Physics*, *Reports on Progress in Physics*, *Annual Review of Condensed Matter Physics*, *Nature Reviews Materials*, *Superconductor Science and Technology*.
- Nobel Prize records (1913 Onnes; 1962 Bardeen/Cooper/Schrieffer; 1973 Josephson/Bardeen; 1987 Bednorz/Müller; 1996 Osheroff/Richardson/Lee; 2003 Abrikosov/Gorkov/Leggett; 2016 Thouless/Haldane/Kosterlitz for related topological work).

## 13. Status and next stage

Stage 1 complete. Stage 2 (TOC_AND_ALLOCATION.md) and Stage 3 (BIBLIOGRAPHY.md) follow. The treatise will be written in installments under `installments/PHYS-D29-Inst-NN.md`. The domain directory structure is `treatises/PHYS-D29-superconductivity/{plan,installments,audit,00_metadata.json}`.
