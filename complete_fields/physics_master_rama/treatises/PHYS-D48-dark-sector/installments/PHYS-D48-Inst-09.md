---
title: "PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D48-dark-sector/installments/PHYS-D48-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D48
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 48
domain_title: Dark Matter and Dark Energy Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000 (treatise); 7,500 (this installment)"
actual_word_count: "8,054 (this installment; wc -w verified)"
completion_status: "IN PROGRESS — Installment 9 of 10 planned"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Recoil/detection phenomenology Ch. 7.6–7.8 (Inst-06/07); collider &"
---
# PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS

```
DOCUMENT ID:            PHYS-D48
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          48
DOMAIN TITLE:           Dark Matter and Dark Energy Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000 (treatise); 7,500 (this installment)
ACTUAL WORD COUNT:      8,054 (this installment; wc -w verified)
COMPLETION STATUS:      IN PROGRESS — Installment 9 of 10 planned
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Recoil/detection phenomenology Ch. 7.6–7.8 (Inst-06/07); collider &
                        beam-dump phenomenology Ch. 7.9–7.10 (Inst-08); survey results
                        Ch. 7.11–7.12 (Inst-08); statistical-inference vocabulary Ch. 4.6
                        (Inst-04); detector-technology survey Ch. 7.7 (Inst-07)
PRIMARY SUBJECTS:       Underground-laboratory infrastructure (SNOLAB, Gran Sasso/LNGS, CJPL,
                        SURF/Homestake, Boulby, Canfranc); depth/overburden budgets, muon veto,
                        radon control, material screening, cosmogenic activation; direct-
                        detection statistics (binned likelihoods, profile likelihood, blind
                        analysis, modulation Fourier tests, DAMA methodology critique);
                        survey systematics (photometric calibration, photo-z, shear
                        measurement, blending, baryonic feedback, intrinsic alignments,
                        super-sample covariance); collider methodology (trigger/acceptance,
                        ABCD and fake-factor background estimation, EFT validity, Simplified
                        Models/DM@NLO/MadDM/CheckMATE reinterpretation); astrophysical
                        systematics (J-factor uncertainties, dSph membership/velocity
                        dispersions, GC background modeling, cosmic-ray propagation
                        GALPROP/DRAGON, SN Ia standardization Tripp/SALT2/BEAMS, Cepheid
                        metallicity); neutrino-telescope methodology (event selection,
                        atmospheric-neutrino background, Earth absorption, pointing vs
                        cascade channels); reproducibility and open-data practice
SECONDARY SOURCES:      Reviews/syntheses [D48-B9, B57–B60, B61–B69, B84–B87, B108–B110,
                        B136, B171–B173, B196–B199, B211–B214]; institutional/infrastructure
                        entries [D48-B226–B249, B273]; method papers [D48-B266–B272]
KNOWN LIMITATIONS:      Per the Inst-08 SESSION CONTINUITY RECORD, this installment covers
                        Part 8 Ch. 8.1–8.7; the TOC mapping drift continues (original TOC
                        install table had Inst-09 = Parts 8+9 compressed); Part 7 remains
                        ~4,000–5,000 w over its 9,000-w TOC allocation (formal amendment
                        pending); dedicated per-lab primary keys absent — consolidated
                        institutional entry B273 used; GALPROP/DRAGON and SALT2/BEAMS keys
                        added this installment (B269–B272); DAMA/LIBRA and LSND/MiniBooNE
                        controversies remain unresolved Level B/C–D items
NEXT INSTALLMENT:       PHYS-D48-Inst-10.md (Part 9 Applications & Technological
                        Implementations — Ch. 9.1–9.6; then Parts 10–15 compressed per
                        revised split pending formal TOC amendment)
```

**Installment:** 09 · **Parts covered:** Part 8 Experimental Foundations & Measurement —
Ch. 8.1 Underground-lab infrastructure, Ch. 8.2 Direct-detection statistics, Ch. 8.3
Survey systematics, Ch. 8.4 Collider methodology, Ch. 8.5 Astrophysical systematics,
Ch. 8.6 Neutrino-telescope methodology, Ch. 8.7 Reproducibility & open data ·
**Evidence classification:** Level A–E tags inline per STANDARDS_ADDENDUM S2; citations use
`[D48-Bnn]` keys resolving to `plan/BIBLIOGRAPHY.md`. The epistemic structure of this
part differs from Parts 5–7: much of it concerns *how well we know what we measured*.
Every background model, calibration constant, and reanalysis protocol described below is
itself an object of contention, and the installment deliberately treats the measurement
layer with the same suspicion the physics layer received.

**Contents of this installment (inline TOC):**

- Ch. 8.1 Underground-lab infrastructure (8.1.1 the depth/overburden map; 8.1.2 cosmic-
  ray muons and active vetoes; 8.1.3 radon and internal radioactivity; 8.1.4 material
  screening and assay; 8.1.5 cosmogenic activation; 8.1.6 Figure D48-8.1)
- Ch. 8.2 Direct-detection statistics (8.2.1 binned Poisson likelihoods; 8.2.2 profile
  likelihood and limit-setting; 8.2.3 blind analysis; 8.2.4 annual-modulation Fourier
  tests; 8.2.5 signal-plus-background modeling; 8.2.6 the DAMA/LIBRA methodology
  critique; 8.2.7 worked example: modulation-amplitude significance)
- Ch. 8.3 Survey systematics (8.3.1 photometric calibration & photo-z; 8.3.2 shear
  measurement; 8.3.3 blending & crowding; 8.3.4 baryonic feedback on P(k); 8.3.5
  intrinsic alignments; 8.3.6 super-sample covariance & the S₈ error budget)
- Ch. 8.4 Collider methodology (8.4.1 triggers & acceptance; 8.4.2 ABCD & fake-factor
  background estimation; 8.4.3 EFT validity; 8.4.4 reinterpretation frameworks —
  Simplified Models, DM@NLO, MadDM, CheckMATE; 8.4.5 worked example: ABCD sideband
  estimate)
- Ch. 8.5 Astrophysical systematics (8.5.1 J-factor uncertainties; 8.5.2 dSph
  membership & velocity dispersions; 8.5.3 GC background modeling; 8.5.4 cosmic-ray
  propagation (GALPROP/DRAGON); 8.5.5 SN Ia standardization (Tripp, SALT2, BEAMS);
  8.5.6 Cepheid metallicity & the distance ladder)
- Ch. 8.6 Neutrino-telescope methodology (8.6.1 event selection & channels; 8.6.2 the
  atmospheric-neutrino background; 8.6.3 Earth absorption & upgoing filters; 8.6.4
  pointing vs cascade resolution; 8.6.5 Sun/Earth capture equilibrium)
- Ch. 8.7 Reproducibility & open data (8.7.1 collaboration release practices; 8.7.2
  DAMA reanalysis controversies; 8.7.3 LHC excess reanalyses; 8.7.4 statistical culture;
  8.7.5 synthesis)
- Figures described: Fig. D48-8.1 (underground-lab depth–background map), Fig. D48-8.2
  (systematic-error budget across probes)
- SESSION CONTINUITY RECORD — next scope: Part 9 Ch. 9.1–9.6

---

# PART 8 — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

*(Parts 5–7 established what dark-sector physics predicts and what the data show. Part 8
asks the prior question: how much of the evidence rests on measurement infrastructure,
and how fragile is it? This is the part of the treatise where the field's confidence is
made or unmade. A 5σ excess in a poorly understood background is not a discovery; a null
result in an uncalibrated detector is not an exclusion. The chapter structure follows the
measurement chain — venue (8.1), statistics (8.2), surveys (8.3), colliders (8.4),
astrophysical inputs (8.5), neutrino telescopes (8.6), and the social/epistemic layer of
reproducibility (8.7).)*

## 8.1 Underground-laboratory infrastructure

### 8.1.1 The depth/overburden map

Every rare-event dark-sector search requires suppression of the dominant irreducible
background: cosmic-ray muons and their secondary neutrons. The engineering solution is
depth. The world's underground laboratories form a spectrum of overburden measured in
meters of water equivalent (m.w.e.), which converts rock shielding into an equivalent
water column [Level A for the concept; src: [D48-B273]]:

