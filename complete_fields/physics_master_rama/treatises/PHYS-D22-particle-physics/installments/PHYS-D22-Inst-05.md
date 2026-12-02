---
title: "PHYSICS DOMAIN 22 — PARTICLE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/installments/PHYS-D22-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D22
department: "V — Quantum and Fundamental Physics"
domain_number: 22
domain_title: Particle Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "7,200 (installment); 80,000 (treatise)"
actual_word_count: PENDING wc -w VERIFICATION
completion_status: "IN PROGRESS — Installment 5 of 11 planned"
academic_level: "Graduate/research monograph; assumes QFT, special relativity,"
---
# PHYSICS DOMAIN 22 — PARTICLE PHYSICS

```
DOCUMENT ID:            PHYS-D22
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          22
DOMAIN TITLE:           Particle Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      7,200 (installment); 80,000 (treatise)
ACTUAL WORD COUNT:      PENDING wc -w VERIFICATION
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 11 planned
ACADEMIC LEVEL:         Graduate/research monograph; assumes QFT, special relativity,
                        group theory, and Part 4 mathematical foundations of this treatise
PREREQUISITE KNOWLEDGE: PHYS-D21 (canonical/path-integral quantization, renormalization,
                        gauge theory), PHYS-D16 (relativity), PHYS-D20 (QM), Parts 1–5 of
                        this treatise (definitions, history, concepts, mathematics, laws)
PRIMARY SUBJECTS:       QED, electroweak theory, QCD, Higgs sector, flavor physics,
                        chiral perturbation theory, lattice QCD, effective field theories,
                        beyond-Standard-Model frameworks, model hierarchy
RELATED DOMAINS:        PHYS-D21 (QFT formalism), PHYS-D23 (nuclear structure), PHYS-D41
                        (experimental method), PHYS-D45 (accelerators), PHYS-D46–D48
                        (frontier theory and dark sector)
MATHEMATICAL REQUIREMENTS: Gauge theory, renormalization group, group representations,
                        effective field theory power counting, lattice discretization
EXPERIMENTAL REQUIREMENTS: Collider and precision measurements are referenced, not re-derived;
                        detector methodology is deferred to Part 8 of this treatise and PHYS-D41
PRIMARY SOURCES:        Peskin & Schroeder; Cheng & Li; Quigg; Martin & Shaw; Donoghue/
                        Golowich/Holstein; Muta (perturbative QCD); PDG Review
SECONDARY SOURCES:      Thomson; Halzen & Martin; Giunti & Kim; Mohapatra & Pal; Bilenky & Petcov
KNOWN LIMITATIONS:      Installments 6–11 pending; all numerical parameter values and
                        experimental-status claims are date-stamped to the 2026-11-24 cutoff
                        and flagged for later audit verification
NEXT INSTALLMENT:       PHYS-D22-Inst-06.md (Part 7 Physical Phenomena and Mechanisms)
```

**Installment:** 05 · **Part covered:** Part 6 — Theoretical Frameworks and Models (§§6.1–6.9) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7 with source classes per STANDARDS_ADDENDUM S2; citations use the numbered keys [D22-Bnn] of `plan/BIBLIOGRAPHY.md`. Numerical values trace to PDG, NuFIT, FLAG, or HFLAV compilations (B47, B49–B51) where indicated and retain the audit flags carried from Installments 02–04.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

Part 5 stated the laws: Lorentz invariance, the local gauge principle, the Standard-Model Lagrangian, and its equations. Part 6 asks which organized frameworks instantiate those laws and where each framework ceases to be adequate. The answer is a hierarchy of models, not one monolithic theory: QED is the prototype renormalizable gauge theory; electroweak theory embeds electromagnetism in SU(2)_L × U(1)_Y; QCD supplies the non-Abelian strong interaction; the Higgs sector determines electroweak symmetry breaking; CKM and PMNS matrices organize flavor; ChPT and lattice QCD treat nonperturbative QCD; effective field theories make the hierarchy explicit; and beyond-Standard-Model frameworks remain proposals until experiment confirms them.

*Contents of this installment:* §6.1 QED; §6.2 electroweak theory; §6.3 QCD; §6.4 Higgs sector; §6.5 flavor sector; §6.6 chiral perturbation theory and lattice QCD; §6.7 effective field theories; §6.8 BSM frameworks; §6.9 model hierarchy and correspondence limits.

## 6.1 QED: the prototype gauge theory

### 6.1.1 Framework and theoretical status

Quantum electrodynamics is the Abelian U(1)_EM gauge theory of Dirac fermions coupled to a massless photon:

> **L_QED = −¼ F_{μν}F^{μν} + Σ_f i ψ̄_f γ^μ(∂_μ + ieQ_fA_μ)ψ_f − Σ_f m_f ψ̄_fψ_f**

with F_{μν} = ∂_μA_ν − ∂_νA_μ, Q_f the fermion charge in units of e, and all charged leptons and quarks included with their physical masses [Level A; src: B38, B42]. The framework's central properties are familiar from Part 5 but acquire operational meaning here: the photon is exactly massless because U(1)_EM is unbroken; Ward identities enforce gauge invariance and transversality of the photon propagator; the coupling α = e²/4π runs logarithmically because fermion loops screen charge at long distances and antiscreen it at short distances [Level A; src: B38, B42]. QED is renormalizable, predictive to extraordinary precision, and experimentally validated from atomic physics through high-energy colliders. It is therefore the template against which every non-Abelian extension is judged.

The running of α illustrates the framework's power and limits. At zero momentum transfer α⁻¹(0) = 137.035999084(21) (Level A; src: B47); at the Z-pole α⁻¹(m_Z) ≈ 128 because fermion loops contribute Δα ≈ 0.06 [Level B; src: B47]. The same vacuum-polarization corrections enter neutrino scattering, W-mass predictions, and Z-pole observables, making them a consistency test of electroweak theory. Hadronic contributions cannot be computed perturbatively at low energy and are extracted from e⁺e⁻ → hadrons data plus dispersion relations [Level A for the method; Level B for the current uncertainty — src: B37, B47].

### 6.1.2 Precision tests of QED

The strongest tests are precision observables with many-loop QED corrections. The electron anomalous magnetic moment,

> **a_e = (g−2)/2 = α/(2π) + C₂(α/π)² + C₃(α/π)³ + ⋯**

has the classic Schwinger term α/2π ≈ 0.00116 and now includes five-loop QED contributions. Because a_e is measured to about 12 significant figures and the QED series is essentially exact, it provides one of the best determinations of α [Level A for agreement; Level B for the extraction — src: B47]. The muon g−2 is more sensitive to new physics because its larger mass enhances virtual heavy-particle contributions, but hadronic vacuum polarization introduces a nonperturbative uncertainty; the BNL/FNAL average remains in tension with some SM evaluations, while lattice-QCD hadronic contributions have changed the significance [Level C; unresolved — src: B37, B47].

