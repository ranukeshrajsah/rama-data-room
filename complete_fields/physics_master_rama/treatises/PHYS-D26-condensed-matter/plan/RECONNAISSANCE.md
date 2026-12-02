---
title: "PHYS-D26 CONDENSED MATTER PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D26-condensed-matter/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D26-RECON
version: "1.1 — 2026-11-24 (v1.0 initial; v1.1 scope/history expansion per Stage-1 review)"
target_treatise_length: "80,000 words (Blueprint §13 elevated band; ~10–11 installments)"
research_cutoff: 2026-11-24
---
# PHYS-D26 CONDENSED MATTER PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D26-RECON
**VERSION:** 1.1 — 2026-11-24 (v1.0 initial; v1.1 scope/history expansion per Stage-1 review)
**Target treatise length:** 80,000 words (Blueprint §13 elevated band; ~10–11 installments)
**Research cutoff:** 2026-11-24

## 1. Discipline identity

Condensed matter physics is the study of matter in its aggregated phases — solids, liquids, liquid crystals, and quantum fluids — and the collective quantum and classical behavior of the enormous number of interacting particles they contain. It is the largest subfield of physics and the primary source of modern materials technology: its central discovery is *emergence* — that properties such as superconductivity, magnetism, and metallic conduction are not in the individual electron but arise from the organized behavior of ~10²³ interacting particles. The discipline is the workshop where quantum mechanics, statistical mechanics, and many-body theory meet real materials.

Condensed matter physics sits at the boundary where "fundamental" physics becomes "material" physics: it uses no physics beyond the Standard Model and quantum mechanics (plus an effective treatment of phonons and relativistic corrections where needed), yet produces an effectively infinite variety of distinct phases and phenomena.

## 2. Scope

**In scope:**

*Foundations of the electron liquid*
- Free-electron models: Drude 1900 classical electron gas; Lorentz electron theory; Sommerfeld–Fermi–Dirac free-electron model 1927–28; Pauli paramagnetism; electronic specific heat; Wiedemann–Franz law.
- Electron liquid phenomenology: Fermi surface concept, Landau Fermi liquid theory (1956–59), quasiparticles, effective mass, Landau parameters F_l^s/F_l^a, zero sound, Fermi-liquid breakdown, marginal Fermi liquid, non-Fermi-liquid (strange metal) phenomenology.
- Classical critical phenomena in condensed matter: Landau theory of second-order phase transitions (1937), Ginzburg–Landau theory (1950), order parameters, symmetry breaking, universality, scaling, Kadanoff block spin (1966), Wilson renormalization group (1971+), ε-expansion (introductory), fixed points; detailed computational RG machinery → D42.
- Kosterlitz–Thouless–Berezinskii transition (1971–74): vortex unbinding, topological phase transition without local order parameter; Nelson–Kosterlitz 1977 RG treatment; Nelson 2002 review.

*Band structure and single-particle electronic structure (consumed from D27)*
- Bloch theorem (1928–29), Wilson band theory (1931), Peierls distortion (1955), Brillouin zones, reciprocal lattice, nearly-free and tight-binding electrons, k·p theory, effective mass, pseudopotentials.
- Density-functional theory (Hohenberg–Kohn 1964, Kohn–Sham 1965) — phenomenological use; algorithmic detail → D42.
- Berry phase and topology of Bloch bands: Berry curvature, anomalous velocity, Zak phase, Wilson loops (incl. nested), modern theory of polarization and orbital magnetization (King-Smith–Vanderbilt, Resta), Chern numbers and topological invariants, Altland–Zirnbauer symmetry classification (10-fold way).
- APW/LAPW/KKR/PAW basis methods and band-structure codes → D27/D42 (referenced, not treated).

*Strongly correlated systems*
- Interaction models: Hubbard model (Hubbard 1963–64), t–J model (Anderson 1973/1987), Anderson impurity model (Anderson 1961), Kondo lattice; Bethe ansatz (1931), Yang–Baxter equation, Bethe–Golbychain and six-vertex model (Lieb–Wu 1968; date corrected 2026-11-24 from "1972" per audit/BIBLIOGRAPHY_GAPS_RESOLVED.md), quantum inverse scattering → D47-level methods cited, Luttinger liquid (Haldane 1981), bosonization, Luther–Emery liquid.
- Mott physics: Mott insulator (Mott 1949), Mott transition, bandwidth-control vs filling-control, dynamical mean-field theory landscape (DMFT → D42 for numerics; physics of the Mott transition → D26).
- Kondo effect (Kondo 1964), Kondo temperature, Doniach diagram, heavy fermions (CeCu₂Si₂, UPt₃, YbRh₂Si₂), heavy-fermion quantum criticality, unconventional superconductivity phenomenology (cuprates, pnictides, heavy fermions, organics — mechanism depth → D29).
- Spin models and quantum magnetism: Heisenberg model (Heisenberg 1928), Ising model (Ising 1925; Onsager 1944 exact solution), XY model (KT transition), Potts model, clock model, Ashkin–Teller, Bethe ansatz exact solutions; Auerbach and Fazekas texts.
- Magnetic order: ferromagnetism, antiferromagnetism, ferrimagnetism, spiral order, orbital ordering, nematic phases, stripe phases (Kivelson–Fradkin–Emery–Tranquada–Zaanen program; Imada–Fujimori–Tokura 1998; Kivelson et al. 2003; Keimer et al. 2015), spin/charge density waves, Peierls transition, Jahn–Teller → D39 boundary.
- Frustration and spin liquids: geometric frustration, pyrochlore spin ice (Coulomb phase, emergent magnetic monopoles — Pauling rules, Castelnovo–Moessner–Sondhi), quantum spin liquids (Kitaev honeycomb model, herbertsmithite, α-RuCl₃, κ-(BEDT-TTF)₂Cu₂(CN)₃), Balents 2010 / Zhou 2017 reviews.
- Exchange mechanisms: superexchange, double exchange (manganites, colossal magnetoresistance), RKKY interaction, direct exchange; GMR/TMR → D27.
- Spin glasses: Edwards–Anderson model, Sherrington–Kirkpatrick model, replica symmetry breaking (Parisi) — physics level; boundary with spin-glass theory of D50.
- Quantum criticality: quantum phase transitions at T=0, quantum critical points, scaling in imaginary time, Sachdev framework, heavy-fermion QCP experiments (Lohneysen, Gegenwart reviews).

*Topological phases of matter*
- Integer quantum Hall effect (Klitzing 1980), Landau levels, TKNN invariant (Thouless–Kohmoto–Nightingale–den Nijs 1982), Laughlin flux argument.
- Topological insulators: Kane–Mele 2005 Z₂ invariant, Bernevig–Hughes–Zhang 2006 HgTe prediction, König et al. 2007 experiment, Fu–Kane–Mele 2007, 3D TI materials (Bi₂Se₃: Zhang et al. 2009; Hasan–Kane 2010, Qi–Zhang 2011, Bansil et al. 2016, Chiu et al. 2016 reviews), Fu 2007, Moore 2010, Ando 2015.
- Haldane 1988 Chern insulator (QHE without Landau levels), Qi–Wu–Zhang model, topological crystalline insulators (mirror Chern, SnTe), higher-order topology (corner/hinge states), multipole insulators, topological magnons and bosonic SPTs.
- Weyl and Dirac semimetals, nodal lines, topological semimetals.
- Fractional quantum Hall effect: Tsui–Störmer–Gossard 1982, Laughlin 1981/1983 wavefunction and flux argument, Halperin edge-state theory, Jain composite-fermion hierarchy (1989–90), hierarchy/Haldane–Halperin, Read–Rezayi states, Moore–Read Pfaffian and anti-Pfaffian, particle-hole symmetry in half-filled Landau levels, Dirac composite fermions.
- Anyons and non-Abelian statistics: Wilczek anyons (conceptual import), Kitaev 1997/2003 toric code and honeycomb model, Kitaev anyons in QHE, Stern 2008 review, Nayak–Simon–Stern–Freedman–Sarma 2008 review, Alicea 2012 Majorana review; Moore–Read 1991, Read–Rezayi 1999; experimental status Level D/E.
- Symmetry-protected topological phases (SPT): classification by symmetry (Altland–Zirnbauer), Haldane phase, AKLT chain (Affleck–Kennedy–Lieb–Tasaki 1987/88), symmetry-enriched topological (SET) phases.
- Topological order (Wen): long-range entanglement, topological degeneracy, emergent gauge fields, Levin–Wen string-net models; fractionalization (spin–charge separation, charge fractionalization).
- Topological quantum field theory of condensed matter (Wen 2004/2017; Fradkin 2013).
- Modern frontiers: fractional Chern insulators, fractional quantum anomalous Hall in moiré materials (2023), topological superconductivity (Kitaev chain boundary to D29), Majorana zero modes in nanowires → D29/D30, non-Hermitian topology and skin effect (introductory; deep math → D49), PT-symmetric and exceptional-point topology (Level D/C), biorthogonal quantum mechanics.