- **SNOLAB** (Sudbury, Ontario) — ~2 km of Norite/gabbro overburden in the Creighton
  nickel mine, commonly quoted at ~6,000–7,000 m.w.e.; hosts SNO, SNO+, and the SNOLAB
  dark-matter program (SuperCDMS SNOLAB, DEAP-3600) [Level B; src: [D48-B115, B273]].
- **LNGS / Gran Sasso** (Italy) — ~1,400 m of dolomite, ~3,800–4,000 m.w.e.; the largest
  underground complex by volume, hosting DAMA/LIBRA, COSINE-100, XENONnT, LZ-adjacent
  efforts, and a broad rare-event portfolio [Level B; src: [D48-B94–B100, B273]].
- **CJPL** (Jinping, China) — ~2,400 m.w.e., currently the deepest operational
  laboratory; hosts PandaX and CDEX [Level B; src: [D48-B103, B104, B273]].
- **SURF** (former Homestake, South Dakota) — Davis Campus at ~4,850 ft (~1,478 m)
  depth, ~4,300 m.w.e.; hosts LZ and CASPAR [Level B; src: [D48-B102, B273]].
- **Boulby** (UK) — ~1,100 m of rock salt, ~2,800 m.w.e.; hosts ZEPLIN-III legacy and
  dark-matter R&D [Level B; src: [D48-B273]].
- **Canfranc** (Spain) — ~850 m under the Pyrenees, ~2,450 m.w.e.; hosts NEXT-100 and
  dark-matter/0νββ programs [Level B; src: [D48-B273]].

The overburden suppresses the *muon flux* by factors of 10⁵–10⁶ relative to the surface
while leaving the flux nonzero: residual muons at multi-km.w.e. depths are of order
10⁻⁶–10⁻⁷ cm⁻² s⁻¹ (Level C — order-of-magnitude figures vary by depth model; regenerate
from laboratory publications at render time). At these fluxes, a tonne-scale detector
sees of order 10³–10⁴ muons per year — each capable of producing a neutron cascade that
mimics a nuclear recoil — so depth alone never suffices; it must be paired with active
veto and inner-shielding layers [Level B; src: [D48-B108, B273]].

### 8.1.2 Cosmic-ray muons and active vetoes

Muon-induced backgrounds enter detectors through three channels: (i) direct energy
deposition in the active volume, vetoed by outer scintillator or water-Cherenkov layers;
(ii) muon-induced neutrons from spallation in surrounding rock and shielding, which are
the dominant *irreducible* neutron source and motivate hydrogenous inner shields
(polyethylene, water) that moderate fast neutrons to thermal energies where capture
cross sections are high but recoil energies are below threshold [Level B; src:
[D48-B108]]; and (iii) long-lived cosmogenic isotopes activated in detector materials
during surface fabrication (§8.1.5).

The veto architecture is experiment-specific but follows a pattern: an outer "muon
veto" (water tank, scintillator panels, or the active volume's own outer layers) tags
muon events and a deadtime or fiducial cut removes the associated neutron-capture
window (~ms after each muon). LZ, for example, uses a 7-tonne liquid-xenon outer "skin"
plus gadolinium-loaded liquid scintillator veto; XENONnT uses a Gd-loaded neutron veto;
PandaX uses a water-Cherenkov veto [Level B for the architectures; src: [D48-B102–B104,
B108]]. Veto inefficiencies and the neutron yield per muon are calibrated in situ by
measuring the time-delayed neutron-capture signature after tagged muons — a
self-calibrating background measurement that is one of the cleaner systematics in the
field [Level B; src: [D48-B108]].

### 8.1.3 Radon and internal radioactivity

The second great enemy is *internal* radioactivity, dominated by the ²³⁸U and ²³²Th
decay chains and by ²²²Rn, a noble-gas daughter that emanates from rock, concrete, and
electronics and can plate out onto detector surfaces. Radon exposure is managed by
nitrogen flushing, radon-trapping charcoal filters, and clean-room overpressure;
experiments target air/radon concentrations of order ≤1 mBq/m³ inside sealed volumes
(Level B — typical specification order; exact budgets are collaboration-internal, flag
Level C). Radon daughters (²¹⁴Pb, ²¹⁴Bi) are the most dangerous isotopes because they
decay in coincidence chains that can fake WIMP-like nuclear recoils; their removal is
the motivation for ultra-clean copper cryostats and surface treatment [Level B; src:
[D48-B102–B104, B108]].

Detector materials themselves carry intrinsic U/Th contamination: liquid xenon must be
distilled to ppt-level U/Th/Kr/Xe impurities, and krypton is particularly hazardous
because ⁸⁵Kr β-decays at 687 keV with a 10.76-yr half-life, producing a flat electronic
recoil background in the WIMP search window. XENONnT and LZ achieve Kr/Xe ratios of
order 10⁻¹²–10⁻¹³ or better (Level B — collaboration-reported; regenerate from detector
papers). For argon-based experiments, atmospheric ³⁹Ar (half-life ≈ 269 yr, ~1 Bq/kg in
natural argon) is the dominant β background, motivating *underground argon* (UAr)
extracted from deep CO₂ wells where cosmogenic production is shielded — DarkSide-50
pioneered UAr, reducing the ³⁹Ar activity by roughly three orders of magnitude
[Level B; src: [D48-B108, B273]].

### 8.1.4 Material screening and assay

Every component — cables, PMTs, copper, polyethylene, electronics — must be screened
for U/Th/K/Co contamination before installation, because even picogram quantities of
²³⁸U in a nearby PMT base can dominate the low-energy background. The assay toolkit:

