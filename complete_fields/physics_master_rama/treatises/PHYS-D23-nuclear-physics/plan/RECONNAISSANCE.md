---
title: "PHYS-D23 NUCLEAR PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D23-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "80,000 words (see TOC for allocation justification)"
department: "V — Quantum and Fundamental Physics (domain 23)"
---
# PHYS-D23 NUCLEAR PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D23-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 80,000 words (see TOC for allocation justification)
**Department:** V — Quantum and Fundamental Physics (domain 23)

## 1. Discipline identity

Nuclear physics is the study of atomic nuclei — composite systems of protons and neutrons bound by the strong nuclear force — their structure, reactions, decays, and the emergence of collective and single-particle behavior. It is the discipline that revealed the atomic nucleus, explained radioactive decay, produced quantum mechanics' most powerful many-body laboratory, and gave rise to fission, fusion, and the nuclear industry. It sits at the junction of quantum mechanics, few-body and many-body quantum theory, nuclear reactions, and nuclear astrophysics.

Etymology: "nucleus" (Latin, kernel/center) adopted by Rutherford 1911; "nuclear physics" distinguishes the study of nuclei (A > 1) from atomic physics (electronic structure, D18) and particle physics (elementary constituents, D22).

## 2. Scope

**In scope:**
- Nuclear static properties: masses and binding energies, charge radii, moments (quadrupole, magnetic), densities, neutron skins, halo nuclei.
- Nuclear models: liquid drop, Fermi gas, semi-empirical mass formula, shell model (spherical + deformed/Woods–Saxon), collective model (Bohr–Mottelson), Nilsson diagram, pairing, cluster models, ab initio approaches (no-core shell model, QMC, chiral EFT), energy density functional (Skyrme/Gogny/relativistic).
- Nuclear reactions: elastic/inelastic scattering, optical model, compound nucleus (Hauser–Feshbach), direct and transfer reactions (DWBA, ADWA), fusion (barrier penetration), heavy-ion collisions.
- Nuclear structure phenomena: shell closures/magic numbers, pairing correlations, deformation, shape coexistence, isomerism (K-isomers), halo and neutron skins, pygmy and giant resonances.
- Fission: mechanism, fragment distributions, delayed neutrons, chain reactions, subcritical systems, accelerator-driven systems (physics, not reactor engineering).
- Fusion: stellar nucleosynthesis burning (cross-ref D32), terrestrial fusion physics (cross-ref D36 plasma physics); confinement cross-refs only.
- Decay modes: α, β±, electron capture, γ, spontaneous fission, proton/neutron emission, cluster decay.
- Nuclear astrophysics interface: s-process, r-process, p-process, ν-process, branching at s-process waiting points; sites belong to D32.
- Applications: power, medicine cross-ref, radiometric dating, tracers, materials modification, detection.

**Out of scope (deferred):**
- Particle physics / QCD internals / Standard Model structure → **D22**; chiral EFT nuclear forces are treated here only as far as they enter nuclear structure calculations.
- Astrophysical sites (supernovae, neutron star mergers as sites, nucleosynthesis site physics, stellar structure) → **D32/D31/D33**.
- Reactor engineering, criticality safety engineering, fuel cycles → **D43**; medical physics applications → **D40**; accelerator design → **D45**; detector engineering → **D41**.
- QFT formalism used in nuclear theory (second quantization foundations) → **D21**; general scattering theory foundations → **D20**.

## 3. Branch/subdiscipline map

1. Nuclear structure: masses/binding, radii, moments; shell model; collective model; pairing; deformation; exotic nuclei (halo/skin); isomers; giant resonances.
2. Nuclear reactions: two-body collisions, optical model, compound/direct/semi-direct mechanisms, transfer, fusion, fission dynamics.
3. Radioactivity and decay: α, β, γ, EC, SF, cluster, proton/neutron emitters; delayed processes.
4. Nuclear fission physics: potential energy surfaces, fragment yields, prompt/delayed neutrons, ternary fission.
5. Fusion physics: barrier penetration, stellar burning rates (physics side), terrestrial confinement cross-refs.
6. Nuclear many-body theory: Hartree–Fock, RPA/QRPA, shell model diagonalization, GCM, ab initio.
7. Nuclear astrophysics interface: nucleosynthesis processes and required nuclear inputs.
8. Applications: energy, medicine (cross-ref), dating, industry, detection.
9. Historical development (1896–present).
10. Experimental methods (mass spectrometry, Penning traps, storage rings, γ spectroscopy, radioactive beams) — methods generic → D41; nuclear-specific here.

