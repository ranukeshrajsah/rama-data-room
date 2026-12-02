---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D40
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 40
domain_title: Medical Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "90,000"
actual_word_count: "8,636 (this installment, verified by wc -w; cumulative in continuity record)"
completion_status: "IN PROGRESS — Installment 6"
academic_level: "Postgraduate / research monograph; assumes university physics"
prerequisite_knowledge: "Classical electromagnetism, quantum mechanics (introductory), nuclear decay,"
---
# PHYSICS DOMAIN 40 — MEDICAL PHYSICS

```
DOCUMENT ID:            PHYS-D40
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          40
DOMAIN TITLE:           Medical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      90,000
ACTUAL WORD COUNT:      8,636 (this installment, verified by wc -w; cumulative in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: Classical electromagnetism, quantum mechanics (introductory), nuclear decay,
                        calculus and differential equations, basic statistics and probability
PRIMARY SUBJECTS:       Radiation dosimetry, radiotherapy physics, medical imaging physics,
                        nuclear medicine physics, ultrasound physics, MRI physics,
                        radiation protection and health physics
RELATED DOMAINS:        PHYS-D11, D12, D14, D15, D20, D23, D38, D41, D42, D44, D45
MATHEMATICAL REQUIREMENTS: Exponential attenuation and decay laws; Fourier analysis;
                        Poisson statistics; variational optimization; Monte Carlo methods;
                        k-space formalism; cavity theory
EXPERIMENTAL REQUIREMENTS: None assumed; experimental and protocol material developed in Parts 8–9
PRIMARY SOURCES:        ICRU Reports 38, 60; ICRP Publications 60, 103, 116;
                        IAEA TRS-398; AAPM task-group reports
SECONDARY SOURCES:      Khan; Podgorsak (IAEA handbook); Bushberg; Cherry/Sorenson/Phelps;
                        Attix; Cember & Johnson; Hall & Giaccia; Joiner & van der Kogel;
                        Haacke; McRobbie; Kremkau; Zagzebski; ter Haar
KNOWN LIMITATIONS:      Installments 7–14 pending; Parts 7–14 incomplete;
                        Part 6 completed in full within this installment
NEXT INSTALLMENT:       PHYS-D40-Inst-07.md (Part 7A — radiation production, transport,
                        therapy phenomena)
```

**Installment:** 06 · **Parts covered:** Part 6 (complete — §§6.1–6.11) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM §S2; sources cited as [D40-Bnn] against `plan/BIBLIOGRAPHY.md`. Continuity with Installments 1–5: Parts 1–5 are complete. Part 3 established the measurement chain and quantity vocabulary; Part 4 supplied the exact mathematics (attenuation, transport, Monte Carlo, convolution, optimization, transforms); Part 5 catalogued the governing equations and their validity domains. Part 6 performs the synthesis the earlier parts demanded: it asks of each physical subsystem *which model do we actually compute with* — the controlled approximation between the exact law and the clinical system. Photon interactions become sampling kernels for transport codes; electron transport becomes a condensation of collisions into a few stochastic processes; dose calculation becomes the convolution that replaces transport; radiobiology becomes the small family of survival functions on which planning optimization runs. Throughout, the standing discipline holds: every model carries a Level tag, every coefficient a validity flag, and wherever two models coexist their domains of agreement and disagreement are stated explicitly.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

Part 6 is the modeling core of the treatise. A physical law — Klein–Nishina, the Bloch equations, the transport equation — is exact but not computable over a patient. A *model* is the controlled approximation that makes computation possible: a sampling scheme for interactions (§6.1), a condensation of collision processes (§6.2), an analytic kernel for charged-particle tracks (§6.3), a convolution engine for dose (§6.4), an objective functional for optimization (§6.5), a survival function for biology (§6.6), a mapping from track structure to biological effect (§6.7), a relaxation or perfusion model for contrast (§6.8), a propagation model for ultrasound (§6.9), a noise-propagation chain for detectors (§6.10), and the institutional framework converting dose into permissible exposure (§6.11). The guiding question in every section is the same: *what is lost, and is the loss acceptable, at the energy, geometry, and uncertainty of this application?* Where the answer is contested — LEM vs MKM for RBE, LQ vs repair models at extreme dose rate — the disagreement is presented as an open problem rather than resolved by fiat.

## 6.1 Photon interaction models

### 6.1.1 Photoelectric absorption model

In Part 5 §5.1.4 the photoelectric cross-section was stated as a scaling law, τ ∝ Z³–Z⁴/E³. The *model* layer adds what computation requires: the energy-resolved cross-section τ(E, Z, shell) is tabulated in evaluated data libraries (NIST XCOM; ICRU/EPDL photon-data tables [D40-B111, Level A]), and transport codes sample photoelectric events by (i) selecting the shell — K, L, M — with probability proportional to the subshell cross-section, (ii) sampling the photoelectron energy E_e = hν − E_binding,shell, and (iii) deciding whether the vacancy is filled radiatively (fluorescence photon, energy and yield tabulated per element and shell) or non-radiatively (Auger cascade, whose electrons deposit energy locally). The fluorescence/Auger branching is not a small correction at diagnostic energies: for iodine at 30–60 keV the K-shell fluorescence yield is ~0.88 and the Kα photons (~28 keV) escape from small structures, so effective local deposition per photoelectric event differs from the naive hν by several percent — propagating directly into μ_en vs μ_tr (§5.2) and detector response models (§6.10) [D40-B111, B70, Level A for data; Level B for clinical impact].

### 6.1.2 Compton scattering model (Klein–Nishina)

The Compton channel is modeled by sampling the Klein–Nishina angular distribution of §5.1.5 and the associated energy transfer: draw θ from the KN distribution (tabulated or by rejection sampling), compute the scattered photon energy from the Compton shift, and deposit the difference as electron kinetic energy along the recoil direction fixed by two-body kinematics (azimuth uniform). Atomic-binding corrections enter as a low-energy modification of the free-electron spectrum (the incoherent-scattering function S(q,Z) of the Hartree–Fock atom), mattering below ~50–100 keV and included automatically in NIST XCOM [D40-B111, Level A]. Two choices carry dosimetric weight: the scattered photon is *transported onward* — treating Compton as absorption is the classic error that overestimates dose at depth — and the electron's subsequent slowing-down is handled by §6.2 [D40-B69, B111, Level A].

### 6.1.3 Pair production model

Pair production is sampled above the 1.022 MeV threshold by the Bethe–Heitler cross-section (nuclear-field component ~Z², electron-field ~Z) [D40-B111, Level A]. The event deposits the electron and positron kinetic energies, E_e± = hν − 1.022 MeV, distributed approximately uniformly between the pair under the extreme-relativistic approximation (the full Bethe–Heitler spectra refine this [Level B]). The positron then annihilates — in flight (Doppler-broadened 511 keV photons) or at rest (two back-to-back 511 keV photons). For dosimetry the annihilation photons are *transported*, not absorbed: this produces the 511 keV escape that makes high-energy photon dose fall below kerma estimates, and is the basis of PET coincidence detection (Part 10). Photo-nuclear events, flagged in §5.1.7, are optional channels above ~8–10 MeV; they are excluded from routine clinical dose calculation (<0.1% of dose at therapeutic energies) but produce measurable neutron contamination relevant to shielding (Part 9) [D40-B111, B68, Level B].

### 6.1.4 Coherent (Rayleigh) scattering model