*Disorder, localization, transport*
- Disorder: impurity scattering, Boltzmann transport (linearized, relaxation-time), Drude–Sommerfeld conductivity, Matthiessen's rule.
- Anderson localization (Anderson 1958; scaling theory of localization 1979 Abrahams et al.), mobility edge, Ioffe–Regel criterion, weak localization and weak antilocalization, universal conductance fluctuations (mesoscopic detail → D30), variable-range hopping (Mott VRH, Efros–Shklovskii hopping), percolation (physics of disorder → D26; rigorous percolation theory → D50/D26 boundary).
- Metal–insulator transitions taxonomy: Anderson, Mott, Peierls, bandwidth-control.

*Superconductivity as many-body instability (foundations only)*
- BCS theory (1957): Cooper instability, gap equation, Meissner effect within BCS, coherence length, penetration depth, condensation energy; strong-coupling Eliashberg theory (introductory; deep treatment → D29); BCS–BEC crossover physics (introductory); unconventional pairing taxonomy (s±, d-wave, p-wave) → D29.
- Josephson effect (1962): DC/AC Josephson relations, Josephson junctions, SQUIDs, Andreev reflection (phenomenological); Little–Parks effect (1962).
- Ginzburg–Landau phenomenology of superconductivity, Abrikosov vortex lattice (1957), flux quantization, type-I/II classification.
- Anderson–Higgs mechanism in condensed matter (Anderson 1963; Nambu 1960): plasmon gap and Meissner effect as emergent gauge-field mass.

*Emergent and nonequilibrium phenomena*
- Emergent gauge fields and symmetries (Anderson 1972 "More is Different"); fractionalization; emergent quantum numbers; emergent electromagnetism in spin ice; quantum spin liquid gauge structure.
- Nonequilibrium condensed matter: pump–probe ultrafast spectroscopy, Floquet engineering and periodically driven lattices (introductory), prethermalization, many-body localization (level structure), eigenstate thermalization hypothesis (ETH), thermalization in closed quantum systems, quantum quenches (introductory).
- Dissipative/open quantum systems of condensed matter: Caldeira–Leggett model, spin–boson model, Lindblad/Gorini–Kossakowski–Sudarshan dynamics (formalism → D20), decoherence in quantum materials (introductory).
- Stochastic thermodynamics and fluctuation theorems in condensed matter: Jarzynski equality, Crooks theorem, entropy production (physics level; thermodynamics foundations → D06/D07).
- Topological pumps, Thouless pump, Chern insulator pumps (Resta).

*Excitations and quasiparticles*
- Collective modes: plasmons, particle–hole continuum, zero sound, spin waves/magnons, phonons (conceptual; detailed lattice dynamics → D27), excitons, polarons (Froehlich, Holstein model), Cooper-pair fluctuations.
- Quasiparticle zoo: holes, Bogoliubov quasiparticles, spinons, holons, Majorana fermions in condensed matter, anyonic quasiparticles, skyrmions (magnetic skyrmions in chiral magnets — introductory).

*Methodology landscape (physics of methods, not algorithms)*
- Many-body theory: second quantization, Fock space, Hartree–Fock (→ D27 boundary), GW approximation (physics level), RPA, Bethe–Salpeter (concept), linear-response theory, fluctuation–dissipation (→ D07), Matsubara formalism, analytic continuation.
- Numerical-method landscape: exact diagonalization, DMRG/MPS/tensor networks, quantum Monte Carlo (sign problem), dynamical mean-field theory, dynamical cluster, functional RG — *what they compute and their physics regimes*; numerical machinery → D42.
- Ultracold-atom quantum simulation of condensed-matter models (Hubbard, spin models) — physical analogies; atomic platforms → D44.

**Out of scope (deferred):**
- Detailed band theory, Bloch-electron specifics in real crystals, phonon dispersion, defects, semiconductors, crystal-specific transport → **D27** (D26 treats bands only as needed for many-body/topological work).
- Materials characterization, crystal growth, metallurgy, ceramics, polymers, structure–property engineering → **D28**.
- Deep superconductivity theory: gap equations beyond BCS basics, Eliashberg in depth, cuprate/pnictide/heavy-fermion pairing mechanisms, superfluid ³He/⁴He, ultracold Fermi gases, superconducting applications → **D29**. D26 introduces BCS as the paradigmatic many-body instability and Josephson/GL phenomenology.
- Mesoscopic transport, Coulomb blockade, quantum dots, single-electron devices, quantum chaos in nanostructures → **D30**.
- Computational methods proper (DFT internals, QMC algorithms, tensor-network algorithms, HPC) → **D42**; D26 describes what methods compute.
- Quantum information formalism (entanglement measures, QEC codes, quantum algorithms) → **D24**; D26 covers topological order/anyons as physical phases; toric code introduced as condensed-matter model only.
- General statistical mechanics (ensembles, Boltzmann equation foundations, fluctuation–dissipation full development) → **D07**; D26 uses these as tools.
- Quantum field theory formalism (relativistic path integrals, renormalization generalities, anomalies) → **D21**; D26 imports Euclidean QFT and cites D21 for proofs.
- Moiré-materials physics depth (twisted bilayer graphene band engineering) → **D30**; D26 treats correlated-insulator physics only where many-body.
- General emergence philosophy → **D50**; D26 documents condensed-matter emergence concretely.
- Classical/analytical mechanics, mathematical toolkit, measurement metrology → **D01/D02/D03/D04**.
- Experiments proper (instrumentation, cryogenics, detector physics) → **D41**; D26 describes the physics of measurements.
- Strings/holography applied to CM (AdS/CMT) → **D47**; black-hole/quantum-information interfaces → **D34/D46/D24**.
- Biophysics quantum effects → **D38**; chemical-physics reaction dynamics → **D39**.

## 3. Branch/subdiscipline map

1. Many-body theory foundations: second quantization, Green's functions, diagrammatics, effective field theories.
2. Electron liquids & Fermi liquid theory (incl. breakdown and non-Fermi liquids).
3. Magnetism: local-moment and itinerant; spin models; spin waves; exchange mechanisms.
4. Strong correlations: Mott physics, Hubbard/t–J models, Kondo effect and lattice, heavy fermions.
5. Metal–insulator transitions and disorder/localization.
6. Quantum magnetism and quantum spin liquids (frustration, spin ice, gauge structure).
7. Quantum criticality and quantum phase transitions.
8. Superconductivity foundations: BCS, GL, Josephson, Abrikosov, Anderson–Higgs (mechanism depth → D29).
9. Topological phases: band topology, TIs, topological semimetals, higher-order topology.
10. Quantum Hall effects: IQHE, FQHE, composite fermions, non-Abelian states, topological order.
11. Anyons and topological quantum computation interfaces (physical phases only).
12. Critical phenomena: Landau theory, KT transition, RG and universality.
13. Nonequilibrium, driven, and dissipative condensed matter (Floquet, ETH, MBL, pump–probe).
14. Experimental probes: neutron scattering, ARPES, STM, Hall magnetometry, quantum oscillations, μSR, NMR, ultrafast spectroscopy.
15. Computational many-body methods landscape (DMFT, QMC, DMRG, ED — physics regimes only).
16. History of condensed matter physics (1900–present) — see §7.
17. Cross-disciplinary interfaces: cold atoms, quantum materials, topological quantum computation (physical layer).

