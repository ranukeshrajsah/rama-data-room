---
title: "PHYSICS DOMAIN 21 — QUANTUM FIELD THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D21-quantum-field-theory/installments/PHYS-D21-Inst-02.md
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
actual_word_count: "7,482 (this installment; wc -w verified 2026-11-24; cumulative updated in continuity record and 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 2 (of 12 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level"
prerequisite_knowledge: "Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level"
primary_subjects: "Quantum field theory, canonical/path-integral quantization, gauge theories, renormalization, anomalies, EFT, OPE, nonperturbative methods"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50"
mathematical_requirements: "Covariant tensor/spinor notation, Hilbert-space/operator formalism, Green's functions, perturbation theory, renormalization group, topology (survey level)"
experimental_requirements: "None assumed; experiments documented in Part 8"
secondary_sources: "Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Schweber (QED history); Kragh; Coleman, Aspects of Symmetry"
known_limitations: "Installments 3–12 pending; Parts 4–15 incomplete"
next_installment: "PHYS-D21-Inst-03.md (Part 3 §§3.4–3.10 complete + Part 4 Part A §§4.1–4.3 opening)"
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
ACTUAL WORD COUNT:      7,482 (this installment; wc -w verified 2026-11-24; cumulative updated in continuity record and 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (of 12 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level
PREREQUISITE KNOWLEDGE: Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level
PRIMARY SUBJECTS:       Quantum field theory, canonical/path-integral quantization, gauge theories, renormalization, anomalies, EFT, OPE, nonperturbative methods
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50
MATHEMATICAL REQUIREMENTS: Covariant tensor/spinor notation, Hilbert-space/operator formalism, Green's functions, perturbation theory, renormalization group, topology (survey level)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Tomonaga 1946–48; Schwinger 1948–49; Feynman 1949; Dyson 1949; Ward 1950; Yang–Mills 1954; Goldstone–Salam–Weinberg 1962; Higgs 1964; Weinberg 1967; 't Hooft–Veltman 1971–72; Gross–Wilczek/Politzer 1973
SECONDARY SOURCES:      Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Schweber (QED history); Kragh; Coleman, Aspects of Symmetry
KNOWN LIMITATIONS:      Installments 3–12 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D21-Inst-03.md (Part 3 §§3.4–3.10 complete + Part 4 Part A §§4.1–4.3 opening)
```

**Installment:** 02 · **Parts covered:** Part 2 complete (§§2.4–2.10), Part 3 §§3.1–3.3 · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D21-Bnn] against `plan/BIBLIOGRAPHY.md`.

**Continuity note:** This installment resumes directly from Installment 1, which completed Part 1 (all sections) and Part 2 §§2.1–2.3 (precursors, first field quantization, the QED crisis through Shelter Island 1947). Conventions unchanged: mostly-minus metric η_μν = diag(+1,−1,−1,−1); ℏ = c = 1 with SI units restored for dimensional checks; evidence tags inline as (Level X; src: ...). Part 2 ends here; Part 3 (Fundamental Concepts and Terminology) opens and is covered through §3.3 in this installment.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)

*(Part 2 spans §§2.1–2.10, ~8,000 words total; §§2.1–2.3 in Installment 1; §§2.4–2.10 in this installment. The five decades covered here — 1946 to present — took the subject from a crisis-ridden perturbative scheme to the precision, nonperturbative, and effective-field-theoretic discipline it is today.)*


![PHYS-D21 Quantum Field Theory: Harmonic oscillator wavefunctions ψ₀,ψ₁,ψ₂](assets/plots/sho_psi.png) <!-- asset:PHYS-D21-sho_psi.png -->
## 2.4 Covariant renormalized QED (1946–1955)

### 2.4.1 The four formulations and Dyson's unification

The postwar resolution of the QED crisis was produced by four nearly simultaneous, mutually independent programs, whose equivalence was established by Dyson in 1949. Sin-Itiro Tomonaga had completed a covariant, interaction-picture formulation of QED in Japan during the war — published in *Progress of Theoretical Physics* in 1946–48 — solving the relativistic invariance problems that had plagued earlier attempts (Level A; src: Tomonaga 1946/1947/1948 [D21-B12]). Julian Schwinger's operator formalism, developed at Harvard and summarized in a series of *Physical Review* papers in 1948–49, calculated the Lamb shift, the anomalous magnetic moment, and vacuum polarization within a manifestly covariant Green's-function framework (Level A; src: Schwinger 1948/1949 [D21-B13]). Richard Feynman's path-integral approach, published in 1949, replaced operator manipulations with space-time pictures — the diagrams that bear his name — and reproduced the same physical results (Level A; src: Feynman 1949 [D21-B14]). Dyson's two 1949 papers proved that the S-matrix could be expanded in a series — now called the Dyson series — that subsumed all three approaches as different resummations of the same perturbative expansion (Level A; src: Dyson 1949 [D21-B15]).

The significance of this convergence was not merely administrative. The four formulations differed radically in *what they treated as fundamental*: Tomonaga quantized covariant fields on spacelike surfaces; Schwinger worked with Green's functions as primary objects; Feynman summed over histories with a classical-looking action; Dyson abstracted the S-matrix itself. Their agreement demonstrated that the physical content of QED — the S-matrix elements — was formulation-independent, a fact that would later be elevated to an axiom by the axiomatic program (survey level → Part 3, §3.5.4) (Level A; src: Schweber [D21-B87], Itzykson–Zuber [D21-B70]).

### 2.4.2 Ward identity and the adiabatic construction

Two technical results of this period proved decisive for the theory's long-term structure. First, John Ward's 1950 identity — the statement that the vertex correction and the electron self-energy are related by a simple Ward–Takahashi identity [D21-B16], [D21-B31] — guaranteed that the electric charge renormalization was universal: the same counterterm absorbed the divergence in every vertex involving a charged particle, so that the measured charge e was unambiguous (Level A; src: Ward 1950 [D21-B16]). Without this identity, QED would have had an infinite number of independent charge parameters and lost all predictive power. Second, Murray Gell-Mann and Francis Low's 1951 "adiabatic formula" showed how bound-state energies — such as the hydrogen atom's levels — could be extracted from the S-matrix by turning interactions on and off infinitely slowly, providing the rigorous bridge between scattering theory and the bound-state spectroscopy where Lamb-shift physics lives (Level A; src: Gell-Mann–Low 1951 [D21-B17]).

### 2.4.3 From Bethe's estimate to modern precision QED

The Lamb shift was the theory's first quantitative triumph and remains its most precisely tested prediction. Bethe's 1947 nonrelativistic estimate (§2.3.2, ~1040 MHz) was completed by the covariant calculations of 1947–49, which added vacuum polarization (Uehling potential), the exact Dirac spectrum, and relativistic corrections; the modern theoretical value for the 2S₁/₂–2P₁/₂ splitting is approximately 1057.844 MHz (Level A for the measurement series; Level B for the precise theoretical assembly, src: Lamb–Retherford [D21-B62], Peskin–Schroeder [D21-B73]). The hydrogen Lamb shift is now measured to parts per million and below, and its theoretical evaluation — a multi-decade program involving high-order perturbation theory, hadronic vacuum polarization, and proton-structure corrections — is among the most demanding bound-state QFT calculations ever performed (Level A; src: [D21-B67], [D21-B95]).

The electron anomalous magnetic moment followed the same trajectory from crisis to precision. Dirac theory predicts g = 2 exactly; Schwinger's 1948 one-loop calculation gave the correction α/(2π), and the current theoretical and experimental values agree to more than ten significant figures — a_e = (g−2)/2 ≈ 0.001159652180... (Level A; src: Schwinger 1948 [D21-B13], PDG [D21-B67]). The calculation involves perturbation theory through five loops for QED alone, plus electroweak and hadronic contributions evaluated through effective field theories and dispersion relations; the muon's anomalous magnetic moment shows a persistent ~3–4σ tension between the Fermilab measurement and the Standard-Model prediction, one of the live precision frontiers noted in §2.9 and §1.6 (Level A for the measurements; Level C for interpretations, src: Muon g−2 Collaboration [D21-B66], [D21-B95]).

**Worked example 2.1 — Schwinger's term with numbers.** The one-loop correction to the electron's magnetic moment is a_e^(1) = α/(2π). Inserting α⁻¹ = 137.035999084 (CODATA/PDG [D21-B67], [D21-B90]): a_e^(1) = 1/(2π × 137.035999084) = 1/860.897... = 1.1614×10⁻³ (Level A; arithmetic check). The full QED prediction adds the two-loop term a_e^(2) = −0.328478965... × (α/π)² ≈ −4.46×10⁻⁶, the three-loop term ≈ +1.78×10⁻⁹, and smaller terms, yielding a_e^QED ≈ 0.00115965218... (Level A; src: [D21-B67]). **Unit and dimension check:** a_e is dimensionless (a ratio of magnetic moments), α is dimensionless, so no hidden scale enters — the correction is a pure number set entirely by the coupling. The expansion parameter is α/π ≈ 2.32×10⁻³, so each successive loop is suppressed by ~430×; this is why perturbation theory in QED converges so well and why the ten-digit agreement is possible. By contrast the muon, being ~207 times heavier, has enhanced sensitivity to hadronic and electroweak loops — which is why the muon, not the electron, currently probes new-physics scales most sensitively (Level A; src: [D21-B66], [D21-B67]).

The significance of the 1946–55 period is that QED was transformed from a divergent formalism into a *predictive* theory: a finite number of measured parameters (electron mass, charge, and wavefunction normalization) absorbed all ultraviolet divergences, and every other quantity became a parameter-free prediction. Renormalization — the systematic subtraction of divergences into redefined parameters — was thereby established as the central technique of relativistic quantum theory, a status it retains to this day (Level A; src: [D21-B70], [D21-B74]).

## 2.5 Gauge theories and electroweak unification (1954–1973)

### 2.5.1 Yang–Mills theory and the quantization problem

Chen-Ning Yang and Robert Mills's 1954 paper "Conservation of Isotopic Spin and Isotopic Gauge Invariance" generalized the local U(1) gauge symmetry of electromagnetism to non-Abelian groups — in their case SU(2) isospin — introducing gauge fields A_μ^a that transform inhomogeneously and couple to matter through the covariant derivative D_μ = ∂_μ − igA_μ^a T^a (Level A; src: Yang–Mills 1954 [D21-B26]). The non-Abelian field strength F_μν^a = ∂_μA_ν^a − ∂_νA_μ^a + gf^{abc}A_μ^bA_ν^c contains a cubic and a quartic self-interaction term — the gauge bosons carry charge and interact with each other, unlike photons (Level A; src: [D21-B26], [D21-B74]). The paper was initially received as a formal curiosity: it predicted massless gauge bosons (unphysical for the short-range weak force), its quantization was obstructed by the gauge redundancy, and it was published without diagrams or detailed calculations (Level A for the reception; src: Kragh [D21-B86], Schweber-adjacent histories [D21-B87]).

The quantization problem was solved in stages. Ludvig Faddeev and Victor Popov's 1967 paper introduced the now-standard path-integral gauge-fixing procedure: insert a gauge-fixing delta function into the functional integral and exponentiate the resulting Faddeev–Popov determinant, which generates ghost fields — anticommuting scalar fields that circulate in loops to enforce the gauge constraint at the quantum level (Level A; src: Faddeev–Popov 1967 [D21-B27]). Independently, Becchi, Rouet, and Stora (1974–76) discovered a nilpotent fermionic symmetry — BRST symmetry — under which the gauge-fixed action is invariant, and Kugo and Ojima (1979) showed that the physical state space is the BRST cohomology: states annihilated by the BRST charge modulo BRST-exact states, automatically excising ghosts and longitudinal gauge modes (Level A; src: Becchi–Rouet–Stora [D21-B28], Kugo–Ojima [D21-B29]). These structures are developed mathematically in Part 4 (§4.5, §4.3.4); historically they mark the moment Yang–Mills theory became a consistent quantum theory.

### 2.5.2 Spontaneous symmetry breaking: Nambu, Goldstone, Anderson–Higgs

A second obstruction — massless gauge bosons — was removed by the discovery that gauge symmetries can be *spontaneously broken*. Yoichiro Nambu, working by analogy with BCS superconductivity [D21-B18], showed in 1960–61 that a vacuum expectation value of a fermion bilinear could break a global symmetry dynamically — the Nambu–Jona-Lasinio model — and conjectured the general phenomenon of spontaneous symmetry breaking (Level A; src: Nambu 1960/1961 [D21-B20]). Jeffrey Goldstone's 1961 paper and the 1962 Goldstone–Salam–Weinberg theorem established the rigorous result: spontaneous breaking of a *continuous global* symmetry necessarily produces massless scalar excitations — Nambu–Goldstone bosons — one per broken generator (Level A; src: Goldstone 1961 [D21-B21], Goldstone–Salam–Weinberg 1962 [D21-B21]).

For *local* (gauge) symmetries the theorem's conclusion is evaded, and the mechanism that resolves the evasion had three near-simultaneous discoveries. Philip Anderson's 1963–64 analysis of superconductivity showed that the would-be Goldstone mode of a broken U(1) gauge symmetry is "eaten" by the photon, which thereby acquires a mass — the Anderson–Higgs mechanism in its condensed-matter origin (Level A; src: Anderson 1963/1964 [D21-B19]). Peter Higgs's 1963–64 papers gave the relativistic field-theoretic version: a complex scalar field with a symmetry-breaking potential (the "Mexican hat") gives mass to the gauge boson while the would-be Goldstone mode becomes its longitudinal polarization (Level A; src: Higgs 1963/1964 [D21-B22]). (François Englert and Robert Brout published an equivalent mechanism in 1964; the naming convention adopted by the community credits Anderson, Brout–Englert, and Higgs in different proportions across sources — a historical point taken up in §2.10.)

### 2.5.3 The electroweak synthesis: Glashow, Weinberg, Salam

The pieces assembled into the electroweak theory in 1961–68. Sheldon Glashow's 1961 "Partial Symmetries of Weak Interactions" proposed an SU(2)_L × U(1)_Y gauge structure unifying weak and electromagnetic interactions through a mixing angle θ_W — though the model was nonrenormalizable as written because the gauge bosons and fermions were massless (Level A; src: Glashow 1961 [D21-B23]). Steven Weinberg's 1967 "A Model of Leptons" and Abdus Salam's 1968 contribution inserted the Higgs mechanism into Glashow's structure, generating masses for the W± and Z bosons and a neutral photon while leaving the photon massless (Level A; src: Weinberg 1967 [D21-B24], Salam 1968 [D21-B25]). The model predicted the W and Z masses, the weak mixing angle, and neutral-current interactions — all subsequently confirmed (Level A; src: [D21-B24], [D21-B67]).

### 2.5.4 Renormalizability proven: 't Hooft–Veltman, dimensional regularization, MS

The decisive question — is the spontaneously broken gauge theory renormalizable? — was answered affirmatively by Gerard 't Hooft and Martinus Veltman in 1971–72 (Level A; src: 't Hooft 1971 [D21-B33], 't Hooft–Veltman 1972 [D21-B33]). Their proof showed that the Slavnov–Taylor identities [D21-B30] — the non-Abelian generalization of the Ward identity, constraining the gauge-boson self-interactions — guarantee cancellation of all gauge-dependent divergences order by order, so that the same finite set of counterterms renormalizes the theory despite the vector-boson masses (Level A; src: [D21-B33], [D21-B70]). The proof introduced 't Hooft–Veltman dimensional regularization: continue loop integrals to d = 4 − ε dimensions where they converge, expand in 1/ε, and renormalize — preserving gauge invariance and Lorentz covariance simultaneously, unlike Pauli–Villars or momentum cutoffs (Level A; src: 't Hooft–Veltman 1972 [D21-B33]). 't Hooft's 1973 paper defined the minimal-subtraction (MS) scheme and showed its compatibility with the renormalization group; the modified scheme MSbar [D21-B35], which subtracts the accompanying γ_E − ln(4π) constants, became the standard for high-precision perturbative QCD and electroweak calculations (Level A; src: 't Hooft 1973 [D21-B34], Bardeen–Buras–Duke–Muta 1978 [D21-B35]).

**Figure 2.2 (schematic, described):** A two-panel figure illustrating the renormalizability transition of 1971–73. Left panel: a stylized "divergence web" for a generic nonrenormalizable Lagrangian — an infinite ladder of counterterms labeled by operator dimension d > 4, visually conveying why such theories lose predictivity. Right panel: the electroweak/Yang–Mills Lagrangian with d ≤ 4 operators only, with annotations showing the Ward/Slavnov–Taylor identity cancellations among the W self-energy, vertex, and ghost loops at one loop. The figure's purpose is to display *why* gauge symmetry is the renormalizability mechanism: the identities are not a calculational convenience but the algebraic reason the divergence structure closes on a finite operator basis.

The electroweak era closed with the neutral-current discoveries of 1973 (Gargamelle) and the W/Z discoveries at CERN and Fermilab in 1983 — direct confirmation of the massive gauge bosons predicted two decades earlier (Level A; src: [D21-B67]). The subsequent precision program — LEP/SLC electroweak fits constraining the Higgs mass before its discovery — is treated with the other experimental foundations in Part 8.

## 2.6 QCD and asymptotic freedom (1973–present)

### 2.6.1 Scaling, the parton model, and the deep-inelastic surprise

The strong-interaction side of QFT was transformed by deep-inelastic scattering (DIS). The SLAC–MIT experiments of the late 1960s, epitomized by Breidenbach et al.'s 1969 observation of large-angle, nearly pointlike electron–proton scattering, revealed that nucleons contain hard, quasi-free constituents — "partons" in Feynman and Bjorken's language (Level A; src: Breidenbach et al. 1969 [D21-B64]; Bjorken 1969 [D21-B37]). Bjorken's 1969 "asymptotic sum rules" had predicted that in the Bjorken limit (Q² → ∞ at fixed Bjorken x = Q²/2Mν) structure functions would approach scaling limits; Callan and Gross's 1969 result — that the longitudinal structure function vanishes — was consistent with spin-½ constituents (Level A; src: Bjorken 1969 [D21-B37], Callan–Gross 1969 [D21-B37]).

### 2.6.2 Asymptotic freedom

The field-theoretic explanation arrived in 1973 from two independent computations of the one-loop beta function in non-Abelian gauge theory. David Gross and Frank Wilczek and, independently, David Politzer, computed β(g) for Yang–Mills theory and found it *negative* at weak coupling — the coupling decreases at short distances (asymptotic freedom) — in striking contrast to QED where β(e) > 0 and the coupling grows at short distances (Level A; src: Gross–Wilczek 1973 [D21-B36], Politzer 1973 [D21-B36]). The sign difference has a physical reading: non-Abelian gauge bosons carry charge and their loops produce antiscreening, overwhelming the screening of matter loops for few flavors; with n_f < 11 flavors of Dirac fermions the net coefficient is negative (Level A; src: [D21-B36], [D21-B74]). Asymptotic freedom made perturbative QCD viable at high energies — explaining the approximate scaling seen at SLAC as a *logarithmic violation* rather than an exact symmetry, quantified by the Dokshitzer–Gribov–Lipatov–Altarelli–Parisi evolution equations (survey; phenomenology → D22) (Level A; src: [D21-B74]).

### 2.6.3 Confinement, jets, and lattice gauge theory

At long distances QCD becomes strongly coupled and the theory confines: colored quarks and gluons never appear as asymptotic states; only color-singlet hadrons do (Level A for the phenomenon; Level C for a proof — see §1.6 open problems; src: [D21-B67], [D21-B91]). Kenneth Wilson's 1974 lattice gauge theory — discretizing spacetime on a Euclidean hypercubic lattice and defining the theory nonperturbatively by the lattice path integral — provided both a practical computational tool and a candidate nonperturbative *definition* of QCD, exhibiting confinement via an area law for Wilson loops in the strong-coupling limit (Level A; src: Wilson 1974, surveyed in [D21-B39], [D21-B91]).

The experimental signature of gluons arrived at PETRA (DESY) in 1979 and was confirmed at LEP: three-jet events in e⁺e⁻ annihilation — the third jet being gluon bremsstrahlung — and the measurement of the gluon spin and color factors established QCD as the theory of the strong interaction (Level A; src: [D21-B67]).

### 2.6.4 Finite-temperature QCD

QCD at nonzero temperature — the quark-gluon plasma — is a finite-temperature field theory problem whose formulation (imaginary-time/Matsubara formalism) and lattice results are treated in Part 10; historically, the 1980s–2000s lattice program established the deconfinement transition at T_c ≈ 150–160 MeV and mapped much of the zero-density phase diagram (Level A for the transition's existence; Level C for detailed structure, src: [D21-B91]).

**Worked example 2.2 — the sign of asymptotic freedom and a scale check.** The one-loop QCD beta function in MSbar is β(g) = −g³/(16π²)·(11 − 2n_f/3)·[1+O(g²)] (Level A; src: Gross–Wilczek/Politzer [D21-B36], [D21-B74]). For n_f = 6 (all quark flavors active at high energy), the coefficient is 11 − 4 = 7 > 0, so β(g) < 0: the coupling *decreases* as energy increases — asymptotic freedom. The corresponding running coupling in terms of α_s = g²/4π is α_s(μ) ≈ 4π/[β₀ ln(μ²/Λ²_QCD)] with β₀ = 11 − 2n_f/3 (Level A; src: [D21-B74]). Taking Λ_QCD ≈ 200–300 MeV (Level A; src: [D21-B67]) and μ = M_Z ≈ 91.2 GeV: ln(μ²/Λ²) ≈ ln((91.2/0.25)²) ≈ ln(1.33×10⁵) ≈ 11.8, giving α_s(M_Z) ≈ 4π/(7×11.8) ≈ 0.152 — same order as the measured value α_s(M_Z) ≈ 0.118, with the residual discrepancy reflecting higher-loop terms and the crude one-loop formula (Level A for measured value; Level B for this rough evaluation). **Unit check:** μ, Λ_QCD, M_Z are all energies; the ratio inside the log is dimensionless; α_s is dimensionless. The formula shows why perturbation theory works at the Z pole (α_s/π ≈ 0.04) and fails at nuclear scales (α_s ~ 1). By contrast, QED's beta function β(e) = e³/(12π²) + ... has the *opposite* sign — the physical difference between Abelian and non-Abelian gauge structure made quantitative (Level A; src: [D21-B74]).

## 2.7 Renormalization group, EFT, and OPE (1960s–1990s)

### 2.7.1 Scaling theory to the Wilsonian RG

The renormalization group in its modern form grew out of two traditions. In statistical mechanics, Leo Kadanoff's 1966–67 block-spin scaling arguments and Kenneth Wilson's 1971–75 exact renormalization-group formulation showed that critical phenomena are organized by RG fixed points: coarse-graining generates a flow in coupling space, and systems sharing a fixed point share critical exponents — explaining universality across fluids, magnets, and lattice models (Level A; src: Kadanoff [D21-B38], Wilson 1971/1975 [D21-B39]; review Wilson–Kogut 1974 [D21-B40]). In relativistic QFT, the Callan–Symanzik equation (1970) and the Gell-Mann–Low formula had already hinted that physical quantities are invariant under a change of renormalization scale μ — the modern statement of RG invariance (Level A; src: Callan–Symanzik 1970 [D21-B41], Gell-Mann–Low 1951 [D21-B17]).

### 2.7.2 The Wilsonian program and effective field theory

Wilson's key conceptual move was to invert the logic: rather than starting from a bare Lagrangian at infinite energy and removing divergences, one starts from an effective action at a finite cutoff Λ and *integrates out* high-energy modes, generating a flow of effective couplings toward the infrared. Fixed points of this flow organize all possible long-distance behaviors — this is the modern understanding of why the renormalization group is "the deepest idea in theoretical physics" (Wilson's own phrasing, widely quoted) (Level A for the program; src: Wilson 1975 [D21-B39], Cardy [D21-B81]). The ε-expansion of Wilson–Kogut 1974 turned this into a quantitative tool for computing critical exponents as expansions around four dimensions (Level A; src: [D21-B40]).

Sidney Coleman and Erick Weinberg's 1973 analysis of radiative corrections to the effective potential showed that loop effects — not just tree-level parameters — can drive spontaneous symmetry breaking, as in the possibility of radiatively induced breaking in massless scalar theories (Level A; src: Coleman–Weinberg 1973 [D21-B41]). Steven Weinberg's 1979 "Phenomenological Lagrangians" crystallized the *effective field theory* (EFT) program: write down all operators consistent with the symmetries, organized by dimension, suppressed by powers of a heavy scale; low-energy physics depends only on a finite number of couplings regardless of the unknown UV completion (Level A; src: Weinberg 1979 [D21-B42]). This is now the dominant organizing principle of precision physics — chiral perturbation theory for QCD at low energy, HQET/NRQCD for heavy quarks, SMEFT for physics beyond the Standard Model (Level A; src: [D21-B42], [D21-B74]).

### 2.7.3 Operator product expansion, factorization, dispersion

Kenneth Wilson's 1969 "Non-Lagrangian Models of Current Algebra" introduced the operator product expansion: the product of two local operators at nearly coincident points expands as a sum over local operators with c-number coefficients singular in the separation — φ(x)φ(0) ~ Σ_n C_n(x) O_n(0) — providing the field-theoretic foundation for current algebra and the quark model (Level A; src: Wilson 1969 [D21-B43]). The light-cone expansion (infinite-momentum-frame limit) relates OPE coefficients to measurable structure functions in deep-inelastic scattering, and factorization theorems separate universal long-distance physics (parton distributions) from process-dependent short-distance hard parts — the formal basis of perturbative QCD predictions (Level A; src: [D21-B74], Collins review [D21-B93]). Dispersion relations, deriving from analyticity and unitarity of amplitudes, express observables as integrals over spectral functions — the basis of sum rules (Gerasimov–Drell–Hearn, Baldin) and of the hadronic vacuum polarization contribution to (g−2)_μ (Level A; src: [D21-B74], [D21-B93]).

**Worked example 2.3 — running of the fine-structure constant.** The one-loop QED beta function gives α(μ)⁻¹ ≈ α(m_e)⁻¹ − (2/3π)Σ_f Q_f² ln(μ/m_f) — the coupling *increases* with energy. From α⁻¹(0) = 137.035999084 at low energy, the contributions of e, μ, τ, and quarks shift the value at the Z pole to α⁻¹(M_Z) ≈ 128.9 — i.e., α(M_Z) ≈ 1/128.9 (Level A; src: [D21-B67], [D21-B74]). **Unit check:** all quantities are dimensionless; the logarithms involve ratios of masses/energies, hence dimensionless. The physical point: precision electroweak predictions at M_Z must use the *running* α, not the static value — a direct experimental confirmation that vacuum polarization (the same effect that contributes to the Lamb shift) modifies the effective charge with scale. The sign of the shift — α grows with μ in QED — is opposite to QCD's antiscreening, the Abelian/non-Abelian contrast again made quantitative (Level A; src: [D21-B74]).

## 2.8 Anomalies and topology (1969–present)

### 2.8.1 The axial anomaly

Julian Adler's 1969 calculation of the axial-vector vertex in spinor electrodynamics and John Bell and Roman Jackiw's independent 1969 analysis of π⁰ → γγ revealed a phenomenon without classical precedent: a classical symmetry — chiral invariance — broken not by the vacuum but by the *measure* of the quantum functional integral (Level A; src: Adler 1969 [D21-B32], Bell–Jackiw 1969 [D21-B32]). The axial current is not conserved: ∂_μj^μ_5 = (e²/16π²)ε^{μνρσ}F_μνF_ρσ (the ABJ anomaly), and the decay rate of π⁰ → γγ — famously predicted by Steinberger, then by Schwinger, then decisively by Bell–Jackiw — is fixed entirely by the anomaly (Level A; src: [D21-B32]). Adler and Bardeen's theorem showed the anomaly is one-loop exact — it receives no higher-order corrections — which is why it is so robust a prediction (Level A; src: Adler–Bardeen 1969 [D21-B44]). The modern understanding connects the anomaly to the index theorem: the number of fermion zero modes in an instanton background equals the topological charge, and the anomalous nonconservation of chiral charge in instanton transitions is the Atiyah–Singer index theorem in physics language (Level A; src: [D21-B32], [D21-B70]).

### 2.8.2 Instantons and the theta vacuum

In 1975 Belavin, Polyakov, Schwartz, and Tyupkin found the self-dual Euclidean solutions of Yang–Mills theory — BPST instantons — localized in Euclidean time with finite action and integer topological charge (Level A; src: Belavin–Polyakov–Schwartz–Tyupkin 1975 [D21-B47]; the 2D analogue, Belavin–Polyakov 1975 [D21-B54]). Gerard 't Hooft's 1976 computation of the quantum effects of the pseudoparticle showed that instantons generate effective vertices violating the axial U(1) symmetry, resolving the old U(1) problem through the Callan–Dash–Harish-Chandra analysis of the θ-vacuum — the true vacuum is a superposition of topological sectors labeled by θ (Level A; src: 't Hooft 1976 [D21-B45], Callan–Dash–Harish-Chandra 1977 [D21-B46]). The θ-term (θ/32π²)F_μνF̃^{μν} violates CP unless θ = 0; the empirical bound θ ≲ 10⁻¹⁰ — the strong-CP problem — is a field-theoretic puzzle whose proposed solutions (axion) have their phenomenology in D22 (Level A for the bound's existence; Level C for proposed resolutions, src: [D21-B46], [D21-B67]).

### 2.8.3 Solitons, monopoles, vortices, dyons

The same topology that produces instantons produces static topological defects. 't Hooft and Polyakov's 1974 discovery that 't Hooft–Polyakov monopoles arise as classical solutions of spontaneously broken non-Abelian gauge theories — magnetic charges quantized by topology — gave the first field-theoretic realization of Dirac's 1931 magnetic-charge quantization condition [D21-B53] (Level A; src: 't Hooft–Polyakov 1974 [D21-B48]). Julia and Zee's 1975 dyons carried both electric and magnetic charge (Level A; src: Julia–Zee 1975 [D21-B49]). Bogomolny's 1976 bound — topological charge bounds the energy from below, saturated by self-dual solutions — is the prototype of BPS analysis (Level A; src: Bogomolny 1976 [D21-B50]). Nielsen and Olesen's 1973 vortex solutions of the Abelian Higgs model are the field-theoretic antecedents of superconducting flux tubes and cosmic strings (Level A; src: Nielsen–Olesen 1973 [D21-B51]). Gribov's 1977–78 discovery that gauge fixing does not uniquely specify the gauge orbit — the Gribov ambiguity — revealed a nonperturbative subtlety in the very foundation of gauge quantization (Level A; src: Gribov 1977 [D21-B52]). These topics are developed in Part 6 and Part 10 of this treatise.

## 2.9 Modern synthesis and frontiers (1990s–present)

The post-1990 development of QFT is characterized by the maturation of three programs established earlier: effective field theory, lattice gauge theory, and nonperturbative/structural methods.

**Effective field theory as the default framework.** Weinberg's 1979 program (§2.7.2) became the organizing principle of precision physics: chiral perturbation theory (Weinberg, Gasser–Leutwyler) describes low-energy QCD with pions as the only explicit degrees of freedom; heavy-quark effective theory and NRQCD describe heavy-flavor physics by expanding in 1/m_Q; the Standard Model Effective Field Theory parameterizes all possible beyond-Standard-Model effects as a tower of higher-dimensional operators (Level A; src: [D21-B42], [D21-B74]). The EFT logic — separate scales, write all allowed operators, fit couplings to data — is now so dominant that essentially every precision prediction in particle and nuclear physics is an EFT calculation (Level A; src: [D21-B42]).

**Lattice QCD as precision nonperturbative physics.** The lattice program matured from proof-of-concept to precision tool: hadron spectra, decay constants, and matrix elements are computed at the percent level and below by MILC, BMW, ETM, and PACS-CS collaborations; finite-temperature QCD established the crossover deconfinement transition; and the lattice determination of the hadronic vacuum polarization is now competitive with — and in some channels in tension with — dispersive determinations, feeding the muon g−2 puzzle (Level A for results; Level C for tensions, src: [D21-B91], [D21-B95]).

**Two-dimensional and integrable QFT, and resurgence.** In two dimensions, the discovery of infinite-dimensional conformal symmetry — the BPZ equations of Belavin–Polyakov–Zamolodchikov (1984) and the minimal models — provided exactly solvable CFTs with finite operator content; the Knizhnik–Zamolodchikov WZW construction (1984) generated current-algebra CFTs; Zamolodchikov's c-theorem (1986) proved RG irreversibility in 2D (Level A; src: Belavin–Polyakov–Zamolodchikov [D21-B56], Knizhnik–Zamolodchikov [D21-B57], Zamolodchikov [D21-B58]). Integrable 2D field theories (sine-Gordon/Thirring equivalence, Gross–Neveu, NJL) admit exact S-matrices and form factors, serving as laboratories for nonperturbative concepts (survey; deeper treatment → D47) (Level A; src: [D21-B82], [D21-B83]). Resurgence and transseries methods — the systematic reconstruction of nonperturbative physics from the asymptotic structure of perturbation theory — connect to instanton sectors and renormalons (survey; → D47) (Level C/D for current frontier status, src: [D21-B55], [D21-B95]).

**Precision tensions.** The frontier as of the 2026-11-24 cutoff includes the muon anomalous magnetic moment discrepancy (BNL 2006 + Fermilab 2021 average vs. Standard-Model prediction, ~3–4σ depending on the HVP input — lattice vs. dispersive), the W-boson mass measurements at CDF II and LHC, and lattice-vs-dispersive tensions in hadronic vacuum polarization — all field-theoretic precision tests whose resolution may require new physics or new theoretical techniques (Level A for measurements; Level C/D for interpretations, src: [D21-B66], [D21-B95]).

## 2.10 Historical controversies and misattributions

The history of QFT is unusually rich in priority disputes and retrospective myth-making, several of which matter for how the discipline understands itself.

**The QED priority question.** Tomonaga's covariant formulation was completed in Japan during the war and published in *Progress of Theoretical Physics* (1946–48), essentially unknown in the West until after the war; Schwinger's operator papers, Feynman's path integrals, and Dyson's unifying series appeared in the US in 1948–49. Dyson's 1949 paper explicitly acknowledged all three and showed their equivalence, and the 1965 Nobel Prize went to Feynman, Schwinger, and Tomonaga — the only case in physics where the prize recognized simultaneous independent discovery. The controversy persists in the literature over relative credit: Tomonaga's isolation meant his contributions were invisible for years; Schwinger's formalism was notoriously difficult; Feynman's diagrams were initially viewed as heuristic rather than rigorous (Level A for the facts; Level C for contested credit assessments, src: Schweber [D21-B87], Kragh [D21-B86]).

**Yang–Mills "lost" work.** The 1954 paper was for years a formal exercise with no physical application; its physical relevance awaited the electroweak theory and QCD. The community's initial reception — including Pauli's famous objection that massless non-Abelian bosons were unphysical — illustrates how symmetry principles can precede phenomenological motivation (Level A for the reception; src: Kragh [D21-B86]).

**Spontaneous symmetry breaking attribution.** Nambu's 1960 superconductivity analogy, Goldstone's 1961 theorem, Anderson's 1963 mechanism, Brout–Englert's 1964 paper, and Higgs's 1964 paper all contributed; the naming "Higgs mechanism" is a historical accident of the 1976 Nobel Prize, which went to 't Hooft and Veltman for renormalizability while the mechanism itself — arguably the deeper conceptual advance — was recognized only in 2013 with the Higgs boson discovery prize. The attribution debates are documented in the physics-history literature (Level A for the publication facts; Level C for interpretive judgments, src: [D21-B86], [D21-B87]).

**Misconceptions that persist.** Three deserve explicit correction. (i) *Renormalization is not "sweeping infinities under the rug":* the procedure is a precise, finite redefinition of parameters fixed by experiment; the divergences are artifacts of extrapolating a low-energy theory to arbitrarily high momenta, and renormalization is the systematic bookkeeping that makes the low-energy predictions finite and unique (Level A; src: [D21-B70], [D21-B74]). (ii) *The Higgs mechanism does not "give mass from nothing":* it converts the vacuum's symmetry-breaking structure into gauge-boson and fermion masses through gauge-invariant couplings to the condensate; the energy for mass comes from the vacuum expectation value, which itself costs energy (Level A; src: [D21-B22], [D21-B74]). (iii) *Asymptotic freedom is not "QED-like":* it is the opposite sign of running, a direct consequence of non-Abelian gauge-boson self-interaction — the distinction is physical, not semantic (Level A; src: [D21-B36]).

**Figure 2.3 (schematic, described):** A "priority and convergence" diagram for 1946–1976: four horizontal lanes (Tomonaga in Japan; Schwinger at Harvard; Feynman at Cornell; Dyson at IAS) converging at the 1949 Dyson unification node, then a second convergence at 1971–73 where Yang–Mills quantization (Faddeev–Popov, BRST), spontaneous symmetry breaking (Nambu→Goldstone→Anderson–Higgs), and renormalizability proof ('t Hooft–Veltman) merge into the Standard Model. The figure's purpose is to display QFT's characteristic historical pattern: independent rediscovery followed by unification, rather than linear accumulation.

*(End of Part 2. Part 3 begins below.)*

---

# PART 3 — FUNDAMENTAL CONCEPTS & TERMINOLOGY

*(Part 3 spans §§3.1–3.10, ~7,000 words total. This installment covers §§3.1–3.3 — ontology, states/Fock space, and interactions/couplings — in compressed form (~2,700 words); §§3.4–3.10 continue in Installment 3, with mathematical depth deferred to Part 4 where formal apparatus is developed.)*

## 3.1 Ontology of fields and particles

### 3.1.1 The field as fundamental degree of freedom

In QFT the field φ(x), ψ(x), A_μ(x) is the primitive object: a quantity assigned to every point of spacetime, transforming under Lorentz and internal symmetries, obeying equations of motion derived from a Lagrangian density. The particle is derivative: it appears as a stable or metastable excitation of the field, created and annihilated by the dynamics, and identified operationally through the poles of the field's propagator or the asymptotic in/out states of scattering theory (Level A; src: Peskin–Schroeder [D21-B73], Weinberg QTF I [D21-B74]). This reverses the Newtonian ontology — particles as permanent individuals — and replaces it with a *field ontology* in which what persists is the field and its symmetry structure, while particles are transient excitations whose identity is fixed by quantum numbers (mass, charge, spin) rather than by worldlines (Level A for the formalism; Level C for the philosophical weight of the reversal, src: [D21-B74], corpus D25).

### 3.1.2 The vacuum as nontrivial state

The vacuum |Ω⟩ is the lowest-energy eigenstate of the full interacting Hamiltonian — not the free-field vacuum |0⟩, which is only its perturbative approximation. The interacting vacuum contains condensates ⟨φ⟩ ≠ 0, vacuum expectation values of composite operators, and a nonzero energy density whose absolute value is the cosmological-constant problem of §1.6; it fluctuates — virtual particle–antiparticle pairs and field modes are present even in the absence of external sources — and these fluctuations are directly observable in the Lamb shift, Casimir effect, and hadronic vacuum polarization (Level A for structure and observability; Level C for the absolute-energy puzzle, src: [D21-B74], corpus D15). Zero-point energy — the ℏω/2 per mode — is formally divergent and is handled by normal ordering in perturbation theory, but its physical reality is demonstrated by the Casimir effect and by the cosmological constant's observed smallness (Level A; src: [D21-B74], [D21-B46]).

### 3.1.3 Locality, causality, cluster decomposition

Three structural principles define what counts as a QFT at all. **Locality**: interactions are pointlike in spacetime — the Lagrangian contains only fields and their derivatives at the same point — which is what makes the S-matrix computable from local vertices. **Causality**: observables at spacelike separation commute — [O(x), O(y)] = 0 for (x−y)² < 0 — ensuring no signal propagates faster than light; in the path integral this is the statement that the action is real for timelike separations. **Cluster decomposition**: distant experiments yield uncorrelated results — the S-matrix factorizes into a product of cluster amplitudes — which follows from locality and is what makes scattering experiments interpretable at all (Level A; src: Weinberg QTF I [D21-B74]). These are not aesthetic preferences; they are the axioms (Wightman/OS axioms, survey level → §3.5.4) from which the particle interpretation is derived (Level A; src: [D21-B74]).

### 3.1.4 Classical vs quantum fields; equations of motion

Classical field theory treats φ(x) as a c-number function obeying the Euler–Lagrange equations; QFT promotes the field to an operator (canonical quantization) or an integration variable in a functional integral (path-integral quantization) subject to commutation or anticommutation relations. The classical field equations survive as operator equations of motion — the Heisenberg equations — but their solutions are operators, not numbers; the classical limit is recovered when field fluctuations are negligible (large occupation numbers, or ℏ → 0 in the appropriate sense) (Level A; src: Greiner–Reinhardt [D21-B72], Peskin–Schroeder [D21-B73]). The distinction matters because the quantum field's *commutators* — not its values — are the fundamental objects: [φ(x), π(y)] = iδ³(x−y) at equal times for bosons, and the analogous anticommutator for fermions, encode the statistics and the uncertainty principle simultaneously (Level A; src: [D21-B72]).

## 3.2 States, Fock space, and excitations

### 3.2.1 Fock space construction

The quantum state space of a free field is a Fock space: a direct sum over sectors of definite particle number, built by acting with creation operators a†_**p** on the vacuum. For a real scalar field, [a_**p**, a†_**p'**] = δ³(**p**−**p'**) and the one-particle state |**p**⟩ = a†_**p**|0⟩ has energy E_**p** = √(**p**² + m²) (in ℏ = c = 1 units); n-particle states are symmetrized products for bosons and antisymmetrized for fermions (Level A; src: Peskin–Schroeder [D21-B73], Greiner–Reinhardt [D21-B72]). The Fock-space construction is exact only for free fields; in interacting theories the physical Hilbert space is unitarily equivalent to the free Fock space only asymptotically — the LSZ formalism (§3.2.2) makes this precise (Level A; src: [D21-B73]).

**Figure 3.1 (schematic, described):** A ladder diagram of Fock space for a free scalar field: the vacuum |0⟩ at the bottom, single-particle states |**p**₁⟩, |**p**₂⟩, ... at the first level, two-particle states at the second, with creation operators a†_**p** shown as upward arrows and annihilation operators a_**p** as downward arrows. Side annotations mark the energy spacing E_**p** = √(p²+m²) and indicate that for fermions the ladder is Pauli-limited (each mode occupied at most once) while for bosons it is unlimited. The figure's purpose is to display how "particles" emerge from a field: they are quanta of field modes, not separate entities.

### 3.2.2 Asymptotic states and the LSZ reduction

The LSZ reduction formula connects the abstract Fock-space states to measurable S-matrix elements: amputate the external propagator legs of a Green's function and the result is the on-shell scattering amplitude — this is how "in" and "out" states, defined at t → ∓∞ where interactions are negligible, are related to the interacting theory's correlation functions (Level A; src: Peskin–Schroeder [D21-B73], [D21-B74]). The formula is the precise statement that particles are *asymptotic* excitations: they are well-defined only in the remote past and future, while at finite times the fundamental objects are fields (Level A; src: [D21-B73]).

### 3.2.3 Statistics, identical particles, antiparticles

Bosonic fields obey commutation relations and produce symmetric many-body states — unlimited occupation per mode; fermionic fields obey anticommutation relations, produce antisymmetric states, and obey the Pauli exclusion principle — at most one particle per mode. This is the spin-statistics theorem: integer-spin fields are bosons, half-integer-spin fields are fermions, and the connection is enforced by relativistic causality (microcausality) — a theorem whose proof requires the full QFT apparatus (Level A; src: Greiner–Reinhardt [D21-B72], Weinberg QTF I [D21-B74]). Antiparticles appear automatically: the negative-frequency modes of a relativistic field, which in classical theory would be discarded, become creation operators for antiparticles in the quantized theory — the modern version of Dirac's hole theory (§2.2.4) (Level A; src: [D21-B74]).

### 3.2.4 Vacuum persistence, S-matrix, unstable particles

The S-matrix element ⟨out|in⟩ = ⟨0|T exp(i∫L_int)|0⟩ connects asymptotic states; its poles at complex energies s = m² − i mΓ correspond to unstable particles — resonances with finite lifetime τ = ℏ/Γ — while stable particles correspond to poles on the real axis (Level A; src: Peskin–Schroeder [D21-B73]). The optical theorem — Im M = Σ_f |M|²/2 — follows from unitarity of the S-matrix and connects the forward amplitude to the total cross section; it is the field-theoretic statement of probability conservation and the basis of dispersion relations (§2.7.3) (Level A; src: [D21-B74]).

## 3.3 Interactions and couplings

### 3.3.1 Coupling constants and natural units

Interactions are specified by coupling constants — dimensionless in four dimensions for renormalizable theories (e, g_s, g, λ) or dimensionful for nonrenormalizable ones (Fermi's G_F ≈ 1.166×10⁻⁵ GeV⁻²). In natural units ℏ = c = 1 all quantities carry mass dimension; restoring SI units at the end of a calculation is a dimensional-analysis check, not an afterthought (Level A; src: Peskin–Schroeder [D21-B73]). The coupling's *dimension* controls its RG relevance: dimensionless couplings are marginal (logarithmic running), positive-mass-dimension couplings are relevant (grow in the IR), negative-mass-dimension couplings are irrelevant (decouple in the IR) — the EFT power-counting rule (Level A; src: Weinberg 1979 [D21-B42]).

### 3.3.2 Interaction terms and normal ordering

The interaction Lagrangian contains local monomials of fields — φ⁴, ψ̄γ^μψ A_μ, ψ̄ψφ — with coefficients fixed by symmetry and measured by experiment. Normal ordering — the prescription that moves all annihilation operators to the right — removes the (infinite) vacuum expectation value of composite operators and is the perturbative implementation of "the vacuum contains no particles"; it is a calculational device whose physical content is scheme-dependent and ultimately absorbed into renormalized parameters (Level A; src: Peskin–Schroeder [D21-B73], Greiner–Reinhardt [D21-B72]). Composite operators — products of fields at the same point — require renormalization beyond that of the elementary fields, a subtlety central to the OPE (§2.7.3) (Level A; src: [D21-B43]).

### 3.3.3 Types of interactions

The taxonomy of interactions follows the field content: **self-interactions** (φ⁴, λφ⁴/4!, the simplest interacting scalar theory, trivial in 4D but a model laboratory); **Yukawa couplings** (g ψ̄ψφ, fermion–scalar, the mechanism of fermion mass generation in the Standard Model via the Higgs); **gauge couplings** (g ψ̄γ^μT^aψ A_μ^a + gauge-boson self-interactions); **four-fermion interactions** (Fermi theory — nonrenormalizable but the correct low-energy EFT of the weak force); and **topological terms** (θ-terms, Chern–Simons terms — total derivatives that nonetheless affect quantum physics through instantons and edge states) (Level A; src: [D21-B74], [D21-B59]).

### 3.3.4 Running couplings, screening, antiscreening, Landau poles, triviality

Couplings are not constants but scale-dependent functions g(μ) governed by beta functions β(g) = μ dg/dμ. In QED β(e) > 0 — the effective charge grows at short distances (screening by virtual e⁺e⁻ pairs); in QCD β(g) < 0 — antiscreening by gluon loops dominates — the coupling decreases at short distances and grows at long distances, driving confinement (Level A; src: [D21-B36], [D21-B74]). A Landau pole — a scale where the running coupling diverges — appears in QED extrapolated to absurdly high energies (μ ~ 10²⁸⁶ GeV, far above the Planck scale, so physically harmless) and in φ⁴ theory signals triviality — the only consistent φ⁴ theory in 4D is the free theory, with the Higgs mass bounded by the cutoff scale (Level A for the formal statements; Level C for phenomenological implications, src: [D21-B74], [D21-B95]). The running-coupling framework is the quantitative content of the renormalization group developed in §2.7.

*(§§3.4–3.10 continue in Installment 3: symmetries and gauge structure, quantization frameworks, renormalization and RG, anomalies and topology, EFT and OPE, finite-temperature/nonperturbative methods, and the terminology misconception catalog — followed by Part 4 Part A.)*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        21 — Quantum Field Theory
CURRENT DOCUMENT ID:   PHYS-D21
CURRENT PART:          3 (fundamental concepts, through §3.3)
CURRENT CHAPTER:       Ch. 1–3 (Parts 1–3)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.7, Inst-01); Part 2 complete
                       (§§2.1–2.10: §2.1–2.3 Inst-01, §2.4–2.10 Inst-02);
                       Part 3 §§3.1–3.3 (ontology, states/Fock space,
                       interactions/couplings)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 §§3.4–3.10; Parts 4–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,482 this installment; cumulative 14,607 of 80,000 target (~18.3%)
SOURCES CONSULTED:     Tomonaga [B12]; Schwinger [B13]; Feynman [B14]; Dyson [B15];
                       Ward [B16,B31]; Gell-Mann–Low [B17]; Anderson [B19];
                       Nambu [B20]; Goldstone–Salam–Weinberg [B21]; Higgs [B22];
                       Glashow [B23]; Weinberg 1967 [B24]; Salam [B25];
                       Yang–Mills [B26]; Faddeev–Popov [B27]; BRST [B28];
                       Kugo–Ojima [B29]; Slavnov–Taylor [B30];
                       Adler/Bell–Jackiw/Adler–Bardeen [B32,B44];
                       't Hooft–Veltman [B33]; 't Hooft MS [B34]; MSbar [B35];
                       Gross–Wilczek/Politzer [B36]; Bjorken/Callan–Gross [B37];
                       Kadanoff [B38]; Wilson [B39,B43]; Wilson–Kogut [B40];
                       Callan–Symanzik/ Coleman–Weinberg [B41];
                       Weinberg 1979 EFT [B42]; BPZ [B56]; WZW [B57];
                       c-theorem [B58]; BPST [B47]; 't Hooft instantons [B45];
                       Callan–Dash–Harish-Chandra [B46]; 't Hooft–Polyakov [B48];
                       Julia–Zee [B49]; Bogomolny [B50]; Nielsen–Olesen [B51];
                       Gribov [B52]; Dirac monopole [B53];
                       Lamb–Retherford [B62]; Kusch–Foley [B63];
                       Breidenbach DIS [B64]; Higgs discovery [B65];
                       muon g-2 [B66]; PDG [B67]; lattice [B91];
                       textbooks Peskin–Schroeder [B73], Weinberg [B74],
                       Itzykson–Zuber [B70], Greiner–Reinhardt [B72];
                       histories Schweber [B87], Kragh [B86]
EQUATIONS DOCUMENTED:  Schwinger term a_e^(1)=α/(2π) with numbers;
                       QCD 1-loop beta function and α_s(M_Z) estimate;
                       running α(M_Z)≈1/128.9; Fermi constant G_F≈1.166e-5 GeV^-2
                       (stated); anomaly equation ∂_μj^μ_5=(e²/16π²)εF F̃ (verbal);
                       LSZ/optical theorem stated (verbal)
IMPORTANT CONCEPTS ESTABLISHED: Dyson-series unification of QED formulations;
                       Ward/Slavnov–Taylor identities as renormalizability mechanism;
                       Anderson–Higgs mechanism (mass via gauge symmetry breaking);
                       asymptotic freedom (β<0 non-Abelian) vs QED screening;
                       Wilsonian RG and EFT power counting; OPE/factorization;
                       axial anomaly and index theorem; instantons/theta vacuum;
                       topological defects (monopoles/vortices/BPS);
                       field ontology vs particle ontology; Fock space;
                       LSZ asymptotic states; spin-statistics; running couplings
FIGURES DOCUMENTED:    Figure 2.2 — renormalizability transition diagram (described);
                       Figure 2.3 — priority/convergence diagram 1946–1976 (described);
                       Figure 3.1 — Fock space ladder (described)
WORKED EXAMPLES:       Schwinger term α/(2π)=1.1614e-3 with α^-1=137.036 and
                       unit check; QCD beta function sign + α_s(M_Z)≈0.15 estimate
                       with Λ_QCD≈200–300 MeV; running α(M_Z)≈1/128.9
CROSS-REFERENCES CREATED: D20 (QM), D16 (relativity), D11–D12 (classical EM),
                       D07 (stat mech/critical phenomena), D22 (phenomenology),
                       D26–D30 (condensed matter), D33 (cosmology),
                       D42 (computation), D46/D47 (frontiers), D25 (foundations)
UNRESOLVED RESEARCH QUESTIONS: muon g−2 tension; W mass; lattice-vs-dispersive
                       HVP; strong-CP problem; Yang-Mills mass gap (deferred to
                       Parts 11–13); Gribov ambiguity implications (deferred to
                       Part 10)
KNOWN ERRORS REQUIRING REVIEW: none identified; bibliographic keys B44–B58 used
                       per plan/BIBLIOGRAPHY.md numbering
EXACT NEXT GENERATION TASK: Write PHYS-D21-Inst-03.md — complete Part 3
                       (§§3.4–3.10: symmetries and gauge structure; quantization
                       frameworks; renormalization and RG; anomalies and topology;
                       EFT and OPE; finite-temperature/nonperturbative; terminology
                       misconceptions) then begin Part 4 Part A (§§4.1–4.3 opening:
                       classical/Hamiltonian field theory, canonical/equal-time/
                       light-front quantization, path-integral foundations) per
                       TOC allocation (~7,000 words planned for Inst-03).
```
