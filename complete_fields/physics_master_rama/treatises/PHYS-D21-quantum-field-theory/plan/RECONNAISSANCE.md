---
title: "PHYS-D21 QUANTUM FIELD THEORY — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D21-quantum-field-theory/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D21-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "80,000 words (see `plan/TOC_AND_ALLOCATION.md` for allocation justification)"
department: "V — Quantum and Fundamental Physics (domain 21)"
status: planning
---
# PHYS-D21 QUANTUM FIELD THEORY — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D21-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 80,000 words (see `plan/TOC_AND_ALLOCATION.md` for allocation justification)
**Department:** V — Quantum and Fundamental Physics (domain 21)
**Status:** planning

## 1. Discipline identity

Quantum field theory (QFT) is the mathematical and physical framework that describes relativistic quantum systems in which the fundamental degrees of freedom are fields rather than fixed particles. It is the common language of particle physics, relativistic condensed matter, cosmology, and much of mathematical physics: it supplies the Standard Model of particle physics, the renormalization-group theory of critical phenomena, the effective-field-theory organization of low-energy physics, and the nonperturbative toolkit (lattice gauge theory, instantons, solitons, anomalies, and conformal bootstrap techniques) used across modern physics.

Etymology: “quantum field theory” combines *quantum mechanics* (state spaces, operators, probabilities) with *field theory* (space-time-dependent degrees of freedom and local interactions). The field-theoretic origin is older than the phrase: Planck’s 1900 radiation law and Einstein’s 1905/1917 photon picture introduced quantized radiation; Jordan’s 1925/1928 work quantized the electromagnetic field; Dirac’s 1927 quantized-electrodynamics paper, his 1930 electron–positron theory, and his 1933 Lagrangian/path-integral formulation established the modern framework; Heisenberg and Pauli (1929–30) gave the first generally covariant field equations; Yukawa (1935), Fermi (1933), and later Tomonaga–Schwinger–Feynman–Dyson (1946–49) turned it into a predictive theory.

The discipline is distinct from quantum mechanics (D20), which treats a fixed or few-body nonrelativistic system, and from particle physics phenomenology (D22), which organizes observed particles, flavor, CP violation, neutrinos, and beyond-Standard-Model searches. D21 owns the formalism and method: quantization, path integrals, gauge fixing and ghosts, regularization and renormalization, anomalies, effective field theory, operator product expansion, nonperturbative topology, and the general QFT structures later specialized in other domains.

## 2. Scope

**In scope:**
- Canonical quantization of free and interacting fields; equal-time and light-front quantization; spin-statistics; discrete symmetries; Haag–Kastler and axiomatic formulations at survey level.
- Path-integral quantization, generating functionals, Schwinger–Dyson equations, effective actions, background-field methods, gauge fixing, Faddeev–Popov ghosts, BRST cohomology, and Kugo–Ojima state-space interpretation.
- Free-field spectra and propagators: scalar, Dirac, vector, gauge, tensor, and constrained fields; discrete symmetries C/P/T and their spontaneous and anomalous violation.
- Interactions and perturbation theory: Feynman rules, tree and loop diagrams, Dyson resummation, optical theorem, Cutkosky rules, Ward/Takahashi and Slavnov–Taylor identities.
- Regularization and renormalization: cutoff, Pauli–Villars, proper-time, lattice (as a formal device; lattice gauge theory applications are shared with D26), dimensional regularization, minimal subtraction/MSbar, on-shell schemes, renormalization conditions, beta functions, anomalous dimensions, renormalization-group flow.
- QED as the canonical renormalized gauge theory: electron self-energy, vacuum polarization, vertex correction, Lamb shift, anomalous magnetic moment, running coupling, large logarithms and resummation.
- Electroweak theory as a gauge theory: SU(2)_L × U(1)_Y, spontaneous symmetry breaking, Higgs mechanism, Goldstone theorem, Anderson–Higgs mechanism, effective potential, oblique corrections, electroweak precision tests.
- Non-Abelian gauge theory: Yang–Mills action, covariant derivatives, field strength, gauge invariance, Faddeev–Popov quantization, asymptotic freedom, color factor structure, QCD fundamentals (detailed flavor/hadron phenomenology belongs to D22; lattice QCD methods are shared with D26).
- Anomalies and topology: axial anomaly, ABJ anomaly, Ward identity anomalies, index theorem, instantons, theta vacuum, topological charge, ’t Hooft determinant, strong-CP motivation (phenomenology → D22), instanton calculus, calorons/dyons, solitons, kinks, vortices, monopoles, Skyrmions (matter applications → D26/D39).
- Effective field theory and renormalization group: Wilsonian RG, Kadanoff scaling, Callan–Symanzik equation, Wilson–Fisher fixed point, Banks–Zaks fixed point, operator product expansion, light-cone expansion, factorization theorems, dispersion relations, sum rules, deep-inelastic structure functions (phenomenology → D22).
- Finite-temperature and nonzero-density QFT: imaginary-time formalism, Matsubara frequencies, thermal field theory, quark–gluon plasma foundations (plasma applications → D36).
- Two-dimensional and integrable field theories: sine-Gordon, Thirring, Gross–Neveu, Nambu–Jona-Lasinio, nonlinear sigma models, principal chiral models, Wess–Zumino–Witten models, current algebra, minimal models, conformal bootstrap foundations (advanced methods and CFT-specific formalism shared with D47).
- Nonperturbative methods at survey level: lattice gauge theory, strong/weak coupling expansions, semiclassical expansions, instanton calculus, resurgence/transseries (deep mathematical treatment → D47/D03).
- QFT in curved space and cosmological applications at survey level (cosmological applications → D33; gravity foundations → D17/D46).
- Connections to condensed-matter field theory: second quantization, BCS theory as field theory, Nambu–Goldstone modes, superconductivity/superfluidity interfaces (phenomenology and materials → D26–D30).