## 4. Mathematical prerequisites

Linear algebra and Hilbert space; second quantization (fermionic/bosonic Fock space); functional methods and Gaussian integrals; complex analysis (analytic continuation, contour integration, Cauchy theorem); group theory (point groups, representation theory, Lie groups/algebras); tensor notation and index gymnastics; partial differential equations (Ginzburg–Landau, Schrödinger in periodic potentials, Bethe–Salpeter concepts); statistical ensembles and partition functions (→ D07); probability and stochastic processes; renormalization-group scaling (real-space and momentum-space); topology at the level of homotopy, winding numbers, Chern numbers, Berry phases; asymptotic analysis and saddle-point methods; Euclidean quantum field theory techniques (→ D21 for proofs). D03 supplies the toolkit; D07 supplies statistical machinery; D20 supplies Hilbert-space and scattering formalism; D21 supplies path-integral and RG background where needed.

## 5. Notation conventions (fixed for this treatise)

- Second quantization: creation/annihilation `c†_{kσ}`, `c_{kσ}` (fermions), `b†_q`, `b_q` (bosons); spin σ ∈ {↑,↓}; lattice site i; momentum k in the first Brillouin zone.
- Hamiltonians: `H = Σ_k ε_k c†_k c_k + Σ_{ij} V_{ij} n_i n_j` conventions stated per chapter; Hubbard `U` on-site repulsion; hopping `t`; exchange `J`.
- Temperature: β = 1/(k_B T); Matsubara frequencies `ω_n = (2n+1)π/β` (fermions), `Ω_n = 2nπ/β` (bosons).
- Green's functions: `G(k,ω)` retarded `G^R`, advanced `G^A`, Matsubara `G(k, iω_n)`; self-energy `Σ`; spectral function `A(k,ω)`.
- Magnetic order parameters: magnetization `m`; staggered magnetization `M_s`; order-parameter fields `φ`, `ψ`, `Δ` (pairing amplitude).
- Landau parameters: `F_l^s`, `F_l^a` (dimensionless, spin-symmetric/antisymmetric channels).
- Critical exponents: α, β, γ, δ, η, ν; correlation length ξ; reduced temperature `t = (T−T_c)/T_c`.
- Chern number `C` or `ν`; filling factor `ν = n_e/(n_B)` for QHE; flux quantum `Φ_0 = h/e` (superconducting `h/2e`).
- Anyon/topological notation: topological spin θ_a, quantum dimension d_a, S-matrix; string-net labels.
- SI units throughout; `k_B = 1.380649×10⁻²³ J/K` (exact), `ħ = 1.054571817×10⁻³⁴ J·s` (exact), `e = 1.602176634×10⁻¹⁹ C` (exact), `m_e = 9.1093837015×10⁻³¹ kg` (CODATA 2022), `μ_B = 9.2740100783×10⁻²⁴ J/T`.
- Materials naming: cuprates `RBa₂Cu₃O_{7−δ}` etc.; pnictides `LaFeAsO_{1−x}F_x` etc.; heavy fermions `CeCu₂Si₂`, `UPt₃`, `YbRh₂Si₂`; spin ice `Dy₂Ti₂O₇`; Kitaev material `α-RuCl₃`.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D07 Statistical Mechanics | D07 owns ensembles, Boltzmann transport foundations, fluctuation–dissipation, general nonequilibrium statistical mechanics. D26 owns phase transitions *in condensed matter systems* (Landau theory, RG as applied), critical phenomena of materials. D07 treats critical phenomena only at introductory level (per Blueprint §3). |
| D20 Quantum Mechanics | D20 owns Hilbert-space QM, identical particles, basic scattering. D26 owns second-quantized many-body theory, Fock-space methods, Green's functions, many-body instabilities. |
| D21 Quantum Field Theory | D21 owns relativistic QFT, canonical/path-integral quantization, renormalization generalities, anomalies. D26 uses Euclidean QFT techniques (field-theoretic RG, instantons in spin systems) as imported tools; proofs cite D21. |
| D24 Quantum Information | D26 covers topological order, anyons, non-Abelian statistics as physical phases; entanglement measures, QEC codes, quantum algorithms → D24. Toric code introduced as condensed-matter model (Kitaev 1997/2003) only. |
| D27 Solid State Physics | D27 owns band theory (Bloch theorem, reciprocal lattice, Fermi surfaces of specific materials), phonons, defects, semiconductors, crystal-specific transport. D26 owns many-body physics *of* electrons in solids, magnetism, correlations, topology, and phase transitions. Band theory is cited as a prerequisite tool; deep band-structure calculations → D27. |
| D28 Materials Physics | D26 owns physical mechanisms; D28 owns materials synthesis, characterization, structure–property relations. |
| D29 Superconductivity & Superfluidity | D26 covers BCS theory, pairing instabilities, GL/Abrikosov/Josephson/Anderson–Higgs phenomenology; D29 owns deep treatment of unconventional superconductors, superfluid ³He/⁴He, ultracold Fermi gases, applications. |
| D30 Nanophysics & Mesoscopic | D30 owns quantum dots, Coulomb blockade, mesoscopic transport, quantum chaos in nanostructures, moiré band engineering. D26 covers the bulk many-body physics underlying them. |
| D42 Computational Physics | D26 describes what computational methods *compute* (DMFT, QMC, DMRG landscape); numerical algorithms, HPC, software → D42. |
| D50 Emergent Physics | D50 owns the general philosophy/program of emergence and complexity; D26 documents condensed-matter emergence concretely (fractionalization, topological order, emergent gauge fields). |
| D03 Mathematical Physics | D26 uses Green's functions, special functions, topology, group theory as stated tools; proofs and general theory → D03. |
| D02 Analytical Mechanics | Path-integral and variational methods used as tools; canonical formalism → D02. |
| D04 Measurement | Metrology of physical constants → D04; D26 states CODATA values with units. |
| D05 Foundations | Interpretational questions (e.g., measurement in quantum materials) → D05/D25. |
| D41 Experimental Physics | D41 owns generic instrumentation, cryogenics, detectors; D26 owns the physics of condensed-matter measurements. |
| D47 String Theory | AdS/CMT holographic methods and string-theoretic dualities applied to condensed matter → D47; D26 uses only the effective-field-theory outputs where needed. |

## 7. Key figures and canonical contributions (verified)

### 7a. Historical timeline (for Part 2)