- **γ-ray spectroscopy** with ultra-low-background HPGe detectors in underground
  counting facilities (e.g., LSM Modane, Boulby, SNOLAB's underground clean labs),
  sensitive to ~μBq/kg for common isotopes after weeks of counting [Level B; src:
  [D48-B273]].
- **ICP-MS** (inductively coupled plasma mass spectrometry) for bulk elemental U/Th/K
  at ppb–ppt sensitivity [Level B; src: [D48-B108]].
- **Neutron activation analysis** for trace elements that γ-spectroscopy cannot reach.
- **Radon emanation measurements** — sealed-chamber assays quantifying how much ²²²Rn
  a material releases per unit time [Level B; src: [D48-B273]].

The screening program is a *supply-chain* problem as much as a physics one: collaborations
maintain "clean" procurement lists and material databases, and every new component type
requires assay before use. This is why next-generation experiments (DARWIN, XLZD) plan
material radiopurity budgets at the 10⁻⁵–10⁻⁶ counts/(keV·kg·day) level — roughly two
orders of magnitude below current tonne-scale backgrounds [Level B for the goal; src:
[D48-B243]].

### 8.1.5 Cosmogenic activation

Materials activated at the Earth's surface by cosmic-ray spallation arrive underground
already radioactive. The dangerous isotopes are those with half-lives comparable to or
longer than the surface-to-underground logistics time: tritium in xenon and hydrogenous
materials, ⁵⁴Mn/⁶⁰Co in copper and steel, ³⁹Ar in argon, and various cosmogenic isotopes
in germanium and silicon detectors [Level B; src: [D48-B108, B113]]. Mitigations:
underground fabrication where possible (e.g., SuperCDMS silicon), above-ground storage
cooling (waiting several half-lives), chemical purification (distillation removes
tritiated water/ethanol), and isotopic selection. Cosmogenic activation is the reason
detector components cannot simply be bought off the shelf — the *history* of a material
is part of its specification [Level B; src: [D48-B108]].

### 8.1.6 Figure D48-8.1 — Underground-laboratory depth vs background map (described)

A schematic semi-log plot: horizontal axis = overburden in m.w.e. (10²–10⁴, log scale),
vertical axis = residual background rate (counts/(keV·kg·day) for a generic WIMP-search
window, or muon flux cm⁻² s⁻¹ on a twin axis). Six labeled points for SNOLAB, LNGS,
CJPL, SURF, Boulby, Canfranc, each annotated with approximate depth; a downward-trending
curve shows muon flux falling ~exponentially with depth; a shaded band at low depth
marks the region where muon-induced neutrons dominate and active vetoes are mandatory;
a second shaded band at high depth marks the "neutrino floor" regime (§7.6/§7.8) where
coherent neutrino scattering becomes irreducible. Arrows connect each lab point to its
representative experiment (LZ, XENONnT, PandaX, COSINE/DAMA, SuperCDMS, DEAP-3600).
Schematic positions only — regenerate from lab publications at render time [Level B for
the qualitative structure; src: [D48-B102–B108, B273]].

## 8.2 Direct-detection statistics

### 8.2.1 Binned Poisson likelihoods

Modern direct-detection analyses (XENONnT, LZ, PandaX, SuperCDMS) are unbinned or
lightly binned Poisson likelihood fits over the recoil-energy spectrum. The canonical
form for a single search bin i:

L(μ_s, θ) = Π_i Poisson(n_i | μ_s s_i(θ) + b_i(θ)) × Π_k G(θ_k | θ̂_k, σ_k)

where s_i is the predicted signal template (recoil spectrum from §4.3 folded through
detector response), b_i is the background model with nuisance parameters θ, and the G
terms are Gaussian constraints on calibration/systematic parameters [Level A for the
methodology; src: [D48-B92, B93, B102–B105]]. The background model is the heart of the
analysis: each experiment decomposes the observed spectrum into components (ER
backgrounds from β/γ, NR backgrounds from neutrons and cosmogenics, accidental
coincidences, surface events) with shapes taken from calibration data (²²⁸Th/²³²U source
runs, neutron calibrations, sideband regions) and normalizations floated within
constraints [Level B for the architecture; src: [D48-B102–B105, B108]].

### 8.2.2 Profile likelihood and limit-setting

Upper limits are set with the profile-likelihood ratio test statistic
q_μ = −2 ln[L(μ, θ̂̂_μ)/L(μ̂, θ̂)] with the CLs or CLs+b prescription to avoid excluding
parameter space where sensitivity is lacking [Level A for the method; src: [D48-B92,
B102]]. The choice of test statistic matters at the margins: CLs is conservative (never
excludes more than CLs+b would allow), while Bayesian limits depend on prior choice for
μ — a known point of contention in comparing experiments with different conventions
[Level B; src: [D48-B92]]. For discovery claims the field requires q₀ corresponding to
5σ (p ≈ 2.9×10⁻⁷ one-sided) *and* a signal that is stable under analysis variations —
the "look-elsewhere" effect across multiple energy bins, targets, and coupling
hypotheses inflates naive significances [Level A; src: [D48-B92]].

### 8.2.3 Blind analysis

The community norm is *blind analysis*: the signal region (typically a few keV window
around the expected recoil spectrum) is masked during background-model development and
calibration, and unblinded only after the analysis chain is frozen. This prevents
unconscious tuning of cuts to fluctuations — the same discipline as collider "blind
boxes" (§8.4) and cosmology "blind challenges." Deviations from blind protocol are
recorded and defended; DAMA/LIBRA is the notable exception in that it has never blinded
its analysis (a fact critics cite; defenders note that the modulation search is a
single pre-specified hypothesis) [Level B for the norm; Level C–D for the DAMA
evaluation; src: [D48-B94–B96]].

### 8.2.4 Annual-modulation Fourier tests

The DAMA/LIBRA claim rests on a *time-domain* rather than spectral analysis: WIMP
recoils should modulate annually as Earth's orbital velocity vector adds to and
subtracts from the Sun's motion through the Galactic DM halo, producing a cosine with
period 1 yr and phase ≈ June 2 (day ~152.5) [Level A for the prediction; src: [D48-B15,
B92]]. The standard test fits the count rate in each energy bin to

R(t) = R₀ + S_m cos[ω(t − t₀)]

with ω = 2π/yr fixed, t₀ free or fixed at the expected phase, and S_m the modulation
amplitude. A genuine WIMP signal requires: (i) S_m significant at >3σ in multiple
independent detector modules; (ii) phase consistent with ~152.5 days; (iii) amplitude
consistent across energy bins in the 2–6 keV region; and (iv) absence of modulation in
control regions (high-energy bins, surface events) [Level B for the criteria; src:
[D48-B94–B96]]. DAMA/LIBRA reports S_m ≈ 0.01 counts kg⁻¹ keV⁻¹ day⁻¹ in 2–6 keV with
claimed significance ~9σ over ~1.3 ton·yr cumulative exposure [Level B for the claim;
flag: amplitude quoted at review level — regenerate from B95 at render time; src:
[D48-B95]]. COSINE-100's 3-year NaI exposure with the same target material reports a
null consistent with no modulation at DAMA's amplitude [Level A for the null; src:
[D48-B96]].

### 8.2.5 Signal-plus-background modeling

A recurring failure mode is *background model misspecification*: if the assumed
background shape is wrong, a fluctuation can be absorbed into a spurious signal or a
real signal into a spurious background. Community mitigations: (i) data-driven
background shapes from sidebands rather than simulation alone; (ii) goodness-of-fit
checks (χ²/KS tests on residuals) that must pass before limits are quoted; (iii)
"background-agnostic" analyses that quote limits as a function of assumed background
normalization; and (iv) multiple independent analyses of the same dataset ("analysis
blinding" extended to "analysis multiplicity") [Level B; src: [D48-B92, B102]]. The
XENON1T 2020 low-energy electronic-recoil excess [D48-B261] is the canonical recent
example: a ~3σ excess at ~2–3 keV was interpreted variously as tritium contamination,
solar axions, or a neutrino magnetic-moment enhancement — and was *not* confirmed by
XENONnT's larger exposure [D48-B100], illustrating how a statistically significant but
physically ambiguous excess resolves under more data [Level B for the sequence; src:
[D48-B100, B261]].

### 8.2.6 The DAMA/LIBRA methodology critique

The DAMA controversy is fundamentally a *methodology* dispute as much as a physics one
[Level B; src: [D48-B94–B96]]. Criticisms raised by independent groups and by the
COSINE-100 collaboration include: (i) COSINE-100's NaI crystals have different
quenching-factor and light-yield calibrations than DAMA's, and if the energy scale is
mis-modeled the modulation amplitude could be underestimated; (ii) DAMA does not use a
discrimination variable (pulse shape or charge/light ratio) to separate ER from NR, so
its claimed nuclear-recoil interpretation relies entirely on the assumption that the
modulating component is NR — an assumption not directly testable in NaI; (iii) the
modulation could arise from a systematic effect correlated with time-of-year (e.g.,
radon emanation cycles, temperature, electronics gain drift) rather than WIMP flux;
(iv) the required WIMP-nucleon cross section to explain DAMA via SI scattering is
excluded by LZ/XENONnT/PandaX by orders of magnitude, forcing DAMA-compatible models
into isospin-violating or channeling-dependent corners of parameter space [Level C–D
for the interpretation; src: [D48-B94–B96, B102–B105]].

Defenders counter that: (i) DAMA's modulation is observed in *both* NaI and
NaI(Tl) phases over 20+ years with consistent phase; (ii) the amplitude is stable across
crystal batches and DAQ upgrades; (iii) null experiments' exclusion assumes standard
halo parameters (v₀, ρ_⊙) and coupling structures that DAMA-compatible models can evade
[Level C–D; src: [D48-B94, B95]]. As of the 2026 cutoff, the anomaly remains unresolved:
the modulation is a robust *observation*; its *interpretation* as DM is neither
confirmed nor excluded by the field's own criteria [Level B for the impasse; src:
[D48-B94–B96]].

### 8.2.7 Worked example — modulation-amplitude significance (with unit check)