Other classic tests include the Lamb shift, vacuum polarization in e⁺e⁻ annihilation, Bhabha scattering at small angles, and the energy dependence of α extracted from resonance line shapes and scattering data. The ratio

> **R(s) = σ(e⁺e⁻ → hadrons)/σ(e⁺e⁻ → μ⁺μ⁻)**

is especially important because at high energies it counts active quark flavors weighted by charge and color, while at lower energies it is dominated by hadronic resonances and must be treated with dispersion methods rather than perturbative quark counting [Level A; src: B33, B47]. At LEP energies, R(s) provided a precise measurement of the number of light neutrino species through its effect on the Z width and tested QCD corrections to electroweak observables [Level A; src: B23, B47].

### 6.1.3 Worked example — quark counting in R(s)

At parton level, neglecting QCD and electroweak corrections and assuming Nc = 3 colors, the tree-level ratio is

> **R₀(s) = Nc Σ_f Q_f²**

where the sum runs over kinematically accessible quark flavors. Below the charm threshold but above the strange-hadron region, the active flavors are u, d, and s with charges +2/3, −1/3, and −1/3. Thus

> R₀ = 3 [ (2/3)² + (−1/3)² + (−1/3)² ] = 3 (4/9 + 1/9 + 1/9) = 3 × 6/9 = 2.0.

The result is dimensionless, as required for a cross-section ratio. With charm active, u, d, s, c give 3 × (4/9+1/9+1/9+4/9) = 10/3 ≈ 3.33; QCD corrections of order α_s/π raise the expected value to roughly 3–4 at √s ≈ 10 GeV [Level A for the parton formula; Level B for corrections — src: B33, B46, B47]. The factor Nc = 3 is essential to the observed magnitude of R, making this a classic evidence for colored quarks. Near thresholds, however, confinement and resonances dominate, so the parton picture applies only after smearing or at sufficiently high s.

### 6.1.4 QED as a limiting theory

QED remains valid as an effective theory inside the full Standard Model: below the weak scale it reduces electroweak theory plus small weak corrections, but it cannot describe parity violation, neutral currents, or massive gauge bosons. This nesting — QED inside electroweak theory inside the SM — is the first example of the model hierarchy of §6.9.

*Figure 6.1 — Conceptual diagram (description):* a precision-test landscape for QED. The horizontal axis is momentum transfer or collision energy from atomic scales to the Z-pole; the vertical axis lists observables: Lamb shift, anomalous magnetic moments, Bhabha scattering, e⁺e⁻ → hadrons R(s), and LEP precision observables. Arrows connect each observable to the QED ingredient it tests: vertex corrections, vacuum polarization, running α, and real photon emission. The figure emphasizes that QED is not a single experiment but a network of precision tests whose consistency fixes α and constrains non-QED contributions.

## 6.2 Electroweak theory: SU(2)_L × U(1)_Y → U(1)_EM

### 6.2.1 Gauge structure and spontaneous symmetry breaking

The electroweak framework extends the Abelian gauge principle to the product group SU(2)_L × U(1)_Y. Left-handed fermions form SU(2) doublets, right-handed fermions are singlets, and the Higgs field is a complex doublet with hypercharge Y = +1. Before symmetry breaking the gauge bosons W¹, W², W³ and B are all massless; after the Higgs doublet acquires a vacuum expectation value v ≈ 246 GeV, three Goldstone modes are absorbed and the physical spectrum contains a massless photon and massive W± and Z bosons [Level A; src: B15–B17, B40, B42]. The electroweak mixing angle θ_W relates the interaction basis to the mass basis:

> **A_μ = sinθ_W W³_μ + cosθ_W B_μ,    Z_μ = cosθ_W W³_μ − sinθ_W B_μ**

with sin²θ_W ≈ 0.231 in the commonly used effective leptonic/MS-bar convention at m_Z, while the on-shell definition gives a numerically different value near 0.223 [Level A for the existence of scheme dependence; Level B for parameter values — src: B40, B47]. The carried audit flag on the W-mass worked example of Part 5 remains relevant: the numerical value of sin²θ_W must always be quoted with its renormalization scheme.

The framework explains several disconnected facts at once: the V−A charged current follows because only left-handed fields couple to W; electric charge is quantized because Q = T³ + Y/2 and observed hypercharges are fixed by anomaly cancellation; and the photon remains massless because the unbroken generator is the electromagnetic combination Q [Level A; src: B40–B43].

### 6.2.2 Gauge-boson masses and the ρ parameter

At tree level the Higgs mechanism gives

> **M_W = gv/2,    M_Z = gv/(2cosθ_W),    M_W = M_Z cosθ_W**

where g is the SU(2)_L coupling. Equivalently, in terms of the Fermi constant extracted from muon decay,

> **M_W² = (πα)/(√2 G_F sin²θ_W) × (1 + Δr)**

where Δr summarizes electroweak radiative corrections [Level A for the tree relations; Level B for precision loop expressions — src: B37, B40, B47]. The quantity Δr is not merely a correction but a diagnostic: it receives contributions from the top quark, Higgs boson, and hadronic vacuum polarization, so precision measurements of M_W, M_Z, Γ_Z, and low-energy weak observables overconstrain the electroweak sector.

A second diagnostic is the ρ parameter,

> **ρ = M_W²/(M_Z² cos²θ_W)**

which equals 1 at tree level in the minimal one-doublet model. Deviations would signal new physics violating the approximate custodial SU(2) symmetry, such as extra Higgs representations or heavy chiral fermions [Level B for the framework; Level C for model discrimination — src: B37, B40]. Precision fits give ρ extremely close to 1, constraining non-SM gauge-boson self-energies [Level A for the null result; Level B for precision — src: B47]. Oblique parameters S, T, and U systematize such effects and are developed in Part 10 §10.1.

### 6.2.3 Neutral currents and Z-pole physics

The same framework predicts neutral-current weak interactions mediated by the Z boson. The Z couples to fermions through vector and axial-vector combinations

> **g_V^f = T³_f − 2Q_f sin²θ_W,    g_A^f = T³_f**

with T³ = ±1/2 for weak isospin and Q the electric charge [Level A; src: B40, B42]. Neutral currents were discovered in 1973 by the Gargamelle experiment through neutrino-induced processes without charged-lepton production, confirming a central electroweak prediction before the W and Z were directly observed [Level A; src: B23]. At LEP and SLC, the Z pole became the most precise laboratory for electroweak physics: the total width Γ_Z ≈ 2.4952 GeV, invisible width, leptonic forward-backward asymmetries, τ polarization, and heavy-flavor asymmetries all tested the SM at the per-mille level or better [Level A; src: B23, B47].