Coherent scattering is elastic scattering from the atomic electron cloud as a whole, described by the atomic form factor F(q,Z) with q = (4π/λ)sin(θ/2) — the Fourier transform of the electron density. The model samples θ from |F(q,Z)|²-weighted distributions, strongly forward-peaked at diagnostic energies, with zero energy transfer. Its two modeling roles are distinct: it removes photons from the *primary* beam — contributing to μ while depositing nothing, widening the μ_en/μ gap — and it is the dominant source of *detector scatter* in projection radiography, since coherently scattered photons retain full energy and are nearly indistinguishable from primary photons except by position [D40-B70, B111, Level A for physics; Level B for imaging consequence]. In Monte Carlo it is sampled with zero energy transfer; in pencil-beam algorithms it is folded into effective attenuation. The form factor's accuracy (~few percent) limits the model [Level B].

**Figure 6.1 (described)** — *Photon interaction model hierarchy.* A decision-tree diagram showing how a transport code processes one photon history: enter medium → sample interaction type from the μ components (τ, σ_incoh, σ_coh, κ_pair) → branch to the four sub-models (photoelectric: shell sampling + fluorescence/Auger; Compton: KN angular sampling + energy shift; pair: Bethe–Heitler + annihilation transport; Rayleigh: form-factor sampling, zero energy loss) → deposit energy or spawn secondary histories → recurse until cutoff. Side panels list the data tables each branch consumes and the energy ranges where each channel dominates. The pedagogical point: the "interaction model" is not one model but a sampled ensemble bounded by evaluated nuclear and atomic data.

## 6.2 Electron transport models

### 6.2.1 Multiple Coulomb scattering (Molière theory)

A megavoltage photon beam's dose is delivered by electrons whose transport is governed by thousands of small-angle Coulomb scatterings. The exact problem — solving the Boltzmann transport equation for Coulomb scattering — is intractable analytically, so the field uses two layers of approximation. The **Molière theory** (Level A physics within its screened-Coulomb assumptions) reduces the angular distribution after thickness x to a universal function of one parameter:

θ₀ = (E_s/E) √(x/X₀) · [1 + 0.038·ln(x/X₀)]  (Molière; E_s = 15.0 MeV)

with the companion Highland simplification θ₀ ≈ 14.1 MeV/(p·v) · √(x/X₀) · [1 + (1/9)ln(x/X₀)] widely used in Monte Carlo step-size selection [D40-B92, Level A for formula; Level B for E_s coefficient]. Here E is electron energy, p·v its momentum-velocity product in MeV, and X₀ the radiation length — the material constant that sets both bremsstrahlung losses (S_rad ∝ 1/X₀) and, through the same electromagnetic coupling, the scattering strength. X₀ = 36.08 g cm⁻² in water (NIST ESTAR [D40-B112, Level A]); ~13.8 g cm⁻² in cortical bone, lower in lung — which is why electron transport, and hence photon dose, changes qualitatively across tissue boundaries. Modern transport codes (EGSnrc, GEANT4, MCNP, Topas [D40-B107, B50, Level A]) sample multiple scattering per step via condensed-history algorithms (e.g., Goudsmit–Saunderson in Geant4) reproducing the Molière distribution plus straggling; the approximation is Level B, validated against full histories with residual biases of order sub-percent to a few percent [D40-B50, Level B].

**Worked Example 6.1 — Molière/Highland scattering width for a 10 MeV electron in water.** *Given:* electron total energy E_tot ≈ 10.5 MeV (kinetic 10 MeV), water X₀ = 36.08 g cm⁻², traverse x = 1.0 g cm⁻² (≈1 mm of water). *Find:* characteristic scattering angle θ₀. *Solution:* p·c = √(E_tot² − (m_ec²)²) = √(10.5² − 0.511²) ≈ 10.49 MeV; v/c ≈ pc/E_tot ≈ 0.999, so p·v ≈ 10.48 MeV. Highland form: θ₀ = [14.1/10.48]·√(1.0/36.08)·[1 + (1/9)·ln(1.0/36.08)] = 1.345·0.1665·[1 + (1/9)(−3.587)] = 0.2239·(1 − 0.3986) = 0.1346 rad ≈ 7.7°. *Unit check:* (MeV/MeV)·√(dimensionless)·dimensionless → radians ✓. *Interpretation:* after just 1 mm of water a 10 MeV electron's angular distribution has a ~7.7° characteristic width — why electron beams spread rapidly with depth (practical range ~5 g cm⁻² for 10 MeV [Level B]), why d_max is shallow for electrons, and why small-field photon penumbrae are electron-transport phenomena. The Molière form gives essentially the same answer (E_s = 15 MeV → θ₀ ≈ 0.139 rad); both fit the same universal distribution [Level A].

### 6.2.2 Continuous slowing-down approximation (CSDA)

The CSDA — already the basis of R_CSDA = ∫dE/(S_col/ρ) in §5.4 — is the zeroth-order electron transport model: the electron loses energy continuously at the collision stopping power and undergoes stochastic angular deflection, with no discrete energy-loss events. It is exact only in the limit of infinitely many soft collisions; real electrons occasionally suffer hard collisions (delta rays, §6.2.3) that violate continuous loss. The CSDA is used two ways: as the backbone of analytical dose calculations — the Bragg–Gray/Spencer–Attix cavity integrals and pencil-beam depth-dose convolutions both assume CSDA electron kernels — and as the reference against which condensed-history codes are validated. Known failure modes are precisely the clinical cases: near end of range (hard collisions dominate; CSDA range overestimates practical range by R_p/R_CSDA ≈ 0.5–0.7, flagged Level B — verify against ESTAR [D40-B112]); in high-Z media where radiative losses break the collision-only assumption; and for delta-ray escape from small cavities, where the Spencer–Attix cutoff Δ = 10 keV (§5.3.2) partitions "continuous" from "catastrophic" loss [D40-B91, B92, Level A for formalism; Level B for coefficients].

### 6.2.3 Delta-ray production

A **delta ray** is a secondary electron ejected with enough energy to travel macroscopically — conventionally above a cutoff (the Spencer–Attix Δ ≈ 10 keV; transport codes use ε_cut ≈ 10–100 keV for explicit production [Level B]). The model samples delta-ray production from the Møller (electron–electron) cross-section — itself derived from QED — at each electron step, and transports the delta ray as a separate history. Delta rays are how energy deposited far from the primary track contributes to dose: a 6 MV beam's dose at a point includes delta rays born centimeters away in dense heterogeneities — which is why analytical dose algorithms need long-range kernels and Monte Carlo is the gold standard. The subtlety is *double counting*: energy lost continuously must not also appear as delta rays; the cutoff ε_cut partitions the collision spectrum — soft collisions fold into continuous slowing-down, hard collisions above ε_cut are sampled explicitly. Modern codes handle this consistently; parameter values and validation status are Level B [D40-B50, B107, Level B].

## 6.3 Charged-particle therapy models

### 6.3.1 Extended Bragg–Gray theory