**Out of scope (deferred):**
- Elementary-particle phenomenology, flavor physics, CKM/PMNS, neutrino oscillations, hadron spectroscopy details, dark-matter candidate phenomenology, collider detector physics, accelerator design → **D22** (QCD interactions are treated as gauge theory here; hadron-level phenomenology there).
- Nuclear structure and reactions, chiral nuclear forces as nuclear inputs → **D23**.
- Lattice gauge-theory algorithms and large-scale computational implementation → **D42/D26**; QFT supplies the continuum theory and conceptual lattice formalism.
- Foundations/interpretation of quantum theory, measurement, Bell-type questions → **D25**.
- General relativity as a classical field theory, quantum gravity proper, string theory, AdS/CFT, amplitudes/s-matrix bootstrap, twistor methods, amplitude/loop-integral frontiers → **D17/D46/D47**. D21 treats amplitudes, dispersion relations, unitarity, and crossing as QFT principles; frontier amplitude methods are deferred.
- Statistical mechanics of critical phenomena as a discipline → **D07**; QFT treats the field-theoretic RG/OPE formalism and its use in critical phenomena.
- Condensed-matter phases and materials → **D26–D30**; D21 treats the field-theory methods (BCS, NLσM, WZW, topological defects) at the level needed by those domains.
- Cosmological applications and inflationary model building → **D33**; gravitational-wave observations → **D35**.

## 3. Branch/subdiscipline map

1. **Foundations and canonical formulation:** classical field theory → Hamiltonian field theory; canonical commutation/anticommutation relations; equal-time quantization; Fock space and second quantization; spin-statistics theorem; discrete symmetries; interaction picture and Dyson series.
2. **Path-integral and functional methods:** generating functionals; coherent states; Grassmann variables; Schwinger–Dyson equations; effective action; background field; gauge fixing; Faddeev–Popov and BRST quantization; instanton sectors.
3. **Free and interacting fields:** scalar, Dirac, vector, gauge, and constrained fields; propagators and spectral representation; LSZ reduction; optical theorem; unitarity, analyticity, crossing, dispersion relations.
4. **Perturbative renormalization:** regularization, counterterms, renormalization conditions, running couplings, anomalous dimensions, Callan–Symanzik/RG equations, resummation, effective potential.
5. **Gauge theories:** QED, electroweak SU(2)×U(1), non-Abelian Yang–Mills, asymptotic freedom, confinement concepts, lattice gauge theory interface.
6. **Anomalies and topology:** axial anomaly, index theorem, theta vacuum, instantons, monopoles, vortices, kinks, domain walls, Skyrmions, topological charges, BPS bounds.
7. **Effective field theory and OPE:** Wilsonian RG, matching, power counting, light-cone expansion, factorization, dispersion relations and sum rules, deep-inelastic scattering foundations.
8. **Two-dimensional and integrable QFT:** exactly solvable models, current algebra, minimal models, S-matrix bootstrap (survey), form factors, thermodynamic Bethe ansatz (survey), WZW and coset constructions.
9. **Finite temperature and nonperturbative QFT:** imaginary-time formalism, Matsubara sums, thermal field theory, lattice gauge theory foundations, semiclassical methods, resurgence (survey).
10. **QFT in curved space/time and cosmology:** field theory on curved backgrounds, particle production, Hawking/Unruh effects (survey; gravity/cosmology → D17/D33/D46).
11. **Historical development (1900–present).**
12. **Experimental foundations:** Lamb shift, hyperfine splitting, anomalous magnetic moments, e⁺e⁻ annihilation, deep-inelastic scattering, precision electroweak tests, jets/QCD evidence, lattice results, Higgs discovery (theory context; phenomenology → D22).
13. **Applications:** particle-physics theory tools, condensed-matter field theory, cosmology, statistical critical phenomena, computational QFT (methods → D42).