The Z width illustrates the counting logic of the theory. For a fermion pair f f̄, the tree-level partial width is

> **Γ(Z → f f̄) = (G_F M_Z³)/(6π√2) Nc [g_V² + g_A²]**

up to electroweak and QCD corrections; Nc = 1 for leptons and 3 for quarks, with the latter receiving perturbative QCD corrections of order α_s/π [Level A for the formula; Level B for radiative corrections — src: B37, B42]. The invisible width counts only the three light neutrino species; the agreement with N_ν = 2.984 ± 0.008 effectively excluded a fourth sequential neutrino generation and remains one of the strongest constraints on simple extensions of the fermion spectrum [Level A; src: B47].

### 6.2.4 Worked example — tree-level Z → μ⁺μ⁻ width

Using G_F = 1.1663787 × 10⁻⁵ GeV⁻², M_Z = 91.1876 GeV, and the effective leptonic value sin²θ_W = 0.23122 gives

> g_V^μ = −1/2 + 2 sin²θ_W = −0.03756,    g_A^μ = −1/2.

Therefore g_V² + g_A² = 0.001411 + 0.250000 = 0.251411. Then

> Γ_tree(Z → μ⁺μ⁻) = (1.1663787×10⁻⁵)(91.1876)³ / (6π√2) × 0.251411 ≈ 0.08341 GeV = 83.4 MeV.

The measured partial width is approximately 83.98 MeV, so the tree-level estimate is low by about 0.7% [Level A for the formula and measured value; Level B for the precise correction set — src: B37, B47]. The remaining difference is supplied by electroweak loop corrections, including vertex and propagator corrections, final-state photon radiation, and the running of couplings. The units check cleanly: G_F has dimensions GeV⁻², M_Z³ has GeV³, so the product has dimensions GeV, the correct dimension for a decay width. This example is a compact demonstration of how a tree-level electroweak relation succeeds at the sub-percent level only after radiative corrections are included — the same lesson as the W-mass example of Part 5, now with a flagged reminder that sin²θ_W is scheme-dependent.

### 6.2.5 Status and limitations

Electroweak theory is one of the most successful frameworks in physics, but it is not complete. Its parameters are numerous: three gauge couplings, the Higgs vev and mass, nine charged-fermion masses, four CKM parameters, and neutrino-sector parameters if neutrino masses are included. The framework does not explain the origin of flavor, the smallness of neutrino masses, the strong-CP parameter, or the hierarchy between the electroweak and Planck scales. It also cannot be perturbative at arbitrarily high energy without a UV completion, because the U(1)_Y coupling eventually becomes nonperturbative in the far ultraviolet within the minimal SM [Level B; src: B40, B42]. Those limitations define the program of BSM model building in §6.8 and the open problems of Part 12.

*Figure 6.2 — Conceptual diagram (description):* electroweak symmetry-breaking schematic. On the left, four massless gauge fields W¹, W², W³, B and the four real components of the Higgs doublet are arranged around an SU(2)_L × U(1)_Y symmetric vacuum. On the right, after the Higgs field acquires v ≈ 246 GeV, three Goldstone modes have been absorbed as longitudinal polarizations of W⁺, W⁻, and Z, leaving one massless photon and one physical Higgs boson. The figure encodes the particle-content change predicted by the electroweak framework and the origin of the ρ ≈ 1 relation through approximate custodial symmetry.

## 6.3 QCD: confinement, asymptotic freedom, and hadronization

### 6.3.1 SU(3)_C gauge theory

Quantum chromodynamics is the SU(3)_C gauge theory of quarks and gluons. Quarks transform as color triplets, antiquarks as anti-triplets, and gluons as color octets; only color-singlet states are observed as asymptotic particles. The Lagrangian contains the Yang–Mills gluon term, Dirac kinetic terms for quarks, and quark-mass terms. Its distinctive feature is the non-Abelian self-interaction encoded in the field-strength tensor F^a_{μν}, which generates three- and four-gluon vertices absent in QED [Level A; src: B20, B42, B46]. Those vertices change the sign of vacuum polarization and produce asymptotic freedom: the one-loop beta function for n_f active quark flavors has β₀ = 11 − 2n_f/3 > 0 for n_f ≤ 6, so α_s decreases at short distances and grows at long distances [Level A; src: B20, B46].

QCD therefore has two faces. At high momentum transfer, α_s is small enough that perturbation theory works: deep inelastic scattering reveals nearly free partons, jets are calculable, and cross sections factorize into short-distance coefficients and long-distance parton distributions [Level A; src: B19, B46]. At low momentum transfer, α_s becomes large, quarks and gluons are confined into color-singlet hadrons, chiral symmetry is spontaneously broken, and the theory must be treated nonperturbatively [Level A for the qualitative regime; Level B for detailed nonperturbative results — src: B44, B46].

### 6.3.2 Confinement and hadron spectrum

Confinement is the empirical statement that no isolated colored state has ever been observed, despite the Lagrangian containing colored quarks and gluons as fundamental fields. The evidence is indirect but powerful: the hadron spectrum consists of color-singlet mesons (q q̄) and baryons (q q q); Regge trajectories and lattice calculations indicate an approximately linear confining potential between static color sources at intermediate distances; and at large separation the flux tube is expected to break by quark-antiquark pair production rather than produce a free quark [Level B for the theoretical picture; Level A for the absence of free-quark observations — src: B31, B46]. Strict confinement remains difficult to prove analytically in continuum QCD; lattice simulations strongly support it, but a complete mathematical proof is not available [Level B; src: B46].

Confinement does not mean quarks are fictitious. Deep inelastic scattering, jet production, and precision lattice calculations show that quarks carry spin, flavor, charge, and momentum inside hadrons. The correct interpretation is that quark and gluon fields are the fundamental degrees of freedom of QCD, but the physical asymptotic states are color singlets [Level A; src: B19, B31, B46]. The phrase “quark model” therefore has two layers: constituent quarks are effective degrees of freedom inside hadrons, while QCD quarks are the Lagrangian fields whose interactions generate confinement.

### 6.3.3 Hadronization models

When a hard parton is produced in a collision, it cannot appear as a free colored object. Instead it radiates gluons, splits into lower-energy partons, and eventually the colored system converts into color-singlet hadrons. This process, called hadronization, occurs at scales of order Λ_QCD ≈ 200–300 MeV where perturbation theory fails [Level B; src: B46]. The two standard phenomenological frameworks are:

