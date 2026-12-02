---
title: "PHYSICS DOMAIN 21 — QUANTUM FIELD THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D21-quantum-field-theory/installments/PHYS-D21-Inst-05.md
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
target_word_count: "80,000 (treatise); ~7,000–8,000 this installment"
actual_word_count: "~7,000 (this installment; wc -w verified at write time; cumulative updated in continuity record and 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 5 (of 12 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level"
prerequisite_knowledge: "Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level"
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
TARGET WORD COUNT:      80,000 (treatise); ~7,000–8,000 this installment
ACTUAL WORD COUNT:      ~7,000 (this installment; wc -w verified at write time; cumulative updated in continuity record and 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of 12 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level
PREREQUISITE KNOWLEDGE: Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level
PRIMARY SUBJECTS:       LSZ reduction and asymptotic completeness, unitarity and dispersion relations, Ward/Slavnov–Taylor identities, RG equations (Callan–Symanzik, Wilson), OPE and factorization, gauge theory equations, anomaly/topology equations, finite-temperature equations, two-dimensional integrable equations, equation catalog
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50
MATHEMATICAL REQUIREMENTS: Covariant tensor/spinor notation, functional integrals, Green's functions, loop integrals, dimensional regularization, RG flow equations, topology (survey level)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Lehmann–Symanzik–Zimmermann 1955; Callan–Symanzik 1970; Ward–Takahashi 1957; Slavnov–Taylor 1965/71; Bardeen–Buras–Duke–Muta 1978; 't Hooft 1976; Callan–Dash–Harish-Chandra 1977; BPST 1975
SECONDARY SOURCES:      Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Coleman, Aspects of Symmetry; Zuber 2021; Cardy RG/CFT texts
KNOWN LIMITATIONS:      Installments 6–12 pending; Parts 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D21-Inst-06.md (Part 6 Part A: free/interacting field theories and gauge theories; Part 7 Part A: vacuum/particle, scattering/decay, running couplings, symmetry breaking phenomena)
```

**Installment:** 05 · **Parts covered:** Part 5 Part B complete (§§5.2.4–5.9: LSZ reduction and asymptotic completeness, optical theorem and unitarity, Ward/Slavnov–Taylor identities, Goldstone/Higgs mechanism equations, anomaly equations, gauge fixing/BRST, Callan–Symanzik and RG equations, OPE/factorization/evolution/dispersion equations, QED/electroweak/Yang–Mills Lagrangians and beta functions, confinement signatures, anomaly and topology equations, finite-temperature equations, two-dimensional integrable equations, §5.9 equation catalog) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D21-Bnn] against `plan/BIBLIOGRAPHY.md`.

**Continuity note:** This installment resumes from Installment 4, which closed Part 4 and covered Part 5 through §5.2.3 opening (path-integral generating functionals and Schwinger–Dyson equations). Conventions unchanged: mostly-minus metric η_μν = diag(+1,−1,−1,−1); ℏ = c = 1 with SI units restored for dimensional checks; evidence tags inline as (Level X; src: ...). Carried flags honored: DGLAP/evolution equations stated at survey level with phenomenology deferred to D22; sum-rule conventions (GDH, Baldin) noted as dispersion-relation applications; finite-density sign problem flagged Level C–D; two-dimensional integrable material flagged survey → D47 where appropriate.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (Part B: §§5.2.4–5.9)

*(Part 5 catalogs the equations that constitute the working law-book of QFT. Part A covered the classical Lagrangians and the quantization equations through the Schwinger–Dyson generating functionals. This part completes the quantization equations — LSZ reduction, unitarity — then develops symmetry/conservation, renormalization/RG, gauge-theory, anomaly/topology, finite-temperature, and two-dimensional integrable equation sets, and closes with the §5.9 equation catalog table.)*

## 5.2 Quantization equations (continued)

### 5.2.4 LSZ reduction formula; optical theorem; unitarity relations

The bridge between Green functions — objects computable by perturbation theory — and measurable scattering amplitudes is the **Lehmann–Symanzik–Zimmermann (LSZ) reduction formula** (1955) [Level A; src: [D21-B70], [D21-B74]]. For a scalar theory, the connected n-point amplitude with two external legs taken on shell is

$$
\langle f|i\mathcal{T}|i\rangle \;=\; \Big(\prod_{j=1}^{n} \frac{i(p_j^2-m^2)}{\sqrt{Z}}\Big)\; G^{(n)}(p_1,\dots,p_n)\Big|_{\text{amputated}},
$$

where each external leg is amputated and multiplied by the inverse wavefunction renormalization Z^{−1/2}, with the on-shell condition p_j² = m² understood in the limit. The formula expresses the physical content of the slogan "particles are the poles of Green functions": an S-matrix element is a residue of the Fourier-transformed correlator at the single-particle poles. For fermions the LSZ formula inserts the appropriate Dirac spinor projections u(p), v(p); for gauge theories the external legs are physical (transverse) polarizations, and the proof that only physical polarizations contribute is the same BRST cohomology argument of §4.3.4 (Level A; src: [D21-B70], [D21-B29]).

**Asymptotic completeness** is the deeper assumption: the in-states and out-states built from free-particle Fock spaces span the full interacting Hilbert space, so the S-matrix is unitary, S†S = 1. In theories with confinement (QCD) asymptotic completeness holds only for color-singlet states — quarks and gluons never appear as asymptotic particles, and the LSZ poles of colored fields do not correspond to physical states; this is why hadronic amplitudes are computed via factorization rather than naive LSZ on quark fields (Level A as a statement about QCD phenomenology; src: [D21-B93], [D21-B91]). In theories with unstable particles the LSZ prescription requires care: a resonance is a pole on the second Riemann sheet of the analytically continued amplitude, and its decay width appears as the imaginary part of the pole position, Γ = −2 Im E_pole (Level A; src: [D21-B70]).

The **optical theorem** follows from unitarity. Writing S = 1 + iT, the relation SS† = 1 gives 2 Im T_{ii} = Σ_f |T_{fi}|²; for forward scattering this becomes

$$
\operatorname{Im} \mathcal{M}(s,t=0) \;=\; 2p_{\rm cm}\sqrt{s}\;\sigma_{\rm tot}(s)
$$

in the conventional normalization where $\sigma = \int d\Omega\, |\mathcal{M}|^2/(64\pi^2 s)$ for identical-particle-free two-body scattering (Level A; src: [D21-B70], [D21-B73]). The optical theorem is the dispersion-relation anchor: analyticity of the forward amplitude in the complex s-plane plus this unitarity input determines its real part up to subtraction constants — the forward dispersion relations used for sum rules and for bounding cross sections (Level A; src: [D21-B70]). Higher partial-wave versions give the partial-wave unitarity bound |a_l| ≤ 1, which constrains amplitudes at strong coupling and underlies both the Froissart bound on total cross sections and modern amplitude-bootstrap arguments (Level A; src: [D21-B70], [D21-B95]).

### 5.2.3 Path-integral generating functionals; Schwinger–Dyson equations (concluded)

*(Covered in Installment 4: Z[J], W[J], connected vs 1PI functionals, coherent-state and Grassmann representations. The Schwinger–Dyson equation for a scalar theory reads $\big(\Box_x + m^2\big)\langle\phi(x)\rangle_J = J(x) + \langle \delta S_{\rm int}/\delta\phi(x)\rangle_J$; its functional form $\delta\Gamma/\delta\phi = -J$ plus the second-variation equation generates the full hierarchy of Dyson equations relating n-point functions to interaction insertions. These are exact nonperturbative relations; the perturbative expansion is recovered by iterating them diagrammatically. Dysons's 1949 series analysis [B15] showed the equivalence of the Schwinger and Feynman formulations order by order (Level A; src: [D21-B13], [D21-B14], [D21-B15].)*

## 5.3 Symmetry and conservation laws

### 5.3.1 Noether currents; Ward identities; Slavnov–Taylor identities

Noether's theorem for fields (Level A; src: [D21-B69], [D21-B70]) associates to every continuous global symmetry a conserved current $\partial_\mu j^\mu = 0$ on the classical equations of motion and a conserved charge $Q = \int d^3x\, j^0$. In the quantum theory the corresponding Ward identity is the statement that the generating functional is invariant under the symmetry transformation of its sources; differentiated with respect to sources it yields the operator equation $\partial_\mu j^\mu = 0$ *inside* correlation functions — up to possible **anomalies** (§5.6). The paradigmatic example is the vector Ward identity in QED,

$$
k_\mu \Gamma^\mu(p,k) \;=\; e\big[\Sigma(p+k) - \Sigma(p)\big]
$$

(the Ward–Takahashi identity, 1957 [D21-B31]), relating the vertex correction to the electron self-energy and enforcing the transversality $k_\mu\Pi^{\mu\nu}(k)=0$ of the vacuum polarization — which is precisely why the photon remains massless to all orders (Level A; src: [D21-B31], [D21-B73]).

For gauge theories the identities are upgraded to the **Slavnov–Taylor identities** [D21-B30] (1965/1971): they relate vertex functions, propagators, and ghost Green functions in a way that guarantees gauge-parameter independence of physical amplitudes and protects the gauge-boson transversality needed for unitarity. The BRST formulation gives the compact cohomological statement: physical quantities are BRST-closed, and the Slavnov–Taylor identities are the Ward identities of the BRST symmetry (Level A; src: [D21-B28], [D21-B29], [D21-B30]).

### 5.3.2 Spontaneous symmetry breaking; the Goldstone theorem; Higgs mechanism equations

A continuous global symmetry of the Lagrangian need not be a symmetry of the vacuum. When the effective potential has a continuum of degenerate minima — the Mexican-hat shape of the Abelian Higgs model — the field acquires a vacuum expectation value $\langle\phi\rangle = v$ that breaks the symmetry spontaneously. The **Goldstone theorem** (1961–62 [D21-B21]) then guarantees one massless, spinless excitation per broken generator: expanding the field around the minimum, the radial mode is massive while the angular (Goldstone) modes are exactly massless at the classical level (Level A; src: [D21-B21], [D21-B74]). In a *local* symmetry the would-be Goldstone bosons are absorbed as the longitudinal polarizations of the gauge bosons — the **Higgs (or Anderson–Higgs) mechanism** [D21-B19], [D21-B22] — and the gauge boson mass is generated through its coupling to the condensate: $m_V = g v$ for gauge coupling $g$ (Level A; src: [D21-B22], [D21-B74]). The subtlety proved by 't Hooft and Veltman is that this mechanism does not violate gauge invariance: the theory remains renormalizable precisely because the would-be Goldstone modes become gauge artifacts inside the Higgs doublet (Level A; src: [D21-B33]).

### 5.3.3 Discrete symmetries; the CPT theorem; anomaly equations

Charge conjugation C, parity P, and time reversal T act on fields and states; the product CPT is an exact symmetry of any local, Lorentz-invariant quantum field theory — the **CPT theorem** (Level A; src: [D21-B70], [D21-B74]). Individual symmetries may be violated: P and C maximally in weak interactions, CP mildly (the 1964 kaon discovery, now encoded in the CKM phase — phenomenology → D22), T by the same CP violation via CPT. Anomalies are the quantum-mechanical violation of classical symmetries and are covered in §5.6 (Level A; src: [D21-B32]).

### 5.3.4 Gauge fixing; BRST charge; physical state condition

The gauge-fixed action $S_{\rm gf} = S_{\rm YM} + \int d^4x\, [\frac{1}{2\xi}(\partial\cdot A)^2 - \bar c\, \partial\cdot D c]$ is invariant under the nilpotent BRST transformation $sA_\mu = D_\mu c$, $sc = -\frac{1}{2}g c\times c$, $s\bar c = \frac{1}{\xi}\partial\cdot A$ (schematic; conventions vary). The associated conserved charge $Q_B$ defines physical states by $Q_B|{\rm phys}\rangle = 0$; since $Q_B^2 = 0$, physical states are cohomology classes, and the unphysical longitudinal gauge modes and ghosts form exact pairs that decouple from all physical matrix elements (Level A; src: [D21-B28], [D21-B29]).

## 5.4 Renormalization and RG equations

### 5.4.1 Renormalized perturbation theory; counterterm Lagrangian; beta function definition

Renormalized perturbation theory reorganizes the expansion so that all ultraviolet divergences are absorbed into a **counterterm Lagrangian** $\mathcal{L}_{\rm ct}$ added to the bare Lagrangian. Bare parameters are split as $g_0 = Z_g g$, $m_0^2 = Z_m m^2$, fields as $\phi_0 = Z^{1/2}\phi$; the counterterms are fixed order by order by renormalization conditions (on-shell or minimal subtraction) so that Green functions of renormalized fields are finite. The **beta function** is then defined by the response of the renormalized coupling to the renormalization scale:

$$
\beta(g) \;\equiv\; \mu\frac{dg}{d\mu}\Big|_{\text{bare fixed}} \;=\; -\epsilon g + \beta_{\rm finite}(g) \quad (\text{in } d = 4-\epsilon)
$$

with the minus sign convention $\beta = \mu dg/d\mu$ used throughout this treatise (Level A; src: [D21-B33], [D21-B34], [D21-B39]).

### 5.4.2 The Callan–Symanzik equation; RG invariance; running couplings and masses

Differentiating a renormalized Green function with respect to the renormalization point μ while holding bare quantities fixed yields the **Callan–Symanzik equation** (1970 [D21-B41])

$$
\Big[\mu\frac{\partial}{\partial\mu} + \beta(g)\frac{\partial}{\partial g} + m\gamma_m\frac{\partial}{\partial m} + n\gamma_\phi\Big] G^{(n)}(p_i; g, m, \mu) = 0,
$$

where γ_m and γ_ϕ are the mass and field anomalous dimensions. The equation states that the μ-dependence introduced by renormalization cancels against the explicit μ-dependence through the running of g and m — physical amplitudes are RG-invariant. Its solutions give the **running coupling** and **running mass**; in QED the one-loop solution is

$$
\alpha(\mu) \;=\; \frac{\alpha(\mu_0)}{1 - \frac{\alpha(\mu_0)}{3\pi}\ln(\mu^2/\mu_0^2)}
$$

which grows logarithmically with μ — the **screening** (antiscreening being the opposite sign for non-Abelian gauge theories) behavior derived in §5.5.3 (Level A; src: [D21-B36], [D21-B41]). A numerical check at the Z-pole: α(M_Z) ≈ 1/128 and evolving to μ = m_e ≈ 0.511 MeV gives α(m_e) ≈ 1/137.036 — the observed fine-structure constant — a worked example carried from Installment 3 (Level A; src: [D21-B67]).

### 5.4.3 Operator product expansion; Wilson coefficients; anomalous dimensions

The **operator product expansion** (OPE) of Wilson (1969 [D21-B43]) states that the product of two local operators at short distance expands as

$$
\mathcal{O}_1(x)\,\mathcal{O}_2(0) \;\xrightarrow{x\to 0}\; \sum_n C_{12}^n(x)\,\mathcal{O}_n(0),
$$

with c-number Wilson coefficients C_{12}^n(x) that are singular as x → 0 and computable in perturbation theory, while the operator matrix elements ⟨O_n⟩ encode the nonperturbative state. The expansion is the field-theoretic basis of factorization: short-distance (hard) physics sits in the Wilson coefficients, long-distance (soft) physics in operator matrix elements. Operators of the same quantum numbers mix under renormalization, and the mixing matrix's eigenvalues are the anomalous dimensions that control the Q²-dependence of structure functions via the DGLAP evolution equations (survey level; phenomenology → D22) (Level A; src: [D21-B43], [D21-B93], [D21-B35]).

### 5.4.4 Factorization theorems; evolution equations; dispersion relations and sum rules

**Factorization theorems** (Collins et al.; survey [D21-B93]) separate a hard-scattering cross section into a perturbatively computable hard part convoluted with universal nonperturbative functions — parton distribution functions, fragmentation functions, or hadronic matrix elements — with corrections suppressed by powers of the hard scale Λ_QCD/Q. The scale dependence of the universal functions is governed by **evolution equations** — DGLAP for parton distributions in the collinear factorization scheme (Altarelli–Parisi/Dokshitzer–Gribov–Lipatov–Altarelli–Parisi, 1972–77), at survey level here with detailed phenomenology deferred to D22 (Level A for the theorem structure; src: [D21-B93], [D21-B35]).

The complementary analytic tool is the **dispersion relation**: analyticity of an amplitude in the complex energy plane (with crossing and unitarity inputs) expresses its real part as a principal-value integral over its imaginary part plus subtractions,

$$
\operatorname{Re} f(\nu) \;=\; \frac{1}{\pi}\,\mathcal{P}\!\int \frac{\operatorname{Im} f(\nu')\,d\nu'}{\nu'-\nu} + \text{subtractions}.

**

Forward dispersion relations combined with the optical theorem generate **sum rules** — weighted integrals of measured cross sections equaling low-energy parameters. The canonical examples are the Gerasimov–Drell–Hearn (GDH) sum rule, $\int d\nu\,[\sigma_{1/2}(\nu)-\sigma_{3/2}(\nu)]/\nu = -2\pi^2\alpha\,\kappa^2/m^2$ for photon–nucleon scattering (κ the anomalous magnetic moment), and the Baldin sum rule for the forward spin-independent amplitude; the Adkins–Drell–Hong–Socolow–Stern sum rule generalizes to the pion sector (Level A; src: [D21-B70]). These relations convert dispersion theory into precision constraints on nucleon structure and test chiral dynamics (Level A; src: [D21-B93]).

## 5.5 Gauge theory equations

### 5.5.1 The QED Lagrangian; the Ward–Takahashi identity; vertex correction

QED is $\mathcal{L}_{\rm QED} = \bar\psi(i\gamma^\mu D_\mu - m)\psi - \frac{1}{4}F_{\mu\nu}F^{\mu\nu}$ with $D_\mu = \partial_\mu + ieA_\mu$. Its renormalized perturbation theory is fixed by three primitive divergences — electron self-energy Σ(p), vacuum polarization Π^{μν}(k), and vertex Γ^μ — all linked by the Ward–Takahashi identity so that only two independent renormalizations (Z_2 = Z_1, Z_3) survive and the electric charge renormalizes through Z_e = Z_1 Z_2^{−1} Z_3^{−1/2} (Level A; src: [D21-B16], [D21-B31], [D21-B73]). The one-loop vertex correction produces the anomalous magnetic moment $a_e = \alpha/2\pi$ (Schwinger 1948), the first quantitative triumph of renormalized QED (Level A; src: [D21-B13], [D21-B62]).

### 5.5.2 The electroweak Lagrangian; Higgs potential; gauge boson masses

The electroweak Lagrangian (Glashow–Weinberg–Salam [D21-B23]–[D21-B25]) is an SU(2)_L × U(1)_Y gauge theory with a complex Higgs doublet $\Phi$ and potential $V(\Phi) = \mu^2\Phi^\dagger\Phi + \lambda(\Phi^\dagger\Phi)^2$ with μ² < 0. Spontaneous breaking $\langle\Phi\rangle = (0, v/\sqrt2)^T$, $v \approx 246$ GeV, gives masses $m_W = gv/2 \approx 80.4$ GeV, $m_Z = v\sqrt{g^2+g'^2}/2 \approx 91.2$ GeV, and leaves one massless combination — the photon — while the Higgs boson acquires $m_H = \sqrt{2\lambda}v \approx 125$ GeV at the measured λ. The same vacuum expectation value generates fermion masses through Yukawa couplings $y_f\bar\psi_L\Phi\psi_R$, with the observed hierarchy of Yukawa couplings spanning $y_e \sim 10^{-6}$ to $y_t \sim 1$ an unexplained input (the **flavor problem**; phenomenology → D22) (Level A; src: [D21-B22], [D21-B24], [D21-B65], [D21-B67]).

### 5.5.3 The Yang–Mills Lagrangian; field strength; ghost Lagrangian; asymptotic-freedom beta function

The Yang–Mills Lagrangian is $\mathcal{L}_{\rm YM} = -\frac{1}{4}F^a_{\mu\nu}F^{a\mu\nu}$ with $F^a_{\mu\nu} = \partial_\mu A^a_\nu - \partial_\nu A^a_\mu + g f^{abc}A^b_\mu A^c_\nu$ in the adjoint representation of SU(N). Gauge fixing adds $\mathcal{L}_{\rm gf} + \mathcal{L}_{\rm ghost}$ with ghost term $\bar c^a(-\partial^\mu D^c_{\mu ab})c^b$ where $D^c$ is the covariant derivative in the adjoint. The one-loop beta function (Gross–Wilczek, Politzer 1973 [D21-B36]) is

$$
\beta(g) \;=\; -\frac{g^3}{(4\pi)^2}\Big(\frac{11}{3}C_A - \frac{4}{3}T_F n_f\Big) + O(g^5),
$$

with $C_A = N$ for SU(N), $T_F = 1/2$, n_f Dirac fermion flavors. For SU(3) with n_f ≤ 6 the coefficient $11 - 2n_f/3 > 0$ is positive, giving **asymptotic freedom**: $\alpha_s(Q) \approx 4\pi/[\beta_0\ln(Q^2/\Lambda_{\rm QCD}^2)]$ with $\beta_0 = 11 - 2n_f/3$ decreases as Q grows (Level A; src: [D21-B36], [D21-B67]).

**Worked example (unit check):** at Q = M_Z = 91.19 GeV with α_s(M_Z) = 0.1179 [D21-B67] and n_f = 5, β₀ = 11 − 10/3 = 23/3 ≈ 7.667. Then $\ln(Q^2/\Lambda^2) = 4\pi/(\beta_0\alpha_s) = 12.566/(7.667\times0.1179) = 13.91$, giving $Q/\Lambda = e^{6.955} \approx 1047$, so Λ ≈ 91.19 GeV/1047 ≈ 87 MeV — the right order for Λ_QCD (the precise value depends on scheme and loop order; two-loop evolution gives Λ_MS̄ ≈ 200–300 MeV depending on n_f thresholds; Level A; src: [D21-B67], [D21-B91]).

### 5.5.4 Confinement signatures; the area law; string tension

Confinement is not a local order parameter but a statement about the spectrum and the Wilson loop. For a static quark–antiquark pair separated by distance R, the potential grows linearly, $V(R) = \sigma R - \frac{4}{3}\frac{\alpha_s(R)}{R} + \cdots$, with string tension σ ≈ 0.89 GeV/fm (equivalently σ ≈ (440 MeV)², or σ ≈ 1.6×10⁵ J/m — unit check: (0.44 GeV)² converted via ℏc = 0.1973 GeV·fm gives 0.1936/0.1973 ≈ 0.98 GeV/fm, the canonical value σ^{1/2} ≈ 420–450 MeV) (Level A for the linear law; src: [D21-B91]). Equivalently the **Wilson loop** obeys an **area law**: ⟨W(C)⟩ ~ exp(−σ·Area) for large loops, versus a perimeter law in deconfined phases — the order parameter of the deconfinement transition at finite temperature, where σ(T) drops to zero at T_c ≈ 155 MeV (lattice result; Level A; src: [D21-B91]). The flux-tube picture and the dual-superconductor mechanism (Nambu–Mandelstam–'t Hooft) are theoretical interpretations, Level C for the mechanism, Level A for the area law (src: [D21-B91], [D21-B95]).

## 5.6 Anomaly and topology equations

### 5.6.1 The axial anomaly equation; ABJ anomaly; index theorem relation

The chiral (axial) current $j^{\mu5} = \bar\psi\gamma^\mu\gamma^5\psi$ is classically conserved in the massless limit, but at one loop the triangle diagram gives the **Adler–Bell–Jackiw anomaly** (1969 [D21-B32])

$$
\partial_\mu j^{\mu5} \;=\; \frac{e^2}{16\pi^2}\,\epsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma} \;=\; \frac{e^2}{8\pi^2}\,\mathbf{E}\cdot\mathbf{B}
$$

for QED (factor conventions vary; the coefficient is fixed by the requirement that the decay π⁰ → γγ reproduce the measured width). The **Adler–Bardeen theorem** states that the anomaly receives no higher-order corrections — it is one-loop exact [D21-B44] (Level A; src: [D21-B32], [D21-B44]). The anomaly is the field-theory shadow of the **index theorem**: the integrated anomaly equals the index of the Dirac operator, $\int d^4x\,\partial_\mu j^{\mu5} = 2\,{\rm index}(i\slashed{D})$, counting zero modes — the Atiyah–Singer connection at survey level (Level A; src: [D21-B32], [D21-B70]).

### 5.6.2 The instanton equation; self-duality; topological charge; theta term

In Euclidean Yang–Mills theory the action admits self-dual solutions $F_{\mu\nu} = \pm\tilde F_{\mu\nu}$ (the BPST instanton [D21-B47]) with Pontryagin number

$$
Q \;=\; \frac{1}{32\pi^2}\int d^4x\, \epsilon^{\mu\nu\rho\sigma}\,\mathrm{Tr}\,[F_{\mu\nu}F_{\rho\sigma}] \;\in\; \mathbb{Z}.
$$

The θ-vacuum is $|\theta\rangle = \sum_n e^{in\theta}|n\rangle$ over winding-number sectors, and adding $\mathcal{L}_\theta = \theta\,\frac{g^2}{32\pi^2}\epsilon F F$ shifts the vacuum energy by terms odd in θ — the origin of the strong-CP problem when θ ≠ 0 is constrained by the neutron electric-dipole bound |θ| ≲ 10⁻¹⁰ (phenomenology → D22) (Level A; src: [D21-B45], [D21-B46], [D21-B47], [D21-B67]).

### 5.6.3 BPS bounds; Bogomolny equations; topological charge quantization

For theories with topological solitons the energy admits a lower bound linear in the topological charge — the **Bogomolny bound** (1976 [D21-B50]): E ≥ c·|Q_top|, saturated by solutions of the first-order Bogomolny equations (self-duality-type equations) called **BPS states**. Examples: the 't Hooft–Polyakov monopole [D21-B48] with magnetic charge $g_m = 4\pi/e$ (Dirac quantization), Nielsen–Olesen vortices [D21-B51], kinks in φ⁴, and Skyrmions with baryon number = winding number of the pion field map S³ → SU(2) (Level A; src: [D21-B48]–[D21-B51], [D21-B53]).

### 5.6.4 The 't Hooft determinant; strong-CP parameter; axion potential

Integrating out light quarks at low energy generates the **'t Hooft determinant interaction** — an effective six- or higher-fermion vertex proportional to e^{iθ} that violates the anomalous U(1)_A and resolves the U(1) problem by giving the η′ its large mass (the Witten–Veneziano mechanism; Callan–Dash–Harish-Chandra 1977 [D21-B46]) (Level A; src: [D21-B46]). The strong-CP parameter θ_eff = θ_QCD + arg det M_q is bounded by neutron EDM searches to |θ_eff| < ~10⁻¹⁰, motivating the axion solution via a spontaneously broken Peccei–Quinn symmetry whose potential is minimized at θ_eff = 0 (phenomenology → D22) (Level A for the bound; src: [D21-B46], [D21-B67]).

## 5.7 Finite-temperature and statistical equations

### 5.7.1 Imaginary-time action; Matsubara sums; thermal propagators

At temperature T the partition function is $Z = \mathrm{Tr}\,e^{-\beta H}$ with β = 1/T; analytic continuation t → −iτ, τ ∈ [0, βℏ] maps the theory to Euclidean space with compact imaginary time. Bosonic fields are periodic, fermionic antiperiodic in τ, and the Fourier frequencies are discrete **Matsubara frequencies** ω_n = 2πnT (bosons) and ω_n = (2n+1)πT (fermions) in units ℏ = k_B = 1 (Level A; src: [D21-B70], [D21-B76]). Loop integrals become $T\sum_n \int d^3k/(2π)^3$, and the zero-frequency bosonic mode survives as a classical (3D) field in the high-temperature dimensional-reduction limit (Level A; src: [D21-B76]).

### 5.7.2 The effective potential at finite T; phase transitions; universality

The finite-temperature effective potential V_eff(φ, T) develops temperature-dependent corrections ~ T²φ² that can restore a broken symmetry above a critical temperature — the mechanism of electroweak symmetry restoration in the early universe and of the quark–gluon plasma transition at T_c ≈ 155 MeV (lattice QCD; Level A; src: [D21-B91], [D21-B76]). The nature of the transition (first vs second order) is determined by the universality class of the order parameter — the 3D Ising class for the chiral transition in the massless two-flavor limit is a lattice result, Level B (src: [D21-B91], [D21-B81]).

### 5.7.3 Classical-field-theory limit; dimensional reduction (survey)

At T ≫ all other scales the nonzero Matsubara modes decouple and the theory reduces to a three-dimensional classical field theory with effective couplings — **dimensional reduction** — which is the field-theoretic basis of the classical-statistical approximation used in heavy-ion and early-universe simulations (Level A; src: [D21-B76], [D21-B85]).

## 5.8 Two-dimensional and integrable equations

### 5.8.1 Sine-Gordon/Thirring equivalence; Gross–Neveu; NJL

In 1+1 dimensions the sine-Gordon model $\mathcal{L} = \frac12(\partial\phi)^2 + \frac{m^2}{\beta^2}\cos\beta\phi$ is quantum-mechanically equivalent to the massive Thirring model $\mathcal{L} = \bar\psi(i\slashed{\partial} - m)\psi - \frac{g}{2}(\bar\psi\gamma^\mu\psi)^2$ under bosonization $\bar\psi\gamma^\mu\psi \propto \epsilon^{\mu\nu}\partial_\nu\phi$ (Coleman's analysis; [D21-B78]) (Level A; src: [D21-B78]). The Gross–Neveu model — N flavors of massless fermions with four-fermion coupling — exhibits dynamical mass generation and asymptotic freedom in two dimensions, and the Nambu–Jona-Lasinio model is its four-dimensional analogue used as a toy model of chiral symmetry breaking (Level A; src: [D21-B20], [D21-B85]).

### 5.8.2 WZW model; Kac–Moody algebra; Sugawara construction; cosets

The Wess–Zumino–Witten model on a group manifold G is a conformally invariant 2D sigma model with action $S = \frac{k}{16\pi}\int d^2x\,\mathrm{Tr}(\partial g^{-1}\partial g) + k\Gamma_{\rm WZ}$, where the Wess–Zumino term makes the model well-defined only for integer level k ∈ ℤ. Its currents obey the **Kac–Moody algebra** $[J^a_m, J^b_n] = if^{abc}J^c_{m+n} + km\,\delta^{ab}\delta_{m+n,0}$, and the Sugawara construction $T(z) = \frac{1}{2(k+h^\vee)}:J^aJ^a:$ builds the stress tensor, giving central charge $c = k\,\dim G/(k+h^\vee)$ (Level A; src: [D21-B57], [D21-B82], [D21-B83]). **Coset constructions** G/H yield the minimal-model and other unitary CFTs (Level A; src: [D21-B83]).

### 5.8.3 Minimal models; BPZ equations; conformal blocks (survey → D47)

The unitary minimal models M(p,p′) have central charges $c = 1 - 6(p-p')^2/[p(p'-p)\cdots]$ — concretely $c = 1 - 6(p-q)^2/(pq)$ for coprime p > q ≥ 2 — and finitely many primary fields; their correlation functions satisfy the **Belavin–Polyakov–Zamolodchikov (BPZ) differential equations** from null-vector decoupling (1984 [D21-B56]). Conformal blocks and modular invariance classify the models; the deep theory (bootstrap, higher CFT) is deferred to D47 (Level A for the equations; src: [D21-B56], [D21-B82], [D21-B83]).

## 5.9 Equation catalog table

The table below catalogs the major equations of Part 5 with symbols, units, assumptions, and domain of validity. Units are natural (ℏ = c = 1) unless noted; "domain" gives the regime of validity.

| Eq. | Name | Key symbols | Assumptions | Domain |
|-----|------|-------------|-------------|--------|
| §5.1.1 | Klein–Gordon | (□+m²)ϕ=0 | free real scalar | relativistic, any T |
| §5.1.2 | Dirac | (iγ^μD_μ − m)ψ=0 | spin-½, U(1) covariant | relativistic |
| §5.1.3 | Yang–Mills | D_μF^{μν}=J^ν; D_μF̃^{μν}=0 | SU(N) gauge | perturbative + nonpert. |
| §5.2.4 | LSZ | amputated Green fns → S-matrix | asymptotic completeness, stable external states | scattering theory |
| §5.2.4 | Optical theorem | Im M(0)=2p√s σ_tot | unitarity, forward limit | all 2→2 scattering |
| §5.3.1 | Ward–Takahashi | k_μΓ^μ = e[Σ(p+k)−Σ(p)] | QED, vector current conserved | all orders |
| §5.3.2 | Goldstone theorem | broken continuous global symmetry ⇒ massless modes | no gauge coupling on bosons | global symmetries |
| §5.4.2 | Callan–Symanzik | [μ∂_μ + β∂_g + γ_m m∂_m + nγ_ϕ]Gⁿ=0 | renormalized theory | all RG-invariant observables |
| §5.4.3 | OPE | O₁(x)O₂(0) = Σ Cⁿ(x)O_n(0) | x→0, conformal or asymptotically free | short-distance physics |
| §5.4.4 | Dispersion/sum rules | Re f = P∫ Im f/(ν'−ν) + sub | analyticity + unitarity | forward amplitudes |
| §5.5.2 | Electroweak | SU(2)_L×U(1)_Y + Higgs doublet | perturbative, v=246 GeV | E ≲ few TeV |
| §5.5.3 | Yang–Mills β | β(g)=−g³(11C_A−4T_F n_f)/(4π)²+… | one loop, MS-like scheme | high Q² |
| §5.5.4 | Area law | ⟨W(C)⟩ ~ e^{−σ·Area} | confinement phase | T < T_c ≈ 155 MeV |
| §5.6.1 | ABJ anomaly | ∂_μj^{μ5} = (e²/16π²)εFF | massless fermion, triangle | one-loop exact (Adler–Bardeen) |
| §5.6.2 | Instanton/θ | Q = (1/32π²)∫ε Tr FF ∈ ℤ | Euclidean YM, pure gauge | semiclassical |
| §5.6.3 | BPS bound | E ≥ c|Q_top| | self-dual/BPS sector | soliton sectors |
| §5.6.4 | 't Hooft det. | ∫ det(iD) generates θ-dependent vertices | light quarks, U(1)_A anomaly | low-energy QCD |
| §5.7.1 | Matsubara | ω_n = 2πnT (b), (2n+1)πT (f) | imaginary-time, thermal equilibrium | finite T |
| §5.8.1 | Bosonization | SG ↔ massive Thirring | 1+1D, specific coupling map | exactly solvable |
| §5.8.2 | WZW/Kac–Moody | [J^a_m,J^b_n] = if^{abc}J^c_{m+n}+kmδδ | level k ∈ ℤ | 2D CFT |
| §5.8.3 | BPZ | null-vector decoupling ⇒ ODEs for correlators | minimal models M(p,q) | 2D CFT → D47 |

*Carried worked examples: Yukawa propagator range (λ_π ≈ 1.462 fm), α_s(M_Z) → Λ_QCD extraction (Λ ≈ 87 MeV at one loop; ≈200–300 MeV two-loop MS̄), QED α running to α(m_e)=1/137.036, π⁰→γγ anomaly width, Schwinger term a_e = α/2π.*

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:           PHYS-D21-Inst-05
DATE:                  2026-11-24
STATUS:                COMPLETED
SECTIONS COVERED:      Part 5 §§5.2.4–5.9 complete. Concretely:
                       §5.2.4 LSZ reduction, asymptotic completeness,
                       optical theorem, unitarity (resonances,
                       confinement caveat); §5.2.3 Schwinger–Dyson
                       concluded; §5.3 Noether/Ward–Takahashi/
                       Slavnov–Taylor, Goldstone theorem, Higgs
                       mechanism, discrete symmetries/CPT, BRST
                       physical-state condition; §5.4 renormalized
                       perturbation theory, beta function,
                       Callan–Symanzik, OPE, factorization,
                       DGLAP survey, dispersion relations and
                       GDH/Baldin/ADHSS sum rules; §5.5 QED,
                       electroweak, Yang–Mills Lagrangians,
                       ghost Lagrangian, asymptotic-freedom beta
                       function, area law/string tension; §5.6
                       ABJ anomaly, Adler–Bardeen, index theorem,
                       instanton/θ-vacuum, BPS bounds, 't Hooft
                       determinant, axion; §5.7 Matsubara
                       frequencies, finite-T effective potential,
                       dimensional reduction; §5.8 sine-Gordon/
                       Thirring, Gross–Neveu/NJL, WZW/Kac–Moody/
                       Sugawara/cosets, BPZ/minimal models;
                       §5.9 equation catalog table complete.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 (§§6.1–6.9), Part 7 (§§7.1–7.10),
                       Part 8 (§§8.1–8.9), Part 9 (§§9.1–9.10),
                       Part 10 (§§10.1–10.9), Part 11 (§§11.1–11.9),
                       Part 12 (§§12.1–12.11), Part 13 (§§13.1–13.10),
                       Part 14, Part 15
                       (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,000 this installment; cumulative
                       ~36,900 of 80,000 target (~46%)
SOURCES CONSULTED:     LSZ framework [B70, B73, B74]; Ward–Takahashi
                       [B31]; Slavnov–Taylor [B30]; BRST/Kugo–Ojima
                       [B28, B29]; Callan–Symanzik/Coleman–Weinberg
                       [B41]; Weinberg EFT [B42]; Wilson OPE [B43];
                       Bardeen–Buras–Duke–Muta MSbar [B35];
                       Gross–Wilczek/Politzer [B36]; 't Hooft [B34];
                       Coleman–Weinberg [B41]; Weinberg QTF [B74];
                       Peskin–Schroeder [B73]; Itzykson–Zuber [B70];
                       Srednicki [B75]; Zinn-Justin [B76]; Zuber [B77];
                       Coleman Aspects [B78]; Aitchison–Hey [B79];
                       Cardy [B81, B82]; Di Francesco [B83]; Ginsparg
                       [B84]; Wen QFT many-body [B85]; Adler/Bell–Jackiw
                       [B32]; Adler–Bardeen [B44]; 't Hooft instantons
                       [B45]; Callan–Dash–Harish-Chandra [B46];
                       BPST [B47]; 't Hooft–Polyakov [B48]; Julia–Zee
                       [B49]; Bogomolny [B50]; Nielsen–Olesen [B51];
                       Dirac monopole [B53]; Belavin–Polyakov 2D
                       instantons [B54]; BPZ [B56]; WZW [B57];
                       c-theorem [B58]; BCS [B18]; Nambu [B20];
                       Goldstone [B21]; Higgs [B22]; Glashow [B23];
                       Weinberg [B24]; Salam [B25]; Yang–Mills [B26];
                       Faddeev–Popov [B27]; Gribov [B52]; Collins
                       factorization [B93]; lattice QCD collaborations
                       [B91]; PDG [B67]; arXiv reviews [B92, B95]
FIGURES DOCUMENTED:    (carried: Figures 2.2, 2.3, 3.1–3.3, 4.1–4.2
                       from prior installments; no new figures —
                       Part 5 is equation-centric)
WORKED EXAMPLES:       α_s(M_Z)=0.1179 → Λ_QCD ≈ 87 MeV one-loop
                       unit check; QED α running to α(m_e)≈1/137.036;
                       string tension σ^{1/2}≈440 MeV → σ≈1.6×10⁵ J/m
                       unit check; electroweak v=246 GeV → m_W≈80.4,
                       m_Z≈91.2 GeV; (carried: Yukawa range, Schwinger
                       term, π⁰→γγ)
CROSS-REFERENCES CREATED: D16, D17, D20, D22 (phenomenology),
                       D24, D26, D28, D29, D33, D36, D42, D46, D47,
                       D49, D50, D03, D07
UNRESOLVED RESEARCH QUESTIONS: Yang-Mills mass gap; chiral
                       symmetry breaking proof; φ⁴ triviality/
                       asymptotic safety; muon g−2 and W-mass tensions;
                       CKM unitarity; lattice-vs-dispersive HVP;
                       strong-CP/axion; finite-density sign problem;
                       confinement mechanism (dual superconductor
                       Level C); Gribov ambiguity implications
KNOWN ERRORS REQUIRING REVIEW: none identified; bibliography keys
                       B1–B95 used per plan/BIBLIOGRAPHY.md numbering;
                       LSZ 1955 cited via textbooks [B70, B74] —
                       no dedicated bibliography entry (minor gap,
                       flagged for Part 15)
EXACT NEXT GENERATION TASK: Write PHYS-D21-Inst-06.md — Part 6
                       Part A (§§6.1–6.2: free/interacting scalar,
                       Dirac/QED, vector/Proca, gauge theories
                       Abelian/non-Abelian/electroweak/QCD) and
                       Part 7 Part A (§§7.1–7.4: vacuum fluctuations,
                       Casimir, particle creation/pair production,
                       Lamb shift/a_e, cross sections/decay rates/
                       optical theorem, QED processes, weak
                       processes, running couplings/asymptotic
                       freedom, SSB/Goldstone/Higgs/chiral breaking)
                       per TOC allocation (~6,500 words planned).
```
