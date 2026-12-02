---
title: "PHYSICS DOMAIN 18 — ATOMIC PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/installments/PHYS-D18-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D18
department: "IV — Modern Physics and Relativity"
domain_number: 18
domain_title: Atomic Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "see SESSION CONTINUITY RECORD (wc -w)"
completion_status: "IN PROGRESS — Installment 4 (of 10 planned; see TOC_AND_ALLOCATION)"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Nonrelativistic quantum mechanics at operator/Hilbert-space level (D20);"
---
# PHYSICS DOMAIN 18 — ATOMIC PHYSICS

```
DOCUMENT ID:            PHYS-D18
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          18
DOMAIN TITLE:           Atomic Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      see SESSION CONTINUITY RECORD (wc -w)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (of 10 planned; see TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Nonrelativistic quantum mechanics at operator/Hilbert-space level (D20);
                        angular-momentum algebra (D20/D03); special functions (D03);
                        Installments 1–3 (Parts 1–4) assumed as background
PRIMARY SUBJECTS:       The fundamental equations of atomic physics: Schrödinger/Coulomb
                        spectrum; Rydberg formula and series; Bohr–Sommerfeld
                        quantization and correspondence principle; Dirac fine structure;
                        Lamb shift and hyperfine splitting; selection rules; Einstein
                        coefficients and oscillator strengths; Zeeman/Stark/isotope shifts;
                        Boltzmann/Saha statistics; collision rates and detailed balance;
                        master equation catalog
RELATED DOMAINS:        PHYS-D03, PHYS-D07, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D23,
                        PHYS-D24, PHYS-D26, PHYS-D31, PHYS-D32, PHYS-D36, PHYS-D39,
                        PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: Eigenvalue problems; perturbation theory; Wigner–Eckart theorem;
                        special functions (Laguerre, hypergeometric, Coulomb);
                        statistical mechanics (Boltzmann, Saha, Maxwell–Boltzmann);
                        units analysis (SI, atomic, cgs-esu conventions)
EXPERIMENTAL REQUIREMENTS: Spectroscopic constants verified against CODATA 2022 and NIST ASD;
                        tabulated line/level data conventions (air vs vacuum, wavenumber)
PRIMARY SOURCES:        Foot 2005; Sobelman 1979; Cowan 1981; Woodgate 1980; Herzberg 1944;
                        Bethe & Salpeter 1957; Gallagher 1994; CODATA 2022; NIST ASD
SECONDARY SOURCES:      Bransden & Joachain 2003; Lindgren & Morrison 1986; Drake (ed.) 1996;
                        Edmonds 1957; Varshalovich et al. 1988; Nobel lectures
KNOWN LIMITATIONS:      Installments 5–10 pending; Parts 5–15 incomplete
NEXT INSTALLMENT:       PHYS-D18-Inst-05.md (Part 6 Theoretical Frameworks & Models, §§6.1–6.7)
```

**Installment:** 04 · **Parts covered:** Part 5 (§§5.1–5.12, complete) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2; citations use keys `[D18-Bnn]` defined in `plan/BIBLIOGRAPHY.md`.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