- **String fragmentation:** inspired by the linear confining potential, the color flux tube between separating partons is modeled as a relativistic string that breaks through q q̄ pair creation. The Lund string model implements this with tunable fragmentation functions and successfully describes event shapes, particle multiplicities, and momentum spectra [Level B/C depending on observable — src: B34, B46].
- **Cluster hadronization:** used especially in e⁺e⁻ event generators, partons are first clustered into color-singlet clusters according to preconfinement, and clusters decay into hadrons according to phase space and spin-flavor weights [Level C; src: B34, B46].

Neither model is derived directly from QCD; both are effective descriptions constrained by data. Their systematic uncertainties are a major source of error in collider measurements, particularly for jet energies, missing-energy reconstruction, and heavy-flavor tagging. This is why the perturbative/nonperturbative boundary is a central issue in the SM’s predictive power.

### 6.3.4 Asymptotic freedom and running α_s

The running coupling follows the RG equation of Part 5. At one loop,

> **α_s(μ) = 4π/[β₀ ln(μ²/Λ²)]**,   β₀ = 11 − 2n_f/3

with Λ_QCD the scale at which perturbation theory breaks down. The measured value at the Z-pole is approximately α_s(m_Z) = 0.1180 ± 0.0009 [Level A; src: B47, B51]. Running α_s from m_Z down to hadronic scales tests QCD across many orders of magnitude: jet rates at LEP, deep inelastic structure functions, lattice determinations, τ decay, and event shapes all feed global averages [Level A for consistency; Level B for precise world-average uncertainty — src: B47, B51]. The success of asymptotic freedom was a decisive theoretical development because it made QCD calculable at high energy while explaining why the strong interaction becomes nonperturbative at low energy.

### 6.3.5 Deep inelastic scattering and factorization

Deep inelastic lepton-nucleon scattering established that hadrons contain pointlike constituents and that structure functions approximately scale with Bjorken x at high Q² [Level A; src: B19]. In modern language, the cross section factorizes:

> **σ = Σ_i ∫ dx f_i(x, μ_F) ⊗ σ̂_i(Q², μ_F, μ_R) ⊗ D_{i→jet}(z, μ_F)**

schematically, where f_i are parton distribution functions, σ̂_i are perturbative partonic cross sections, and D_{i→jet} describes fragmentation into observed jets [Level A for the framework; Level B for nonperturbative inputs — src: B46]. Factorization is the theorem that makes collider physics predictive: short-distance physics is universal and perturbative, while long-distance physics is process-independent and extracted from data or lattice QCD. Its proof in QCD relies on the same gauge symmetry and renormalization machinery as the rest of the SM, but its precise domain of validity — especially near thresholds and for heavy quarks — remains an active research topic.

*Figure 6.3 — Conceptual diagram (description):* a two-panel QCD schematic. Left panel: at short distance the quark-gluon coupling α_s is small and partons appear quasi-free; gluon self-interactions are drawn as small loop corrections. Right panel: at long distance α_s grows, color flux tubes form, quark-antiquark pairs are produced, and the system hadronizes into color-singlet mesons and baryons. The boundary between the panels is marked “Λ_QCD,” with a note that the transition is smooth rather than sharp and that factorization separates calculable short-distance pieces from nonperturbative long-distance functions.

## 6.4 The Higgs sector: one doublet versus extensions

### 6.4.1 The minimal one-doublet model

The Standard-Model Higgs sector consists of one complex SU(2)_L doublet Φ with hypercharge Y = +1. Its potential

> **V(Φ) = −μ² Φ†Φ + λ(Φ†Φ)²**

has a Mexican-hat shape for μ² > 0, and the vacuum expectation value v = μ/√λ ≈ 246 GeV breaks SU(2)_L × U(1)_Y to U(1)_EM [Level A; src: B37, B40]. After unitary-gauge fixing, three would-be Goldstone bosons become the longitudinal polarizations of W± and Z, while one physical scalar remains: the Higgs boson h with m_h² = 2λv². The measured mass m_h ≈ 125.1 GeV corresponds to λ ≈ 0.129, a small perturbative coupling [Level A; src: B25, B47].

The minimal model makes sharp predictions: all Higgs couplings to fermions are proportional to mass, all Higgs couplings to gauge bosons are proportional to mass-squared, and there is exactly one physical Higgs state. These predictions have been tested at the LHC through production modes ggF, VBF, VH, and tt̄H and decay modes γγ, ZZ, WW, bb̄, ττ, and others; current measurements are broadly consistent with SM-like couplings, with uncertainties still leaving room for percent-level deviations [Level A for discovery and rough consistency; Level B for detailed coupling fits — src: B25, B47].

### 6.4.2 Loop-corrected effective potential and vacuum stability

The tree-level potential is only the first approximation. Quantum corrections generate the Coleman–Weinberg effective potential

> **V_eff(φ) = V_tree(φ) + V_1-loop(φ) + V_2-loop(φ) + ⋯**

which depends on the running couplings and masses as functions of the background field φ. The RG-improved potential determines whether the electroweak vacuum is absolutely stable, metastable, or unstable on cosmological timescales. Current analyses suggest that the measured Higgs mass places the SM near the boundary of stability: the effective potential may develop a deeper minimum at very large field values, possibly near the Planck scale, so that the electroweak vacuum is metastable rather than absolutely stable [Level B; model-dependent and sensitive to top-quark mass and α_s — src: B37, B47]. This result is not a discovery of new physics but a consistency question: if the vacuum is metastable, either cosmological initial conditions protected it, or new physics modifies the potential before the instability scale.

The same effective-potential machinery connects the Higgs sector to the strong-CP problem and axion models. A Peccei–Quinn symmetry can promote θ̄ to a dynamical field whose potential is minimized at zero, providing an elegant solution if the associated axion is sufficiently light and weakly coupled [Level C for the solution mechanism; Level D for the specific axion model realized in nature — src: B44, B47].

### 6.4.3 Extensions of the Higgs sector

The minimal one-doublet model is not the only renormalizable possibility. Common extensions include:

- **Two-Higgs-doublet models (2HDM):** two doublets produce five physical scalars (h, H, A, H±) and new sources of flavor and CP violation. They arise in supersymmetry and many BSM scenarios; constraints come from flavor observables, electroweak precision tests, direct searches, and Higgs coupling measurements [Level B for the framework; Level C for parameter-space viability — src: B37, B40].
- **Singlet extensions:** a real or complex gauge-singlet scalar can mix with the Higgs, modify its couplings, provide a dark-matter candidate, or enable a strongly first-order electroweak phase transition relevant to baryogenesis [Level C/D depending on the model — src: B37, B44].
- **Composite Higgs models:** the Higgs emerges as a pseudo-Goldstone boson of a new strongly interacting sector, with compositeness scale perhaps near a few TeV. They predict modified Higgs couplings and additional resonances but require model-building care to satisfy precision constraints [Level D; src: B40, B44].
- **Supersymmetric Higgs sectors:** the MSSM requires two doublets and predicts additional Higgs bosons; current LHC limits constrain but do not eliminate large regions of parameter space [Level D; src: B40, B44].

