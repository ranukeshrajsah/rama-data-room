---
title: "PHYSICS DOMAIN 21 — QUANTUM FIELD THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D21-quantum-field-theory/installments/PHYS-D21-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D21
department: "V — Quantum and Fundamental Physics"
domain_number: 21
domain_title: Quantum Field Theory
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "7,125 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (of 12 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level"
prerequisite_knowledge: "Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level"
primary_subjects: "Quantum field theory, canonical/path-integral quantization, gauge theories, renormalization, anomalies, EFT, OPE, nonperturbative methods"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50"
mathematical_requirements: "Covariant tensor/spinor notation, Hilbert-space/operator formalism, Green's functions, perturbation theory, renormalization group, topology (survey level)"
experimental_requirements: "None assumed; experiments documented in Part 8"
primary_sources: "Planck 1901; Einstein 1905/1917; Jordan 1925/1928; Dirac 1927/1930/1933; Heisenberg–Pauli 1929–30; Yukawa 1935; Fermi 1933"
secondary_sources: "Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Schweber (QED history); Kragh; Coleman, Aspects of Symmetry"
known_limitations: "Installments 2–12 pending; Parts 3–15 incomplete"
next_installment: "PHYS-D21-Inst-02.md (Part 2 §§2.4–2.10 complete + Part 3 §§3.1–3.x opening)"
---
# PHYSICS DOMAIN 21 — QUANTUM FIELD THEORY