## 4. Mathematical prerequisites

Quantum mechanics (Hilbert space, angular momentum coupling, identical particles), differential equations, linear algebra (diagonalization of large matrices), group theory (rotational groups SU(2), seniority, seniority schemes), tensor algebra, numerical methods, probability/statistics (compound nucleus, level densities), scattering theory basics (phase shifts, S-matrix). Supplied by D03 (PDE/special functions/Green's functions), D07 (statistical mechanics of nuclear level density), D20 (QM + scattering), D21 (second quantization as used).

## 5. Notation conventions (fixed for this treatise)

- Nucleus: (Z, N, A) with Z protons, N neutrons, A = Z + N mass number; shorthand ^A_ZX or ^AX.
- Binding energy B(A,Z) in MeV; binding energy per nucleon B/A; mass excess Δ in u or MeV; atomic mass unit u = 931.49410242 MeV/c² (CODATA 2022).
- Radius R = r₀A^(1/3), r₀ ≈ 1.2 fm (1 fm = 10⁻¹⁵ m); charge radius ⟨r²⟩^{1/2}.
- Deformation parameter β₂ (and β₃, β₄); Nilsson asymptotic quantum numbers [N n_z Λ]Ω.
- Cross sections σ (barn, 1 b = 10⁻²⁸ m²); S-factor S(E) for charged-particle reactions; astrophysical reaction rates ⟨σv⟩.
- Level density ρ(E) in MeV⁻¹; γ-strength function f(E1); transmission coefficients T_l.
- Energies in MeV (nuclear) or keV where noted; lengths in fm; times in s or yr for half-lives.
- Natural constants: ℏc = 197.3269804 MeV·fm; e²/(4πε₀) = 1.4399645 MeV·fm; neutron/proton masses, Q-values from AME2020/NUBASE2012.
- Shell model orbitals labeled nlj with j = l ± ½; magic numbers Z,N ∈ {2, 8, 20, 28, 50, 82, 126} (+ possible 184 superheavy).

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D20 Quantum Mechanics | D23 uses QM (angular momentum, identical particles, coupled channels, variational principle) as stated tools; foundations/scattering formalism → D20. |
| D21 QFT | Second quantization, Fock space, operator formalism → D21; nuclear shell model is second quantization *applied*, treated here phenomenologically. |
| D22 Particle Physics | Nucleon structure, quark-gluon structure of nuclei, QCD → D22/D21; D23 treats nucleons as effective degrees of freedom; chiral EFT enters only as a nuclear force input. |
| D31/D32 Astrophysics | Nuclear *processes* (s/r/p/ν-process physics, reaction rates as functions of nuclear inputs) stay in D23; stellar sites, stellar structure, supernova/merger dynamics → D32/D31; nucleosynthesis networks and site yields → D32 with cross-ref to D23 for rates. |
| D33 Cosmology | Big Bang nucleosynthesis → D33; nuclear physics input cited, not re-derived. |
| D36 Plasma Physics | Fusion confinement (magnetic, inertial, electrostatic) and plasma physics → D36; D23 covers the nuclear cross sections, barrier penetration, and burn physics. |
| D41 Experimental Physics | Generic detector/instrument/statistics method → D41; nuclear-specific instrumentation (Penning traps, storage rings, recoil separators, γ arrays) → D23 with cross-ref. |
| D43 Applied Physics | Reactor engineering, criticality safety, fuel cycle, power plant systems → D43; D23 covers chain-reaction physics, delayed neutron physics, ADS concept physics only. |
| D40 Medical Physics | Radiotherapy physics, dosimetry, imaging, clinical applications → D40; D23 covers production and decay physics of medical isotopes. |
| D45 Accelerator Physics | Accelerator design/beam dynamics → D45; nuclear physics *uses* accelerators as sources. |
| D42 Computational Physics | Numerical algorithms → D42; nuclear many-body methods (shell model codes, DFT solvers, QRPA, GCM) described at physics level here. |
| D07 Statistical Mechanics | Ensemble theory → D07; nuclear level density/compound nucleus statistical assumptions applied here. |

## 7. Key figures and canonical contributions (verified)

- Becquerel (1896) radioactivity; Curie & Curie (polonium/radium 1898, isolation); Rutherford (α/β rays, transmutation 1900s); Soddy (isotopes concept 1913, with Fajans); Geiger–Marsden experiment & Rutherford scattering 1909–1911.
- Chadwick (neutron 1932); Irène & Frédéric Joliot-Curie (artificial radioactivity 1934); Enrico Fermi (neutron-induced radioactivity, β theory 1933–34); Szilard (patent on neutron chain reaction 1934); Hahn & Strassmann (fission chemistry 1938); Meitner & Frisch (fission explanation 1939); Bohr & Wheeler (fission theory 1939); Bethe & Weizsäcker (mass formula 1935); Gamow (α-decay 1928); Gurney & Condon (1928); Heisenberg (isospin 1932); Wigner (1937).
- Mayer (shell model 1948–49); Jensen (independently, 1949); Goeppert-Mayer & Jensen Nobel 1963; Nilsson (deformed shell model 1955); Bohr (compound nucleus 1936, collective model 1953); Mottelson; Hill & Wheeler (fission barrier 1953); Strutinsky (shell corrections 1967–68); Bardeen–Cooper–Schrieffer analogy → nuclear pairing phenomenology.
- Manhattan Project: Fermi (Chicago Pile 1942), Los Alamos (Serber Primer 1943; Oppenheimer; Bethe; Peierls; Frisch); Trinity 1945; Little Boy (Hiroshima) & Fat Man (Nagasaki).
- Hydrogen bomb: Teller–Ulam configuration; Mike test 1952 (Enewetak).
- Nuclear astrophysics: B²FH 1957 (s/r/p-processes); Hoyle (resonance prediction 1953/1954); Caughlan & Fowler reaction-rate compilation 1988; modern r-process sites (neutron star mergers — GW170817 kilonova 2017).
- Modern structure: Skyrme/Hartree–Fock, Gogny, relativistic mean field, chiral EFT forces, ab initio (NCSM, QMC, coupled-cluster), radioactive beam facilities (GANIL, RIBF, FRIB, FAIR).

## 8. Landmark experiments/evidence

- Geiger–Marsden α-scattering (1909–1911) → nuclear size/existence.
- Rutherford's scattering law; Geiger–Nuttall law for α decay (1911).
- Soddy/Fajans displacement rules; isotope discovery.
- Chadwick's beryllium radiation experiment (1932) → neutron.
- Fermi's neutron-induced radioactivity (Rome 1934); slow-neutron + cadmium experiments.
- Hahn–Strassmann radiochemistry; Joliot-Curie neutron discovery of induced activity.
- Cockcroft–Walton (1932) first artificial disintegration; Lawrence cyclotron.
- Frisch–Peierls memorandum (1940); criticality experiments (Fermi Subcritical Assembly 1944); Chicago Pile (Dec 2, 1942); Trinity (July 16, 1945).
- Cross sections measured at accelerators worldwide; mass spectrometry (Aston, Bainbridge, Mattauch); Penning traps (ISOLTRAP, TITAN, JYFLTRAP); storage rings (ESR/CSRe); γ-ray spectroscopy (Ge detectors, GRETINA, AGATA); radioactive beam facilities (ISOLDE, RIBF, FRIB, SPIRAL2).
- Charge radii via electron scattering (Hofstadter), muonic atoms (CREMA), isotope shifts; PREX-II parity-violating measurement of neutron skin in 208Pb (2021).
- Kilonova GW170817 r-process evidence (2017).

## 9. Research literature (primary anchors)

Tier-1 primary: Rutherford 1911; Chadwick 1932; Hahn & Strassmann 1939; Meitner & Frisch 1939; Bohr & Wheeler 1939; Bethe & Weizsäcker 1935; Mayer 1948/49; Jensen 1949; Bohr & Mottelson 1953/75; Nilsson 1955; Hill & Wheeler 1953; Strutinsky 1968; Wilkinson NUBASE lineage; Firestone Table of Isotopes; AME2020; NUBASE2012; Caughlan & Fowler 1988; B²FH 1957; Bohr Atomic Physics and Human Knowledge; Serber Los Alamos Primer; Amaldi (ed.) Fermi's Nuclear Physics lectures; Segrè *Enrico Fermi, Physicist*; Rhodes *Making of the Atomic Bomb* & *Dark Sun*; ENDF/B-VIII.0; IAEA Nuclear Data Services; NNDC.

Tier-2 candidate texts (all real): Blatt & Weisskopf *Theoretical Nuclear Physics* (1952); Bohr & Mottelson *Nuclear Structure* I–II (1969/1975); Ring & Schuck *The Nuclear Many-Body Problem* (1980); Nilsson & Ragnarsson *Shapes and Shells in Nuclear Structure* (1995); Krane *Introductory Nuclear Physics* (1988); Wong *Introductory Nuclear Physics* (1990/2012); Evans *The Atomic Nucleus* (1955); Heyde *Basic Ideas and Concepts in Nuclear Physics* (1999); Satchler *Direct Nuclear Reactions* (1983); Vandenbosch & Huizenga *Nuclear Fission* (1973); Fröbrich & Lipperheide *Theory of Nuclear Reactions* (1996); Hodgson *Nuclear Reactions and Nuclear Structure* (1992); Greiner & Maruhn *Nuclear Models* (1996); Clayton *Principles of Stellar Evolution and Nucleosynthesis* (1968/1983); Leo *Techniques for Nuclear and Particle Physics Experiments* (1994); Knoll *Radiation Detection and Measurement* (2010).

Tier-3 databases/reviews: NNDC (ENSDF, NuDat, Wallet Cards), IAEA Nuclear Data Services, ENDF/B-VIII.0, RIPL-3, AME/NUBASE evaluations, CODATA 2022, modern reviews (Bender et al. RMP 2003; Sorlin & Porquet PPNP 2008; Arnould et al. Phys. Rep. 2007; Thielemann et al. PPNP 2013; Erler et al. Nature 2012; PREX Collaboration PRL 2021; Holt et al. ANRNP 2010; Epelbaum et al. RMP 2009; Carlson et al. RMP 2015; Escher et al. RMP 2012).

Tier-4 historical: Rhodes; Serber; Segrè; Pais *Inward Bound* (1986); Kragh *Quantum Generations* (1999); Close *Too Hot to Handle* (2019) — verify editions.

## 10. Known pitfalls to avoid

- Do not conflate binding energy per nucleon with nuclear stability boundaries (drip lines).
- Liquid drop vs shell model are complementary regimes; avoid presenting either as "the" model.
- Fission ≠ fusion; chain reaction requires k≥1; delayed neutron importance in reactor control (physics only).
- Stellar fusion cross sections are Coulomb-barrier suppressed; terrestrial fusion requires plasma confinement (D36).
- Historical accuracy: Hahn & Strassmann did the chemistry; Meitner & Frisch the physics explanation; Bohr & Wheeler theory; Szilard patent filed 1934 (granted 1936); Frisch–Peierls memorandum 1940.
- "Magic numbers" are approximate; islands of inversion (N=20, 28); shell quenching at drip lines — flag as open.
- Isospin is approximate (broken by Coulomb + neutron-proton mass difference); seniority pairing is schematic.
- Cross-section units: barns; S-factors in MeV·b; rates in cm³ mol⁻¹ s⁻¹ (N_A⟨σv⟩).
- Mass models: distinguish measured masses (AME2020), evaluated decay data (NUBASE2012), and theoretical predictions (must be labeled Level D/E when extrapolated).
- Do not attribute modern facilities or facilities' physics to D41; keep generic instrumentation there.

## 11. Completion criteria

All 15 parts developed; ≥75k words (target 80k); audit file `audit/PHYS-D23_AUDIT.md` signed off before COMPLETE status. Research cutoff recorded at each stage; bibliography entries verified against real sources only.