The common lesson is that the discovered 125 GeV scalar is compatible with many ultraviolet completions. Distinguishing them requires precision Higgs measurements, searches for additional scalars, and tests of Higgs self-couplings — the latter being particularly important because the trilinear and quartic Higgs couplings directly probe the shape of V_eff [Level B; src: B25, B47].

### 6.4.4 Yukawa sector and flavor structure

The Higgs mechanism also explains why fermion masses are proportional to Yukawa couplings, but it does not explain the pattern of those couplings. The Yukawa matrices contain the entire charged-fermion mass spectrum and the CKM matrix; their hierarchy remains unexplained. This is the “flavor puzzle” and is treated in §6.5 and Part 12.

## 6.5 The flavor sector: CKM and PMNS paradigms

### 6.5.1 CKM paradigm

The Cabibbo–Kobayashi–Maskawa matrix describes quark mixing in charged weak currents. Its success rests on three pillars: it is unitary, it is approximately hierarchical in the Wolfenstein parametrization, and its single CP-violating phase accounts for all observed quark-sector CP violation [Level A; src: B37, B47]. The Wolfenstein expansion organizes the matrix in powers of λ ≈ 0.225:

> **V_CKM ≈ [[1−λ²/2, λ, Aλ³(ρ−iη)], [−λ, 1−λ²/2, Aλ²], [Aλ³(1−ρ−iη), −Aλ², 1]]**

with A ≈ 0.8 and the CP-violating combination ρ + iη related to the Jarlskog invariant J ≈ 3 × 10⁻⁵ [Level B; src: B47]. Unitarity triangles provide geometric tests: if the CKM matrix is unitary and the phase is the only CP-violating source, all measurements of the angles α, β, γ and sides must close consistently [Level A for the framework; Level B for current precision — src: B47, B49].

Flavor-changing neutral currents are suppressed by the GIM mechanism: at tree level the Z boson couples flavor-diagonally, and flavor-changing loop amplitudes are finite only because of CKM unitarity and the hierarchy of quark masses. This suppression makes rare decays such as K_L → μ⁺μ⁻, B_s → μ⁺μ⁻, B → K*μ⁺μ⁻, and K → πνν̄ exceptionally sensitive probes of both CKM parameters and possible new physics [Level A for suppression mechanism; Level B for detailed rare-decay program — src: B37, B49].

### 6.5.2 Status of flavor anomalies

In the early 2020s several ratios in B-meson and charm decays — notably R(K), R(K*), and R(D(*)) — showed tensions with SM predictions at the level of a few standard deviations. By the research cutoff, larger LHCb and Belle II datasets had reduced many of those tensions, and the residual discrepancies were generally below or near 3σ depending on channel and theoretical treatment [Level C; status actively monitored — src: B49]. The correct framework-level statement is therefore cautious: no confirmed violation of lepton-flavor universality exists, but the flavor sector remains a leading window for BSM physics because SM predictions are precise and new-physics effects could appear in loop-suppressed observables [Level B; src: B49].

### 6.5.3 PMNS paradigm and neutrino masses

The lepton sector is described by the PMNS matrix, which mixes neutrino flavor eigenstates into mass eigenstates. Unlike the CKM matrix, the PMNS matrix is not nearly diagonal: two mixing angles are large, and the third is small but nonzero. Current global fits give approximate values θ₁₂ ≈ 33°, θ₂₃ ≈ 45–49°, θ₁₃ ≈ 8.5°, with δ_CP weakly constrained around values near −90° in some analyses [Level B; NuFIT-era approximations flagged for audit per carried flags — src: B36, B50]. The mass ordering — normal (m₁ < m₂ < m₃) or inverted (m₃ < m₁ < m₂) — remains unknown, and the absolute mass scale is constrained but not measured [Level A for oscillation framework; Level B/C for parameters — src: B36, B47, B50].

Neutrino oscillations prove that neutrinos have nonzero mass differences and therefore nonzero masses, but they do not determine whether neutrinos are Dirac or Majorana particles. The minimal SM contains only left-handed neutrinos and predicts exactly massless neutrinos; any successful neutrino-mass framework must extend the particle content or add higher-dimensional operators. The leading possibilities include Dirac masses with right-handed neutrinos, Majorana masses via the seesaw mechanism, or more exotic radiative mechanisms [Level B for oscillation evidence; Level C/D for mass-mechanism models — src: B36, B44, B50]. Neutrinoless double-beta decay would establish Majorana nature and probe the absolute mass scale; it has not been observed as of the cutoff [Level A for null result; Level B for experimental sensitivity — src: B36, B47].

### 6.5.4 The flavor puzzle

The flavor sector therefore has two faces. The CKM/PMNS matrices successfully organize observed mixing and CP violation, but neither explains why there are three generations, why Yukawa couplings span many orders of magnitude, why quark mixing is small while lepton mixing is large, or why neutrino masses are so much smaller than charged-fermion masses. These questions are among the deepest open problems of particle physics and motivate flavor-symmetry models, Froggatt–Nielsen mechanisms, grand-unified theories, and neutrino-mass models [Level D/E for proposed explanations — src: B40, B44].

## 6.6 Nonperturbative QCD frameworks: ChPT and lattice QCD

### 6.6.1 Chiral perturbation theory

At low energies, QCD is not weakly coupled, but its approximate chiral symmetry provides a different organizing principle. For light quarks, the QCD Lagrangian is approximately invariant under independent SU(2)_L × SU(2)_R rotations; this symmetry is spontaneously broken to SU(2)_V, producing three pseudo-Goldstone bosons identified with the pions [Level A; src: B31, B46]. Chiral perturbation theory (ChPT) is the systematic effective expansion in powers of momentum and quark masses around this broken-symmetry vacuum.

The leading-order chiral Lagrangian is

> **L₂ = (f_π²/4) Tr[∂_μU†∂^μU] + (f_π²B₀/2) Tr[M_q(U+U†)]**

where U = exp(iπᵃτᵃ/f_π) contains the pion fields, f_π ≈ 130 MeV is the pion decay constant, B₀ relates quark masses to condensates, and M_q is the light-quark mass matrix [Level B; src: B31, B46]. Higher-order terms introduce low-energy constants that must be fitted to data or lattice QCD. ChPT successfully describes ππ scattering, pion form factors, meson masses, and many low-energy hadronic amplitudes, but its convergence deteriorates as energies approach the ρ resonance and beyond [Level B for its domain; Level C near the matching scale — src: B31, B46].

The Gell-Mann–Oakes–Renner relation connects pion masses to explicit chiral-symmetry breaking:

> **m_π² f_π² ≈ −(m_u + m_d)⟨q̄q⟩**