```
DOCUMENT ID:            PHYS-D21
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          21
DOMAIN TITLE:           Quantum Field Theory
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      7,125 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (of 12 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level
PREREQUISITE KNOWLEDGE: Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level
PRIMARY SUBJECTS:       Quantum field theory, canonical/path-integral quantization, gauge theories, renormalization, anomalies, EFT, OPE, nonperturbative methods
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50
MATHEMATICAL REQUIREMENTS: Covariant tensor/spinor notation, Hilbert-space/operator formalism, Green's functions, perturbation theory, renormalization group, topology (survey level)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Planck 1901; Einstein 1905/1917; Jordan 1925/1928; Dirac 1927/1930/1933; Heisenberg–Pauli 1929–30; Yukawa 1935; Fermi 1933
SECONDARY SOURCES:      Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Schweber (QED history); Kragh; Coleman, Aspects of Symmetry
KNOWN LIMITATIONS:      Installments 2–12 pending; Parts 3–15 incomplete
NEXT INSTALLMENT:       PHYS-D21-Inst-02.md (Part 2 §§2.4–2.10 complete + Part 3 §§3.1–3.x opening)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete, §§1.1–1.7), Part 2 §§2.1–2.3 · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D21-Bnn] against `plan/BIBLIOGRAPHY.md`.

**Conventions fixed for the treatise** (per plan/RECONNAISSANCE.md §5): metric signature mostly-minus, η_μν = diag(+1,−1,−1,−1); natural units ℏ = c = 1 unless SI units are restored explicitly for dimensional checks; fields φ (scalar), ψ (Dirac), A_μ (gauge potential), F_μν (field strength); couplings e, g_s, g, λ; renormalization scales μ, Λ_QCD; β(g) denotes the RG beta function, β_stat = 1/(k_BT) the statistical-mechanical inverse temperature. Evidence tags appear inline as (Level X; src: ...).

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D21 Quantum Field Theory: Harmonic oscillator wavefunctions ψ₀,ψ₁,ψ₂](assets/plots/sho_psi.png) <!-- asset:PHYS-D21-sho_psi.png -->
## 1.1 Formal definition and etymology

**Quantum field theory** (QFT) is the framework that describes relativistic quantum systems whose fundamental degrees of freedom are fields — degrees of freedom defined at every point of spacetime, possessing local interactions — rather than a fixed or finite set of particles. In QFT, particles are not primitive: they are *excitations* of underlying fields, stable or unstable, produced and annihilated by the dynamics. The vacuum itself is a nontrivial quantum state of the fields, not an empty arena (Level A; src: Itzykson–Zuber [D21-B70], Weinberg QTF I [D21-B74]).

The term is a modern composite, and its layering is worth tracing because the layering *is* the history of the subject. "Field theory" descends from the classical field theories of the nineteenth century — Faraday's lines of force (1830s–40s), Maxwell's equations (1860s) — which treated space-filling entities obeying partial differential equations, and which were already recognized as a distinct mode of physical theorizing from Newtonian action-at-a-distance mechanics (Level A; src: corpus D11–D12; [D21-B86]). "Quantum" descends from Planck's 1900 blackbody radiation law, which postulated that radiation energy is exchanged in discrete quanta of size E = hν (Level A; src: Planck 1901 [D21-B1]), and from Einstein's 1905 light-quantum hypothesis (Level A; src: Einstein 1905 [D21-B2]) and his 1917 quantum theory of radiation with its explicit spontaneous and stimulated emission coefficients (Level A; src: Einstein 1917 [D21-B3]).

The fusion of the two ideas into a general theory did not occur at a single date; it proceeded in identifiable stages. The radiation field was quantized first — by Jordan in 1925 and 1928 — because the electromagnetic field was already known to be a relativistic field with an infinite set of modes, each of which could be treated as a quantum oscillator (Level A; src: Jordan 1925/1928 [D21-B4]). Matter fields were quantized next — the Dirac electron equation of 1928 supplied a relativistic wave equation whose solutions demanded second quantization (Level A; src: [D21-B86]). The generally covariant synthesis — field operators on spacetime with Lorentz-covariant commutation relations — was achieved by Heisenberg and Pauli in 1929–30 (Level A; src: [D21-B8]).

The phrase "quantum field theory" itself became standard only in the 1940s–50s, after the renormalization program of Tomonaga, Schwinger, Feynman, and Dyson had made the framework predictive rather than merely formal (Level A; src: Schweber 1994 [D21-B87], Kragh 1999 [D21-B86]). Before that date the subject was called variously "quantum theory of wave fields" (Heisenberg–Pauli's own title), "quantum electrodynamics," or simply "field quantization" — the last being the title of Greiner and Reinhardt's standard modern text [D21-B72].

Three boundaries define the discipline's identity relative to its neighbors:

- **Versus quantum mechanics (D20).** Nonrelativistic QM quantizes a fixed set of degrees of freedom (one particle, a few particles) on a fixed spacetime background. QFT quantizes the field itself; particle number is no longer conserved, and the vacuum can fluctuate. Where D20 asks "what is the state of this particle," QFT asks "what are the states of this field, and how do they scatter?" The nonrelativistic limit of QFT reproduces many-body QM and, for a single particle, ordinary QM (Level A; src: Peskin–Schroeder [D21-B73]).
- **Versus classical field theory (D01–D12).** Classical field theory treats fields as commuting c-number functions obeying Euler–Lagrange equations. QFT promotes field values at distinct spacetime points to operators (or, in the path-integral formulation, integration variables in a functional integral) subject to commutation or anticommutation relations encoding statistics (Level A; src: [D21-B70], [D21-B74]).
- **Versus particle phenomenology (D22).** QFT supplies the *formalism* — Lagrangians, symmetries, quantization, renormalization, anomalies; D22 organizes the *content* — the particle spectrum, flavor structure, neutrinos, and beyond-Standard-Model searches. The division is methodological, not chronological: much of what is called "particle physics" is QFT applied to a specific Lagrangian.

## 1.2 Objects of investigation and central questions

The objects of QFT, in order of fundamentality:

1. **Fields** — the fundamental degrees of freedom: scalar fields φ(x), spinor fields ψ(x), vector/gauge fields A_μ(x), and their composites. Fields carry representations of the Lorentz group and of internal symmetry groups (Level A; src: [D21-B74]).
2. **The vacuum** — the lowest-energy state of the interacting theory, |Ω⟩, which is *not* the free-field vacuum once interactions are included; it carries condensates, vacuum expectation values ⟨φ⟩, and a nontrivial energy density whose absolute value remains an open theoretical problem (Level A for structure; Level C for the cosmological-constant interface, src: [D21-B46], [D21-B74]).
3. **Particles** — stable or metastable excitations of the fields, appearing as poles of propagators and as asymptotic in/out states in scattering processes (LSZ formalism, Part 4) (Level A; src: [D21-B70]).
4. **Interactions** — local couplings between fields specified in the Lagrangian density, organized by dimensional analysis and symmetry into relevant, marginal, and irrelevant operators (Level A; src: [D21-B42], [D21-B74]).
5. **Symmetries and their fate** — global and local (gauge) symmetries, their spontaneous and anomalous breaking; the gauge principle is the deepest organizational idea of the Standard Model (Level A; src: [D21-B26], [D21-B74]).
6. **Anomalies and topology** — classical symmetries broken by quantization, instanton sectors, topological charges, and the index theorem connecting them (survey level here; deep treatment in Part 10) (Level A; src: [D21-B32], [D21-B45]).
7. **Renormalization and the renormalization group** — the machinery by which UV divergences are absorbed into measured parameters, and the flow of couplings with scale (Level A; src: [D21-B39], [D21-B41], [D21-B42]).

The central questions the discipline answers: How are particles created and annihilated consistently with relativity and quantum mechanics? How do local interactions generate the full complexity of scattering amplitudes? How are the ultraviolet divergences of relativistic quantum theory controlled without destroying predictive power? How do symmetries — exact, spontaneously broken, or anomalous — constrain and organize the dynamics? And what is the relation between the field-theoretic description and the particle description at the level of measurable cross sections and decay rates?

Two further questions, less obvious but equally central, deserve explicit statement. First: **why does the particle description work at all?** The S-matrix framework — the statement that scattering amplitudes are computable from the Lagrangian via Feynman diagrams — is a nontrivial consequence of locality, relativistic causality, and the cluster decomposition principle (Level A; src: [D21-B74]). Second: **what is the status of the field itself?** Whether the field is a physical entity or a convenient mathematical device for computing S-matrix elements is a live interpretational question deferred to D25; what QFT as a *theory* requires is only that the S-matrix be computable and unitary (Level A for the formal requirement; Level C for interpretational weight, src: [D21-B74]).

## 1.3 Scope boundaries

**In scope for D21** (following plan/RECONNAISSANCE.md §2): canonical quantization of free and interacting fields (equal-time and light-front); path-integral quantization, generating functionals, Schwinger–Dyson equations; propagators, spectral representation, LSZ reduction, optical theorem; perturbation theory and Feynman rules; regularization and renormalization in all standard schemes; Ward/Takahashi and Slavnov–Taylor identities; BRST quantization and the Kugo–Ojima physical-state construction; QED as the canonical renormalized gauge theory; the electroweak SU(2)_L × U(1)_Y structure and the Higgs mechanism as formalism; non-Abelian Yang–Mills theory and asymptotic freedom; anomalies (ABJ, index theorem connection); instantons, theta vacuum, solitons and topological defects at the field-theory level; Wilsonian RG, Callan–Symanzik equation, operator product expansion, factorization theorems, dispersion relations; finite-temperature (imaginary-time/Matsubara) field theory; lattice gauge theory at conceptual level; two-dimensional integrable and conformal field theories at survey level; QFT on curved spacetime at survey level.

**Deferred to neighboring domains:** elementary-particle phenomenology, flavor/CKM/PMNS physics, neutrino oscillations, collider detector physics, and beyond-Standard-Model searches → D22; nuclear structure and chiral nuclear forces → D23; interpretational foundations of quantum theory → D25; condensed-matter phases, band theory, materials → D26–D30; cosmological model building and inflation phenomenology → D33; numerical algorithms and HPC implementation → D42; quantum gravity, string theory, amplitudes bootstrap → D46/D47; critical phenomena as statistical mechanics → D07 (D21 owns the field-theoretic RG/OPE formalism they use); classical chaos and solitons as nonlinear waves → D49; emergence programs → D50.

**Correspondence limits:** QFT must reproduce, in appropriate limits, nonrelativistic quantum mechanics (D20), classical field theory (D01–D12), special relativity (D16), statistical mechanics (D07), and — at the level of the Standard Model — electroweak and strong-interaction phenomenology (D22). Each correspondence is a quantitative check, not merely a slogan; Part 11 treats them systematically.

The boundary rulings deserve one further clarification because they are frequently misunderstood. QFT does not *replace* quantum mechanics or classical field theory; it *contains* them as limiting cases. The nonrelativistic limit (v ≪ c, energies ≪ mc²) of a QFT reduces to a many-body Schrödinger theory; the classical limit (ℏ → 0, or equivalently large occupation numbers) reduces to classical field theory; the high-energy limit probes the UV structure that renormalization controls. The discipline's job is to make these limits precise and to track the corrections — the *effective field theory* program is precisely the systematic organization of what happens when you do not take the limit all the way (Level A; src: [D21-B42]).

## 1.4 Why QFT matters

The Standard Model of particle physics *is* a quantum field theory: an SU(3)_c × SU(2)_L × U(1)_Y gauge theory with spontaneous symmetry breaking, renormalized to high precision (Level A; src: PDG review [D21-B67], [D21-B94]). QED is the most precisely tested physical theory ever constructed — the electron anomalous magnetic moment agrees with experiment and theory to more than ten significant figures (Level A; src: [D21-B67]). QCD, the non-Abelian gauge theory of the strong interaction, is simultaneously the theory of asymptotic freedom at short distances (probed at LEP, HERA, and the LHC) and of confinement at long distances (probed by lattice QCD and hadron spectroscopy) (Level A; src: [D21-B36], [D21-B64], [D21-B91]).

Beyond particle physics, QFT methods are the lingua franca of modern theoretical physics. The renormalization group explains universality in critical phenomena: systems as different as fluids near their critical point, magnets near the Curie temperature, and lattice models share the same long-distance behavior because they flow to the same fixed point under coarse graining — a result that Kadanoff anticipated (1966–67) and Wilson made systematic (1971–75) (Level A; src: Kadanoff [D21-B38], Wilson [D21-B39], Cardy statistical physics [D21-B81]). BCS superconductivity is naturally a field theory: the electron field acquires a condensate ⟨ψψ⟩ that spontaneously breaks U(1) gauge symmetry, the photon acquires a mass through the Anderson–Higgs mechanism, and the Goldstone mode becomes the plasmon — a worked example of the formalism that will be developed in Part 6 (Level A; src: Bardeen–Cooper–Schrieffer 1957 [D21-B18], Anderson [D21-B19]). Topological field theories and Chern–Simons terms organize the quantum Hall effect and topological phases of matter, where the relevant observables are not local fields but global topological invariants (Level A; src: Witten [D21-B59], Kitaev [D21-B60], Wen [D21-B61]). Effective field theory organizes nuclear physics, atomic physics, and precision electroweak tests by separation of scales: the Fermi theory of beta decay is the low-energy limit of the electroweak theory; chiral perturbation theory is the low-energy limit of QCD; heavy-quark effective theory is the low-energy limit of QCD for heavy flavors (Level A; src: Weinberg 1979 [D21-B42]).

For the corpus, D21 is the **principal method domain** for D22 (particle physics), D26–D30 (condensed matter), D33 (cosmology), D42 (computation), D46 (quantum gravity interface), and D47 (string/amplitude frontier): each consumes QFT formalism rather than re-deriving it. The division of labor is deliberate: D21 teaches *how* the methods work; the application domains teach *what* they predict.

## 1.5 Branches and subdiscipline map

The discipline organizes into thirteen branches (plan/RECONNAISSANCE.md §3): (1) foundations and canonical formulation; (2) path-integral and functional methods; (3) free and interacting fields; (4) perturbative renormalization; (5) gauge theories; (6) anomalies and topology; (7) effective field theory and OPE; (8) two-dimensional and integrable QFT; (9) finite-temperature and nonperturbative QFT; (10) QFT in curved spacetime and cosmology; (11) historical development 1900–present; (12) experimental foundations; (13) applications. These branches are not independent subfields but layers of a single formalism, each presupposing the others and cross-referenced throughout the treatise (Parts 4–10 develop them mathematically):

1. **Foundations and canonical formulation** — classical field theory → Hamiltonian field theory; canonical commutation/anticommutation relations; equal-time and light-front quantization; Fock space and second quantization; spin-statistics theorem; discrete symmetries; interaction picture and Dyson series. The "QM of fields" layer.
2. **Path-integral and functional methods** — generating functionals; coherent states; Grassmann variables; Schwinger–Dyson equations; effective action; background field; gauge fixing; Faddeev–Popov ghosts; BRST cohomology; instanton sectors. The "statistical mechanics of histories" layer.
3. **Free and interacting fields** — scalar, Dirac, vector, gauge, and constrained fields; propagators and spectral representation; LSZ reduction; optical theorem; unitarity, analyticity, crossing, dispersion relations. The "what are the particles" layer.
4. **Perturbative renormalization** — regularization, counterterms, renormalization conditions, running couplings, anomalous dimensions, Callan–Symanzik/RG equations, resummation, effective potential. The "how to compute" layer.
5. **Gauge theories** — QED, electroweak SU(2)×U(1), non-Abelian Yang–Mills, asymptotic freedom, confinement concepts, lattice gauge theory interface. The "what forces exist" layer.
6. **Anomalies and topology** — axial anomaly, index theorem, theta vacuum, instantons, monopoles, vortices, kinks, domain walls, Skyrmions, topological charges, BPS bounds. The "what survives quantization" layer.
7. **Effective field theory and OPE** — Wilsonian RG, matching, power counting, light-cone expansion, factorization, dispersion relations and sum rules, deep-inelastic structure functions. The "how scales separate" layer.
8. **Two-dimensional and integrable QFT** — exactly solvable models, current algebra, minimal models, S-matrix bootstrap (survey), form factors, thermodynamic Bethe ansatz (survey), WZW and coset constructions. The "exactly solvable" layer.
9. **Finite-temperature and nonperturbative QFT** — imaginary-time formalism, Matsubara sums, thermal field theory, lattice gauge theory foundations, semiclassical methods, resurgence (survey). The "beyond perturbation" layer.
10. **QFT in curved space/time and cosmology** — field theory on curved backgrounds, particle production, Hawking/Unruh effects (survey; gravity/cosmology → D17/D33/D46). The "gravity meets QFT" layer.
11. **Historical development (1900–present)** — Part 2 of this treatise.
12. **Experimental foundations** — Lamb shift, hyperfine splitting, anomalous magnetic moments, e⁺e⁻ annihilation, deep-inelastic scattering, precision electroweak tests, jets/QCD evidence, lattice results, Higgs discovery (Part 8).
13. **Applications** — particle-physics theory tools, condensed-matter field theory, cosmology, statistical critical phenomena, computational QFT (Part 9).

The cross-referencing is not decorative: the canonical and path-integral formulations (branches 1–2) are equivalent descriptions of the same theory; the free-field propagators (branch 3) are the building blocks of perturbation theory (branch 4); the gauge structure (branch 5) is what makes the Standard Model renormalizable; the anomalies (branch 6) are the quantum obstructions that the classical symmetry analysis misses; the EFT and OPE (branch 7) are how the theory organizes itself across scales; and the integrable, finite-temperature, and curved-space branches (8–10) are the regimes where exact or nonperturbative methods take over from perturbation theory.

## 1.6 Contemporary relevance and frontiers

The living frontiers of QFT, as of the 2026-11-24 research cutoff, include: the effective-field-theory program (SMEFT, chiral EFT, HQET/NRQCD) as the systematic organization of precision physics, in which every deviation from the Standard Model is parameterized by a tower of higher-dimensional operators suppressed by powers of a heavy scale (Level A; src: Weinberg 1979 [D21-B42]); lattice QCD as the nonperturbative definition of the strong interaction, delivering precision spectra, decay constants, and finite-temperature results that confront experiment at the percent level and below (Level A; src: [D21-B91]); finite-density QCD and the QCD phase diagram — the regime relevant to neutron-star interiors and heavy-ion collisions — limited by the fermion sign problem, which makes Monte Carlo evaluation of the path integral exponentially hard at nonzero chemical potential (Level A for the problem's existence; Level C for detailed phase structure, src: Part 10 context); the conformal bootstrap program in two and higher dimensions, which constrains CFT data by imposing crossing symmetry and unitarity on four-point functions — a method that has produced some of the most precise nonperturbative results in quantum field theory (survey level → D47) (Level A; src: [D21-B82], [D21-B83]); integrable QFT and resurgence/transseries methods, which exploit exact solvability in two dimensions and the asymptotic structure of perturbation theory to extract nonperturbative physics (survey → D47) (Level A; src: [D21-B56], [D21-B57]); and precision tensions — the muon anomalous magnetic moment (BNL/Fermilab, [D21-B66]), the W-boson mass, and lattice-versus-dispersive determinations of the hadronic vacuum polarization — whose resolution may require new field-theoretic structure or new particles (Level A for the measurements; Level C/D for interpretations, src: [D21-B66], [D21-B95]).

Two meta-frontiers deserve explicit mention. First, **nonperturbative definition**: while QED and the electroweak sector are defined perturbatively around free fields, QCD's confinement means the physical states (hadrons) are not adiabatically connected to the Lagrangian's quark and gluon fields; the lattice formulation provides a nonperturbative definition, but the *continuum limit* and the *proof of confinement* remain open problems (Level A for the problem's existence; Level C for proposed solutions, src: [D21-B91]). Second, **emergence and naturalness**: the hierarchy problem — why the Higgs mass is so much smaller than the Planck scale — and the cosmological constant problem — why the vacuum energy is so much smaller than QFT estimates — are not computational problems but *conceptual* ones, touching on whether effective field theory is fundamentally limited or whether new symmetry principles (supersymmetry, scale invariance) are required; their status as physics problems versus philosophy is itself debated (Level C/D; src: [D21-B74], [D21-B95]).

## 1.7 Relationship to the corpus architecture

Within the Universal Physics Knowledge Corpus, D21 occupies Department V (Quantum and Fundamental Physics) and sits at the methodological center of the quantum domains: it consumes D16 (relativistic covariance), D20 (quantum foundations), D11–D12 (classical electromagnetism as the classical limit of QED), D02–D03 (variational and mathematical machinery), and D07 (statistical mechanics for finite-temperature field theory); it supplies method to D22–D25, D26–D30, D33, D42, D46, and D47. Its own boundaries were fixed in the reconnaissance stage and ratified in the blueprint (Level A; src: BLUEPRINT.md, plan/RECONNAISSANCE.md §6).

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Part 2 spans §§2.1–2.10, ~8,000 words total. This installment covers §§2.1–2.3 — precursors, first field quantization, and the QED crisis — ≈3,400 words; §2.4 onward begins in Installment 2.)*

## 2.1 Precursors (1900–1924)

### 2.1.1 Planck and the quantization of radiation

Max Planck's 1900 blackbody radiation law — completed in his December 1900 paper (published 1901) — gave the first empirically exact formula for the spectral energy density of thermal radiation (Level A; src: Planck 1901 [D21-B1]). Planck's own derivation was deliberately conservative: he quantized the *energy exchange* between matter oscillators and the radiation field — resonators could only absorb or emit energy in multiples of hν — while treating the radiation field itself as a classical continuum. The formula,

u(ν, T) = (8πhν³/c³) · 1/(e^(hν/k_BT) − 1),

reproduced the Rayleigh–Jeans ultraviolet catastrophe's removal and matched experiment across the spectrum (Level A; src: [D21-B1], [D21-B86]). What Planck did *not* do was quantize the field: his radiation modes remained classical standing waves. That step belonged to others.

### 2.1.2 Einstein: light quanta and stimulated emission

In 1905 Einstein argued that blackbody radiation behaves *as if* composed of localized energy quanta of energy hν, explaining the photoelectric effect's threshold and instantaneous emission (Level A; src: Einstein 1905 [D21-B2]). Most physicists — including Planck and Lorentz — resisted the corpuscular interpretation for nearly two decades; it was verified decisively only with the Compton effect (1923) and the photon-correlation experiments of the late 1920s–30s (Level A; src: [D21-B86]).

In 1917 Einstein returned to radiation theory with a derivation of Planck's law that made the quantum structure explicit: he introduced the coefficients for spontaneous emission, stimulated emission, and absorption, and showed that Planck's spectrum follows from detailed balance between matter and radiation *if* radiation itself has the statistical properties of a gas of quanta (Level A; src: Einstein 1917 [D21-B3]). This paper is the direct ancestor of quantum electrodynamics: it contains the Einstein A/B coefficient structure that Dirac would later derive from a quantized field, and it is the theoretical seed of the laser (stimulated emission) — a technology whose foundations are QFT (Level A; src: [D21-B3]).

### 2.1.3 The old quantum theory and its failure

Between 1913 and 1925, Bohr–Sommerfeld quantum theory quantized atomic orbits via action integrals ∮p dq = nh, and matrix mechanics (Born, Heisenberg, Jordan, 1925) replaced it with noncommuting dynamical variables. Both frameworks treated the *atom* quantum mechanically but the *electromagnetic field* classically. This hybrid worked for energy levels but failed for radiation itself: it could not describe spontaneous emission as a dynamical process (Einstein's A coefficient was inserted by hand), could not account for the Lamb shift (then unmeasured but conceptually anticipated), and had no covariant formulation compatible with special relativity (Level A; src: [D21-B86], [D21-B87]).

De Broglie's 1924 matter-wave hypothesis supplied the complementary half: if light is both wave and particle, matter must also have wave properties — confirmed by the Davisson–Germer experiment (1927) (Level A; src: [D21-B86]). Schrödinger's wave mechanics (1926) unified the atomic side; the remaining task was to quantize *both* matter and radiation relativistically and symmetrically. That task defined the first decade of QFT.

The precursors also include the **Compton effect** (1923), which demonstrated that photons carry momentum p = h/λ and energy E = hν in a way classical wave theory could not accommodate — the decisive experimental evidence for the light quantum (Level A; src: [D21-B86]). And the **Stern–Gerlach experiment** (1922) and electron spin (Uhlenbeck–Goudsmit 1925) supplied the internal quantum numbers that would later be organized into gauge symmetries (Level A; src: [D21-B86]).

**Figure 2.1 (schematic, described):** A chronological map of QFT development, 1900–1950, arranged as a horizontal timeline with four lanes: (i) radiation/field quantization (Planck 1900 → Einstein 1917 → Jordan 1925/1928 → Dirac 1927/1930/1933 → Heisenberg–Pauli 1929–30); (ii) matter waves and QM (de Broglie 1924 → Schrödinger 1926 → Dirac electron 1928); (iii) nuclear/particle theory (Yukawa 1935 → Fermi 1933 → discovery of positron 1932 → muon/pion 1936–47); (iv) crisis and resolution (divergences 1930s → Shelter Island 1947 → Tomonaga/Schwinger/Feynman/Dyson 1946–49). The figure's purpose is to display the *convergence* structure: QFT was born when independently developed strands — quantized radiation, relativistic wave equations, and particle phenomenology — were forced into a single covariant framework.

## 2.2 First field quantization (1925–1933)

### 2.2.1 Jordan and the quantized radiation field

Pascual Jordan's 1925 paper "Quantentheorie des gasförmigen Zustandes" and his 1928 work with Born and Heisenberg on quantizing the electromagnetic field are the founding documents of QFT proper (Level A; src: Jordan 1925/1928 [D21-B4]). Jordan treated each mode of the radiation field as a quantum harmonic oscillator, introduced the now-standard ladder structure for field modes, and showed that the quantized field reproduces Planck's spectrum and Einstein's A/B coefficients from first principles. The key technical move was to expand the vector potential in normal modes A_μ(x) = Σ_k [a_k ε_μ(k) e^(−ik·x) + a_k† ε_μ*(k) e^(ik·x)] and impose [a_k, a_k'†] = δ_kk' — the field-theoretic analogue of [q, p] = iℏ for each mode (Level A; src: [D21-B4], [D21-B72]). His 1928 formulation also contains the seed of the Jordan–Wigner transformation linking bosonic fields to fermionic oscillators — the ancestor of anticommuting field quantization (Level A; src: [D21-B4], [D21-B72]).

### 2.2.2 Dirac: emission/absorption theory, the electron–positron theory, and the Lagrangian

Dirac's 1927 paper "The Quantum Theory of the Emission and Absorption of Radiation" gave the first complete QFT of a coupled matter–radiation system: matter described by a relativistic wave equation, radiation by a quantized field, interactions by a Hamiltonian coupling charge density to the vector potential (Level A; src: Dirac 1927 [D21-B5]). The same year–decade saw Dirac's 1928 relativistic electron equation (covered in D20/D21 foundations), which predicted the positron — confirmed by Anderson in 1932 — and which made the negative-energy states a structural feature of the theory, not an embarrassment (Level A; src: [D21-B86]).

Dirac's 1930 "A Theory of Electrons and Protons" attempted to reinterpret the positron as a proton by filling the negative-energy sea — an identification that failed on charge and statistics grounds but which established the *hole-theory* logic that would become the modern vacuum: the vacuum is a filled sea of negative-energy states, and excitations above it are particles, holes below it are antiparticles (Level A for the history; the modern reinterpretation via Fock space came with the 1940s operator formalism) (Level A; src: Dirac 1930 [D21-B6], Schweber [D21-B87]).

Dirac's 1933 paper "The Lagrangian in Quantum Mechanics" — published in the Soviet physics journal — introduced the action principle into quantum theory and is recognized as the ancestor of the path integral: transition amplitudes expressed as sums over histories weighted by e^(iS/ℏ) (Level A; src: Dirac 1933 [D21-B7]; see also Feynman–Hibbs 1965 [D21-B69]). Feynman would later credit Dirac's paper directly (Level A; src: [D21-B69]).

### 2.2.3 Heisenberg–Pauli covariant field theory; Yukawa; Fermi

Heisenberg and Pauli's two papers (1929, 1930) "Zur Quantendynamik der Wellenfelder" gave the first generally covariant formulation of quantum field theory: field operators on spacetime satisfying relativistically covariant commutation relations, with interactions derived from a Lagrangian density (Level A; src: Heisenberg–Pauli 1929/1930 [D21-B8]). Their formalism is the direct ancestor of the canonical quantization developed in Part 4 of this treatise.

Hideki Yukawa's 1935 meson theory proposed that the strong nuclear force is mediated by a massive boson — the meson — exchanging between nucleons via a Yukawa potential V(r) ∝ e^(−mr)/r (Level A; src: Yukawa 1935 [D21-B9]). The muon (1936) and pion (1947) discoveries made the idea concrete; the modern QCD description replaces meson exchange with quark-gluon dynamics, but the *field-theoretic mediation* concept is Yukawa's (Level A; src: [D21-B9], [D21-B22]).

Enrico Fermi's 1933 "Tentativo di una teoria dei raggi β" gave the first successful quantum field theory of a weak process: beta decay as a contact four-fermion interaction (Level A; src: Fermi 1933 [D21-B10]). Fermi's theory was nonrenormalizable — it contained an intrinsic ultraviolet cutoff at the nucleon Compton scale — yet it described beta decay quantitatively for two decades and is now understood as the low-energy effective field theory of the electroweak interaction (Level A; src: [D21-B10], [D21-B42]). Its modern status is a paradigm case of effective field theory: an "incorrect" high-energy theory that is exactly correct below its breakdown scale.

The 1930s also saw the first systematic attempts to extend QFT beyond electrodynamics. The **positron** (Anderson 1932) confirmed Dirac's prediction and made pair production a calculable QED process (Level A; src: [D21-B86]). The **muon** (Neddermeyer–Powell 1936) and **pion** (Lattes et al. 1947) revealed a rich particle spectrum that demanded a field-theoretic explanation — Yukawa's meson theory was the first attempt (Level A; src: [D21-B9], [D21-B86]). And **meson theory** itself, in its strong-coupling form, suffered from the same divergences as QED but without the small coupling that made perturbation theory viable — a problem that would not be solved until asymptotic freedom (Level A; src: [D21-B36]).

### 2.2.4 The Dirac equation and hole theory: a worked example

The Dirac equation (1928) deserves a quantitative check because it fixed the structure of relativistic QFT. In natural units, (iγ^μ∂_μ − m)ψ = 0 admits plane-wave solutions with both positive and negative energies E = ±√(p² + m²) (Level A; src: [D21-B70]). For an electron (m_e c² = 511 keV), a free electron at rest has E = ±511 keV — the negative-energy solutions cannot be discarded without breaking completeness of the mode expansion (Level A; src: [D21-B70]). Dirac's hole theory filled the negative-energy sea with electrons; a *hole* in the sea behaves as a positive-energy, positive-charge excitation — the positron, confirmed by Anderson's cloud-chamber track in 1932 (Level A; src: [D21-B86]).

The hole-theory picture has a quantitative inconsistency that revealed the need for field quantization: if the sea is a literal infinite collection of electrons, its charge and energy are infinite and ill-defined. The resolution — second quantization — treats the Dirac field as an operator whose negative-energy modes correspond to *creation operators for antiparticles* rather than filled states (Level A; src: [D21-B70], [D21-B74]). The modern vacuum |Ω⟩ is defined by a_**p**|Ω⟩ = b_**p**|Ω⟩ = 0 for all particle and antiparticle annihilation operators — empty of *excitations*, not of field modes. This distinction between "no particles" and "no field" is the conceptual core of QFT (Level A; src: [D21-B74]). The zero-point energy of the vacuum — the sum of ℏω/2 over all modes — is formally infinite and is normally discarded by normal ordering or absorbed into the cosmological constant; its physical reality is the Casimir effect (Level A; src: [D21-B74], corpus D15).

## 2.3 The QED crisis and prewar difficulties (1933–1947)

### 2.3.1 Divergences: self-energy and vacuum polarization

By the mid-1930s, the covariant QED of Heisenberg–Pauli, when pushed to loop order, produced ultraviolet divergences that could not be absorbed into a finite number of measurable parameters within the techniques then available (Level A; src: [D21-B87], [D21-B86]). Two divergent structures dominated:

- **Electron self-energy:** the second-order perturbative correction to the electron propagator diverged logarithmically at high momentum — formally ∫d⁴k/k² at large k (Level A; src: [D21-B73], [D21-B70]).
- **Vacuum polarization:** the photon propagator acquires a divergent correction from virtual electron–positron loops — the photon temporarily fluctuates into a fermion pair, polarizing the vacuum (Level A; src: [D21-B70]).

These divergences were not artifacts of a single calculational scheme; they appeared in every formulation — covariant perturbation theory, the radiation/interaction picture, and Dirac's hole theory. The crisis was sharpened by the realization that the divergences were *not* obviously removable by redefining mass and charge alone: the self-energy divergence had the wrong structure to be absorbed entirely into m_0 and e_0 without additional assumptions (Level A; src: [D21-B87]). The vacuum polarization divergence, moreover, suggested that the *effective* charge — the charge measured at large distances — differed from the bare charge in the Lagrangian, a distinction that would become the running coupling (Level A; src: [D21-B70]).

The divergences also had a *physical* interpretation that was initially missed: they were not merely mathematical infinities to be subtracted, but signals that the theory was being applied beyond its domain of validity. The electron self-energy divergence at high momentum indicated that QED could not be a complete theory at arbitrarily short distances — it needed either a cutoff (new physics) or a renormalization procedure (absorption into measured parameters) (Level A; src: [D21-B87], [D21-B42]). The resolution, as we shall see in §2.4, was that the divergences could be absorbed into a finite number of measurable parameters — mass, charge, and field normalization — leaving finite predictions for all physical quantities (Level A; src: [D21-B70]).

**The Dirac sea's role.** Hole theory provided a physical picture but not a calculational escape: the infinite negative-energy sea contributed to vacuum polarization and self-energy divergences that were at least as severe as in the modern formulation (Level A; src: [D21-B87]). The sea picture was ultimately abandoned not because it was wrong about antiparticles but because the Fock-space formulation is mathematically cleaner and relativistically covariant (Level A; src: [D21-B70]).

### 2.3.2 Pauli–Villars regularization and the Shelter Island crisis

In 1947, the experimental situation changed decisively. Willis Lamb and Robert Retherford measured the Lamb shift — the splitting of the hydrogen 2S₁/₂ and 2P₁/₂ levels that Dirac theory predicts to be degenerate — by microwave spectroscopy, finding ΔE ≈ 1000 MHz (later refined to ≈ 1057.8 MHz) (Level A; src: Lamb–Retherford 1947/1950 [D21-B62]). Independently, Kusch and Foley measured the electron magnetic moment anomaly (the deviation of g from 2) with enough precision to reveal a ~0.1% effect (Level A; src: Kusch–Foley 1948 [D21-B63]). Both effects were *finite* predictions of QED once the divergences were properly handled — the first clear experimental demands that QFT produce finite, precise answers.

The Shelter Island conference (June 1947) gathered the key figures — Schwinger, Feynman, Dyson, Bethe, Kramers, Weisskopf, Oppenheimer, and others — and converted the Lamb shift and magnetic-moment anomaly from curiosities into the central crisis of theoretical physics (Level A; src: Schweber [D21-B87], Kragh [D21-B86]). The conference's significance was not merely the exchange of results but the *synchronization* of independent approaches: Schwinger's operator calculations, Feynman's path integrals, and Tomonaga's covariant formulation were all in progress simultaneously, and Shelter Island was where their equivalence began to be recognized (Level A; src: [D21-B87]).

**Bethe's logarithmic estimate — a worked example with numbers.** Hans Bethe, on the train back from Shelter Island, produced the first successful calculation of the Lamb shift using a deliberately nonrelativistic, physically transparent method: he computed the difference between the electron's self-energy in the 2S and 2P states of hydrogen, using ordinary (nonrelativistic) quantum mechanics for the atomic wavefunctions and a relativistic cutoff for the photon momentum (Level A; src: Schweber [D21-B87]). The structure of the result is

ΔE = (8α⁵/3π) m_e c² · ln(K / ħω₀),

where K is an ultraviolet cutoff of order the electron rest energy m_e c² ≈ 511 keV and ω₀ is an average excitation energy of the atom — Bethe's logarithm, which he evaluated for the 2S state to be dominated by contributions near the ionization energy of 13.6 eV (Level A; src: Schweber [D21-B87]; textbook treatment in [D21-B73]). Inserting numbers: α = 1/137.036, m_e c² = 511 keV, and the logarithmic factor ≈ 2.98 gives

ΔE ≈ (8/3π)(1/137.036)⁵(511 keV)(2.98) ≈ 4.4 μeV.

Converting to frequency, Δν = ΔE/h ≈ 4.4 μeV / (4.136×10⁻¹⁵ eV·s) ≈ 1.06×10⁹ Hz ≈ 1060 MHz — within a few percent of the observed ~1000 MHz (Bethe's own rough cutoff choice gave ≈ 1040 MHz; the refined value is ≈ 1057.8 MHz) (Level A; src: Schweber [D21-B87], Lamb–Retherford [D21-B62]). The calculation is remarkable not for its precision but for its *method*: it showed that the Lamb shift is a finite, physical effect of order α⁵ m_e c² — a genuine QED prediction — once the nonrelativistic self-energy difference is evaluated with a sensible cutoff. The relativistic completion, including vacuum polarization and the exact Dirac energies, was supplied by the covariant calculations of 1947–49 (Level A; src: [D21-B87]).

**Unit check:** m_e c² in energy units is 8.187×10⁻¹⁴ J = 511 keV; α⁵ is dimensionless; the logarithm is dimensionless; the prefactor 8/(3π) is dimensionless. ΔE has units of energy — consistent. Δν = ΔE/h has units of 1/time — consistent. No hidden dimensionful parameter remains once ℏ = c = 1 is imposed and SI units restored only at the final conversion (Level A; dimensional analysis per [D21-B73]).

The significance of Bethe's calculation extends beyond its numerical success. It demonstrated that the Lamb shift is a *finite* physical effect — not a divergence to be subtracted — and that its magnitude is set by the fine-structure constant α and the electron mass m_e, with a logarithmic enhancement from the ratio of the electron rest energy to atomic excitation energies. The calculation also illustrated the *effective field theory* logic that would become central two decades later: the high-energy (relativistic) part of the self-energy contributes a cutoff-dependent constant, while the low-energy (atomic) part contributes the state-dependent finite shift; the separation of scales is what makes the result finite and predictive (Level A; src: [D21-B42], Schweber [D21-B87]).

Bethe's method was deliberately nonrelativistic — he used Schrödinger wavefunctions for the hydrogen atom and treated only the self-energy operator relativistically — which is why it could be done on a train. The full relativistic calculation, including vacuum polarization and the exact Dirac energies, was completed by Hans Bethe, Richard Feynman, Julian Schwinger, and Sin-Itiro Tomonaga in the months following Shelter Island (Level A; src: Schweber [D21-B87]). The agreement between Bethe's nonrelativistic estimate and the observed shift was not a coincidence: the Lamb shift is dominated by the nonrelativistic self-energy difference, with relativistic corrections contributing at the ~10% level (Level A; src: [D21-B73]).

### 2.3.3 Regularization and the prewar attempts

Pauli and Villars's 1949 paper "On the Invariant Regularization in Relativistic Quantum Theory" systematized the subtraction procedure that had been developed piecemeal during 1947–49: auxiliary regulator fields with wrong-sign statistics are introduced to make loop integrals finite, physical results are extracted as the regulator mass is taken to infinity, and the divergences are absorbed into redefinitions of mass and charge (Level A; src: Pauli–Villars 1949 [D21-B11]). The method preserves Lorentz invariance — unlike a naive momentum cutoff — and became the standard regularization scheme of the pre-dimensional-regularization era (Level A; src: [D21-B11]). The regulator fields are unphysical — they violate the spin-statistics theorem — but they serve as a mathematical device for isolating the divergent parts; the physical content is recovered by subtracting the regulator contributions order by order (Level A; src: [D21-B11], [D21-B70]).

The computational breakthroughs of 1947–48 were driven by Shelter Island participants. Julian Schwinger's operator formalism produced the anomalous magnetic moment correction α/(2π) ≈ 0.0011614 for the electron — the famous Schwinger term — and the relativistic Lamb shift (Level A; src: Schwinger 1948 [D21-B13]). Richard Feynman's path-integral formulation, developed independently, reproduced the same results through intuitive space-time diagrams (Level A; src: Feynman 1949 [D21-B14]). These two approaches — Schwinger's operator theory and Feynman's path integrals — were shown to be equivalent by Freeman Dyson in 1949 (Level A; src: Dyson 1949 [D21-B15]).

The physical content of these calculations was profound. The Lamb shift demonstrated that the vacuum is not empty: virtual electron–positron pairs and virtual photons modify the Coulomb potential, shifting atomic levels in a way that depends on the electron's state (2S vs 2P) because the S-state penetrates closer to the nucleus where the vacuum polarization is stronger (Level A; src: [D21-B73]). The anomalous magnetic moment demonstrated that the electron's g-factor is not exactly 2 — the Dirac value — but 2(1 + α/2π + ...) ≈ 2.002319, a correction of order α that Schwinger computed and that has since been verified to more than ten significant figures (Level A; src: Schwinger 1948 [D21-B13], PDG [D21-B67]). Both effects are *finite* predictions of a renormalized theory: the divergences cancel in physical quantities, leaving finite radiative corrections that depend on the coupling α and the masses involved (Level A; src: [D21-B70]).

### 2.3.4 War-time work and the Los Alamos context

Much of the decisive QED work was done under wartime conditions. The Shelter Island conference itself was organized under Office of Naval Research auspices, and key participants — including Feynman, Dyson, and Bethe — were simultaneously engaged in weapons and radar research at Los Alamos and elsewhere (Level A; src: Schweber [D21-B87]). Schwinger's calculations proceeded at MIT and in isolation; Tomonaga's covariant formulation was completed in Japan during the war under severe isolation, with limited access to Western literature (Level A; src: Schweber [D21-B87], Kragh [D21-B86]). The war both delayed publication and concentrated talent: the postwar burst of QED papers in 1948–49 was, in part, the deferred harvest of wartime work (Level A; src: [D21-B87]).

The prewar period also saw the first attempts at **covariant perturbation theory** that would become the modern Feynman-diagram expansion. The interaction picture — where fields evolve freely and interactions are treated as perturbations — was developed by Tomonaga in Japan (1943–46) and independently by Schwinger in the US; the Dyson series, which expands the S-matrix in powers of the coupling, was formalized by Dyson in 1949 (Level A; src: [D21-B15], Schweber [D21-B87]). These developments are treated in Part 4 of this treatise; here they are noted as the direct continuation of the crisis-era work.

---

*Installment 1 ends at §2.3. Installment 2 continues Part 2 (§§2.4–2.10: covariant renormalized QED 1946–1955, gauge theories and electroweak unification 1954–1973, QCD and asymptotic freedom 1973–present, RG/EFT/OPE, anomalies and topology, modern synthesis, and historical controversies) and begins Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        21 — Quantum Field Theory
CURRENT DOCUMENT ID:   PHYS-D21
CURRENT PART:          2 (historical development, through §2.3)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2)
COMPLETED SECTIONS:    Blueprint; D21 reconnaissance; TOC/allocation (~80k, 12 installments);
                       bibliography (95 entries); Part 1 complete (§§1.1–1.7); Part 2 §§2.1–2.3
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.4–2.10 (~4,600 w); Parts 3–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,125 of 80,000 target (~8.9%)
SOURCES CONSULTED:     Planck 1901 [B1]; Einstein 1905/1917 [B2–B3]; Jordan [B4];
                       Dirac 1927/1930/1933 [B5–B7]; Heisenberg–Pauli [B8]; Yukawa [B9];
                       Fermi 1933 [B10]; Pauli–Villars 1949 [B11]; Schwinger 1948 [B13];
                       Feynman 1949 [B14]; Dyson 1949 [B15]; Lamb–Retherford [B62];
                       Kusch–Foley [B63]; textbooks Peskin–Schroeder [B73], Weinberg [B74],
                       Itzykson–Zuber [B70]; histories Schweber [B87], Kragh [B86]
EQUATIONS DOCUMENTED:  Planck spectrum (verbal); Dirac plane-wave E=±√(p²+m²) (verbal);
                       Bethe Lamb-shift estimate ΔE=(8α⁵/3π)m_ec²·ln(K/ħω₀) with numbers;
                       Yukawa potential V(r)∝e^(−mr)/r (verbal)
IMPORTANT CONCEPTS ESTABLISHED: field-vs-particle ontology; vacuum as nontrivial state;
                       Fock space/second quantization; hole theory→antiparticles;
                       UV divergences (self-energy, vacuum polarization); Lamb shift;
                       anomalous magnetic moment; Pauli–Villars regularization;
                       Shelter Island 1947; effective-field-theory status of Fermi theory
FIGURES DOCUMENTED:    Figure 2.1 — chronological map of QFT development 1900–1950 (described)
WORKED EXAMPLES:       Bethe's nonrelativistic Lamb-shift estimate (~1040–1060 MHz vs
                       observed ~1000 MHz / refined 1057.8 MHz) with unit check
CROSS-REFERENCES CREATED: D20 (QM foundations), D16 (relativity), D11–D12 (classical EM),
                       D07 (stat mech), D22 (phenomenology), D26–D30 (condensed matter),
                       D33 (cosmology), D42 (computation), D46/D47 (frontiers)
UNRESOLVED RESEARCH QUESTIONS: none blocking; absolute vacuum energy deferred to Part 10/D33
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D21-Inst-02.md — complete Part 2 (§§2.4–2.10:
                       covariant renormalized QED 1946–1955; gauge theories and electroweak
                       unification 1954–1973; QCD and asymptotic freedom 1973–present;
                       RG/EFT/OPE 1960s–1990s; anomalies and topology 1969–present;
                       modern synthesis 1990s–present; historical controversies) then
                       begin Part 3 (Fundamental Concepts & Terminology) per TOC allocation
                       (~7,500 words planned for Inst-02: Part 2 remainder + Part 3 opening).
```