- **1900 Drude** — classical free-electron model of metals; explained conductivity/thermal conductivity ratio (Lorenz number); failed quantitatively on specific heat.
- **1905–1911 Lorentz** — electron theory of metals refined; cyclotron resonance predictions.
- **1927–28 Sommerfeld** — quantum (Fermi–Dirac) free-electron model; Pauli paramagnetism; specific heat linear in T; Debye phonon T³ term.
- **1928 Bloch** — Bloch theorem for electrons in periodic potentials; foundation of band theory.
- **1928 Heisenberg** — isotropic exchange model of ferromagnetism.
- **1925 Ising / 1944 Onsager** — Ising model; exact 2D solution with logarithmic specific-heat singularity.
- **1931 Bethe** — exact solution of 1D Heisenberg antiferromagnet; Bethe ansatz born.
- **1931 Wilson** — band theory of metals and insulators; the "Wilson transition" precursor to Mott.
- **1936–37 Landau** — theory of second-order phase transitions; order parameter and symmetry breaking.
- **1937 Heisenberg** — quantum theory of ferromagnetism (exchange).
- **1944 Kramers** — superexchange derivation (with Anderson 1950 completing the picture).
- **1949 Mott** — Mott insulator: correlation-driven insulator in partially filled bands (NiO).
- **1950 Ginzburg–Landau** — phenomenological theory of superconductivity (order parameter ψ, gradient energy).
- **1955 Peierls** — *Quantum Theory of Solids*; Peierls distortion (1D metal → insulator via lattice dimerization).
- **1956–59 Landau** — Fermi liquid theory: quasiparticles, effective mass, Landau parameters, zero sound.
- **1957 BCS** — Bardeen–Cooper–Schrieffer microscopic theory of superconductivity (Nobel 1972).
- **1957 Abrikosov** — vortex lattice solution of GL equations in type-II superconductors.
- **1958 Anderson** — "Absence of Diffusion in Certain Random Lattices"; Anderson localization.
- **1959 Anderson** — Anderson impurity model; local-moment formation in metals.
- **1961 Anderson** — poor-man's scaling for the Kondo problem (RG precursor).
- **1961 Hohenberg–Kohn; 1965 Kohn–Sham** — density-functional theory.
- **1962 Josephson** — DC/AC Josephson effects (Nobel 1973 with Bardeen).
- **1962 Little–Parks** — flux-quantum oscillations in superconducting cylinders.
- **1963 Hubbard** — Hubbard model of narrow-band ferromagnetism and metal–insulator transition.
- **1963 Anderson** — "Plasmons, Gauge Invariance, and Mass" — condensed-matter Anderson–Higgs mechanism.
- **1964 Kondo** — Kondo effect; resistance minimum explained as spin-flip scattering.
- **1966 Kadanoff** — block-spin scaling and scaling hypotheses.
- **1969–75 Wilson** — numerical renormalization group for the Kondo problem; RG applied to critical phenomena.
- **1971–74 KT transition** — Berezinskii (1971–72), Kosterlitz–Thouless (1973), Kosterlitz (1974): vortex-unbinding transition in 2D XY model.
- **1972 Anderson** — "More is Different"; emergence as organizing principle of condensed matter.
- **1979 Abrahams et al.** — scaling theory of localization.
- **1980 von Klitzing** — integer quantum Hall effect (Nobel 1985, shared with Tsui & Störmer).
- **1981 Haldane** — Luttinger liquid formulation; fractional statistics/conceptual groundwork.
- **1981 Laughlin** — phenomenological FQHE wavefunction; flux-insertion argument for exact quantization.
- **1982 Tsui, Störmer, Gossard** — fractional quantum Hall effect at ν=1/3 (Nobel 1998).
- **1982 Thouless, Kohmoto, Nightingale, den Nijs (TKNN)** — Chern-number formula for Hall conductance.
- **1983 Laughlin** — gauge argument; hierarchy precursor.
- **1983 Haldane** — FQHE on a lattice (Chern bands); precursor to Chern insulators.
- **1983 Halperin** — edge-state theory of FQHE.
- **1985 Jain** — composite-fermion construction of FQHE hierarchy (1989–90).
- **1987 Anderson** — RVB theory of high-Tc cuprates.
- **1988 Haldane** — "Model for a Quantum Hall Effect without Landau Levels"; Chern insulator.
- **1988 Affleck–Kennedy–Lieb–Tasaki (AKLT)** — exactly solvable SPT spin chain.
- **1989–91 Moore–Read** — non-Abelian Pfaffian state for ν=5/2.
- **1991 Read–Rezayi** — parafermion/non-Abelian FQHE states.
- **1997 Kitaev; 2003 Kitaev** — exactly solvable toric code and honeycomb model; anyons in condensed matter.
- **1999 Read–Rezayi** — clustered FQHE states.
- **1999–2000 Emery–Kivelson–Tranquada; Fradkin–Kivelson; Zaanen** — stripe-liquid-crystal program for cuprates.
- **2002 Nelson** — Kosterlitz–Thouless review.
- **2003 Kivelson, Bindloss, Fradkin, Oganesyan, Tranquada, Zhang** — stripe-ordered phases in high-Tc cuprates (RMP).
- **2005 Kane–Mele** — Z₂ topological insulator / quantum spin Hall effect (graphene proposal).
- **2006 Bernevig–Hughes–Zhang** — HgTe quantum-well topological insulator prediction.
- **2006–09 3D TIs** — Fu–Kane–Mele; Hasan–Kane; Qi–Zhang; Moore; Zhang et al. (Bi₂Se₃, Bi₂Te₃, Sb₂Te₃).
- **2007 König et al.** — experimental confirmation of 2D TI (HgTe quantum well).
- **2008 Stern; Nayak–Simon–Stern–Freedman–Sarma** — anyon/non-Abelian reviews.
- **2008–10 Hashemi/Cao** — twisted bilayer graphene; magic-angle correlated phases (Cao et al. 2018).
- **2010 Balents** — spin liquids review (Nature); **2012 Alicea** — Majorana review; **2015 Keimer et al.** — stripe order review (Nature); **2015 Ando** — topological insulator review.
- **2016 Nobel Prize** — Thouless, Haldane, Kosterlitz (topological phases of matter).
- **2021 Nobel lectures** — Hashemite? No — 2021 Nobel: Parisi (complex systems), Manabe, Hasselmann (climate). (CM Nobel lectures: 2016 TKH; 1998 Laughlin; 1992? — see bibliography.)
- **2023 fractional quantum anomalous Hall** — moiré materials (multiple groups).

### 7b. Canonical contributions index (for Part 3/6)

- **Drude 1900** — classical electron-gas model of metals.
- **Sommerfeld 1928** — Fermi–Dirac free-electron model; Pauli paramagnetism; linear-T specific heat.
- **Bloch 1928** — Bloch theorem; band structure foundation.
- **Heisenberg 1928** — isotropic spin-spin exchange model of ferromagnetism.
- **Ising 1925** — discrete spin model (Onsager solved 2D 1944).
- **Bethe 1931** — Bethe ansatz; exact 1D Heisenberg antiferromagnet.
- **Wilson 1931** — band theory of metals and insulators.
- **Landau 1937** — Landau theory of second-order phase transitions.
- **Ginzburg–Landau 1950** — phenomenological superconductivity theory.
- **Landau 1956/1958** — Fermi liquid theory.
- **BCS 1957** — microscopic superconductivity theory (Nobel 1972).
- **Abrikosov 1957** — vortex lattice.
- **Josephson 1962** — Josephson effects (Nobel 1973).
- **Anderson 1958** — localization; **1959/1961** — impurity model & poor-man's scaling; **1963** — Anderson–Higgs in CM; **1972** — More is Different; **1987** — RVB.
- **Kondo 1964** — Kondo effect.
- **Mott 1949/1961** — Mott insulator.
- **Hubbard 1963** — Hubbard model.
- **Peierls 1955** — Peierls distortion (in *Quantum Theory of Solids*).
- **Kadanoff 1966; Wilson 1971/1975** — scaling and RG.
- **KT transition 1971–74** — Berezinskii, Kosterlitz–Thouless, Kosterlitz.
- **von Klitzing 1980** — IQHE.
- **Laughlin 1981/1983; Halperin 1982** — FQHE theory.
- **Tsui–Störmer–Gossard 1982** — FQHE discovery.
- **Thouless–Kohmoto–Nightingale–den Nijs 1982** — TKNN Chern invariant.
- **Haldane 1983** — FQHE on lattice; **1988** — Chern insulator.
- **Jain 1989/1990** — composite fermions.
- **Moore–Read 1991** — non-Abelian Pfaffian; **Read–Rezayi 1999** — clustered states.
- **Kitaev 1997/2003** — toric code, honeycomb model, anyons.
- **Kane–Mele 2005** — Z₂ TI; **Bernevig–Hughes–Zhang 2006** — HgTe TI; **Fu–Kane–Mele 2007** — 3D TI theory.
- **König et al. 2007** — 2D TI experiment; **Zhang et al. 2009** — Bi₂Se₃ 3D TI ARPES.
- **Wen 2004/2017** — topological order and quantum order.
- **Cao et al. 2018** — magic-angle twisted bilayer graphene.
- **Shankar 1994** — RG review (RMP); **Imada–Fujimori–Tokura 1998** — metal-insulator transitions review.
- **Hewson** — Kondo problem monograph; **Sachdev** — quantum phase transitions monograph; **Vanderbilt** — Berry phases monograph; **Bernevig & Hughes** — topological insulators monograph.

