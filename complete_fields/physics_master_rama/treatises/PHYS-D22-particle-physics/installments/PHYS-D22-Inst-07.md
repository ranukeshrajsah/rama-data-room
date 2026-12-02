---
title: "PHYSICS DOMAIN 22 — PARTICLE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/installments/PHYS-D22-Inst-07.md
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
target_word_count: "6,400 (installment); 80,000 (treatise)"
actual_word_count: "8,472 (this installment; wc -w verified)"
completion_status: "IN PROGRESS — Installment 7 of 11 planned"
academic_level: "Graduate/research monograph; assumes Parts 4–7 of this treatise"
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
TARGET WORD COUNT:      6,400 (installment); 80,000 (treatise)
ACTUAL WORD COUNT:      8,472 (this installment; wc -w verified)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 11 planned
ACADEMIC LEVEL:         Graduate/research monograph; assumes Parts 4–7 of this treatise
                        (mathematical foundations, laws, frameworks, phenomenology)
PREREQUISITE KNOWLEDGE: QFT and gauge theory (PHYS-D21), special relativity (PHYS-D16),
                        statistical inference and detector methodology (PHYS-D41) at
                        survey level
PRIMARY SUBJECTS       Particle production and decay phenomenology, confinement and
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
KNOWN LIMITATIONS:      Installments 8–11 pending; all numerical measurements and
                        experimental-status claims are date-stamped to the 2026-11-24
                        cutoff; detector-performance figures and statistical-significance
                        claims carry Level B/C tags where the field is actively moving
NEXT INSTALLMENT:       PHYS-D22-Inst-08.md (Parts 9–10 — Applications and Technological
                        Implementations; Advanced and Specialized Topics)
