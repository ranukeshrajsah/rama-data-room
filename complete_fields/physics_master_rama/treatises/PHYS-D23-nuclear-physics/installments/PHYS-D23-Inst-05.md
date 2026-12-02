---
title: "PHYSICS DOMAIN 23 — NUCLEAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/installments/PHYS-D23-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D23
department: "V — Quantum and Fundamental Physics"
domain_number: 23
domain_title: Nuclear Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "(updated in continuity record at end of file)"
completion_status: "IN PROGRESS — Installment 5 of 10 planned (see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
primary_subjects: "Mathematical foundations of nuclear physics (completion: decay theory, data evaluation, numerical methods); fundamental laws, conservation laws, nuclear mass systematics, structure equations"
related_domains: "PHYS-D03, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D26, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D45"
---
# PHYSICS DOMAIN 23 — NUCLEAR PHYSICS

```
DOCUMENT ID:            PHYS-D23
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          23
DOMAIN TITLE:           Nuclear Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      (updated in continuity record at end of file)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 10 planned (see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics (tunneling/WKB, perturbation theory, selection rules), statistical mechanics (Maxwell–Boltzmann distributions, detailed balance), least-squares fitting and uncertainty propagation; Parts 1–4 of this treatise
PRIMARY SUBJECTS:       Mathematical foundations of nuclear physics (completion: decay theory, data evaluation, numerical methods); fundamental laws, conservation laws, nuclear mass systematics, structure equations
RELATED DOMAINS:        PHYS-D03, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D26, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D45
MATHEMATICAL REQUIREMENTS: WKB tunneling; Gamow penetrability; Fermi/Gamow–Teller operators; phase-space integrals and ft values; Weisskopf evaporation; weighted least squares; Fermi-gas and constant-temperature level densities; Maxwellian-averaged reaction rates; reciprocity theorem; SEMF; Woods–Saxon; Nilsson; BCS pairing gap; rotational/vibrational spectra
EXPERIMENTAL REQUIREMENTS: None assumed; measurement methods documented in Part 8
PRIMARY SOURCES:        Gamow 1928; Gurney–Condon 1928; Geiger–Nuttall 1912; Fermi 1933; Bethe–Weizsäcker 1935; Gilbert–Cameron 1965; Caughlan–Fowler 1988; AME2020; NUBASE2012
SECONDARY SOURCES:      Blatt–Weisskopf; Krane; Wong; Heyde; Bohr–Mottelson; Ring–Schuck; Preston–Bhaduri; Satchler; Vandenbosch–Huizenga; Fröbrich–Lipperheide; Caurier et al.; Bender–Heenen–Reinhard; Clayton
KNOWN LIMITATIONS:      Installments 6–10 pending; Parts 4 (complete), 5 (§§5.1–5.3 done; §§5.4–5.6 deferred to Inst-06), 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D23-Inst-06.md (Part 5 §§5.4–5.6: reaction and decay equations plus the equation catalog)
```

**Installment:** 05 · **Parts covered:** Part 4 §§4.5–4.7 (completion of mathematical foundations: decay-theory mathematics, data/evaluation mathematics, numerical methods) and Part 5 §§5.1–5.3 (conservation laws, nuclear mass systematics, structure equations) · **Evidence classification:** Level A–E tags applied inline with source keys [D23-Bnn] per `plan/BIBLIOGRAPHY.md`.

---

# PART 4 (CONCLUSION) + PART 5 — MATHEMATICAL FOUNDATIONS, THEN FUNDAMENTAL LAWS

## Installment 5: Decay/evaluation mathematics, numerical methods, conservation laws, mass systematics, and structure equations