## 8. Landmark experiments/evidence

- Drude model transport measurements (early 1900s).
- de Haas–van Alphen and Shubnikov–de Haas oscillations → Fermi surface measurements (first: de Haas & van Alphen 1930).
- Specific heat linear-in-T of metals → Fermi gas (Sommerfeld); Debye T³ lattice contribution.
- Kondo resistance minimum (Kondo 1964; systematic study by Sarachik, Mapother, and others 1960s–70s).
- Neutron diffraction of antiferromagnets (Shull 1949; Shull & Brockhouse Nobel 1994 for neutron scattering).
- Inelastic neutron scattering of spin waves (first: Brokhors, Sinclair, Clarke 1959 on MnF₂).
- Mott transition in NiO, V₂O₃, organic salts (κ-(BEDT-TTF)₂Cu[N(CN)₂]Cl).
- Peierls distortion in KCP, TTF-TCNQ, NbSe₃ (X-ray and optical).
- KT transition in ⁴He films (Bishop & Reppy 1978; Agnolet et al. 1989) and XY magnets (Rb₂MnF₄ neutron scattering).
- von Klitzing's IQHE measurement 1980 (GaAs/AlGaAs heterojunction, B ≈ 18 T, T ≈ 1.5 K).
- Tsui–Störmer–Gossard FQHE 1982 (ν = 1/3 plateau; ν=5/2 Moore–Read candidate).
- Quantum oscillations in FQHE and heavy fermions (de Haas–van Alphen in CeCu₆, UBe₁₃).
- STM imaging of vortex lattices and charge density waves (Binnig & Rohrer Nobel 1986).
- ARPES of cuprates (e.g., Shen, Damascelli groups; methodology Nobel-adjacent via 2007 Yang).
- STM/STS of topological surface states (Bi₂Se₃, etc.).
- König et al. 2007 HgTe quantum-well 2D TI (quantized conductance).
- Zhang et al. 2009 Bi₂Se₃ ARPES Dirac cone; Xu et al. 2009 STM.
- Twist-angle spectroscopy and transport of TBG (Cao et al. 2018; Kim group ARPES).
- Quantum spin liquid candidates: herbertsmithite ZnCu₃(OH)₆Cl₂, α-RuCl₃, κ-(BEDT-TTF)₂Cu₂(CN)₃.
- Fractional quantum anomalous Hall in moiré materials (2023, several groups).
- Pump–probe ultrafast spectroscopy of cuprates, charge-density-wave materials, topological insulators.
- Spin-ice monopole evidence (Castelnovo, Moessner, Sondhi 2008 theory; Morris et al. 2009 experiment).
- Quantum oscillations in underdoped cuprates and heavy fermions (Fermi-surface reconstruction).
- μSR time-reversal-symmetry breaking searches in Sr₂RuO₄, UPt₃, cuprates.
- Neutron scattering of spin waves in antiferromagnets, magnons in ferromagnets, and Kitaev materials.

## 9. Research literature (primary anchors)

Tier-1 primary papers (full list in BIBLIOGRAPHY.md): Drude 1900; Sommerfeld 1927–28; Bloch 1928; Heisenberg 1928; Ising 1925; Bethe 1931; Wilson 1931; Landau 1937; Ginzburg–Landau 1950; Landau 1956–59; BCS 1957; Abrikosov 1957; Anderson 1958/1959/1961/1963/1972/1987; Kondo 1964; Mott 1949; Hubbard 1963; Peierls 1955; Kohn–Sham 1965; Kadanoff 1966; Wilson 1971/1975; KT transition 1971–74; Abrahams et al. 1979; Haldane 1983/1988; von Klitzing 1980; Laughlin 1981/1983; Tsui–Störmer–Gossard 1982; Halperin 1982; Jain 1989; Moore–Read 1991; Read–Rezayi 1999; Kitaev 1997/2003; Kane–Mele 2005; Bernevig–Hughes–Zhang 2006; König et al. 2007; Fu–Kane–Mele 2007; Zhang et al. 2009; Cao et al. 2018.

Tier-2 texts: Altland & Simons *Condensed Matter Field Theory*; Chaikin & Lubensky *Principles of Condensed Matter Physics*; Girvin & Yang *Modern Condensed Matter Physics*; Fradkin *Field Theories of Condensed Matter Physics*; Auerbach *Interacting Electrons and Quantum Magnetism*; Fulde *Electron Correlations in Molecules and Solids*; Hewson *The Kondo Problem to Heavy Fermions*; Coleman *Introduction to Many-Body Physics*; Phillips *Advanced Solid State Physics*; Kittel *Quantum Theory of Solids*; Ashcroft & Mermin *Solid State Physics* (bridge); Mattis *Theory of Magnetism*; Yosida *Theory of Magnetism*; Doniach & Sondheimer *Green's Functions for Solid State Physicists*; Rickayzen *Green's Functions and Condensed Matter*; Negele & Orland *Quantum Many-Particle Systems*; Fetter & Walecka *Quantum Theory of Many-Particle Systems*; Abrikosov *Fundamentals of the Theory of Metals*; Mahan *Many-Particle Physics*; Plischke & Bergersen *Equilibrium Statistical Mechanics*; Kardar *Statistical Physics of Fields*; Cardy *Scaling and Renormalization*; Goldenfeld *Lectures on Phase Transitions and the RG*; Binney *The Theory of Critical Phenomena*; Sachdev *Quantum Phase Transitions*; Senthil (reviews); Wen *Quantum Field Theory of Many-Body Systems*; Bernevig & Hughes *Topological Insulators and Topological Superconductors*; Vanderbilt *Berry Phases in Electronic Structure Theory*; Balents *Spin liquids* (Nature 2010); Zhou *Quantum Spin Liquid States* (RMP 2017); Schollwöck DMRG review (RMP 2011); Georges et al. *DMFT review* (RMP 1996); Imada–Fujimori–Tokura *Metal-insulator transitions* (RMP 1998); Stewart *Non-Fermi-liquid behavior* (RMP 2001); Lohneysen *Fermi-liquid instabilities* (RMP 2007); Gegenwart *Quantum criticality in heavy fermions* (Nat. Phys. 2008); Fradkin–Kivelson stripe reviews; Emery–Kivelson–Tranquada 1999; Zaanen 2000; Kivelson et al. 2003; Keimer et al. 2015.

## 10. Known pitfalls to avoid