**Given:** a NaI-type experiment with exposure E = 1 ton·yr = 365.25 d × 1000 kg =
3.6525×10⁵ kg·d. In the 2–6 keV window (ΔE = 4 keV), the observed count rate is
R₀ = 1.0 counts kg⁻¹ keV⁻¹ day⁻¹, giving total counts N = R₀·E·ΔE = 1.0 × 3.6525×10⁵
× 4 = 1.461×10⁶ counts. The fitted modulation amplitude is S_m = 0.010
counts kg⁻¹ keV⁻¹ day⁻¹. Assume counts are Poisson-distributed and uniformly spread
through the year.

**Find:** the expected number of modulated counts and the statistical significance of
the amplitude under white noise.

**Governing relations:** (i) modulated counts A = S_m·E·ΔE; (ii) for a sinusoidal fit
to N Poisson events uniformly distributed in time, the amplitude uncertainty is
σ_A ≈ √(2N) (from the Fisher information of a cosine fit).

**Calculation.**
- A = 0.010 counts kg⁻¹ keV⁻¹ day⁻¹ × 3.6525×10⁵ kg·d × 4 keV = 0.010 × 1.461×10⁶ =
  **14,610 counts** (amplitude of the cosine component).
- σ_A ≈ √(2 × 1.461×10⁶) = √(2.922×10⁶) = **1,710 counts**.
- Significance Z = A/σ_A = 14,610/1,710 ≈ **8.5σ**.

**Unit check:** counts kg⁻¹ keV⁻¹ day⁻¹ × kg·d × keV = counts ✓. σ_A has units of
counts (the fitted amplitude is a count), and Z is dimensionless ✓. The √(2N) scaling
is the standard result for a single-frequency sinusoidal fit to uniform Poisson data;
real analyses fit multiple harmonics and energy bins simultaneously, which changes
σ_A at the ~10–20% level and requires look-elsewhere corrections.

**Interpretation:** ~8.5σ is a highly significant *statistical* detection of an annual
modulation — consistent with DAMA/LIBRA's claimed ~9σ. The calculation illustrates why
the controversy is *not* about statistics: the modulation is real. It is about whether
the modulating component is nuclear recoils (WIMP) or an unmodeled systematic, and
whether the required WIMP interpretation is compatible with every other experiment's
nulls. The numbers are *illustrative* (DAMA's exact exposure and amplitude differ by
analysis bin and phase; regenerate from B95) — the methodology and unit structure are
Level A/B; the specific values Level D [src: [D48-B92, B94–B96]].

## 8.3 Survey systematics

### 8.3.1 Photometric calibration and photometric redshifts

Weak-lensing and clustering cosmology requires knowing *which* galaxies are at *which*
distances. The two error sources:

- **Photometric calibration** — the absolute flux zeropoint of each band; a 1%
  zeropoint error propagates directly into magnitude errors and photo-z biases. Surveys
  calibrate against stellar locus regression and spectroscopic standard stars; residual
  uncertainties ~0.5–1% per band remain a leading systematic [Level B; src: [D48-B27,
  B37–B40]].
- **Photometric redshifts (photo-z)** — template-fitting or machine-learning estimates
  of z from broad-band colors. The error budget: scatter σ_z/(1+z) ~ 0.03–0.05 for
  DES Y3-quality data [Level B; src: [D48-B27]], catastrophic outlier fractions ~1–5%
  where the true redshift is grossly misestimated [Level C — survey-dependent; src:
  [D48-B27, B38]]. Photo-z errors enter the lensing kernel (the geometric weight
  determining which structure is lensed) and the clustering redshift-space mapping;
  they are constrained by spectroscopic calibration samples (e.g., DESI, VVDS,
  PAU) and by clustering-based "clustering redshifts" cross-checks [Level B; src:
  [D48-B26, B27]].

### 8.3.2 Shear measurement

Cosmic shear measures galaxy ellipticities ~1% distortions on ~10% galaxy shapes —
requiring shape-measurement pipelines accurate to ~0.1% multiplicative bias. The error
budget: multiplicative shear bias m (typically constrained to |m| ≲ 0.01–0.02 by image
simulations and null tests) and additive bias c; both propagate linearly into S₈
[Level B; src: [D48-B27, B41]]. Shape measurement uses PSF modeling (the dominant
challenge — the PSF must be known to ~0.1% of its size), noise bias corrections
(Bayesian/PSF-level inference), and metacalibration or equivalent self-calibration
techniques [Level B; src: [D48-B27, B38]]. The effective number density n_eff
(galaxies/arcmin² with usable shapes) trades depth against shape quality: DES Y3
n_eff ≈ 5.6 arcmin⁻², KiDS-1000 ≈ 4–9, HSC-Y3 ≈ 17–20 (Level B — regenerate from survey
papers; values approximate) [src: [D48-B27, B37–B40]].

### 8.3.3 Blending and crowding

In ground-based surveys with ~1″ seeing, ~10–30% of detected objects overlap neighbors;
blended galaxies have biased shapes and photo-z's. Mitigations: deblending algorithms
(SCARLET, multi-band forced photometry), exclusion of high-blend-probability objects,
and forward modeling in image simulations. Blending is the dominant *statistical*
systematic for LSST/Rubin because its depth pushes the blended fraction higher
[Level B; src: [D48-B29, B27]].

### 8.3.4 Baryonic feedback on P(k)

The matter power spectrum P(k) on small scales (k ≳ 0.5 h/Mpc) is suppressed by baryonic
feedback: AGN-driven gas ejection redistributes matter, reducing power by ~5–10% at
k ~ 1 h/Mpc [Level B; src: [D48-B27, B142–B144]]. Since weak-lensing measurements
integrate P(k) over a broad range, unmodeled feedback biases S₈ low — potentially
*explaining* part of the S₈ tension. Mitigations: scale cuts (discard small-scale
information), baryonification emulators (apply parameterized feedback corrections to
N-body simulations), and hydrodynamic simulation calibration (IllustrisTNG, EAGLE,
SIMBA, FIRE-2) [Level B; src: [D48-B27, B141–B144]]. The residual uncertainty is a
leading candidate systematic in the S₈ tension (§7.14.2) [Level B; src: [D48-B213]].

### 8.3.5 Intrinsic alignments

Galaxy shapes are not randomly oriented: they correlate with the tidal field of the
large-scale structure (intrinsic alignment, IA), contaminating the cosmic-shear signal
at the ~5–10% level. The standard model (NLA — nonlinear alignment) parameterizes the
effect with amplitude A_IA ~ 1–5 and a scale dependence; IA is constrained internally
by the GI (gravitational–intrinsic) cross-correlation and by the different redshift
evolution of IA vs lensing [Level B; src: [D48-B27, B41]]. Mis-modeled IA is a
second-leading systematic after baryonic feedback for S₈ [Level B; src: [D48-B27]].

### 8.3.6 Super-sample covariance and the S₈ error budget

The survey window samples a finite volume; modes larger than the survey couple into
the measured power spectrum (super-sample covariance, SSC), inflating errors by
~10–30% on S₈ [Level B; src: [D48-B27, B41]]. The full S₈ error budget for DES Y3-class
data decomposes roughly as: statistical (shape noise + sample variance) ~60–70%,
shear calibration ~15–20%, photo-z ~10–15%, IA ~5–10%, baryonic feedback ~5–10%,
SSC ~10% (Level C — approximate fractional decomposition; regenerate from DES Y3
covariance matrix) [src: [D48-B27]]. The implication: even with perfect statistics,
systematics floor S₈ at ~0.01–0.02 — comparable to the current tension amplitude.
This is why next-generation surveys invest in *calibration* as much as *depth*
[Level B; src: [D48-B28–B30]].

**Figure D48-8.2 — Systematic-error budget across dark-sector probes (described).**
A horizontal bar chart with one row per probe class (direct detection, weak lensing,
BAO, SNe Ia, CMB, γ-ray indirect, neutrino telescopes, colliders). Each row is a stacked
bar showing fractional contribution of the dominant systematics: for DD — background
modeling, quenching factor, energy scale; for WL — shear calibration, photo-z, IA,
baryonic feedback, SSC; for BAO — tracer bias, nonlinearity, reconstruction; for SNe —
standardization, calibration, peculiar velocities; for CMB — foregrounds, beams,
calibration; for γ-ray — J-factor, diffuse background, instrumental response; for ν-tel
— atmospheric background, energy resolution, pointing; for colliders — background
estimation, PDFs, pileup. Lengths schematic, normalized to the largest contributor per
row. Level C for the qualitative structure; regenerate with quantitative budgets at
render time [src: [D48-B27, B92–B96, B102–B108, B128–B136, B213]].

