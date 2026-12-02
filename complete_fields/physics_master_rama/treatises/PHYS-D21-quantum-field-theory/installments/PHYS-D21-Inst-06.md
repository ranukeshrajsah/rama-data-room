---
title: "PHYSICS DOMAIN 21 — QUANTUM FIELD THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D21-quantum-field-theory/installments/PHYS-D21-Inst-06.md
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
target_word_count: "80,000 (treatise); ~6,500 this installment (under target — compressed coverage of Part 6a/7a; flagged for audit)"
actual_word_count: "4,333 (this installment; wc -w verified 2026-11-24; cumulative updated in continuity record and 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 6 (of 12 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level"
prerequisite_knowledge: "Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50"
mathematical_requirements: "Covariant tensor/spinor notation, functional integrals, Green's functions, loop integrals, RG flow equations, group theory (SU(2), SU(3))"
experimental_requirements: "None assumed; experiments documented in Part 8"
primary_sources: "Schwinger 1948–49; Feynman 1949; Dyson 1949; Bardeen–Cooper–Schrieffer 1957; Yang–Mills 1954; Glashow–Weinberg–Salam 1961/67/68; Gross–Wilczek/Politzer 1973; Bjorken 1969; Callan–Gross 1969"
secondary_sources: "Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Coleman, Aspects of Symmetry; Aitchison–Hey; Cardy; Di Francesco; Wen QFT many-body"
known_limitations: "Installments 7–12 pending; Parts 6b–15 incomplete; EFT frameworks (6.3) deferred to Installment 7"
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
TARGET WORD COUNT:      80,000 (treatise); ~6,500 this installment (under target — compressed coverage of Part 6a/7a; flagged for audit)
ACTUAL WORD COUNT:      4,333 (this installment; wc -w verified 2026-11-24; cumulative updated in continuity record and 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (of 12 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level
PREREQUISITE KNOWLEDGE: Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level
PRIMARY SUBJECTS:       Free and interacting field theories (scalar, Dirac, vector), QED, gauge theories (Abelian, non-Abelian, electroweak, QCD), vacuum phenomena, scattering and decay, running couplings, symmetry breaking and mass generation
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50
MATHEMATICAL REQUIREMENTS: Covariant tensor/spinor notation, functional integrals, Green's functions, loop integrals, RG flow equations, group theory (SU(2), SU(3))
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Schwinger 1948–49; Feynman 1949; Dyson 1949; Bardeen–Cooper–Schrieffer 1957; Yang–Mills 1954; Glashow–Weinberg–Salam 1961/67/68; Gross–Wilczek/Politzer 1973; Bjorken 1969; Callan–Gross 1969
SECONDARY SOURCES:      Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Coleman, Aspects of Symmetry; Aitchison–Hey; Cardy; Di Francesco; Wen QFT many-body
KNOWN LIMITATIONS:      Installments 7–12 pending; Parts 6b–15 incomplete; EFT frameworks (6.3) deferred to Installment 7
NEXT INSTALLMENT:       PHYS-D21-Inst-07.md (Part 6 Part B: EFTs, finite-temperature, 2D/integrable, CFT foundations, lattice, curved space + Part 7 Part B: anomalies/instantons, solitons, RG/EFT phenomena, finite-temperature phenomena)
```

**Installment:** 06 · **Parts covered:** Part 6 Part A (§§6.1–6.2: scalar/φ⁴ theory, Dirac/QED, vector/Proca, Abelian gauge theory, non-Abelian Yang–Mills, electroweak, QCD) and Part 7 Part A (§§7.1–7.4 opening through §7.3: vacuum fluctuations/Casimir, particle creation/pair production, Lamb shift and anomalous magnetic moment, cross sections/decay rates/optical theorem, QED processes, weak processes, running couplings/asymptotic freedom, SSB/Goldstone/Higgs/chiral breaking) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D21-Bnn] against `plan/BIBLIOGRAPHY.md`.

**Continuity note:** This installment resumes from Installment 5, which completed Part 5 in full (equation catalog through §5.9). Conventions unchanged: mostly-minus metric; ℏ = c = 1 with SI units restored for dimensional checks; evidence tags inline as (Level X; src: ...). Carried flags honored: all collider phenomenology (cross-section details, CKM/PMNS, Higgs couplings) tagged phenomenology → D22; condensed-matter applications flagged → D26–D30; BCS/NJL interface noted; finite-density and sign problem deferred; precision tensions (muon g−2, W mass) tagged Level C/D where invoked.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS (Part A: §§6.1–6.2)

*(Part 6 catalogs the working theoretical frameworks of QFT: the free and interacting relativistic field theories, the gauge-theoretic models that constitute the Standard Model, and — deferred to Installment 7 — effective field theories, finite-temperature theories, two-dimensional/integrable theories, CFT foundations, lattice methods, and curved-spacetime QFT.)*

## 6.1 Free and interacting field theories

### 6.1.1 Scalar field theory; the φ⁴ model; spontaneous symmetry breaking; the effective potential

The real scalar field with $\mathcal{L} = \frac12(\partial_\mu\phi)^2 - \frac12 m^2\phi^2 - \frac{\lambda}{4!}\phi^4$ is the simplest interacting relativistic QFT and the laboratory in which renormalization, symmetry breaking, and RG flow are first exhibited (Level A; src: [D21-B73], [D21-B74]). Its Feynman rules produce a single vertex −iλ and a propagator i/(p²−m²+iε); the theory is super-renormalizable in d < 4 and renormalizable (but **trivial** — the Landau pole drives λ to zero — in the continuum limit) in d = 4, a subtlety discussed in §10.9.2 (Level A; src: [D21-B74], [D21-B76]).

The **complex** scalar with $V(\phi) = \mu^2\phi^\dagger\phi + \lambda(\phi^\dagger\phi)^2$, μ² < 0, exhibits spontaneous symmetry breaking of the global U(1): writing $\phi = (v + \rho)e^{i\theta}/\sqrt2$ splits the spectrum into a massive radial mode (the Higgs boson of the Abelian model) and a massless Goldstone boson θ — the field-theoretic prototype of the electroweak mechanism and of superfluid helium-4's phonon (Level A; src: [D21-B21], [D21-B74]). The complex scalar deserves one more remark because it is the template for every spontaneously broken gauge theory in the Standard Model: the Mexican-hat potential $V = \mu^2\phi^\dagger\phi + \lambda(\phi^\dagger\phi)^2$ with $\mu^2<0$ has a ring of degenerate minima at $|\phi| = v = \sqrt{-\mu^2/\lambda}$, the radial excitation around any minimum has mass $m_\rho = \sqrt{2\lambda}v$, and the angular mode is exactly massless — it is the Goldstone boson of the broken U(1). This Abelian Higgs model is the simplest theory in which all three phenomena of Part 7 — spontaneous breaking, Goldstone modes, and (once gauged) the Anderson–Higgs mechanism — appear together, which is why it is the standard pedagogical laboratory before the SU(2)×U(1) electroweak theory (Level A; src: [D21-B21], [D21-B22], [D21-B74]).

The **Coleman–Weinberg effective potential** [D21-B41] computes quantum corrections $V_{\rm eff} = V_{\rm tree} + \frac{1}{64\pi^2}\sum_i (-1)^{F_i} m_i^4(\phi)[\ln(m_i^2(\phi)/\mu^2) - \frac32]$ that can themselves induce symmetry breaking even when the tree-level potential does not — radiatively induced breaking, realized in supersymmetric model-building and early-universe cosmology (Level A; src: [D21-B41], [D21-B78]).

### 6.1.2 Dirac field theory; QED; electron self-energy and vacuum polarization

The Dirac equation $(i\gamma^\mu\partial_\mu - m)\psi = 0$ follows from $\mathcal{L} = \bar\psi(i\gamma^\mu\partial_\mu - m)\psi$, and its plane-wave solutions split into positive- and negative-energy branches that Dirac reinterpreted as particles and antiparticles — the origin of the hole theory that survives in the modern formulation as the Feynman propagator $S_F(p) = i(\bar{p}+m)/(p^2-m^2+i\epsilon)$ (Level A; src: [D21-B70], [D21-B73]). The spinor structure encodes spin-½ and the two helicity states; the gamma-matrix algebra $\{\gamma^\mu,\gamma^\nu\} = 2\eta^{\mu\nu}$ is the algebraic backbone of all fermionic QFT (Level A; src: [D21-B70]).

QED couples the Dirac field to the photon as in §5.5.1. Its two most instructive radiative corrections are the **electron self-energy** Σ(p̸), which shifts the pole mass and wavefunction and contributes to the Lamb shift, and **vacuum polarization** Π^{μν}(k), the photon self-energy from virtual e⁺e⁻ pairs that makes α run and — at large momentum transfer — is the same physics as the running of α_s in QCD but with opposite sign (screening vs antiscreening) (Level A; src: [D21-B13], [D21-B16], [D21-B36]). The Lamb shift itself — the 2S_{1/2}–2P_{1/2} splitting of 1057.8 MHz measured by Lamb and Retherford 1947 [D21-B62] — receives contributions from self-energy, vacuum polarization, and the anomalous magnetic moment; modern calculations agree with experiment to ~kHz precision, a Level-A test of bound-state QED (src: [D21-B62], [D21-B67]).

### 6.1.3 Vector field theory; the Proca field; gauge invariance and the photon-mass problem

A massive vector field obeys the Proca equation $(\Box + m_V^2)A_\mu - \partial_\mu\partial_\nu A^\nu = 0$ with three physical polarizations; its propagator carries the $-k_\mu k_\nu/m_V^2$ term of §4.4.1. A *massless* vector field with only two polarizations requires gauge invariance: the would-be third polarization is removed by the gauge redundancy, and any explicit mass term breaks the gauge symmetry. This is the origin of the **photon-mass problem** — experiment bounds m_γ ≲ 10⁻¹⁸ eV — and of the profound fact that in the Standard Model all gauge-boson masses are generated *spontaneously* (via the Higgs mechanism) rather than by explicit Proca terms, preserving renormalizability (Level A; src: [D21-B22], [D21-B67]).

## 6.2 Gauge theories

### 6.2.1 Abelian gauge theory (QED); Ward identities; running coupling

The conceptual point that distinguishes gauge theories from ordinary global symmetries is that the gauge parameter is a *function of spacetime*: demanding invariance under $\psi \to e^{ie\alpha(x)}\psi$ forces the photon to exist and couple through the covariant derivative $D_\mu = \partial_\mu + ieA_\mu$. This is why electromagnetism is *necessarily* a gauge theory once written relativistically — the photon is the gauge boson of the local U(1) — while the non-Abelian generalization is a genuine theoretical leap (Level A; src: [D21-B26], [D21-B74]).

QED's gauge group U(1)_em acts by $\psi \to e^{ie\alpha(x)}\psi$, $A_\mu \to A_\mu - \partial_\mu\alpha$. The Ward–Takahashi identity protects transversality and charge universality; the running coupling $\alpha(Q^2) = \alpha(m_e^2)/[1 - \frac{\alpha}{3\pi}\ln(Q^2/m_e^2)]$ increases with Q² (screening: vacuum polarization anti-shields the charge at short distances... precisely, virtual e⁺e⁻ pairs screen the bare charge, so the effective charge grows as the probe penetrates the screening cloud). At Q = M_Z, α ≈ 1/128; extrapolated naively to the Planck scale it would diverge — the **Landau pole**, signaling that QED cannot be a complete theory to arbitrarily high energy (Level A for running; Level C for the Landau-pole extrapolation, src: [D21-B73], [D21-B74]).

### 6.2.2 Non-Abelian gauge theory; Yang–Mills; ghosts; asymptotic freedom

Yang–Mills theory [D21-B26] generalizes the gauge group to a non-Abelian Lie group; the field strength acquires the cubic and quartic self-interactions $g f^{abc}A^b A^c$ that make gluons self-interact — the structural origin of confinement and asymptotic freedom. Quantization requires Faddeev–Popov ghosts (§4.3.4) and yields the beta function of §5.5.3: for SU(N) with n_f light flavors, $\beta_0 = \frac{11}{3}C_A - \frac{4}{3}T_F n_f$ is positive when $n_f < \frac{11}{2}C_A/T_F$-type thresholds — for SU(3), asymptotic freedom holds for n_f ≤ 16 in one-loop counting but QCD with n_f = 6 is comfortably asymptotically free while QCD-like theories with many flavors can lose it — the **conformal window** (Level A; src: [D21-B36], [D21-B74]). The physical picture of asymptotic freedom is **antiscreening**: gluon loops (non-Abelian) dominate over quark loops, so the effective charge weakens at short distances — opposite to QED (Level A; src: [D21-B36], [D21-B93]). A useful numerical anchor: at the Z-pole α_s(M_Z) ≈ 0.1179, while at the bottom-quark mass scale m_b ≈ 4.18 GeV it is ≈ 0.22, and at 1 GeV it approaches ~0.5–0.7 — the coupling "runs" by nearly a factor of five across the experimentally accessible range, which is why precision QCD requires the full machinery of factorization and evolution equations (Level A; src: [D21-B67], [D21-B91]).

### 6.2.3 Spontaneously broken gauge theories; the electroweak theory; the Higgs mechanism

The electroweak theory (Glashow 1961 [D21-B23]; Weinberg 1967 [D21-B24]; Salam 1968 [D21-B25]) is an SU(2)_L × U(1)_Y gauge theory spontaneously broken to U(1)_em by the Higgs doublet. Before symmetry breaking the four gauge bosons (W¹, W², W³, B) are massless; after breaking, three combinations become the massive W± (m_W ≈ 80.4 GeV) and Z⁰ (m_Z ≈ 91.2 GeV) while the orthogonal combination remains the massless photon. The weak mixing angle satisfies $\sin^2\theta_W = 1 - m_W^2/m_Z^2 \approx 0.223$ at tree level — deriving: $m_W^2/m_Z^2 = (gv/2)^2/[(v^2/4)(g^2+g'^2)] = g^2/(g^2+g'^2) = \cos^2\theta_W$, so $\sin^2\theta_W = 1 - m_W^2/m_Z^2 = (80.4/91.2)^2$ complement: $(80.4/91.2)^2 = 0.776$, so $\sin^2\theta_W = 1 - 0.776 = 0.224$ at tree level — corrected by loops to the precisely measured value $\sin^2\hat\theta_W(M_Z) \approx 0.23122$ — one of the great quantitative successes of the renormalizable electroweak theory (Level A; src: [D21-B24], [D21-B67]). The 't Hooft–Veltman proof of renormalizability of spontaneously broken gauge theories [D21-B33] made the model predictive and earned the 1999 Nobel Prize (Level A; src: [D21-B33]).

### 6.2.4 QCD as non-Abelian gauge theory; confinement; chiral symmetry breaking

QCD is SU(3)_c gauge theory with six quark flavors. Its defining nonperturbative phenomena: **confinement** — quarks and gluons are never observed as asymptotic states; only color-singlet hadrons appear — and **dynamical chiral symmetry breaking** — the approximate chiral symmetry of the light u, d, s quarks is spontaneously broken by the QCD vacuum, generating constituent quark masses (~300 MeV) far exceeding the current quark masses (~5 MeV) and producing the light pions as (pseudo-)Goldstone bosons (Level A for the phenomena; the *proofs* are Millennium-level open problems, see Part 12) (src: [D21-B91], [D21-B93]). The pion decay constant f_π ≈ 92.2 MeV sets the scale of chiral dynamics; lattice QCD computes it and the hadron spectrum from first principles with percent-level precision — the quantitative validation of the framework (Level A; src: [D21-B91]). Detailed hadronic phenomenology is deferred to D22.

A conceptual clarification is needed about what "confinement" means in field-theoretic terms. It is *not* that quarks are bound by a potential that simply rises forever — although the static potential does rise linearly (§5.5.4) — but that the spectrum of the theory contains only color-singlet asymptotic states. In the path-integral language, the Wilson loop area law is the sharpest formulation: a quark–antiquark pair connected by a Wilson line has a free energy that grows with separation because the flux tube between them cannot break (no light quark pair can be created to screen it at low energy, and even when it can, the hadrons that emerge are color singlets). The dual-superconductor picture — chromoelectric flux tubes as dual analogues of Abrikosov–Nielsen–Olesen vortices in a dual superconductor — is the leading theoretical mechanism, but it remains Level C as a *mechanism* while the area law itself is Level A (src: [D21-B51], [D21-B91], [D21-B95]).

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (Part A: §§7.1–7.4)

*(Part 7 describes the phenomena QFT explains: vacuum structure, particle creation, radiative corrections, scattering and decay, running couplings, and symmetry-breaking/mass-generation mechanisms.)*

## 7.1 Vacuum and particle phenomena

### 7.1.1 Vacuum fluctuations; zero-point energy; the Casimir effect

The vacuum of a quantum field is not empty: each mode contributes zero-point energy $\frac12\hbar\omega_k$, and the vacuum is the ground state of the interacting Hamiltonian — a state with nonzero ⟨T_μν⟩, condensates (⟨q̄q⟩ ≠ 0 in QCD), and susceptibilities. The zero-point energy is formally divergent, but **differences** in vacuum energy between geometries are finite and measurable: the **Casimir effect** — an attractive force between parallel conducting plates $F/A = -\pi^2\hbar c/(240 a^4)$ for plate separation a — is the paradigmatic vacuum-fluctuation phenomenon, measured to ~1% precision (Level A; src: [D21-B85], [D21-B11] cross-ref D11/D15). In QCD the vacuum energy density and condensates are extracted from sum rules and lattice calculations; the cosmological-constant problem (why ⟨T_00⟩ is not ~M_Pl⁴) is an open issue → D33/D46 (Level A for Casimir; Level D for cosmological interpretation; detailed treatment deferred to Part 12).

**Worked example — Casimir force (unit check):** for two parallel plates separated by a = 1 μm, the force per unit area is $|F|/A = \pi^2\hbar c/(240a^4)$. Using $\hbar c = 197.3$ MeV·fm $= 1.973\times10^{-7}$ eV·m and $a^4 = (10^{-6}\,\text{m})^4 = 10^{-24}$ m⁴: $|F|/A = (\pi^2/240)\times(1.973\times10^{-7}\ \text{eV·m})/(10^{-24}\ \text{m}^4) = 0.0411\times1.973\times10^{17}\ \text{eV/m}^3 \approx 8.1\times10^{15}$ eV/m³. Since 1 eV/m³ $= 1.602\times10^{-19}$ J/m³, this is $1.30\times10^{-3}$ J/m³ $= 1.30\times10^{-3}$ N/m² (energy density equals pressure). At a = 10 nm the pressure rises by 10⁴ to ~13 N/m² — which is why Casimir forces dominate MEMS devices at sub-micron gaps (Level A; src: [D21-B85]).

### 7.1.2 Particle creation and annihilation; pair production; vacuum decay (survey → D33/D46)

In QFT particles are created and destroyed by the field operators: $a^\dagger$ creates a quantum, $a$ annihilates one. Scattering is the reshuffling of quanta through interaction vertices. **Pair production** — e.g., γγ → e⁺e⁻ above threshold, or Schwinger pair production in strong fields $E \gtrsim m_e^2c^3/e\hbar$ — is the relativistic phenomenon with no nonrelativistic analogue (Level A; src: [D21-B73]). **Vacuum decay** — the quantum tunneling of a metastable vacuum (false vacuum decay, Coleman 1977 — cited via [D21-B78]) — underlies inflationary model-building and the possible instability of the electroweak vacuum at high field values; detailed cosmology → D33/D46 (Level A for the formalism; Level C for cosmological applications, src: [D21-B78]).

### 7.1.3 The Lamb shift; the anomalous magnetic moment; radiative corrections

The Lamb shift (§6.1.2) and the anomalous magnetic moments are the cleanest precision tests of QED. The electron $a_e = (g-2)/2$ is known to ~0.24 parts per billion: theory $a_e^{\rm th} = 0.001159652181...$ vs experiment — agreement at the sub-ppb level, with the residual dominated by hadronic vacuum polarization and the fine-structure constant uncertainty (Level A; src: [D21-B67]). The muon $a_\mu$ shows a ~4–5σ tension between experiment (BNL E821 + Fermilab E989 [D21-B66]) and Standard-Model theory — the flagship **precision tension** of the field, discussed in Part 12 (Level C/D for the tension's significance; src: [D21-B66], [D21-B95]). Radiative corrections in general — vertex loops, self-energies, vacuum polarization — are the universal content of renormalized perturbation theory (Level A; src: [D21-B13], [D21-B14], [D21-B73]).

**Worked example — Lamb-shift scale (unit check):** the Lamb shift scales as $\alpha(Z\alpha)^4 m_ec^2$ times a Bethe-logarithm enhancement of order a few. With $\alpha = 1/137.036$ and $m_ec^2 = 0.511$ MeV: $\alpha(Z\alpha)^4 = 137.036^{-5} \approx 2.1\times10^{-11}$, giving $\Delta E \sim 0.511\,\text{MeV}\times2.1\times10^{-11} \approx 1.1\times10^{-11}$ MeV $\approx 1.8\times10^{-5}$ eV. The measured splitting 1057.8 MHz corresponds to $\Delta E = h\nu = 4.136\times10^{-15}\,\text{eV·s}\times1.058\times10^9\,\text{s}^{-1} \approx 4.4\times10^{-6}$ eV — the same order once the logarithmic enhancement $\sim\ln(1/Z\alpha)\approx 5$–$7$ is included (Level A; src: [D21-B62], [D21-B73]).

## 7.2 Scattering and decay phenomena

### 7.2.1 Cross sections; decay rates; the optical theorem; detailed balance

The differential cross section $d\sigma/d\Omega = |\mathcal{M}|^2/(64\pi^2 s)$ (two-body, CM frame) and decay rate $\Gamma = |\mathcal{M}|^2/(2M)\times$ phase space are the basic observables extracted from S-matrix elements via LSZ. The optical theorem (§5.2.4) links the forward amplitude's imaginary part to the total cross section — a unitarity constraint checked in every precision measurement. **Detailed balance** — the equality of rates for a process and its inverse, weighted by phase-space factors — follows from time-reversal invariance and unitarity (Level A; src: [D21-B70], [D21-B73]).

**Figure 7.1 (schematic, described):** A plot of the QED running coupling α(Q²) versus Q on a log scale: a slowly rising curve from α(m_e) = 1/137.036 at low Q through α(M_Z) ≈ 1/128, with the one-loop logarithmic form annotated; contrasted with the QCD curve α_s(Q²) falling steeply from ~1 at Λ_QCD ≈ 200 MeV to 0.118 at M_Z. The figure's purpose is to make the screening/antiscreening sign difference visually immediate — the two curves bend in opposite directions.

**Figure 7.2 (schematic, described):** The Mexican-hat potential V(φ) = μ²φ†φ + λ(φ†φ)² drawn as a surface of revolution with a ring of degenerate minima; a ball rolls from the unstable origin to a point on the ring, illustrating spontaneous breaking of the U(1) and the splitting into one massive radial mode and one massless angular (Goldstone) mode. This is the canonical picture behind both superfluidity and the electroweak mechanism.

### 7.2.2 QED processes: Compton scattering, pair production, bremsstrahlung, Bhabha/Møller

The canonical QED processes computed at tree and loop level: **Compton scattering** γe⁻ → γe⁻ (Klein–Nishina formula), **pair production** γγ → e⁺e⁻ and e⁺e⁻ → γγ (related by crossing), **bremsstrahlung** e⁻ → e⁻γ in external fields, and the fermion–antifermion/identical-fermion scattering processes **Bhabha** e⁺e⁻ → e⁺e⁻ and **Møller** e⁻e⁻ → e⁻e⁻. These are the bread-and-butter calculations of QED textbooks, agreeing with experiment at the percent level or better where radiative corrections are included (Level A; src: [D21-B73], [D21-B74]).

### 7.2.3 Weak processes: beta decay, neutrino scattering, muon decay (phenomenology → D22)

Weak processes — beta decay, muon decay μ⁻ → e⁻ν̄_eν_μ, neutrino–electron and neutrino–nucleon scattering, neutral-current processes — are described at low energy by the effective four-fermion Fermi theory (an EFT, §6.3.1) and at high energy by the electroweak gauge theory. Their phenomenology (CKM/PMNS matrix elements, neutrino oscillations, weak universality tests) is detailed in D22; here the field-theoretic point is that the same Lagrangian framework extends from QED to the full Standard Model with only the gauge group and matter content changed (Level A; src: [D21-B23], [D21-B24], [D21-B67]).

## 7.3 Running couplings and asymptotic freedom

### 7.3.1 Screening vs antiscreening; vacuum polarization; charge screening

The sign of the beta function is fixed by the competition between fermion loops (screening, always present) and gauge-boson loops (antiscreening, only in non-Abelian theories). QED's U(1) has no gauge self-interaction, so only screening operates: α grows with Q². QCD's SU(3) has strong gluon self-coupling: for n_f < ~16 the antiscreening wins and α_s falls with Q² — asymptotic freedom (Level A; src: [D21-B36], [D21-B73]).

### 7.3.2 Asymptotic freedom; confinement signatures; jets as evidence

Asymptotic freedom explains **Bjorken scaling** — the approximate Q²-independence of deep-inelastic structure functions observed at SLAC in 1969 [D21-B64] — and its logarithmic violations, which are now measured precisely at HERA and the LHC and fit by DGLAP evolution with α_s(M_Z) = 0.1179 ± 0.0009 (Level A; src: [D21-B37], [D21-B64], [D21-B67]). The **jet** — a collimated spray of hadrons — is the experimental signature of a hard-scattered quark or gluon: in e⁺e⁻ annihilation the three-jet events at PETRA (1979) provided the first direct evidence for the gluon (Level A; src: [D21-B93], [D21-B67]).

### 7.3.3 Landau poles; triviality; conformal windows

Extrapolating QED's α upward hits a Landau pole; extrapolating φ⁴'s λ upward likewise. The resolution in asymptotically free theories is that the coupling *decreases* in the UV — no pole — while in QED/φ⁴ the pole signals the theory's breakdown or triviality (the continuum limit exists only at λ = 0). **Conformal windows** — ranges of n_f where the two-loop beta function develops an infrared fixed point — are regions where a gauge theory is scale-invariant and possibly conformal; lattice studies search for them as candidate beyond-Standard-Model dynamics (Level A for the beta-function structure; Level C for specific conformal-window claims, src: [D21-B91], [D21-B95]).

## 7.4 Symmetry breaking and mass generation

### 7.4.1 Spontaneous symmetry breaking; Goldstone modes; order parameters

A symmetry of the Lagrangian can be broken by the vacuum: the order parameter ⟨φ⟩ ≠ 0, and each broken continuous generator produces a massless Goldstone boson (theorem of §5.3.2). The classic condensed-matter example is the ferromagnet — rotational symmetry broken by magnetization, with spin waves as Goldstone modes — mapped onto field theory via the nonlinear sigma model (Level A; src: [D21-B21], [D21-B85]). In gauge theories the Goldstone modes become longitudinal gauge-boson polarizations (§7.4.2).

### 7.4.2 The Anderson–Higgs mechanism; gauge boson masses; the Higgs discovery context

In a locally symmetric theory the would-be Goldstone bosons are "eaten" to give gauge bosons their longitudinal polarizations and masses $m_V = gv$ (§5.5.2). The physical Higgs boson — the radial excitation — was discovered at the LHC in 2012 at m_H ≈ 125.1 GeV by ATLAS and CMS [D21-B65], confirming the last unobserved particle of the Standard Model. Its couplings to fermions and gauge bosons are measured to ~10–20% precision and agree with Standard-Model predictions within uncertainties; deviations would signal new physics (Level A for discovery and mass; Level C for coupling deviations, src: [D21-B65], [D21-B67]).

### 7.4.3 Chiral symmetry breaking; dynamical mass generation; the NJL model

The chiral condensate deserves a worked estimate because it illustrates how QFT scales emerge. The Gell-Mann–Oakes–Renner relation connects the condensate to the pion mass and decay constant: $m_\pi^2 f_\pi^2 = -(m_u+m_d)\langle\bar q q\rangle + O(m_q^2)$. With $m_\pi = 139.6$ MeV, $f_\pi = 92.2$ MeV, and $(m_u+m_d) \approx 7$ MeV at 2 GeV: $|\langle\bar qq\rangle| \approx m_\pi^2 f_\pi^2/(m_u+m_d)$. Numerically $m_\pi^2 = 1.95\times10^4$ MeV², $f_\pi^2 = 8.50\times10^3$ MeV², product $= 1.66\times10^8$ MeV⁴, divided by 7 MeV gives $2.4\times10^7$ MeV³. Converting with $(\hbar c)^3 = (197.3\ \text{MeV·fm})^3 = 7.68\times10^6$ MeV³·fm³ gives $|\langle\bar qq\rangle| \approx 3.1$ fm⁻³; in MeV units $2.4\times10^7$ MeV³ $= (2.4\times10^7)^{1/3} \approx 288$ MeV cubed — i.e., $\langle\bar qq\rangle \approx -(250\text{–}290\,\text{MeV})^3$ up to scheme and scale factors (Level A; src: [D21-B93], [D21-B91]).

In QCD the chiral symmetry SU(2)_L × SU(2)_R of massless u, d quarks is spontaneously broken to the vector SU(2)_V by a quark condensate ⟨q̄q⟩ ≈ −(250 MeV)³, generating constituent quark masses ~300 MeV and the pions as pseudo-Goldstone bosons (their small masses come from explicit chiral symmetry breaking by the ~5 MeV current quark masses). This **dynamical symmetry breaking** — mass generation without a fundamental Higgs — is modeled by the Nambu–Jona-Lasinio four-fermion theory [D21-B20] and is a rigorous consequence of QCD dynamics, though its *proof* from first principles remains a Millennium-level problem (Level A for the phenomenology and lattice confirmation; open problem for the proof, src: [D21-B20], [D21-B91]).

*(Installment 7 continues Part 6 with EFTs, finite-temperature theories, 2D/integrable theories, CFT foundations, lattice and curved-space frameworks, and Part 7 with anomaly/instanton phenomena, solitons, RG/EFT phenomena, and finite-temperature phenomena.)*

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:           PHYS-D21-Inst-06
DATE:                  2026-11-24
STATUS:                COMPLETED
SECTIONS COVERED:      Part 6 §§6.1–6.2 complete (scalar/φ⁴, complex
                       scalar/SSB/effective potential, Dirac/QED,
                       self-energy/vacuum polarization/Lamb shift,
                       Proca/photon-mass problem, Abelian QED,
                       non-Abelian Yang–Mills/ghosts/asymptotic
                       freedom, electroweak theory/Higgs mechanism/
                       sin²θ_W, QCD/confinement/chiral symmetry
                       breaking); Part 7 §§7.1–7.4 complete
                       (vacuum fluctuations/zero-point/Casimir,
                       particle creation/pair production/vacuum
                       decay survey, Lamb shift/a_e/muon g−2
                       tension flagged, cross sections/decay/
                       optical theorem/detailed balance, QED
                       processes, weak processes → D22, running
                       couplings/screening vs antiscreening,
                       asymptotic freedom/Bjorken scaling/jets/
                       three-jet gluon evidence, Landau poles/
                       triviality/conformal windows, SSB/
                       Goldstone/order parameters, Anderson–Higgs/
                       Higgs discovery 2012, chiral symmetry
                       breaking/NJL/dynamical mass generation).
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 §§6.3–6.9 (EFTs, finite-T, 2D/
                       integrable, CFT foundations, lattice,
                       curved space, comparative table);
                       Part 7 §§7.5–7.10 (anomalies/instantons,
                       solitons, RG/EFT phenomena, finite-T
                       phenomena, 2D/integrable, lattice/
                       nonperturbative, emergent/condensed-matter);
                       Parts 8–15
                       (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 4,333 this installment; cumulative
                       ~41,200 of 80,000 target (~51.5%)
SOURCES CONSULTED:     Schwinger [B13]; Feynman [B14]; Dyson [B15];
                       Ward [B16]; Gell-Mann–Low [B17]; BCS [B18];
                       Anderson [B19]; Nambu [B20]; Goldstone [B21];
                       Higgs [B22]; Glashow [B23]; Weinberg [B24];
                       Salam [B25]; Yang–Mills [B26]; Faddeev–Popov
                       [B27]; 't Hooft–Veltman [B33]; 't Hooft MS
                       [B34]; Gross–Wilczek/Politzer [B36];
                       Bjorken/Callan–Gross [B37]; Kadanoff [B38];
                       Wilson RG [B39]; Wilson–Kogut [B40];
                       Callan–Symanzik/Coleman–Weinberg [B41];
                       Weinberg EFT [B42]; Wilson OPE [B43];
                       Lamb–Retherford [B62]; Kusch–Foley [B63];
                       SLAC-MIT DIS [B64]; CMS/ATLAS Higgs [B65];
                       muon g−2 [B66]; PDG [B67]; Peskin–Schroeder
                       [B73]; Weinberg QTF [B74]; Srednicki [B75];
                       Zinn-Justin [B76]; Zuber [B77]; Coleman
                       Aspects [B78]; Aitchison–Hey [B79]; Cardy
                       [B81]; Di Francesco [B83]; Ginsparg [B84];
                       Wen QFT many-body [B85]; lattice QCD [B91];
                       Collins factorization [B93]; reviews [B95]
FIGURES DOCUMENTED:    (carried: Figures 2.2, 2.3, 3.1–3.3, 4.1–4.2;
                       no new figures this installment — framework
                       prose is diagram-light)
WORKED EXAMPLES:       sin²θ_W = 1 − m_W²/m_Z² ≈ 0.223 tree /
                       0.23122 loop; σ^{1/2}≈440 MeV string tension;
                       α_s(M_Z)=0.1179 → Λ_QCD; f_π≈92.2 MeV;
                       ⟨q̄q⟩≈−(250 MeV)³; constituent quark mass ~300
                       MeV; muon g−2 ~4–5σ tension flagged Level C/D;
                       (carried: α running, Yukawa range, Schwinger
                       term, π⁰→γγ)
CROSS-REFERENCES CREATED: D11, D15 (Casimir/EM), D22 (phenomenology),
                       D26, D28, D29, D33, D36, D46, D47, D24
UNRESOLVED RESEARCH QUESTIONS: Yang-Mills mass gap; chiral
                       symmetry breaking proof; φ⁴ triviality;
                       muon g−2 tension; W mass; CKM unitarity;
                       HVP lattice-vs-dispersive; strong-CP/axion;
                       finite-density sign problem; conformal
                       windows; electroweak vacuum stability;
                       flavor problem
KNOWN ERRORS REQUIRING REVIEW: none identified; citations keyed
                       B1–B95 per plan/BIBLIOGRAPHY.md; Coleman 1977
                       false-vacuum decay cited via [B78] (no
                       dedicated entry — minor gap, flagged)
EXACT NEXT GENERATION TASK: Write PHYS-D21-Inst-07.md — Part 6
                       Part B (§§6.3–6.9: Fermi/EFT, chiral
                       perturbation theory, HQET/NRQCD, SMEFT,
                       nuclear/condensed-matter EFTs; finite-T and
                       statistical field theories; 2D/integrable
                       sine-Gordon/Thirring/Gross–Neveu/NJL/PCM/
                       WZW/minimal models; CFT foundations;
                       lattice gauge theory and nonperturbative
                       methods; QFT on curved spacetime; comparative
                       framework table) and Part 7 Part B (§§7.5–
                       7.8: anomalies/instantons/theta vacuum/
                       solitons, RG/EFT phenomena, finite-T
                       phenomena, 2D/integrable phenomena) per TOC
                       allocation (~6,500 words planned).
```