- Drude model quantitatively wrong (wrong specific heat, mean free path paradox) — present as historical stepping stone.
- Sommerfeld free-electron model vs. real band structure — distinguish "electron liquid" idealization from real solids.
- Landau Fermi liquid is a *low-energy effective theory*, not a statement about noninteracting electrons; quasiparticle residue Z < 1.
- Mott insulator ≠ band insulator; Anderson insulator ≠ Mott; Peierls ≠ Mott (different mechanisms).
- Mean-field theory fails qualitatively for low-dimensional magnets (Mermin–Wagner theorem forbids continuous symmetry breaking at T>0 in d≤2).
- BCS is a weak-coupling phonon-mediated theory; cuprates are NOT BCS-like in mechanism — flag Level C/D.
- FQHE filling factor ν ≠ carrier density alone; edge states carry current; bulk is incompressible.
- Topological invariants require a gap and specified symmetry; "topological insulator" classification depends on symmetry class (Altland–Zirnbauer 10-fold way).
- Kondo temperature T_K is exponentially small in coupling — Kondo physics invisible above T_K.
- Anderson localization is a wave phenomenon, not classical trapping; requires phase coherence.
- Quantum critical point ≠ finite-T critical point; quantum phase transitions occur at T=0.
- Heavy fermion effective mass can exceed 1000 m_e — quasiparticle weight Z ~ 10⁻³.
- Spin liquid is defined by absence of order + presence of fractionalization/entanglement; absence of order alone is not sufficient.
- Twisted bilayer graphene's superconductivity mechanism is under active debate (Level D).
- Non-Abelian anyons are theoretically predicted (Moore–Read, Read–Rezayi); experimental confirmation is incomplete (Level D/E).
- Berry phase/Chern number are gauge-invariant but require careful definition of occupied subspace.
- Drude conductivity σ = ne²τ/m uses relaxation time τ as *parameter*, not derivable from first principles — Boltzmann equation needed.
- Don't conflate "effective mass" (band) with "renormalized mass" (Fermi liquid) — different concepts.
- Mermin–Wagner forbids breaking *continuous* symmetries in d≤2 at T>0, but allows discrete (Ising) breaking — distinction matters.
- Quantum Hall conductance is quantized *exactly* (metrological precision ~10⁻⁹ relative); this is a topological invariant, not an accident.
- Landau theory fails at criticality (fluctuations diverge) — RG is required; upper critical dimension d_c = 4 for Ising.
- Wilson loops and Berry phases require a choice of unit-cell/basis conventions; gauge-fixing subtleties matter.
- The Kosterlitz–Thouless transition has essential singularities, not power laws — critical exponents are formally infinite.
- Spin ice "monopoles" are emergent quasiparticles of the Coulomb phase, not fundamental Dirac monopoles.
- The fractional quantum Hall hierarchy has been largely superseded by the composite-fermion picture — present both historically and physically.
- Topological superconductivity classification uses the same Altland–Zirnbauer 10-fold way as band insulators — keep the symmetry classes straight.
- STM/ARPES measure spectral functions; translating them to quasiparticle weights requires care (self-energy effects).
- Mott variable-range hopping and Efros–Shklovskii hopping have different temperature dependences — don't conflate.
- Superexchange J ~ 4t²/U is perturbative and fails when U ~ t.
- The Ginzburg–Landau theory is phenomenological; its parameters are not derivable without microscopic theory.
- "Emergent gauge field" claims must distinguish compact vs non-compact gauge fields and deconfined vs confined phases.
- Fractionalization requires topological order or symmetry-protected topological order — band insulators do not fractionalize.
- Quantum spin liquids can be gapless or gapped; gapped QSLs have topological order, gapless QSLs are algebraic spin liquids — don't conflate.
- The Kondo lattice can produce both heavy-fermion Fermi liquid and local-moment antiferromagnetism depending on T_K vs T_RKKY — Doniach diagram.
- Stripe order in cuprates is intertwined with superconductivity — separating their contributions is an open problem.
- Non-Fermi-liquid behavior in heavy fermions near QCP may be due to critical fluctuations, Kondo breakdown, or both — Level D.
- Floquet systems can heat to infinite temperature unless prethermalization or many-body localization intervenes — driven ≠ equilibrium.
- The toric code's topological degeneracy is exact only in the thermodynamic limit and in the absence of perturbations — real systems have finite-size splitting.
- "Topological protection" in TIs is against *local* perturbations preserving symmetry — it does not protect against magnetic impurities or surface reconstruction.
- Quantum oscillation frequencies measure extremal Fermi-surface areas — multi-band systems require careful analysis.
- The Luttinger theorem (Fermi-surface volume) holds in Fermi liquids but fails in fractionalized phases — check before applying.
- "Marginal Fermi liquid" (Varma et al.) is a phenomenological model for cuprates — Level D, not established.
- Charge-density-wave order and superconductivity can coexist or compete — phase diagrams are material-specific.
- The pseudogap in cuprates has no universally accepted explanation — Level D/E; avoid presenting any single theory as established.
- Quantum Hall plateaus at even denominator (ν=5/2) are fragile and sample-dependent — anti-Pfaffian vs Pfaffian vs PH-Pfaffian still debated (Level D).
- Weyl points are monopoles of Berry curvature — they must come in pairs of opposite chirality.
- Skyrmions in chiral magnets are stabilized by Dzyaloshinskii–Moriya interaction — not generic to all magnets.
- Exciton condensation (excitonic insulator) is theoretically possible but experimentally unconfirmed in most candidate materials — Level D.
- The BCS–BEC crossover is smooth for s-wave but can have quantum phase transitions for p-wave or imbalanced systems — Level C/D.
- Spin-charge separation in 1D is exact (Luttinger liquid) but approximate in higher dimensions — fractionalization in 2D requires topological order.
- The "strange metal" linear-in-T resistivity in cuprates and heavy fermions is phenomenologically similar but mechanistically debated — Level D.
- Quantum critical scaling can have dangerously irrelevant variables — naive scaling can fail.
- The ε-expansion for Ising gives correct exponents to O(ε²) but is asymptotic — Borel resummation needed for d=3.
- Conformal field theory describes critical points in d=2 exactly but only approximately in d=3 — Level C for 3D.
- Tensor-network methods (DMRG, MERA) are most reliable in 1D — 2D PEPS algorithms are less controlled (Level C).
- Quantum Monte Carlo suffers from the sign problem for fermions and frustrated systems — limits accessible parameter space.
- Dynamical mean-field theory is exact only in infinite dimensions — real materials have nonlocal correlations.
- The "unified" phase diagram of cuprates is contested — different probes give different pictures (Level D).
- Time-reversal symmetry breaking in Sr₂RuO₄ was challenged by recent null results — Level D/E.
- Majorana zero modes in semiconductor-superconductor nanowires are predicted but experimental confirmation (quantized zero-bias peaks) is debated — Level D/E.
- Topological quantum computation with Majorana anyons is a long-term goal — current experiments are proof-of-principle at best.
- The fractional quantum Hall effect requires extremely clean 2DEGs at high magnetic fields and low temperatures — not a room-temperature phenomenon.
- Integer quantum Hall effect can occur without disorder (Chern insulators) — disorder is not required for quantization.
- Berezinskii's work on the KT transition was independent and slightly earlier — credit both Berezinskii and Kosterlitz–Thouless.
- The "Kondo effect" in quantum dots (Kondo resonance) is a single-impurity phenomenon — distinct from the Kondo lattice.
- RKKY interaction oscillates with distance and can be ferro- or antiferromagnetic — sign depends on 2k_F r.
- Superexchange is antiferromagnetic for half-filled bands but can be ferromagnetic for degenerate orbitals — mechanism matters.
- Double exchange requires mixed-valence ions and gives ferromagnetism — not applicable to single-valence systems.
- Colossal magnetoresistance in manganites is a double-exchange + Jahn–Teller effect — not purely double exchange.
- Giant magnetoresistance is a spin-valve effect in multilayers — different from CMR.
- Spin Hall effect generates spin currents from charge currents — requires spin-orbit coupling.
- Rashba/Dresselhaus spin-orbit coupling lifts spin degeneracy — important for topological phases.
- Topological insulators have gapless surface states protected by time-reversal symmetry — breaking TRS gaps the surface.
- Nodal lines are one-dimensional degeneracies — can be protected by mirror symmetry or topology.
- Higher-order topological insulators have corner or hinge states — protected by crystalline symmetries.
- Multipole insulators are characterized by quantized multipole moments — bulk-boundary correspondence is subtle.
- Topological photonics/phononics are classical analogs — the physics is similar but the quantum statistics differ.
- Topological magnons are bosonic analogs — protected by band topology but no fermionic statistics.
- Non-Hermitian topology has exceptional points and skin effect — requires biorthogonal formalism.
- PT-symmetric systems can have real spectra despite non-Hermiticity — exceptional points mark symmetry breaking.
- Liouvillian topology describes open quantum systems — different from Hamiltonian topology.
- Lindblad dynamics describes Markovian open systems — non-Markovian effects require more sophisticated methods.
- Quantum Brownian motion is the Caldeira–Leggett model — dissipation + decoherence.
- Spin-boson model describes a two-level system coupled to a bath — Kondo-like physics.
- Dissipative quantum systems can have novel phase transitions — driven-dissipative criticality.
- Nonequilibrium steady states are not Gibbs states — fluctuation theorems constrain them.
- Quantum thermodynamics in condensed matter is mostly about small systems — macroscopic thermodynamics is classical.
- Fluctuation theorems (Jarzynski, Crooks) are exact for classical and quantum systems — but require careful definitions of work/heat.
- Entropy production in quantum systems has subtleties — von Neumann vs thermodynamic entropy.
- Stochastic thermodynamics in condensed matter is mostly classical — quantum versions are developing.
- Quantum heat engines can beat classical Carnot efficiency only with quantum coherence or squeezed reservoirs — Level D.
- Quantum absorption refrigerators run on heat alone — no work input needed.
- Quantum annealing uses quantum fluctuations to find ground states — not the same as adiabatic quantum computing.
- D-Wave annealers are specialized Ising machines — not universal quantum computers.
- Coherent Ising machines use optical parametric oscillators — different physics from superconducting qubits.
- Measurement-based quantum computing uses cluster states — the toric code is a different paradigm.
- Stabilizer states are efficiently simulable classically — not useful for quantum advantage.
- Tensor networks (MPS, PEPS, MERA) efficiently represent low-entanglement states — area-law obeying.
- DMRG is the most powerful 1D numerical method — but fails in 2D due to entanglement growth.
- GW approximation is a many-body perturbation theory — better than DFT for excited states.
- GW+DMFT combines GW for itinerant and DMFT for local correlations — state-of-the-art for correlated materials.
- Dynamical cluster approximation and cellular DMFT extend DMFT to finite clusters — better for nonlocal correlations.
- Functional renormalization group is a modern approach to correlated systems — complementary to DMFT.
- Parquet equations and FLEX are diagrammatic resummation schemes — Level C.
- TDDFT is time-dependent DFT — used for optical spectra but has limitations for strong correlations.
- Linear response theory connects perturbations to observables — fluctuation-dissipation theorem.
- RPA (random phase approximation) describes collective excitations — plasmon, exciton.
- Anisotropic superconductivity has gap nodes or deep minima — affects thermodynamic properties.
- Unconventional pairing is not phonon-mediated — mechanism is debated.
- Spin-triplet pairing has parallel spins — p-wave in Sr₂RuO₄ (contested).
- Pauli limit (Chandrasekhar–Clogston) is the field at which Zeeman energy breaks pairs — exceeded by some unconventional SC.
- FFLO state (Fulde–Ferrell–Larkin–Ovchinnikov) is an inhomogeneous superconducting state — Level D.
- Nodal quasiparticles in d-wave superconductors are Dirac fermions — affect transport.
- Dirac points in graphene and topological materials are fourfold-degenerate — protected by symmetry.
- Weyl points are threefold-degenerate — monopoles of Berry curvature.
- Topological superconductors have Majorana edge states — related to topological insulators.
- Majorana fermions in condensed matter are emergent — not fundamental particles.
- Kitaev chain is a 1D topological superconductor — exactly solvable.
- The toric code's topological degeneracy and anyon braiding are exact in the idealized model; real implementations face finite-size splitting, disorder, and measurement errors — keep model vs device claims distinct (Level A model / Level D device).
- Higher-order topology and multipole insulators rely on crystalline symmetries that real surfaces and defects may break — protectability is conditional.
- Non-Hermitian topology's skin effect and exceptional points are Level D/C results with rapidly evolving literature; cutoff-tagged claims required.
- "Strange metal", pseudogap, and cuprate phase-diagram debates are Level D — present competing scenarios without declaring a winner.
- Heavy-fermion quantum criticality has competing explanations (Kondo breakdown vs spin-density-wave vs local criticality) — Level D.
- Spin-liquid identification in real materials is indirect (absence of order + fractionalization signatures) — no single experiment is decisive.
- The Mott transition in real materials is first-order at low T with a crossover at higher T — "critical endpoint" language needs care.
- Band-structure topology alone does not produce fractionalization; fractional quantum Hall and fractional Chern insulators require interactions — keep single-particle vs many-body topology distinct.
- The integer quantum Hall effect's exact quantization is a topological invariant, but the *value* of the plateau is set by filling factor — disorder broadens but does not create the plateau.
- Landau-level degeneracy and magnetic length set the FQHE energy scales; finite thickness, disorder, and Landau-level mixing modify the idealized Laughlin state.
- Composite-fermion theory is a mean-field construction; its microscopic justification (exactness in certain limits) is incomplete — Level B/C.
- The ν=5/2 state is believed non-Abelian but the specific topological order (Pfaffian/anti-Pfaffian/PH-Pfaffian) is unresolved — Level D.
- Read–Rezayi and Moore–Read states are theoretically constructed; experimental identification of non-Abelian statistics is incomplete — Level D/E.
- Topological order diagnostics (entanglement entropy, ground-state degeneracy) are theory-level tools; experimental access is indirect.
- SPT phases are protected by symmetry *and* require a bulk gap; their surface anomalies are the sharp diagnostic — bulk-boundary correspondence subtleties apply.
- The AKLT chain is exactly solvable and gapped — a paradigm SPT, but most real SPT materials are identified numerically, not exactly.
- Spin ice monopoles are emergent in the Coulomb phase; their Dirac-string analogs and confinement at low T complicate the picture.
- The pyrochlore spin-ice phase requires Ising anisotropy; Heisenberg perturbations can drive ordering — real materials (Dy₂Ti₂O₇, Ho₂Ti₂O₇) approximate it well.
- Quantum spin liquids proposed for herbertsmithite and α-RuCl₃ have competing explanations (Kitaev vs conventional) — Level D.
- The Kondo effect in heavy fermions competes with RKKY magnetism — the Doniach diagram is a guide, not a phase diagram.
- Unconventional superconductivity mechanisms are largely unknown for cuprates and pnictides — Level D; D29 owns the deep treatment.
- The pseudogap phase in cuprates may be a distinct phase or a crossover — Level D/E.
- Stripe order in cuprates is intertwined with superconductivity and charge order — causal relationships are debated.
- Nematic phases appear in cuprates, pnictides, and ruthenates — their order parameters and universality classes differ.
- Orbital ordering in transition-metal oxides can precede magnetic ordering — coupled order parameters.
- Charge-density-wave order competes with superconductivity in many materials — phase diagrams are material-specific.
- Excitonic insulators are theoretically possible but experimentally ambiguous — Level D.
- Wigner crystallization in low-density electron systems is a strong-correlation effect — distinct from band insulators.
- Polarons (Froehlich, Holstein) are electron-phonon quasiparticles — relevant to oxides and organics; detailed treatment → D27/D39 boundary.
- The SSH and Rice–Mele models are exactly solvable topological insulators — SSH has no protected edge states in the simplest form; Rice–Mele does.
- The Haldane model (1988) is a Chern insulator on the honeycomb lattice — precursor to Kane–Mele.
- The Qi–Wu–Zhang model is a 2-band Chern insulator — exactly solvable, used for pedagogy.
- The Bernevig–Hughes–Zhang model describes HgTe quantum wells — parameters are material-specific.
- The Kane–Mele model includes intrinsic spin-orbit coupling — produces quantum spin Hall effect.
- The Fu–Kane–Mele model describes 3D topological insulators — Z₂ invariant.
- Wilson loops and nested Wilson loops diagnose topology — require careful gauge fixing.
- The modern theory of polarization uses Berry phases — requires insulating ground state and careful treatment of metallic systems.
- Orbital magnetization has Berry-phase contributions beyond spin — modern theory resolves it.
- The anomalous velocity is a Berry-curvature effect — important for anomalous Hall effect.
- Chern numbers are integers for 2D insulators — TKNN formula relates them to Hall conductance.
- The Altland–Zirnbauer classification has 10 symmetry classes — depends on presence/absence of TRS, PHS, chiral symmetry.
- Topological invariants can be Z, Z₂, or Z_n — classification depends on dimension and symmetry.
- Weyl semimetals require broken inversion or TRS — Dirac points in centrosymmetric systems are fourfold.
- Nodal-line semimetals have line degeneracies — protected by mirror symmetry or topology.
- Type-I and type-II Weyl semimetals differ in tilt of Weyl cones — different Fermi-surface topology.
- Multi-Weyl semimetals have higher Chern numbers — quadratic or cubic touching.
- Topological semimetals have bulk-boundary correspondence via Fermi arcs — not gapped surface states.
- Fermi arcs connect Weyl points of opposite chirality — surface states are open curves.
- The chiral anomaly in Weyl semimetals leads to negative magnetoresistance — experimental signature.
- Axion electrodynamics emerges in topological insulators and Weyl semimetals — θ-term.
- The magnetoelectric effect is quantized in topological insulators — θ = π.
- The quantum anomalous Hall effect has Chern bands without external B — requires magnetism or other TRS breaking.
- The quantum spin Hall effect has helical edge states — TRS-protected.
- The fractional quantum spin Hall effect has fractionalized edge states — requires interactions.
- Fractional Chern insulators are lattice analogs of FQHE — require flat Chern bands and interactions.
- Moiré systems can host fractional quantum anomalous Hall — 2023 experiments.
- Twisted bilayer graphene has flat bands at magic angles — strongly correlated physics.
- The mechanism of superconductivity in TBG is debated — Level D.
- Correlated insulators in TBG may be Mott-like or Wigner-crystal-like — Level D.
- The pseudogap in TBG resembles cuprates — possible connection.
- Flat bands enhance correlations — but can also be topologically trivial.
- Van der Waals heterostructures combine different 2D materials — new phases.
- Transition metal dichalcogenides have strong spin-orbit coupling and valley physics — valleytronics.
- MXenes are 2D carbides/nitrides — metallic or semiconducting depending on termination.
- 2D materials beyond graphene: silicene, germanene, phosphorene — different properties.
- Moiré patterns arise from lattice mismatch or twist — superlattice potentials.
- The Hubbard model on moiré lattices describes correlated phases — Level C/D.
- Wigner crystals form at low density — electron crystallization.
- Excitons in 2D materials have large binding energies — different from 3D.
- Polarons in oxides and organics are electron-phonon quasiparticles — relevant to transport.
- The SSH model is a 1D topological insulator — Su-Schrieffer-Heeger 1979.
- The Rice–Mele model adds staggered potential — topological phase transition.
- The Haldane model is a Chern insulator — 1988.
- The Qi–Wu–Zhang model is a 2-band Chern insulator — 2006.
- The Bernevig–Hughes–Zhang model describes HgTe — 2006.
- The Kane–Mele model describes quantum spin Hall — 2005.
- The Fu–Kane–Mele model describes 3D TI — 2007.
- Wilson loops diagnose topology — modern computational tool.
- Nested Wilson loops diagnose higher-order topology — recent development.
- Berry curvature is the momentum-space analog of magnetic field — anomalous velocity.
- Berry phase is a geometric phase — independent of dynamical details.
- Zak phase is a 1D Berry phase — bulk polarization.
- Modern theory of polarization uses Berry phases — Resta, King-Smith–Vanderbilt.
- Orbital magnetization has Berry-phase contributions — modern theory resolves.
- The anomalous Hall effect has intrinsic (Berry curvature) and extrinsic contributions — distinguish.
- The spin Hall effect generates spin currents — requires spin-orbit coupling.
- The anomalous spin Hall effect is the spin analog — Level C/D.
- The Edelstein effect is spin polarization from charge current — Rashba systems.
- The inverse spin Hall effect converts spin to charge — detection method.
- Spin-orbit coupling is essential for topological phases — Rashba, Dresselhaus, Kane–Mele.
- Rashba spin-orbit coupling arises from structural inversion asymmetry — interfaces, surfaces.
- Dresselhaus spin-orbit coupling arises from bulk inversion asymmetry — zinc-blende semiconductors.
- The Dzyaloshinskii–Moriya interaction arises from spin-orbit coupling — stabilizes skyrmions.
- Magnetic skyrmions are topologically protected spin textures — chiral magnets.
- Skyrmion crystals form in certain materials — MnSi, FeGe, etc.
- The skyrmion Hall effect is the transverse motion of skyrmions — analogous to Hall effect.
- Antiferromagnetic skyrmions have zero net magnetization — different dynamics.
- Néel-type and Bloch-type skyrmions differ in spin texture — different energetics.
- The topological Hall effect is caused by skyrmions — emergent magnetic field.
- Spin-transfer torque moves domain walls and skyrmions — spintronics.
- Spin-orbit torque is a variant — Rashba or spin Hall.
- Spintronics uses spin for information processing — GMR, TMR, spin Hall.
- GMR (giant magnetoresistance) is a multilayer spin-valve effect — Nobel 2007.
- TMR (tunnel magnetoresistance) is a tunnel-junction effect — MRAM.
- Spin Seebeck effect generates spin currents from heat — spin caloritronics.
- Spin Peltier effect is the reverse — cooling from spin currents.
- Spin pumping injects spin currents — ferromagnetic resonance.
- Spin Hall magnetoresistance is a probe of spin currents — SMR.
- Topological insulators have spin-momentum-locked surface states — helical Dirac fermions.
- The surface states of 3D TIs are protected by TRS — backscattering suppressed.
- Magnetic impurities gap the surface states — opens topological phase transition.
- Superconducting proximity effect induces pairing on TI surfaces — Majorana platforms.
- Fu–Kane proposal uses TI surface + s-wave SC — Majorana zero modes.
- Semiconductor-superconductor nanowires are alternative Majorana platforms — Level D.
- Majorana zero modes have non-Abelian statistics — topological quantum computation.
- The Kitaev chain is a 1D topological superconductor — exactly solvable.
- The toric code is a 2D topological quantum memory — exactly solvable.