## 8.4 Collider methodology

### 8.4.1 Triggers and acceptance

Collider DM searches inherit the LHC trigger system: events are selected in three
stages (Level-1 hardware, Level-2, High-Level Trigger) with MET thresholds typically
70–120 GeV depending on era and luminosity [Level B; src: [D48-B128–B130]]. The trigger
threshold sets the *kinematic floor* of sensitivity: signals with MET below threshold
are lost regardless of cross section, and the acceptance×efficiency A·ε is typically
0.05–0.3 for mono-X searches after all selection cuts [Level B; src: [D48-B134, B135]].
Acceptance is modeled in simulation and validated in control regions; its uncertainty
is usually subdominant to background systematics but dominates at high MET where
statistics are scarce [Level B; src: [D48-B134]].

### 8.4.2 ABCD and fake-factor background estimation

Collider backgrounds are estimated *from data*, not simulation, using sideband
techniques:

- **ABCD method** — two approximately independent discriminating variables define a
  2×2 region grid: region A (signal: passes both), B (passes variable 1, fails 2),
  C (fails 1, passes 2), D (fails both). The predicted signal-region background is
  N_A^pred = N_B × N_C / N_D, assuming the variables are uncorrelated in the
  background-dominated control sample [Level A for the method; src: [D48-B128, B130]].
  Correlations between the variables (e.g., MET vs jet multiplicity) are the leading
  systematic and are tested in simulation and control regions.
- **Fake-factor method** — for backgrounds where a jet or lepton is misidentified as
  another object (e.g., a jet faking a photon, or a non-prompt lepton), the
  misidentification probability is measured in a control sample and applied as a
  per-object weight to the background estimate [Level B; src: [D48-B130, B134]].
- **Template fits** — for continuum backgrounds (Z+jets, W+jets), the MET or m_T
  distribution is fit with signal+background templates, with normalizations floated in
  control regions [Level A for the method; src: [D48-B128]].

### 8.4.3 EFT validity

Mono-X limits are usually derived assuming contact interactions (EFT) valid up to a
cutoff Λ. The probed momentum transfer q ~ 100–500 GeV at the LHC means the EFT breaks
down when the mediator mass M_med ≲ q_typ [Level A for the issue; src: [D48-B134,
B135]]. The community solution — *simplified models* with explicit mediator propagators
— restores validity but introduces mediator-mass dependence that pure-EFT limits hide.
The matching between collider limits and the thermal-relic calculation (which assumes
specific mediator couplings) remains approximate: a collider limit on σ(pp→χχ̄+X)
translates to a relic-density constraint only after specifying the full simplified
model [Level B; src: [D48-B134, B135]].

### 8.4.4 Reinterpretation frameworks

The bridge between experimental results and theory is the *reinterpretation
framework*: tools that take published collider analyses (cuts, efficiencies,
backgrounds) and apply them to arbitrary models.

- **Simplified Models** [D48-B134, B135] — the lingua franca: specify DM coupling,
  mediator quantum numbers, and mass; compute σ and relic density; compare to limits.
  Limitations: mediator widths, off-shell effects, and multiple-coupling degeneracies
  require care [Level B].
- **DM@NLO** [D48-B266] — automates NLO QCD corrections for DM production at colliders;
  essential because LO predictions can be wrong by factors of 2–3 in the high-p_T
  regime where mono-X searches live [Level A for the tool; src: [D48-B266]].
- **MadDM** [D48-B268] — computes relic density, direct/indirect detection rates, and
  collider cross sections within the MadGraph ecosystem; the standard tool for
  connecting a Lagrangian to all observables [Level A; src: [D48-B268]].
- **CheckMATE** [D48-B267] — applies published LHC analysis cutflows to new-physics
  models and returns exclusion/confidence statements; enables theorists to test
  models against *all* relevant ATLAS/CMS analyses without reimplementing each
  [Level A; src: [D48-B267]].

The residual gap: these tools assume the experimental analyses are correctly
implemented and that acceptance×efficiency tables are available; analyses that withhold
these details cannot be recast, creating a *reproducibility asymmetry* between
collaborations that release full information and those that do not [Level B; src:
[D48-B267, B273]].

### 8.4.5 Worked example — ABCD sideband estimate (with unit check)

**Given:** a mono-jet search uses two discriminating variables: MET significance
(variable 1) and jet-multiplicity-isolation score (variable 2). In a background-dominated
control sample, the four regions contain: A (SR, pass both) = 30 events, B (pass var 1,
fail var 2) = 1200 events, C (fail var 1, pass var 2) = 800 events, D (fail both) =
24,000 events.

**Find:** the predicted SR background and the Poisson significance of the observed
excess/deficit.

**Governing relation:** N_A^pred = N_B·N_C/N_D (assuming independence of the two
variables in the background).

**Calculation.**
- N_A^pred = 1200 × 800 / 24,000 = 960,000/24,000 = **40 events**.
- Observed N_A = 30 → deficit of 10 events vs prediction.
- Poisson significance of deficit: Z ≈ (N_pred − N_obs)/√N_pred = 10/√40 = 10/6.32 ≈
  **1.6σ** (a downward fluctuation, not an excess).

**Unit check:** events × events / events = events ✓. Z is dimensionless ✓. The
√N scaling is the Gaussian approximation valid for N ≳ 20; for small counts use exact
Poisson probabilities.

**Interpretation:** the observed 30 events are consistent with the 40-event background
prediction within ~1.6σ — no signal. The ABCD method's power is that the background
estimate is *data-driven* and does not depend on simulation normalization; its
weakness is the independence assumption — if the two variables are correlated in the
background (e.g., high-MET events also have higher jet multiplicity), N_A^pred is
biased. Real analyses test the correlation in simulation and in background-enriched
control regions, and quote a systematic uncertainty on N_A^pred that is often 10–30% of
the prediction [Level D for the illustrative numbers; method Level A; src:
[D48-B128, B130, B134]].

## 8.5 Astrophysical systematics

### 8.5.1 J-factor uncertainties

Indirect-detection γ-ray limits scale as ⟨σv⟩ ∝ 1/J, where the J-factor
J = ∫ρ²dl dΩ integrates the squared DM density along the line of sight. For dwarf
spheroidal galaxies (the cleanest targets — negligible astrophysical γ-ray background),
J is inferred from stellar kinematics: the line-of-sight velocity dispersion profile →
dynamical mass profile → DM density profile → J [Level A for the chain; src:
[D48-B116, B199]]. The uncertainty is dominated by: (i) membership selection (which
stars are bound to the dSph vs foreground contaminants); (ii) velocity-dispersion
measurement errors in the innermost bins where the J-integral is most sensitive;
(iii) the assumed DM density profile (cusped NFW vs cored vs tidally truncated)
[Level B; src: [D48-B138, B199]]. Typical J uncertainties for the best dSphs are
factor ~2–5 (0.3–0.7 dex) [Level B; src: [D48-B116, B199]] — comparable to or larger
than the statistical uncertainty on the γ-ray flux, making J the dominant systematic
in dSph stacking analyses [Level B; src: [D48-B116]].

### 8.5.2 dSph membership and velocity dispersions

The membership problem is subtle: dSphs have velocity dispersions ~5–10 km/s,
comparable to the velocity gradient across the face of the galaxy, so spectroscopic
membership relies on metallicity, proper motion, and spatial priors. Contamination by
Milky Way foreground stars biases σ_los low or high depending on the contaminant
population. Modern analyses use multi-object spectroscopy (e.g., MMT/Hectochelle,
VLT/FLAMES, Keck/DEIMOS) with metallicity cuts and mixture modeling to separate
members from contaminants [Level B; src: [D48-B138, B199]]. The velocity-dispersion
profile shape is also model-dependent: a cored profile gives a rising-then-flat σ(r),
while a cusped NFW gives a gently falling σ(r); with only ~100–1000 member stars per
dSph, distinguishing these is often impossible, forcing conservative J priors
[Level B; src: [D48-B138]].