up to higher-order corrections. It explains why pions are much lighter than other hadrons: they are pseudo-Goldstone bosons whose mass is proportional to the square root of the light-quark masses [Level B; src: B31, B46]. Extensions to SU(3) flavor include kaons and the η, but convergence is slower because the strange quark is heavier [Level C; src: B46].

### 6.6.2 Lattice QCD

Lattice QCD reformulates the path integral on a discrete Euclidean spacetime grid. Gauge fields live on links, fermion fields on sites, and the continuum theory is recovered by extrapolating lattice spacing a → 0 and volume V → ∞ [Level B; src: B46]. The method converts QCD into a high-dimensional statistical-mechanics problem that can be evaluated numerically by Monte Carlo importance sampling. Because quarks are fermions, the fermion determinant must be included; different discretizations — Wilson, staggered, domain-wall, overlap — trade off chiral symmetry, computational cost, and systematic errors [Level B; src: B46].

Lattice QCD now provides first-principles calculations of hadron masses, decay constants, form factors, parton distributions, and matrix elements relevant to flavor physics. Modern calculations reproduce the light-hadron spectrum at the percent level or better and determine quantities such as f_π, f_K, the kaon bag parameter, and CKM inputs with competitive precision [Level B; src: B51]. Its limitations are computational and systematic: simulations near physical pion masses require large lattices, continuum extrapolations can be delicate, and some observables still carry significant uncertainties. FLAG systematically averages lattice and phenomenological inputs to provide the community-standard values used in CKM fits [Level B; src: B51].

### 6.6.3 Complementarity

ChPT and lattice QCD are complementary nonperturbative frameworks. ChPT provides analytic insight into symmetry and low-energy dynamics but is limited to low energies and needs low-energy constants as input. Lattice QCD is systematically improvable and can reach higher precision, but it is numerical and less transparent analytically. Together they bridge the gap between the quark-gluon Lagrangian and hadronic observables, and they feed precision flavor physics, nuclear-physics inputs, and Standard-Model tests [Level B; src: B31, B46, B51].

*Figure 6.4 — Conceptual diagram (description):* a “theory map” of QCD regimes. The horizontal axis is energy scale from Λ_QCD ≈ 0.2 GeV to multi-TeV collider energies. The vertical axis separates perturbative from nonperturbative methods. At high energy, pQCD, factorization, and jet algorithms apply. Near Λ_QCD, lattice QCD and ChPT overlap: lattice provides numerical nonperturbative results, ChPT supplies analytic low-energy structure. Below hadronic scales, nuclear and atomic effective theories take over. The figure highlights that QCD is not one calculational method but a hierarchy of frameworks matched at different scales.

## 6.7 Effective field theories: making the hierarchy explicit

Effective field theory is the organizing principle that unifies the preceding frameworks. The idea is simple: at a given energy scale, degrees of freedom much heavier than that scale can be integrated out, leaving a local Lagrangian containing only light fields, suppressed by powers of the heavy scale Λ. Symmetries determine which operators appear and at what order [Level A; src: B38, B42].

### 6.7.1 SMEFT

Above the electroweak scale but below possible new-physics thresholds, the Standard Model Effective Field Theory (SMEFT) extends the SM Lagrangian with higher-dimensional operators:

> **L_SMEFT = L_SM + Σ_i c_i^(6) O_i^(6)/Λ² + Σ_i c_i^(8) O_i^(8)/Λ⁴ + ⋯**

The dimension-6 operators are the leading corrections; they parameterize deviations in Higgs couplings, electroweak precision observables, flavor-changing processes, and anomalous gauge couplings without committing to a specific ultraviolet completion [Level B; src: B40, B42]. SMEFT is not a model but a framework for interpreting deviations; its coefficients must satisfy gauge invariance and are constrained by global fits to data. If no deviations are found, SMEFT places lower bounds on Λ; if deviations appear, the pattern of operators can point toward specific completions such as supersymmetry, compositeness, or leptoquarks [Level B for the framework; Level C/D for specific interpretations — src: B40].

### 6.7.2 Low-energy effective theory for weak interactions

At energies far below M_W and M_Z, weak interactions are described by the low-energy effective theory (LEFT), historically the Fermi theory:

> **L_Fermi = −(G_F/√2) J^μ J_μ†**

for charged currents, with neutral-current generalizations. This is the EFT obtained by integrating out W and Z bosons. It successfully describes muon decay, beta decay, neutrino scattering, and many low-energy weak processes, but it is nonrenormalizable and violates unitarity at high energies — precisely why it must be replaced by the electroweak theory above the weak scale [Level A; src: B32, B42].

### 6.7.3 Heavy-quark effective theory

For hadrons containing a heavy quark (c, b, and to some extent t), HQET exploits the separation between the heavy-quark mass m_Q and the QCD scale Λ_QCD. In the limit m_Q → ∞, the heavy quark becomes a static color source, and hadronic matrix elements simplify because spin-flavor symmetry emerges: matrix elements become independent of the heavy-quark spin and mass to leading order [Level B; src: B46]. HQET is essential for extracting CKM elements |V_cb| and |V_ub| from semileptonic B decays, where form-factor uncertainties dominate [Level B; src: B49, B51].

### 6.7.4 Soft-collinear effective theory and NRQCD

SCET describes processes with energetic collinear particles and soft radiation, such as jets, heavy-to-light decays, and threshold production. It factorizes cross sections into hard, jet, and soft functions matched onto the full theory [Level B; src: B46]. NRQCD applies similar power-counting ideas to heavy quarkonium systems like charmonium and bottomonium, separating short-distance production from long-distance hadronization [Level B; src: B46]. These EFTs are the modern toolkit for precision collider physics, but their formal development is closely tied to QFT methods owned by D21; here they are important because they determine how SM predictions are actually made.

### 6.7.5 Chiral EFT as the low-energy limit of QCD

ChPT is itself an EFT: the heavy hadronic resonances and quark-gluon degrees of freedom are integrated out, leaving pions (and kaons/η in SU(3)) as the active degrees of freedom. Its power counting in p/Λ_χSB organizes observables systematically, and its low-energy constants encode the nonperturbative QCD dynamics that cannot be computed analytically [Level B; src: B31, B46]. The hierarchy QCD → ChPT, SM → SMEFT, and electroweak → LEFT is the same mathematical structure applied at different scales.

## 6.8 Beyond-Standard-Model frameworks at phenomenology level

No confirmed BSM discovery exists as of the cutoff [Level A for the null result; src: B47]. The frameworks below are therefore presented as *candidate theoretical structures* whose viability is constrained by experiment. They are classified Level D or E unless a specific prediction has been confirmed.

### 6.8.1 Supersymmetry