*(Installment 4 built the mathematical machinery of nuclear structure and reactions (§§4.1–4.4). This installment completes Part 4 with the mathematics of decay theory, nuclear-data evaluation, and computational methods, then opens Part 5 — the catalog of the field's fundamental laws, mass systematics, and structure equations. §§5.4–5.6 (reaction equations, decay equations, equation catalog) complete Part 5 in Installment 6.)*

## 4.5 Decay theory mathematics

### 4.5.1 WKB barrier penetration for α decay; the Geiger–Nuttall law

α decay is the paradigm of quantum tunneling: a preformed α particle (or cluster) inside the nucleus tunnels through the Coulomb barrier of the daughter nucleus. Gamow (1928) and, independently, Gurney and Condon (1928) gave the first quantum-mechanical account, resolving the paradox that classical nuclei could never emit α particles with the observed energies (Level A for the historical result; src: [D23-B13]; [D23-B14]).

The decay constant follows from the WKB penetrability through the Coulomb barrier. With the α–daughter potential *V*(*r*) = *Z*_d*e*²/(4πε₀*r*) (plus the short-range nuclear attraction that defines the inner turning point *r*₁ ≈ *R*), the action integral is

$$G = \frac{2}{\hbar}\int_{r_1}^{r_2}\sqrt{2\mu\left(\frac{Z_d e^2}{4\pi\varepsilon_0 r} - E_\alpha\right)}\,dr,$$

where *μ* ≈ *m*_α*M*_d/(*m*_α + *M*_d) is the reduced mass, *E*_α the α kinetic energy, and *r*₂ = *Z*_d*e*²/(4πε₀*E*_α) the outer classical turning point (Level B; src: [D23-B13]; [D23-B14]; [D23-B80]). The integral is elementary (substitute *u* = √*r*), giving the **Gamow factor**

$$G \approx \frac{2\pi Z_d e^2}{4\pi\varepsilon_0\hbar}\sqrt{\frac{2\mu}{E_\alpha}}\left[\arccos\sqrt{\frac{r_1}{r_2}} - \sqrt{\frac{r_1}{r_2}\left(1-\frac{r_1}{r_2}\right)}\right] \;\xrightarrow{\;r_1\ll r_2\;}\; \frac{4Z_d e^2}{4\pi\varepsilon_0\hbar}\sqrt{\frac{\mu}{2E_\alpha}}\left(\frac{\pi}{2} - 2\sqrt{\frac{r_1}{r_2}}\right),$$

or, in the common leading-order form, *G* ≈ 2π*η* with the **Sommerfeld parameter** η = *Z*_d*e*²/(4πε₀*ℏ*v*_rel), *v*_rel the relative velocity — the same barrier-penetration mathematics as fusion (§4.4.5) with the roles of projectile and target reversed (Level B; src: [D23-B13]; [D23-B22]).

The decay constant is λ = *f*·*P*·ν, where *f* is the α-preformation probability (a nuclear-structure factor, typically 10⁻²–10⁻¹ for actinides — the largest theoretical uncertainty in α-decay systematics, Level C), *P* = *e*^{−G} the penetrability, and ν ≈ *v*/(2*R*) a nuclear frequency of order 10²¹–10²² s⁻¹. Taking logarithms and grouping slowly varying terms yields the empirical **Geiger–Nuttall law** (1912), originally a linear fit of range versus half-life:

$$\log_{10} T_{1/2} = a(Z_d) + b\,\frac{Z_d}{\sqrt{Q_\alpha}}, \qquad b \approx 1.66\ \mathrm{MeV}^{1/2},$$

with *a* slowly dependent on daughter *Z* and nuclear radius; modern fits use *b* ≈ 1.5–1.7 MeV^{1/2} and *a* ≈ −52 to −56 for even–even emitters (Level A for the empirical law; Level B for the WKB derivation; src: [D23-B2]; [D23-B13]; [D23-B14]; [D23-B91]). The law compresses ~25 orders of magnitude of half-lives onto a straight line because *G* ∝ *Z*_d/√*E*_α and *E*_α ≈ *Q*_α — a change of a few hundred keV in *Q* changes the half-life by orders of magnitude. Its precision is limited by the preformation factor *f* and by nuclear-structure effects (deformation enhances penetration for favored orientations; odd-*A* emitters show hindrance factors of 10–10³ relative to even–even neighbors) (Level B; src: [D23-B91]; [D23-B80]).

The same barrier-penetration framework extends to **cluster radioactivity** — the emission of clusters heavier than α (¹⁴C from ²²³Ra, ²⁴Ne from ²³⁰U, ²⁸Mg, ³²Si emitters) — where the Geiger–Nuttall systematics survive but the preformation probability falls roughly exponentially with cluster mass, reflecting the increasing cost of assembling *A*_c nucleons into a cluster at the nuclear surface (Level B; src: [D23-B91]; [D23-B80]). In the limit of symmetric mass split the formalism connects smoothly to **spontaneous fission**, where the barrier is not Coulombic but the fission barrier of Part 7 §7.3 and the WKB action is evaluated on the multidimensional potential-energy surface (Level B; src: [D23-B22]; [D23-B91]). Deformed emitters add an orientation dependence: the penetration integral must be averaged over the daughter orientations, and favored decay to rotational bandheads of the daughter produces characteristic fine structure in α spectra — a direct probe of nuclear deformation (Level A for the spectroscopy; Level B for the theory; src: [D23-B91]; [D23-B44]).

**Worked example — Geiger–Nuttall systematics for two uranium isotopes.** (Level A; half-lives from NUBASE2012 [D23-B44] and AME2020 [D23-B45]; coefficients from standard texts [D23-B80]; [D23-B86].)

*Given:* ²³⁸U (daughter ²³⁴Th, *Z*_d = 90) has *Q*_α = 4.270 MeV and *T*_½ = 4.468 × 10⁹ yr; ²³⁴U (daughter ²³⁰Th, *Z*_d = 90) has *Q*_α = 4.858 MeV and *T*_½ = 2.455 × 10⁵ yr.

*Check the law:* log₁₀*T*½(²³⁸U) = log₁₀(4.468×10⁹) = 9.650; log₁₀*T*½(²³⁴U) = log₁₀(2.455×10⁵) = 5.390. The slope between the two points:

$$b = \frac{9.650 - 5.390}{90/\sqrt{4.270} - 90/\sqrt{4.858}} = \frac{4.260}{43.53 - 40.83} = \frac{4.260}{2.70} \approx 1.58\ \mathrm{MeV}^{1/2},$$

consistent with the canonical *b* ≈ 1.6 MeV^{1/2} (Level A; src: [D23-B80]; [D23-B86]). *Unit check:* *Z*_d/√*Q* has units MeV^{−1/2}, so *b* must carry MeV^{1/2}; the fitted value does. *Physical reading:* the 588 keV increase in *Q*_α shortens the half-life by a factor of ~1.8×10⁴ — the exponential sensitivity of barrier penetration. *Application:* the same formalism describes cluster radioactivity (¹⁴C, ²⁴Ne emitters) where the preformation probability drops catastrophically with cluster size, and spontaneous fission where the "barrier" is replaced by the fission barrier of Part 7 §7.3.

**Figure 6** (description): Geiger–Nuttall systematics plot. Horizontal axis: *Z*_d/√*Q*_α in MeV^{−1/2} (range ~35–55); vertical axis: log₁₀*T*½ in years (range ~−2 to +10, log scale). Data points for even–even α emitters across the chart fall on a narrow band with slope *b* ≈ 1.6 MeV^{1/2}; even–odd and odd–odd emitters plot systematically above the even–even band (hindered by unpaired-nucleon blocking), and the uranium isotopes ²³⁸U and ²³⁴U from the worked example are annotated. A second panel shows the WKB penetrability *P* = *e*^{−G} versus *E*_α for a fixed *Z*_d: an exponential rise spanning ~20 orders of magnitude between 4 and 9 MeV, illustrating why small *Q*_α changes produce enormous half-life changes.

### 4.5.2 β decay: Fermi and Gamow–Teller operators; ft values; forbiddenness

β decay is a weak-interaction process governed by Fermi's golden rule with the weak Hamiltonian expanded in multipoles. For allowed transitions the leading operators are the **Fermi operator** *O*_F = Σ_k τ_±(k) (an isospin ladder that converts a neutron to a proton without spin flip) and the **Gamow–Teller operator** *O*_GT = Σ_k σ_k τ_±(k) (spin-flip allowed; σ are Pauli matrices) (Level A; src: [D23-B4]; [D23-B80]; [D23-B89]). Selection rules: Fermi 0⁺→0⁺ within an isospin multiplet with *B*(*F*) = |*M*_F|² = *T*(*T*+1)−*T*_z*T*_z′; Gamow–Teller Δ*J* = 0, ±1 (no 0→0), Δ*T* = 0, ±1, parity unchanged. Forbiddenness classes — first-forbidden (parity change, unique shapes in Kurie plots), second-forbidden, etc. — are labeled by the lepton partial wave (*l* = 0 allowed, *l* = 1 first forbidden, …) and suppress rates by powers of (*W*_0/*m*_e*c*²)² ≈ (endpoint/511 keV)² per forbiddenness (Level A; src: [D23-B4]; [D23-B80]).

The decay rate factorizes as λ = ln 2·*f*·*B*, where the **phase-space factor** *f* is the Fermi integral

$$f(Z,W_0) = \int_1^{W_0} F(Z,W)\,(W_0 - W)^2\, p\, W\, dW, \qquad p = \sqrt{W^2-1},$$

with *W* the electron total energy in units of *m*_e*c*², *W*₀ the endpoint energy, and *F*(*Z*, *W*) the Fermi function correcting for the Coulomb distortion of the outgoing β (Level A; src: [D23-B4]; [D23-B80]; [D23-B82]). Because *f* contains all the kinematics, the **comparative half-life** *ft* = *f*·*T*_½ isolates the nuclear matrix element. The master relation is

$$ft = \frac{K}{g_V^2 B(F) + g_A^2 B(GT)}, \qquad K = \frac{2\pi^3 \hbar^7 \ln 2}{m_e^5 c^4} \approx 6147\ \mathrm{s},$$

with *g*_V ≈ 1.0 and the effective axial coupling *g*_A ≈ 1.27 quenched to ≈ 1.0–1.1 in nuclei by many-body correlations (Level A; src: [D23-B4]; [D23-B80]; [D23-B89]). Superallowed 0⁺→0⁺ Fermi decays have *B*(*F*) = 2 and *ft* ≈ 3070 s; allowed Gamow–Teller decays typically span *ft* ≈ 10³–10⁵ s, with large *ft* indicating forbiddenness or small matrix elements (Level A; src: [D23-B44]; [D23-B80]).

The experimental implementation deserves comment because it illustrates the theory–data interface of Part 8. The endpoint energy *W*₀ is extracted from the shape of the β spectrum — the Kurie plot, √[*N*(*p*)/(*pF*(*Z*.*W*))] versus *W*, which is linear for allowed decays and curves for forbidden ones — or, for precision work, from Penning-trap Q_EC measurements combined with the spectrum fit (Level A; src: [D23-B70]; [D23-B86]). Forbidden transitions have characteristic spectral shapes (unique first-forbidden spectra carry an extra factor of *p*² + *q*² in the shape function, where *q* is the neutrino momentum) that allow forbiddenness classification even without resolving individual γ rays (Level A; src: [D23-B4]; [D23-B80]). The same *ft* systematics govern electron-capture competition at high *Z* (EC dominates over β⁺ for *Z* ≳ 60 because the captured electron wavefunction overlaps the nucleus while positron emission pays a Coulomb penalty) and pure electron-capture transitions in highly charged ions, where bound-state EC becomes a precision probe of weak couplings (Level A; src: [D23-B4]; [D23-B89]).

**Worked example — superallowed Fermi transition ft value.** (Level A; constants CODATA 2022 [D23-B102] as tabulated in [D23-B80]; [D23-B86].)

*Given:* a superallowed 0⁺→0⁺ Fermi β transition between isobaric-analog states (*T* = 1 → *T* = 1) has *B*(*F*) = *T*(*T*+1) − *T*_z*T*_z′ = 2 for the relevant *T*_z = 0→−1 member (the isospin Clebsch–Gordan factor squared), *g*_V = 1.0, *K* = 6147 s.

*Compute:* ft = *K*/(*g*_V²*B*(*F*)) = 6147/(1.0 × 2) = 3073.5 s ≈ 3.07 × 10³ s. *Check:* measured superallowed ft values cluster at 3070–3080 s (e.g., ¹⁰C, ¹⁴O, ²⁶mAl, ³⁴Cl, ³⁸mK, ⁴²Sc, ⁴⁶V, ⁵⁰Mn, ⁵⁴Co, ⁶²Ga, ⁷⁴Rb — the classic set used for *V*_ud extraction) (Level A; src: [D23-B80]; [D23-B86]; [D23-B44]). *Unit check:* *K* has units of seconds (it is 2π³ℏ⁷ln2/(*m*_e⁵*c*⁴), a phase-space-weighted rate constant), *B*(*F*) dimensionless, so ft is in seconds — as tabulated. *Physical reading:* the near-constancy of ft across the chart is the empirical proof that these are pure Fermi transitions with a universal vector coupling; deviations of a few parts in 10³ carry information about isospin breaking and radiative corrections. *Application:* *V*_ud from superallowed ft values is a key input to CKM unitarity tests — a nuclear-physics input to particle physics (Level A; cross-ref D22).

### 4.5.3 Statistical decay: Weisskopf evaporation, γ competition, and detailed balance

When a compound nucleus is formed at excitation *E*_x (Part 4 §4.4.3; Part 7 §7.2.3), it decays statistically through a competition of channels: neutron, proton, α emission, γ-ray cascades, and (rarely) fission. The statistical model treats the decay as evaporation from a compound system in thermal equilibrium.

The **Weisskopf single-particle estimate** gives the γ-emission width for a multipole-*L* transition of energy *E*_γ:

$$\Gamma_\gamma(WL) \approx \frac{8(L+1)}{L[(2L+1)!!]^2}\left(\frac{E_\gamma}{\hbar c}\right)^{2L+1}(\hbar c)\,R^{2L},$$

with *R* ≈ 1.2*A*^{1/3} fm the nuclear radius — a single-particle benchmark that collective giant resonances exceed by orders of magnitude (§3.3.6) (Level A; src: [D23-B82]; [D23-B83]). For particle evaporation, the Weisskopf spectrum for emission of a particle of kinetic energy ε is

$$N(\varepsilon)\,d\varepsilon \propto \varepsilon\,\sigma_{\mathrm{inv}}(\varepsilon)\,\rho(E_f)\,e^{-\varepsilon/T}\,d\varepsilon,$$

where ρ(*E*_f*) is the level density of the residual nucleus at *E*_x − *S* − ε, *S* the separation energy, *T* the nuclear temperature, and σ_inv the inverse-reaction cross section — the connection to detailed balance (Level B; src: [D23-B82]; [D23-B41]; [D23-B42]).

The competition between γ and particle emission is decided by comparing widths: Γ_γ versus Γ_n, Γ_p, Γ_α, computed from transmission coefficients *T*_l (the same optical-model quantities of §4.4.3). The hierarchy is energy-dependent: near the particle-emission thresholds the level density of the residual nucleus is low and Γ_γ dominates — producing the famous discrete γ cascades of isolated resonances — while tens of MeV above threshold the phase space for neutron emission overwhelms γ emission by orders of magnitude and the decay becomes a particle-evaporation cascade (Level B; src: [D23-B82]; [D23-B41]). Pre-equilibrium emission — particles emitted before full thermalization — modifies the high-energy tails of the spectra and is treated in modern codes by exciton or geometry-dependent hybrid models (Level B; src: [D23-B92]; [D23-B91]). Detailed balance — the reciprocity relation connecting a decay width Γ_{c→c′} to the cross section of the inverse reaction σ_{c′→c} — guarantees microscopic reversibility and is the foundation of Hauser–Feshbach calculations; it is derived formally in §4.6.3 and §5.1.3 (Level A; src: [D23-B26]; [D23-B27]; [D23-B82]).

## 4.6 Data/evaluation mathematics

### 4.6.1 Least-squares mass evaluation: the AME procedure

The **Atomic Mass Evaluation** (AME; latest AME2020 [D23-B45]) determines the ~3,400 measured and ~8,700 estimated atomic masses from ~200,000+ experimental input relations — mass doublets and multiplets, Penning-trap cyclotron-frequency ratios, storage-ring mass spectrometry, (n,γ), (p,γ), β-endpoint energies, and reaction Q-values (Level A; src: [D23-B45]; [D23-B70]; [D23-B71]).

Each measurement provides a linear constraint on the unknown masses: a mass doublet gives *M*(*A*) − *M*(*A*′) = const.; a Penning-trap ratio gives *M*(*A*₁)/[*M*(*A*₂) + *m*_e] = *ν*_c2/*ν*_c1; a reaction Q-value gives a signed sum of mass differences. The full system is **overdetermined** — far more equations than unknowns — and is solved by **weighted least squares**: minimize

$$\chi^2 = \sum_i \frac{(y_i - \mathbf{a}_i\cdot\mathbf{m})^2}{\sigma_i^2},$$

where *y*_i are the measured quantities, **a**_i the coefficient vectors, **m** the mass vector, and σ_i the experimental uncertainties. The solution is the normal-equations system ( **A**ᵀ**W****A** )**m** = **A**ᵀ**W****y** with **W** = diag(1/σ²_i); the covariance matrix ( **A**ᵀ**W****A** )⁻¹ gives the evaluated uncertainties, and the residuals are examined for inconsistent or mismeasured inputs (Level A; src: [D23-B45]; [D23-B44]). The resulting mass excesses Δ = (*M* − *A*u)*c*² are quoted in µeV or keV, with sub-keV precision for the best Penning-trap masses and "#"-flagged extrapolated values for unmeasured nuclides (Level A; src: [D23-B45]; [D23-B99]). The same machinery evaluates decay energies, separation energies, and Q-values — which is why AME is the single most-cited data product of nuclear physics.

Two features of the evaluation deserve emphasis. First, **consistency checking** is built into the procedure: each input relation is compared against the solution, and discrepant measurements are flagged or down-weighted — the evaluation is as much a metrology audit as a fit. Second, **isomeric states** are treated as separate "nuclides" with their own masses: each long-lived isomer (e.g., ¹⁸⁰mTa, the only naturally occurring nuclear isomer) receives an independent mass entry, since isomer excitation energies enter Q-values for isomeric decays and reactions (Level A; src: [D23-B44]; [D23-B45]; [D23-B49]). For unmeasured nuclides, AME extrapolates using trends in the residuals of the smooth mass surface plus local Garvey–Kelson-type relations between neighboring masses — estimates that carry larger, honestly flagged uncertainties and which the "#" convention marks (Level A; src: [D23-B45]; [D23-B44]). Decay and structure data parallel to the masses are evaluated in **NUBASE2012** [D23-B44] (half-lives, branching ratios, spins, parities) and **ENSDF/NuDat** [D23-B99] (level schemes, γ transitions), with EXFOR [D23-B99] archiving the raw experimental cross sections and yields that the evaluators draw upon.

### 4.6.2 Level density models: Fermi gas, constant temperature, back-shifted, Gilbert–Cameron

The **nuclear level density** ρ(*E*_x*, *J*, π) — the number of states per unit excitation energy — is the input that converts transmission coefficients into Hauser–Feshbach cross sections (§4.4.3) and governs statistical decay (§4.5.3). Its energy dependence is dominated by the entropy of a Fermi gas of *A* nucleons.

The canonical **Fermi-gas model** (Bethe 1936–37; developed in [D23-B24]) gives, for an even–even nucleus,

$$\rho(E_x) \approx \frac{\sqrt{\pi}}{12}\frac{e^{2\sqrt{aE_x}}}{a^{1/4}E_x^{5/4}}, \qquad a \approx \frac{A}{8}\ \mathrm{MeV}^{-1},$$

where *a* is the level-density parameter, empirically *a* ≈ *A*/8–*A*/10 MeV⁻¹ with shell and pairing corrections (Level B; src: [D23-B24]; [D23-B41]; [D23-B42]). At low excitation the constant-temperature form ρ ∝ *e*^{*E*/*T*} with *T* ≈ 0.5–1 MeV fits data better; the **Gilbert–Cameron composite model** joins the two regimes smoothly at a matching energy *E*_m where the Fermi-gas and constant-temperature densities and their derivatives agree (Level B; src: [D23-B41]; [D23-B42]). The **back-shifted Fermi gas** (Egidy–Ignatyuk) improves the fit by replacing *E*_x with *E*_x − Δ − δ, where Δ is a pairing shift and δ a shell correction — effectively starting the level-density count above the paired ground state (Level B; src: [D23-B41]; [D23-B42]). Microscopic level densities computed from the same shell-model or HFB machinery that produces the spectra (§4.3, §4.2.3) now achieve accuracy within a factor of ~2–3 across the chart, replacing global systematics for precision applications (Level B; src: [D23-B79]; [D23-B58]). The full level density is a function ρ(*E*_x*, *J*, π): the spin dependence is carried by a spin-cutoff factor exp[−(*J*+½)²/2σ²] with σ² ≈ ℑ*T*/ℏ², so high-spin channels open only at high excitation — this is why isomeric high-*J* states decay preferentially by γ cascades and why the spin distribution of fission fragments depends on the scission configuration (Level B; src: [D23-B41]; [D23-B91]; [D23-B39]). Parity is split approximately equally at high excitation but lopsided at low excitation, a detail that matters for γ-decay competition calculations (Level B; src: [D23-B82]). The experimental calibration of ρ comes from counting resolved levels at low *E*_x*, from the spacing of s-wave neutron resonances (which measure ρ directly at the neutron separation energy), and from γ-strength-function measurements (Level A; src: [D23-B48]; [D23-B62]).

### 4.6.3 Reaction-rate integration: Maxwellian averages, reverse rates, and the reciprocity theorem

Astrophysical reaction rates require thermally averaged cross sections. For a charged-particle reaction *a* + *A* → *b* + *B*, the cross section at low energy is σ(*E*) = *S*(*E*)*e*^{−2πη}/*E* with the astrophysical **S-factor** *S*(*E*) slowly varying and η the Sommerfeld parameter of §4.5.1 (Level A; src: [D23-B22]; [D23-B34]). The **Maxwellian-averaged reaction rate** per pair of particles is

$$\langle \sigma v \rangle = \left(\frac{8}{\pi\mu}\right)^{1/2}(kT)^{-3/2}\int_0^\infty \sigma(E)\,E\,e^{-E/kT}\,dE,$$

with *μ* the reduced mass; in terms of the S-factor this becomes an integral weighted by *S*(*E*)*e*^{−2πη}*e*^{−*E*/*kT*} — the product of the quantum tunneling probability and the Boltzmann factor, peaked at the Gamow window *E*₀ ≈ [ (πα*Z*_a*Z*_A*kT*)² μ*c*²/2 ]^{1/3} (Level A; src: [D23-B34]; [D23-B95]). The resulting rate *N*_A⟨σ*v*⟩ in cm³ mol⁻¹ s⁻¹ is the quantity tabulated in libraries — NACRE [D23-B34], STARLIB, REACLIB — that stellar models consume (Level A; src: [D23-B34]; [D23-B48]).

For reactions in both directions — capture and photodisintegration being the canonical pair — the **principle of detailed balance** fixes the reverse rate without new measurements. The reciprocity theorem relates the cross sections of a reaction and its inverse:

$$\frac{\sigma_{ab\to cd}}{\sigma_{cd\to ab}} = \frac{g_c g_d}{g_a g_b}\frac{p_{cd}^2}{p_{ab}^2},$$

where *g* are spin statistical weights and *p* the center-of-mass momenta; equivalently, the stellar rates satisfy *N*_A⟨σ*v*⟩_{forward}/*N*_A⟨σ*v*⟩_{reverse} ∝ exp(*Q*/*kT*) × (partition-function ratio), with *Q* the reaction Q-value from AME (§4.6.1). This is the same microscopic reversibility that underlies §4.5.3: a decay width is an inverse cross section at detailed balance (Level A; src: [D23-B26]; [D23-B34]; [D23-B95]).