The Bragg–Gray cavity theory of §5.3.1 assumed the cavity is small and the charged-particle fluence undisturbed. For proton and heavier-ion therapy this fails precisely where clinical accuracy matters most: the **Bragg peak itself is the cavity-scale structure** — dose varies steeply over the proton range, so fluence inside a small volume differs from the fluence without the cavity, and the simple stopping-power ratio breaks down at the distal falloff. The *extended Bragg–Gray* model computes dose as a convolution of primary fluence with the dose-spread kernel of secondary particles, evaluated at each depth — essentially one-dimensional superposition on the beam axis [D40-B78, Level B]. For protons the model is manageable because secondary production is dominated by a few processes (proton–nucleus elastic scattering, non-elastic reactions producing secondary protons and light fragments); for carbon ions the fragmentation tail — projectile fragments with lower Z and higher velocity penetrating beyond the Bragg peak — is a separate transport problem requiring explicit nuclear models [D40-B78, Level B; detail in Part 7 §7.6]. Proton dose algorithms must therefore model the primary proton *and* its secondary spectrum, which is why commercial proton TPSs use analytical kernels (extended Bragg–Gray) or Monte Carlo [Level A for the need; Level B for implementations].

### 6.3.2 Analytical Bragg-curve models

For treatment-planning speed, analytical Bragg-curve models parameterize the depth-dose curve directly rather than transporting particles. Standard forms (e.g., Bortfeld–Schlegel) write the Bragg curve as a sum of a rising low-dose entrance component and a Gaussian-shaped peak plus a tail, with parameters (range R₀, peak width σ, dose levels) fit to measured or MC data for each beam energy and modality [D40-B78, Level B]. For carbon ions an additional tail term models fragmentation. These models are Level B: they reproduce measured Bragg curves to ~1–2% in the plateau and ~2–5% near the peak [Level B — verify against facility-specific measurements], but cannot capture lateral scatter, heterogeneity effects, or field-size dependence — they serve as fast kernels inside pencil-beam-style superposition, not as standalone dose engines. The range–energy relation R(E) ∝ E^p with p ≈ 1.7–1.8 for protons in tissue (from S ∝ 1/β² at relativistic energies [Level A for scaling; Level B for exponent]) converts prescribed range to beam energy; its ~1–2% uncertainty translates into millimeter range uncertainty — the dominant error budget item in proton therapy (Part 7 §7.6, Part 8) [Level B].

### 6.3.3 LET-averaged dose models

Clinical dose is physical (Gy); biological effect weights dose by radiation quality. The **LET-averaged dose model** computes an effective dose by weighting physical dose at each point by a quality factor derived from the local LET spectrum — the operational bridge between §5.4's LET_Δ and §5.8's RBE. It appears as the "RBE-weighted dose" reported by some proton/carbon TPSs, computed from pre-tabulated RBE(LET) functions or microdosimetric spectra. The model is Level C: the LET→RBE mapping is itself model-dependent (§6.7), varies with tissue α/β and dose level, and is not unique — published RBE(LET) parameterizations differ by 10–30% at the distal falloff where LET peaks [Level C; the underlying uncertainty is the open problem carried from Part 5]. Correct use is therefore as a *display and comparison* quantity, not a prescribed one; ICRU 62 formalizes this by prescribing physical dose for protons and leaving RBE weighting to the clinician [D40-B36, Level A for the recommendation; Level C for the models].

## 6.4 Dose-calculation algorithms

The dose-calculation problem is the convolution of energy deposition with transport. Four algorithmic families dominate, in order of increasing fidelity and cost [D40-B68, B51, Level A for the taxonomy].

### 6.4.1 Pencil-beam convolution

The pencil-beam model decomposes the field into narrow pencil beams, each producing a depth-dose and lateral-spread kernel, and sums their contributions:

D(x,y,z) = ∫∫ Φ(x′,y′) · K(x−x′, y−y′, z) dx′dy′  [Level A]

where Φ is the fluence map and K the pencil-beam kernel — the product of a depth-dose curve (measured or modeled) and a lateral Gaussian whose width grows with depth per §6.2.1. Fast and the workhorse of 2D/3D conformal planning, it cannot model lateral electron transport in heterogeneities (the kernel is water-derived), fails in small fields where lateral disequilibrium dominates, and treats scatter only approximately through effective attenuation. Accuracy is ~2–3% in homogeneous water for broad fields but degrades to 5–10% or worse in lung and small fields [Level B — TG-53/TG-106 frame acceptable error [D40-B41, B43]]. It remains standard for electron beams and as the fast kernel inside more sophisticated algorithms.

### 6.4.2 Superposition/convolution methods

Superposition generalizes pencil-beam by using a *three-dimensional* dose-spread kernel rather than a factored depth×lateral form:

D(r) = ∫ T(r′) · K(r − r′) dr′  [Level A]

where T(r′) is the **TERMA** (total energy released per unit mass) — energy transferred from photons to charged particles at r′ — and K(r−r′) is the dose-spread kernel: dose at displacement r−r′ per unit TERMA at the origin, precomputed by Monte Carlo in water and scaled for density. Its power is correct heterogeneity handling *if* TERMA and kernel are density-scaled — kernel dimensions scale inversely with density, reproducing longer electron ranges in lung. Its limits are the density-scaling assumption (composition changes are not modeled) and the water-derived kernel. Superposition achieved ~1–2% vs MC in most geometries and became the standard photon algorithm of the 2000s; collapsed-cone (§6.4.3) is its anisotropy-optimized descendant [D40-B68, B51, Level B for accuracy claims].

### 6.4.3 Collapsed-cone algorithms

Collapsed-cone exploits the approximate spherical symmetry of the dose-spread kernel to reduce the 3D convolution to 1D integrals along rays from each source voxel — summing contributions along "cones," angular sectors within which the kernel is approximated as radially symmetric — cutting computation by roughly an order of magnitude vs full superposition. The approximation collapses the kernel's angular dependence onto its radial profile per cone; excellent for photon beams (nearly isotropic kernels) but less accurate for electrons or highly anisotropic scatter [D40-B68, B51, Level B]. Collapsed-cone became the dominant commercial photon algorithm (e.g., the anisotropic analytic algorithm and successors) because it delivered superposition-class accuracy (~1–2% vs MC in homogeneous media, ~2–3% in typical heterogeneities [Level B]) at interactive speed. Residual errors concentrate where assumptions break: very small fields (kernel discretization), high-Z heterogeneities (composition ≠ density), and electron contamination near the surface [Level B].

### 6.4.4 Monte Carlo codes (EGSnrc/MCNP/GEANT4/Topas)