```

**Installment:** 07 · **Part covered:** Part 8 — Experimental Foundations and Measurement (§§8.1–8.9 + synthesis §8.10) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7 with source classes per STANDARDS_ADDENDUM S2; citations use the numbered keys [D22-Bnn] of `plan/BIBLIOGRAPHY.md`. Detector-performance figures are quoted as representative design values with Level B tags; exact machine parameters are date-stamped to the 2026-11-24 cutoff and flagged where the field is moving.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

Parts 4–7 supplied the theory and phenomenology: amplitudes, cross sections, branching ratios, oscillation probabilities. Part 8 addresses the complementary question — how those predictions become measurements. Particle physics is unusual in that its experimental program is inseparable from its theory: the observables are statistical, the apparatus kilometer-scale, the "sample" a handful of rare events buried in billions of backgrounds, and the inference machinery a specialized branch of statistics developed almost entirely inside the field. This part treats the experimental stack in five layers. §8.1 covers the accelerators. §8.2–8.3 cover the interface quantities (luminosity, cross section, event rates) and the detector subsystems that turn energy deposits into reconstructed objects. §8.4 surveys the principal detectors. §8.5–8.6 treat analysis methodology and the statistical machinery (likelihoods, profile likelihoods, CLs, the look-elsewhere effect) that converts reconstructed events into published results. §8.7 gives detailed treatments of the landmark experiments whose methods became templates. §8.8 reviews the precision programs and §8.9 the specialized methods of neutrino detection. The machine physics itself is deferred to PHYS-D45 and detector instrumentation detail to PHYS-D41 [Level A; src: B33, B34, B48].

*Contents of this installment:* §8.1 accelerator types and interfaces; §8.2 luminosity, cross sections, and event rates; §8.3 detector subsystems — tracking, calorimetry, muons, magnets, trigger and data acquisition; §8.4 key detectors — ATLAS, CMS, LHCb, ALICE, LEP experiments, B factories, neutrino detectors, CDF/D0; §8.5 analysis methodology; §8.6 statistical foundations; §8.7 landmark experiments; §8.8 precision measurement programs; §8.9 neutrino detection methods.

## 8.1 Accelerator types and interfaces

### 8.1.1 Circular versus linear machines

Particle accelerators fall into two structural families. In a **synchrotron**, particles circulate in a fixed-radius ring while RF cavities restore the energy lost to synchrotron radiation and interactions; bending magnets keep the orbit fixed as the field ramps with momentum. The accessible energy is set by ring radius and magnet strength — the LHC's 27 km circumference with 8.3 T superconducting dipoles reaches 6.8 TeV per proton beam (design; Level A; src: B47, B48). For electrons and positrons the limitation differs: synchrotron radiation power scales as P ∝ E⁴/(m⁴R), so a circular e⁺e⁻ collider loses energy catastrophically. SLAC's linear accelerator avoided this, reaching ~50 GeV electrons and √s ≈ 100 GeV in fixed-target and collider modes [Level A; src: B19]. Circular e⁺e⁻ machines are therefore limited to lower energies — LEP reached √s ≈ 209 GeV at the price of enormous RF power [Level B; src: B34]; future projects (ILC, CLIC, FCC-ee) revisit the linear-versus-circular trade-off, deferred to PHYS-D45.

### 8.1.2 Fixed target versus collider mode

A fixed-target experiment directs a beam onto a stationary target; the center-of-mass energy is √s ≈ √(2m_targetE_beam), growing only as √E_beam. A collider brings two beams head-on, giving √s = 2E_beam for symmetric beams — an enormous kinematic gain. The price is that collider beams are diffuse and must be stored, whereas fixed-target beams can be intense and the target heavy, giving enormous luminosity at the cost of low √s. Both modes remain productive: fixed-target experiments produce the world's most intense secondary beams — mesons for flavor physics (NA62's K⁺ → π⁺νν̄ program, Level B; src: B47), neutrino beams (below), and rare-isotope beams — while colliders produce the high-√s parton–parton collisions of §7.7 [Level A; src: B33, B48].

### 8.1.3 Collider species and their physics

The four collider species each carry distinct advantages [Level A; src: B32, B34]. **pp** colliders (LHC, RHIC, future FCC-hh/SPPC) reach the highest √s and largest rates, but every initial state is a composite of partons, so cross sections must be convolved with PDFs (Inst-06 §7.7). **p̄p** colliders (SppS, Tevatron) offered cleaner events at lower energy because valence quark–antiquark annihilation dominated W/Z production; the Tevatron's √s = 1.96 TeV sufficed for top discovery (§8.7.3) but not the Higgs. **e⁺e⁻** colliders (LEP, SLC, B factories, future Higgs factories) have pointlike initial states, known beam energy, and clean events — the price is lower √s and synchrotron radiation. **ep** colliders (HERA, √s ≈ 318 GeV) probed deep inelastic scattering at the highest Q² before the LHC era (§7.2.5) [Level A; src: B19, B47]. Muon colliders — immune to synchrotron radiation because the muon mass is ~207 times the electron's — remain a frontier concept because of lifetime and beam-cooling challenges (flagged Level C/D; src: B48).

### 8.1.4 Neutrino beams as accelerator products

Accelerator neutrino beams are a secondary-product technology. High-energy protons strike a target producing pions and kaons; magnetic horns select the charge and focus the mesons into a decay tunnel where π⁺ → μ⁺ν_μ (and K⁺ → μ⁺ν_μ) produce a nearly pure ν_μ beam; absorbers stop the muons, which decay too slowly to contaminate the beam on the relevant baseline [Level A; src: B36, B48]. The resulting beam is a broadband spectrum peaked around a few GeV with a small ν_e contamination of order a percent — adequate for oscillation measurements with near and far detectors. Off-axis beams (T2K) sharpen the spectrum by exploiting the kinematic focusing of two-body pion decay: at an off-axis angle the neutrino energy becomes nearly independent of the parent pion energy [Level B; src: B36]. Beam design is PHYS-D45 territory; the flux uncertainty (typically 5–10% at the near detector, reduced by near-detector constraints) is one of the dominant systematic errors in oscillation analyses [Level B; src: B36].

## 8.2 Luminosity, cross sections, and event rates

### 8.2.1 The master relation N = σL

The expected number of events of a given process is the product of the cross section and the integrated luminosity,

> **N = σ · L**, with L = ∫ L_inst dt, so that [σ] = area and [L] = area⁻¹ [Level A; src: B33, B34].

The instantaneous luminosity of a collider depends on beam currents, bunch populations, and the transverse beam size at the interaction point; for Gaussian beams of identical size it scales as L_inst ∝ n_b N_b² f_rev/(4πσ_xσ_y) — the machine-design formula lives in PHYS-D45. For the physics user, luminosity is a measured quantity, not an assumption: collider experiments determine it continuously via beam-current monitors, van der Meer scans that translate the beams across each other to map the luminous region, and physics processes with precisely known cross sections used as "luminometers" [Level A; src: B34, B48]. The systematic uncertainty on luminosity is typically 1–2% at the LHC — small compared with theoretical cross-section uncertainties but non-negligible for precision measurements [Level B; src: B47].

### 8.2.2 Scale of the numbers

Collider luminosities span fifteen orders of magnitude. LEP reached instantaneous luminosities of order 10³¹ cm⁻²s⁻¹; the LHC design value is 10³⁴ cm⁻²s⁻¹, with the high-luminosity upgrade targeting roughly 5×10³⁴ cm⁻²s⁻¹ [Level A for design figures; Level B for achieved values — src: B34, B48]. Integrated luminosity is quoted in pb⁻¹ or fb⁻¹ (1 pb⁻¹ = 10³⁶ cm⁻², 1 fb⁻¹ = 10³⁹ cm⁻²); the LHC's Run-2 dataset corresponds to roughly 150 fb⁻¹ per experiment, and HL-LHC targets ~3 ab⁻¹ [Level B; src: B47 — flag: exact delivered luminosities evolve; verify at audit].

### 8.2.3 Worked example — top-quark event rates and pileup at the LHC

Consider top-quark pair production at √s = 13 TeV. The state-of-the-art prediction is σ(tt̄) ≈ 0.83 nb (NNLO QCD plus electroweak corrections; Level B; src: B47 — flag: value depends on PDF set and top-mass scheme). With L = 300 fb⁻¹ = 3×10⁴¹ cm⁻², the expected yield is

> **N = σL = (0.83×10⁻³³ cm²)(3×10⁴¹ cm⁻²) ≈ 2.5×10⁸ tt̄ pairs.**

The unit check is clean: cm² × cm⁻² = dimensionless. Even with a reconstruction efficiency of a few percent, this is an enormous sample — which is precisely why the top quark became a precision observable rather than a discovery target after 2012 [Level A; src: B24, B47]. For contrast, a hypothetical process with σ = 1 fb = 10⁻³⁹ cm² in the same dataset yields only N ≈ 30 events — the scale at which discovery statistics live. This is why cross sections are quoted in pb and fb at hadron colliders: the interesting frontier processes sit at fb scales against backgrounds of nb-to-μb scale [Level A; src: B33, B47].

The same luminosity controls the **pileup** environment. With n_b ≈ 2800 bunches crossing at f_cross ≈ 1/(25 ns) ≈ 4×10⁷ s⁻¹ per interaction region and an inelastic pp cross section σ_inel ≈ 78 mb ≈ 7.8×10⁻²⁶ cm² at 13 TeV [Level B; src: B47], the mean number of simultaneous inelastic interactions per bunch crossing is

> **μ = L_inst σ_inel / f_cross = (2×10³⁴ cm⁻²s⁻¹)(7.8×10⁻²⁶ cm²)/(3×10⁷ s⁻¹) ≈ 50.**

This is the pileup parameter of Inst-06 §7.7.3; the calculation shows it is not a free parameter but a derived quantity from machine and beam parameters. At μ ≈ 50 each recorded "event" contains dozens of additional soft pp interactions superimposed on the hard scatter — the dominant experimental challenge of the HL-LHC era [Level A; src: B34, B48].

### 8.2.4 Luminosity as a systematic

Because N = σL enters every rate measurement, luminosity uncertainty propagates directly into cross-section measurements. Dedicated luminosity detectors and calibration processes — elastic scattering at small angle for pp, Bhabha scattering e⁺e⁻ → e⁺e⁻ for lepton colliders — achieve sub-percent precision [Level A; src: B33, B48].

## 8.3 Detector subsystems

### 8.3.1 General-purpose architecture

Collider detectors are built as coaxial cylinders around the interaction point (IP), exploiting the approximate cylindrical symmetry of the collisions. Moving outward from the beam pipe, the canonical layers are [Level A; src: B33, B34, B48]:

1. **Vertex/tracking detectors** — silicon pixels and microstrips within a few centimeters of the beam, resolving secondary vertices from heavy-flavor decays and taus (§7.1.4).
2. **Inner tracking volume** — silicon strips and gaseous detectors extending to ~1 m radius, inside a solenoidal field of 1–4 T.
3. **Electromagnetic calorimeter** — dense, high-Z material (PbWO4 crystals at CMS, liquid-argon accordion at ATLAS) measuring electrons and photons with σ(E)/E ~ a/√E ⊕ b of order 1–3% at 100 GeV scale [Level B; src: B34].
4. **Hadronic calorimeter** — sampling calorimeters (steel/scintillator) with coarser resolution σ/E ~ 50–100%/√E, measuring jets and hadronic energy [Level B; src: B34].
5. **Superconducting magnet** — solenoid for momentum analysis; some experiments add air-core toroids for the muon system.
6. **Muon system** — the outermost layer, instrumented with gaseous detectors (drift tubes, cathode strip chambers, resistive-plate chambers); only muons and neutrinos penetrate the calorimeters, so a track reaching this layer is a muon by construction [Level A; src: B34].

### 8.3.2 Tracking and momentum measurement

Charged particles leave curved tracks in the solenoidal field; the transverse momentum follows from the curvature radius via the cyclotron relation in natural units,

> **p_T [GeV/c] = 0.3 · B[T] · R[m]** [Level A; src: B33, B34 — equation already catalogued in Part 4].

For a 1 m track in a 2 T field this gives p_T ≈ 0.6 GeV per meter of curvature radius; high-p_T tracks are nearly straight, so momentum resolution degrades roughly as δp_T/p_T² — the reason precision momentum measurements favor low-p_T regions or large-radius trackers [Level B; src: B34]. Silicon pixels give vertex resolution of tens of micrometers; silicon strips and gaseous detectors extend tracking to larger radii with progressively coarser resolution. The innermost layers are also the most radiation-damaged, receiving fluences of order 10¹⁵ 1-MeV-equivalent neutrons per cm² per year at the LHC — the reason tracker upgrades for the HL-LHC are among the largest ongoing engineering projects [Level B; src: B48]. Track reconstruction in high pileup requires pattern recognition assigning hits to the correct primary vertex, motivating particle-flow algorithms [Level B; src: B48].

### 8.3.3 Calorimetry

Calorimeters stop and measure particles that leave no usable track: electrons, photons, and the neutral components of jets. Electromagnetic showers develop over a radiation length X₀ (~0.5 cm in PbWO4, ~14 cm in liquid argon); hadronic showers over a nuclear interaction length λ_I (~20 cm in steel) [Level A; src: B34]. Energy resolution is parametrized as

> **σ(E)/E = a/√E ⊕ b ⊕ c/E**,

where the stochastic term a/√E dominates at high energy, the constant term b reflects non-uniformities and calibration, and the noise term c/E matters only at low energy [Level A; src: B33, B34 — equation catalogued in Part 4]. Homogeneous calorimeters (PbWO4 crystals at CMS, liquid argon at ATLAS) achieve σ(E)/E ~ 1–3% at 100 GeV scale; sampling calorimeters are cheaper and thicker but coarser [Level B; src: B34].

### 8.3.4 Muon systems, magnets, and the return flux

Muons are minimum-ionizing particles that penetrate the calorimeters, so the muon system is both a particle-identification device (a track with matching inner-detector and muon-chamber segments is a muon with high purity) and a precision momentum device [Level A; src: B34]. ATLAS uses air-core toroidal magnets around the muon chambers; CMS returns the solenoid flux through an iron yoke instrumented with muon detectors [Level B; src: B34]. The magnetic design — solenoid for the inner tracker, toroids or yoke-return for muons — exemplifies detector geometry encoding physics requirements: momentum measurement everywhere, minimal material in front of the EM calorimeter [Level B; src: B34].

### 8.3.5 Trigger and data acquisition

No collider detector can record everything. At the LHC the bunch-crossing rate is ~40 MHz (25 ns spacing) but the physics output rate writable to permanent storage is of order 1–10 kHz — a data-reduction factor of ~10⁴ [Level B; src: B34, B48]. The trigger is therefore a multi-stage filter. A **Level-1 (hardware) trigger** uses fast, coarse information — calorimeter trigger towers, muon-chamber coincidences — with a latency of a few microseconds to decide which crossings to read out. A **high-level trigger** running on commodity processors applies sophisticated reconstruction and selection, reducing the rate further before storage [Level A; src: B34, B48]. Trigger design is a physics choice disguised as engineering: every selection encodes an implicit model of which signals matter, and trigger inefficiencies are a systematic that must be measured (typically with prescaled data) for every analysis [Level B; src: B34].

*Figure 8.1 — schematic longitudinal section of a general-purpose collider detector (ATLAS/CMS-class).* The figure shows a quarter-section of a cylindrical detector centered on the interaction point. From the beam pipe outward: silicon pixel and strip tracker layers inside a solenoidal field (field lines drawn as concentric loops, labeled B ≈ 2–4 T); electromagnetic calorimeter (drawn as a dense cylindrical shell, labeled "EM calo, σ(E)/E ~ few %"); hadronic calorimeter shell; superconducting solenoid coil; return yoke; and the outermost muon spectrometer with drift-tube/cathode-strip chambers inside toroidal or yoke-return magnetic fields. An incoming high-p_T muon track is drawn as a curved line through all layers exiting as a nearly straight line through the muon system; a photon is shown showering in the EM calorimeter and stopping there; a jet is shown as a cone of hadronic showers in the HCAL. Labels indicate pseudorapidity coverage (|η| ≲ 2.5 inner, extended forward regions) and typical radial scales (~1 m tracker, ~4–7 m calorimeter, ~10–15 m muon system). Neutrinos and missing energy escape undetected. [Level A; schematic — src: B33, B34, B48]

## 8.4 Key detectors

### 8.4.1 ATLAS and CMS

The two general-purpose detectors at the LHC are among the largest scientific instruments ever built. ATLAS (~7,000 tonnes) pairs a 2 T central solenoid with air-core toroids and a liquid-argon EM calorimeter; CMS (~10⁴ tonnes, flag: exact figures vary by source) uses a ~4 T solenoid with a PbWO4 crystal EM calorimeter and an iron return yoke instrumented for muons [Level B; src: B34, B48]. Both cover |η| ≲ 2.5–3 for tracking and calorimetry with forward extensions, run at the 25 ns LHC bunch spacing, and recorded the Higgs discovery data of 2011–2012 at √s = 7–8 TeV [Level A; src: B25, B47]. Their complementary technologies provide an essential cross-check: every LHC discovery claim requires agreement between two independently designed detectors [Level A; src: B48].

### 8.4.2 LHCb

LHCb is a **forward** spectrometer covering 2 ≲ η ≲ 5, optimized not for hermeticity but for heavy-flavor physics: the b and c hadrons produced at the LHC are boosted forward in the lab frame [Level A; src: B34]. Its vertex locator (VELO) — silicon modules within millimeters of the beam — provides the resolution to resolve the ~450 μm mean decay length of B hadrons; ring-imaging Cherenkov detectors separate pions, kaons, and protons up to ~100 GeV/c [Level B; src: B34, B49]. LHCb collected the world's largest samples of B_s and B⁰ decays and produced the precision flavor program of §8.8.3 [Level A; src: B49].

### 8.4.3 ALICE

ALICE (A Large Ion Collider Experiment) is designed for heavy-ion collisions — Pb–Pb at √s_NN = 5.02 TeV — where the goal is not rare processes but the bulk properties of the quark–gluon plasma: it combines a large time-projection chamber, electromagnetic calorimetry, and a forward muon spectrometer to measure thousands of particles per event [Level B; src: B48]. Its pp and p–Pb programs provide essential reference data for heavy-ion observables [Level B; src: B34].

### 8.4.4 The LEP detectors

The four LEP experiments — ALEPH, DELPHI, L3, OPAL — were general-purpose e⁺e⁻ detectors at the Z pole and above (√s = 91–209 GeV), each recording on the order of 10⁷ Z decays (Level B; src: B34 — flag: exact per-experiment luminosities should be verified). Their combined electroweak precision program (§8.8.1) set the standard for global combinations of independent measurements [Level A; src: B60]. The SLC's SLD experiment contributed the most precise measurement of the left-right asymmetry using polarized electron beams [Level B; src: B60].

### 8.4.5 B factories

BaBar at SLAC (PEP-II) and Belle II at KEK (SuperKEKB) are asymmetric-energy e⁺e⁻ colliders tuned to the Υ(4S) resonance at √s = 10.58 GeV, producing B⁰B̄⁰ and B⁺B⁻ pairs with a boost that makes their decay vertices measurable [Level A; src: B34, B49]. BaBar collected ~430 fb⁻¹; Belle II targets ~50 ab⁻¹ — two orders of magnitude more — with an upgraded detector including a new pixel vertex detector [Level B; src: B49, B48]. The B-factory program established CP violation in the B system (the 2001 BaBar/Belle sin(2β) measurements) and continues as the precision frontier for CKM physics [Level A; src: B49].

### 8.4.6 Neutrino detectors

Neutrino detectors are not collider detectors; they are massive, underground targets optimized for the tiny neutrino cross section (§8.9). The principal examples are Super-Kamiokande (50 kt water Cherenkov, 22.5 kt fiducial), SNO (1 kt heavy water), KamLAND (1 kt liquid scintillator), Daya Bay (Gd-doped liquid scintillator in near/far halls), IceCube (1 km³ of Antarctic ice), and the long-baseline trackers MINOS and NOvA [Level A; src: B26, B36, B48].

### 8.4.7 CDF and D0

The two detectors at Fermilab's Tevatron collider (p̄p at √s = 1.96 TeV, 1985–2011) combined general-purpose coverage with specialized b-physics triggers; they discovered the top quark in 1995 (§8.7.3) and produced the definitive Tevatron W-mass combination [Level A; src: B24, B34].

## 8.5 Analysis methodology

The path from raw detector data to a published measurement is a fixed pipeline [Level A; src: B33, B48]:

### 8.5.1 Object reconstruction and identification

Raw electronic signals are clustered into physics objects — tracks, electrons, photons, muons, jets, missing transverse energy — by reconstruction algorithms that run inside the high-level trigger and again offline. Particle identification combines several handles: dE/dx in the tracker, transition radiation, time-of-flight, Cherenkov angles in RICH or DIRC devices, and calorimeter shower shapes; the combined likelihood separates e/μ/π/K/p over the relevant momentum ranges [Level B; src: B34]. Misidentification probabilities are measured from control samples (e.g., pions from K⁰_S → π⁺π⁻ decays) and enter every analysis as a systematic [Level B; src: B49].

### 8.5.2 Event selection

Analyses define signal regions by selection requirements — kinematic cuts, particle-identification criteria, multivariate discriminants (boosted decision trees, neural networks) trained on simulated signal and background — and control regions used to validate the background model. Two methodological rules are near-universal: avoid optimizing selection on the signal region itself (the optimizer's curse), and keep the selection stable under reasonable variations, quantifying the resulting systematic [Level B; src: B33, B48].

### 8.5.3 Background estimation

Backgrounds fall into two classes. **Irreducible** backgrounds share the signal's final state and can only be separated statistically (e.g., continuum γγ production under Higgs → γγ) and are estimated from Monte Carlo simulation normalized to control regions. **Reducible** backgrounds arise from misidentified or incompletely reconstructed objects and are estimated data-drivenly whenever possible: sideband fits in invariant mass, the ABCD method in two uncorrelated discriminating variables, matrix methods for fake-lepton rates, tag-and-probe for lepton efficiencies [Level A; src: B33, B48].

### 8.5.4 Unfolding and detector corrections

Measured distributions are distorted by acceptance, efficiency, and resolution. The standard correction is **unfolding**: the measured distribution is a convolution of the true distribution with a response matrix R (estimated from simulation), and iterative or regularized inversion recovers the truth-level spectrum [Level A; src: B33, B48]. Unfolding is an ill-posed inverse problem — noise amplifies under inversion — so regularization (iterative Bayesian unfolding, Tikhonov) and careful binning are required; unfolded results are often quoted with their response matrices for reinterpretation [Level B; src: B48]. For many precision observables — cross sections as functions of kinematic variables, differential distributions — unfolding is the final step before comparison with theory [Level A; src: B33].

### 8.5.5 Systematic uncertainties

Systematics are uncertainties not reducible by more data: detector calibration, luminosity, theory (PDFs, scale choices, parton shower), background modeling, pileup modeling. The modern treatment is the nuisance-parameter formalism: every systematic is a parameter θ_k with a constraint term (Gaussian or Poisson) in the likelihood, profiled along with the physics parameters (§8.6) [Level A; src: B33, B48]. Correlations matter enormously in combinations — the same luminosity calibration affects all ATLAS cross-section measurements coherently, so combinations must track which systematics are shared [Level B; src: B60].

### 8.5.6 Blind analysis and result validation

Blind analysis — hiding the signal region until the analysis procedure is frozen — protects against experimenter bias; it is standard for searches and was used in the Higgs program [Level A; src: B25, B48]. Results are further validated on control regions and independent data subsamples, by comparing the two LHC experiments, and by the practice of "opening the box" only after all selection criteria and systematic procedures are documented [Level B; src: B48]. These procedural safeguards are the mechanism by which a 5σ claim earns trust [Level A; src: B33].

## 8.6 Statistical foundations

### 8.6.1 Counting statistics and the significance scale

Rare-process analyses reduce, at bottom, to Poisson counting. For an expected background b and signal s, the observed count n fluctuates as P(n|s+b) = (s+b)ⁿe^{−(s+b)}/n! [Level A; src: B33, B34]. The discovery significance is the probability, under the background-only hypothesis, of observing n or more events — the p-value — converted to a Gaussian-equivalent Z = Φ⁻¹(1−p). The canonical thresholds are Z = 3σ (p ≈ 1.3×10⁻³) for evidence and Z = 5σ (p ≈ 2.9×10⁻⁷) for observation [Level A; src: B33].

### 8.6.2 Likelihood construction and the profile likelihood

Real analyses are not single-bin counting experiments; they fit binned or unbinned distributions with signal-plus-background templates. The likelihood is

> **L(μ, θ) = Π_i P(n_i | μ s_i(θ) + b_i(θ)) × Π_k G(θ_k)**,

the product of Poisson terms over bins i and Gaussian constraint terms over nuisance parameters θ_k encoding systematic uncertainties [Level A; src: B33, B48]. The signal strength μ scales the predicted signal (μ = 0 background-only, μ = 1 the SM prediction — the Higgs measurements were quoted as measurements of μ). Inference uses the profile likelihood ratio

> **q_μ = −2 ln [L(μ, θ̂̂_μ)/L(μ̂, θ̂)]**,

where θ̂̂_μ is the conditional maximum-likelihood estimate of the nuisances at fixed μ [Level A; src: B33, B48]. The **Asimov dataset** — the expected data under a hypothesized μ — provides analytic approximations for expected significance and limits [Level B; src: B33].

### 8.6.3 Exclusion limits and the CLs criterion

For setting upper limits on a signal strength, the naive construction — exclude μ when the p-value under the s+b hypothesis is below 0.05 — suffers from the well-known problem that limits strengthen when the experiment is *less* sensitive (downward fluctuations of background get interpreted as absence of signal). The **CLs method** instead forms the ratio

> **CLs = CL_{s+b}/CL_b = P(q ≥ q_obs | s+b)/P(q ≥ q_obs | b)**,

and excludes the hypothesized μ when CLs < 0.05 [Level A; src: B33, B48]. The denominator CL_b normalizes by the background-only probability, making the criterion conservative. CLs has been the workhorse of LHC BSM searches since ~2000; alternatives (Feldman–Cousins, hybrid Bayesian-frequentist) exist but CLs remains dominant for its coverage properties in the low-statistics regime typical of searches [Level B; src: B48].

### 8.6.4 Bayesian versus frequentist inference

Bayesian inference replaces the likelihood-ratio machinery with a posterior: p(μ|data) ∝ L(data|μ) π(μ), requiring a prior π(μ) and marginalization over nuisances. Bayesian methods are natural for combining heterogeneous information and for parameters with physical boundaries, and they dominate in some communities (cosmology, astrophysics) [Level A; src: B33]. The costs are the dependence on prior choice — especially for parameters where "no signal" is a plausible point — and the difficulty of guaranteeing exact coverage. Modern HEP practice is predominantly frequentist (profile likelihood, CLs) for discovery and exclusion claims, with Bayesian methods used for parameter estimation [Level B; src: B48]. The two frameworks agree in the large-sample limit; they diverge precisely in the low-statistics regime where discovery claims live — the choice is part of the scientific claim, not a technicality [Level B; src: B33].

### 8.6.5 The look-elsewhere effect

When a search scans many channels — invariant-mass windows, multiple decay modes, many bins, many signal hypotheses — the probability of a statistical fluctuation somewhere in the scan is far larger than the local p-value suggests. The **look-elsewhere effect** (or trials factor) inflates p-values: a 4σ local excess can correspond to a ~2–3σ global significance after accounting for the effective number of independent trials [Level A; src: B33, B48]. The correction is computed by generating pseudo-experiments under the background-only hypothesis and finding the fraction whose *maximum* test statistic anywhere in the search region exceeds the observed value [Level B; src: B48]. This effect materially shaped the Higgs narrative: the 2012 excesses were local significances of order 4–5σ in individual channels that combined to the observed 5σ — and conversely, many later excesses weakened or vanished under global correction [Level B; src: B25, B49].

### 8.6.6 Worked example — significance and CLs for an illustrative counting experiment

Suppose a hypothetical search expects b = 50 background events and a signal hypothesis s = 30. The naive counting significance s/√b = 30/√50 ≈ 4.24σ overstates the case because it ignores the signal's own Poisson fluctuation. The Asimov-formula significance,

> **Z_A = √{2[(s+b) ln(1 + s/b) − s]} = √{2[80 ln(1.6) − 30]} = √{2[37.6 − 30]} ≈ 3.9σ**,

gives the more honest figure — the difference between 4.24σ and 3.9σ is exactly the kind of correction that matters at the 3–5σ boundary [Level B; src: B33]. For an exclusion test, take an observed count n = 3 with expected background b = 4.2, testing s = 5. Then CL_b = P(N ≤ 3 | μ = 4.2) ≈ 0.40 and CL_{s+b} = P(N ≤ 3 | μ = 9.2) ≈ 0.018, so CLs ≈ 0.046 < 0.05 and s = 5 is excluded at 95% CLs — a downward fluctuation excludes the signal *because* CLs penalizes the background-only probability appropriately [Level A for the method; Level C for these illustrative numbers — src: B33, B48]. The unit check is trivial (probabilities are dimensionless), but the logic — ratio of tail probabilities under two hypotheses — is the heart of HEP limit-setting.

## 8.7 Landmark experiments

### 8.7.1 SLAC–MIT deep inelastic scattering (1968–1970)

The experiment that revealed pointlike constituents inside the proton was a fixed-target experiment, not a collider: the SLAC 20 GeV electron beam scattered off liquid-hydrogen and deuterium targets in the SLAC-MIT spectrometers, measuring the scattered electron's energy and angle [Level A; src: B19]. The crucial observation was **Bjorken scaling** — the structure functions F₂(x, Q²) depended on the dimensionless Bjorken x but not on Q² — over Q² ~ 1–20 GeV², exactly as predicted if the proton contained pointlike constituents [Level A; src: B18, B19]. The cross-section levels were themselves diagnostic: they required spin-1/2 constituents carrying fractions of the proton's momentum, and the Callan–Gross relation F₂ = 2xF₁ confirmed spin-1/2 over spin-0 partons [Level A; src: B32].

### 8.7.2 UA1/UA2 and the W/Z discovery (1983)

The CERN SppS collider (p̄p at √s = 546 GeV, later 630 GeV) was the first hadron collider to reach electroweak-scale energies. The UA1 and UA2 detectors combined tracking, calorimetry, and muon identification in general-purpose geometries [Level A; src: B23, B34]. The W signature was striking: an isolated high-p_T lepton plus large missing transverse energy from the undetected neutrino — exactly the topology predicted by the V−A charged current. The 1983 UA1 paper reported a handful of candidate events in each channel, and by the end of the run the W mass was established at ~80–82 GeV; the Z appeared as a peak in the dilepton invariant-mass spectrum near ~91 GeV [Level B for event counts and masses; src: B23].

### 8.7.3 CDF/D0 and the top quark (1995)

The Tevatron's top discovery combined two complementary channels: the dilepton channel (t t̄ → W⁺b W⁻b̄ → ℓ⁺ν b ℓ⁻ν̄ b̄, extremely clean but rare) and the lepton+jets channel (one W → ℓν, the other W → qq̄, giving a high-statistics sample with a hadronic W mass peak plus b-tags) [Level A; src: B24]. The initial CDF evidence used ~20 pb⁻¹ at √s = 1.8 TeV; the 1995 papers reported masses around 175–180 GeV based on tens of candidate events across channels, with the combined CDF+D0 result establishing top at >5σ [Level B for exact event counts; src: B24].

### 8.7.4 ATLAS/CMS and the Higgs boson (2012)

The Higgs discovery is the modern template for collider discovery methodology. By July 2012 the LHC had delivered ~5 fb⁻¹ at √s = 7 TeV and ~20 fb⁻¹ at 8 TeV per experiment. The sensitivity came from two channels: H → γγ, where the EM calorimeter's ~1–2 GeV mass resolution produced a narrow peak over a smooth continuum, and H → ZZ* → 4ℓ, where the four-lepton invariant mass gave an essentially background-free signature [Level A; src: B25]. The individual channel significances were local excesses of order 4–5σ (ATLAS ~4.5σ in γγ; CMS ~4.9σ local); the joint observation crossed 5σ when channels and experiments were combined [Level B for exact significances; src: B25]. The analysis followed the blind-analysis protocol of §8.5.6, and the mass measurement (~125 GeV) was consistent across channels and experiments — the cross-channel consistency that a statistical fluctuation cannot fake [Level A; src: B25].

### 8.7.5 Super-Kamiokande and atmospheric neutrino oscillations (1998)

The Super-K detector — 50 kt of ultra-pure water viewed by ~11,000 photomultiplier tubes, 1,000 m underground in the Kamioka mine — detects neutrinos by the Cherenkov light of the charged leptons they produce [Level A; src: B26, B48]. Atmospheric neutrinos are produced by cosmic-ray interactions and arrive from all directions; upward-going neutrinos traverse ~13,000 km of Earth while downward-going ones travel only ~20 km. The 1998 result showed a strong zenith-angle dependence in the μ-like to e-like event ratio — upward-going ν_μ depleted relative to ν_e — with a significance of several σ, and the L/E dependence of the deficit matched the oscillation hypothesis [Level B for exact significances; src: B26]. This was the first clean demonstration that neutrinos oscillate and therefore have mass [Level A; src: B26, B36].

### 8.7.6 SNO and the solar neutrino solution (2001–2002)

The Sudbury Neutrino Observatory used 1 kt of heavy water (D₂O) — uniquely sensitive to all three neutrino flavors — surrounded by light water and an array of PMTs, 2,000 m underground in a Canadian mine [Level A; src: B26]. Its decisive measurement separated three channels: charged-current ν_e + d → p + p + e⁻ (ν_e only), neutral-current ν_x + d → p + n + ν_x (all flavors), and elastic scattering (ν_e enhanced). The 2002 result showed the CC rate measuring only the ν_e component while the NC rate measured the total flux — the total matched solar-model predictions while the ν_e component was suppressed by ~2/3, directly demonstrating flavor transformation en route to Earth and solving the solar neutrino problem (Homestake's deficit, §8.9.2) without new solar physics [Level A; src: B26]. Day-night and spectral measurements then probed the MSW matter effect with precision [Level B; src: B26, B36].

### 8.7.7 KamLAND and reactor antineutrino disappearance (2002)

KamLAND (1 kt liquid scintillator at the former Kamiokande site) detected reactor antineutrinos from ~50 Japanese power reactors at baselines of ~80–800 km [Level A; src: B26]. Its 2002 first result observed ~54% of the expected ν̄_e flux — a ~4σ deficit — and the spectral distortion matched the LMA oscillation solution that also explained the solar data, decisively confirming that the solar and reactor anomalies were the same physics [Level B for exact numbers; src: B26].

## 8.8 Precision measurement programs

### 8.8.1 The LEP Z-pole program

LEP's greatest contribution was not discovery but precision. By sitting on the Z resonance (√s ≈ M_Z = 91.1876 GeV) and scanning the lineshape, the four experiments measured the Z mass, total width, and partial widths with precisions of order MeV — extracting sin²θ_W, the number of light neutrino species (N_ν = 2.984 ± 0.008 from the invisible width), and quark couplings [Level A; src: B60]. The electroweak fits combined LEP data with SLC, Tevatron, and later LHC inputs to constrain the Higgs mass *before* its discovery — the fit favored m_H ≲ 200 GeV, consistent with the eventual 125 GeV [Level A; src: B60].

### 8.8.2 The W-mass program

The W mass is measured from the kinematics of its decay products: at hadron colliders from the transverse mass m_T = √{2p_T^ℓ p_T^miss(1−cosΔφ)} of the lepton+neutrino system, and at e⁺e⁻ colliders from threshold scans and direct reconstruction. The Tevatron combination gave m_W = 80.385 ± 0.015 GeV [Level B; src: B47]; a 2022 CDF reanalysis reported 80.4335 ± 0.0094 GeV — a ~7σ tension with the SM fit that remains unresolved and actively debated at the cutoff [Level C; src: B47 — flag: verify current status].

### 8.8.3 The LHCb flavor program

LHCb's precision program measures CKM parameters, rare decays, and CP asymmetries in B and D mesons at statistics exceeding the B factories by an order of magnitude [Level A; src: B49]. Highlights: the first observation of B_s → μ⁺μ⁻ (combined LHCb+CMS branching ratio ≈ 3.1×10⁻⁹ vs SM prediction ≈ 3.7×10⁻⁹, Level B; src: B49, B47); precision measurements of sin(2β_s) in B_s → J/ψφ; the γ angle from B± → DK±; and the lepton-flavor-universality ratios R_K and R_K* — which in 2014–2021 showed ~2.5–3σ tensions with the SM but by the 2022–2024 updates are consistent with lepton universality within ~1σ [Level C; src: B49 — flag: the anomaly status has evolved; verify latest LHCb results].

### 8.8.4 Muon g−2

The anomalous magnetic moment a_μ = (g−2)/2 is the most precisely measured and most stringently tested quantity in particle physics. The BNL E821 experiment (1997–2001) measured a_μ to 0.5 ppm; the Fermilab E989 experiment (2018–2023) confirmed the result with a different apparatus, and the combined experimental average disagrees with the SM prediction by a significance of order 4–5σ depending on the treatment of hadronic vacuum polarization [Level C; src: B47 — flag: the theory side is contested; lattice-QCD calculations of the hadronic vacuum polarization have reduced the tension substantially since 2021, and the final significance is actively debated].

### 8.8.5 Rare-decay frontier

Fixed-target and collider experiments probe flavor-changing neutral currents at the 10⁻¹⁰ branching-ratio level: NA62's K⁺ → π⁺νν̄ measurement (Inst-06 §7.5.2), KOTO's K_L → π⁰νν̄ search, and the LHCb rare-decay program collectively test the CKM paradigm at its quantum-loop level [Level B; src: B47, B49]. These measurements are statistics-limited and will remain so until the next generation of high-intensity facilities [Level B; src: B48].

## 8.9 Neutrino detection methods

### 8.9.1 Why neutrino detection is different

Neutrinos interact only via the weak interaction, with cross sections of order σ ≈ 0.7×10⁻³⁸ cm² × (E_ν/GeV) per nucleon — twenty orders of magnitude below typical strong-interaction cross sections [Level A; src: B36]. A 1 GeV neutrino has a mean free path of order 10⁹ cm ≈ 10⁴ km of water-equivalent, so even a cubic-kilometer detector captures only a tiny fraction of the flux. Every neutrino experiment is therefore a numbers game: maximize target mass, minimize backgrounds (depth underground or under ice), and detect the *products* of the interaction rather than the neutrino itself [Level A; src: B36, B48]. The neutrino flavor is identified by the flavor of the charged lepton produced in the charged-current interaction — e-like, μ-like, or τ-like events — while neutral-current events are flavor-blind [Level A; src: B36].

### 8.9.2 Radiochemical detection: Homestake, GALLEX, SAGE

The radiochemical method detects neutrinos by the *rate* of a flavor-specific nuclear transmutation, not by event-by-event topology. Ray Davis's Homestake experiment (1968–1994) used 615 tonnes of tetrachloroethylene (C₂Cl₄); solar neutrinos converted ³⁷Cl → ³⁷Ar via ν_e + ³⁷Cl → e⁻ + ³⁷Ar with threshold 0.814 MeV, and the argon atoms were extracted and counted by their radioactive decay [Level A; src: B26]. The measured capture rate (~2.5 SNU, where 1 SNU = 10⁻³⁶ captures per atom per second) was about one-third of the solar-model prediction — the solar neutrino problem that SNO eventually solved (§8.7.6) [Level A; src: B26]. GALLEX and SAGE used ~30 tonnes of gallium (ν_e + ⁷¹Ga → e⁻ + ⁷¹Ge, threshold 0.233 MeV) with similar counting [Level B; src: B26]. The method's virtue is its simplicity and flavor specificity; its vice is that it measures only an integral rate, with no spectral or directional information [Level A; src: B36].

### 8.9.3 Water Cherenkov: Kamiokande and Super-Kamiokande

Water Cherenkov detectors observe the Cherenkov cone of relativistic charged leptons produced by neutrino interactions in ultra-pure water [Level A; src: B26, B36]. Super-K's 50 kt tank with ~11,000 inward-facing PMTs achieves ~40% photocathode coverage and reconstructs the lepton's direction and energy from the timing and pattern of hit PMTs [Level B; src: B48]. Particle identification is by ring topology: electrons produce fuzzy, showering rings while muons produce sharp, minimum-ionizing rings — the e-like/μ-like separation that made the atmospheric-oscillation measurement possible (§8.7.5).

### 8.9.4 Heavy water: SNO

SNO's use of D₂O exploited the fact that deuterium offers three distinct interaction channels (§8.7.6): charged-current on deuterium (ν_e only), neutral-current (all flavors), and elastic scattering (ν_e-dominated). Measuring the *total* neutrino flux independently of flavor was the decisive ingredient that proved solar neutrinos change flavor rather than disappear [Level A; src: B26]. The neutral-current measurement — neutrons captured on salt or ³He counters — is the technical heart of the method [Level B; src: B34].

### 8.9.5 Liquid scintillator: KamLAND, Daya Bay, JUNO

Liquid-scintillator detectors detect scintillation light from charged particles produced in neutrino interactions, offering lower energy thresholds (~MeV) and better energy resolution than water Cherenkov for reactor neutrinos [Level A; src: B36, B48]. KamLAND's 1 kt scintillator measured reactor ν̄_e disappearance via the positron from inverse beta decay ν̄_e + p → e⁺ + n, with the delayed 2.2 MeV neutron-capture γ providing a powerful coincidence tag [Level A; src: B26]. Daya Bay used eight ~20-tonne gadolinium-doped scintillator detectors in near and far underground halls to measure θ₁₃ with sub-percent precision via relative rates — the near/far ratio cancelling flux and detector systematics [Level A; src: B26]. JUNO (20 kt, under construction) will resolve the neutrino mass ordering via precision reactor-antineutrino spectroscopy [Level B; src: B48].

### 8.9.6 Tracking calorimeters and liquid argon: MINOS, NOvA, DUNE, MicroBooNE

Long-baseline accelerator experiments need both flavor identification and energy reconstruction over hundreds of kilometers. MINOS and NOvA used magnetized steel-scintillator and PVC-cell detectors respectively to measure ν_μ disappearance and ν_e appearance [Level A; src: B26, B36]. The next generation — DUNE (Deep Underground Neutrino Experiment) — will use 70 kt of liquid argon in four modules at the Sanford Underground Research Facility, 1,300 km from Fermilab, with a near detector complex; liquid argon time-projection chambers provide mm-scale tracking and calorimetry in a single medium [Level B; src: B48]. MicroBooNE, ICARUS, and SBND at Fermilab investigate the sterile-neutrino anomalies with the same technology [Level C; src: B48 — flag: sterile-neutrino status remains contested].

### 8.9.7 Double-beta decay searches

If neutrinos are Majorana particles, the neutrinoless double-beta decay (0νββ) — (A,Z) → (A,Z+2) + 2e⁻ with no neutrinos emitted — would demonstrate lepton-number violation and reveal the neutrino mass scale [Level B; src: B36, B44]. Experiments search for a monoenergetic electron-sum peak at the Q-value in candidate isotopes (⁷⁶Ge for GERDA/LEGEND, ¹³⁰Te for CUORE, ¹³⁶Xe for nEXO) [Level A; src: B48]. Current half-life limits are of order 10²⁶ years — exceeding the age of the universe by ten orders of magnitude — with effective-mass limits approaching the inverted-ordering region; no confirmed signal exists at the cutoff [Level B; src: B47 — flag: exact limits evolve; verify latest results].

### 8.9.8 Worked example — neutrino interaction rates

The event-rate estimate illustrates why neutrino detectors are massive. For a 1 GeV neutrino, σ_CC ≈ 0.7×10⁻³⁸ cm² per nucleon [Level B; src: B36]. Super-K's 22.5 kt fiducial water mass contains N_nucleons ≈ (22.5e9/18) × 6.02e23 × 10 ≈ 7.5×10³⁴ nucleons (water has 10 nucleons per molecule). For a flux Φ = 10⁻² cm⁻²s⁻¹ (typical atmospheric ν_μ flux at ~1 GeV integrated over the relevant solid angle — flag: order-of-magnitude), the rate is R = Φ σ N ≈ (10⁻²)(0.7×10⁻³⁸)(7.5×10³⁴) ≈ 5×10⁻⁶ s⁻¹ ≈ 0.4 events/day — the right order of magnitude for the atmospheric-neutrino sample [Level C; src: B36, B26]. The unit check: cm⁻²s⁻¹ × cm² × dimensionless = s⁻¹. This is why solar neutrinos (flux ~6×10¹⁰ cm⁻²s⁻¹ at Earth but only ~10 MeV energies with σ ~ 10⁻⁴⁴ cm²) give ~10 events/day in Super-K while atmospheric neutrinos at GeV energies give comparable rates — the flux–cross-section product, not either alone, sets the rate [Level B; src: B36].

## 8.10 Synthesis: measurement as the discipline's immune system

Part 8 has traced the full experimental stack from accelerator to published number. The key structural insight is that particle physics measurement is a *pipeline of controlled approximations*: the machine produces a calculable flux of collisions (§8.1–8.2), the detector converts trajectories and energy deposits into reconstructed objects with quantifiable resolution and efficiency (§8.3–8.4), the analysis methodology controls bias through blind procedures and data-driven background estimates (§8.5), and the statistical framework converts counts into claims with calibrated significance (§8.6). Each stage contributes systematic uncertainty that is tracked, propagated, and published alongside the result — the reader of a particle-physics paper receives not just a number but a complete error budget and a reproducible methodology [Level A; src: B33, B48]. The landmark experiments of §8.7 and the precision programs of §8.8 show this pipeline operating at its limits, and the methodology is as much a part of the discovery as the detector: the Higgs was found not by a bigger machine but by a blind analysis of two decay channels whose combined significance crossed 5σ — meaningful precisely because the look-elsewhere effect, the profile likelihood, and the CLs criterion were all applied correctly [Level A; src: B25, B33]. Parts 9–15 turn from how we measure to what we do with it [Level A; src: B48].

## 8.11 Section-level continuity notes

Carried-over audit flags from Installments 02–06 remain open. New flags introduced this installment:

1. The pileup worked example (§8.2.3) computes μ ≈ 50 from nominal LHC parameters; this resolves Inst-06 flag (i) in direction but the exact value depends on fill pattern and running conditions — flagged for audit.
2. The tt̄ cross-section value (§8.2.3) is approximate NNLO; verify against current PDF sets.
3. LEP per-experiment Z-event counts (§8.4.4) are order-of-magnitude; exact integrated luminosities should be verified.
4. The CDF W-mass value (§8.8.2) reflects the 2022 reanalysis; the tension status is actively evolving — flagged Level C/D.
5. The g−2 significance (§8.8.4) depends on the HVP treatment; lattice vs dispersion discrepancy is unresolved at cutoff — flagged Level C/D.
6. Neutrino cross-section and event-rate numbers (§8.9.1, §8.9.8) are order-of-magnitude estimates — flagged Level C.
7. The LHCb anomaly status (§8.8.3) reflects the 2022–2024 updates; verify latest results.
8. The Super-K PMT count (§8.9.3) is approximate (~11,000); verify exact figure.
9. The Daya Bay detector mass (§8.9.5) is ~20 t per AD; verify exact.
10. The double-beta-decay half-life limits (§8.9.7) are order-of-magnitude; verify latest GERDA/LEGEND/CUORE/nEXO results.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT:                PHYS-D22 Particle Physics
INSTALLMENT:             PHYS-D22-Inst-07.md
DATE:                    2026-11-24
PARTS/CHAPTERS COVERED:  Part 8 — Experimental Foundations and Measurement (§§8.1–8.9 + synthesis §8.10)
SECTION RANGE:           §8.1 accelerators; §8.2 luminosity/rates; §8.3 detector subsystems;
                          §8.4 key detectors; §8.5 analysis methodology; §8.6 statistics;
                          §8.7 landmark experiments; §8.8 precision programs; §8.9 neutrino detection
NEXT SECTION TO WRITE:   Part 9 Applications & Part 10 Advanced Topics (§§9.1–9.7, §§10.1–10.12)
CURRENT PART:            8 (complete, §§8.1–8.9 + synthesis §8.10)
CURRENT CHAPTER:         Ch. 8 (Part 8 complete)
COMPLETED SECTIONS:      Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.11);
                         Part 4 (§§4.1–4.12); Part 5 (§§5.1–5.7); Part 6 (§§6.1–6.9);
                         Part 7 (§§7.1–7.8); Part 8 (§§8.1–8.9)
SECTIONS IN PROGRESS:    none
REMAINING SECTIONS:      Parts 9–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT:  ACTUAL: 8,472 words this installment (wc -w verified);
                         cumulative 53,627 words (prior 45,155 + this installment)
SOURCES CONSULTED:       B9, B18–B20, B23–B27, B30–B37, B44, B47–B50, B52, B53, B59, B60, B65
EQUATIONS DOCUMENTED:    N = σL; L_inst ∝ n_b N_b² f_rev/(4πσ_xσ_y); μ = Lσ_inel/f_cross;
                         p_T[GeV/c] = 0.3 B[T] R[m]; σ(E)/E = a/√E ⊕ b ⊕ c/E;
                         Poisson P(n|μ) = μⁿe⁻μ/n!; profile likelihood q_μ = −2 ln λ(μ);
                         CLs = CL_{s+b}/CL_b; Z_A = √{2[(s+b)ln(1+s/μ) − s]};
                         neutrino rate R = ΦσN; fixed-target √s ≈ √(2mE_beam)
WORKED EXAMPLES:         (a) LHC event rates: σ(tt̄) ≈ 0.83 nb × 300 fb⁻¹ → ~2.5×10⁸ tt̄ pairs;
                         pileup μ = Lσ_inel/f_cross ≈ 50 — unit checks cm²·cm⁻², cm⁻²s⁻¹·cm²/s
                         (b) Significance/CLs: s=30,b=50 → Z_A ≈ 3.9σ; n=3,b=4.2,s=5 → CLs ≈ 0.046
                         (c) Neutrino rate: ΦσN ≈ 0.4 events/day in Super-K — unit check s⁻¹
IMPORTANT CONCEPTS ESTABLISHED: accelerator types (synchrotron/linac, fixed-target/collider,
                         pp/p̄p/e⁺e⁻/ep/μ⁺μ⁻); neutrino beams from meson decay; luminosity as measured
                         quantity; N = σL; pileup parameter; detector layer architecture
                         (tracking/calorimetry/muon/magnet); silicon vertexing; EM vs hadronic
                         calorimetry; trigger/DAQ two-stage filtering; object reconstruction
                         and PID; event selection and MVA; background estimation (MC vs
                         data-driven ABCD/matrix methods); unfolding; systematic uncertainties
                         and nuisance parameters; blind analysis; Poisson counting; profile
                         likelihood; CLs exclusion; Bayesian vs frequentist; look-elsewhere
                         effect; landmark experiment methodologies (DIS scaling, UA1 W,
                         CDF top, ATLAS/CMS Higgs, Super-K, SNO, KamLAND); LEP Z-pole precision;
                         W-mass program; LHCb flavor; muon g−2; radiochemical/Cherenkov/
                         scintillator/heavy-water/argon-TPC neutrino detection; 0νββ searches
CROSS-REFERENCES CREATED: PHYS-D45 (accelerator machine physics — deferred), PHYS-D41
                         (detector instrumentation detail — deferred), PHYS-D23 (nuclear
                         matrix elements for 0νββ), PHYS-D48 (dark matter direct detection
                         shares low-background techniques), PHYS-D31–D34 (astroparticle
                         neutrino sources)
UNRESOLVED RESEARCH QUESTIONS: none blocking; Part 9 (Applications) + Part 10 (Advanced
                         Topics) assigned to Inst-08 per ~10,400-word combined allocation
KNOWN ERRORS REQUIRING REVIEW: carried-over flags remain open for audit:
                         (a) Inst-02 oscillation worked example two-flavor approx & 1.27
                         coefficient vs NuFIT central values; (b) Inst-02 eightfold-way
                         octet figure removed during trimming — candidate errata (B65 now
                         available); (c) PMNS angles — updated to NuFIT-6.0 values in
                         Inst-06 (θ12≈33.7°, θ13≈8.56°, δCP≈212° NO); (d) muon-decay
                         radiative-correction coefficient — B61/B62 available for
                         δ_μ = −4.1995×10⁻³; (e) W-mass worked example scheme/value —
                         B60 available for sin²θ_W scheme definitions; (f) H→bb̄
                         partial-width coefficient residual (§7.4.4 Inst-06); (g) pp→W/Z
                         NNLO cross-section values (§7.3.1 Inst-06); (h) sin²θ_eff and ρ
                         central values depend on fit combination (§7.3.2 Inst-06); (j)
                         K→πνν̄ SM prediction vs NA62 measurement (§7.5.2 Inst-06); (k)
                         D⁰–D̄⁰ mixing establishment recent (§7.5.1 Inst-06). Flag (i)
                         pileup μ ≈ 50–60 RESOLVED directionally this installment (§8.2.3
                         computes μ ≈ 50) but exact value flagged for audit. New flags:
                         (l) tt̄ cross-section §8.2.3 approximate; (m) LEP Z-event counts
                         §8.4.4 order-of-magnitude; (n) CDF W-mass tension §8.8.2 active;
                         (o) g−2 significance §8.8.4 theory-dependent; (p) neutrino rates
                         §8.9 order-of-magnitude; (q) LHCb anomaly status §8.8.3 evolving;
                         (r) Super-K PMT count §8.9.3 approximate; (s) Daya Bay mass §8.9.5;
                         (t) 0νββ half-life limits §8.9.7 order-of-magnitude.
EXACT NEXT GENERATION TASK: Write PHYS-D22-Inst-08.md — Parts 9–10 Applications and
                         Advanced Topics (~10,400 words combined): Part 9 — medical
                         applications (PET, hadron therapy, oncology detectors), energy/
                         industry (isotopes, NDT, activation), computing (grid, ML, trigger
                         FPGA, open data), security (muon tomography), spinoffs (WWW,
                         medical imaging), future facilities (HL-LHC, FCC, ILC, DUNE, JUNO,
                         Hyper-K). Part 10 — advanced topics: precision electroweak
                         oblique parameters; QCD factorization/DGLAP/PDFs; HQET/NRQCD/lattice
                         CKM; neutrino mass mechanisms (seesaw, Majorana vs Dirac, 0νββ);
                         flavor anomalies/SMEFT; muon g−2 theory status; proton decay;
                         axion physics; dark matter at colliders; vacuum stability;
                         amplitude techniques; quantum information in HEP.
```

---

*End of PHYS-D22-Inst-07.md — Installment 7 of 11 planned. Part 8 complete. Next: Inst-08 (Parts 9–10).*