Real reaction rates are sums over mechanisms: a **non-resonant** (direct/semi-direct) contribution smooth in *E*, a **resonant** contribution from isolated compound-nucleus levels treated by R-matrix or Hauser–Feshbach, and subthreshold-resonance tails that dominate at stellar temperatures — the reason charged-particle rates near stability can be extrapolated from transfer-reaction spectroscopic factors via the surrogate method (§4.4.4; [D23-B40]) when direct measurement is impossible (Level B; src: [D23-B40]; [D23-B34]; [D23-B48]). The libraries encode these as temperature-dependent REACLIB seven-parameter fits, and their uncertainties — typically factors of 1.5–3 for charged-particle reactions — propagate directly into nucleosynthesis predictions and are a dominant error source in r-process calculations (Level B; src: [D23-B36]; [D23-B37]; [D23-B48]).

## 4.7 Numerical methods used in nuclear physics

*(Detailed algorithms → PHYS-D42; this section catalogs the method families and their nuclear applications.)*

**Shell-model codes.** The m-scheme Lanczos diagonalization of §4.3.1 is implemented in production codes — NuShellX, KSHELL, BIGSTICK, and successors — that distribute the Hamiltonian–vector product over thousands of cores; dimensions reach ~10⁹–10¹⁰ Slater determinants for mid-shell nuclei (Level B; src: [D23-B79]; [D23-B65]). Importance truncation and extrapolation schemes (IT-NCSM, NCSM with importance-selected basis) extend the reach toward heavier systems (Level B; src: [D23-B65]; [D23-B67]).