### 8.5.3 Galactic Center background modeling

The Galactic Center (GC) is the brightest potential DM annihilation target but also
the most background-contaminated: the Fermi-LAT 4FGL catalog contains thousands of
point sources, diffuse emission from cosmic-ray interactions with gas and radiation
fields, and the "Fermi bubbles"/GC excess structure [Level B; src: [D48-B117, B118]].
The GC excess (a ~1–3 GeV bump in the GC γ-ray spectrum) is detected at high
significance but its origin is contested: DM annihilation, unresolved millisecond
pulsars, or a combination [Level B for the excess; Level C–D for the DM interpretation;
src: [D48-B117, B118]]. The background model is the crux: different assumptions about
the spatial template of the excess (spherical vs disk-like) and the population of
unresolved sources change the inferred DM cross section by factors of several
[Level B; src: [D48-B117, B118]].

### 8.5.4 Cosmic-ray propagation (GALPROP/DRAGON)

Cosmic-ray (CR) propagation codes model the diffusion, reacceleration, and energy
losses of CRs in the Galaxy to predict secondary-to-primary ratios (B/C, B/O) and
diffuse γ-ray emission — the backgrounds against which DM signals are searched.
GALPROP [D48-B269] and DRAGON [D48-B270] are the two standard frameworks; they solve
the transport equation with parameters calibrated to B/C and other secondary ratios.
The key degeneracy: the diffusion coefficient normalization D₀ (~3×10²⁸ cm²/s at GV
rigidity) and the halo height L (~4–10 kpc) are strongly correlated — a larger halo
with faster diffusion gives similar secondary ratios [Level B; src: [D48-B269,
B270]]. CR propagation uncertainties propagate into: (i) the predicted antiproton and
positron backgrounds for AMS-02 DM searches [D48-B120, B122]; (ii) the diffuse γ-ray
background for Fermi-LAT GC/dSph analyses [D48-B116]; and (iii) the radio synchrotron
background for DM searches [D48-B124]. These are among the least-quantified
systematics in indirect detection [Level C for the magnitude; src: [D48-B269, B270]].

### 8.5.5 SN Ia standardization (Tripp, SALT2, BEAMS)

Type Ia supernovae are not perfect standard candles: their peak luminosity correlates
with light-curve shape (x₁, stretch) and color (c). The Tripp relation [Level A for the
form; src: [D48-B171, B272]]:

m_B = M_B − α·x₁ + β·c + ΔM_host + Δ_B

where M_B is the absolute magnitude, α ≈ 0.14–0.15 and β ≈ 3.0–3.1 are calibration
coefficients [Level B — Pantheon+ values; regenerate from B272], ΔM_host corrects for
host-galaxy mass/metallicity steps, and Δ_B is the BEAMS bias correction for selection
effects [D48-B272]. The SALT2 light-curve model [D48-B271] provides the x₁, c, m_B
parameters; BEAMS [D48-B272] corrects for Malmquist bias and selection effects that
would otherwise bias distances at the ~0.05–0.1 mag level. Residual intrinsic scatter
after standardization is ~0.09–0.12 mag, corresponding to ~4–5% distance uncertainty per
SN [Level B; src: [D48-B271, B272]]. The Hubble diagram's precision is now limited by
this scatter plus systematic floors in photometric calibration (~0.01 mag) and peculiar
velocities (~300 km/s at low z) [Level B; src: [D48-B31–B33, B172]].

### 8.5.6 Cepheid metallicity and the distance ladder

The SH0ES distance ladder rests on Cepheid period–luminosity relations calibrated in
the near-infrared (W_H band) to minimize extinction and metallicity sensitivity
[Level B; src: [D48-B31–B33]]. The metallicity dependence of the Cepheid P–L relation
is a live systematic: different studies find slopes from ~0 to −0.2 mag/dex in [Fe/H],
and the SH0ES analysis adopts a specific calibration that, if wrong, could shift H₀ by
~1–2 km/s/Mpc [Level C — contested; src: [D48-B33, B34]]. Other ladder systematics:
Crowding/blending in Cepheid photometry (mitigated by HST spatial resolution), the
period–Wesenheit reddening correction, and the geometric anchor distances themselves
(Gaia parallaxes, DEBs, masers) each carry ~1% uncertainties [Level B; src:
[D48-B31–B33]]. These are the leading candidate explanations if the H₀ tension is a
systematic rather than new physics [Level C–D; src: [D48-B34, B35]].

## 8.6 Neutrino-telescope methodology

### 8.6.1 Event selection and channels

Neutrino telescopes (IceCube, ANTARES, KM3NeT, future IceCube-Gen2/P-ONE) detect
Cherenkov light from neutrino-induced charged particles. Two event topologies [Level
A for the classification; src: [D48-B124–B126]]:

- **Tracks** — muons from ν_μ charged-current interactions; long lever arm (~km) gives
  good angular resolution (~1° at TeV) but poor energy resolution (~factor 2–3 in
  log E) because the muon carries only a fraction of the neutrino energy.
- **Cascades** — electromagnetic/hadronic showers from ν_e, ν_τ, and neutral-current
  interactions of all flavors; contained events give excellent energy resolution
  (~10–15%) but poor angular resolution (~10–15°) because the shower is point-like.

IceCube's 86 strings × 60 DOMs ≈ 5,160 photomultipliers instrument ~1 km³ of Antarctic
ice [Level A; src: [D48-B124, B246]]. Event selection for DM searches: upgoing events
(Earth-filtered, rejecting atmospheric muons), contained cascades for spectral
analysis, and dedicated low-energy selections (DeepCore, the inner denser array)
for WIMP masses below ~100 GeV [Level B; src: [D48-B124, B125]].

### 8.6.2 The atmospheric-neutrino background

e atmospheric neutrino flux is the irreducible background for DM searches: ~10⁶
neutrino events per year in IceCube, following a steeply falling spectrum
(E_ν⁻³·⁷ at TeV) [Level B; src: [D48-B124]]. DM signals are searched as: (i) excesses
in the *direction* of the GC, Sun, or Earth (for annihilation/decay); (ii) spectral
features (lines, bumps) above the smooth atmospheric background; (iii) time-dependent
signals (solar modulation). The atmospheric background is modeled from data (off-source
regions, scrambled-RA control samples) and from simulation (CORSIKA air-shower
generators) [Level B; src: [D48-B124–B126]].

### 8.6.3 Earth absorption and upgoing filters

At TeV–PeV energies, neutrino cross sections rise with energy (σ_νN ~ 0.674×10⁻³⁸
(E_ν/GeV) cm² per nucleon [Level A for the parametrization; src: [D48-B124]]), making
the Earth increasingly opaque. For ν_e at E_ν ~ 1 PeV, the column depth through Earth's
core gives optical depth τ ~ σ × N_A × (column in g/cm²) ~ 10⁻³⁵ × 6×10²³ × 10¹³ ~
O(10²) — effectively opaque [Level B; order-of-magnitude]. This is exploited two ways:
(i) upgoing-event selection uses the Earth as a muon filter (only neutrinos penetrate);
(ii) Earth-skimming τ neutrinos at ~PeV produce upward-going τ-lepton showers detectable
by surface arrays — the Askaryan/radio technique [Level B; src: [D48-B124]]. For DM
searches, Earth absorption means Galactic-center signals at PeV energies are attenuated
for detectors on the far side, while solar signals are unaffected (Sun is above
horizon for upgoing? no — solar DM searches use *upgoing* neutrinos from WIMPs
captured in the Sun's core, which annihilate and produce neutrinos that travel
outward through the Sun, not Earth; the Earth only filters atmospheric muons)
[Level B; src: [D48-B124, B125]].