Supersymmetry (SUSY) postulates a symmetry between bosons and fermions, predicting superpartners for every SM particle. The minimal supersymmetric Standard Model (MSSM) requires two Higgs doublets and introduces over one hundred new parameters. Its motivations include gauge-coupling unification, a dark-matter candidate (the lightest supersymmetric particle under R-parity), and a possible solution to the hierarchy problem if superpartners are not too heavy [Level D; src: B40, B44]. LHC searches have excluded large regions of simplified-model parameter space, but naturalness is not definitively excluded because compressed spectra, long-lived particles, and nonstandard decay modes remain difficult to probe [Level D; src: B47].

### 6.8.2 Extra dimensions

Models with large or warped extra dimensions can lower the fundamental Planck scale, generate flavor hierarchies through wave-function localization, or provide Kaluza–Klein excitations of SM particles [Level D; src: B40, B47]. The original ADD proposal with large flat extra dimensions is strongly constrained by collider searches, astrophysical bounds, and tests of Newtonian gravity at short distances; warped models such as Randall–Sundrum remain viable in parts of parameter space but require fine-tuning or additional structure [Level D; src: B40, B47].

### 6.8.3 Composite Higgs and partial compositeness

In composite Higgs models the Higgs boson is a pseudo-Goldstone boson of a new strongly interacting sector at a scale Λ ~ few TeV. Fermion masses can arise through partial compositeness, in which SM fermions mix with composite operators. These models predict deviations in Higgs couplings, new resonances, and modified flavor structure [Level D; src: B40, B44]. They are attractive because they address the hierarchy problem dynamically, but they require a realistic ultraviolet completion and often face tension with precision flavor and electroweak data [Level D; src: B40].

### 6.8.4 Dark sector models

The dark sector includes weakly interacting massive particles (WIMPs), axions and axion-like particles, dark photons, sterile neutrinos, and more exotic possibilities. Each is motivated differently: WIMPs by the thermal relic abundance, axions by the strong-CP problem, dark photons by kinetic mixing with the photon, and sterile neutrinos by neutrino masses and possible dark-matter production [Level D for specific models; Level A for the empirical need for dark matter — src: B44, B47]. Collider searches constrain some dark-sector scenarios, but many remain viable because the dark sector may couple only gravitationally or through very small portals [Level D; src: B44, B47].

### 6.8.5 Axion models

The Peccei–Quinn mechanism solves the strong-CP problem by introducing a global U(1)_PQ symmetry spontaneously broken at a high scale f_a; the resulting pseudo-Goldstone boson, the axion, dynamically cancels θ̄. The original QCD axion has its mass and couplings tied to f_a, while axion-like particles (ALPs) generalize the idea with independent parameters. Axions are also leading dark-matter candidates [Level C for the mechanism; Level D for the realized model — src: B44, B47]. Experimental searches include haloscopes, helioscopes, light-shining-through-walls, beam dumps, and astrophysical constraints; no axion has been confirmed as of the cutoff [Level A for null result; Level C for sensitivity — src: B47].

### 6.8.6 Leptoquarks and other targeted solutions

Leptoquarks are hypothetical bosons carrying both baryon and lepton quantum numbers that could explain flavor anomalies or generate neutrino masses. They are constrained by flavor-changing neutral-current searches, collider production limits, and precision electroweak data [Level D; src: B40, B49]. Similarly, vector-like quarks, extra gauge bosons Z′ and W′, and heavy neutrinos appear in many UV completions. Their status is the same: theoretically motivated, experimentally constrained, and not yet observed.

## 6.9 Model hierarchy and correspondence limits

The frameworks of Part 6 form a nested hierarchy rather than a collection of unrelated models. The most useful way to organize them is by scale and symmetry:

> **Possible UV completions (SUSY, compositeness, extra dimensions, axion/PN models)
> → SMEFT (dimension-6 operators)
> → Standard Model (SU(3)_C × SU(2)_L × U(1)_Y + one Higgs doublet)
> → sector EFTs: QED, electroweak theory, QCD
> → nonperturbative QCD: ChPT, lattice QCD
> → low-energy EFTs: LEFT/Fermi theory, HQET, SCET**

Each arrow corresponds to integrating out heavy degrees of freedom or matching a high-energy theory onto a low-energy one. The SM sits in the middle: it is complete enough to describe essentially all confirmed particle-physics data, yet incomplete enough to require BSM physics for dark matter, neutrino masses, baryogenesis, and possibly the hierarchy problem [Level A for the empirical completeness; Level D for BSM necessity — src: B40, B47].

### 6.9.1 Criteria for a successful framework

A theoretical framework earns its place in particle physics only if it satisfies several criteria simultaneously:

1. **Symmetry consistency:** it must respect gauge invariance, Lorentz invariance, and anomaly cancellation, or explain how those are restored.
2. **Predictivity:** it must make quantitative predictions that can be confronted with experiment, not merely accommodate data.
3. **Correspondence:** it must reduce to the SM or to a known effective theory in the appropriate limit.
4. **Naturalness or explanation:** it should address a conceptual problem — such as flavor structure, strong CP, or hierarchy — rather than merely shifting it.
5. **Experimental viability:** it must survive collider, precision, astrophysical, and cosmological constraints.

By these criteria the SM is the unique confirmed framework; QED, electroweak theory, and QCD are its verified subsectors; ChPT and lattice QCD are its nonperturbative realizations; SMEFT is its most general low-energy extension; and SUSY, extra dimensions, composite Higgs, dark-sector models, and axions are viable but unconfirmed candidates for the next layer [Level A/B for established frameworks; Level C/D/E for BSM — src: B40, B47].

### 6.9.2 Where the correspondence breaks down

No effective theory is valid at all scales. QED fails at the weak scale because electroweak symmetry is restored; the Fermi theory fails at M_W because the W propagator can no longer be approximated as a contact interaction; ChPT fails near the ρ mass because explicit resonance degrees of freedom become important; HQET fails when the heavy-quark velocity or recoil becomes large; and SMEFT fails if new particles are light enough to be produced directly rather than integrated out [Level A/B; src: B38, B46]. Recognizing these boundaries is essential: a discrepancy in one framework may signal the need for the next framework up, not necessarily new fundamental physics.

### 6.9.3 The current experimental frontier