**Mean-field solvers.** HFB and HF equations (§4.2.3) are solved self-consistently on 3-D Cartesian meshes (SkyAx, ev8) or in harmonic-oscillator bases (HFBTHO), with Skyrme/Gogny functionals; the resulting quasiparticle spectra feed QRPA strength functions (Level B; src: [D23-B58]; [D23-B57]).

**Reaction codes.** Statistical Hauser–Feshbach codes — EMPIRE, TALYS, GNASH, CoH, CCONE — compute cross sections and double-differential spectra from optical potentials, level densities (§4.6.2), and transmission coefficients, and are benchmarked against EXFOR/ENDF evaluations (Level A for existence; Level B for accuracy claims; src: [D23-B40]; [D23-B47]; [D23-B48]). Coupled-channels and direct-reaction codes — FRESCO, ECIS, TWOFNR — solve the multi-channel Schrödinger equations of §4.4.2–4.4.4 (Level B; src: [D23-B90]; [D23-B92]). Fission-dynamics codes implement time-dependent generator-coordinate or Langevin/SMF treatments of the descent from saddle to scission (Level B; src: [D23-B91]; [D23-B94]).

**Monte Carlo methods.** Monte Carlo Hauser–Feshbach (MC-HF) codes — FREYA, CGMF, CoH variants — sample decay sequences event-by-event, reproducing fission-fragment mass/energy distributions and prompt-neutron correlations without factorization approximations (Level B; src: [D23-B91]; [D23-B39]). Auxiliary Monte Carlo methods cover γ cascades (DICEBOX) and detector response (GEANT4-class) (Level B; src: [D23-B96]).