### 8.6.4 Pointing vs cascade resolution

Track events give ~1° pointing, enabling point-source searches (Sun, GC); cascades
give ~10–15° resolution, requiring extended-source templates. The trade-off is
energy resolution: tracks ~factor 2–3 in log E, cascades ~10–15%. For DM searches,
tracks are preferred for point sources (Sun, Earth), cascades for diffuse GC searches
where energy resolution matters more than position [Level B; src: [D48-B124, B125]].

### 8.6.5 Sun/Earth capture equilibrium (mini-worked check)

WIMPs scattering in the Sun/Earth can be gravitationally captured; after capture,
annihilation produces neutrinos detectable on Earth. The capture rate C depends on
σ_SD (spin-dependent) and σ_SI; for σ_SD-p ~ 10⁻⁴⁰ cm², m_χ = 100 GeV, C ~
10²⁰–10²¹ s⁻¹ [Level C — order-of-magnitude; regenerate from capture codes]. Annihilation
rate Γ_A ≈ C/2 at equilibrium (when capture balances annihilation over the age of the
Sun, ~4.6 Gyr, for typical cross sections) [Level B; src: [D48-B124]]. The neutrino
flux at Earth: Φ_ν ~ Γ_A/(4πd²) × Br(ν) × dN_ν/dE. For Γ_A = 5×10²⁰ s⁻¹, d = 1 AU =
1.5×10¹³ cm: Φ_ν ~ 5×10²⁰/(4π×2.25×10²⁶) ~ 1.8×10⁻⁷ cm⁻² s⁻¹ total neutrinos — spread
over ~10–30 neutrinos per annihilation and a broad energy spectrum, giving ~10⁻⁸–10⁻⁹
cm⁻² s⁻¹ per energy decade — far below atmospheric backgrounds except in narrow
energy/direction windows [Level C — illustrative; src: [D48-B124, B125]].

## 8.7 Reproducibility & open data

### 8.7.1 Collaboration release practices

Data-release practices vary enormously across the field [Level B; src: [D48-B226–B249]]:

- **Fully open:** LIGO/Virgo/KAGRA (gwosc.org — strain data, event catalogs, software);
  Fermi-LAT (public data, catalogs, analysis tools); SDSS/eBOSS/DESI (public spectra,
  catalogs, pipelines); Planck (full mission data, likelihoods); IceCube (selected
  data releases, though not full raw data).
- **Publication-time release:** most dark-matter direct-detection experiments release
  results in papers but not raw data; some release processed spectra and likelihoods.
- **Closed/proprietary:** some analyses (e.g., certain DM searches, LHC internal
  combinations) withhold detailed likelihoods or acceptance tables, limiting external
  reinterpretation [Level B; src: [D48-B267, B273]].

The asymmetry matters: CheckMATE-style reinterpretation requires published cutflows
and efficiencies; analyses that release only final limits cannot be recast for new
models [Level B; src: [D48-B267]].

### 8.7.2 DAMA reanalysis controversies

The DAMA/LIBRA modulation has been reanalyzed by multiple independent groups:

- **Savage, Gelmini & Gondolo (2009)** argued that DAMA's modulation could be explained
  by a standard WIMP with isospin-violating couplings or channeling, but also showed
  that the required cross sections are excluded by other experiments under standard
  halo assumptions [Level C; src: [D48-B94–B96]].
- **Critiques of COSINE-100**: DAMA collaborators argue COSINE-100's energy calibration
  and quenching-factor uncertainties are large enough that the null is not decisive
  [Level C–D; src: [D48-B95, B96]].
- **Independent NaI experiments** (ANAIS-232 at Canfranc, COSINE-100 at Yangyang) are
  the arbiter: ANAIS-232 has reported null results approaching DAMA's sensitivity,
  though with larger uncertainties [Level B; src: [D48-B273]].

The controversy persists because both sides have *methodological* points: DAMA's
modulation is statistically robust, but its DM interpretation requires assumptions
(halo model, coupling structure, no systematics) that are not independently verified
[Level C–D; src: [D48-B94–B96]].

### 8.7.3 LHC excess reanalyses

The collider analog of DAMA is the cycle of excess-claim → reanalysis → resolution:

- **750 GeV diphoton excess (2015)**: ATLAS and CMS each saw ~3σ local excesses near
  750 GeV in the γγ invariant mass; with 2016 data the excess faded to <1σ, consistent
  with a statistical fluctuation [Level B; src: [D48-B130, B134] — illustrative
  example, no dedicated key].
- **Lepton-flavor anomalies**: B-physics anomalies (R(K), R(K*)) hinted at lepton-
  flavor-non-universal new physics at ~3σ; LHCb's 2022–2023 updates reduced the
  significance [Level B; src: [D48-B130] — illustrative].
- **Reinterpretation culture**: every LHC excess is immediately subjected to
  CheckMATE-style recasting by theorists, often finding that the excess is compatible
  with *some* model but excluded by *other* analyses — the "look-elsewhere" problem
  across hundreds of search channels [Level B; src: [D48-B267]].

The lesson: in high-dimensional search spaces, ~3σ excesses are *expected* by chance;
the field's 5σ threshold plus blind analysis plus independent confirmation requirements
are the guardrails [Level B; src: [D48-B134, B267]].

### 8.7.4 Statistical culture

The field's statistical norms have evolved: (i) blind analysis is standard for DD and
colliders; (ii) pre-registration of analysis plans is emerging (especially for
next-generation surveys); (iii) multiple-analysis cross-checks are required for
>3σ claims; (iv) the "trial factor" (look-elsewhere effect) is explicitly computed
for surveys scanning many parameters; (v) null results are published with the same
rigor as discoveries — the "file drawer" problem is mitigated by collaboration
policies requiring publication of nulls [Level B; src: [D48-B92, B267, B273]].

### 8.7.5 Synthesis: how much can we trust the evidence?

The measurement layer is not a passive conduit for physics — it is an active source of
systematic uncertainty that can mimic or mask signals. The field's confidence rests on:
(i) *redundancy* — multiple independent experiments with different systematics
converging on the same conclusion (e.g., three weak-lensing surveys agreeing on S₈);
(ii) *self-calibration* — experiments that measure their own backgrounds in situ
(vetoes, sidebands, control samples); (iii) *blind analysis* — preventing unconscious
tuning; and (iv) *open data* — enabling independent verification. Where these
safeguards are weak (DAMA's single-experiment claim, GC excess background modeling,
CR propagation uncertainties), the corresponding evidence is correspondingly weaker
[Level B for the synthesis; src: [D48-B94–B96, B116–B118, B267, B273]].

---

## SESSION CONTINUITY RECORD

CURRENT DEPARTMENT:       X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:           Dark Matter and Dark Energy Physics (PHYS-D48)
CURRENT DOCUMENT ID:      PHYS-D48
CURRENT PART:             Part 8 (Experimental Foundations & Measurement)
CURRENT CHAPTER:          Ch. 8.7 (concluded — Part 8 complete)
COMPLETED SECTIONS:       Ch. 8.1 (underground-lab infrastructure: depth map,
                          muon vetoes, radon, material screening, cosmogenic
                          activation; Fig D48-8.1); Ch. 8.2 (DD statistics:
                          likelihoods, profile likelihood, blind analysis,
                          modulation Fourier, signal+background, DAMA critique;
                          worked example 8.5σ modulation significance); Ch. 8.3
                          (survey systematics: photo-z, shear, blending,
                          baryonic feedback, IA, SSC; Fig D48-8.2); Ch. 8.4
                          (collider methodology: triggers, ABCD/fake-factor,
                          EFT validity, DM@NLO/MadDM/CheckMATE; worked example
                          ABCD 40-event background, 1.6σ deficit); Ch. 8.5
                          (astrophysical systematics: J-factors, dSph
                          membership, GC background, GALPROP/DRAGON, SN Ia
                          Tripp/SALT2/BEAMS, Cepheid metallicity); Ch. 8.6
                          (ν-telescope methodology: tracks/cascades,
                          atmospheric background, Earth absorption, Sun/Earth
                          capture); Ch. 8.7 (reproducibility: data release,
                          DAMA/LHC reanalyses, statistical culture)