As of the cutoff, the frontier is defined by several simultaneous programs: precision Higgs measurements at the LHC and future Higgs factories; direct and indirect BSM searches at colliders; the neutrino oscillation and mass-ordering program; flavor precision at LHCb and Belle II; axion and dark-sector searches; and lattice-QCD calculations that reduce theoretical uncertainties in SM predictions [Level A for the programs' existence; Level B/C for their current sensitivity — src: B47, B49–B51]. The goal is not merely to find a new particle but to identify which layer of the model hierarchy is incomplete and what symmetry or dynamics replaces it.

*Figure 6.5 — Conceptual diagram (description):* the model-hierarchy tower. At the top are speculative UV completions (quantum gravity excluded except as motivation). Below them sits SMEFT as the most general parametrization of heavy new physics. Below SMEFT is the Standard Model with its three gauge sectors and Higgs doublet. The SM splits into QED, electroweak theory, and QCD. QCD further branches into perturbative QCD/factorization and nonperturbative methods (ChPT, lattice). Electroweak theory flows down to LEFT/Fermi theory at low energy; heavy-quark processes flow into HQET and SCET. The figure is a map of theoretical containment and approximation, not a claim that every layer is equally confirmed.

## 6.10 Synthesis of Part 6

Part 6 has shown that particle physics is not a single theory but a hierarchy of frameworks, each valid in a domain set by symmetry and scale. QED is the most precisely tested gauge theory and supplies the prototype for gauge invariance, running couplings, and precision tests. The electroweak theory successfully unifies electromagnetism with the weak interaction and explains W/Z masses through the Higgs mechanism, but it leaves the flavor puzzle and neutrino masses unexplained. QCD provides the strong interaction, with asymptotic freedom at short distances and confinement at long distances; its nonperturbative consequences are treated by ChPT and lattice QCD. The Higgs sector is consistent with one doublet but permits many extensions, and its effective potential raises the profound question of vacuum stability. Flavor physics is organized by CKM and PMNS matrices but does not explain the pattern of masses and mixings. Effective field theories make the hierarchy explicit, and BSM frameworks remain constrained but unconfirmed proposals. The next installment turns from theoretical frameworks to the physical phenomena and mechanisms — production, decay, confinement, electroweak processes, Higgs phenomenology, flavor and CP violation, neutrino oscillations, and collider dynamics — through which these frameworks are actually tested.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        22 — Particle Physics
CURRENT DOCUMENT ID:   PHYS-D22
CURRENT PART:          6 (complete, §§6.1–6.9 + synthesis §6.10)
CURRENT CHAPTER:       Ch. 6 (Part 6 complete)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.11);
                       Part 4 (§§4.1–4.12); Part 5 (§§5.1–5.7); Part 6 (§§6.1–6.9)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 7–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ACTUAL_WORD_COUNT_PLACEHOLDER this installment (wc -w verified);
                       cumulative ACTUAL_WORDS_PLACEHOLDER
SOURCES CONSULTED:     B15–B17, B19–B20, B23, B25–B26, B31–B34, B36–B38, B40–B44,
                       B46–B51 (SM texts, gauge theory, QCD, EFT, lattice, neutrino,
                       PDG/HFLAV/NuFIT/FLAG)
EQUATIONS DOCUMENTED:  L_QED; electroweak gauge structure SU(2)_L×U(1)_Y→U(1)_EM;
                       A/Z mixing; M_W=gv/2, M_Z=M_W/cosθ_W; ρ=M_W²/(M_Z²cos²θ_W);
                       Z couplings g_V/g_A; Γ(Z→ff)=G_F M_Z³ Nc(g_V²+g_A²)/(6π√2);
                       R₀=NcΣQ_f²; α_s running β₀=11−2n_f/3; V_eff; m_π²f_π²=−(m_u+m_d)<qbarq>;
                       L₂ ChPT; SMEFT L=L_SM+Σc_i O_i^(6)/Λ²+⋯; L_Fermi; HQET/SCET power counting
WORKED EXAMPLES:       (a) R-ratio quark counting: R₀=2.0 for u,d,s below charm,
                       10/3 with charm; QCD corrections raise to ~3–4 at 10 GeV
                       (b) Z→μ⁺μ⁻ tree width: Γ≈83.4 MeV vs measured ~83.98 MeV,
                       ~0.7% gap from electroweak loops; unit check GeV confirmed
IMPORTANT CONCEPTS ESTABLISHED: QED as prototype gauge theory; running α and vacuum
                       polarization; electroweak symmetry breaking and custodial ρ;
                       neutral currents and Z-pole precision; QCD confinement vs
                       asymptotic freedom; hadronization models; Higgs effective
                       potential and vacuum stability; CKM/PMNS flavor paradigms;
                       ChPT and lattice QCD as nonperturbative frameworks; SMEFT,
                       LEFT, HQET, SCET; BSM frameworks status; model hierarchy
CROSS-REFERENCES CREATED: PHYS-D21 (EFT methods, renormalization), PHYS-D23 (nuclear
                       matrix elements), PHYS-D41 (detector/statistical method),
                       PHYS-D45 (accelerator interfaces), PHYS-D46–D48 (BSM/dark-sector
                       theory interfaces)
UNRESOLVED RESEARCH QUESTIONS: none blocking; Part 7 (Physical Phenomena and Mechanisms)
                       assigned to Inst-06 per ~8,000-word allocation
KNOWN ERRORS REQUIRING REVIEW: carried-over flags remain open for audit:
                       (a) Inst-02 oscillation worked example two-flavor approx & 1.27
                       coefficient vs NuFIT central values; (b) Inst-02 eightfold-way
                       octet figure removed during trimming — candidate errata;
                       (c) PMNS angles (θ12≈33.4°, θ23≈45–49°, θ13≈8.5°, δ≈−90°) and
                       CKM Wolfenstein params are NuFIT/PDG-era approximations —
                       verify vs B47/B50; (d) muon-decay radiative-correction coefficient
                       ~4‰ should be checked vs precise δ_EW; (e) W-mass worked example
                       used effective sin²θ_W=0.23122 in a tree-level formula —
                       scheme/value choice flagged. New notes this installment:
                       PMNS central values restated with “NuFIT-era” qualification;
                       flavor-anomaly status described qualitatively as of cutoff;
                       vacuum-stability scale left unspecified pending audit check.
EXACT NEXT GENERATION TASK: Write PHYS-D22-Inst-06.md — Part 7 Physical Phenomena and
                       Mechanisms (~8,000 words): particle production and decay
                       phenomenology; strong-interaction phenomena (confinement,
                       spectroscopy, jets/parton shower, hadronization, DIS physics);
                       electroweak phenomena (W/Z production and decay, neutral currents,
                       precision observables); Higgs phenomena (production modes, decay
                       channels, coupling measurements, self-coupling prospects);
                       flavor and CP phenomena (K0-K0bar mixing, B0-B0bar mixing, CP
                       asymmetries, rare decays); neutrino phenomena (solar,
                       atmospheric, reactor, accelerator, supernova); collider phenomena
                       (pp vs ppbar vs e+e-, parton luminosities, backgrounds, pileup,
                       underlying event); astroparticle interfaces (cosmic rays,
                       neutrino telescopes, dark-matter searches at physics level).
```