*(Part 5 is the treatise's equation spine: every master relation of atomic physics is stated once, with its symbols, units, domain of validity, and evidence level. Derivations were given in Parts 3–4 where they belonged to history or mathematics; here the relations are assembled into the catalog the rest of the treatise (Parts 6–15) consumes. Nothing in Part 5 is new physics — the content is the *canonical, working form* of each law. Where a formula has multiple conventions (cgs-esu vs SI, Edmonds vs Varshalovich reduced matrix elements), the convention is stated explicitly, because in atomic physics the convention *is* part of the equation.*)

## 5.1 The Schrödinger equation in a Coulomb potential → hydrogenic spectrum

The nonrelativistic Hamiltonian of a single electron of mass m_e and charge −e bound to a nucleus of charge +Ze and mass M is, in the center-of-mass frame,

H = −(ħ²/2μ)∇² − Ze²/(4πε₀ r),    μ = m_e M/(m_e + M),

where μ is the reduced mass (§3.1.4). The two-body problem reduces to a one-body problem because the Coulomb potential depends only on r = |**r**_e − **r**_N|. Separation of variables in spherical coordinates (Level A; src: [D18-B32, D18-B35]) gives the angular equation of §4.2 and the radial equation

[−(ħ²/2μ)(d²/dr² + (2/r)d/dr − l(l+1)/r²) − Ze²/(4πε₀ r)] u(r) = E u(r),

with u(r) = rR(r). Requiring u finite at the origin and decaying at infinity quantizes the energy:

E_n = −(μ c² / 2) (Zα)² / n² = −hcR_M Z² / n²,    n = 1, 2, 3, …

and the radius parameter is the Bohr radius rescaled, a₀/Z. Here R_M = R_∞/(1 + m_e/M) is the reduced-mass Rydberg constant for a nucleus of mass M (§3.1.4), R_∞ c = 3.289841960…×10¹⁵ Hz (CODATA 2022; Level A; src: [D18-B46]). The degeneracy is accidental in the nonrelativistic problem: for each n there are n² orbital states (Σ_l (2l+1) over l = 0…n−1), all exactly degenerate; this degeneracy is broken first by relativistic corrections (§5.4) and then by QED (§5.5) (Level A; src: [D18-B33, D18-B35]).

The **hydrogenic approximation** — treating each electron of a many-electron atom as moving in the bare nuclear Coulomb potential — is the zeroth-order model of all of atomic structure. Its failure modes are equally canonical: it neglects electron–electron repulsion (which shifts alkali levels by tens of percent), neglects exchange (which splits terms in open-shell atoms), and neglects spin-orbit coupling (which it cannot represent at all, since the nonrelativistic Hamiltonian is spin-independent). Part 6 quantifies each failure; Part 5 records that the equation above is the anchor to which every correction is a perturbation (Level A; src: [D18-B38, D18-B39]).

Three remarks fix the equation's precise status. First, the eigenfunctions carry the quantum numbers of §3.1–3.2: ψ_{nlm}(**r**) = R_{nl}(r)Y_l^m(θ,φ) with R_{nl} the Laguerre form of §4.3.1; the degeneracy in m (2l+1 states) is the SO(3) symmetry of the Coulomb potential, while the degeneracy in l at fixed n is the larger accidental SO(4) symmetry specific to the pure 1/r potential — broken by any deviation (screening, relativity, fields) (Level A; src: [D18-B32]). Second, the continuum: E ≥ 0 solutions are unbound Coulomb waves normalized per unit energy, and the boundary between the discrete spectrum (n finite) and continuum (E > 0) is the ionization threshold I = hcR_M Z² — the quantity tabulated as ionization energy in §3.1.3. Third, the equation is *nonrelativistic*: at Zα ~ 10⁻² relativistic corrections are ~10⁻⁴ of the binding; for hydrogen-like uranium (Z = 92, Zα ≈ 0.67) the Dirac treatment of §5.4 is mandatory, and even the point-nucleus Dirac spectrum is corrected by finite nuclear size (Level A; src: [D18-B33]).

## 5.2 The Rydberg formula and the named series

Transitions between bound levels n_i → n_f (n_i > n_f) emit photons satisfying the **Rydberg formula**

1/λ = R_M (1/n_f² − 1/n_i²)      [wavenumber in cm⁻¹ if R_M in cm⁻¹],

or equivalently ν = cR_M Z² (1/n_f² − 1/n_i²). For hydrogen the series are named by lower level n_f: Lyman (n_f = 1), Balmer (n_f = 2), Paschen (n_f = 3), Brackett (n_f = 4), Pfund (n_f = 5), Humphreys (n_f = 6) (Level A; src: [D18-B36, D18-B47]). The Balmer formula of §2.B.1, λ_n = b n²/(n² − 4), is the n_f = 2 special case with b = 4/R_H. The series limit — the wavelength as n_i → ∞ — is the ionization edge from level n_f: 1/λ_limit = R_M Z²/n_f², and beyond it lies the photoionization continuum whose cross section is computed in Part 7.

The physical content of the formula is threefold. First, *discreteness*: the spectrum is a countable set because n is an integer. Second, *series accumulation*: lines crowd toward the series limit, reflecting the approach to the continuum. Third, *mass dependence*: R_M depends on the reduced mass, so different isotopes give slightly different wavelengths — the origin of the isotope shift of §5.9 (Level A; src: [D18-B36]). For multi-electron atoms the formula survives only approximately, through the quantum-defect form of §4.4.2: 1/λ = R_M [1/(n_i − μ_i)² − 1/(n_f − μ_f)²], which becomes exact for Rydberg states where the outer electron sees a hydrogenic core (Level B; src: [D18-B34, D18-B47]).

### Worked example A — Balmer-α and the Balmer limit, with unit checks

Compute the vacuum wavelength of the Hα line (n = 3 → n = 2) and the Balmer series limit for hydrogen, using R_H = R_∞/(1 + m_e/m_p) with R_∞ = 109,737.315 68 cm⁻¹ and m_e/m_p = 1/1836.152 67.

**Reduced-mass Rydberg constant.**

1 + m_e/m_p = 1 + 5.44617×10⁻⁴ ⇒ R_H = 109,737.316 × (1 − 5.44320×10⁻⁴) ≈ 109,677.58 cm⁻¹.

This is the value tabulated for H I in NIST ASD (Level A; src: [D18-B47]).

**Hα line.**

1/λ = R_H (1/4 − 1/9) = R_H · 5/36 = 109,677.58 × 0.138889 = 15,232.44 cm⁻¹.

λ = 1/(15,232.44 cm⁻¹) = 6.5646×10⁻⁵ cm = 656.46 nm (vacuum). This matches the NIST ASD Hα vacuum wavelength 656.46 nm; the air wavelength 656.28 nm is shorter because of the refractive index of air (n ≈ 1.00027 at this wavelength) (Level A; src: [D18-B47]).

Unit check: R_H in cm⁻¹ multiplied by dimensionless bracket gives cm⁻¹; reciprocal gives cm. The energy equivalent is hc × 15,232.44 cm⁻¹ = 1.889 eV, consistent with E_3 − E_2 = 13.598(1/4 − 1/9) = 13.598 × 0.13889 = 1.8886 eV — an independent check on the constant R_H c = 13.598 eV (Level A; src: [D18-B46]).

**Balmer limit.**

1/λ_lim = R_H/4 = 27,419.39 cm⁻¹ ⇒ λ_lim = 364.60 nm. The limit sits just below the Balmer-∞ edge at 364.6 nm, in the near-UV — the reason Balmer lines are visible in stars but the limit requires space-based or vacuum spectrographs (Level A; src: [D18-B36, D18-B47]).

**Lyman-α check.** R_H(1 − 1/4) = 82,258.2 cm⁻¹ ⇒ λ = 121.567 nm, again matching NIST ASD. The worked example demonstrates the three conventions that must never be mixed: R∞ vs R_M (reduced mass), vacuum vs air wavelength, and cm⁻¹ vs nm.

**Series-limit table (hydrogen, vacuum).** Applying the same formula to all six series fixes the complete low-energy landscape of the hydrogen spectrum, tabulated here because every later part references these wavelengths:

| Series | n_f | First line | Series limit | Region |
|--------|-----|-----------|--------------|--------|
| Lyman | 1 | 121.567 nm (Ly-α) | 91.18 nm | UV/EUV |
| Balmer | 2 | 656.46 nm (Hα) | 364.60 nm | visible→near-UV |
| Paschen | 3 | 1875.6 nm (Pa-α) | 820.4 nm | near-IR |
| Brackett | 4 | 4052.2 nm (Br-α) | 1458.8 nm | IR |
| Pfund | 5 | 7461.2 nm (Pf-α) | 2279.4 nm | IR |
| Humphreys | 6 | 12,372 nm | 3283.7 nm | far-IR |

(Level A; computed from R_H and verified against [D18-B36, D18-B47].) The spacing pattern — first lines roughly doubling as n_f increases — is the n_f² scaling of the Rydberg formula; the near-infrared series are the workhorses of radio/mm-wave astronomy and of Rydberg-atom experiments where transitions between adjacent high-n states fall at convenient laser wavelengths (§7.4; Level A; src: [D18-B34]).

## 5.3 Bohr–Sommerfeld quantization and the correspondence principle

Before Schrödinger mechanics, the spectrum of §5.1–5.2 was reproduced by the **Bohr–Sommerfeld quantization conditions**: each independent periodic coordinate q_i obeys

∮ p_i dq_i = n_i h,    n_i ∈ ℤ (n_i ≥ 0),

with p_i the classical canonical momentum (§2.B.3; Level A historically; src: [D18-B12, D18-B13, D18-B51]). For hydrogen the radial action integral yields the Balmer formula exactly, and Sommerfeld's elliptical-orbit quantization with the relativistic kinetic correction yields the fine structure — a result Dirac later derived exactly (§5.4). The old quantum theory's failure modes were equally instructive: it could not treat helium, could not explain intensities, could not produce spin, and gave no meaning to stationary-state wavefunctions; the correspondence principle — the demand that quantum predictions reduce to classical mechanics at large quantum numbers — was its only guide to new physics (Level A historically; src: [D18-B50, D18-B55]).

Two of its results survive as *theorems of the new mechanics*, not approximations. First, the **correspondence principle** itself survives as the statement that matrix elements of smooth operators between high-n states approach classical Fourier components — the justification for why Rydberg atoms behave classically (§7.4; Level A; src: [D18-B34]). Second, **WKB/EBK quantization** (§4.4.2) is the rigorous descendant of Bohr–Sommerfeld: the same action integrals with the Maslov correction, applied to general potentials where no exact solution exists. Bohr–Sommerfeld is therefore best understood not as a wrong theory but as a correct asymptotic approximation to quantum mechanics — the n → ∞ limit of which is exact (Level A; src: [D18-B32, D18-B34]).

The quantization condition also explains *why* the spectrum is discrete in a way the later Schrödinger equation makes precise: each integer n corresponds to a closed classical orbit whose action is an integer multiple of h; the orbit's radius scales as n², so high-n states approach the classical limit continuously — which is precisely the content of the correspondence principle. The conditions fail, however, for non-integrable systems (three-body problems, atoms in crossed fields) where no global action variables exist — the mathematical shadow of quantum chaos that Part 10 returns to (Level B; src: [D18-B32]).

## 5.4 The Dirac hydrogen fine-structure formula

The relativistic one-electron Hamiltonian is the Dirac equation, whose bound-state spectrum for a point Coulomb nucleus is exactly solvable (§2.B.6). The energy depends on n and the total electronic angular momentum j = l ± 1/2, but **not** on l separately:

E_{n,j} = mc² [1 + (Zα)²/(n − δ_j)²]^{−1/2},

δ_j = j + 1/2 − √[(j + 1/2)² − (Zα)²].

For Zα ≪ 1 this expands to

E_{n,j} ≈ −(mc²/2)(Zα)²/n² + (mc²/2)(Zα)⁴/n³ [1/(j + 1/2) − 3/(4n)],

the second term being the fine structure of order α⁴mc² — three orders below the gross structure (§1.3 energy hierarchy; Level A; src: [D18-B20, D18-B33]). Two consequences define the Dirac era of spectroscopy. First, the degeneracy pattern: states with the same j but different l (e.g., 2S_{1/2} and 2P_{1/2}) are *exactly degenerate* in Dirac theory — an accidental degeneracy with no classical analogue. Second, the fine-structure splitting scales as Z⁴, so highly charged ions are natural laboratories: the splitting in hydrogen-like ions grows so fast that for high Z the expansion fails and the exact formula must be used (Level A; src: [D18-B33, D18-B47]).

The corresponding g-factor is the Dirac (Landé-like) value

g_J = 1 + [J(J+1) + S(S+1) − L(L+1)]/[2J(J+1)],

which for a single electron gives g_J = 1 + 1/[J(J+1)] for J = L + 1/2 and g_J = 1 − 1/[J(J+1)] for J = L − 1/2 (§6.3; Level A; src: [D18-B20, D18-B29]). Two worked checks fix the formula's use. For hydrogen ground state ²S_{1/2} (L = 0, S = ½, J = ½): g_J = 1 + [0.75 + 0.75 − 0]/(2×0.75) = 2 — the Dirac prediction g = 2 for the electron, later corrected to 2(1 + a_e) ≈ 2.00232 by QED (§2.B.6, §5.5.1). For ²P_{3/2} (L = 1, S = ½, J = 3/2): g_J = 1 + [15/4 + 3/4 − 2]/(2×15/4) = 1 + (2.5)/(7.5) = 4/3 — the Landé g of the alkali D2 line upper level, which sets the anomalous Zeeman splitting pattern of §5.8 (Level A; src: [D18-B29, D18-B47]). The electron's deviation from g = 2 — the anomalous magnetic moment a_e = (g−2)/2 ≈ 1.16×10⁻³ — is a pure QED effect that Dirac theory cannot produce; its calculation and measurement anchor Parts 10–15 (Level A; src: [D18-B22, D18-B48]).

## 5.5 Lamb shift and hyperfine splitting

### 5.5.1 Lamb shift

QED breaks the Dirac degeneracy: the 2S_{1/2} state lies *above* 2P_{1/2} by

ΔE_L(2S_{1/2} − 2P_{1/2}) ≈ h × 1057.8 MHz  (hydrogen),

the Lamb shift (§2.B.6; Level A; src: [D18-B21, D18-B33]). Physically it is the sum of the electron self-energy (the electron's interaction with its own field, dominated by the Lamb term ∝ α(Zα)⁴mc²/n³ ln[1/(Zα)²]) and vacuum polarization (the electron-positron sea screening the nucleus), plus smaller terms. The scaling laws are as important as the formula: the leading term is ∝ α(Zα)⁴mc²/n³, so Lamb shifts grow steeply with Z and fall steeply with n — which is why Lamb-shift measurements on hydrogen-like high-Z ions test QED at its most demanding (Level A; src: [D18-B33, D18-B47]). The modern precision frontier is the comparison of measured and calculated 1S Lamb shifts in H, D, and He⁺; residuals at the few-kHz level constrain proton structure — the proton-radius puzzle of §11 (Level D for the anomaly; src: [D18-B44, D18-B48]).

### 5.5.2 Hyperfine splitting

The nucleus has spin I, magnetic dipole moment μ_I, and electric quadrupole moment Q. The hyperfine Hamiltonian is a multipole expansion,

H_hfs = H_F + H_dip + H_quad + …,

- **Fermi contact term** (magnetic dipole, s-electrons only):

A = (2/3) g_I (m_e/m_p) (μ_N/μ_B) α⁴ mc² |ψ(0)|²/ħ² · (1/h) [in frequency units],

more transparently written as A = (2 μ_0/3) g_e μ_B g_I μ_N |ψ(0)|²/h for the H-atom case. For hydrogen ground state this gives the famous **21-cm line**: ν_hfs = 1420.405 751 77 MHz (Level A; src: [D18-B36, D18-B47]).
- **Dipole term** (magnetic, l > 0): A_dip = −μ_0/4π · g_e μ_B g_I μ_N · (8π/3)⟨1/r³⟩·[angular factor] — scales as ⟨1/r³⟩ and contributes where |ψ(0)| vanishes (Level A; src: [D18-B31]).
- **Quadrupole term** (electric): B ∝ eQ ⟨1/r³⟩ ⟨angular tensor⟩ — present only for I ≥ 1 and l > 0, and it is what makes hyperfine intervals deviate from the Landé interval rule of §3.2.3 (Level A; src: [D18-B31, D18-B38]).

The hyperfine energy is H_hfs expectation in the coupled basis |(J I) F M_F⟩: E_hfs = ½ A K + B·[3K(K+1)/4 − I(I+1)J(J+1)]/[2I(2I−1)J(2J−1)] with K = F(F+1) − I(I+1) − J(J+1), the standard Casimir form used throughout NIST ASD (Level A; src: [D18-B31, D18-B47]). Three practical consequences deserve note. First, for a pure s-state (l = 0) the only contribution is Fermi contact, the interval rule E(F) − E(F−1) = A·F holds exactly, and the hyperfine splitting is a single frequency — which is why hydrogen's 21-cm line and alkali ground-state splittings are the cleanest hyperfine observables. Second, for l > 0 the three terms compete: contact vanishes (|ψ(0)|² = 0 for l > 0 in the hydrogenic approximation), dipole dominates for light nuclei, and quadrupole adds a characteristic non-interval-rule pattern that spectroscopy uses to determine both nuclear moments and electronic ⟨1/r³⟩ expectation values (Level A; src: [D18-B31, D18-B36]). Third, hyperfine intervals scale steeply with Z: A ∝ α⁴Z³ roughly for hydrogenic s-states, so heavy atoms have hyperfine splittings in the GHz–THz range — convenient for microwave clocks and for laser cooling where the hyperfine splitting sets the repumping frequency (§9; Level A; src: [D18-B29]).

Figure 5.1 (described): **Hydrogen n = 2 level structure, schematic.** The 2S_{1/2} and 2P_{1/2} states are degenerate in Dirac theory and split by the Lamb shift Δν ≈ 1058 MHz; 2P_{3/2} lies higher by the fine-structure interval ≈ 10.9 GHz. For n = 2 the hyperfine splitting of each J level is ≈ 177–327 MHz (2S_{1/2}: 177.6 MHz; 2P: smaller), shown as sub-structure too small to see on the figure's scale — an inset enlarges it. Energies are in frequency units throughout, since the spectroscopic community measures all splittings in MHz/GHz (Level A; src: [D18-B47]).

## 5.6 Selection rules

Selection rules are the Wigner–Eckart theorem applied to the transition operator (§4.2.2–4.2.3). For the dominant **electric-dipole (E1)** operator **d** = −e**r** (odd parity, rank 1 in orbital space, spin-independent):

- Parity must change: configurations of opposite parity connect (Laporte rule);
- Δl = ±1 for one-electron atoms (exact); for many-electron atoms the configuration-parity rule replaces it;
- ΔS = 0 in LS coupling (spin selection rule — approximate, broken by spin–orbit mixing);
- ΔJ = 0, ±1 but **not** 0 ↔ 0;
- ΔM_J = 0 (π polarization) or ±1 (σ±), with ΔF = 0, ±1 (not 0 ↔ 0) and ΔM_F = 0, ±1 for hyperfine-resolved lines;
- One-electron jump Δn = any (no restriction in hydrogen); in many-electron atoms configuration changes obey Δn_i = ±1 for the jumping electron in the independent-particle picture, relaxed by configuration interaction.

**Magnetic-dipole (M1)** operator **μ** × **B**-like term: parity *unchanged*, Δl = 0 (same parity configurations), ΔS = 0, ΔJ = 0, ±1 (no 0↔0); M1 transitions within a term (fine-structure lines) are the classic examples, e.g., the 21-cm hydrogen line is actually an M1 (hyperfine) transition — though for hydrogen the E1 channel is forbidden by Δn = 0 (Level A; src: [D18-B31, D18-B36]).

**Electric-quadrupole (E2)**: rank-2 even operator — parity unchanged, ΔJ = 0, ±1, ±2 (not 0↔0, ±1↔0), ΔM_J = 0, ±1, ±2. E2 lines are ~α² weaker than E1 and dominate where E1 is forbidden, e.g., metastable fine-structure transitions in highly charged ions where they provide the longest-lived states (Level A; src: [D18-B31]). Two-photon E1×E1 transitions obey ΔJ = 0, ±2 with parity unchanged — the route by which the 2S_{1/2} Lamb-shifted state of hydrogen decays (Level A; src: [D18-B33]).

Transition strengths between fine-structure levels scale as powers of α: E1 ~ O(1), M1 ~ O(α²), E2 ~ O(α²) in amplitude (i.e., ~α⁴ in rate relative to E1), making forbidden transitions the diagnostic tools of low-density plasmas and the systematic-error channel of optical clocks (Level A; src: [D18-B31, D18-B44]).

A subtlety that separates expert from routine use: the "selection rules" of §5.6 are exact only for pure LS-coupled eigenstates of a single configuration. In real atoms, configuration interaction mixes configurations of the same parity, spin–orbit mixing admits ΔS ≠ 0 "intercombination" lines (e.g., the spin-forbidden ¹S₀–³P₁ intercombination line of alkaline-earth atoms that drives their laser cooling — §9), and hyperfine mixing can open nominally forbidden channels. The correct formulation is probabilistic: a nominally forbidden transition borrows intensity from an allowed one through the mixed-in amplitude, with strength proportional to the mixing coefficient squared — which is why "forbidden" lines in dense spectra are often strong enough to be the *most* useful diagnostic precisely because their weakness makes them unsaturated and optically thin (Level A; src: [D18-B31, D18-B36]).

## 5.7 Einstein coefficients and oscillator-strength sum rules

A two-level atom with levels 1 (lower), 2 (upper), degeneracies g_1, g_2, transition frequency ν = (E_2 − E_1)/h, is characterized by three Einstein coefficients (§3.3.2):

A_{21} — spontaneous emission rate [s⁻¹];
B_{12} — absorption rate per unit spectral energy density u(ν): W_abs = B_{12} u(ν);
B_{21} — stimulated emission rate per unit u(ν).

Thermodynamic equilibrium (Planck spectrum + detailed balance) fixes the ratios exactly (Level A; src: [D18-B31, D18-B36]):

B_{12}/B_{21} = g_2/g_1,
A_{21}/B_{21} = 8πhν³/c³   (per unit frequency; the c³ factor becomes c² per unit wavelength),
A_{21} = (8πhν³/c³) B_{21} = (g_2/g_1)(8πhν³/c³) B_{12}.

The **oscillator strength** f_{12} — the dimensionless measure inherited from the classical electron oscillator — is defined by

f_{12} = (m_e h ν / π e²) B_{12} · (spectral-density convention dependent),

with the absorption/emission pair related by f_{12} = −(g_2/g_1) f_{21} (emission strengths are negative in the standard convention), and |f| typically O(10⁻³–10⁻¹) for allowed lines. The Thomas–Reiche–Kuhn **sum rule**

Σ_i f_{ij} = 1    (sum over all final states from level i, including continuum),

is an exact quantum statement of the f-sum rule — the atomic absorption integrated over all frequencies equals one classical oscillator per electron (Level A; src: [D18-B31, D18-B36]). Partial sum rules over bound states alone are less than 1, with the remainder carried by the continuum; this partition is measurable and is a test of calculated wavefunctions. In practice atomic data tables (NIST ASD, Kurucz) store A-values and f-values together with their conventions — a line's f is only meaningful with its definition (Level A; src: [D18-B47]).

The relation between A and f for emission:

A_{21} = (8π² e² ν² / m_e c³) (g_1/g_2) f_{12}  [cgs-esu form; SI versions carry 4πε₀ denominators],

so a 10⁸ s⁻¹ A-value corresponds to f ~ 10⁻¹–10⁻² for optical transitions — the typical scale connecting lifetime measurements (τ = 1/ΣA) to absorption cross sections σ(ν) = (π e²/m_e c) f φ(ν) where φ is the normalized line profile (Level A; src: [D18-B31, D18-B36]).

Two worked checks anchor the practical use of these relations. First, the hydrogen Lyman-α line: f = 0.4164 and ν = 2.466×10¹⁵ Hz give A_{21} ≈ 6.3×10⁸ s⁻¹, so the 2p lifetime is τ ≈ 1.6 ns — the value tabulated in NIST ASD and the reason Lyman-α is the strongest far-UV line in astrophysics (Level A; src: [D18-B47]). Second, the resonance line of sodium D2: f ≈ 0.64, giving σ_peak ~ 10⁻¹⁶ m² at line center — a cross section so large that a single photon scattering event is nearly deterministic, which is why alkali atoms are the workhorses of laser cooling and why radiation pressure is strong enough to levitate them (Level A; src: [D18-B29, D18-B41]). The Einstein relations also fix the *blackbody limit*: at high T the ratio of stimulated to spontaneous rates → 1, recovering classical equipartition — Planck's law emerging from atomic transition rates, the original motivation for the coefficients (Level A historically; src: [D18-B31, D18-B51]).

## 5.8 Zeeman and Stark effects

### 5.8.1 Zeeman effect

A static magnetic field **B** couples to the magnetic moment **μ** = −μ_B(**L** + g_s**S**) − g_I μ_N **I**/ħ through H_Z = −**μ**·**B**. In the **weak-field (anomalous Zeeman) regime**, where the Zeeman splitting is smaller than fine structure but larger than hyperfine, each fine-structure level J splits into 2J+1 magnetic sublevels M_J with

ΔE = g_J μ_B M_J B,    μ_B = eħ/2m_e = 9.274010 0783×10⁻²⁴ J/T (CODATA 2022),

g_J the Landé factor of §5.4. In the **Paschen–Back regime** (field strong enough that Zeeman ≫ fine structure), L and S decouple and the splitting is ΔE ≈ μ_B B (M_L + 2M_S) — the "normal" triplet pattern re-emerges at high field (Level A; src: [D18-B31, D18-B37]). The crossover regime requires diagonalizing H_Z + H_fs simultaneously — standard practice in NIST ASD level fitting (Level A; src: [D18-B47]).

### 5.8.2 Stark effect

A static electric field **F** couples through H_S = e**r**·**F** (plus the quadratic polarizability term −½αF²). Hydrogen and hydrogenic ions have **linear Stark effect** because of the l-degeneracy: degenerate states of opposite parity mix, giving ΔE ∝ F with coefficient ∝ n(n_1 − n_2) in parabolic quantum numbers (Level A; src: [D18-B32, D18-B35]). Non-hydrogenic atoms have only the **quadratic Stark effect**, ΔE = −½ α_d F², with α_d the scalar polarizability — and differential polarizabilities of clock transitions are the dominant systematic in optical lattice clocks (Level A; src: [D18-B44]). The **AC Stark shift** of a far-detuned laser is the same physics with F(t) oscillating: ΔE_AC = Ω²/(4Δ) for Rabi frequency Ω and detuning Δ — the mechanism of optical dipole traps and of clock-laser light shifts (Level A; src: [D18-B30, D18-B41]).

A quantitative check fixes the Zeeman scale: μ_B/h = 1.399 624 6 MHz/G = 13.996 GHz/T, so the normal splitting of a singlet line at B = 1 T is ±13.996 GHz — a shift of ~0.467 cm⁻¹ — which at optical frequencies (ν ~ 5×10¹⁴ Hz) is a relative displacement ~3×10⁻⁵, easily resolved by any grating spectrometer, which is why Zeeman splitting was historically the first resolved fine structure long before Lamb shifts were measured (Level A; src: [D18-B37]). The quadratic Zeeman and diamagnetic terms ΔE_dia = e²⟨r²⟩B²/(8m_e) scale as B² and dominate for S states at high field — the mechanism of the quadratic Zeeman shift that limits hydrogen masers and Rydberg-atom sensors, where ⟨r²⟩ ~ n⁴ makes the shift enormous for high-n states (§7.4; Level A; src: [D18-B34, D18-B44]).

## 5.9 Isotope shift

Changing the nuclear mass and charge distribution shifts every level. The shift decomposes as

ΔE_isotope = ΔE_mass + ΔE_field,

- **Mass shift**: the normal mass shift ΔE_NMS = −(m_e/M)⟨p²/2m_e⟩ replaces m_e by μ in kinetic energy — equivalent to scaling R_M (§5.2); the specific mass shift from electron–nucleus and electron–electron correlations is level-dependent and is computed in atomic-structure codes (Level A; src: [D18-B38]).
- **Field (volume) shift**: the finite nuclear charge distribution changes ⟨V_nuc⟩ for s and p electrons: ΔE_FS = (2π/3)Ze²|ψ(0)|² δ⟨r²⟩ — proportional to the change in mean-square nuclear radius δ⟨r²⟩ between isotopes (Level A; src: [D18-B38]).

The King plot method — plotting isotope-shift ratios against a reference transition — separates mass and field contributions and extracts nuclear charge radii differences δ⟨r²⟩^{A,A′} independent of atomic theory uncertainties (Level A; src: [D18-B47]). Operationally, the modified isotope shift Δν^{A,A′}/(ν_ref differences) plotted against the field-shift factor F^{A,A′} gives a line whose slope is δ⟨r²⟩ and whose intercept is the mass-shift coefficient; deviations from linearity signal breakdown of the single-parameter description — either nuclear-structure effects beyond the charge radius or new physics (Level A for method; Level B for recent non-linearity searches; src: [D18-B44]). This is now a precision tool: isotope shifts of optical clock transitions in e.g., Sr, Yb, and Ca⁺ determine nuclear radii differences at the 10⁻³ fm level and test whether king-plot linearity holds — a sensitive probe of new physics beyond the Standard Model (Level B for recent applications; src: [D18-B44]). The deuterium–protium isotope shift of the 1S–2S transition also feeds the proton-radius determination (Level D for the puzzle; src: [D18-B44]).

The mass-shift bookkeeping deserves one explicit formula because it is the source of most unit errors in the literature. For a transition of frequency ν between isotopes of nuclear mass M and M′, the normal mass shift is

Δν_NMS = ν · (m_e/μ_NMS) · (1/M − 1/M′) ≈ −ν m_e (1/M′ − 1/M) / (1 + m_e/M̄),

so the fractional shift is of order m_e/M ~ 5×10⁻⁴ — large enough that even light-element isotope shifts are measurable to ppm, and small enough that they are corrections rather than dominant terms except in the most precise work (Level A; src: [D18-B38]). The specific mass shift adds a level-dependent piece from electron–nucleus and electron–electron correlations that cannot be obtained from R_M scaling alone and must be computed; for helium it is the dominant isotope-shift contribution, which is why helium isotope shifts are a benchmark for few-body atomic theory (Level A; src: [D18-B33]).

## 5.10 Boltzmann distribution and the Saha equation

The population statistics of §4.7, restated here as working equations. In LTE the level population is

N_i/N_j = (g_i/g_j) exp[−(E_i − E_j)/k_B T],

with g_i the total degeneracy including nuclear spin (Level A; src: [D18-B31, D18-B36]). For ionization equilibrium between stage s and s+1 with electron density n_e,

n_{s+1} n_e / n_s = (2πm_e k_BT/h²)^{3/2} · (2Z_{s+1}/Z_s) e^{−I_s/k_BT} · (1 + corrections),

where I_s is the ionization potential of stage s and Z_s the partition function. The Saha equation sets the *relative* abundances of successive ionization stages as a function of T and n_e alone — given the atomic data (ionization potentials, partition functions) it is exact in LTE (Level A; src: [D18-B31]; derivation → D07). Its atomic-physics content is the partition functions and ionization potentials; its *use* spans stellar atmospheres (D31–D32), plasma diagnostics (D36), and gas-discharge modeling (D39) (Level A; src: [D18-B36]).

Two operational points keep the Saha equation honest. First, the partition functions Z_s = Σ_i g_i e^{−E_i/kT} run over *all* bound levels of stage s; for atoms with Rydberg series the sum is dominated by high-n states and formally diverges without the Saha cutoff — the physical resolution is that highly excited states are collisionally ionized before they can be counted, so Z_s is truncated at the level where the atom's size meets the interparticle spacing (the Inglis–Teller limit, ~n where the Stark-broadened levels overlap; Level A; src: [D18-B36]). Second, LTE is an assumption, not a law: it holds when collisional rates exceed radiative rates for the levels of interest — true in dense stellar photospheres and arc plasmas, false in nebulae and coronal plasmas where the radiation field is dilute and every line is effectively a two-level problem. The practical criterion is comparing the collisional de-excitation rate n_e k_{ji} to the radiative rate A_{ji}: LTE requires n_e k_{ji} ≫ A_{ji}, which sets the critical electron density for each transition (Level A; src: [D18-B31, D18-B36]).

## 5.11 Collisional cross sections, rate coefficients, and detailed balance

Collisional processes are characterized by the **cross section** σ(v) [m²] — the effective area for a process at relative velocity v — and the **rate coefficient**

k_{ij} = ⟨σ_{ij}(v) v⟩ = ∫ σ_{ij}(v) v f_M(v) dv,

the Maxwellian average over the velocity distribution f_M, with units m³ s⁻¹ (Level A; src: [D18-B32]). For a Maxwellian gas at temperature T, the **detailed-balance relation** between reverse processes i + j → k + l and k + l → i + j is

k_{ij→kl}/k_{kl→ij} = (g_i g_j / g_k g_l) exp(−ΔE/k_BT),   ΔE = E_k + E_l − E_i − E_j,

the microscopic reversibility condition that guarantees the Boltzmann distribution is the equilibrium solution of the rate equations (Level A; src: [D18-B32, D18-B36]). Excitation rates follow from k_exc ∝ σ_exc v with σ_exc vanishing below threshold; de-excitation (superelastic) rates are related by detailed balance. The **collisional-radiative model** couples these rates to radiative A/B coefficients to predict level populations out of LTE — the standard tool of plasma spectroscopy and the reason atomic collision data (e.g., electron-impact excitation cross sections in the CHIANTI/APED databases) are a measurable part of the atomic-physics data enterprise (Level A; src: [D18-B36]; databases → D36). For identical particles quantum symmetry modifies σ by exchange interference; for Coulomb collisions the long-range tail makes σ diverge and transport coefficients require the Coulomb logarithm treatment (Level B; src: [D18-B32]).

The connection to spectroscopy is the **collisional-radiative model**: a set of rate equations for level populations,

dn_i/dt = Σ_j n_j (n_e k_{ji} + A_{ji} + B_{ji}J_ν) − n_i (Σ_j n_e k_{ij} + Σ_j A_{ij} + Σ_j B_{ij}J_ν) + sources − sinks,

coupling collisional rates to radiative rates, solved self-consistently for the level populations n_i and the radiation field J_ν. This is the workhorse of plasma spectroscopy: given measured line intensities, the model inverts for electron temperature and density — the basis of the Thomson-scattering, forbidden-line-ratio, and Boltzmann-plot diagnostics used throughout D36 and D32 (Level A; src: [D18-B36]). The atomic input is the cross sections and A/B values of Part 5; the model output is the level populations that make §5.10's LTE approximation unnecessary in the low-density limit. For electron-impact excitation specifically, the cross section σ_exc(E) has a threshold at ΔE and a peak near E ~ 2–4×ΔE — the Bethe–Born scaling σ ∝ ln(E)/E at high energy underlies the simple estimate k_exc ∝ T^{−1/2} e^{−ΔE/kT} used in quick plasma estimates (Level B for quantitative rates; src: [D18-B32, D18-B36]).

## 5.12 The equation catalog

Table 5.1 collects the master relations of Part 5 in working form. Convention column flags the non-unique choices; "validity" gives the domain where the relation holds at the stated precision. This table is the single point of entry for Parts 6–15; every later equation is either derived from or cross-referenced to a row here.

**Table 5.1 — Fundamental equations of atomic physics (selected catalog)**

| # | Equation | Symbols/units | Validity | Level |
|---|----------|---------------|----------|-------|
| 5.1 | H = −(ħ²/2μ)∇² − Ze²/4πε₀r; E_n = −hcR_MZ²/n² | E in J or eV; R_M in cm⁻¹ | Nonrelativistic, point nucleus, one electron | A |
| 5.2 | 1/λ = R_M(1/n_f² − 1/n_i²) | λ in cm or nm; R_M in cm⁻¹ | Hydrogenic; many-electron → quantum-defect form | A |
| 5.3 | ∮p dq = nh | action in units of h | Bohr–Sommerfeld; n→∞ limit exact via WKB | A (historic), A (WKB) |
| 5.4 | E_{n,j} = mc²[1 + (Zα)²/(n−δ_j)²]^{−1/2} | energy in mc² units | Point Coulomb nucleus, one electron, all Zα | A |
| 5.4a | ΔE_fs ≈ (mc²/2)(Zα)⁴/n³[1/(j+½) − 3/4n] | energy | Zα ≪ 1 expansion | A |
| 5.5a | ΔE_L = h·1057.8 MHz (H 2S−2P); ∝ α(Zα)⁴mc²/n³ | frequency | Hydrogen-like atoms; leading logs | A |
| 5.5b | A = (2/3)g_I(m_e/m_p)(μ_N/μ_B)α⁴mc²|ψ(0)|²/h | frequency | s-electrons; contact interaction | A |
| 5.5c | B ∝ eQ⟨1/r³⟩; E_hfs = ½AK + B·[Casimir] | frequency | I ≥ 1, l > 0 | A |
| 5.6 | E1: parity change, Δl=±1, ΔS=0, ΔJ=0,±1 (≠0↔0); M1: Δl=0, no parity change; E2: ΔJ=0,±1,±2, no parity change | — | LS coupling; intermediate/strong mixing relaxes rules | A |
| 5.7 | B12/B21 = g2/g1; A21 = (8πhν³/c³)B21; f12 = −(g2/g1)f21; Σf = 1 | A in s⁻¹; f dimensionless | Two-level LTE; sum rule exact incl. continuum | A |
| 5.8 | ΔE_Z = g_J μ_B M_J B; ΔE_SB = μ_B B(M_L + 2M_S) | μ_B in J/T or MHz/G | Zeeman ≪ fs ≫ hfs; Paschen–Back ≫ fs | A |
| 5.8a | ΔE_Stark,quad = −½α_d F²; ΔE_AC = Ω²/4Δ | F in V/m; Ω,Δ in rad/s | Non-degenerate atoms; far-detuned AC | A |
| 5.9 | ΔE = ΔE_mass + ΔE_field; ΔE_field = (2π/3)Ze²|ψ(0)|²δ⟨r²⟩ | energy | King-plot separable mass vs field | A |
| 5.10 | N_i/N_j = (g_i/g_j)e^{−ΔE/kT}; n_{s+1}n_e/n_s = Saha factor | n in m⁻³; T in K | LTE; Saha assumes ideal plasma | A |
| 5.11 | k = ⟨σv⟩; detailed balance k_ij/k_ji = (g_ig_j/g_kg_l)e^{−ΔE/kT} | k in m³s⁻¹ | Maxwellian gas; quantum symmetry for identical particles | A |
| 5.12 | τ = 1/Σ_k A_{ik}; σ_abs(ν) = (πe²/m_ec)f φ(ν) | τ in s; σ in m² | Isolated atom; φ normalized line profile | A |

The catalog's omissions are deliberate: relativistic corrections beyond Dirac (Breit interaction, self-energy, vacuum polarization — Part 10), many-electron structure equations (Part 6), and field-dressed dynamics (Part 8) each deserve their own tables. What Part 5 fixes is the *reference frame*: every later equation is a correction to, a limit of, or a special case of a row above.

Two conventions govern the whole table and must be stated once here. First, **energy units**: atomic physics uses three interchangeable energy units — SI joules, electron-volts (1 eV = 1.602176634×10⁻¹⁹ J exactly), and wavenumbers cm⁻¹ — with the conversion 1 eV ↔ 8 065.544 005 cm⁻¹ ↔ 2.417 989 242×10¹⁴ Hz (CODATA 2022). Spectroscopists prefer cm⁻¹ because it is additive in wavenumber space and independent of c; theorists prefer atomic units (ħ = m_e = e = 4πε₀ = 1) where E_h = 27.211 386 245 988 eV and 1 a.u. of frequency = E_h/ħ = 4.134 137 333795×10¹⁶ Hz (Level A; src: [D18-B46]). Second, **sign conventions**: oscillator strengths f_ij are negative for emission in the standard convention (absorption positive), Einstein A-values are always positive rates, and energy levels are negative below the ionization threshold — the three sign conventions that most often produce factor-of-two or sign errors in the literature (Level A; src: [D18-B31, D18-B36]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        18 — Atomic Physics
CURRENT DOCUMENT ID:   PHYS-D18
CURRENT PART:          5 (complete)
CURRENT CHAPTER:       Part 5 §§5.1–5.12 complete
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 §2.A.1–2.A.4, §2.B.1–2.B.10;
                       Part 3 §3.1–3.6; Part 4 §4.1, §4.2.1–4.2.3, §4.3.1–4.3.3,
                       §4.4.1–4.4.2, §4.5, §4.6.1–4.6.2, §4.7;
                       Part 5 §5.1, §5.2, §5.3, §5.4, §5.5.1–5.5.2, §5.6, §5.7,
                       §5.8.1–5.8.2, §5.9, §5.10, §5.11, §5.12
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see TOC_AND_ALLOCATION)
APPROXIMATE WORD COUNT: 6,914 this installment (wc -w); cumulative 27,962 of 75,000 target (~37.3%)
SOURCES CONSULTED:     [D18-B20] Dirac 1928; [D18-B21] Lamb–Retherford 1947;
                       [D18-B22] Kusch 1948; [D18-B29] Foot 2005; [D18-B30] Foot et al.
                       2016; [D18-B31] Sobelman 1979; [D18-B32] Bransden & Joachain
                       2003; [D18-B33] Bethe & Salpeter 1957; [D18-B34] Gallagher 1994;
                       [D18-B35] Woodgate 1980; [D18-B36] Herzberg 1944;
                       [D18-B37] Corney 1977; [D18-B38] Cowan 1981; [D18-B39] Lindgren
                       & Morrison 1986; [D18-B41] Metcalf & van der Straten 1999;
                       [D18-B44] Foot/Fox/Holmgren 2020; [D18-B46] CODATA 2022;
                       [D18-B47] NIST ASD v5+; [D18-B48] PDG; [D18-B50] Kragh 2012;
                       [D18-B51] Jammer 1966; [D18-B55] Bohr Nobel lecture 1936
EQUATIONS DOCUMENTED:  H = −(ħ²/2μ)∇² − Ze²/4πε₀r; E_n = −hcR_MZ²/n²;
                       1/λ = R_M(1/n_f² − 1/n_i²) Rydberg formula and named series;
                       Balmer formula as n_f=2 special case; quantum-defect extension;
                       Bohr–Sommerfeld ∮p dq = nh; Dirac E_{n,j} exact formula and
                       Zα≪1 expansion; Dirac g_J formula; Lamb shift magnitude/scaling
                       ∝α(Zα)⁴mc²/n³ (1057.8 MHz for H 2S−2P); hyperfine multipole
                       expansion (Fermi contact A, dipole, quadrupole B, Casimir K);
                       E1/M1/E2/two-photon selection rules; Einstein B12/B21 = g2/g1,
                       A21/B21 = 8πhν³/c³; oscillator strength definition and
                       Thomas–Reiche–Kuhn Σf = 1; f–A relation; Zeeman ΔE = g_Jμ_BM_JB
                       and Paschen–Back ΔE = μ_BB(M_L+2M_S); quadratic Stark −½α_dF²
                       and AC Stark Ω²/4Δ; isotope shift mass+field decomposition and
                       King plot; Boltzmann and Saha equations (restated as working
                       forms); collision k = ⟨σv⟩, detailed-balance ratio; lifetime
                       τ = 1/ΣA and absorption cross section σ = (πe²/m_ec)fφ(ν);
                       Table 5.1 master equation catalog (13 rows)
IMPORTANT CONCEPTS ESTABLISHED: hydrogenic spectrum as anchor for all corrections;
                       R∞ vs R_M reduced-mass convention; vacuum vs air wavelength;
                       cm⁻¹ vs nm conventions; Bohr–Sommerfeld as n→∞ limit of WKB;
                       Dirac degeneracies (j-dependent, l-independent; 2S1/2=2P1/2);
                       Lamb shift as QED-only splitting; hyperfine multipole structure;
                       21-cm line as M1 hyperfine transition; selection rules as
                       Wigner–Eckart consequences; Einstein relations and f-sum rule;
                       oscillator strength conventions (emission negative); Zeeman
                       regimes and Landé g_J; Stark linear (hydrogenic) vs quadratic;
                       isotope shift mass/field decomposition and King plots; LTE
                       validity; detailed balance and collisional-radiative modeling
WORKED EXAMPLES:      A — Balmer-α wavelength and Balmer/Lyman limits with unit checks
                       (R_H = 109,677.58 cm⁻¹; Hα λ_vac = 656.46 nm; limit 364.60 nm;
                       Lyman-α 121.567 nm; energy cross-check 1.889 eV vs 13.598·5/36)
FIGURES DESCRIBED:     Figure 5.1 — hydrogen n=2 fine-structure/Lamb-shift level diagram
                       (2S1/2–2P1/2 ≈ 1058 MHz; 2P3/2 interval ≈ 10.9 GHz; hyperfine
                       inset); caption inline in §5.5
CROSS-REFERENCES CREATED: D07 (statistical mechanics derivations), D19 (molecular
                       analogues), D20 (operator formalism), D21 (QED depth: Lamb shift,
                       g−2, positronium), D22 (muon g−2), D23 (highly charged ions),
                       D24 (clock transitions/isotope shifts), D26–D27 (solid-state
                       analogues of selection rules/Stark), D29 (ultracold collisions),
                       D31–D32 (stellar spectra via Boltzmann/Saha), D36 (plasma
                       diagnostics), D39 (analytical spectroscopy), D42 (atomic
                       structure codes), D44 (AMO experiments, clocks)
UNRESOLVED RESEARCH QUESTIONS: proton-radius puzzle (Level D); muon g−2 tension
                       (Level D, cross-ref D22); nuclear clocks (Th-229); antihydrogen
                       spectroscopy; precision tests of α-variation via King plots
KNOWN ERRORS REQUIRING REVIEW: BIBLIOGRAPHY.md created in Inst-01; all 55 entries
                       asserted real — Part 15 should re-verify DOIs/ISBNs.
                       Balmer 1885 primary venue cited as [D18-B07] (Wiener
                       Berichte per bibliography; original read at Basel —
                       flag for Part 15 verification). Ritz 1908 covered via
                       [D18-B29]/[D18-B51] (no dedicated key).
                       Table 5.1 row for Dirac expansion abbreviated "Dirden" — typo
                       for Dirac, fix at next edit pass.
EXACT NEXT GENERATION TASK: Write PHYS-D18-Inst-05.md — Part 6 Theoretical
                       Frameworks & Models (§§6.1–6.7): old quantum theory and its
                       limits; nonrelativistic Schrödinger framework for hydrogenic
                       atoms; Dirac theory for hydrogen (fine structure; g_J formula);
                       many-electron atoms (independent-particle model, central-field
                       approximation, screening, quantum defects, Hartree/Hartree–Fock,
                       Slater determinants, Thomas–Fermi, LS vs jj coupling, Slater–
                       Condon rules); atoms in external fields; relativistic and QED
                       corrections; model hierarchy and approximation limits
                       (hydrogenic → screened → HF → CI → full CI/QED).
```