## 4. Mathematical prerequisites

The treatise may assume the corpus prerequisites **D20 (Quantum Mechanics)**, **D16 (Special Relativity)**, **D11 (Electromagnetism)**, **D02 (Analytical Mechanics)**, **D03 (Mathematical Physics)**, and **D07 (Statistical Mechanics)** at statement level. D21 itself requires and develops:

- Hilbert-space and operator formalism for fields; Fock space and occupation-number representation.
- Covariant notation, four-vectors, tensors, spinors (Dirac/Weyl/Majorana), gamma matrices, Lorentz group representations, little groups.
- Lagrangian and Hamiltonian field theory, Noether’s theorem for fields, constrained systems and Dirac brackets (survey).
- Green’s functions, propagators, spectral representation, distributions, contour integration, complex analysis.
- Path integrals over bosonic and Grassmann variables; measure theory at survey level.
- Perturbation theory, Dyson series, Feynman rules, renormalization, dimensional regularization, special functions (gamma, hypergeometric, polylogarithms at survey level).
- Group theory: U(1), SU(2), SU(3), Lie algebras, representations, Casimirs, spontaneous symmetry breaking, Goldstone theorem.
- Gauge theory mathematics: principal bundles at survey level, connections, curvature, holonomy, Chern–Simons terms, characteristic classes (survey).
- Topology: winding numbers, homotopy groups, instanton number, Pontryagin index, index theorem (survey).
- Renormalization group and OPE: Wilsonian RG, Callan–Symanzik equation, operator mixing, anomalous dimensions.
- Statistical-field-theory correspondence, imaginary-time formalism, conformal invariance in two dimensions.
- Numerical methods at concept level: lattice discretization, Monte Carlo, perturbative loop calculations (implementation → D42).

## 5. Notation conventions (fixed for this treatise)

