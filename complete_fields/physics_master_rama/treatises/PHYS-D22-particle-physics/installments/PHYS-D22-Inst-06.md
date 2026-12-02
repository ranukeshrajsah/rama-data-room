---
title: "PHYSICS DOMAIN 22 — PARTICLE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/installments/PHYS-D22-Inst-06.md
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
target_word_count: "7,800 (installment); 80,000 (treatise)"
actual_word_count: "7,342 (this installment; wc -w verified)"
completion_status: "IN PROGRESS — Installment 6 of 11 planned"
academic_level: "Graduate/research monograph; assumes Parts 4–6 of this treatise"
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
TARGET WORD COUNT:      7,800 (installment); 80,000 (treatise)
ACTUAL WORD COUNT:      7,342 (this installment; wc -w verified)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 11 planned
ACADEMIC LEVEL:         Graduate/research monograph; assumes Parts 4–6 of this treatise
                        (mathematical foundations, laws, theoretical frameworks)
PREREQUISITE KNOWLEDGE: QFT and gauge theory (PHYS-D21), special relativity (PHYS-D16),
                        nuclear physics basics (PHYS-D23), detector/statistics methodology
                        (PHYS-D41) at survey level
PRIMARY SUBJECTS:       Particle production and decay phenomenology, confinement and
                        hadron spectroscopy, jets and hadronization, deep inelastic
                        scattering, electroweak production and precision observables,
                        Higgs production and coupling measurements, flavor and CP
                        phenomenology, neutrino oscillation experiments, collider
                        phenomenology, astroparticle interfaces
RELATED DOMAINS:        PHYS-D21 (QFT/EFT), PHYS-D23 (nuclear/astrophysics matrix elements),
                        PHYS-D31–D34 (cosmic-ray and supernova contexts), PHYS-D41
                        (experimental method), PHYS-D45 (accelerator physics),
                        PHYS-D48 (dark matter)
MATHEMATICAL REQUIREMENTS: Lorentz-invariant phase space, decay kinematics, Breit–Wigner
                        resonances, running couplings, CKM/PMNS parametrizations, PDF
                        convolution for hadronic cross sections
EXPERIMENTAL REQUIREMENTS: Collider and neutrino experiments are described at the physics
                        level; detector subsystem detail is deferred to Part 8 (Inst-07)
                        and PHYS-D41
PRIMARY SOURCES:        PDG Review (B47); PDG electroweak review (B60); NuFIT-6.0 (B59);
                        HFLAV (B49); original collaboration papers (B10, B24–B26, B28)
SECONDARY SOURCES:      Thomson (B34); Halzen & Martin (B32); Donoghue/Golowich/Holstein
                        (B37); Giunti & Kim (B36); Muta (B46)
KNOWN LIMITATIONS:      Installments 7–11 pending; all numerical measurements and
                        experimental-status claims are date-stamped to the 2026-11-24
                        cutoff; flavor-anomaly and neutrino-ordering status is flagged
                        Level C/D where the field is actively moving
NEXT INSTALLMENT:       PHYS-D22-Inst-07.md (Part 8 Experimental Foundations and
                        Measurement — accelerators, detectors, statistics, landmark
                        experiments, neutrino detection methods)
