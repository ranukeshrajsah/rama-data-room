---
title: "PHYSICS DOMAIN 23 — NUCLEAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/installments/PHYS-D23-Inst-06.md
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
actual_word_count: "~7,900 (this installment; see continuity record)"
completion_status: "IN PROGRESS — Installment 6 of 10 planned (see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics (scattering, partial waves, tunneling), statistical mechanics (Maxwell averages, level densities), nuclear mass data conventions (Parts 1–5 of this treatise)"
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
ACTUAL WORD COUNT:      ~7,900 (this installment; see continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 10 planned (see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics (scattering, partial waves, tunneling), statistical mechanics (Maxwell averages, level densities), nuclear mass data conventions (Parts 1–5 of this treatise)
PRIMARY SUBJECTS:       Reaction equations (Rutherford limit, optical model, Hauser–Feshbach, fusion penetrability, S-factor, β-delayed neutrons); decay equations (α WKB/Geiger–Nuttall, β ft law, γ widths); Part 6 structure models: liquid drop, Fermi gas, shell model, Nilsson, collective model, pairing, cluster models, beyond-mean-field, ab initio, energy-density functionals
RELATED DOMAINS:        PHYS-D03, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D26, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D45
MATHEMATICAL REQUIREMENTS: Rutherford scattering formula; complex optical potential; Hauser–Feshbach transmission-coefficient algebra; Hill–Wheeler penetrability; astrophysical S-factor and Gamow window; β-delayed-neutron probability integrals; WKB α action; Geiger–Nuttall law; Weisskopf evaporation widths; SEMF terms; Fermi-gas level density; Woods–Saxon and Nilsson Hamiltonians; BCS gap equation; rotational/vibrational spectra; cluster-model thresholds; GCM/RPA/QRPA formalism; chiral-EFT power counting; Skyrme/Gogny/covariant EDFs
EXPERIMENTAL REQUIREMENTS: None assumed; measurement methods documented in Part 8
PRIMARY SOURCES:        Rutherford 1911; Geiger–Nuttall 1912; Gamow 1928; Gurney–Condon 1928; Fermi 1933; Bethe–Weizsäcker 1935; Bethe 1942; Bohr–Wheeler 1939; Hauser–Feshbach 1952; Feshbach–Porter–Thomas 1957; Nilsson 1955; Bohr–Mottelson 1953/1975; Jensen–Mayer 1955; Burbidge et al. 1957; Duflo–Zuker 1995; Goriely et al. 2013; Carlson et al. 2015
SECONDARY SOURCES:      Blatt–Weisskopf; Krane; Wong; Heyde; Bohr–Mottelson; Ring–Schuck; Preston–Bhaduri; Satchler; Vandenbosch–Huizenga; Fröbrich–Lipperheide; Caurier et al.; Bender–Heenen–Reinhard; Clayton; Greiner–Maruhn
KNOWN LIMITATIONS:      Installments 7–10 pending; Part 5 complete; Part 6 in progress (§6.1 done; §§6.2–6.4 deferred); Parts 7–15 incomplete
NEXT INSTALLMENT:       PHYS-D23-Inst-07.md (Part 6 §§6.2–6.4: reaction/fission/fusion models, decay models, comparative model table; then Part 7 §7.1 structure phenomena)
```

**Installment:** 06 · **Parts covered:** Part 5 §§5.4–5.6 (reaction equations, decay equations, and the master equation catalog — completing Part 5) and Part 6 §6.1 (all ten structure-model frameworks: liquid drop through energy-density functionals) · **Evidence classification:** Level A–E tags applied inline with source keys [D23-Bnn] per `plan/BIBLIOGRAPHY.md`.

---

# PART 5 (CONCLUSION) + PART 6 — REACTION/DECAY EQUATIONS, THE EQUATION CATALOG, AND STRUCTURE MODELS

## Installment 6: Completion of the fundamental-equations catalog, then the theoretical model landscape

*(Installment 5 covered conservation laws, mass systematics, and structure equations (§§5.1–5.3). This installment closes Part 5 with the reaction and decay equations of §§5.4–5.5 and the consolidated equation catalog of §5.6, then opens Part 6 — Theoretical Frameworks & Models — with the complete structure-model survey of §6.1. §§6.2–6.4 (reaction/fission/fusion frameworks, decay models, and the comparative validity table) follow in Installment 7.)*

## 5.4 Reaction equations

### 5.4.1 Rutherford scattering: the classical limit and its limits of validity

The Rutherford differential cross section — the point at which classical mechanics meets nuclear physics — describes the Coulomb scattering of a charged projectile of charge *z* and kinetic energy *E* by a nucleus of charge *Z*:

$$\frac{d\sigma}{d\Omega} = \left(\frac{k z Z e^2}{4E_{\mathrm{cm}}}\right)^2 \csc^4\frac{\theta}{2}, \qquad k = \frac{1}{4\pi\varepsilon_0} = 1.44\ \mathrm{MeV\,fm},$$

with *θ* the center-of-mass scattering angle (Level A; src: [D23-B1]). The corresponding impact-parameter relation for a hyperbolic trajectory is

$$b = \frac{k z Z e^2}{2E_{\mathrm{cm}}}\cot\frac{\theta}{2},$$

so the head-on distance of closest approach (θ = 180°) is *r*_min = *kzZe*²/*E*_cm, and 90° scattering occurs at impact parameter *b*₉₀ = *kzZe*²/(2*E*_cm) (Level A; src: [D23-B1]; [D23-B80]).

Three regimes of validity must be stated explicitly. First, the formula assumes point charges and a pure 1/*r* potential; it fails when the distance of closest approach approaches the nuclear radius *R* ≈ 1.2*A*^{1/3} fm, where the strong interaction takes over — the Geiger–Marsden experiment worked because 5.5 MeV α particles on gold had *r*_min ≈ 40 fm ≫ *R* ≈ 7 fm (Level A; src: [D23-B1]). Second, it assumes a classical trajectory; quantum-mechanically the exact solution of the Coulomb problem is the Mott cross section, which reduces to Rutherford's formula away from the forward direction, while at small angles diffraction from the nuclear edge dominates and the pure Coulomb form must be replaced by the optical model of §5.4.2 (Level B; src: [D23-B90]; [D23-B93]). Third, the formula neglects nuclear recoil unless *E*_cm is used — for projectile mass *m* on target *M*, *E*_cm = *E*_lab·*M*/(*m*+*M*), a correction of order *A*_p/(*A*_p + *A*_T) that reaches ~2% for α on heavy targets and ~10% for light symmetric systems (Level A; src: [D23-B80]; [D23-B86]).

**Worked example — Rutherford cross section for 5 MeV α on ²⁰⁸Pb.** (Level A; constants CODATA 2022 [D23-B102] as tabulated in [D23-B80].)

*Given:* α particles (z = 2) with *E*_lab = 5.00 MeV incident on ²⁰⁸Pb (*Z* = 82, *A* = 208).

*Compute E_cm:* E_cm = 5.00 × 208/(4 + 208) = 5.00 × 0.9808 = 4.904 MeV. *Check:* for a heavy target E_cm ≈ E_lab; the 2% recoil correction is included here for completeness.

*Compute the cross section at θ = 90°:* zZ = 164, kzZe² = 1.44 × 164 = 236.2 MeV·fm, so kzZe²/(4E_cm) = 236.2/(4 × 4.904) = 12.04 fm. Then dσ/dΩ = (12.04 fm)² × csc⁴(45°) = 145.0 fm² × (√2)⁴ = 145.0 × 4 = 580 fm²/sr. *Unit check:* (MeV·fm/MeV)² = fm²; 1 barn = 100 fm², so dσ/dΩ ≈ 5.80 b/sr — a large cross section because the Coulomb interaction at 5 MeV is far from saturated; the Geiger–Marsden apparatus measured exactly this regime. *Distance check:* r_min(head-on) = kzZe²/E_cm = 236.2/4.904 = 48.2 fm, vs R(Pb) ≈ 1.2 × 208^{1/3} = 7.1 fm — the pure-Coulomb approximation is excellent (r_min/R ≈ 6.8). *Application:* the same formula with modern silicon-detector normalization underlies absolute cross-section measurements of elastic scattering, and its breakdown at small impact parameters defines the onset of the nuclear (optical-model) regime.

### 5.4.2 The optical model: a complex potential for the nucleus

When projectiles penetrate the nuclear surface, the interaction is no longer a point Coulomb potential but a finite-range complex potential. The **optical model** writes the relative-motion Schrödinger equation as

$$\left[-\frac{\hbar^2}{2\mu}\nabla^2 + V(r) + iW(r) + V_{so}(r)\,\mathbf{l}\cdot\mathbf{s} - E\right]\psi = 0,$$

where *V*(*r*) is the real part (typically a Woods–Saxon or folded potential, §3.3.1 and §5.3.1), *iW*(*r*) is the imaginary (absorptive) part accounting for all non-elastic channels — compound formation, inelastic excitation, transfer — and *V*_so is the spin–orbit term (Level B; src: [D23-B28]; [D23-B93]; [D23-B90]). The analogy to light optics is literal: the imaginary potential removes flux from the elastic channel exactly as an absorbing medium removes light intensity.

Partial-wave analysis gives the elastic *S*-matrix elements *S*_l = *e*^{2iδ_l} in the absence of absorption, and |*S*_l| < 1 with absorption. The reaction (non-elastic) cross section is

$$\sigma_{\mathrm{reac}} = \frac{\pi}{k^2}\sum_l (2l+1)\,T_l, \qquad T_l = 1 - |S_l|^2,$$

while σ_el = (π/k²)Σ(2l+1)|1−S_l|² and the total follows from the optical theorem (Level A; src: [D23-B28]; [D23-B93]; [D23-B90]). The optical potential is energy-, mass-, and isospin-dependent; global parameterizations — the Koning–Delaroche global optical-model potential being the standard for nucleon scattering up to ~200 MeV — reproduce thousands of angular distributions with a handful of parameters per isospin channel (Level B; src: [D23-B48]; [D23-B93]). Its microscopic foundation is the folding model: *V*(*r*) is the convolution of a nuclear density with an effective nucleon–nucleon interaction (M3Y or G-matrix derived), and *W* is related to the imaginary part of the nucleon self-energy in nuclear matter — the same many-body physics as Part 4 §4.2 (Level B; src: [D23-B58]; [D23-B93]). The optical model is deliberately phenomenological: it is not a Hamiltonian eigenvalue problem but a parameterization of the exact Feshbach projection of the many-body Hilbert space onto elastic and non-elastic subspaces (Level B; src: [D23-B26]).

### 5.4.3 The Hauser–Feshbach compound-nucleus cross section

When the optical model says flux is absorbed, the compound-nucleus picture of Bohr's 1936 hypothesis (§2.5.5; Level A for the historical hypothesis; src: [D23-B26]) takes over: the projectile and target fuse into a long-lived intermediate system that forgets its formation history, and decays statistically. Hauser and Feshbach (1952) converted this picture into the standard formula for the cross section of a reaction *a* + *A* → *b* + *B* through a compound nucleus of spin *J*:

$$\sigma_{ab} = \frac{\pi}{k_a^2}\sum_J (2J+1)\,\frac{T^a_{c,J}\,T^b_{c,J}}{\sum_c T^c_{c,J}}\;W_{ab},$$

where *k*_a is the entrance-channel wave number, *T^a_{c,J}* are the transmission coefficients (the same *T*_l summed over partial waves and averaged over channel spins, §5.4.2 and §4.4.3), the denominator sums over **all** open decay channels *c* of the compound nucleus, and *W*_{ab} is the width-fluctuation correction factor accounting for the non-statistical correlations between formation and decay widths (Level A; src: [D23-B27]; [D23-B26]). The formula embodies three deep assumptions, each testable: (i) formation and decay are statistically independent except through *W*; (ii) the compound nucleus lives long enough to equilibrate (lifetime ≫ 10⁻²¹ s, so many overlapping resonances participate); (iii) transmission coefficients factorize so that detailed balance (§5.1.3) holds (Level A; src: [D23-B27]; [D23-B26]).

The formula is the workhorse of evaluated nuclear data: ENDF/B, JENDL, and TENDL libraries compute neutron-induced cross sections for applications from 10⁻⁵ eV to hundreds of MeV using Hauser–Feshbach in the resolved and unresolved resonance regions, with pre-equilibrium and direct components added where statistical equilibrium fails (§4.4.3; Level A; src: [D23-B47]; [D23-B103]; [D23-B48]). Its failures are equally instructive: at low neutron energies individual resonances must be resolved explicitly rather than averaged; at high energies and for weakly bound projectiles, pre-equilibrium and direct processes dominate; and for exotic neutron-rich nuclei the level density enters the denominator so sensitively that uncertainties in ρ(*E*_x) (Part 4 §4.6.2) propagate directly into astrophysical reaction-rate uncertainties (Level B; src: [D23-B40]; [D23-B92]; [D23-B125]; [D23-B126]).

### 5.4.4 Barrier penetration for fusion; the astrophysical S-factor and Gamow window

Charged-particle reactions in stars and on Earth both face the Coulomb barrier *V*_b of §3.4.4. The penetrability through the barrier is computed by the Hill–Wheeler formula (§4.4.5),

$$P_l(E) = \frac{1}{1 + e^{2G_l(E)}}, \qquad G_l(E) = \frac{2}{\hbar}\int_{r_1}^{r_2}\sqrt{2\mu\,[V_l(r) - E]}\,dr,$$

where *V*_l(*r*) = *V*_N(*r*) + *Z*₁*Z*₂*e*²/(4πε₀*r*) + ℏ²*l*(*l*+1)/(2μr²) includes the nuclear potential, the Coulomb repulsion, and the centrifugal term (Level B; src: [D23-B22]; [D23-B92]). Below the barrier the cross section is σ(E) ≈ (π/k²)Σ(2*l*+1)*T*_l with *T*_l ≈ *P*_l, an exponential suppression that no classical treatment can reproduce.

Astrophysics lives in this exponential regime, so cross sections are measured and tabulated not as σ but as the **astrophysical S-factor**

$$S(E) = E\,\sigma(E)\,e^{2\pi\eta}, \qquad \eta = \frac{Z_1 Z_2 e^2}{4\pi\varepsilon_0\hbar v} = \frac{Z_1 Z_2 e^2}{4\pi\varepsilon_0\hbar}\sqrt{\frac{\mu}{2E}},$$

which removes the dominant *s*-wave penetrability so that *S*(*E*) is a slowly varying function of energy — dominated by nuclear structure rather than barrier tunneling, and extrapolable to stellar energies far below laboratory reach (Level A; src: [D23-B30]; [D23-B95]; [D23-B34]). The thermonuclear reactivity is the Maxwellian average

$$\langle\sigma v\rangle = \left(\frac{8}{\pi\mu}\right)^{1/2}\frac{1}{(kT)^3}\int_0^\infty S(E)\,\exp\left(-\frac{E}{kT} - 2\pi\eta(E)\right)dE,$$

evaluated by steepest descent at the **Gamow window** *E*₀ = (0.1220 *Z*₁²*Z*₂²*A*T*₆²)^{1/3} MeV (with *A* the reduced mass in amu and *T*₆ the temperature in 10⁶ K) of width Δ ≈ 4√(*E*₀*kT*/3); reactions proceed overwhelmingly through this narrow energy band (Level B; src: [D23-B95]; [D23-B34]; [D23-B125]).

The frontier complication is **deep sub-barrier fusion hindrance** and its complement, **coupled-channels enhancement**: coupling to collective excitations (vibrational/rotational states of deformed targets) lowers and splits the effective barrier and enhances sub-barrier fusion by orders of magnitude relative to the one-dimensional Hill–Wheeler estimate, while at the very lowest energies a steep falloff — hindrance — appears in medium-mass systems, interpreted variously as dynamical fusion hindrance or a repulsive core in the ion–ion potential (Level B; the phenomenon is experimentally secure; its microscopic explanation remains under active study, Level C; src: [D23-B48]; [D23-B92]). Astrophysical S-factor systematics for key reactions (¹²C(α,γ)¹⁶O, ¹⁴N(p,γ)¹⁵O, triple-α) are compiled in NACRE/STARLIB/REACLIB (Level A; src: [D23-B125]; [D23-B126]; [D23-B34]; [D23-B124]).

### 5.4.5 β-delayed neutron emission: probability formalism

For neutron-rich nuclei near the r-process path, β decay does not always populate bound states of the daughter: when the β-decay Q-value exceeds the neutron separation energy of the daughter, *Q*_βn = *Q*_β − *S*_n > 0, the daughter nucleus can emit a neutron — **β-delayed neutron emission** (Level A; src: [D23-B44]; [D23-B80]). The formalism treats the decay as a two-step statistical process: the β transition populates excited states of the (*Z*+1, *A*) nucleus according to the β-strength function *B*(GT; *E*_x), and each populated state decays by γ emission or neutron emission with branching given by the ratio of widths Γ_n/Γ_γ evaluated at the state's excitation energy (Level B; src: [D23-B82]; [D23-B44]). The delayed-neutron emission probability is

$$P_n = \sum_i \mathrm{BR}_\beta(i)\;P_n(i), \qquad P_n(i) \approx \frac{\Gamma_n(i)}{\Gamma_n(i) + \Gamma_\gamma(i)}$$

for states above the neutron threshold, with the sum running over populated levels (Level B; src: [D23-B82]; [D23-B44]). Because *P*_n depends on the β-strength distribution and the level density of the daughter, it is a sensitive probe of shell structure far from stability — *P*_n jumps discontinuously at shell closures where *S*_n collapses, making delayed-neutron spectroscopy a tool for locating new magic numbers (Level B; src: [D23-B59]; [D23-B44]).

Delayed neutrons are classified into six precursor groups by half-life (≈0.01 s to ~55 s), corresponding to the dominant precursors ⁸⁷Br, ¹³⁷I, ⁹⁰Rb and their neighbors; for thermal-neutron fission of ²³⁵U the total delayed-neutron yield is ν̄_βn ≈ 0.0165 neutrons per fission — small in number but decisive for reactor kinetics because they are emitted seconds after the prompt burst, providing the dominant reactivity feedback (Level A; src: [D23-B91]; [D23-B47]). The same framework extends to β-delayed proton and α emission near the proton drip line and to β-delayed fission in the heaviest actinides and superheavies, where the fission channel competes with neutron and γ emission (Level B; src: [D23-B39]; [D23-B44]).

## 5.5 Decay equations

### 5.5.1 α decay: the WKB tunneling formula and Geiger–Nuttall law

The α-decay decay constant is λ_α = *f*·*P*·ν with *P* = *e*^{−G}, the WKB action *G* through the Coulomb barrier, the preformation factor *f*, and the assault frequency ν (§4.5.1). In the equations-catalog form the key relations are

$$G = \frac{2}{\hbar}\int_{r_1}^{r_2}\sqrt{2\mu\left(\frac{Z_d e^2}{4\pi\varepsilon_0 r} - E_\alpha\right)}\,dr \approx 2\pi\eta \quad (r_1 \ll r_2),$$

$$\log_{10} T_{1/2} = a(Z_d) + b\,\frac{Z_d}{\sqrt{Q_\alpha}}, \qquad b \approx 1.6\ \mathrm{MeV}^{1/2}$$

(Level A for the law; Level B for the derivation; src: [D23-B2]; [D23-B13]; [D23-B14]; [D23-B91]). The exponential sensitivity — a few hundred keV in *Q*_α changing *T*_½ by orders of magnitude — is the single most robust empirical regularity in nuclear physics and underlies α spectroscopy as a probe of *Q*_α systematics, shell closures, and nuclear deformation (Level A; src: [D23-B44]).

**Worked example — WKB action and half-life estimate for ²³⁸U.** (Level B derivation; Level C for the order-of-magnitude absolute rate given approximations in *f* and ν; constants [D23-B102]; method [D23-B13]; [D23-B80].)

*Given:* ²³⁸U → ²³⁴Th + α, *Q*_α = 4.270 MeV, *E*_α ≈ 4.20 MeV, *Z*_d = 90, *T*_½ = 4.468 × 10⁹ yr (AME/NUBASE [D23-B45]; [D23-B44]).

*Compute η and G:* μ ≈ 4*u*·234/238 ≈ 3.94 u ≈ 3.67 GeV/c²; v_α = √(2E_α/μ_α·(μ/μ_α))… using the relative-motion velocity v = √(2E_α/μ_red·(m_α/μ)) with μ_red ≈ m_α = 3727 MeV/c² gives v ≈ c·√(2·4.20/3727) = c·0.0475. η = Z_d e²/(4πε₀ℏv) = 90 × 1.44 MeV·fm / (197.3 MeV·fm × 0.0475) = 129.6/9.37 ≈ 13.8. G ≈ 2πη ≈ 87. *Unit check:* η dimensionless (MeV·fm/(MeV·fm·v/c)); G dimensionless action. *Estimate the half-life:* T½ ≈ ln2·e^G/(f·ν) with ν ≈ v/(2R) ≈ 1.42×10⁷ m/s / (2 × 7.4×10⁻¹⁵ m) ≈ 9.6×10²⁰ s⁻¹, f ≈ 10⁻² (Level C estimate): ln T½ ≈ ln2 + 87 − ln(9.6×10¹⁸) = 87 − ln(1.39×10¹⁹) ≈ 87 − 44.1 ≈ 42.9 in natural-log units → T½ ≈ e^{42.9}·ln2… more precisely T½ = ln2·e^{G}/(fν) = 0.693·e^{87}/(10⁻²·9.6×10²⁰). e^{87} ≈ 6.1×10³⁷; numerator ≈ 4.2×10³⁷ s; denominator ≈ 9.6×10¹⁸ s⁻¹ → T½ ≈ 4.4×10¹⁸ s ≈ 1.4×10¹¹ yr — the right order of magnitude (within a factor ~30 of the measured 4.5×10⁹ yr), the residual being the crude assault frequency and preformation factor. *Physical reading:* the calculation demonstrates that α half-lives are controlled almost entirely by barrier penetration; nuclear-structure uncertainty enters only through *f* ≈ 10⁻²–10⁻¹. *Application:* the same WKB machinery with a fission barrier (§7.3) describes spontaneous fission; with a molecular-cluster barrier it describes cluster radioactivity (§7.5.1).

### 5.5.2 β decay: the phase-space ft law and allowed versus forbidden transitions

The β-decay rate constant is λ_β = ln 2·*f*(*Z*, *W*₀)·*B*/[*ft*-systematics], more precisely the comparative half-life

$$ft = \frac{K}{g_V^2 B(F) + g_A^2 B(GT)}, \qquad K = \frac{2\pi^3\hbar^7\ln 2}{m_e^5 c^4} \approx 6147\ \mathrm{s},$$

with allowed Fermi and Gamow–Teller matrix elements *B*(*F*), *B*(GT) (§4.5.2) (Level A; src: [D23-B4]; [D23-B80]; [D23-B124]). The classification scheme is by lepton partial wave and parity change: allowed (*l* = 0, no parity change, Δ*J* = 0, ±1, no 0→0 for GT), first-forbidden unique (*l* = 1, parity change, Δ*J* = 0, ±1, ±2), and higher forbiddenness, each suppressing the rate by powers of (*W*₀/*m*_e*c*²)² per unit forbiddenness (Level A; src: [D23-B4]; [D23-B80]). The Kurie plot — √[*N*(*p*)/(*pF*(*Z*, *W*))] versus *W* — is linear for allowed decays and acquires characteristic curvature for forbidden ones, providing the experimental classification (Level A; src: [D23-B44]; [D23-B70]). Electron capture competes with β⁺ emission and dominates for *Z* ≳ 60; bound-state EC in highly charged ions is a precision weak-interaction probe (Level A; src: [D23-B4]; [D23-B89]). The superallowed 0⁺→0⁺ Fermi decays supply *V*_ud for CKM unitarity tests — a nuclear observable serving particle physics (Level A; src: [D23-B124]; [D23-B4]).

### 5.5.3 γ-ray emission: Weisskopf widths, internal conversion, and detailed balance

γ decay proceeds by electromagnetic multipole transitions *L* with parity change (−1)^*L* for electric *EL* or (−1)^{*L*+1} for magnetic *ML*, the Weisskopf single-particle width

$$\Gamma_\gamma(WL) \approx \frac{8(L+1)}{L[(2L+1)!!]^2}\left(\frac{E_\gamma}{\hbar c}\right)^{2L+1}(\hbar c)\,R^{2L}, \qquad R \approx 1.2 A^{1/3}\ \mathrm{fm},$$

which scales as *E*_γ^{2*L*+1} and sets the natural scale for single-particle transition rates (§4.5.3) (Level A; src: [D23-B82]; [D23-B83]). Collective motion enhances γ strength enormously: the isovector giant dipole resonance concentrates ~100% of the energy-weighted *E*1 sum rule into a resonance at *E*_GDR ≈ 80*A*^{−1/3} MeV with width Γ ≈ 4–8 MeV, exhausting the Thomas–Reiche–Kuhn sum rule (Level A; src: [D23-B62]; [D23-B61]).

Two refinements complete the catalog. **Internal conversion** competes with γ emission: the transition energy can eject an atomic electron instead of a photon, with conversion coefficient α_IC = *N*_e/*N*_γ depending on *Z*, *E*_γ, and multipolarity; for low-energy high-*Z* transitions conversion dominates, which is why isomeric decays in heavy nuclei proceed largely by conversion electrons and why internal-conversion spectroscopy complements γ spectroscopy (Level A; src: [D23-B96]; [D23-B44]). **Detailed balance** connects the γ width to the inverse photoabsorption cross section via the reciprocity theorem of §5.1.3 and Part 4 §4.6.3, making γ-strength functions — the energy- and multipole-dependent distribution of electromagnetic strength — measurable by both decay and photo-nuclear experiments and essential input to Hauser–Feshbach γ competition (§5.4.3) and to p-process nucleosynthesis (Level B; src: [D23-B26]; [D23-B82]; [D23-B36]).

## 5.6 Equation catalog

The following table consolidates the working equations of Parts 3–5 into a single reference. Symbols and units are as defined in the cited sections; "flags" denote the dominant approximation or regime caveat. This catalog is the treatise's quick-reference layer; each entry points back to the section where its derivation and evidence level are given.

| # | Name | Equation (key form) | Symbols / units | Validity | Flags |
|---|------|--------------------|-----------------|----------|-------|
| 1 | Binding energy | B = [Z m_H + N m_n − M_atom]c² | masses in u or MeV/c²; B in MeV | All bound nuclei | atomic electrons included via m_H; exact |
| 2 | Mass excess | Δ(A,Z) = (M_atom − A u)c² | MeV | All nuclei | AME convention; exact |
| 3 | One-/two-neutron separation | S_n = Δ(A−1,Z) + Δ_n − Δ(A,Z) | MeV | Bound systems | shell-gap diagnostic |
| 4 | Q-value | Q = [ΣM_i − ΣM_f]c² | MeV | Any reaction/decay | exact mass balance |
| 5 | Two-body decay kinematics | E_α = Q·M_d/(M_d + m_α) | MeV | 2-body decays | recoil exact |
| 6 | Mean-field potential | U(r) = −V₀[1+exp((r−R)/a)]⁻¹ | V₀ ~50 MeV, R fm, a ~0.5 fm | Independent-particle approx | phenomenological |
| 7 | Spin–orbit term | V_so(r) **l**·**s** | MeV | Shell structure | drives magic numbers |
| 8 | Nilsson Hamiltonian | H = H_osc − κℏω₀[2**l**·**s** + μ(**l**² − ⟨l²⟩_N)] | ℏω₀ ≈ 41A^{−1/3} MeV | Deformed nuclei | asymptotic labels [Nn_zΛ]Ω^π |
| 9 | Pairing gap | Δ ≈ 12/√A MeV | MeV | Even–even systems | odd–even staggering |
| 10 | Rotational band | E(I,K) = E₀ + (ℏ²/2ℐ)[I(I+1) − K²] | ℐ = moment of inertia | Axially deformed rotors | K good quantum number |
| 11 | Vibrational phonon | E_λ ≈ ℏω_λ (quadrupole ~1–2 MeV) | MeV | Near-spherical vibrators | anharmonic corrections |
| 12 | SEMF | B = a_vA − a_sA^{2/3} − a_cZ²/A^{1/3} − a_a(N−Z)²/A + δ | coefficients in MeV (§5.2.1) | Bulk masses | ±3 MeV rms; shell corr. needed |
| 13 | Coulomb barrier | V_b ≈ 1.44 Z₁Z₂/(A₁^{1/3}+A₂^{1/3}) MeV | MeV | s-wave estimate | coupled-channels modifies |
| 14 | Rutherford dσ/dΩ | (kzZe²/4E_cm)² csc⁴(θ/2) | fm²/sr or b/sr | Pure Coulomb, r_min ≫ R | classical; breaks at nuclear surface |
| 15 | Optical-model T_l | T_l = 1 − |S_l|²; σ_reac = πk⁻²Σ(2l+1)T_l | dimensionless; barns | Absorptive scattering | phenomenological; global fits |
| 16 | Hauser–Feshbach | σ_ab = πk_a⁻²Σ_J(2J+1)T^aT^b/Σ_cT^c · W_ab | barns | Compound nucleus | statistical equilibrium assumed |
| 17 | Hill–Wheeler penetrability | P(E) = [1 + e^{2G(E)}]⁻¹ | dimensionless | Barrier penetration | WKB accuracy |
| 18 | S-factor | S(E) = Eσ(E)e^{2πη} | MeV·b | Charged-particle rates | slowly-varying extrapolation |
| 19 | Gamow window | E₀ = (0.1220 Z₁²Z₂²A T₆²)^{1/3} MeV | MeV | Stellar burning | narrow-band approximation |
| 20 | Geiger–Nuttall | log₁₀T½ = a + bZ_d/√Q_α, b ≈ 1.6 MeV^{1/2} | T½ yr, Q MeV | α systematics | preformation factor hidden in a |
| 21 | WKB α action | G = (2/ℏ)∫√(2μ[V−E])dr ≈ 2πη | dimensionless | s-wave tunneling | leading-order approx |
| 22 | β phase space | f = ∫F(Z,W)(W₀−W)²pW dW | dimensionless | Allowed decays | forbiddenness corrections |
| 23 | ft law | ft = K/(g_V²B(F)+g_A²B(GT)), K ≈ 6147 s | s | Allowed β | g_A quenched in nuclei |
| 24 | Weisskopf γ width | Γ_γ(WL) ∝ E_γ^{2L+1}R^{2L} | eV–keV | Single-particle | collective states exceed by ≫1 |
| 25 | Level density | ρ(E_x) = (√π/12)(1/a)(2aE_x)^{1/2}e^{2√(aE_x)}… (Fermi gas, a ≈ A/8 MeV⁻¹) | MeV⁻¹ | Compound decay | shell effects near closed shells |
| 26 | Maxwellian rate | ⟨σv⟩ = (8/πμ)^{1/2}(kT)⁻³∫σ(E)Ee^{−E/kT}dE | m³/s | Thermonuclear burning | needs S-factor input |

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

## 6.1 Structure models

Part 6 surveys the theoretical frameworks of nuclear structure and reactions. The organizing principle is hierarchy: each model is a controlled approximation valid in a regime, and the field's progress has consisted of extending the hierarchy toward exact *ab initio* description while retaining the insight of the simpler frameworks. This section treats the ten structure models; §§6.2–6.4 treat reaction, fission, fusion, and decay models and the comparative regime-of-validity table.

### 6.1.1 The liquid-drop model

The **liquid-drop model** (Weizsäcker 1935; Bethe–Weizsäcker 1935) treats the nucleus as an incompressible fluid of constant density with a sharp surface, yielding the semi-empirical mass formula of §5.2.1:

$$B(A,Z) = a_v A - a_s A^{2/3} - a_c\frac{Z^2}{A^{1/3}} - a_a\frac{(N-Z)^2}{A} + \delta(A,Z),$$

with volume, surface, Coulomb, asymmetry, and pairing terms and fitted coefficients a_v ≈ 15.8, a_s ≈ 18.3, a_c ≈ 0.714, a_a ≈ 23.2 MeV (Level A for the fit quality; Level B for the physics of each term; src: [D23-B5]; [D23-B6]; [D23-B80]). The model's triumphs are its *explanations*: the saturation of nuclear density, the A^{1/3} radius law, the Coulomb-driven limit on *Z*, the fission barrier of Bohr–Wheeler (§2.6.4; Level A; src: [D23-B9]; [D23-B22]), and the systematic trends of masses and β-stability (§5.2.2). Its limits are equally clear: rms deviations of ±3 MeV from AME masses conceal the shell structure that determines spectra, magic numbers, and most low-energy structure; it has no single-particle degrees of freedom, so it cannot describe excited states, spins, or transition rates (Level A; src: [D23-B80]; [D23-B5]). The liquid drop survives as the macroscopic backbone of every microscopic–macroscopic mass model (§5.2.3; §6.1.10) and as the potential-energy surface on which collective dynamics occurs (§6.1.5; §6.2.4) — the model was wrong as a complete theory and indispensable as a framework (Level B; src: [D23-B23]; [D23-B91]).

### 6.1.2 The Fermi gas model

The **Fermi gas model** (Bethe 1942) models the nucleus as a degenerate gas of non-interacting nucleons in a box, with level density ρ(E_x) ∝ exp(2√(aE_x))/√E_x³ and the level-density parameter a ≈ *A*/8 MeV⁻¹ (Level A for the functional form's empirical success; Level B for the derivation; src: [D23-B24]; [D23-B41]; [D23-B42]). Its domain of validity is the *high-excitation* regime — tens of MeV above the ground state — where the discreteness of levels washes out and statistical assumptions become accurate: compound-nucleus decay, neutron evaporation spectra, γ competition (§4.5.3; §5.4.3), and the back-shifted Fermi-gas parametrization used in Hauser–Feshbach codes (Level B; src: [D23-B41]; [D23-B82]; [D23-B92]). Its failures are at low excitation, where shell structure, pairing, and collective states dominate — exactly the regime where the independent-particle and collective models of §§6.1.3–6.1.5 take over — and in its inability to predict absolute level densities without empirical adjustment of *a*; microscopic level-density calculations based on HFB+combinatorial or shell-model state counting now provide *a* values that vary with shell structure, deformation, and pairing, and these microscopic densities are the modern standard in reaction codes (Level B; src: [D23-B41]; [D23-B42]; [D23-B92]). The Fermi gas is thus the statistical complement of the quantal structure models: the two pictures meet in the constant-temperature/Gilbert–Cameron matching formulas of §4.6.2 (Level B; src: [D23-B41]; [D23-B42]).

### 6.1.3 The independent-particle model and the spherical shell model

The **independent-particle model** assumes each nucleon moves independently in a mean field generated by all the others — justified by the short range of the strong force, which makes the mean field vary slowly over the nucleon's de Broglie wavelength (Level B; src: [D23-B58]; [D23-B24]). The mean field is the Woods–Saxon potential of §5.3.1 supplemented by a strong **spin–orbit term** *V*_so **l**·**s** whose magnitude (~6 MeV at the surface) splits each oscillator shell into *j* = *l* ± ½ partners and produces the magic numbers 2, 8, 20, 28, 50, 82, 126 — the shell-model breakthrough of Mayer and Jensen (§2.6.1; Level A for the discovery; Level B for the mechanism; src: [D23-B17]; [D23-B18]; [D23-B43]).

The spherical shell model's quantitative form is the *jj*-coupling scheme: identical nucleons couple pairwise to seniority-zero pairs, odd particles couple their *j*'s to total *J*, and the resulting spectra are compared with experiment after diagonalizing a residual interaction — a two-body force acting between valence nucleons outside closed cores (Level B; src: [D23-B17]; [D23-B43]; [D23-B80]). Modern versions use effective interactions fitted to data in each major shell: the USD-family interactions for the *sd* shell, KB3G/GXPF1 for the *pf* shell, and monopole-based interactions toward heavier systems, with the shell-model codes OXBASH/KSHELL/NuShellX performing Lanczos diagonalization in *m*-scheme spaces that reach dimensions of 10⁹–10¹⁰ for mid-shell nuclei (Level B; src: [D23-B65]; [D23-B67]; [D23-B80]). The model's regime of excellence is the region near closed shells and the light *p*–*sd*–*pf* shells, where dimensions are tractable and effective interactions well constrained; its cost is the exponential growth of Hilbert-space dimension with valence nucleon number, which pushes it toward the limits of exascale computing in the medium-mass region and beyond (Level B; src: [D23-B65]; [D23-B58]).

### 6.1.4 The deformed shell model (Nilsson model)

Away from closed shells, nuclei deform to gain correlation energy, and the spherical shell model must be generalized to an axially deformed mean field. The **Nilsson model** (Nilsson 1955) uses an anisotropic harmonic oscillator with a spin–orbit and *l*² term (§5.3.2):

$$H_{\mathrm{Nilsson}} = H_{\mathrm{osc}} - \kappa\hbar\omega_0\left[2\,\mathbf{l}\cdot\mathbf{s} + \mu\left(\mathbf{l}^2 - \langle l^2\rangle_N\right)\right],$$

with levels labeled at large deformation by asymptotic quantum numbers [*N n*_z Λ]Ω^π (§4.3.3) (Level A for the formulation; Level B for its derivations; src: [D23-B21]; [D23-B85]). The Nilsson diagram — single-particle energies versus deformation — is the field's most-used structural map: down-sloping high-*j*, low-Ω "intruder" orbitals crossing the Fermi surface at β₂ ≈ 0.2–0.3 drive prolate deformation in the rare-earth and actinide regions, while the spherical gaps at magic numbers resist deformation, producing the observed alternation of spherical and deformed regions (Level A for the systematics; Level B for the mechanism; src: [D23-B21]; [D23-B85]; [D23-B59]).

The model's power is its *single-particle content in a deformed potential*: it explains ground-state spins, magnetic moments, and the feeding patterns of β decay throughout deformed regions, and it provides the intrinsic states from which collective rotational bands are built (§6.1.5) (Level B; src: [D23-B85]; [D23-B20]). Its limits are the absence of residual interactions beyond the mean field — pairing must be added separately (§6.1.6) — the restriction to axial symmetry (triaxiality requires cranked or 3D mean-field calculations), and the breakdown of asymptotic quantum numbers near level crossings where wavefunctions mix strongly (Level B; src: [D23-B85]; [D23-B58]).

### 6.1.5 The collective model (Bohr–Mottelson)

The **collective model** describes nuclear motion in shape coordinates rather than particle coordinates. The surface is expanded in spherical harmonics,

$$R(\theta,\phi) = R_0\left[1 + \sum_{\lambda\mu}\alpha_{\lambda\mu}Y_{\lambda\mu}(\theta,\phi)\right],$$

with α_{λμ} the deformation parameters (λ = 2 quadrupole, λ = 3 octupole, …), quantized as bosonic shape oscillations, and rotations of the deformed body treated by the Bohr–Mottelson Hamiltonian (Level A for the formulation; src: [D23-B19]; [D23-B20]). The resulting spectroscopy is organized into **rotational bands** E(I,K) = E₀ + (ℏ²/2ℐ)[I(I+1) − K²] with K the projection of angular momentum on the symmetry axis, and **vibrational bands** built on phonon excitations — β vibrations (axially symmetric shape oscillations) and γ vibrations (triaxial/asymmetric oscillations) — with characteristic phonon energies of ~1–2 MeV for quadrupole modes (Level A; src: [D23-B20]; [D23-B83]).

The model's triumphs are the regularity of rotational spectra in deformed nuclei — moment-of-inertia systematics, backbending from Coriolis alignment, K-isomers — and the classification of low-lying collective states across the chart (Level A; src: [D23-B20]; [D23-B60]). Its relationship to the shell model is subtle and deep: Bohr and Mottelson showed that the same Hamiltonian can be written in particle and collective coordinates, and the observed rotational bands arise from coherent contributions of many single-particle configurations — the *vibration-rotation* and *particle-rotation* coupling schemes of §4.3.5 (Level B; src: [D23-B20]; [D23-B83]). The collective model fails where collectivity is weak — near closed shells, where spherical shell-model spectroscopy takes over — and in its treatment of transition strengths, which require the full wavefunction rather than the geometric model alone (Level B; src: [D23-B83]; [D23-B20]).

### 6.1.6 Pairing models: seniority, BCS, and Bogoliubov

Nuclear pairing — the tendency of like nucleons to couple to *J* = 0 pairs — is responsible for the odd–even mass staggering (§5.3.3), the reduction of moments of inertia, the seniority isomers of §7.1.8, and superfluidity-like phenomena throughout the nuclear chart (Level A; src: [D23-B43]; [D23-B80]). The **seniority scheme** of the shell model classifies states by the number of unpaired nucleons; in a single *j*-shell with a pairing interaction, states of seniority *v* = 0, 2, 4, … have energies *E* = *G*·v(v−1)/2 relative to the paired vacuum, producing the characteristic pairing gaps (Level B; src: [D23-B43]; [D23-B80]).

The **BCS theory** generalizes this to the whole nucleus: the variational ground state is a coherent superposition of pair condensates, quasiparticles are linear combinations of particles and holes (γ_k = Σ(U_ik c_i + V_ik c†_i), §4.3.2), and the gap equation Δ_k = −½Σ V_kk′ Δ_k′/E_k′ determines the pairing gap self-consistently, with the empirical estimate Δ ≈ 12/√A MeV reproducing the observed odd–even staggering (Level B; src: [D23-B43]; [D23-B80]). **HFB/Bogoliubov theory** extends BCS by allowing the quasiparticle transformation to mix states of different particle number and by treating the mean field and pairing field simultaneously — essential near the drip lines where the Fermi surface lies in the continuum and BCS breaks down (Level B; src: [D23-B58]; [D23-B54]). The pairing model's regime is universal — it operates in every nucleus — but its parameters are local: gap strengths must be fitted or derived from realistic interactions, and the transition from superfluid to normal phases with increasing excitation or rotation (the pairing phase transition, backbending) is an active research frontier; microscopic pairing gaps calculated from chiral-EFT forces are converging toward the empirical 12/√A law but reveal systematic quenching with increasing mass and isospin asymmetry that the simple formula misses (Level B; src: [D23-B58]; [D23-B20]; [D23-B63]).

### 6.1.7 Cluster models: α clustering, molecular states, and the Ikeda diagram

Light nuclei exhibit pronounced **α clustering**: the Hoyle state of ¹²C (the 0₂⁺ state at 7.654 MeV, §2.4.5; Level A; src: [D23-B121]; [D23-B122]) is interpreted as a loosely bound three-α configuration, and α-conjugate nuclei (¹²C, ¹⁶O, ²⁰Ne) show rotational bands built on α-cluster states (Level B; src: [D23-B94]; [D23-B80]). The **Ikeda diagram** systematizes cluster thresholds: cluster states appear near the energy at which the nucleus can break into the cluster constituents, because the threshold enhances the cluster component of the wavefunction through coupling to the continuum (Level B; src: [D23-B94]; [D23-B80]).

**Molecular states** extend clustering to dinuclear systems: ¹²C+¹²C and ¹⁶O+¹⁶O show resonances interpreted as orbiting dinuclear molecules, and the concept generalizes to heavy-ion molecular resonances observed in elastic scattering (Level B; src: [D23-B90]; [D23-B94]). The cluster model's strength is its physical transparency — it explains threshold phenomena, α decay preformation, and the structure of very light nuclei where the mean-field picture is least reliable; its weakness is the lack of a unique prescription for the cluster wavefunction and the difficulty of connecting cluster and shell-model descriptions quantitatively (Level B; src: [D23-B94]; [D23-B80]). Modern *ab initio* calculations (§6.1.9) have confirmed the Hoyle state's three-α character from first principles, validating the cluster picture within a rigorous framework (Level A; src: [D23-B66]; [D23-B67]).

### 6.1.8 Beyond mean field: GCM, RPA/QRPA, particle–vibration coupling, and shape coexistence

The mean-field models of §§6.1.3–6.1.4 are approximations that break symmetries (particle number, angular momentum, parity) and miss correlations. **Beyond-mean-field methods** restore these systematically. The **generator coordinate method (GCM)** (§4.3.5.2) writes the wavefunction as a superposition of mean-field states along a collective coordinate — Ψ = ∫g(β)Φ(β)dβ — and solves the Hill–Wheeler equation for the mixing amplitudes, restoring particle number, angular momentum, and parity through projection operators (Level B; src: [D23-B58]; [D23-B20]). **RPA/QRPA** describes small-amplitude vibrations around the mean field as coherent superpositions of particle–hole (or quasiparticle–quasiparticle) excitations, giving the giant resonances of §5.5.3 and the β-strength distributions needed for §5.4.5 (Level B; src: [D23-B58]; [D23-B62]). **Particle–vibration coupling (PVC)** goes further by coupling single-particle motion to the collective vibrations, producing the damping and spreading width of giant resonances and the fragmentation of single-particle strength observed far from stability (Level B; src: [D23-B68]; [D23-B58]).

These methods are essential for **shape coexistence** — the phenomenon where two or more distinct shapes (spherical, prolate, oblate) appear at similar energy in the same nucleus, first clearly identified in the *sd*-shell region (¹⁶O, ³⁰Ne) and later throughout the chart including the actinides (Level A for the phenomenon; Level B for the theoretical description; src: [D23-B58]; [D23-B60]; [D23-B69]). Shape coexistence is the beyond-mean-field signature of competing minima on the potential-energy surface (§6.1.1; §6.2.4), and its systematic study is a primary motivation for next-generation rare-isotope facilities (Level B; src: [D23-B59]; [D23-B53]).

### 6.1.9 Ab initio methods: NCSM, coupled cluster, QMC, lattice EFT, and chiral forces

The *ab initio* program aims to solve the nuclear many-body problem directly from a Hamiltonian derived from QCD. The modern pathway is **chiral effective field theory** (EFT), which expands the nuclear force in powers of momentum transfer with pion-exchange and contact terms constrained by QCD symmetries, providing two- and three-nucleon forces with systematic uncertainty estimates (§4.2.1; Level A for the framework; src: [D23-B63]; [D23-B64]). On this foundation, several *ab initio* many-body methods have matured:

- **No-core shell model (NCSM)**: exact diagonalization in a harmonic-oscillator basis up to basis-size limits, currently reaching *A* ≈ 16–20 with chiral interactions (Level B; src: [D23-B65]; [D23-B67]).
- **Coupled cluster (CC)**: exponential ansatz e^T|Φ₀⟩ that scales polynomially and reaches medium-mass nuclei *A* ≈ 40–60, the method of choice for precision binding energies and radii (Level B; src: [D23-B67]; [D23-B66]).
- **Quantum Monte Carlo (QMC)**: variational and diffusion Monte Carlo with realistic Hamiltonians, accurate for light nuclei and neutron matter (Level B; src: [D23-B66]).
- **Lattice EFT**: discretized Euclidean-space formulation that treats nucleons and pions explicitly, benchmarked in light systems and extending toward medium mass (Level B; src: [D23-B64]; [D23-B66]).

The frontier problem is the *exponential or steep polynomial scaling* of all methods with mass number: exact diagonalization and QMC face exponential walls, coupled cluster faces its own truncation limits near closed shells and strong deformation, and the medium-mass region *A* ≈ 40–100 remains the battleground where *ab initio* and EDF methods (below) compete and cross-validate (Level B; src: [D23-B65]; [D23-B66]; [D23-B67]). The payoff is the elimination of fitted effective interactions: *ab initio* calculations predict binding energies, radii, and spectra from QCD-derived forces alone, providing the benchmark against which all mean-field models are calibrated (Level B; src: [D23-B63]; [D23-B64]).

### 6.1.10 Energy density functional theory: Skyrme, Gogny, covariant, and mass models

**Energy density functional (EDF) theory** is the most widely used framework for quantitative nuclear structure across the chart. The energy is written as a functional of local densities — particle density ρ, kinetic density τ, spin-orbit density **J**, pairing density — and the ground state is found by minimizing the energy functional self-consistently (HFB, §4.2.3). The dominant parametrizations are:

- **Skyrme functionals**: zero-range effective interactions with density-dependent terms, ~10–15 parameters fitted to masses and radii; UNEDF family is the current standard (Level B; src: [D23-B58]; [D23-B57]).
- **Gogny functionals**: finite-range two-body interaction with explicit pairing, ~15 parameters; D1S/D1M/D1N parametrizations give excellent mass fits with rms ~0.6–0.8 MeV (Level B; src: [D23-B58]).
- **Covariant (relativistic) EDFs**: meson-exchange or point-coupling Lagrangians solved in the Dirac equation; DD-PC and DD-ME families describe exotic nuclei and astrophysical applications well (Level B; src: [D23-B58]).

EDF theory underpins the **HFB mass tables** used in astrophysics and applications: the FRDM (finite-range droplet model, a macroscopic–microscopic hybrid), UNEDF, Duflo–Zuker (a microscopic–macroscopic fit with rms ~0.4–0.5 MeV), and the HFB-24/Goriely mass tables, which extrapolate masses to the drip lines with quoted uncertainties essential for r-process and p-process calculations (Level A for the mass-table existence and rms values; Level B for the methods; src: [D23-B56]; [D23-B57]; [D23-B23]; [D23-B53]). The EDF framework's strengths are universality (one functional describes all nuclei), computational tractability (self-consistent HFB is feasible for *A* ≈ 300), and a systematic path to beyond-mean-field correlations via GCM/RPA on top of the functional (Level B; src: [D23-B58]). Its weaknesses are the lack of a unique functional — different parametrizations disagree on extrapolations to the drip lines and superheavy region — and the difficulty of quantifying theoretical uncertainties, which is why mass-model spreads are quoted as uncertainty bands in astrophysical applications (Level B; src: [D23-B53]; [D23-B57]; [D23-B58]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        23 — Nuclear Physics
CURRENT DOCUMENT ID:   PHYS-D23
CURRENT PART:          5 COMPLETE; Part 6 in progress (§6.1 complete)
CURRENT CHAPTER:       Part 6 in progress; Parts 7–15 pending
COMPLETED SECTIONS:    Part 1 §§1.1–1.6 (Inst-01); Part 2 §§2.1–2.9
                       (Inst-01–02); Part 3 §§3.1–3.6 (Inst-03);
                       Part 4 §§4.1–4.7 COMPLETE (Inst-04 + Inst-05);
                       Part 5 §§5.1–5.6 COMPLETE (Inst-05 + Inst-06);
                       Part 6 §6.1 COMPLETE (Inst-06)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 §§6.2–6.4; Part 7 §7.1–7.5; Part 8 §8.1–8.5;
                       Part 9; Parts 10–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: (filled after wc -w; see below)
                       cumulative ~44,600 of 80,000 target
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md; installments/PHYS-D23-Inst-01.md
                       through PHYS-D23-Inst-05.md (keys cited this
                       installment: B1,B2,B4,B5,B6,B9,B13,B14,B17,B18,B19,
                       B20,B21,B22,B23,B24,B26,B27,B28,B30,B34,B36,B39,B40,
                       B41,B42,B43,B44,B45,B47,B48,B52,B53,B54,B55,B56,
                       B57,B58,B59,B60,B61,B62,B63,B64,B65,B66,B67,B68,
                       B69,B70,B80,B82,B83,B85,B89,B90,B91,B92,B93,B94,
                       B95,B96,B102,B103,B121,B122,B124,B125,B126)
EQUATIONS DOCUMENTED:  Rutherford dσ/dΩ and impact-parameter relation with
                       worked example (§5.4.1); optical-model complex
                       potential and σ_reac = πk⁻²Σ(2l+1)T_l (§5.4.2);
                       Hauser–Feshbach σ_ab with width-fluctuation W
                       (§5.4.3); Hill–Wheeler P(E) = [1+e^{2G}]⁻¹ and
                       astrophysical S-factor + Gamow window (§5.4.4);
                       β-delayed-neutron P_n = ΣBR_β·P_n(i) formalism
                       (§5.4.5); Geiger–Nuttall law and WKB action G≈2πη
                       (§5.5.1); β ft law ft = K/(g_V²B(F)+g_A²B(GT)),
                       K≈6147 s (§5.5.2); Weisskopf Γ_γ(WL) width and
                       internal conversion (§5.5.3); 26-row equation
                       catalog table with symbols/units/validity/flags
                       (§5.6); SEMF five-term formula (§6.1.1); Fermi-gas
                       level density a≈A/8 (§6.1.2); Nilsson Hamiltonian
                       and asymptotic quantum numbers (§6.1.4); Bohr–
                       Mottelson R(θ,φ) expansion and E(I,K) bands
                       (§6.1.5); seniority/BCS gap equation/HFB (§6.1.6);
                       Ikeda diagram cluster thresholds (§6.1.7); GCM/
                       RPA/PVC shape coexistence (§6.1.8); chiral-EFT +
                       NCSM/CC/QMC/lattice methods (§6.1.9); Skyrme/
                       Gogny/covariant EDFs and HFB mass tables (§6.1.10)
IMPORTANT CONCEPTS ESTABLISHED: Rutherford classical limit and its
                       validity boundary; optical model complex potential;
                       transmission coefficients; Hauser–Feshbach factorization
                       and width fluctuations; astrophysical S-factor and
                       Gamow window; deep sub-barrier hindrance and
                       coupled-channels enhancement; β-delayed neutron
                       emission and six precursor groups; delayed-neutron
                       yield ν̄≈0.0165 for ²³⁵U; α-decay WKB/Geiger–Nuttall
                       consolidation; β ft law consolidation; Weisskopf
                       γ widths; internal conversion; detailed balance for
                       γ strength; equation catalog; liquid-drop model
                       successes/limits; Fermi gas level densities;
                       independent-particle/shell model; Nilsson deformed
                       shell model; collective rotations/vibrations; seniority,
                       BCS/Bogoliubov pairing; α clustering and Ikeda diagram;
                       molecular states; GCM/RPA/PVC beyond mean field;
                       shape coexistence; chiral EFT forces; NCSM/CC/QMC/
                       lattice ab initio; Skyrme/Gogny/covariant EDFs;
                       HFB mass tables and mass-model uncertainty
CROSS-REFERENCES CREATED: D22 (CKM unitarity via superallowed ft),
                       D36 (terrestrial fusion physics inputs),
                       D40 (medical isotopes via decay data),
                       D42 (numerical methods detail),
                       D32/D36 (r-process reaction rates and mass models),
                       D45 (nuclear data evaluations ENDF/EXFOR)
UNRESOLVED RESEARCH QUESTIONS: microscopic origin of preformation
                       factors; g_A quenching in nuclei; level-density
                       microscopic accuracy far from stability; r-process
                       site and reaction-rate uncertainties; deep sub-barrier
                       fusion hindrance mechanism; ab initio reach into
                       medium-mass/deformed nuclei; EDF functional
                       ambiguity and drip-line extrapolation uncertainties;
                       shape-coexistence systematicity; island of stability
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D23-Inst-07.md — Part 6 §§6.2–6.4:
                       reaction models (optical model phenomenology and
                       folding potentials; compound nucleus and statistical
                       decay, pre-equilibrium; direct reactions DWBA/ADWA,
                       coupled-channels, CDCC; fission models PES/shell
                       corrections/time-dependent GCM; fusion models barrier
                       distributions/coupled-channels/hindrance), §6.3 decay
                       models (α cluster preformation, β-decay theory,
                       γ strength functions), and §6.4 comparative model
                       table (regime of validity by mass region/excitation/
                       observable). Estimated ~3,500–4,500 words. THEN begin
                       Part 7 (Physical Phenomena & Mechanisms) §7.1
                       structure phenomena per TOC_AND_ALLOCATION.md.
                       If Part 6 remainder exceeds ~9,000 words, split at
                       the §6.3/§6.4 boundary.
```