- Metric signature: mostly-minus, η_μν = diag(+1,−1,−1,−1); natural units ℏ = c = 1 unless SI restoration is needed. Metric conventions are stated wherever a formula is introduced.
- Coordinates x^μ = (t, **x**); Fourier conventions specified per section; ∂_μ = ∂/∂x^μ; □ = η^μν ∂_μ∂_ν.
- Fields: φ scalar; ψ Dirac spinor; A_μ gauge potential; F_μν field strength; ghost c, \bar c; sources J, η, \bar η.
- Couplings: e electromagnetic; g_s strong; g weak; λ scalar self-coupling; dimensionless couplings α = g²/4π where conventional.
- Regularization/renormalization scales: μ (MSbar), Λ (cutoff/Λ_QCD), M_R (renormalization scale); ε = (4−d)/2 or d−4 consistently per section.
- Operators: O(x) local operator; [O] renormalized operator; γ_O anomalous dimension; β(g) renormalization-group beta function.
- Topology: ν or k instanton number; Q topological charge; θ theta angle; S¹, S³, S⁴ manifolds as needed.
- Statistical mechanics correspondence: β_stat = 1/(k_B T) distinguished from RG β(g).
- Discrete symmetries: C, P, T, CP, CPT; spontaneous breaking indicated by ⟨φ⟩ ≠ 0.
- Levels A–E and source-class tags follow STANDARDS_ADDENDUM S2.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| **D20 Quantum Mechanics** | Single-particle/nonrelativistic QM, Hilbert-space foundations, basic scattering → D20. D21 begins when fields, Fock space, relativistic covariance, and interactions require field-theoretic quantization. |
| **D16 Special Relativity** | Lorentz kinematics, transformations, relativistic dynamics → D16. D21 uses four-vector/tensor/spinor notation and relativistic field equations. |
| **D17 General Relativity** | Curved-spacetime geometry, Einstein equations, classical GR → D17. D21 treats QFT on fixed curved backgrounds and semiclassical gravity effects at survey level; quantum gravity → D46. |
| **D22 Particle Physics** | Standard-Model particle content, flavor, CKM/PMNS, neutrino phenomenology, hadrons, collider observables, beyond-SM searches → D22. D21 owns gauge theory, spontaneous symmetry breaking machinery, QCD formalism, and general QFT methods used there. |
| **D23 Nuclear Physics** | Nuclear structure/reactions, chiral nuclear forces as nuclear inputs → D23. QFT methods (path integrals, RG, effective theories) are cited, not re-derived. |
| **D24 Quantum Information Physics** | Qubits, entanglement as information resource, quantum algorithms/error correction → D24. D21 may use entanglement entropy concepts only as field-theory diagnostics; QI applications → D24. |
| **D25 Foundations of Quantum Theory** | Measurement problem, interpretations, Bell inequalities, decoherence interpretations → D25. D21 does not adjudicate interpretations. |
| **D26–D30 Condensed Matter / Solid State / Materials / Superconductivity / Nanophysics** | Many-body phases, band theory, materials, superconducting phenomenology, devices → D26–D30. D21 owns field-theoretic methods: second quantization, BCS as field theory, NLσM/WZW, topological defects; condensed-matter applications and phase diagrams are treated there. |
| **D33 Cosmology** | FLRW cosmology, CMB, inflation model building, structure formation → D33. D21 treats field-theoretic mechanisms (phase transitions, particle production, effective potentials) at method level. |
| **D42 Computational Physics** | Numerical algorithms, HPC, verification/validation → D42. D21 describes lattice gauge theory, perturbative automation, and conceptual computational strategy; implementation details deferred. |
| **D46 Quantum Gravity** | Canonical quantum gravity, LQG, asymptotic safety, quantum gravity phenomenology → D46. D21 treats QFT on curved spacetime and semiclassical gravity only as background-field examples. |
| **D47 String Theory & Higher-Dimensional Physics** | String theory, branes, dualities, AdS/CFT, amplitudes/s-matrix bootstrap, twistor methods, amplitude frontiers → D47. D21 treats the QFT principles (unitarity, analyticity, crossing, dispersion relations, OPE, conformal blocks at survey level) that those frontier methods extend. |
| **D49 Nonlinear Dynamics & Chaos** | Classical dynamical systems, bifurcations, chaos, solitons as nonlinear waves → D49. D21 treats field-theoretic solitons/instantons/topological defects as quantum field configurations; classical chaos foundations → D49. |
| **D50 Emergent Physics & Complex Systems** | Emergence, self-organization, complex systems, econophysics → D50. D21 treats renormalization-group emergence of field theories and effective descriptions at method level. |

## 7. Key figures and canonical contributions (verified at planning level)