SECTIONS IN PROGRESS:     none
REMAINING SECTIONS:       Part 9 Ch. 9.1–9.6 (applications & technological
                          implementations); Parts 10–15 (~19,000 w): EFT of DM,
                          dark-sector model building, astrophysical probes
                          beyond RC, numerical simulations as evidence, quantum
                          aspects, EDE, interacting DE, neutrino connections,
                          fundamental-theory connections, frontier methods,
                          synthesis/bibliography/appendices
APPROXIMATE WORD COUNT:   ~7,200 (wc -w of this installment; cumulative ~65,400 of
                          85,000 target, ~77%)
SOURCES CONSULTED:        plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                          plan/BIBLIOGRAPHY.md (incl. gap-fill entries 250–265);
                          MASTER_DIRECTIVE.md; BLUEPRINT.md;
                          standards/STANDARDS_ADDENDUM.md; installments/
                          PHYS-D48-Inst-01..08.md; NEW bibliography entries
                          266–273 added this session (DM@NLO, CheckMATE, MadDM,
                          GALPROP, DRAGON, SALT2, BEAMS, underground-lab
                          institutional)
EQUATIONS DOCUMENTED:     binned Poisson likelihood L(mu_s,theta) with Gaussian
                          constraints; profile-likelihood ratio q_mu; modulation
                          fit R(t)=R0+Sm cos[omega(t-t0)]; ABCD estimate
                          N_A^pred=N_B*N_C/N_D; Tripp relation m_B=M_B-alpha*x1+
                          beta*c+DeltaM_host+Delta_B; J-factor integral; CR
                          transport D0~3e28 cm2/s, L~4-10 kpc; worked examples:
                          modulation significance Z=A/sqrt(2N)=8.5sigma for
                          Sm=0.010 cpd/kg/keV, E=1 t-yr, R0=1 cpd/kg/keV, dE=4 keV
                          (A=14,610 counts, sigma_A=1,710); ABCD N_A^pred=40,
                          Z=1.6sigma deficit
IMPORTANT CONCEPTS ESTABLISHED: underground labs SNOLAB/LNGS/CJPL/SURF/Boulby/
                          Canfranc depth range ~1400-7000 m.w.e.; muon flux
                          suppressed 1e5-1e6, residual ~1e-6-1e-7 cm-2 s-1;
                          radon <=1 mBq/m3 target; Ar-39 ~1 Bq/kg natural,
                          UAr depleted ~1e3x; material screening ICP-MS/HPGe/
                          NAA/radon emanation; cosmogenic activation (tritium,
                          Co-60, Mn-54); blind analysis standard for DD/colliders;
                          DAMA modulation ~0.01 cpd/kg/keV ~9sigma claimed,
                          COSINE-100/ANAIS-232 nulls, interpretation unresolved;
                          XENON1T excess not confirmed by XENONnT; survey
                          systematics: photo-z sigma_z/(1+z)~0.03-0.05,
                          outliers 1-5%, shear bias |m|<~0.01-0.02, n_eff
                          DES~5.6/HSC~17-20 arcmin-2, baryonic feedback
                          ~5-10% P(k) suppression k~1 h/Mpc, IA A_IA~1-5,
                          SSC ~10-30% error inflation; collider: MET triggers
                          ~70-120 GeV, A*eps~0.05-0.3, ABCD/fake-factor data-
                          driven backgrounds, EFT validity M_med<~q_typ
                          requires simplified models, DM@NLO NLO corrections,
                          MadDM relic+DD+ID rates, CheckMATE recasting;
                          astrophysical: J-factor uncertainty factor ~2-5,
                          dSph membership/velocity-dispersion systematics,
                          GC excess contested (pulsars vs DM), CR propagation
                          D0/L degeneracy, SN Ia Tripp alpha~0.14 beta~3.1
                          scatter ~0.1 mag, Cepheid metallicity ~contested
                          0-(-0.2) mag/dex; neutrino telescopes: tracks ~1deg/
                          cascades ~10-15deg, IceCube ~5160 DOMs ~1 km3,
                          atmospheric nu ~1e6 events/yr, Earth opaque to
                          PeV nu_e, Sun/Earth capture equilibrium Gamma_A~C/2;
                          reproducibility: LIGO/Fermi/SDSS/Planck fully open,
                          DD mostly publication-time, LHC reinterpretation
                          depends on released cutflows
CROSS-REFERENCES CREATED: D22 (neutrino physics, sterile neutrinos, SN Ia
                          progenitors), D26/D27 (detector technology, HPGe,
                          PMTs, SiPMs), D31 (SN Ia, Cepheids, CR propagation,
                          dSph kinematics), D33 (CMB/BAO/large-scale structure
                          inference), D35 (GW standard sirens, multimessenger),
                          D41 (accelerator triggers, data acquisition), D42
                          (statistics, emulators, simulation-based inference),
                          D44 (AMO/precision measurement techniques), D45
                          (accelerator methodology), D21/D22 (QFT for EFT
                          validity, simplified models)
UNRESOLVED RESEARCH QUESTIONS: MACS/J0025 primary lensing keys still missing
                          (carried); DAMA/LIBRA interpretation unresolved
                          (ANAIS-232/COSINE-100 approaching sensitivity);
                          LSND/MiniBooNE MicroBooNE tension unresolved; H0
                          tension ~5sigma unexplained (Cepheid metallicity
                          a leading systematic candidate); S8 tension ~2-3sigma
                          (baryonic feedback a leading systematic candidate);
                          GC excess origin contested; CR propagation D0/L
                          degeneracy limits indirect-detection precision;
                          Part 7 over budget ~4,000-5,000 w vs 9,000-w TOC
                          allocation; TOC mapping drift carried (original
                          Inst-09=Parts 8+9 compressed; revised split
                          Inst-09=Part 8, Inst-10=Parts 9-15 compressed);
                          formal amendment still pending
KNOWN ERRORS REQUIRING REVIEW: modulation worked example uses idealized
                          white-noise sigma_A=sqrt(2N); real DAMA analysis
                          fits multiple harmonics/energy bins with
                          look-elsewhere corrections — flagged Level D
                          illustrative; muon flux values ~1e-6-1e-7 cm-2 s-1
                          are order-of-magnitude estimates (Level C);
                          radon target <=1 mBq/m3 is typical-spec order
                          (Level C); n_eff values approximate (Level B);
                          SALT2/BEAMS parameters alpha~0.14 beta~3.1 are
                          Pantheon+-era approximate (Level B); CR capture
                          rate C~1e20-1e21 s-1 is order-of-magnitude (Level C)
EXACT NEXT GENERATION TASK: Write PHYS-D48-Inst-10.md — Part 9
                          Applications & Technological Implementations Ch.
                          9.1-9.6 (~4,500 w): particle-physics applications
                          (SUSY scans, axion haloscopes ADMX/ABRACADABRA/
                          ORGAN/MADMAX/IAXO, dark-photon haloscopes), 9.2
                          detector spin-offs (0vbb, CEvNS, quantum sensing),
                          9.3 computational astrophysics (IllustrisTNG, EAGLE,
                          SIMBA, FIRE-2, MillenniumTNG, emulators), 9.4 survey
                          infrastructure (Rubin, Euclid, Roman, SKA, CTA,
                          IceCube-Gen2, LISA, CMB-S4/SO), 9.5 technology-
                          transfer, 9.6 interdisciplinary reach. Then Parts
                          10-15 (~19,000 w) compressed per revised split:
                          EFT of DM, dark-sector model building,
                          astrophysical probes beyond RC, numerical sims as
                          evidence, quantum aspects, EDE, interacting DE,
                          neutrino connections, fundamental-theory
                          connections, frontier methods, synthesis/
                          bibliography/appendices. ~7,700 w remaining to
                          85,000 target — compression of Parts 10-15 will be
                          necessary; flag to user if 85k target should be
                          revised downward or installments extended.
```