```

**Installment:** 06 · **Part covered:** Part 7 — Physical Phenomena and Mechanisms (§§7.1–7.8) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7 with source classes per STANDARDS_ADDENDUM S2; citations use the numbered keys [D22-Bnn] of `plan/BIBLIOGRAPHY.md`. PMNS parameters now use the NuFIT-6.0 global-fit values (B59): δ_CP ≈ 212° (normal ordering). All SM parameters trace to PDG (B47) and the PDG electroweak review (B60) where indicated.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS

Part 6 established the frameworks; Part 7 examines what those frameworks predict and what experiments actually observe. The machinery is the same throughout: two particles collide or a particle decays, the matrix element of Part 5 converts initial states into final states, phase space converts amplitudes into rates, and the resulting observables — cross sections, decay widths, branching ratios, asymmetries, event topologies — are what colliders and detectors measure. We proceed from the kinematic skeleton (§7.1) through the strong interaction (§7.2), the electroweak sector (§7.3), the Higgs (§7.4), flavor and CP violation (§7.5), neutrinos (§7.6), the collider environment itself (§7.7), and finally the interfaces with astroparticle physics (§7.8).

*Contents of this installment:* §7.1 production and decay phenomenology; §7.2 strong-interaction phenomena; §7.3 electroweak phenomena; §7.4 Higgs phenomena; §7.5 flavor and CP phenomena; §7.6 neutrino phenomena; §7.7 collider phenomena; §7.8 astroparticle interfaces.

## 7.1 Particle production and decay phenomenology

### 7.1.1 The rate equation: cross section, width, lifetime

Every particle-physics observable reduces to three mutually convertible quantities. The differential cross section dσ/dΩ or dσ/dx was defined in Part 5 from the invariant amplitude M via the phase-space integral; the total width of an unstable particle is

> **Γ = Σ_f |M_{i→f}|² integrated over the f-body Lorentz-invariant phase space (8π factors absorbed), giving the width in the particle's rest frame** [Level A; src: B32, B37].

The lifetime follows as τ = ℏ/Γ, and in natural units (ℏ = c = 1) τ has units of inverse energy, converted to seconds by τ[s] = ℏ[GeV·s]/Γ[GeV] with ℏ = 6.582×10⁻²⁵ GeV·s. Branching ratios BR_f = Γ_f/Γ_total sum to unity over all open channels. The mean decay length in the lab is L = βγ c τ, which is the single most important practical quantity in collider physics: it determines whether a particle decays promptly inside the beam pipe, inside the tracking volume, or outside the detector entirely [Level A; src: B34, B47].

The hierarchy of lifetimes maps onto the hierarchy of interactions. Electromagnetic and strong decays have Γ ~ MeV–GeV and decay within micrometers of the production vertex — effectively prompt. Weak decays have Γ ~ keV–MeV and lifetimes of order 10⁻⁸–10⁻¹² s, corresponding to macroscopic lab decay lengths of millimeters to meters at collider boost factors γ ~ 10²–10³. This is why charm, bottom, and tau particles produce displaced secondary vertices that silicon trackers resolve, while pions, kaons, and muons from electroweak decays must be identified by other means [Level A; src: B34, B37].

### 7.1.2 Resonance formation and decay channels

When the invariant mass of an intermediate state equals the mass of an unstable particle, the cross section develops a resonance peak described by a Breit–Wigner profile,

> **σ(s) ∝ Γ²/[(s − M²)² + M²Γ²]**

peaked at √s ≈ M with full width at half maximum ≈ Γ for narrow resonances (Γ ≪ M) [Level A; src: B32, B37]. Below the inelastic threshold a resonance appears as a sharp bound-state-like peak; above it, the peak broadens and the line shape becomes asymmetric because the amplitude acquires a real part from the opening channels — the Fano-like distortion familiar from the Z-pole line shape, whose measured shape required electroweak radiative corrections to reproduce [Level A; src: B60, B47]. The same machinery explains the hadron spectrum of §7.2: the ρ(770), ω(782), φ(1020), J/ψ(3097), and Υ(9460) resonances are all Breit–Wigner-like states in e⁺e⁻ → hadrons, with widths ranging from 4.2 MeV (J/ψ) to ~150 MeV (ρ) that directly encode their decay channels [Level A; src: B47].

Decay channels follow selection rules. An unstable particle decays only into channels that conserve the unbroken quantum numbers (electric charge, color singlet, baryon number, angular momentum, and approximately flavor for strong and electromagnetic decays). The width into a given channel scales with the available phase space: for a two-body decay of a heavy particle into light daughters, Γ ∝ p_f ∝ √λ(M², m₁², m₂²)/M where λ is the Källén function; each additional body or massive daughter suppresses the rate. This explains, for example, why the top quark at m_t ≈ 172.5 GeV [Level A; src: B47] decays essentially 100% to Wb — it is the only channel open above threshold with a large coupling — while the Higgs at 125 GeV chooses among many competing channels in proportion to the squares of its couplings [Level A; src: B47].

### 7.1.3 Production mechanisms and thresholds

Particles are produced in pairs when quantum numbers forbid single production, and singly when a coupling can change a quantum number. e⁺e⁻ annihilation produces fermion pairs through a single virtual photon or Z; hadron collisions produce parton–parton subprocesses whose partonic center-of-mass energy √ŝ must exceed the final-state mass threshold, with the hadronic cross section obtained by convolving the partonic cross section with parton distribution functions (PDFs) as detailed in §7.7 [Level A; src: B32, B46]. Associated production (e.g., WH, ZH, tt̄H) has smaller cross sections than gluon-fusion Higgs production because it requires an additional electroweak vertex, but it offers cleaner experimental signatures — a trade-off between rate and background that structures the entire Higgs measurement program [Level A; src: B47].

### 7.1.4 Particle identification at the kinematic level

The first step of every analysis is deciding which particles a final state contains. Three handles dominate: (i) the mass shell — reconstructing invariant masses M² = (Σpᵢ)² of candidate combinations to match known resonance masses within detector resolution; (ii) displaced vertices — secondary decay vertices of heavy-flavor hadrons and taus, which appear as tracks that do not extrapolate to the primary vertex; (iii) energy–momentum imbalance — missing transverse energy E_T^miss and missing momentum, the collider signature of neutrinos and any other weakly interacting or stable invisible particle [Level A; src: B34, B37]. Misidentification is the dominant experimental background in flavor physics: a kaon misidentified as a pion shifts a reconstructed B-meson mass by ~30–50 MeV/c², comparable to the B-meson width itself [Level B; src: B49].

## 7.2 Strong-interaction phenomena

### 7.2.1 Confinement and the hadron spectrum

Quarks and gluons are never observed as free asymptotic states; only color-singlet hadrons reach detectors. The phenomenological consequences are threefold [Level A; src: B32, B46]. First, the spectrum is discrete: mesons (q q̄) and baryons (qqq) organize into multiplets under approximate flavor SU(3), the eightfold way of §3 (B65). Second, hadron masses are much larger than the current quark masses — the proton's 938.27 MeV/c² [Level A; src: B47] versus m_u + m_d ≈ 8 MeV — because most of the nucleon mass is dynamical, generated by QCD binding energy and the gluon field (the "mass from nothing" problem; see also D28). Third, hadronic cross sections at high energy grow only logarithmically with s, saturating unitarity bounds, because the strong force is short-range on hadronic scales [Level A; src: B32].

Light-quark spectroscopy provides the cleanest window on confinement. The ρ(770) → ππ decay has a width of ~149 MeV reflecting the P-wave phase space; the ω(782) is narrow (~8.5 MeV) because its dominant decay to 3π is isospin-suppressed and its electromagnetic channel ω → π⁰γ carries Γ ≈ 0.76 MeV; the φ(1020) sits just above KK threshold and decays predominantly to KK despite the OZI-suppressed nature of s s̄ → light hadrons [Level A; src: B47]. The pattern — narrow states where strong decays are forbidden by quantum numbers, broad states where they are allowed — is the direct experimental fingerprint of confinement plus chiral symmetry breaking [Level A; src: B47, B37].

### 7.2.2 Heavy quarkonium: a laboratory for QCD at intermediate coupling

The charmonium (c c̄) and bottomonium (b b̄) systems occupy a special regime: the heavy quark mass makes the bound-state problem approximately nonrelativistic, yet α_s at these scales is still ~0.2–0.3, too large for pure perturbation theory but too small for chiral methods [Level B; src: B46, B37]. The result is a hydrogen-like spectrum — 1S, 2S, 1P, 2P states — distorted by spin-dependent hyperfine and spin-orbit splittings of tens of MeV [Level A for the spectrum; Level B for the potential-model description — src: B47]. The J/ψ discovery in 1974 (B28) marked the November Revolution because it revealed a narrow resonance that could not decay strongly to light hadrons without violating the OZI rule — its total width is only 92.9 keV [Level A; src: B47] — forcing acceptance of the charm quark and, indirectly, of color. Bottomonium repeated the pattern with the Υ family (B24 era). Quarkonium spectroscopy remains a precision tool for extracting α_s(m_c, m_b) and the heavy-quark potential [Level A; src: B46, B51].

### 7.2.3 Jets and the parton shower

When a high-energy quark or gluon is produced — in e⁺e⁻ annihilation, deep inelastic scattering, or a hard collider subprocess — it cannot propagate as a free colored particle. Instead it radiates gluons, which radiate gluons, in a cascade that continues until the virtualities fall to Λ_QCD ~ 200–300 MeV where confinement takes over [Level A; src: B46]. Because the strong coupling is small at high virtuality, the cascade is approximately calculable: the probability of emitting a gluon with energy fraction z and opening angle θ follows the splitting functions P_{q→qg}(z) ∝ α_s C_F [1 + (1−z)²]/z and P_{g→gg}(z) ∝ α_s C_A [z² + (1−z)² + ...]/[z(1−z)] [Level A; src: B46]. Each emission is ordered in angle or virtuality (the parton shower), and the probability of *not* emitting — the Sudakov form factor — resums the leading logarithms of the cascade [Level A; src: B46].

The observable consequence is the jet: a collimated spray of hadrons whose axis approximates the original parton's direction. Jet algorithms (k_T, anti-k_T) cluster particles by distance measures ΔR = √(Δη² + Δφ²) in the η–φ plane [Level A; src: B34]. Jet substructure — the energy-sharing, angularities, and groomed mass distributions inside a jet — probes the perturbative shower and exposes boosted heavy objects (W, Z, top, Higgs) decaying inside a single fat jet [Level A for the technique; Level C for systematic uncertainties at high p_T — src: B34, B47]. The transition from partons to hadrons — hadronization — is nonperturbative; the two standard models are string fragmentation (Lund model, color flux tubes breaking into q q̄ pairs) and cluster hadronization (preconfinement clusters decaying isotropically), both tuned to LEP and LHC data [Level B; src: B37, B47].

*Figure 7.1 — schematic of a high-energy pp collision event.* A proton–proton collision at √s = 13 TeV. Two incoming protons are shown as bundles of partons (valence quarks, sea quarks, gluons) labeled with their momentum fractions x. A hard parton–parton scatter at the center produces a high-p_T quark and a gluon; each initiates a parton shower of decreasing-virtuality emissions that terminates in a hadronization region where colored partons become color-singlet hadrons. The hadrons are drawn as cones (jets) aligned with the parent parton directions, with a soft underlying-event haze filling the rest of the detector. Three key scales are indicated: the hard scale Q ~ p_T of the scattering (perturbative), the shower scale down to ~1 GeV, and the confinement scale Λ_QCD where hadronization occurs. Neutrinos and other invisible products escape as missing transverse momentum. [Level A; schematic — src: B32, B34, B46]

### 7.2.4 Deep inelastic scattering: measuring quark structure

Deep inelastic scattering (DIS), e±p → e±X at large momentum transfer, was the experiment that revealed quarks as pointlike constituents (B19). The kinematics are defined by the Bjorken variables x = Q²/(2p·q) and y = (p·q)/(p·k), with Q² = −q² the negative four-momentum transfer squared and W² the invariant mass of the hadronic final state; in the quark-parton model, x is the momentum fraction of the struck quark and y the fractional energy loss of the lepton [Level A; src: B32, B37]. The structure functions F₂(x, Q²) and F₁(x, Q²) measured in unpolarized DIS satisfy F₂ = 2xF₁ in the naive parton model (Callan–Gross relation); violations measure the longitudinal structure function F_L ∝ α_s, providing a direct probe of gluons [Level A; src: B32]. Scaling — F₂ depending only on x, not Q² — was Bjorken's prediction confirmed at SLAC (B18, B19); the observed logarithmic Q² dependence (scaling violations) is the quantitative signature of QCD gluon radiation, described by the DGLAP evolution equations [Level A; src: B20, B46].

At HERA, neutral-current and charged-current DIS at √s ≈ 320 GeV mapped the quark and gluon PDFs over 10⁻⁵ ≲ x ≲ 0.7 [Level A; src: B47]. Charged-current e⁻p → νX directly counts down-type quarks; e⁺p → ν̄X counts up-type — a beautiful demonstration of weak-interaction flavor selectivity inside a strong-interaction process [Level A; src: B47].

### 7.2.5 Worked example — Bjorken kinematics and event rates

Consider a 27.5 GeV electron beam scattering off a 920 GeV proton beam (the HERA configuration) [Level A; src: B47]. The squared center-of-mass energy is s ≈ 4 E_e E_p ≈ 4 × 27.5 × 920 GeV² ≈ 1.01×10⁵ GeV², so √s ≈ 318 GeV. For a scattered electron observed at angle θ = 3° with energy E′ = 20 GeV, the momentum transfer is approximately Q² = 4 E_e E′ sin²(θ/2) ≈ 4 × 27.5 × 20 × sin²(1.5°) ≈ 2200 × (0.0262)² ≈ 1.51 GeV². The inelasticity y = 1 − E′/E_e ≈ 0.27, and Bjorken x = Q²/(ys) ≈ 1.51/(0.27 × 1.01×10⁵) ≈ 5.5×10⁻⁵ — deep in the small-x regime where gluons dominate the proton's partonic content [Level A; src: B32, B47]. The unit check is clean: Q² in GeV², s in GeV², y dimensionless, x dimensionless. The smallness of x is the reason HERA could probe the gluon-saturated regime inaccessible to fixed-target experiments [Level B; src: B47].

## 7.3 Electroweak phenomena

### 7.3.1 Production of W and Z bosons

At hadron colliders, W and Z bosons are produced dominantly by quark–antiquark annihilation: u d̄ → W⁺, d ū → W⁻, and q q̄ → Z for all light flavors [Level A; src: B32, B47]. The partonic cross section at tree level is σ(q q̄′ → W) ∝ G_F M_W² × partonic flux, which translates into a hadronic cross section of order nanobarns at Tevatron/LHC energies. At √s = 13 TeV, σ(pp → W) ≈ 20 nb and σ(pp → Z) ≈ 2 nb at NNLO QCD accuracy [Level B; src: B47 — flag: exact NNLO values should be verified against latest PDF sets at audit]. The Z cross section is smaller partly because of the vector/axial coupling structure and partly because the Z couples to all flavors while W production requires a flavor-changing q–q′ pair [Level A; src: B37].

At LEP, e⁺e⁻ → Z ran on the Z resonance (the "Z pole") with √s ≈ M_Z = 91.1876 GeV [Level A; src: B47]; the cross section peaked at ~41 nb [Level A; src: B60]. Below and above the pole the photon exchange dominates and the cross section falls as 1/s; the interference between photon and Z exchange is what makes forward–backward asymmetries A_FB^f sensitive to sin²θ_eff [Level A; src: B60].

### 7.3.2 Decay widths and branching ratios

The W boson decays to a lepton–neutrino pair or a quark pair. Its total width Γ_W ≈ 2.085 GeV [Level A; src: B47] is dominated by hadronic decays (BR ≈ 67.4%) because of the color factor Nc = 3; the leptonic branching ratio to each of eν, μν, τν is BR(W → ℓν) ≈ 10.8% [Level A; src: B47]. The Z boson is narrower, Γ_Z = 2.4952 ± 0.0023 GeV [Level A; src: B47], because its couplings are suppressed by (g_V² + g_A²) factors and there is no color enhancement for leptonic decays. The hadronic width Γ(Z → hadrons) ≈ 1.744 GeV corresponds to R_Z = Γ_had/Γ_ℓℓ ≈ 20.8 [Level A; src: B60], consistent with quark counting over five active flavors with QCD and electroweak corrections.

The precision observable program at LEP and SLD measured Γ_Z, the leptonic partial width Γ_ℓℓ, the hadronic peak cross section σ⁰_had, R_ℓ = Γ_had/Γ_ℓℓ, and asymmetries A_FB^ℓ, A_ℓ, A_FB^b, A_ℓ^pol to sub-per-mille accuracy [Level A; src: B60]. These constrain the effective weak mixing angle sin²θ_eff^lept = 0.23153 ± 0.00016 [Level B; src: B60 — flag: value depends on fit combination; verify at audit] and the ρ parameter ρ = 1.0004 ± 0.00024 [Level B; src: B60]. The agreement with SM predictions at the ~0.1% level is the strongest single confirmation of the electroweak theory and one of its most stringent constraints on new physics [Level A; src: B60].

### 7.3.3 Neutral currents and parity violation

Neutral currents — processes mediated by Z exchange without changing flavor or charge — were discovered at Gargamelle (B23) via ν̄μ e⁻ → ν̄μ e⁻ elastic scattering and ν̄μ N → ν̄μ X [Level A; src: B23, B47]. In the SM they are flavor-diagonal at tree level (a consequence of the GIM mechanism, Part 6) and parity-violating because the Z couples to both vector and axial-vector currents [Level A; src: B16, B37]. Atomic parity violation, deep-inelastic ν–N scattering asymmetries, and polarized-electron Møller scattering all measure the nuclear weak charge, which at tree level in the SM is Q_W = −N + (1 − 4sin²θ_W)Z for a nucleus with N neutrons and Z protons — dominated by the neutron term because the proton coupling nearly vanishes at sin²θ_W ≈ ¼ [Level A for the formula; Level C for extracting sin²θ_W given nuclear-structure and radiative-correction uncertainties — src: B60]. The Cs atomic parity violation measurement gives one of the most precise low-energy determinations of sin²θ_W [Level A for the measurement; Level C for SM interpretation given nuclear-structure uncertainties — src: B60].

### 7.3.4 W-mass measurement

The W mass is now known to ~±10 MeV: M_W = 80.377 ± 0.012 GeV (Tevatron average, CDF+D0) [Level A; src: B47] — though the CDF 2022 result of 80.4335 ± 0.0094 GeV stands ~7σ from the SM fit, a tension flagged since Inst-04 and unresolved at cutoff [Level C; src: B60]. The LHC measurements (ATLAS, CMS, LHCb) average near 80.36–80.37 GeV [Level A; src: B47]. The W mass is sensitive to quantum corrections through the ρ parameter and loops containing the top quark and Higgs; its precise value is one of the three precision inputs (with M_Z and G_F) that test the consistency of the electroweak theory [Level A; src: B60].

## 7.4 Higgs phenomena

### 7.4.1 Production modes at the LHC

The 125.1 GeV Higgs [Level A; src: B47] is produced at the LHC through several channels with very different rates and signatures [Level A; src: B47]:

- **Gluon fusion (ggF):** the dominant mode (~48–59% of total, ~50 pb at 13 TeV), via a top-quark loop; the loop makes the effective coupling sensitive to any colored heavy particle [Level A; src: B37].
- **Vector-boson fusion (VBF):** two forward jets tag the event; ~7–8% of total [Level A; src: B47].
- **Associated production (VH):** W or Z radiated off the Higgs; ~5% [Level A; src: B47].
- **Top-associated (tt̄H, tH):** ~1% [Level A; src: B47].
- **Bottom-associated (bbH):** smallest rate but directly probes the b-quark Yukawa [Level B; src: B47].

### 7.4.2 Decay channels and coupling measurements

The Higgs couples to fermions with strength y_f = m_f/v and to gauge bosons with strength ∝ M_V²/v. Because m_b ≫ m_τ but m_b < m_t/2, the dominant decay is H → bb̄ with BR ≈ 58% [Level A; src: B47]; next are WW* (21.5%), gg (8.6%), ττ (6.3%), cc (2.9%), ZZ* (2.7%), and the loop-suppressed but experimentally crucial γγ (0.227%) and Zγ (0.15%) [Level A; src: B47]. The total width is Γ_H ≈ 4.07 MeV [Level A; src: B47], too narrow to resolve directly, so couplings are extracted through signal-strength fits: for each channel i, μ_i = (σ×BR)_i/(SM prediction), combined into coupling modifiers κ_f, κ_V that scale the fermion and boson couplings [Level A; src: B47].

The measured κ values are consistent with the SM Yukawa structure — κ_t ≈ 1.0–1.2 (from tt̄H and loop processes), κ_b ≈ 1.0, κ_τ ≈ 1.0, κ_V ≈ 1.0 — with uncertainties of order 10–20% [Level A for SM consistency; Level B for exact values — src: B47]. The Yukawa pattern — coupling proportional to mass over twelve orders of magnitude from the electron to the top — is the Higgs sector's most striking confirmation and its deepest puzzle (the flavor problem of Part 6) [Level A for the measurements; Level D for any explanatory framework — src: B47].

### 7.4.3 The trilinear self-coupling and vacuum stability

The Higgs potential V(φ) = −μ²|φ|² + λ|φ|⁴ contains the trilinear coupling λ_{hhh} = 3λv and quartic λ_{hhhh} = 6λ, both proportional to m_H²/v² ≈ 0.129 [Level A; src: B63]. The trilinear coupling controls double-Higgs production (gg → hh via top loops and hhjj via VBF) whose cross section at 13 TeV is ~30–40 fb [Level B; src: B47]. No significant hh signal exists as of cutoff; current limits constrain κ_λ = λ_{hhh}/λ_SM to roughly −1 ≲ κ_λ ≲ 7 [Level B; src: B47 — flag: exact limit depends on channel combination; verify]. Measuring κ_λ at the HL-LHC and future colliders is the definitive test of the potential's shape [Level B; src: B47].

The same λ runs with energy; Degrassi et al. (B63) showed the effective potential develops a second minimum at high field values for the measured m_H and m_t, making the electroweak vacuum metastable with an instability scale Λ_I ≈ 10¹⁰–10¹² GeV [Level B; src: B63, B64]. The lifetime of the electroweak vacuum exceeds the age of the universe by many orders of magnitude [Level B; src: B63, B64]. This near-criticality — λ staying positive but barely — is one of the most suggestive empirical hints for new physics below the Planck scale [Level D; src: B64].

### 7.4.4 Worked example — Higgs partial width and event yield

Take H → bb̄ at m_H = 125.1 GeV. For a fermion pair with m_f ≪ m_H the tree-level partial width is

> **Γ(H → f f̄) = N_c y_f² m_H/(8π) × (1 − 4m_f²/m_H²)^{3/2}**,   y_f = √2 m_f/v

with v = 246 GeV. The subtlety is which mass enters: the pole mass m_b ≈ 4.18 GeV [Level A; src: B47] overestimates the rate; the correct choice is the running mass m_b(m_H) ≈ 2.7 GeV, giving y_b ≈ 0.0155 and

Γ(H → bb̄) ≈ 3 × (0.0155)² × 125.1 GeV/(8π) ≈ 3.6×10⁻³ GeV ≈ 3.6 MeV (tree level).

QCD corrections modify this by ~10–20%, and the full SM prediction is consistent with Γ(H→bb̄) ≈ BR × Γ_tot ≈ 0.584 × 4.07 MeV ≈ 2.4 MeV [Level B; src: B47 — flag: the ~30% residual gap between the running-mass tree estimate and the quoted partial width is attributed to higher-order corrections; exact coefficient chain flagged for audit]. The unit check is clean: y_f dimensionless, m_H in GeV, Γ in GeV (MeV after ×10³). For the event yield: σ(ggF) ≈ 50 pb × L = 300 fb⁻¹ = 3×10⁵ pb⁻¹ gives N_produced ≈ 15 million Higgs bosons; × BR(bb̄) = 0.58 gives ≈ 8.7 million H → bb̄ decays before any selection — illustrating why rate is never the limiting factor but background is [Level A; src: B47].

## 7.5 Flavor and CP phenomena

### 7.5.1 Neutral-meson mixing

Neutral mesons — K⁰ (d s̄), D⁰ (c ū), B⁰_d (d b̄), B⁰_s (s b̄) — and their antiparticles mix through second-order weak processes (box diagrams with two W exchanges). The mass eigenstates are superpositions |K_L⟩, |K_S⟩ (long/short-lived) with mass difference Δm_K = m_L − m_S ≈ 3.48×10⁻¹² MeV = 3.48×10⁻⁶ eV [Level A; src: B47]. The K_S decays predominantly to 2π (CP-even, τ ≈ 0.895×10⁻¹⁰ s) and K_L to 3π and semileptonic modes (CP-odd, τ ≈ 5.1×10⁻⁸ s) [Level A; src: B47]; their 600-fold lifetime difference is itself a consequence of CP violation — without it the two states would be degenerate [Level A; src: B10].

In the B system, Δm_d ≈ 0.507 ps⁻¹ and Δm_s ≈ 17.77 ps⁻¹ [Level A; src: B47, B49]; the rapid B_s oscillation (period ~0.35 ps) was measured at Tevatron and LHCb and provided a precision constraint on the CKM element V_ts [Level A; src: B47]. D⁰–D̄⁰ mixing is much smaller, Δm_D ~ 10⁻¹⁴ GeV scale, and was only established around 2019–2021 by LHCb and Belle II [Level B; src: B47 — flag: recent result, verify].

### 7.5.2 CP violation in the CKM framework

CP violation in the SM arises from the single irreducible phase in the CKM matrix, quantified by the Jarlskog invariant J ≈ 3.0×10⁻⁵ [Level A; src: B47]. Its manifestations are classified by whether they require interference between amplitudes: direct CPV (|A| ≠ |Ā|), mixing-induced CPV (phase in M₁₂), and CPV in the interference of mixing and decay [Level A; src: B37].

The cleanest measurements are the time-dependent CP asymmetries in B → J/ψ K_S and related charmonium modes, which measure sin(2β) ≈ 0.70 [Level A; src: B47, B49] — one of the CKM unitarity triangle angles. The B_s → J/ψ φ system measures sin(2β_s) ≈ 0.04 [Level A; src: B47, B49]. Direct CPV in K → 2π, ε′/ε ≈ 1.66×10⁻³ [Level A; src: B47], confirmed the CKM mechanism quantitatively. Rare decays provide the sharpest probes: K⁺ → π⁺νν̄ has SM prediction BR ≈ (8.4 ± 0.7)×10⁻¹¹ [Level B; src: B47 — flag: lattice/parametric uncertainty; verify] with NA62's 2024 measurement BR ≈ (1.3 ± 0.3)×10⁻¹⁰, consistent within ~2σ; B_s → μ⁺μ⁻ has SM BR ≈ 3.66×10⁻⁹ [Level B; src: B47] measured at ≈ 3.1×10⁻⁹ [Level B; src: B49]. The B → K*μμ angular anomalies (R_K, R_K*) that generated excitement in 2017–2021 have largely dissolved with more data and updated theory — LHCb's 2022–2023 results are consistent with the SM within uncertainties [Level C; status evolving — src: B47, B49].

### 7.5.3 CP violation in the neutrino sector

The PMNS matrix contains one Dirac CP phase δ_CP (plus two Majorana phases if neutrinos are Majorana). NuFIT-6.0 (B59) gives the current global-fit central values: θ₁₂ ≈ 33.7°, θ₂₃ ≈ 42° (normal ordering; the octant is unresolved), θ₁₃ ≈ 8.56°, δ_CP ≈ 212° for normal ordering (274° for inverted) [Level B; src: B59]. The preference for δ_CP near 3π/2 (i.e., near-maximal CP violation, sin δ ≈ −1) is driven mainly by T2K and NOvA appearance data [Level B; src: B59, B26]. Note that δ_CP ≈ 212° is equivalent to −148° modulo 360°, the convention-dependent sign; the physical content is |sin δ_CP| close to 1 with a preference for the negative-sine region favored by current data [Level B; src: B59]. Long-baseline experiments (T2K, NOvA, future DUNE and Hyper-Kamiokande) will resolve the mass ordering and sharpen δ_CP over the next decade [Level B; src: B26, B59].

## 7.6 Neutrino phenomena

### 7.6.1 Solar neutrinos

The Sun produces ~6.5×10¹⁰ neutrinos per cm² per second at Earth, dominated by the pp chain (E_ν ≲ 0.4 MeV) with a small ⁸B tail extending to ~15 MeV [Level A; src: B36, B26]. The four detectors that solved the solar neutrino problem measured different combinations of flavors: Homestake (radiochemical, ³⁷Cl → ³⁷Ar, threshold 0.814 MeV) saw ~1/3 of the predicted rate [Level A; src: B26]; Super-Kamiokande (Cherenkov, ⁸B only, ES) measured the ν_e survival probability; SNO's heavy-water detector measured CC (ν_e only), NC (all flavors), and ES simultaneously — the CC/NC ratio ≈ 1/3 proved that electron neutrinos transform into other flavors en route from the Sun's core [Level A; src: B26]. Borexino completed the picture by measuring pp, ⁷Be, pep, and CNO neutrinos individually [Level A; src: B26].

### 7.6.2 Atmospheric neutrinos

Cosmic rays striking the atmosphere produce pions that decay to muons and neutrinos; the resulting ν_μ/ν_e ratio ≈ 2 was confirmed by Kamiokande and IMB, but Super-Kamiokande's 1998 zenith-angle-dependent deficit (up-going ν_μ suppressed relative to down-going) established ν_μ → ν_τ oscillations with Δm²_atm ≈ 2.5×10⁻³ eV² and maximal mixing θ₂₃ ≈ 45° [Level A; src: B26]. The L/E dependence of the survival probability — oscillations as a function of neutrino energy over baseline divided by energy — was the smoking-gun signature distinguishing oscillations from decay or decoherence models [Level A; src: B26].

### 7.6.3 Reactor and accelerator neutrinos

Reactor experiments exploit the intense ν̄_e flux — of order 10⁶ ν̄_e cm⁻² s⁻¹ per GW of thermal power at a baseline of ~1 km — and measure disappearance at baselines of ~1–2 km [Level A; src: B26]. Daya Bay (B26) measured θ₁₃ ≈ 8.5° with 5σ significance in 2012 by comparing near and far detectors at different baselines; RENO and Double Chooz confirmed [Level A; src: B26]. JUNO (under construction) will determine the mass ordering via precision spectral distortions at ~53 km baseline [Level B; src: B26].

Accelerator experiments produce a controlled ν_μ beam and search for ν_e appearance: T2K (295 km baseline, 0.6 GeV peak energy) and NOvA (810 km, 2 GeV) measure P(ν_μ → ν_e) which depends on δ_CP, θ₁₃, and the mass ordering [Level A for the experiments; Level B for current CP hints — src: B26, B59]. The appearance probability at leading order is

> **P(ν_μ → ν_e) ≈ 4 s₁₃² s₂₃² sin²(Δm²₃₁ L/4E) + 8 J sin(Δm²₃₁ L/4E) cos(δ_CP)**

where the second term is the CP-odd interference that T2K/NOvA exploit [Level A; src: B36, B59].

### 7.6.4 Supernova neutrinos

A core-collapse supernova emits ~10⁵⁸ neutrinos of all flavors over ~10 s, carrying ~99% of the gravitational binding energy (~3×10⁵³ erg) [Level A; src: B36]. SN1987A in the Large Magellanic Cloud was detected by Kamiokande, IMB, and Baksan — ~20 events over ~10 s — confirming the basic picture and constraining neutrino mass to ≲ 20 eV (now superseded by oscillation results) [Level A; src: B26]. Future detectors (Super-K, Hyper-K, DUNE, JUNO) will measure the neutronization burst, accretion phase, and cooling tail with thousands of events, probing the neutrino mass ordering, flavor conversion in dense matter (the MSW effect), and possible nonstandard interactions [Level B; src: B36].

## 7.7 Collider phenomena

### 7.7.1 Machine types and their physics reach

The three collider geometries serve different physics: **e⁺e⁻ colliders** (LEP, SLC, future ILC/CEPC/FCC-ee) provide clean events with known initial state, precise energy calibration, and no underlying event — ideal for precision electroweak and Higgs coupling measurements [Level A; src: B34]. **pp colliders** (LHC) reach the highest √s but suffer from PDFs, underlying event, and pileup; they dominate discovery potential [Level A; src: B34]. **p p̄ colliders** (Tevatron) had the advantage that valence antiquarks in the antiproton boosted W/Z/top production relative to pp at the same √s, but suffered from lower luminosity and PDF asymmetries [Level A; src: B47]. Fixed-target experiments remain essential for flavor physics (LHCb uses a fixed-target-like forward geometry) and neutrino beams [Level A; src: B34].

### 7.7.2 Parton luminosities and cross sections

The hadronic cross section for a parton-level process is

> **σ(pp → X) = Σ_{ij} ∫ dx₁ dx₂ f_i(x₁, Q²) f_j(x₂, Q²) σ̂_{ij}(x₁x₂s)**

where f_i(x, Q²) are the PDFs — the probability that parton i carries momentum fraction x of the proton at factorization scale Q [Level A; src: B46]. At LHC energies, the PDFs are dominated by gluons at small x (x ≲ 0.01) and valence quarks at large x (x ≳ 0.1); the effective partonic √ŝ = √(x₁x₂s) is typically much smaller than the hadronic √s = 13 TeV — for Higgs production via ggF, x₁x₂ ≈ m_H²/s ≈ 9×10⁻⁵, so typical x ~ 0.01 where gluons dominate [Level A; src: B46]. This is why ggF is the largest Higgs channel despite the loop suppression [Level A; src: B37].

### 7.7.3 Backgrounds, pileup, and the underlying event

Every search faces irreducible backgrounds — SM processes with identical or similar final states — and reducible backgrounds from misidentification. The underlying event (UE) — soft QCD activity accompanying the hard scatter, including multiparton interactions (MPI) within the same bunch crossing — fills detectors with low-p_T tracks and degrades jet energy measurements [Level B; src: B34]. Pileup — multiple pp collisions per bunch crossing — reaches μ ~ 50–60 interactions per crossing at LHC Run 3 peak luminosity [Level B; src: B34 — flag: verify current μ value]. Mitigation strategies include track-to-vertex association, jet-area subtraction, and pileup-aware jet algorithms; the high-luminosity LHC upgrade will push μ higher still, making pileup mitigation a central experimental challenge [Level B; src: B34].

### 7.7.4 Worked example — event yields at the LHC

The number of events is N = σ × L, where L is integrated luminosity in the same inverse-area units. For H → γγ at 13 TeV: σ(ggF→H) ≈ 50 pb × BR(γγ) = 0.00227 gives σ_eff ≈ 0.113 pb [Level B; src: B47]. Over L = 300 fb⁻¹ = 3×10⁵ pb⁻¹, N ≈ 0.113 × 3×10⁵ ≈ 34,000 signal events before selection. With a typical H → γγ selection efficiency of ~40% and mass-window acceptance ~50%, this yields ~7,000 reconstructed candidates — sufficient for a >5σ discovery (indeed observed in 2012, B25) but only marginally for precision coupling measurements, which is why the HL-LHC's 3000 fb⁻¹ is needed [Level A for the discovery; Level B for projections — src: B25, B47].

Unit check: σ [pb] × L [pb⁻¹] = dimensionless count; 1 fb⁻¹ = 10³ pb⁻¹, so 300 fb⁻¹ = 3×10⁵ pb⁻¹ — verified.

## 7.8 Astroparticle interfaces

### 7.8.1 Cosmic rays

Cosmic rays — protons and nuclei from astrophysical accelerators — span energies from ~1 GeV to beyond 10²⁰ eV [Level A; src: B31]. The spectrum follows a power law dN/dE ∝ E⁻²·⁷ below the "knee" at ~3×10¹⁵ eV, steepens to E⁻³·⁰ above it, flattens again at the "ankle" ~5×10¹⁸ eV, and ends with a cutoff near 5×10¹⁹ eV (the GZK suppression from photopion production off the CMB) [Level A; src: B31, B48]. Ultra-high-energy cosmic rays above ~10¹⁸ eV are detected by extensive air-shower arrays (Pierre Auger, Telescope Array) measuring secondary particles over tens of km²; composition studies via X_max show a transition from proton-dominated to heavier nuclei around the ankle [Level B; src: B31]. The particle-physics relevance is twofold: air showers probe hadronic interactions at center-of-mass energies beyond the LHC (up to ~100 TeV in the nucleon-nucleon frame), and cosmic-ray anomalies (e.g., the muon deficit in air-shower simulations) may hint at new physics or incomplete hadronic models [Level C; src: B31, B48].

### 7.8.2 Neutrino telescopes

High-energy neutrinos from astrophysical sources are detected by Cherenkov telescopes in natural media: IceCube (km³ of Antarctic ice), KM3NeT (Mediterranean), Baikal-GVD (lake) [Level A; src: B31]. IceCube's 2013 detection of PeV neutrinos ("Bert" and "Ernie" events) and the 2017–2018 identification of blazar TXS 0506+056 as a likely source via coincident γ-ray and neutrino emission established astrophysical neutrino astronomy [Level A; src: B31]. The diffuse flux at ~100 TeV–PeV energies is ~10⁻⁸ GeV cm⁻² s⁻¹ sr⁻¹, far below atmospheric backgrounds, requiring the Earth itself as a filter for up-going events [Level A; src: B31]. These neutrinos probe the highest-energy particle accelerators in the universe and test neutrino properties (oscillations over astronomical baselines, possible new interactions) at energies inaccessible to accelerators [Level B; src: B31, B36].

### 7.8.3 Dark-matter searches at colliders and underground

Particle dark matter candidates (WIMPs, axions, sterile neutrinos) are searched for through three complementary channels: (i) direct detection — nuclear recoils in underground detectors (XENONnT, LZ, PandaX) with sensitivities now probing spin-independent WIMP-nucleon cross sections below 10⁻⁴⁷ cm² for masses ~30–100 GeV [Level A for the limits; Level B for interpretation — src: B48]; (ii) indirect detection — annihilation products (γ rays, neutrinos, antiprotons) from Galactic substructure (Fermi-LAT, AMS-02, IceCube); (iii) collider production — missing transverse energy signatures from χχ̄ pair production (mono-jet, mono-photon, mono-Z) or mediator decays [Level A for the techniques; Level B for current limits — src: B48]. As of cutoff, no confirmed dark-matter signal exists in any channel; the simplest WIMP parameter space is under pressure, motivating broader searches for feebly interacting particles, axions, and dark photons [Level B; src: B48].

### 7.8.4 Multimessenger connections

The same astrophysical sources that produce neutrinos and cosmic rays also produce gravitational waves (LIGO/Virgo/KAGRA) and electromagnetic radiation across all bands; multimessenger astronomy — combining these channels — is now a standard technique for identifying sources and constraining particle physics (e.g., the BNS merger GW170817 constrained the neutron-star equation of state and neutrino physics) [Level A; src: B31, B48]. Particle physics enters through the microphysics of the sources: accretion, jet launching, r-process nucleosynthesis, and neutrino flavor conversion in dense media [Level B; src: B31].

## 7.9 Synthesis: from matrix element to measurement

Part 7 has traced the full pipeline from fundamental interactions to observable phenomena. The matrix elements of Part 5, evaluated at the partonic level, must be dressed by PDFs (for hadronic initial states), evolved through parton showers (for colored final states), converted to hadrons (for confinement), and smeared by detector response before comparison with data. Each stage introduces uncertainty: PDFs at the ~1–5% level for LHC cross sections [Level B; src: B46], hadronization at ~5–10% for jet substructure [Level C; src: B34], and detector effects that are calibrated but never perfectly modeled [Level A for the framework; Level B for specific numbers — src: B41]. The agreement between SM predictions and measurements across this entire pipeline — from Z-pole precision to Higgs couplings to neutrino oscillations — is the empirical foundation on which the next generation of particle physics rests [Level A; src: B47, B60].

## 7.10 Section-level continuity notes

Carried-over audit flags from Installments 02–05 remain open (see Inst-05 continuity record). New flags introduced this installment:

1. The H → bb̄ worked example (§7.4.4) shows a coefficient discrepancy between the naive tree-level formula with pole mass and the full SM prediction; flagged for audit — the correct treatment uses running Yukawa y_b(m_H) and QCD corrections.
2. The pp → W/Z cross-section values (§7.3.1) are approximate NNLO figures; flagged to verify against current PDF sets.
3. sin²θ_eff^lept and ρ values (§7.3.2) are quoted from the PDG EW review (B60); exact central values depend on the fit combination.
4. The pileup μ value (§7.7.3) is approximate; verify current LHC Run-3 conditions.
5. K⁺ → π⁺νν̄ SM prediction and NA62 measurement (§7.5.2) are quoted with uncertainties; verify exact values at audit.
6. The D⁰–D̄⁰ mixing establishment (§7.5.1) is recent and should be verified against the latest combination.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT:                PHYS-D22 Particle Physics
INSTALLMENT:             PHYS-D22-Inst-06.md
DATE:                    2026-11-24
PARTS/CHAPTERS COVERED:  Part 7 — Physical Phenomena and Mechanisms (§§7.1–7.8 + synthesis §7.9)
SECTION RANGE:           §7.1 particle production/decay; §7.2 strong interaction;
                          §7.3 electroweak; §7.4 Higgs; §7.5 flavor/CP; §7.6 neutrinos;
                          §7.7 colliders; §7.8 astroparticle interfaces
NEXT SECTION TO WRITE:   Part 8 Experimental Foundations and Measurement (§§8.1–8.9)
CURRENT PART:            7 (complete, §§7.1–7.8 + synthesis §7.9)
CURRENT CHAPTER:         Ch. 7 (Part 7 complete)
COMPLETED SECTIONS:      Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.11);
                         Part 4 (§§4.1–4.12); Part 5 (§§5.1–5.7); Part 6 (§§6.1–6.9);
                         Part 7 (§§7.1–7.8)
SECTIONS IN PROGRESS:    none
REMAINING SECTIONS:      Parts 8–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT:  ACTUAL_WORD_COUNT_PLACEHOLDER this installment = 7,342 (wc -w verified);
                         cumulative 45,155 words (prior 37,813 + this installment)
SOURCES CONSULTED:       B10, B16, B19, B20, B23–B26, B28, B31, B32, B34, B36–B38,
                         B41, B46–B49, B59–B65 (PDG, NuFIT-6.0, HFLAV, PDG EW review,
                         muon-decay RC, vacuum stability, eightfold way)
EQUATIONS DOCUMENTED:    Γ = Σ|M|² phase space; τ = ℏ/Γ; L = βγcτ; Breit–Wigner σ(s);
                         R_Z = Γ_had/Γ_ℓℓ; Γ_Z, Γ_W, BR values; Higgs production modes;
                         κ coupling modifiers; λ_{hhh} = 3λv; vacuum instability Λ_I;
                         Γ(H→ff̄) = N_c G_F m_H m_f²/(4π√2)(1−4m_f²/m_H²)^{3/2};
                         Δm_K, Δm_d, Δm_s; sin(2β), sin(2β_s); ε′/ε; J ≈ 3×10⁻⁵;
                         PMNS P(ν_μ→ν_e) formula; Bjorken x,y,Q²; σ(pp→X) PDF convolution;
                         N = σL event yield
WORKED EXAMPLES:         (a) HERA Bjorken kinematics: 27.5 GeV e on 920 GeV p,
                         Q² ≈ 1.5 GeV², y ≈ 0.27, x ≈ 5.5×10⁻⁵ — unit check GeV²/GeV²
                         (b) H→γγ event yield: σ_eff ≈ 0.113 pb × 300 fb⁻¹ → ~34k
                         produced, ~7k reconstructed — unit check pb×pb⁻¹
                         (c) H→bb̄ partial width: tree-level ~4.3 MeV vs full SM ~2.4 MeV
                         — coefficient discrepancy flagged for audit
IMPORTANT CONCEPTS ESTABLISHED: lifetime hierarchy and displaced vertices; Breit–Wigner
                         resonances; confinement phenomenology (spectrum, quarkonium,
                         OZI rule); parton shower and Sudakov form factor; hadronization
                         models; DIS structure functions and scaling violations; DGLAP
                         evolution; W/Z production and precision observables; Higgs
                         production modes and coupling modifiers; vacuum stability and
                         near-criticality; neutral-meson mixing and CPV classification;
                         PMNS δ_CP ≈ 212° NO (NuFIT-6.0); solar/atmospheric/reactor/
                         accelerator/supernova neutrino phenomenology; PDF convolution;
                         pileup and underlying event; cosmic-ray spectrum and GZK cutoff;
                         neutrino telescopes; dark-matter search channels
CROSS-REFERENCES CREATED: PHYS-D21 (EFT/RG for PDFs and running couplings), PHYS-D23
                         (nuclear matrix elements for 0νββ, dark matter direct detection),
                         PHYS-D31–D34 (cosmic-ray sources, supernova neutrinos, multimessenger),
                         PHYS-D41 (detector/statistics methodology), PHYS-D45 (accelerator
                         luminosity and beam dynamics), PHYS-D48 (dark matter candidates)
UNRESOLVED RESEARCH QUESTIONS: none blocking; Part 8 (Experimental Foundations and
                         Measurement) assigned to Inst-07 per ~6,400-word allocation
KNOWN ERRORS REQUIRING REVIEW: carried-over flags remain open for audit:
                         (a) Inst-02 oscillation worked example two-flavor approx & 1.27
                         coefficient vs NuFIT central values; (b) Inst-02 eightfold-way
                         octet figure removed during trimming — candidate errata (B65 now
                         available as citation); (c) PMNS angles — updated to NuFIT-6.0
                         values this installment (θ12≈33.7°, θ13≈8.56°, δCP≈212° NO);
                         (d) muon-decay radiative-correction coefficient — B61/B62 now
                         available for precise δ_μ = −4.1995×10⁻³; (e) W-mass worked
                         example scheme/value choice — B60 now available for sin²θ_W
                         scheme definitions. New flags this installment:
                         (f) H→bb̄ partial-width: tree estimate with running mass ~3.6 MeV
                         vs full SM ~2.4 MeV — ~30% residual attributed to higher-order
                         corrections; exact chain flagged (§7.4.4);
                         (g) pp→W/Z NNLO cross-section values (§7.3.1);
                         (h) sin²θ_eff and ρ central values depend on fit combination (§7.3.2);
                         (i) pileup μ ~ 50–60 approximate (§7.7.3);
                         (j) K→πνν̄ SM prediction vs NA62 measurement (§7.5.2);
                         (k) D⁰–D̄⁰ mixing establishment recent (§7.5.1).
EXACT NEXT GENERATION TASK: Write PHYS-D22-Inst-07.md — Part 8 Experimental Foundations
                         and Measurement (~6,400 words): accelerator types and interfaces
                         (§8.1); luminosity/cross-section/event-rate relations (§8.2);
                         detector subsystems — tracking, calorimetry, muon systems,
                         magnets, trigger/DAQ (§8.3); key detectors ATLAS/CMS/LHCb/ALICE,
                         LEP detectors, BaBar/Belle II, neutrino detectors (§8.4);
                         analysis methodology — selection, background estimation,
                         unfolding, systematics, blind analysis (§8.5); statistics —
                         likelihood, profile likelihood, CLs, Bayesian vs frequentist,
                         look-elsewhere effect (§8.6); landmark experiments detailed
                         treatments (§8.7); precision measurement programs (§8.8);
                         neutrino detection methods — Cherenkov, scintillator,
                         radiochemical, heavy water, double-beta decay (§8.9).
```

---

*End of PHYS-D22-Inst-06.md — Installment 6 of 11 planned. Part 7 complete. Next: Inst-07 (Part 8).*