- **Planck (1900):** blackbody radiation law; energy quanta in radiation modes.
- **Einstein (1905, 1917):** light quanta/photoelectric effect; stimulated emission and blackbody radiation via quantum radiation theory.
- **Jordan (1925, 1928):** early quantization of the electromagnetic field; Jordan–Wigner transformation precursor.
- **Dirac (1927, 1930, 1933):** quantum theory of emission/absorption of radiation; electron–positron theory; Lagrangian formulation and path-integral precursor.
- **Heisenberg & Pauli (1929–30):** generally covariant quantum field equations; radiation and matter field interactions.
- **Yukawa (1935):** meson theory of nuclear forces; predicted the pion.
- **Fermi (1933):** four-fermion theory of beta decay.
- **Pauli & Villars (1949):** regularization method preserving Lorentz invariance.
- **Tomonaga (1946/49), Schwinger (1948/49/51), Feynman (1948/49), Dyson (1949):** covariant QED, operator formalism, path integrals, and the Dyson series unification.
- **Ward (1950), Ward–Takahashi (1957), Slavnov (1955), Taylor (1971):** identities constraining renormalization and gauge theories.
- **Gell-Mann & Low (1951):** ground-state energy formula and adiabatic switching for interacting fields.
- **Bardeen–Cooper–Schrieffer (1957):** superconductivity as a field-theoretic many-body problem.
- **Nambu (1960/61), Goldstone (1961/62), Goldstone–Salam–Weinberg (1962):** spontaneous symmetry breaking and Nambu–Goldstone theorem.
- **Anderson (1963/64), Higgs (1964):** Anderson–Higgs mechanism; gauge boson mass generation.
- **Glashow (1961), Weinberg (1967), Salam (1968):** electroweak unification.
- **Yang & Mills (1954):** non-Abelian gauge theory.
- **Faddeev & Popov (1967):** ghost fields and gauge fixing.
- **Gross–Wilczek (1973), Politzer (1973/74):** asymptotic freedom in non-Abelian gauge theories.
- **Bjorken (1969/70), Callan & Gross (1969):** scaling and parton model foundations for deep-inelastic scattering.
- **Wilson (1971/75/82), Kadanoff (1966/67), Wilson & Kogut (1974):** renormalization group, scaling, and the modern understanding of critical phenomena.
- **Callan & Symanzik (1970), Coleman & Weinberg (1973):** RG equations and effective potential.
- **‘t Hooft & Veltman (1971/72):** renormalizability of spontaneously broken gauge theories; dimensional regularization.
- **Dirac (1949):** light-front quantization.
- **Gupta (1950), Fermi–Bose quantization, BRST (1974/76), Kugo–Ojima (1979):** covariant quantization and gauge-invariant state space.
- **Adler (1969), Bell & Jackiw (1969):** axial anomaly and its physical consequences.
- **‘t Hooft (1976), Callan–Dash–Harish-Chandra (1977):** instantons and the U(1) problem; theta vacuum.
- **BPST (1975), ‘t Hooft–Polyakov (1974), Julia–Zee (1975), Bogomolny (1976):** instantons, monopoles, dyons, and BPS bounds.
- **Weinberg (1979):** effective field theory as a systematic program.
- **Kadanoff scaling, Wilson RG, OPE (Wilson 1969), light-cone expansion, factorization, dispersion relations/sum rules (Adkins–Drell–Hong–Socolow–Stern / Gerasimov–Drell–Hearn / Baldin lineage; see bibliography):** foundations of QFT methods in strong interactions and critical phenomena.
- **Srednicki, Peskin & Schroeder, Weinberg, Zinn-Justin, Itzykson & Zuber, Ramond, Greiner & Reinhardt:** canonical modern textbooks used as structural references.

## 8. Landmark experiments/evidence

- Blackbody spectrum and photoelectric effect (Planck 1900; Einstein 1905) → field quantization motivation.
- Lamb shift and hydrogen hyperfine structure (Lamb & Retherford 1947/1950; Kusch & Foley 1948) → QED radiative corrections.
- Electron anomalous magnetic moment measurements (Kusch; modern g−2) → precision QED and muon g−2 tension as current-research topic.
- Positron discovery (Anderson 1932) and e⁺e⁻ annihilation → Dirac theory and QED processes.
- Deep-inelastic lepton–nucleon scattering (SLAC–MIT 1969 onward; HERA later) → partons, scaling, QCD evidence.
- Neutral-current and electroweak precision tests at CERN/SLAC/FNAL/LHC → SU(2)×U(1) gauge structure.
- Jet production and running-coupling evidence at e⁺e⁻, p\bar p, and pp colliders → asymptotic freedom and confinement signatures.
- Higgs boson discovery at ATLAS/CMS (2012) → electroweak symmetry-breaking sector.
- Lattice gauge theory results: hadron spectrum, deconfinement transition, equation-of-state at finite temperature → nonperturbative QCD validation.
- Condensed-matter analogues: superconductivity (BCS 1957), superfluid helium, quantum Hall systems, topological phases → field-theory methods validated in many-body systems (phenomenology → D26–D30).
- Precision tests of QED: fine-structure constant measurements, Lamb shift modern measurements, positronium, muonium.
- Neutrino scattering and weak-interaction universality → electroweak theory tests.