Monte Carlo dose calculation transports every particle history explicitly through the patient geometry — sampling interactions per §6.1, transport per §6.2, until cutoff — and tallies energy deposition. It is the reference standard against which all analytical algorithms are validated: it contains no convolution approximation and models heterogeneity composition, interface effects, electron disequilibrium, and scatter essentially exactly (to ~1%, for photons and electrons in the therapeutic range [Level A for the method's status; Level B for residual physics uncertainties]). The cost is computation: ~10⁸–10⁹ histories for ~1% statistical uncertainty, prohibitive until GPU acceleration and variance reduction (§4.5 estimators: history weighting, Russian roulette, range rejection) made it feasible. Implementations — EGSnrc/BEAMnrc, MCNP, GEANT4, Topas [D40-B107, B50, Level A] — are used for (i) algorithm validation (AAPM MC-vs-measurement comparisons), (ii) small-field dosimetry where analytical models fail (TG-106/TG-155 [D40-B43, B46]), (iii) out-of-field and secondary-particle estimates, and (iv) research into new modalities.

## 6.5 Treatment-planning optimization frameworks

### 6.5.1 Forward vs inverse planning

**Forward planning** iterates manually: the planner chooses beam parameters, computes dose, evaluates, adjusts — the historical 2D/3D conformal workflow. **Inverse planning** inverts the problem: the planner specifies objectives — target coverage, organ-at-risk sparing, dose limits — and an optimizer adjusts beam parameters (fluence maps, MLC segments, arc weights) to satisfy them. The mathematical form is a constrained optimization: minimize an objective functional F(x) subject to constraints, where x is the beam-parameter vector and F combines target and OAR dose metrics. The dose calculation of §6.4 supplies D(x) for each candidate x; the optimizer searches the space. Inverse planning handles objectives no human could optimize simultaneously — e.g., IMRT fluence maps with 10⁵ degrees of freedom — but optimizes *what is specified*, not what is intended; a poorly chosen objective yields a mathematically optimal but clinically wrong plan. Formal optimization theory is §4.8; clinical implementation is Part 7 §7.9 [D40-B9, B10, B41, Level A for framework; Level B for clinical behavior].

### 6.5.2 Biological optimization (TCP/NTCP)

Physical dose is a surrogate; the clinical goal is tumor control probability (TCP) and normal-tissue complication probability (NTCP). **Biological optimization** replaces physical objectives with TCP/NTCP models — logistic or probit functions of dose, or mechanistic models (Poisson TCP for clonogen survival; Lyman–Kutcher–Burman NTCP for parallel-organ complications [D40-B101, B102, B103, B104, Level B for models]). The TCP model TCP = exp(−N·S(D)) with N clonogens and S the LQ survival of §6.6.2 is the simplest and most-used; NTCP models are more heterogeneous — LKB reduces an organ to an effective volume parameter, while serial-organ models weight the maximum dose. The models are Level B: they fit clinical data to ~5–10% in the mid-dose range but extrapolate poorly to extreme doses and novel fractionations, and their parameters (TD₅₀, γ₅₀) carry wide confidence intervals [Level B; the QUANTEC review [D40-B101] is the authoritative compilation]. Biological optimization is deployed mainly as *evaluation* (plan scoring, ranking) rather than as the primary objective — TCP/NTCP gradients are noisy and model-dependent; a few centers use biological objectives in inverse planning for prostate and lung, with mixed evidence of benefit [Level C for clinical benefit].

### 6.5.3 Robust optimization for IGRT uncertainty

All dose calculations assume a geometry; the patient moves. **Robust optimization** explicitly models geometric and dosimetric uncertainty — setup errors (typically 2–5 mm), organ motion (5–20 mm for lung/liver), range uncertainty in proton therapy (~3.5% + 1 mm [Level B]), and delivery errors — and optimizes the *worst-case* or *expected* outcome over an uncertainty ensemble. The mathematical form replaces the single-scenario objective F(D(x)) with Σ_s p_s F(D_s(x)) or max_s F(D_s(x)) over scenarios s sampled from the uncertainty distribution [D40-B9, Level B for formulation; Level B–C for clinical implementation]. Robust optimization trades nominal plan quality for insensitivity to error — typically widening margins or flattening dose gradients — and is standard for proton therapy (where range uncertainty dominates) and increasingly for SBRT and pelvic treatments with large motion. Its limitation is that it optimizes against *assumed* uncertainties; if the uncertainty model is wrong, the robustness is illusory. Clinical validation of robust vs nominal plans is an active research area [Level C].

## 6.6 Radiobiology models

Radiobiology models are the functions that map physical dose to biological effect. They are phenomenological — fit to experimental survival data — and their validity is bounded by the experimental conditions (cell line, dose rate, oxygenation, fractionation) from which the parameters were extracted. D38 owns the molecular mechanisms; D40 owns the mathematical forms used in planning.

### 6.6.1 Target theory

The **target theory** (Thomlinson & Gray [D40-B25]; Elkind & Sutton [D40-B24]) is the earliest quantitative survival model: a cell contains n critical targets; irradiation damages targets with Poisson statistics; the cell survives if at least one target remains functional, giving single-hit or multi-target forms. It explains the shoulder of survival curves — the initial resistance at low dose is target redundancy — but fails to explain fractionation and dose-rate effects quantitatively, and its parameters (target number, size) are not directly measurable. It survives as a conceptual ancestor of LQ and as a limiting case; modern use is pedagogical [Level A for history; Level C for current quantitative use].

### 6.6.2 Linear-quadratic (LQ) model

The LQ model is the workhorse:

S(D) = exp(−αD − βD²)  [Level A as established phenomenology]

where α (Gy⁻¹) is the linear coefficient (single-track lethal damage) and β (Gy⁻²) the quadratic coefficient (inter-track interaction of sublethal lesions). The ratio α/β (Gy) is the dose at which linear and quadratic damage contribute equally; it is the single most-used parameter in fractionation design — ~10 Gy for late-responding normal tissue, ~1–3 Gy for tumors (population averages with wide confidence intervals, flagged Level B since Inst-05; tissue-specific values vary by factor ~2). The LQ model fits survival data across cell lines, dose rates (with corrections), and fractionations from 1 Gy to ~20 Gy per fraction — but its extrapolation fails at: (i) very low doses (<0.5 Gy) where the linear term may not be truly linear (the LQL modification); (ii) very high doses per fraction (>10–15 Gy, SBRT and FLASH) where the quadratic term may saturate; and (iii) ultra-high dose rates where repair during irradiation becomes negligible and β may change. These failures are documented — they are the subject of §6.6.5 and Part 11's open problems [D40-B26, B27, B79, B80, Level A for the model's status; Level C for failure modes].

### 6.6.3 Lethal-potentially lethal (LPL) model

The LPL model (Curtis, in the D40-B79/B80 lineage) decomposes damage into lethal lesions (L, single-track) and potentially lethal lesions (PL, produced in pairs by interacting tracks) that can be repaired or interact to become lethal. It yields survival functions that reduce to LQ-like forms under certain assumptions but with additional parameters for repair and interaction probabilities. LPL is more mechanistic than LQ — it connects to lesion kinetics — but harder to parameterize and has not displaced LQ clinically. Its value is explanatory: it clarifies *why* LQ works (the βD² term represents pairwise PL interaction) and where it should fail (when PL repair kinetics change — dose rate, fractionation interval). Level C as a quantitative clinical tool; Level B as a mechanistic refinement [D40-B79, B80, Level C].

### 6.6.4 BED/EQD2 formalism

The biologically effective dose BED = nd(1 + d/(α/β)) and its 2 Gy-equivalent EQD2 = BED/(1 + 2/(α/β)) — both stated and unit-checked in Inst-05 worked example 5.4 — are the algebraic interface between LQ and clinical fractionation, converting any fractionation scheme to a common biological scale *for a given α/β*. Their assumptions are: (i) complete repair between fractions (valid for intervals >~6 h; incomplete repair requires the Thames incomplete-repair model [D40-B26]); (ii) no repopulation during treatment (valid for short courses; long courses need a repopulation term — the Fowler-Dale model [Level B]); (iii) constant α/β across the dose range; and (iv) the LQ form itself remains valid. Each assumption is a potential failure point: hypofractionated SBRT pushes (iii)–(iv); accelerated schedules push (ii); twice-daily treatments push (i). The formalism is Level A as algebra, Level B as a clinical predictor — accuracy ~5–10% for conventional fractionation, degrading for extreme schemes [D40-B27, B79, Level B].

### 6.6.5 Dual radiation action theory and the FLASH challenge

**Dual radiation action theory** (Kellerer & Rossi, in the D40-B93 lineage) provides a microdosimetric foundation for LQ: lesions are produced by pairs of sublesions within a site; lesions interacting in pairs give quadratic survival (βD²), single lethal lesions give linear survival (αD). The theory connects LQ's α and β to microdosimetric quantities — lineal energy y, specific energy z — and predicts β depends on event density, which is why high-LET radiation has higher β and lower α/β. It is the basis for the RBE-LET relationship of §6.7 and the MKM of §6.7.2 [D40-B93, Level A for theory; Level B for clinical parameters].

**The FLASH challenge** is the most consequential current failure of the LQ framework. FLASH radiotherapy delivers dose at ultra-high dose rates (>40 Gy/s, versus ~0.1 Gy/s conventional, in pulses of ~1–10 Gy over microseconds-to-milliseconds) and produces tumor control equivalent to conventional dose while sparing normal tissue — a differential effect the LQ model, which depends only on total dose and fractionation, cannot express [D40-B116, Level A for the phenomenon's existence; Level D for mechanism]. The primary demonstrations are established: Favaudon et al. 2014 first showed the FLASH effect in mice [B116]; Montay-Gruel et al. showed X-ray FLASH prevents normal brain injury [B117] and reduces reactive oxygen species [B118]; the first-in-human electron FLASH treatment was delivered at CHUV Lausanne in 2018 [B120]; the FAST-01 trial delivered proton FLASH for bone metastases [B121]. The proposed mechanisms — oxygen depletion, differential ROS scavenging, immune effects — are Level D hypotheses, supported by the reduced-ROS evidence [B118] but not confirmed as the sole mechanism. Whether LQ remains valid at FLASH dose rates, or requires a dose-rate-dependent β, is an open problem (Part 11); FLASH plans cannot be evaluated with conventional BED/EQD2 without a dose-rate correction that does not yet exist [Level D for mechanism; Level B for the observation that FLASH normal-tissue sparing is real].

## 6.7 RBE models for charged particles

RBE — the ratio of reference (photon) dose to test (particle) dose for equal biological effect — is model-dependent because it depends on how track structure maps to cell killing. Three model families exist.

### 6.7.1 Local Effect Model (LEM)

The LEM (Scholz, Kraft, Kraft, in the D40-B78 lineage) computes RBE by (i) transporting the particle and its secondaries, (ii) computing the local dose distribution around the track from microdosimetric quantities, (iii) converting local dose to local effect via the photon survival curve (LQ), and (iv) averaging the effect over the cell nucleus. It is mechanistically motivated — the biological effect depends only on local dose, not radiation type — and has been extensively validated against cell survival data for protons and carbon ions [Level B for validation; Level B–C for clinical implementation]. LEM is the basis of clinical RBE-weighted dose calculations in carbon-ion therapy (NIRS/HIMAC approach) and some proton TPSs. Its parameters — photon LQ α/β for the cell type, nucleus geometry, track-structure model — carry uncertainties propagating to ~10–20% RBE uncertainty at the distal falloff [Level B–C]. Its key assumption — effect depends only on local dose, not track structure — is contested by MKM and track-structure models [Level C for the debate].

### 6.7.2 Microdosimetric Kinetic Model (MKM)

The MKM (Hawkins, in the D40-B93 lineage) models the cell nucleus as a domain containing multiple subnuclear targets; radiation produces lethal lesions in targets at a rate proportional to specific energy z, and survival depends on the average specific energy to targets. The model has fewer parameters than LEM (domain radius r_d, single-event mean specific energy z̄_F) and makes different RBE-vs-LET predictions — MKM predicts RBE rises with LET and saturates at high LET, while LEM predicts continued rise then decline. For carbon ions at the Bragg peak, LEM and MKM can differ by ~20–30% in predicted RBE [Level C for the discrepancy]. MKM is used in some research TPSs and microdosimetric measurements (TEPC detectors) but has not achieved LEM's clinical penetration; both are Level B as models, Level C for absolute RBE prediction [D40-B93, B78, Level C].

### 6.7.3 Track-structure-based biological dose models

The most detailed models compute RBE directly from the stochastic track structure — every energy-deposition event's position and energy — using explicit Monte Carlo track simulation (e.g., Geant4-DNA / PARTRAC track-structure codes [D40-B107, Level B for tools]) or analytical track-structure models. These are the research frontier: they can predict RBE for mixed fields (proton + fragments), non-standard radiation (FLASH, laser-driven), and spatially fractionated therapies, but are computationally expensive and not yet validated for clinical use. Status is Level C: validated against cell data at ~10–20% but lacking the clinical outcome data needed for planning. They are the correct framework for Part 11's open problems — RBE uncertainty in vivo, FLASH mechanism, ultra-high-LET effects — because they are the only models that retain the spatial energy-deposition pattern the effect depends on [Level C].

## 6.8 MRI contrast models

### 6.8.1 Relaxation theory (Bloch–Wangsness–Redfield)

The Bloch equations of §5.6 describe free precession; real tissue adds relaxation through fluctuating local fields. The **Bloch–Wangsness–Redfield (BWR)** theory (Level A physics; Level B for tissue parameters) models relaxation as the spectral density of molecular motions at the Larmor frequency: T₁ relaxation is driven by fluctuations at ω₀ that induce spin-state transitions, while T₂ relaxation is driven by fluctuations at all frequencies including zero (static inhomogeneities dephase without energy exchange, producing T₂* < T₂). The BWR framework explains why T₁ and T₂ differ by tissue — the spectral density at ω₀ vs ω=0 depends on correlation times τ_c of molecular motion, which differ between free water (τ_c ~10⁻¹² s), bound water, and macromolecular environments. Contrast agents (gadolinium chelates) shorten T₁ via fluctuating paramagnetic fields at ω₀ — the model predicts relaxivity r₁, r₂ ∝ f(τ_c, B₀) and explains why gadolinium is T₁-weighted while iron oxide is T₂-weighted. Its limitation is the assumption of isotropic, single-correlation-time motion — real tissue has distributions of τ_c, anisotropic motion (§6.8.2), and compartmental exchange — requiring multi-component or exchange models [D40-B81, B82, B83, Level A for theory; Level B for parameters].

### 6.8.2 Diffusion tensor model

Water diffusion in tissue is restricted by cellular membranes, fibers, and extracellular spaces. The **diffusion tensor model** (DTI) extends the Stejskal–Tanner encoding of §4.6 to measure the full 3×3 diffusion tensor D_app, whose eigenvalues give principal diffusivities and eigenvectors give fiber orientation. The model assumes Gaussian diffusion within each voxel — displacements normally distributed with covariance D_app·t — valid for unrestricted or mildly restricted diffusion but failing for restricted diffusion (inside cells, in white-matter fibers at short times) where the distribution is non-Gaussian. The apparent diffusion coefficient (ADC) is the trace/3 of D_app and is the clinical quantitative metric; fractional anisotropy (FA) measures directional preference. Limitations: the Gaussian assumption breaks at short diffusion times and high b-values (motivating diffusion-kurtosis imaging); partial-volume averaging mixes compartments; and the tensor model cannot distinguish restricted from hindered diffusion — both produce anisotropy. DTI is Level A as a model framework, Level B for clinical parameter values [D40-B28, B81, B83, Level B].

### 6.8.3 Perfusion models (ASL, DSC, DCE)

MRI perfusion measures blood flow and volume through three contrast mechanisms, each with a distinct model. **Arterial spin labeling (ASL)** magnetically labels inflowing blood and measures the labeled-vs-control signal difference — the model is a simple flow equation ΔM ∝ f·M₀·(1−e^(−TI/T₁_blood)) with f cerebral blood flow. ASL is quantitative but low-SNR (labeled blood is ~1% of tissue signal) [Level B]. **Dynamic susceptibility contrast (DSC)** injects gadolinium and measures T₂* signal loss during first pass — the model deconvolves the tissue curve with the arterial input function (AIF) to estimate CBF, CBV, and MTT, typically using a residue function R(t) = e^(−t/MTT) or gamma-variate form. DSC is high-SNR but semi-quantitative (depends on noisy AIF measurement) [Level B]. **Dynamic contrast enhancement (DCE)** uses T₁-weighted imaging during gadolinium injection and fits the Tofts model — the standard pharmacokinetic model dC_t/dt = K^trans(C_p − C_t/v_e) − k_ep·C_t, where K^trans is the transfer constant, v_e the extracellular volume fraction, k_ep the reflux rate. DCE parameters K^trans and v_e are widely used for tumor characterization (angiogenesis) but are model-dependent — the Tofts model assumes fast water exchange, negligible intravascular contribution, and a single compartment, all approximations that fail in necrotic or highly vascular tumors [Level B for models; Level C for clinical biomarker status]. All three measure *hemodynamics*, not metabolism — the BOLD signal of §5.6 (Ogawa 1990 [D40-B18]) is a downstream consequence of perfusion changes, and the neurovascular coupling linking neural activity to BOLD is itself a Level C model [D40-B85, Level C].

## 6.9 Ultrasound interaction models

### 6.9.1 Scattering models

Ultrasound imaging depends on echoes from acoustic impedance boundaries (§5.7.3), but the detected signal is a superposition of specular reflections, diffuse scattering from sub-resolution structures, and multiple scattering. The **scattering model** describes how acoustic waves interact with tissue microstructure: for scatterers much smaller than the wavelength (Rayleigh regime, ka << 1), backscattered amplitude scales as f⁴ — why higher-frequency transducers see finer structure but penetrate less; for scatterers comparable to wavelength (ka ~ 1), Mie scattering applies with resonant enhancement; for larger structures, specular reflection dominates. Tissue is modeled as a random distribution of scatterers with density and impedance fluctuations — the resulting speckle is the coherent interference of many sub-resolution scatterers, and its statistical model (Rayleigh or Rician amplitude distribution) underlies speckle-reduction algorithms [D40-B86, B87, B88, Level B for scattering regimes; Level B for speckle statistics]. Real scatterers are not randomly distributed — they are organized (collagen fibers, cell membranes, microvasculature) — producing non-Rayleigh statistics that simple models miss [Level C].

### 6.9.2 Nonlinear propagation

At diagnostic pressures (MI ~0.1–1.9), ultrasound propagates nonlinearly: finite wave amplitude causes waveform steepening (harmonic generation) because sound speed depends on pressure. The **nonlinear propagation model** solves the Westervelt equation or its paraxial KZK approximation to predict harmonic generation, shock formation, and the resulting changes in penetration and contrast. Nonlinearity is exploited clinically in tissue harmonic imaging (imaging at 2f₀ to suppress near-field clutter) and contrast-agent imaging (microbubbles are strongly nonlinear scatterers). The model is Level B: the physics is well-established but tissue nonlinearity parameters (B/A) are poorly known and vary by tissue [Level B for physics; Level C for tissue parameters]. Nonlinear propagation is also the mechanism by which diagnostic ultrasound produces cavitation and heating — connecting to §6.9.3–6.9.4 [D40-B89, B88, Level B].

### 6.9.3 Cavitation models

**Cavitation** — the formation and collapse of gas bubbles in response to acoustic pressure — is modeled at two levels. The **stable cavitation** model (microbubble oscillation, described by the Rayleigh–Plesset equation for bubble radius vs time) applies to contrast agents and pre-existing gas bodies; the **inertial cavitation** model describes violent bubble collapse producing shock waves, high local temperatures (>5000 K [Level B]), and free radicals — the mechanism of tissue damage at high MI. The mechanical index is an empirical risk indicator, not a cavitation predictor — the actual threshold depends on bubble size distribution, tissue properties, and exposure duration, none of which MI captures. The model's status: Rayleigh–Plesset is Level A for free bubbles in simple media; tissue cavitation is Level C because the bubble-nuclei distribution in tissue is unknown and the mechanical consequences of collapse (shock waves, microjets, sonoluminescence) are complex [D40-B89, B87, Level C for tissue cavitation].

### 6.9.4 Thermal indices (MI, TI)

The FDA/AIUM safety indices are empirical models, not physics predictions. **Mechanical index** MI = p_r/(√f₀·C_MI) estimates cavitation risk (C_MI = 1 MPa·MHz⁻¹/² [Level A for definition; Level B for threshold]); values >1.9 are considered to risk bioeffects. **Thermal index** TI = W_p/W_deg estimates temperature rise relative to a degree-equivalent power, with variants TI_soft_tissue, TI_bone, TI_cranial for different exposure geometries. The thermal model is based on the bioheat equation (Pennes equation — perfusion-modified heat conduction) with conservative assumptions about perfusion and attenuation; actual temperature rise depends on tissue perfusion, which varies by factor ~10 and is not measured clinically. The indices are Level B as safety indicators — conservative (designed to overestimate risk) but not predictive of actual temperature or cavitation; their regulatory status (mandatory display per NEMA UD 3-2004 [D40-B66]) makes them the operative safety framework regardless of physical imprecision [D40-B66, B89, Level B].

## 6.10 Detector/image-chain models

### 6.10.1 Noise equivalent quanta (NEQ)

The image chain converts incident quanta (photons, acoustic pulses, spin signals) into a displayed image through a cascade of stages: quantum detection → analog/digital conversion → image processing → display. Each stage adds noise and reduces signal. **Noise equivalent quanta** NEQ(f) is the number of quanta per unit area at the input that would produce the same signal-to-noise ratio as the actual system, per unit spatial frequency f — it collapses the entire chain into a single spatial-frequency-dependent figure of merit. Formally NEQ(f) = DQE(f)·Φ_in where Φ_in is the incident fluence and DQE the detective quantum efficiency. NEQ is the correct metric because it is invariant to downstream processing — a better detector or algorithm both increase NEQ, while a worse display or excessive smoothing decreases it [D40-B70, B73, Level A for formalism]. The NEQ cascade is the unifying framework for comparing imaging systems — DR detector, film-screen, and photon-counting CT can all be compared on the same NEQ(f) plot [Level A].

### 6.10.2 DQE cascade

**Detective quantum efficiency** DQE(f) = NEQ(f)/Φ_in measures the fraction of incident quanta information transferred to the image, per spatial frequency. For a cascade, DQEs do not multiply simply — the correct combination is through NEQ: NEQ_system = NEQ_detector × (subsequent-stage efficiency), so DQE_system = NEQ_system/Φ_in. The first stage (quantum detection) usually dominates the loss: flat-panel DR has DQE(0) ~0.6–0.8 falling to ~0.2–0.4 at high frequencies (pixel aperture, charge sharing); film-screen ~0.3–0.4; photon-counting detectors can exceed 0.9 at low energies. The cascade identifies where improvements matter: with detector DQE 0.7 and image-processing preserving 95% of NEQ, system DQE ≈ 0.66 — improving the detector to 0.8 gains more than improving the algorithm. This is the quantitative basis for imaging-technology assessment [D40-B70, B73, Level A for formalism; Level B for typical values].

### 6.10.3 Quantum detection efficiency

The **quantum detection efficiency** η_QDE is the fraction of incident quanta that interact with the detector and produce a usable signal — for X-ray detectors, the fraction absorbed (or counted, for photon-counting); for MRI, the fraction of spins contributing to signal; for ultrasound, the fraction of acoustic energy converted to electrical signal. η_QDE is the zero-frequency limit of DQE in the absence of added noise: DQE(0) ≤ η_QDE, the gap due to electronic noise, scatter, and other non-quantum noise. For indirect detectors (scintillator + photodiode), η_QDE includes scintillator light yield and photodiode quantum efficiency; for direct detectors (amorphous silicon, CdTe/CZT photon-counting), it is the absorption efficiency. Its importance: η_QDE sets the ceiling on DQE — no algorithm recovers quanta never detected — and it is the quantity most directly improved by detector technology (higher-Z scintillators, thicker CZT, photon-counting) [D40-B70, B73, Level B].

### 6.10.4 Signal-detection theory

The final stage of the image chain is the observer — human or algorithm — detecting a signal (lesion, wire, low-contrast object) in noise. **Signal-detection theory** (SDT) provides the framework: the detectability index d′ = ΔS/σ_N where ΔS is the signal difference and σ_N the noise standard deviation, related to the task by d′² = ∫∫ NEQ(f)·|W(f)|² df where W is the task function (the spatial-frequency content of the signal). SDT evaluates imaging systems *for a task* rather than a generic metric — a system with high DQE but poor low-frequency response may be worse for a large low-contrast lesion than a lower-DQE system with better low-frequency NEQ. The Rose criterion (SNR ~5 for reliable detection) and more rigorous SDT calculations are used in imaging-physics research and protocol design; Level A as theory, Level B for clinical application [D40-B70, B73, Level B].

**Worked Example 6.2 — NEQ/DQE and signal detectability.** *Given:* a digital radiography system with incident fluence Φ_in = 1.0×10⁶ photons mm⁻² at the detector, DQE(0) = 0.45, quantum efficiency η_QDE = 0.65, and a low-contrast lesion with signal difference ΔS = 0.003 (0.3% contrast) and effective noise σ_N = 0.0015 in the displayed image. *Find:* NEQ(0), the noise-equivalent input quanta, and the detectability index d′. *Solution:* *Step 1:* NEQ(0) = DQE(0)·Φ_in = 0.45 × 1.0×10⁶ = 4.5×10⁵ quanta mm⁻² — the number of *perfect* input quanta producing the same image quality as the actual 10⁶ incident photons; the 55% loss is detector inefficiency. *Unit check:* DQE dimensionless × fluence (mm⁻²) → mm⁻² ✓. *Step 2:* The ideal quantum-limited noise is σ_quantum = 1/√NEQ(0) = 1/√(4.5×10⁵) = 1.49×10⁻³ — the observed σ_N = 0.0015 is essentially at the quantum limit, confirming the detector is quantum-noise dominated. *Step 3:* Detectability d′ = ΔS/σ_N = 0.003/0.0015 = 2.0 — marginal detection (d′~2 ≈ 84% detection with 16% false-positive under SDT assumptions [Level B for thresholds]); a lesion of ΔS = 0.005 would give d′ = 3.3, reliably detectable. *Clinical point:* a 0.3% contrast lesion at this fluence is at the edge of detectability — the reason low-contrast imaging requires high fluence (dose) or high DQE detectors; the dose–detectability trade-off is the ALARA optimization of §6.11 made quantitative [Level A for formalism; Level B for threshold values].

## 6.11 Protection frameworks

### 6.11.1 ICRP protection system (justification, optimization, limitation)

The ICRP protection system is a three-part framework converting physical dose into permissible exposure. **Justification**: any practice involving radiation exposure must do more good than harm — benefit must outweigh detriment. **Optimization (ALARA)**: doses must be kept as low as reasonably achievable, economic and social factors considered — the operational principle driving every clinical protocol (lowest dose achieving the diagnostic or therapeutic goal). **Limitation**: individual doses must not exceed prescribed limits — the regulatory caps (public 1 mSv/y effective dose; occupational 20 mSv/y averaged over 5 years, max 50 mSv/y in a single year [D40-B57, Level B — flagged for ICRP 140/149 review since Inst-05]). The framework is hierarchical: justification applies to the *practice* (is CT justified?), optimization to the *procedure* (can dose be reduced without losing quality?), limitation to the *individual* (is this worker/patient within limits?). Status: Level A as regulatory framework (ICRP 103 [D40-B57], IAEA BSS [D40-B53], NCRP reports [D40-B60–B62]), Level B for the numerical limits (policy values, not physical constants, subject to revision — ICRP 149 occupational guidance pending review [Level B]). The medical-physics role is the *quantification* enabling optimization: measuring dose, calculating effective dose, demonstrating ALARA compliance [Level A].

### 6.11.2 Radiation weighting factor framework

The **radiation weighting factor** w_R converts absorbed dose to equivalent dose for a given radiation type, accounting for differing biological effectiveness per unit absorbed dose. ICRP 103 w_R values: photons/electrons w_R = 1; protons w_R = 2; alpha particles and fission fragments w_R = 20; neutrons w_R = energy-dependent (2.5–20 depending on energy [Level B — verify against ICRP 116/103 current tables]). The framework is phenomenological — w_R is a population-average biological effectiveness factor, not a physical constant — with known limitations: it is energy-averaged for neutrons (inaccurate for specific spectra); it ignores dose-rate and fractionation effects; and it is a protection quantity, not a clinical one — the clinical RBE of §6.7 is a different, model-dependent concept. The w_R (protection) vs RBE (therapy) distinction is a common confusion: w_R serves regulatory dose limits, RBE treatment planning, and they answer different questions [D40-B57, B58, Level A for definitions; Level B for values].

### 6.11.3 Committed vs prompt dose

**Prompt dose** is delivered during the exposure itself (external irradiation, acute intake). **Committed dose** is the dose expected over a defined period (50 years for workers, 70 years for public) from radionuclides already taken into the body — the time-integrated consequence of internal contamination. The committed dose formalism: H_T(τ) = ∫₀^τ Ḋ_T(t) dt where Ḋ_T is the dose rate to organ T at time t after intake, and τ the commitment period. For a radionuclide with effective removal rate λ_eff (physical decay + biological elimination), the committed dose reduces to the MIRD formalism of Part 7 — the connection to §7.x dosimetry is direct. The distinction matters practically: a worker contaminated with I-131 receives prompt dose during uptake but committed dose over weeks as the thyroid continues to irradiate; a patient injected with Lu-177-PSMA receives committed dose to kidneys and salivary glands over days. The formalism is Level A [D40-B57, B64, B65, Level A for framework].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        40 — Medical Physics
CURRENT DOCUMENT ID:   PHYS-D40
CURRENT PART:          6 (theoretical frameworks & models — COMPLETE)
CURRENT CHAPTER:       Ch. 6 (Part 6 complete)
COMPLETED SECTIONS:    Parts 1–6 complete (Inst-01 through Inst-06);
                       Part 6 §§6.1–6.11 all subsections this installment
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 7–14 (see TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     8,636 (this installment, wc -w; cumulative ~48,941)
SOURCES CONSULTED:     BIBLIOGRAPHY.md entries [D40-B9–B10, B18, B24–B28,
                       B36, B41, B43, B46, B50–B51, B53, B57–B66,
                       B68, B70, B73, B78–B80, B81–B83, B85–B89,
                       B91–B93, B101–B104, B107, B111–B112, B116–B121]
EQUATIONS DOCUMENTED:  θ₀ = (E_s/E)√(x/X₀)[1+0.038ln(x/X₀)] (Molière);
                       Highland θ₀ ≈ 14.1/(pv)√(x/X₀)[1+(1/9)ln(x/X₀)];
                       R_CSDA = ∫dE/(S_col/ρ); R_p/R_CSDA ≈ 0.5–0.7;
                       D(x,y,z) = ∫∫Φ(x′,y′)K dx′dy′ (pencil-beam);
                       D(r) = ∫T(r′)K(r−r′)dr′ (superposition);
                       TCP = exp(−N·S(D)); NTCP logistic/LKB;
                       robust optimization Σ_s p_s F(D_s(x)) or max_s;
                       S(D) = exp(−αD − βD²) (LQ); BED/EQD2;
                       LPL lesion-pair kinetics; dual radiation action;
                       LEM/MKM/track-structure RBE models;
                       Bloch–Wangsness–Redfield; diffusion tensor D_app;
                       ASL/DSC/DCE perfusion (Tofts K^trans);
                       Rayleigh f⁴; Westervelt/KZK; Rayleigh–Plesset;
                       MI = p_r/(√f₀·C_MI); TI bioheat;
                       NEQ(f) = DQE(f)·Φ_in; DQE cascade; η_QDE ≤ DQE(0);
                       SDT d′ = ΔS/σ_N; ICRP justification/optimization/
                       limitation; w_R framework; H_T(τ) committed dose
FIGURES DESCRIBED:     Figure 6.1 — photon interaction model hierarchy
                       (decision tree: sample interaction type → four
                       sub-models → deposit/transport → recurse; data
                       tables per branch; energy-regime dominance map)
IMPORTANT CONCEPTS ESTABLISHED: model vs law distinction; sampled
                       interaction ensemble; Molière/Highland scattering
                       and radiation length X₀; CSDA validity and failure
                       modes; delta-ray cutoff partition; extended
                       Bragg–Gray for proton distal falloff; analytical
                       Bragg-curve parameterization; LET-averaged dose
                       (Level C); pencil-beam/superposition/collapsed-
                       cone/MC algorithm hierarchy and accuracy domains;
                       inverse planning objective functionals; TCP/NTCP
                       models and their uncertainty; robust optimization
                       over uncertainty ensembles; target theory→LQ→LPL→
                       dual radiation action hierarchy; LEM vs MKM vs
                       track-structure RBE models; BWR relaxation theory;
                       diffusion tensor and perfusion models (ASL/DSC/DCE);
                       ultrasound scattering regimes, nonlinear propagation,
                       cavitation, MI/TI safety indices; NEQ/DQE/η_QDE/
                       SDT image-chain framework; ICRP protection system;
                       w_R vs clinical RBE distinction; committed vs
                       prompt dose; FLASH effect as LQ breakdown (Level D
                       mechanism, Level A observation)
WORKED EXAMPLES:       Example 6.1 — Molière/Highland scattering width
                       (10 MeV e⁻, 1 g cm⁻² water → θ₀ ≈ 7.7°; unit
                       checks; Molière vs Highland agreement);
                       Example 6.2 — NEQ/DQE detectability (Φ = 10⁶
                       mm⁻², DQE = 0.45 → NEQ = 4.5×10⁵ mm⁻²,
                       σ_quantum = 1.49×10⁻³, d′ = 2.0 for ΔS = 0.003;
                       unit checks; quantum-limited confirmation)
CROSS-REFERENCES CREATED: D23 (nuclear data), D38 (radiobiology depth:
                       lesion kinetics, repair mechanisms), D41 (detector
                       physics depth: semiconductor band structure),
                       D42 (computational transport: full MC theory,
                       Geant4 internals), D45 (accelerator beam dynamics),
                       Part 7 §7.6 (charged-particle phenomena detail),
                       Part 7 §7.9 (IMRT/VMAT delivery), Part 7 §7.15.5
                       (FLASH phenomena), Part 8 §8.5 (MC commissioning),
                       Part 9 (protection formalism detail, shielding),
                       Part 10 (imaging reconstruction detail),
                       Part 11 (RBE uncertainty, FLASH-LQ validity,
                       track-structure validation)
UNRESOLVED RESEARCH QUESTIONS: FLASH mechanism (Level D — oxygen
                       depletion vs ROS vs immune hypotheses; LQ
                       dose-rate correction undefined); RBE model
                       discrepancy LEM vs MKM (~20–30% at Bragg peak);
                       LQ validity at SBRT dose per fraction and FLASH
                       dose rates; α/β tissue-specific values (Level B
                       population averages); robust optimization clinical
                       benefit (Level C); ultrasound tissue nonlinearity
                       parameters (Level C); BOLD neurovascular coupling
                       (Level C); photon-counting CT DQE realization
EXACT NEXT GENERATION TASK: Write PHYS-D40-Inst-07.md — Part 7A
                       (physical phenomena & mechanisms: radiation
                       production, transport, therapy — §§7.1–7.9 per
                       TOC_AND_ALLOCATION.md): X-ray tube physics
                       (thermionic emission, Bremsstrahlung spectrum,
                       characteristic lines, focal spot, heel effect,
                       filtration); linac physics (RF acceleration,
                       traveling/standing wave, bending magnets,
                       flattening filters, MLC, electron applicators);
                       other accelerators (betatron, microtron, cyclotron/
                       synchrotron radionuclide production); brachytherapy
                       source physics (Ra-226→Lu-177 lineage, encapsulation,
                       anisotropy, air-kerma strength S_K); external-beam
                       transport (PDD, TMR, off-axis profiles, wedges,
                       heterogeneity corrections); charged-particle
                       phenomena (Bragg curve, range-energy, RBE along
                       track, fragmentation tail, nuclear interactions);
                       radiobiology physical phenomena (fractionation,
                       dose-rate, oxygen, LET/RBE, repair kinetics,
                       repopulation); IGRT/SBRT/SRS phenomena (guidance
                       lag, motion management, dose gradients, radiosurgery
                       falloff); IMRT/VMAT/TomoTherapy phenomena (beam
                       modulation, leaf sequencing, arc/helical delivery,
                       QA complexity). Target ~6,000 words for 7A per TOC.
KNOWN ERRORS REQUIRING REVIEW: Molière E_s = 15.0 MeV coefficient
                       flagged Level B — verify against Highland 1960
                       original; X₀ water = 36.08 g cm⁻² flagged Level A
                       via ESTAR but verify edition; R_p/R_CSDA ratio
                       flagged Level B — energy- and medium-dependent;
                       pencil-beam/superposition/collapsed-cone accuracy
                       figures flagged Level B — commissioning-dependent;
                       TCP = exp(−N·S) flagged Level B — clonogen number
                       N is not directly measurable; NTCP model parameters
                       flagged Level B — wide confidence intervals;
                       LEM/MKM parameters flagged Level C — clinical
                       RBE uncertainty ~20–30%; ultrasound MI/TI
                       thresholds flagged Level B — conservative safety
                       indicators not physical predictions; ICRP 103 dose
                       limits flagged Level B — pending ICRP 140/149
                       review; FLASH citations B116–B121 verified
                       against bibliography gap-closure entries
```