**Ab initio and emergent methods.** No-core shell model, coupled-cluster, and quantum Monte Carlo (§4.2.1) solve the χEFT Hamiltonian essentially exactly for *A* ≲ 40–100; their cost scaling — factorial for NCSM, polynomial for CC, exponential for QMC in system size — defines the current computational frontier (Level B; src: [D23-B65]; [D23-B66]; [D23-B67]). Tensor-network methods (DMRG and matrix-product states) have recently been applied to medium-mass nuclei with pairing and deformation, an active research direction whose accuracy is still being established (Level C; src: [D23-B79]; [D23-B58]). Across all families, uncertainty quantification — sensitivity analysis of functionals, χEFT truncation estimates, model-space extrapolations — is now a first-class numerical output rather than an afterthought (Level B; src: [D23-B63]; [D23-B64]).

Two cross-cutting trends define the current generation of nuclear codes. **Exascale parallelism** has shifted the bottleneck from arithmetic to memory and I/O: the largest shell-model calculations are memory-bound sparse-matrix-vector products, motivating matrix-free algorithms and GPU ports (Level B; src: [D23-B79]; [D23-B65]). **Surrogate and emulation models** — Gaussian processes and neural networks trained on expensive calculations — now interpolate mass tables, level densities, and fission fragment yields at negligible cost, enabling Monte Carlo propagation of model uncertainties through reaction networks that would otherwise be intractable (Level B; src: [D23-B58]; [D23-B40]). The methodological frontier is thus less about any single algorithm than about the pipeline: data evaluation (Part 4 §4.6) → structure calculation (Part 4 §§4.2–4.3) → reaction calculation (§4.4) → astrophysical network integration (§4.6.3) → comparison with experiment (Part 8).

*Part 4 is now complete.*

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

## 5.1 Conservation laws in nuclear processes

### 5.1.1 Exact and approximate conservation laws

Every nuclear process — decay, reaction, fusion, fission — is constrained by conservation laws that divide into exact and approximate classes (Level A; src: [D23-B80]; [D23-B26]).

**Exactly conserved:**

- **Electric charge (proton number) *Z***: the electromagnetic interaction is charge-blind to the strong sector's isospin; *Z* is conserved by strong and electromagnetic processes and only violated by the weak interaction in β decay, EC, and neutrino processes (Level A; src: [D23-B4]; [D23-B80]).
- **Baryon number *A***: conserved by all Standard-Model interactions; in nuclei it appears as the mass number (Level A).
- **Total angular momentum *J***: conserved always, including weak decays where the lepton carries away the difference (Level A).
- **Energy** (total, including rest mass): *E* = Σ*m*ᵢ*c*² + *K*; the basis of Q-values (§5.1.2) (Level A).
- **Linear and angular momentum** of the whole system (Level A).

**Approximately conserved:**

- **Parity π**: conserved by strong and electromagnetic interactions; maximally violated by the weak interaction — which is why parity violation in β decay (§2.5.2; [D23-B4]) and in electron scattering (PREX, §3.1.3) is observable (Level A; src: [D23-B52]; [D23-B4]).
- **Isospin *T***: an approximate symmetry broken by the Coulomb interaction and by the neutron–proton mass difference; *T*_z = (*Z*−*N*)/2 remains exactly conserved because it is equivalent to charge (Level A; src: [D23-B15]; [D23-B16]; [D23-B80]). Isospin selection rules for strong reactions (Δ*T* = 0) are therefore approximate, with violations of a few percent.

Two selection rules deserve explicit statement because they organize spectroscopy. First, **parity conservation** in strong and electromagnetic transitions means that a γ or inelastic transition changes parity only for odd multipolarity (E1, M2, E3, …) — which is why E1 transitions are fast and collective while E2/M1 transitions dominate rotational bands. Second, the **Fermi selection rule** for allowed β decay — 0⁺→0⁺ only, within an isospin multiplet — makes superallowed Fermi decays the cleanest weak-interaction probes known (§4.5.2), while Gamow–Teller Δ*J* ≤ 1 transitions carry the nuclear-structure information (Level A; src: [D23-B4]; [D23-B80]; [D23-B86]).

### 5.1.2 Q-values and the mass-energy balance

The energy released in any nuclear transformation is the **Q-value**

$$Q = \left(\sum_i M_i - \sum_f M_f\right)c^2 = \Delta M\,c^2,$$

computed from atomic masses (electron masses cancel when the reaction conserves charge) via the AME masses of §4.6.1 (Level A; src: [D23-B45]; [D23-B86]). Positive *Q* means exothermic. For a two-body decay the released energy partitions inversely to the masses — the light fragment takes nearly all of it, as in the ²³⁸U α-decay worked example of §3.2.3 (Level A; src: [D23-B44]).

The Q-value budget decomposes into the ingredients of the mass models: *Q* = (volume + surface + Coulomb + asymmetry + pairing + shell terms evaluated for initial minus final nuclei)*. This decomposition is what makes the semi-empirical mass formula predictive — and what shell corrections (§5.2.3) add as the residual. The same *Q* enters reaction kinematics: in a binary reaction *a* + *A* → *b* + *B*, conservation of energy and momentum fixes the outgoing energies uniquely given the scattering angle (two-body kinematics), which is why Q-value tables from AME drive the entire applied nuclear-data chain (Level A; src: [D23-B45]; [D23-B47]).

A useful numerical scale: 1 u of mass-energy corresponds to *c*² ≈ 931.494 MeV, so a mass difference of 1 µu (10⁻⁶ u) corresponds to 0.931 keV — the precision at which modern Penning-trap mass measurements (§4.6.1) determine Q-values for superallowed β decay, where the ft-value extraction requires *Q*_EC to ~keV accuracy (Level A; CODATA 2022 [D23-B102]; src: [D23-B70]; [D23-B45]).

### 5.1.3 Detailed balance and reciprocity for cross sections

Microscopic reversibility — time-reversal invariance of the strong and electromagnetic interactions — imposes a reciprocity relation between any reaction and its inverse (§4.6.3 gave the cross-section form). For cross sections between channels *a* and *b*:

$$\frac{d\sigma_{a\to b}}{d\sigma_{b\to a}} = \frac{k_b^2 (2J_b+1)(2I_b+1)}{k_a^2 (2J_a+1)(2I_a+1)} \times \frac{g_b}{g_a},$$

where *k* are wave numbers and *g* the statistical weights of the channel spin states (Level A; src: [D23-B26]; [D23-B92]). Operationally this means a (n,γ) cross section and its inverse (γ,n) cross section are not independent measurements — one determines the other through detailed balance plus the photon phase-space factor. The same theorem relates β-decay rates to the cross sections of the inverse (ν, e) or (e, ν̄) reactions, and is built into every evaluated nuclear-data library (Level A; src: [D23-B47]; [D23-B48]; [D23-B34]). Detailed balance is thus the formal bridge between decay theory (§4.5, §5.5) and reaction theory (§4.4, §5.4): a decay width is an inverse cross section evaluated at the appropriate energy.

Its practical consequences are broad. **Kirchhoff's law** for γ absorption/emission — σ_abs ∝ *E*_γ³·Γ_γρ — is the detailed-balance statement for radiative transitions, and it converts measured γ-decay widths into photoabsorption cross sections for strength-function evaluations (Level A; src: [D23-B62]; [D23-B82]). In fission, detailed balance constrains the fragment yield distributions through the level densities of the fragments; in astrophysics it closes the reaction network so that every link is bidirectional — which is why a single (n,γ) measurement plus detailed balance can determine the entire (γ,n) photodisintegration rate that governs r-process waiting points (Level B; src: [D23-B34]; [D23-B36]; [D23-B37]).