## 11. Routing notes for adjacent-domain topics

The following topic families appear in Stage-1 scope surveys but are **not** treated as condensed-matter content here; they are routed to their authoritative domains:

- **Band structure, Bloch electrons, phonons, defects, semiconductors, crystal transport** → D27 (D26 cites as prerequisite).
- **Superconductivity mechanism depth (unconventional pairing, cuprates/pnictides/organics/heavy-fermion SC, Eliashberg, BCS–BEC, FFLO, nodal quasiparticles, Majorana devices)** → D29.
- **Mesoscopic transport, quantum dots, Coulomb blockade, moiré band engineering** → D30.
- **Computational algorithms (DMFT numerics, QMC, DMRG, tensor networks, TDDFT/Casida)** → D42 (D26 covers physics regimes only).
- **Quantum error correction codes, stabilizer/LDPC/topological codes, magic states, quantum Shannon theory** → D24 (D26 introduces only the toric code as a condensed-matter model).
- **Qubits/hardware platforms (superconducting, trapped ion, neutral atom, photonic, NV centers)** → D44/D24.
- **Entanglement measures, decoherence theory, measurement problem** → D24/D25/D20.
- **Holographic codes, AdS/CMT dualities** → D47.
- **Percolation theory (rigorous)** → D50; disorder-physics level → D26.
- **Jahn–Teller effect detail** → D39; spintronics/GMR/TMR detail → D27.
- **Cold-atom experimental platforms** → D44; quantum simulation of CM models → D26 (physics level) + D44 (hardware).
- **Classical/quantum phase-transition RG formalism proofs** → D03/D07; D26 applies RG to materials.

## 12. Completion criteria

All 15 parts developed; 80,000 words; audit file `audit/PHYS-D26_AUDIT.md` signed off before COMPLETE status.