## 9. Research literature (primary anchors)

Tier-1 primary anchors are collected in `plan/BIBLIOGRAPHY.md` (~60 verified entries, cutoff 2026-11-24). Canonical anchors include: Planck 1900; Einstein 1905/1917; Jordan 1925/1928; Dirac 1927/1930/1933; Heisenberg–Pauli 1929–30; Yukawa 1935; Fermi 1933; Pauli–Villars 1949; Tomonaga 1946/49; Schwinger 1948/49/51; Feynman 1948/49; Dyson 1949; Ward 1950; Gell-Mann–Low 1951; BCS 1957; Anderson 1963/64; Nambu 1960/61; Goldstone 1961/62; Higgs 1964; Glashow 1961; Weinberg 1967; Salam 1968; Yang–Mills 1954; Faddeev–Popov 1967; Gross–Wilczek/Politzer 1973; Bjorken/Callan–Gross 1969; Wilson 1971/75; Kadanoff 1966/67; Callan–Symanzik 1970; Coleman–Weinberg 1973; ‘t Hooft–Veltman 1971/72; Becchi–Rouet–Stora 1974/76; Kugo–Ojima 1979; Adler/Bell–Jackiw 1969; ‘t Hooft 1976; Callan–Dash–Harish-Chandra 1977; BPST 1975; ‘t Hooft–Polyakov 1974; Julia–Zee 1975; Laporta 2000; Weinberg 1979; Belavin–Polyakov–Zamolodchikov 1984; Di Francesco–Mathieu–Sénéchal 1997; Cardy 1996/2010; Zinn-Justin 2002/2021; Weinberg QFT vols. 1–3; Peskin–Schroeder 1995; Srednicki 2007; Itzykson–Zuber 1980; Ramond 1981/2010; Greiner–Reinhardt 1996; Kleinert 1989/2008; Aitchison–Hey 1982/1989.

## 10. Known pitfalls to avoid

- Do not treat “particle” and “field” as interchangeable; the field is the fundamental object, particles are asymptotic excitations.
- Do not present perturbation theory as exact; QCD at low energy and confinement require nonperturbative methods.
- Do not confuse ultraviolet divergences with physical infinities; renormalization absorbs them into measured parameters.
- Do not omit spin-statistics, ghost fields, or gauge fixing when discussing gauge theories; covariant gauges require ghosts for unitarity.
- Do not confuse the electroweak Higgs mechanism with a literal “mass-giving field” picture; the precise statement is spontaneous gauge symmetry breaking and gauge-invariant mass generation.
- Do not attribute asymptotic freedom to QED; it is a non-Abelian gauge-theory property (Abelian QED has the opposite sign of beta function at one loop).
- Do not present the Standard Model as a finished theory of all physics; it is an effective renormalizable gauge theory with known omissions (neutrino masses, dark sector, gravity).
- Do not confuse deep-inelastic scaling with exact scale invariance; scaling is approximate and violations are described by QCD evolution.
- Do not treat lattice gauge theory as merely a computational trick; it is a nonperturbative definition/regularization of gauge theories.
- Do not present instantons as ordinary particles; they are finite-action Euclidean field configurations contributing to tunneling amplitudes.
- Do not conflate the theta vacuum/strong-CP problem with the cosmological constant problem; both involve CP-odd/topological terms but are distinct issues.
- Do not duplicate D22 particle phenomenology; D21 should explain the field-theoretic machinery and cite experimental results at the level needed to validate the formalism.
- Do not use “renormalizable” as a claim that a theory is finite; it means only finitely many counterterms are needed order by order.
- Do not present supersymmetry, string theory, AdS/CFT, or the amplitudes bootstrap as established QFT; classify them Level D/E and defer to D47.
- Do not claim every QFT has a Lagrangian path-integral formulation; some CFTs and integrable models are defined by their operator content or S-matrix.
- Do not confuse the RG beta function β(g) with inverse temperature β = 1/(k_B T); notation must be explicit.

## 11. Completion criteria

All 15 parts developed; ≥75k words with target 80,000; hierarchical topic tree with ≥300 leaves; bibliography entries verified against real sources only; `audit/PHYS-D21_AUDIT.md` signed off before COMPLETE status. Research cutoff recorded at each stage; claims tagged Level A–E with source class per S2.