## 5.2 Nuclear mass systematics

### 5.2.1 The semi-empirical mass formula (Bethe–Weizsäcker)

The binding energy of a nucleus is dominated by smooth, saturating contributions that the **semi-empirical mass formula** (SEMF) captures as a sum of five terms (Weizsäcker 1935 [D23-B6]; Bethe & Weizsäcker [D23-B5]; Level A for the formula's status, Level B for coefficients):

$$B(A,Z) = a_v A - a_s A^{2/3} - a_c \frac{Z(Z-1)}{A^{1/3}} - a_a \frac{(N-Z)^2}{A} + \delta(A,Z),$$

with the standard coefficient set (Krane [D23-B86], fitted to 1970s masses; AME2020-based refits differ by ~10–20% in the surface and asymmetry terms [D23-B55]):

| Term | Physics | Coefficient (Krane [D23-B86]) |
|---|---|---|
| Volume | short-range NN attraction, saturation | *a*_v = 15.75 MeV |
| Surface | fewer neighbors at the surface | *a*_s = 17.8 MeV |
| Coulomb | proton–proton repulsion | *a*_c = 0.711 MeV |
| Asymmetry | neutron–proton kinetic/Fermi-energy cost | *a*_a = 23.7 MeV |
| Pairing | seniority/pairing correlation | *a*_p = 11.18 MeV |

The pairing term is δ = +*a*_p*A*^{−1/2} for even–even, 0 for odd-*A*, −*a*_p*A*^{−1/2} for odd–odd nuclei — the macroscopic echo of the pairing gap of §5.3.3. The Coulomb term uses *Z*(*Z*−1) rather than *Z*² to exclude self-interaction of protons (Level A; src: [D23-B5]; [D23-B6]; [D23-B86]).

The SEMF reproduces binding energies to ~±3 MeV (rms) — i.e., ~0.6% of *B* — which sounds impressive but is far too coarse for Q-value work, since decay Q-values are themselves ~1–10 MeV. Its true power is structural: it explains the valley of stability, the maximum of *B*/*A* ≈ 8.8 MeV near iron, and the systematic trends from which the drip lines and fission energetics follow (Level A; src: [D23-B5]; [D23-B6]; [D23-B24]).

Each term has a simple physical derivation that makes the formula more than a fit. The **volume term** *a*_v*A reflects saturation: in a uniform Fermi gas the binding energy per nucleon is constant, so *B* ∝ *A* until surface effects intervene. The **surface term** −*a*_s*A*^{2/3} corrects for nucleons at the surface missing ~half their neighbors; since surface area ∝ *R*² ∝ *A*^{2/3}, the correction scales as *A*^{2/3} with coefficient ≈ 4π*R*₀²σ where σ is a surface tension ≈ 1 MeV/fm² (Level B; src: [D23-B6]; [D23-B24]). The **Coulomb term** is the electrostatic self-energy of a uniformly charged sphere, *E*_C = (3/5)*Z*²*e*²/(4πε₀*R*) ≈ 0.72*Z*²/*A*^{1/3} MeV for *R* = 1.2*A*^{1/3} fm — the coefficient matches *a*_c within a few percent, a striking consistency check on the liquid-drop picture (Level B; src: [D23-B5]; [D23-B6]). The **asymmetry term** arises because the Pauli principle forces extra neutrons into higher momentum states when *N* ≠ *Z*: a degenerate Fermi gas of *A* nucleons with isospin asymmetry δ = (*N*−*Z*)/*A* has kinetic-energy excess ≈ (*ℏ*²*k*_F²/6*m*)δ²*A*, which evaluates to ≈ 23 MeV·δ²*A* — the origin of *a*_a ≈ 23.7 MeV (Level B; src: [D23-B24]; [D23-B6]). The **pairing term** is the macroscopic residue of the seniority pairing of §5.3.3 — odd–odd nuclei lack one pair's worth of correlation energy (Level B; src: [D23-B5]; [D23-B80]). This semi-analytic foundation is why the SEMF remains the conceptual backbone of mass systematics even though precision mass models have superseded it numerically.

### 5.2.2 The Bethe mass parabola and the β-stability line

For fixed mass number *A*, the SEMF is a quadratic function of *Z* alone — the **Bethe mass parabola**:

$$B(A,Z) = \text{const} + a_a\frac{2Z-N}{A}Z - \left(a_c\frac{1}{A^{1/3}} + \frac{4a_a}{A}\right)Z^2 \;\Rightarrow\; M(A,Z) \approx M_0 + \frac{(Z - Z_\beta)^2}{C(A)},$$

where the minimum of the parabola — the most bound *Z* for that *A*, i.e., β-stability — occurs at

$$Z_\beta(A) = \frac{A}{2 + 0.0157\,A^{2/3}}\ \text{(approximate form; exact form from minimizing the SEMF)},$$

drifting from *N* = *Z* at low *A* to *N*/*Z* ≈ 1.5 at *A* ≈ 208 because the Coulomb term penalizes protons increasingly with mass (Level A; src: [D23-B5]; [D23-B6]; [D23-B24]; [D23-B86]). Each isobaric chain (*A* fixed) forms a parabola: nuclides to the neutron-rich side β⁻-decay toward the minimum, proton-rich ones β⁺/EC toward it, and the horizontal distance from the minimum sets the Q_β of each member (Level A; src: [D23-B86]; [D23-B44]). The even–*Z* and odd–*Z* members form two displaced parabolas separated by twice the pairing energy — the origin of the odd–even effect in β-decay systematics, since odd–odd nuclei sit higher and decay faster in both directions (Level B; src: [D23-B86]; [D23-B80]).

*Check:* for *A* = 208 the formula gives *Z*_β ≈ 208/(2 + 0.0157×208^{2/3}) = 208/(2 + 0.0157×35.3) = 208/2.554 ≈ 81.5 — reproducing the actual β-stability at *Z* = 82 (²⁰⁸Pb, doubly magic) to within one proton. For *A* = 56: *Z*_β ≈ 56/(2 + 0.0157×14.64) = 56/2.230 ≈ 25.1, versus actual *Z* = 26 — again within one unit, the small offset reflecting shell effects the smooth formula cannot see (Level B; approximation check; src: [D23-B86]; [D23-B45]).

**Figure 7** (description): Semi-empirical mass formula and the Bethe parabola. Left panel: binding energy per nucleon *B*/*A* versus mass number *A* for the valley of β-stability — a smooth curve rising from ~7 MeV at *A* ≈ 2 to a broad maximum of ~8.8 MeV near *A* ≈ 56–62 (the iron peak), then declining to ~7.6 MeV at ²³⁸U; experimental AME2020 points shown with error bars, SEMF curve overlaid, and the residual scatter (shell effects) visible as oscillations of ±3 MeV near magic numbers. Right panel: mass parabola for the *A* = 150 isobaric chain — atomic mass *M* versus proton number *Z* for even–*Z* and odd–*Z* members forming two displaced parabolas (the pairing splitting), with the minimum at *Z*_β ≈ 62–63 marking β-stability; arrows indicate β⁻ decay toward the minimum from the neutron-rich side and β⁺/EC from the proton-rich side, with Q_β proportional to the horizontal distance from the minimum.

**Worked example — SEMF binding energy of ⁵⁶Fe.** (Level A; coefficients and method per Krane [D23-B86]; experimental *B* from AME2020 [D23-B45].)

*Given:* ⁵⁶Fe, *A* = 56, *Z* = 26, *N* = 30. SEMF coefficients as in §5.2.1.

*Compute each term (all in MeV):*
- *A*^{1/3} = 56^{1/3} = 3.826; *A*^{2/3} = 14.64; *A*^{−1/2} = 0.1336.
- Volume: 15.75 × 56 = 882.0
- Surface: 17.8 × 14.64 = 260.6
- Coulomb: 0.711 × 26×25/3.826 = 0.711 × 650/3.826 = 120.7
- Asymmetry: 23.7 × (30−26)²/56 = 23.7 × 16/56 = 6.77
- Pairing (even–even): +11.18 × 0.1336 = +1.49

*Sum:* *B*(SEMF) = 882.0 − 260.6 − 120.7 − 6.77 + 1.49 = **495.4 MeV** → *B*/*A* = 8.85 MeV/nucleon. *Experimental:* *B*(⁵⁶Fe) ≈ 492.3 MeV → *B*/*A* ≈ 8.79 MeV/nucleon [D23-B45]. *Check:* the SEMF overbinds by ~3.1 MeV (0.6%), consistent with the formula's rms accuracy — and with the expectation that the doubly magic-ish region of *A* ≈ 56 (*N* = 30, near the *N* = 28 shell closure) carries a shell correction. *Unit check:* every term is coefficient (MeV) × dimensionless function of *A* and *Z* → MeV; dividing by *A* gives MeV/nucleon. *Physical reading:* ⁵⁶Fe sits at the maximum of *B*/*A* — the SEMF correctly predicts the location of the binding-energy peak (the source of iron's cosmic abundance, §2.7.3) even though it cannot capture its exact depth. *Application:* the parabola formalism is the backbone of all Q-value estimates before microscopic corrections are added.

### 5.2.3 Shell corrections and macroscopic–microscopic mass models

The SEMF's residual ~3 MeV scatter is not random: it is dominated by **shell effects** — the bunching of single-particle levels near the Fermi surface at magic numbers, which adds extra binding (a negative shell correction δ*E*_shell) to doubly magic nuclei and reduces it near shell closures for mid-shell nuclei. The **Strutinsky method** (§4.3.4) extracts δ*E*_shell by smoothing the single-particle level spectrum and subtracting the smooth part from the exact sum; the pairing correction δ*E*_pair is treated separately (Level B; src: [D23-B23]; [D23-B58]).

**Macroscopic–microscopic mass models** combine a liquid-drop or HFB macroscopic energy with the Strutinsky shell + pairing corrections evaluated on a deformation grid — the architecture of the finite-range droplet model (FRDM) and its descendants, which achieve rms mass errors of ~0.5–0.7 MeV across the chart (Level B; src: [D23-B54]; [D23-B56]; [D23-B57]). Purely microscopic alternatives — the Duflo–Zuker model [D23-B56] and the UNEDF energy-density-functionals [D23-B55] — reach comparable accuracy without an explicit macroscopic term. The shell-correction structure is what makes mass models predict the *location* of the next magic numbers and the island of stability near *N* ≈ 184 (Level B; src: [D23-B53]; [D23-B54]). All are calibrated to AME2020 [D23-B45] and are tabulated in the mass-model evaluations that feed r-process network calculations (§4.6.3) (Level B; src: [D23-B36]; [D23-B37]).

## 5.3 Structure equations

*(The fundamental equations that generate nuclear structure — each introduced mathematically in Part 4 and collected here as a law-level reference.)*

### 5.3.1 The Woods–Saxon potential and the origin of magic numbers

The mean-field single-particle potential is the **Woods–Saxon** form (Level A; src: [D23-B86]; [D23-B80]; [D23-B43]):

$$U(r) = -V_0\left[1 + \exp\left(\frac{r - R}{a}\right)\right]^{-1}, \qquad R = r_0 A^{1/3},\ a \approx 0.5\ \mathrm{fm},\ r_0 \approx 1.2\ \mathrm{fm},$$

with depth *V*_0 ≈ 50–55 MeV for neutrons, adjusted for protons by a Coulomb term, and a spin–orbit term of the Thomas form

$$V_{so}(r)\,\mathbf{l}\cdot\mathbf{s} = -V_{ls}\,\frac{1}{r}\frac{dU}{dr}\,\mathbf{l}\cdot\mathbf{s} \;\Rightarrow\; \langle V_{so}\rangle = V_{ls}\,\langle \mathbf{l}\cdot\mathbf{s}\rangle \frac{1}{r}\left|\frac{dU}{dr}\right|,$$

which splits each *l* orbital into *j* = *l* ± ½ partners with ⟨**l**·**s**⟩ = [*j*(*j*+1) − *l*(*l*+1) − 3/4]/2. The spin–orbit splitting is strongest at the nuclear surface (where *dU/dr* peaks) and pushes the *j* = *l* + ½ partners down — producing the large gaps at *Z*, *N* = 2, 8, 20, 28, 50, 82, 126 that define the magic numbers (Level A; src: [D23-B17]; [D23-B18]; [D23-B43]; [D23-B86]). The same *j*-ordering underlies the Nilsson diagram of §5.3.2 and the shell corrections of §5.2.3.

### 5.3.2 The Nilsson Hamiltonian

For deformed nuclei the spherical Woods–Saxon is replaced by the **Nilsson Hamiltonian** — an anisotropic harmonic oscillator with spin–orbit and *l*² terms (Level B; developed in §4.3.3; src: [D23-B21]; [D23-B85]):

$$H_{\mathrm{Nilsson}} = H_{\mathrm{osc}} - \kappa\hbar\omega_0\left[2\,\mathbf{l}\cdot\mathbf{s} + \mu\left(l^2 - \langle l^2\rangle_N\right)\right],$$

with deformation-dependent oscillator frequencies ω_⊥, ω_z (volume-conserving ω_⊥²ω_z = ω_0³, ω_0 ≈ 41*A*^{−1/3} MeV) and strength parameters κ ≈ 0.05–0.07, μ ≈ 0.4–0.6 fitted to spherical magic numbers. The eigenvalues *ε*_i(β₂, γ) traced versus deformation produce the Nilsson diagram; levels are labeled by asymptotic quantum numbers [*N n*_z Λ]Ω^π and the Fermi surface's Ω^π content determines the ground-state spin, parity, and moments of deformed nuclei (Level B; src: [D23-B21]; [D23-B85]). The deformation-driving mechanism — down-sloping intruder orbitals from high-*j* shells crossing lower ones — is the microscopic origin of permanent deformation in the rare-earth and actinide regions (Level B; src: [D23-B21]; [D23-B85]; [D23-B83]).

### 5.3.3 The pairing gap and the seniority limit

Nucleons pair in time-reversed orbitals, producing an energy gap 2Δ around the Fermi surface. The empirical pairing gap follows the smooth systematics

$$\Delta \approx \frac{12}{\sqrt{A}}\ \mathrm{MeV} \quad(\text{range } \sim 10–14\ \mathrm{MeV}\cdot A^{-1/2}),$$

extractable from odd–even mass differences via the three-point formula Δ^{(3)}(*n*) = (−1)^n [*M*(*n*+1) − 2*M*(*n*) + *M*(*n*−1)]/2, evaluated along isotopic or isotonic chains from AME2020 masses (Level A; src: [D23-B45]; [D23-B80]; [D23-B86]). In a single *j*-shell with a pure pairing force, the ground state has seniority *v* = 0 and excitation energies follow the seniority formula *E*(*v*) = *G*·*v*/2 + pairing-breaking terms — the limiting case of §4.1.3's quasispin algebra (Level B; src: [D23-B79]; [D23-B80]). The pairing gap controls the moment of inertia (paired nuclei rotate more slowly than rigid estimates — §5.3.4), the odd-even staggering of masses (§5.2.1), and the quasiparticle spectra of odd-*A* nuclei (Level B; src: [D23-B58]; [D23-B83]).

### 5.3.4 Rotational and vibrational spectra

A deformed nucleus with axial symmetry exhibits **rotational bands** built on intrinsic states of good projection *K* on the symmetry axis. The rotational energy formula (Bohr–Mottelson; §4.3.5) is

$$E(I,K) = E_0 + \frac{\hbar^2}{2\mathcal{J}}\left[I(I+1) - K^2\right] + E_{\mathrm{cor}}(I),$$

with moment of inertia ℑ typically 30–60% of the rigid-body value because of pairing and superfluidity (the Thouless–Valatin cranking correction, §4.3.5.2) (Level B; src: [D23-B19]; [D23-B20]; [D23-B83]). For *K* = 0 bands the levels follow *I*(*I*+1) spacing — the signature of a quantum rotor — while *K* ≠ 0 bands show signature splitting from Coriolis coupling (Level B; src: [D23-B83]; [D23-B94]).

Surface vibrations are quantized as phonons of multipolarity *λ* with energies ≈ ℏω_λ ≈ 41*A*^{−1/3}·(some factor of order unity) MeV — quadrupole β and γ vibrations near ~1 MeV in heavy deformed nuclei, octupole modes lower in actinides — built on the same Bohr–Mottelson collective coordinates (Level B; src: [D23-B20]; [D23-B83]). The vibrational phonon number *n* adds *n*ℏω to the bandhead energy, and coupling of rotation to vibration produces the characteristic interleaved band structure of transitional nuclei (Level B; src: [D23-B83]).

---

*Installment 5 ends at §5.3.4. Installment 6 completes Part 5 with §§5.4–5.6 (reaction equations: Rutherford cross section, optical-model Schrödinger equation, Hauser–Feshbach formula, barrier penetrability and S-factor, β-delayed neutron formalism; decay equations: Geiger–Nuttall law, β-decay ft law, γ widths and Weisskopf estimates; and the §5.6 equation catalog table) before Part 6 (Theoretical Frameworks & Models) begins in Installment 7.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        23 — Nuclear Physics
CURRENT DOCUMENT ID:   PHYS-D23
CURRENT PART:          4 COMPLETE; Part 5 in progress (§§5.1–5.3 done)
CURRENT CHAPTER:       Part 5 in progress; Parts 6–15 pending
COMPLETED SECTIONS:    Part 1 §§1.1–1.6 (Inst-01); Part 2 §§2.1–2.9
                       (Inst-01–02); Part 3 §§3.1–3.6 (Inst-03);
                       Part 4 §§4.1–4.7 COMPLETE (Inst-04 + Inst-05);
                       Part 5 §§5.1–5.3 (Inst-05)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §§5.4–5.6; Parts 6–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: (filled after wc -w; see below)
                       cumulative ~37,100 of 80,000 target
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md; installments/PHYS-D23-Inst-01.md
                       through PHYS-D23-Inst-04.md (keys cited this
                       installment: B2,B4,B5,B6,B13,B14,B15,B16,B17,B18,
                       B19,B20,B21,B22,B23,B24,B26,B27,B34,B36,B37,B39,
                       B40,B41,B42,B43,B44,B45,B47,B48,B52,B53,B54,B55,
                       B56,B57,B58,B59,B62,B63,B64,B65,B66,B67,B70,B71,
                       B79,B80,B82,B83,B84,B85,B86,B89,B90,B91,B92,B94,
                       B95,B96,B99,B102)
EQUATIONS DOCUMENTED:  WKB α-decay action G and Gamow factor G≈2πη
                       (§4.5.1); Geiger–Nuttall law log T½ = a + bZ_d/√Q
                       with worked example on ²³⁸U/²³⁴U (§4.5.1);
                       Fermi/Gamow–Teller operators and selection rules
                       (§4.5.2); ft = K/(g_V²B(F)+g_A²B(GT)), K≈6147 s,
                       with superallowed-ft worked example (§4.5.2);
                       Weisskopf γ width Γ_γ(WL) and evaporation
                       spectrum N(ε) (§4.5.3); AME weighted-least-squares
                       normal equations (§4.6.1); Fermi-gas level
                       density ρ(E_x) and Gilbert–Cameron/back-shifted
                       forms (§4.6.2); Maxwellian ⟨σv⟩ integral and
                       S-factor, Gamow window, reciprocity theorem
                       (§4.6.3); conservation-law classification (§5.1.1);
                       Q = ΔMc² and two-body kinematics (§5.1.2);
                       cross-section reciprocity formula (§5.1.3);
                       SEMF five-term formula with coefficient table
                       (§5.2.1); Bethe mass parabola and Z_β(A)
                       (§5.2.2); SEMF worked example for ⁵⁶Fe:
                       B(SEMF)=495.4 MeV vs exp 492.3 MeV (§5.2.2);
                       Strutinsky shell correction and mass-model rms
                       (§5.2.3); Woods–Saxon U(r) and Thomas-form
                       spin–orbit V_so (§5.3.1); Nilsson Hamiltonian
                       (§5.3.2); pairing gap Δ≈12/√A MeV and three-point
                       odd-even formula (§5.3.3); rotational E(I,K)
                       formula and vibrational phonon energies (§5.3.4)
IMPORTANT CONCEPTS ESTABLISHED: Gamow penetrability; Geiger–Nuttall
                       law; preformation factor; Fermi/Gamow–Teller
                       operators; forbiddenness classification; phase-
                       space factor f and comparative half-life ft;
                       superallowed Fermi decays and V_ud; Weisskopf
                       single-particle estimates; evaporation spectrum
                       and γ competition; detailed balance in decay;
                       AME weighted least squares and covariance;
                       Fermi-gas/constant-temperature/Gilbert–Cameron/
                       back-shifted level densities; Maxwellian-averaged
                       rates and Gamow window; S-factor; NACRE/STARLIB/
                       REACLIB libraries; shell-model/HFB/reaction/
                       Monte-Carlo-HF/ab-initio/tensor-network numerical
                       methods; exact vs approximate conservation laws;
                       Q-value mass-energy balance; cross-section
                       reciprocity; SEMF terms and coefficients; Bethe
                       parabola and β-stability line; shell corrections
                       and FRDM/UNEDF/Duflo–Zuker mass models;
                       Woods–Saxon and spin–orbit; Nilsson asymptotic
                       quantum numbers; pairing gap and seniority limit;
                       rotational bands, moments of inertia, vibrational
                       phonons
CROSS-REFERENCES CREATED: D22 (V_ud/CKM unitarity via superallowed ft;
                       chiral EFT), D36 (fusion confinement), D42
                       (numerical methods detail), D40 (medical isotopes),
                       D32/D36 (r-process sites and reaction rates)
UNRESOLVED RESEARCH QUESTIONS: α-preformation factors and cluster
                       decay systematics; quenching of g_A in nuclei;
                       level-density microscopic accuracy far from
                       stability; r-process reaction-rate uncertainties;
                       tensor-network methods for medium-mass nuclei;
                       shell corrections far from stability and island
                       of stability location
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D23-Inst-06.md — complete Part 5
                       (§§5.4–5.6): reaction equations (Rutherford
                       differential cross section as classical limit;
                       optical-model Schrödinger equation with complex
                       potential; Hauser–Feshbach compound cross
                       section; barrier penetrability and S-factor
                       definition; β-delayed neutron emission
                       probability formalism), decay equations (α-decay
                       Geiger–Nuttall and WKB tunneling formula;
                       β-decay phase-space ft law and allowed vs
                       forbidden; γ-ray emission widths and Weisskopf
                       estimates), and §5.6 equation catalog table
                       with symbols/units/validity/approximation
                       flags. Estimated ~2,500–3,500 words. THEN begin
                       Part 6 (Theoretical Frameworks & Models,
                       §§6.1–6.2 structure and reaction models per
                       TOC_AND_ALLOCATION.md). If Part 5 remainder
                       plus Part 6 exceeds ~9,000 words, split at the
                       §6.1/§6.2 boundary (Inst-06 = §§5.4–5.6 + §6.1;
                       Inst-07 = §6.2 onward).
```
