---
title: "PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D48-dark-sector/installments/PHYS-D48-Inst-11-EXPANSION.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D48
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 48
domain_title: Dark Matter and Dark Energy Physics
version: "1.1 (series revision; audited prose at VERSION 1.0 preserved)"
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000 (treatise); ~4,000–5,000 (this installment)"
actual_word_count: see wc -w header note in SESSION CONTINUITY RECORD
completion_status: "AUDIT REMEDIATION IN PROGRESS — expansion errata for"
---
# PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS

```
DOCUMENT ID:            PHYS-D48
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          48
DOMAIN TITLE:           Dark Matter and Dark Energy Physics
DOCUMENT TYPE:          Errata — audit-driven expansion installment
VERSION:                1.1 (series revision; audited prose at VERSION 1.0 preserved)
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000 (treatise); ~4,000–5,000 (this installment)
ACTUAL WORD COUNT:      see wc -w header note in SESSION CONTINUITY RECORD
COMPLETION STATUS:      AUDIT REMEDIATION IN PROGRESS — expansion errata for
                        audit finding E-01; re-audit pending
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated
                        per section
PREREQUISITE KNOWLEDGE: Inst-10 Part 10 compressed prose (Ch. 10.1–10.10); Parts
                        5–9 frameworks, equations, and evidence base; audit/
                        PHYS-D48_AUDIT.md Section F
PRIMARY SUBJECTS:       Expanded treatment of Part 10 Advanced & Specialized
                        Topics: NREFT formalism; hidden-sector model building;
                        astrophysical probes beyond rotation curves; simulations
                        as evidence; quantum aspects of bosonic DM; early dark
                        energy; interacting dark energy; neutrino connections;
                        fundamental-theory connections; multimessenger/frontier
                        methods
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md entries [D48-B9–B10, B21, B29–B30,
                        B35–B36, B43–B50, B57–B61, B91–B93, B108–B111, B120–B127,
                        B131–B144, B146–B150, B153–B164, B169–B176, B183–B186,
                        B201–B210, B213–B216, B226, B243, B248, B250–B253,
                        B258–B260]; pending-key topics flagged inline per
                        audit E-04 remediation
KNOWN LIMITATIONS:      Supplements — does NOT replace — Inst-10 Part 10 prose;
                        where this installment and Inst-10 conflict, the later
                        dated errata is authoritative per standards S4. Several
                        advanced topics lack dedicated bibliography keys
                        (NREFT operator-basis primaries, GD-1/stream papers, BH
                        superradiance primaries, SBI/emulator keys, swampland/
                        axiverse primaries, Verlinde) — cited at review level or
                        flagged "pending key" pending the B274+ audit gap-fill
                        round. Parts 11–14 compression (~32–57% under budget)
                        remains a residual E-01 component for optional follow-on
                        errata.
NEXT INSTALLMENT:       Optional Part 11–14 expansion errata; then independent
                        re-audit per standards/AUDIT_PROMPT.md (audit/PHYS-D48_AUDIT.md
                        path to `complete_audited`)
```

**Installment:** PHYS-D48-Inst-11-EXPANSION · **Scope:** Part 10 Ch. 10.1–10.10,
expanded to the research depth the 9,000-word TOC allocation intended · **Audit
driver:** ERRATA E-01 (MAJOR — Part 10 at ~44% of budget; author-sanctioned
remedy is a dated expansion installment, not silent rewriting of audited prose,
per `standards/STANDARDS_ADDENDUM.md` S4). **Evidence classification:** Level A–E
tags inline per S2; citations use `[D48-Bnn]` keys resolving to
`plan/BIBLIOGRAPHY.md` (273 entries at write time; B274+ gap-fill round in
progress in parallel — where a needed key is absent, the citation is given by
topic name and flagged **[pending key]** rather than fabricating an identifier).

**Conventions.** Throughout, "Inst-10 §10.x" refers to the compressed prose in
`installments/PHYS-D48-Inst-10.md` lines 573–1024. This installment develops the
formalism, equations, landmark results, status, and open questions for each
compressed subsection; it cross-references rather than restates Inst-10. New
material is marked where it adds equations or results not present in Inst-10.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS (EXPANDED)

## 10.1 Effective field theory of dark matter — the operator basis in full

*(Expands Inst-10 §10.1, lines 581–605.)*

The NREFT program [pending key: canonical operator-basis references — An &
Pospelov 2010; Fitzpatrick, Haxton, Katz, Lubbers & Xu 2012; Fan, Reece & Wang
2010; review-level coverage via B110] organizes all DM–SM interactions below the
electroweak scale into Galilean-invariant operators built from the DM velocity
**v**, the momentum transfer **q**, and the nucleon spin **s**_N. The leading
velocity-independent basis contains fifteen operators O_1…O_15; a next-to-leading
order (NLO) basis adds operators carrying explicit v² or q²/m²_N factors. The
canonical examples used in phenomenology are:

- **O_1** = 1_χ 1_N — spin-independent (SI) contact;
- **O_3** = i **s**_χ · (**q**/m_N × **v**_⊥) — momentum-dependent SI;
- **O_4** = **s**_χ · **s**_N — spin-dependent (SD);
- **O_5** = i **s**_χ · (**q**/m_N × **v**_⊥)(**q**/m_N); **O_7** = **s**_N ·
  **v**_⊥ — velocity-suppressed SD;
- **O_10**, **O_11** = i **s**_χ · (**q**/m_N), i **s**_N · (**q**/m_N) —
  momentum-dependent SD (relevant for pseudo-scalar/pseudo-vector mediators);
- **O_12**–**O_15** — interference operators between SI and SD structures.

Two features of the basis matter for interpretation. First, several operators
are related by equations of motion and field redefinitions — the basis is not
unique, and "operator counting" in the literature varies; consistency requires
specifying which basis convention is used [Level B; framework pending key].
Second, **Hermiticity and Galilean invariance** restrict which combinations
appear; the velocity-suppressed operators generically carry an extra factor of
v²/c² ≈ 10⁻⁶–10⁻⁵ relative to O_1 for halo velocities, which is why SI limits
dominate unless the UV model *only* populates the suppressed operators [Level B].

The differential recoil rate for operator i takes the schematic form

  dR_i/dE_R ∝ (ρ_χ/m_χ) (1/m_N) ∫_{v>v_min} d³v f(**v**) v |M_i|²,

with |M_i|² ∝ c_i²(q²) × F_i(E_R), where c_i(q²) are the Wilson coefficients —
themselves functions of momentum transfer — and F_i the nuclear response
functions (longitudinal/transverse) tabulated for standard targets [Level B;
src: B91–B93, B110, B268]. For a heavy mediator, c_i → constant and the rate
reduces to the standard contact form of Inst-04 §4.3; for a light mediator of
mass m_med, c_i(q²) ∝ 1/(q² + m²_med) introduces a form factor that reshapes
the spectrum — enhancing high-q recoils and, for m_med ≲ 100 MeV, shifting
sensitivity toward low WIMP masses where contact-operator limits are weak
[Level B; src: B110, B208].

**Landmark results.** (i) The realization that collider mono-X, DD, and ID
limits can be compared *on the same Wilson-coefficient plane* — the "dark
matter EFT" matching program — which showed that large regions of naive WIMP
parameter space were already excluded by the combination of searches [Level B;
src: B110, B134–B135, B268]. (ii) The neutrino-floor analysis within EFT:
because different operators have different spectral shapes, momentum-dependent
operators can remain accessible *below* the SI neutrino floor — the floor is
operator-dependent, not a universal wall [Level B; src: B108–B110]. (iii)
Global fits recasting all published DD limits onto ~14-operator bases
(e.g., DDCalc-class tools; primary keys **[pending key]**) find that
momentum-dependent couplings reopen parameter space at m_χ ≲ 10 GeV and near
the floor at all masses [Level B; src: B110].

**Current status and open questions.** The framework is mature at leading order;
the open questions are: (a) systematic EFT truncation error — the expansion in
q·r_N and v² is reliable to ~10–20%, and next-to-leading-order matching is
incomplete for several operators; (b) halo-model degeneracy — velocity
integrals depend on the local velocity distribution f(**v**), and NREFT limits
must be quoted jointly with halo assumptions; (c) which operators are actually
populated is UV-dependent — the EFT's power is comparability, not prediction
[Level B; src: B110].

## 10.2 Dark-sector model building — portals, thresholds, and relic mechanisms

*(Expands Inst-10 §10.2, lines 607–662.)*

### 10.2.1 The portal taxonomy with signatures

The hidden-sector paradigm [Inst-10 §10.2.1; src: B133, B210] systematizes
beyond-WIMP constructions by the renormalizable or marginal operator that
connects the hidden sector to the SM. The four canonical portals, with their
experimental reach as of 2026:

- **Vector portal** — kinetic mixing L ⊃ −(ε/2) F′_μν F^μν, giving the dark
  photon A′ a millicharge εe to SM fermions. Reach: NA64 covers m_A′ ≈ 10 MeV–
  few hundred MeV with ε ≳ 10⁻⁵–10⁻⁴; BaBar/Belle II cover ε ~ 10⁻³–10⁻² up to
  ~10 GeV; light-shining-through-wall (LSW) and beam-dump experiments cover
  lower masses [Level B; src: B131–B133, B208].
- **Higgs portal** — λ φ²H†H mixing; signatures are invisible Higgs decays
  (Br(h→inv) constrained to ≲ 20–30% by global fits, direct searches pushing
  toward ~10%), exotic Higgs decays h→AA′, and scalar-mediated DD with
  σ_SI ∝ λ² m_N⁴/m_h⁴ suppressed by light-mediator form factors [Level B; src:
  B133, B210].
- **Axion portal** — a F F̃ and a G G̃ couplings; signatures span haloscopes
  (ADMX-class, B43–B46 reviews), helioscopes (IAXO), and stellar cooling
  (RGB stars, white dwarfs, supernova 1987A) which constrain g_aγγ and
  g_ae across 10⁻¹⁰–10⁻⁷ eV mass ranges [Level B; src: B43–B46, B226].
- **Neutrino portal** — L H N heavy-singlet mixing; connects to §10.8 and to
  neutrino-oscillation anomalies [Level B; src: B47–B48, B210].

A fifth, non-renormalizable, class — **heavy charged mediators** (e.g., a
co-annihilating charged partner, as in supersymmetric constructions) — produces
collider signatures qualitatively different from portals (disappearing tracks,
soft leptons) and is treated in Part 9 §9.1 [Level B; src: B62–B63, B134].

A hidden sector is not automatically viable: it must satisfy early-universe
constraints — ΔN_eff bounds from BBN and CMB limit extra relativistic
degrees of freedom to ΔN_eff ≲ 0.2–0.3 [Level A for the bound; src: B21,
B226], and a dark-sector thermal bath generically contributes to it unless the
hidden temperature is lower (T_dark/T_SM ≲ 0.5–0.7) or the sector never
thermalizes [Level B; src: B133, B210]. This is the main reason "hidden
sector" does not mean "arbitrary new physics": the cosmological portal is at
least as constraining as the laboratory one [Level B].

### 10.2.2 Threshold models — inelastic, exothermic, endothermic

*(Develops Inst-10 §10.2.2.)* The key kinematic quantity is the minimum WIMP
speed required for a transition χ_1 + N → χ_2 + N with mass splitting
δ = m_2 − m_1. Energy-momentum conservation gives the threshold

  v_min(E_R) = (1/√(2 m_N E_R)) · |(m_N E_R/μ_χN) + δ|,

with μ_χN the DM–nucleus reduced mass. Three regimes follow [Level B;
src: B110, B136]:

- **Endothermic (δ > 0, inelastic)**: v_min has a floor v_min ≈ √(2δ/μ_χN)
  independent of E_R — low-velocity environments (dwarf spheroidals, the local
  halo's slow tail) are depleted while high-velocity regions (Galactic Center,
  cluster cores) are enhanced. This velocity *selectivity* is the model's
  signature: it can suppress dSph signals while allowing GC signals.
- **Exothermic (δ < 0)**: the de-excitation releases |δ| of energy; v_min can
  vanish entirely for down-scattering into a lighter state, opening scattering
  at arbitrarily low velocity and shifting the recoil spectrum to *negative*
  effective thresholds — populating parameter space below the elastic floor
  [Level B; src: B136].
- **Endothermic-invisible**: the up-scattering variant relevant to solar
  capture and cosmic-ray up-scattering, where the energy budget must come from
  the environment rather than the DM kinetic energy [Level C–D; src: B136].

**Worked example 10.1 (inelastic threshold — unit check).** Take m_χ = 100 GeV,
m_N = 131 GeV (Xe), δ = +50 keV (typical iDM splitting). The minimum speed for
zero-momentum-transfer scattering is v_min ≈ √(2δ/μ), with μ =
(100×131)/(100+131) ≈ 56.7 GeV:

  v_min = √(2 × 5.0×10⁻⁸ GeV / 56.7 GeV) = √(1.76×10⁻⁹) = 4.2×10⁻⁵ c
        ≈ 12.6 km/s.

  **Unit check:** δ and μ are both energies (GeV); δ/μ dimensionless; √(2δ/μ)
is a velocity in units of c — converted via c = 3×10⁵ km/s. Consistent.
  **Interpretation:** a 12.6 km/s floor excludes the slowest halo tail but
  leaves most of the Maxwellian (v_rms ~ 220 km/s) — i.e., δ ~ 50 keV is a
  *mild* threshold. For δ = 1 MeV the floor rises to √(20×) ≈ 56 km/s, and for
  δ = 100 MeV to ~560 km/s — approaching the halo escape velocity, which
  would essentially switch the signal off except in the fastest substructures
  or near the GC [Level B; src: B110, B136]. The DAMA/LIBRA modulation was once
  fitted by iDM with δ ~ 100 keV at m_χ ~ 50–100 GeV; that specific fit is now
  excluded by null results (COSINE-100, B96), but the kinematic framework
  remains the standard tool for threshold-model scans [Level B; src: B94–B96,
  B110].

### 10.2.3 SIMPs, ELDER, and strongly interacting DM

*(Develops Inst-10 §10.2.3.)* The SIMP mechanism [B207; review via B136, B210]
replaces 2→2 annihilation with a 3→2 number-changing process χχχ → χχ (mediated
by a dark-sector contact interaction). The relic abundance then scales as

  Ω_SIMP h² ∝ 1/⟨σ_{3→2} v²⟩,

so achieving Ωh² ≈ 0.12 requires a *large* self-interaction cross section —
σ_{3→2}/m_χ ~ 10⁻³–10⁻¹ cm²/g-scale self-couplings, i.e., a strongly coupled
dark sector with α_d ~ O(0.1–1) [Level B; src: B207]. The same self-coupling
that sets the relic density generically predicts σ/m ~ 0.1–10 cm²/g — the
range astrophysically interesting for small-scale structure (§10.4) — which is
the SIMP program's central appeal and its main vulnerability: cluster-scale
constraints (σ/m ≲ 1 cm²/g at v ~ 1000 km/s, Inst-10 §10.3.4) pressure the same
coupling, favoring *velocity-dependent* self-interactions [Level B; src: B139,
B207]. BBN and CMB constraints on dark radiation further restrict SIMP
parameter space [Level B; src: B210].

The **ELDER** (Elastically Decoupling Relic) mechanism [pending key: primary
ELDER reference — Lee, Ho, Keung; review via B136, B210] operates differently:
DM stays in kinetic equilibrium with the SM bath through *elastic* scattering
after its number-changing annihilations freeze out, so the relic abundance is
set by the annihilation rate at kinetic decoupling rather than at chemical
decoupling. The result is naturally light DM (sub-GeV to GeV) whose direct-
detection rate is suppressed by the small momentum transfer — a candidate class
that threads between WIMPs and FDM [Level B; src: B136, B210].

### 10.2.4 Asymmetric, milli-charged, and decaying DM

*(Develops Inst-10 §10.2.4.)* **Asymmetric DM** postulates a conserved dark
quantum number, so DM and anti-DM do not annihilate today — the relic density
is set by an initial asymmetry η_DM, exactly parallel to baryogenesis. The
observed coincidence Ω_DM/Ω_b ≈ 5.4 suggests η_DM/η_b ~ O(1–10) for
m_DM ~ 5–10 GeV [Level B; src: B61, B136]. Consequences: zero annihilation
signal (the GC excess and dSph γ-ray limits are automatically satisfied),
preserved direct-detection signal, and a natural target for baryogenesis-
analog model building (dark sphalerons, ADM from confining dark sectors)
[pending key: ADM reviews — e.g., Zurek 2014; review-level via B136]. The
asymmetric hypothesis is *not* an alternative to detection — it relocates the
"WIMP miracle" coincidence from ⟨σv⟩ tuning to asymmetry tuning, a different
but not obviously better fine-tuning problem [Level B].

**Milli-charged particles** carry charge εe with ε ~ 10⁻³–10⁻¹⁵. Constraints are
strongest from: (i) beam dumps — E137 [B132] and NA64 [B131] exclude ε ≳ 10⁻⁴
over much of the MeV–GeV mass range; (ii) stellar cooling — red-giant and
horizontal-branch stars exclude ε ≳ 10⁻¹³–10⁻¹⁴ for m_χ ≲ 100 MeV
[Level B; review-level, keys via B133]; (iii) CMB spectral distortions and
recombination for the lightest masses [Level B; src: B226]. **Decaying DM**
(τ ~ 10²⁶–10²⁸ s) produces featureless continua plus possible lines; the 3.5 keV
line claims [B259, B260] remain contested with eROSITA non-confirmation
[Level C–D; src: B259–B260].

## 10.3 Astrophysical probes beyond rotation curves

*(Expands Inst-10 §10.3, lines 664–725.)*

### 10.3.1 Ultra-diffuse galaxies — the contested frontier

UDGs [B138, B193] test DM models through their extreme M/L ratios, but the
program's flagship claims are contested and must be graded carefully. The
claimed "dark-matter-free" galaxies NGC 1052-DF2 and DF4 [pending key: van
Dokkum et al. 2018/2019 primaries] have been challenged by independent distance
and kinematic analyses and by tidal-stripping scenarios that can produce
apparent DM deficiency in CDM [Level C–D; src: B138]. The claimed "baryon-only"
rotation curve of AGC 114905 [pending key: Mancera Piña et al. 2022] was
countered by re-analyses finding the HI kinematics consistent with a cored DM
halo [pending key; Level C–D]. Dragonfly and VST surveys continue to find UDGs
with normal DM fractions [Level B; src: B138]. **Status:** UDGs are valuable
precisely because they sit at the regime where feedback, SIDM, and MOND-like
modifications make *different* predictions — but every individual UDM claim
requires independent replication before entering the evidence ledger [Level B
for the method; Level C–D for specific claims].

### 10.3.2 Strong-lensing substructure — the statistical program

Flux-ratio anomalies in quadruply-imaged quasars and perturbations of giant
arcs probe subhalos in the 10⁶–10⁹ M_⊙ range — below direct-imaging resolution
but above the atomic-DM cutoff [Level B; src: B9, B10]. The CDM prediction is a
subhalo mass function dn/dM ∝ M^{−1.9±0.1} extending to the free-streaming
cutoff; observed anomaly statistics are broadly consistent, though line-of-sight
halos (not bound substructure) contribute a significant contaminating
population that must be modeled jointly [Level B; src: B9, B10]. Current
samples are small (~10–20 clean systems); LSST and Roman will expand this to
hundreds of systems, converting substructure lensing from anecdote to
statistics [Level B for the forecast; src: B29, B30]. The Bullet Cluster
[B6–B7] and MACS J0025 [review-level B9] remain the canonical individual
detections; the MACS primary-lensing keys remain absent (audit E-03, pending
B274+).

### 10.3.3 Stellar streams — seismology of the subhalo population

Streams are density wakes of tidal debris; encounters with subhalos of mass
10⁵–10⁸ M_⊙ produce gaps, spurs, and velocity offsets whose statistics encode
the subhalo mass function [Level B; src: B137, B138]. GD-1 and Palomar 5 are
the benchmark systems [pending key: Bonaca et al. stream-gap primaries]. The
critical methodological point, developed since Inst-10: **baryonic perturbers
are degenerate with DM subhalos** — the Milky Way bar, spiral structure, and
especially the LMC's recent infall produce gaps and fan-like features
indistinguishable from subhalo impacts in single-stream analyses [Level B;
pending key: Erkal & Belokurov LMC perturbation papers]. Stream analyses must
therefore be hierarchical: model the smooth+baryonic time-dependent potential
first, then search for residuals attributable to subhalos. Current constraints
on the 10⁵–10⁷ M_⊙ subhalo population from stream gap statistics are consistent
with CDM but weaker than lensing at the high-mass end [Level B; src: B137,
B138].

### 10.3.4 Dynamical friction and SIDM — velocity-dependent cross sections

Dynamical friction in SIDM is modified because self-interactions thermalize
subhalo cores, reducing the drag and increasing subhalo survival in cluster
environments relative to CDM cusps [Level B; src: B139, B140]. The cleanest
observable remains the spatial offset between the collisional galaxy
component and the collisionless DM component in merging clusters: the Bullet
Cluster [B6, B7] and the MACS train-wreck systems [B9] give σ/m ≲ 1–2 cm²/g at
v ~ 1000–4000 km/s, while dwarf-galaxy cores prefer σ/m ~ 0.5–5 cm²/g at
v ~ 30–100 km/s — motivating **velocity-dependent SIDM** (e.g., a light
Yukawa mediator with m_med ~ 10–100 MeV giving σ ∝ 1/v⁴ at low v) as the
phenomenologically favored class [Level B; src: B139, B206]. Abell 3827's
claimed offset [B262] was weakened by reanalysis [B263] — the method works but
the flagship case is unresolved [Level C–D]. A second SIDM signature —
**gravothermal core collapse**: sufficiently large σ/m drives halo cores to
contract after several relaxation times, producing dense central objects
("dark gravothermal catastrophe") that could mimic intermediate-mass BHs
[pending key: Balberg & Shapiro / recent core-collapse literature; Level B for
the mechanism].

### 10.3.5 BH–DM constraints

Adiabatic growth of a BH at a halo center produces a DM "spike" ρ ∝ r^{−γ}
with γ ≈ 2.25–2.5 for an NFW initial profile [Level B; pending key: Gondolo &
Silk 1999-class references]. Self-interactions erase the spike on the
relaxation timescale; annihilating DM creates a saturated core ρ_sat ∝
(⟨σv⟩/m_χ)^{−1/2}. Stellar-kinematic data near Sgr A* (S-stars, GRAVITY) and
M87* (EHT shadow) constrain the DM density at parsec–milliparsec scales,
currently at the level of excluding the most extreme spike scenarios but not
yet competitive with other probes [Level C–D; src: B137, B155]. Future
precision astrometry and extreme mass-ratio inspirals (EMRIs) in LISA could
detect spike-induced orbital precession — a genuinely new probe channel
[Level C–D; src: B155, B160].

## 10.4 Numerical simulations as evidence

*(Expands Inst-10 §10.4, lines 727–780.)*

### 10.4.1 Halo mass functions — calibration and universality

The halo mass function dn/dlnM is the field's most quantitatively robust
simulation product. The Sheth–Tormen form [B149] and the Tinker et al.
calibration [pending key; Level A for ~5% accuracy] describe the multiplicity
function with parameters fit to ~1% in the range 10¹⁰–10¹⁵ M_⊙ at z ≲ 2. Its
near-universality — weak residual dependence on cosmology beyond σ(M) — is
itself a nontrivial result of hierarchical structure formation [Level A–B;
src: B146–B150]. The subhalo mass function within hosts follows

  dn/dM_sub ∝ (M_sub/M_host)^{−1.9} (1 + z)^{α},  α ≈ 0.1–0.2,

resolved in modern suites (MillenniumTNG-class; keys via B141–B144 reviews)
to M_sub ≳ 10⁵–10⁶ M_⊙, limited by particle mass and force resolution
[Level B; src: B141–B144].

### 10.4.2 SIDM simulations — core formation and collapse

Rocha et al. [B140] and successors established that constant σ/m ~ 1 cm²/g
produces kpc-scale cores in dwarf halos; the core radius scales roughly as
r_core ∝ √(σ/m)·σ_v·t_relax^{1/2} for the thermalization regime, with
velocity-dependent models (vdSIDM, σ ∝ 1/v⁴) reproducing both dwarf cores and
cluster limits [Level B; src: B139, B140]. Two frontier results: (i)
**gravothermal core collapse** — halos with σ/m above a mass-dependent
threshold undergo runaway central contraction after ~10–50 relaxation times,
offering an explanation for the densest dwarf remnants and possible IMBH
seeds [pending key; Level B]; (ii) SIDM subhalo populations differ from CDM
in survival and spatial distribution, with direct implications for the §10.3
probes [Level B; src: B140].

### 10.4.3 The baryonic feedback degeneracy — status of the discriminator

The core problem of small-scale tests is that FIRE-2 [B144], EAGLE [B142], and
SIMBA [B143] all produce dark-matter cores in dwarf galaxies through repeated
SN-driven potential fluctuations, with core sizes correlating with the
stellar-to-halo mass ratio — while SIDM cores correlate with velocity
dispersion instead [Level B; src: B137, B141–B144]. Proposed discriminators:
(i) core–stellar-density correlation (feedback) vs core–σ_v correlation
(SIDM); (ii) SIDM predicts offsets between stellar and DM centroids in
merging systems that feedback does not; (iii) ultra-faint dwarfs with
M_*/M_halo ≲ 10⁻³ should be essentially feedback-free — any cores there are
purely gravitational [Level B; src: B137, B138]. The degeneracy is not yet
broken; it is the principal reason small-scale anomalies remain Level B–C
rather than Level A evidence [Level B; src: B137].

### 10.4.4 Missing satellites — resolution status

The missing-satellites problem is now largely understood as a detection-
threshold problem: DES, DELVE, and Pan-STARRS discoveries have raised the MW
satellite census to ~60–70 objects with the luminosity function still rising
at M_V ≳ −4 [Level B; src: B137, B138]. "Too-big-to-fail" — the apparent
absence of the most massive predicted subhalos — persists as a genuine but
weakened anomaly, addressable by either feedback-driven star-formation
suppression in massive subhalos or SIDM [Level B; src: B137, B141–B144].
The planes-of-satellites problem (coherent orbital planes of MW satellites)
remains the most CDM-challenging anomaly, with the LMC-infall scenario
providing a plausible CDM explanation [Level C–D; pending key: orbital-
pole correlation literature]. Overall: small-scale tensions have shifted from
"crisis" to "precision test" status [Level B; src: B137].

## 10.5 Quantum aspects of dark matter

*(Expands Inst-10 §10.5, lines 782–846.)*

### 10.5.1 The Schrödinger–Poisson regime

For ULAs/FDM (m ~ 10⁻²²–10⁻²¹ eV), the phase-space density exceeds the
quantum bound everywhere relevant, and the DM is a classical complex scalar
obeying the Schrödinger–Poisson system [Level A for the framework; src: B50]:

  iħ ∂ψ/∂t = −(ħ²/2m)∇²ψ + mΦψ,   ∇²Φ = 4πG(m|ψ|² − ⟨ρ⟩).

Three phenomena follow [Level B; src: B50, B226]: **granulation** — interference
of wave modes produces order-unity density fluctuations on the de Broglie
scale, acting as a time-dependent gravitational perturber for embedded
structures (dwarf-galaxy heating constrains m ≳ 10⁻²¹ eV in some analyses
[Level C–D]); **solitons** — ground-state BEC cores with profile
ρ(r) = ρ_c/(1 + (r/r_c)²)², embedded in an NFW-like halo; and **vortices** —
quantized circulation if the field carries angular momentum.

The soliton scaling is the key quantitative result: simulations [pending key:
Schive, Chiueh & Broadhurst 2014-class; review via B50, B226] give the soliton
mass–halo-mass relation M_sol ∝ m_a^{−1} M_h^{1/3} and core radius
r_c ∝ m_a^{−1} M_h^{−1/3}, producing a tight, testable correlation between
central density and halo mass [Level C–D for the specific relation]. The
Lyman-α forest constrains m_a ≳ 2–3×10⁻²¹ eV (95% CL, Irsic et al.-class
analyses; review via B50) — squeezing FDM into a narrow surviving window
m_a ~ 2–20×10⁻²¹ eV [Level B; src: B50, B226].

### 10.5.2 BH superradiance — the "gravitational atom"

*(Develops Inst-10 §10.5.4.)* A rotating BH is unstable to bosonic fields whose
Compton wavelength matches the horizon scale: modes with ω < m Ω_H extract
rotational energy exponentially, forming a macroscopic boson cloud — the
"gravitational atom" [Level B; pending key: Brito, Cardoso, Pani review;
src: B155]. The instability requires the dimensionless coupling

  Mμ ≡ GM m_b/(ħ c) ≈ 0.1–0.5

for optimal growth; the maximum growth rate Γ_max ~ 10⁻⁷–10⁻⁶ (GM/c³)^{−1}
occurs for the fastest-growing mode (typically l = m = 1) [Level B; src:
B155]. The cloud evolves through superradiant growth → saturation at
~10% of BH mass → level transitions emitting **continuous GWs** at frequency
set by the hydrogen-like bound-state spectrum, plus a spin-down of the BH
that imprints a gap in the observed spin distribution [Level B; src: B155].

**Worked example 10.2 (superradiance coupling — unit check).** For a stellar-
mass BH M = 30 M_⊙ = 6.0×10³¹ kg and boson mass m_b = 10⁻¹² eV/c²
(= 1.78×10⁻⁴⁸ kg):

  Mμ = (6.674×10⁻¹¹)(6.0×10³¹)(1.78×10⁻⁴⁸) / [(1.055×10⁻³⁴)(3.00×10⁸)]
     = 7.13×10⁻²⁷ / 3.16×10⁻²⁶ ≈ 0.23.

  **Unit check:** numerator G·M·m has units m³ kg⁻¹ s⁻² · kg · kg = kg·m³/s²;
  denominator ħc has units kg·m³/s² — dimensionless. ✓
  Mμ ≈ 0.23 lies in the optimal superradiant window: a 30 M_⊙ BH is a
  near-ideal superradiance target for 10⁻¹² eV bosons. The gravitational-atom
  level spacing gives transition frequencies f ~ (Mμ)²·(m_b c²/h)·O(10⁻²)
  ~ 10⁻²–10⁻¹ Hz for these parameters — accessible to DECIGO-class and
  marginally to LISA at the low-frequency end, while ground-based detectors
  probe heavier bosons (m_b ~ 10⁻¹¹–10⁻¹³ eV) against heavier BHs
  [Level B; src: B154, B155]. Current LVK spin-distribution analyses place
  tentative bounds on m_b in the 10⁻¹³–10⁻¹² eV range but are not yet
  decisive; LISA EMRI/MBH observations will extend reach to
  m_b ~ 10⁻¹⁹–10⁻¹⁷ eV [Level B for the program; src: B154, B155].

### 10.5.3 FDM galaxy formation — status

FDM simulations robustly predict soliton cores plus granular outer halos;
tension points are the soliton–halo relation normalization and the predicted
vortex/quantum-pressure signatures in the outer halo [Level C–D; pending
key: Schive et al. 2014+; Mocz et al. 2017+]. Observational status: central
densities of dwarf galaxies are broadly consistent with FDM cores but do not
uniquely select FDM over SIDM/feedback (§10.4.3) [Level B; src: B50, B137].

## 10.6 Early dark energy — formalism and constraints

*(Expands Inst-10 §10.6, lines 848–868.)*

The canonical EDE model [B36] uses an axion-like scalar with
V(φ) = m²f²[1 − cos(φ/f)]ⁿ, n = 3. Before the critical redshift z_c ~
3000–4000, Hubble friction freezes φ at the top of the potential
(w_eff ≈ −1); as H drops, φ rolls, oscillates, and its cycle-averaged
equation of state becomes w ≈ 0 — the field behaves like matter and dilutes
relative to Λ [Level B; src: B35, B36]. The energy fraction
f_EDE(z) = ρ_EDE/ρ_tot peaks near z_c at a few–ten percent.

The H₀ mechanism is geometric: CMB data fix the angular sound horizon
θ_s = r_s/D_A, where the physical sound horizon

  r_s = ∫_{z_rec}^∞ c_s(z)/H(z) dz

is reduced because EDE raises H(z) in the pre-recombination window. For
f_EDE ~ 0.1, r_s shrinks by ~2–4% [Level B; src: B35, B36], which — at fixed
θ_s — forces a larger D_A and hence larger H₀. Quantitatively, resolving the
SH0ES–Planck gap (67.4 → 73.0 km/s/Mpc, +8.3%) requires pushing the model to
its edge: f_EDE ~ 0.1–0.15 with z_c tuned near recombination [Level B; src:
B21, B35, B36].

**Landmark results and status.** Poulin, Smith, Karwal & Kamionkowski
[B36] showed the mechanism works in principle; subsequent analyses including
ACT/SPT small-scale CMB data tightened the allowed fraction — current
Planck+BAO+SNe constraints give f_EDE ≲ 0.1 at 95% CL in the canonical model,
and including CMB lensing/ACT data pushes lower [Level B; src: B35, B36]. The
"triggered" variant — NEDE-class models where a dark-sector phase transition
rapidly converts vacuum energy into the EDE field [pending key: NEDE primary
references — e.g., Alexander et al. 2023-class; review-level via B35] — is
more theoretically motivated but less constrained [Level C–D]. S8 provides a
cross-check: EDE that raises H₀ tends to also raise σ8, potentially worsening
the S8 tension — a live consistency test [Level B; src: B35, B213]. Open
questions: the coincidence between z_c and recombination (a "why now"
problem for the early epoch), embedding the scalar in a UV-complete theory
under swampland constraints (§10.9.2), and whether Stage-IV data will detect
or exclude the damping-tail signature [Level B; src: B28–B30, B161, B164,
B214].

## 10.7 Interacting dark energy — coupling formalism

*(Expands Inst-10 §10.7, lines 870–890.)*

IDE introduces a non-gravitational energy-momentum exchange Q between the DE
field and DM (or baryons). The conservation equations become

  ∇_μ T^{μν}_{(i)} = Q^{ν}_{(i)},   Σ_i Q^{ν}_{(i)} = 0,

with Q parameterized as Q = ξ H ρ_c (energy exchange, ξ constant) or
Q^ν ∝ u^ν_{(c)} (momentum exchange). The DM continuity equation gains a
source term ξHρ_c, modifying ρ_c(z) ∝ a^{−3+ξ}-ish and shifting both the
background expansion and the linear growth rate f(z) = dlnD/dlna [Level B;
src: B183–B185].

The critical technical result is the **perturbation instability**: for constant
w_DE and energy-exchange couplings, super-horizon DE perturbations grow
unstably when ξ exceeds a w-dependent threshold, so viable IDE models require
either (i) coupling proportional to ρ_DE rather than ρ_c, (ii) momentum
exchange, or (iii) |ξ| ≲ O(0.01–0.1) [Level B; src: B183–B185]. Observationally,
IDE can mimic w(z) ≠ −1 in the background while differing in RSD and lensing —
the degeneracy is broken only at the perturbation level, which is why current
constraints are weak: |ξ| ≲ 0.05–0.1 at 95% CL across most parameterizations
[Level B; src: B184, B185]. DESI's mild w(z) evolution hints [B26-class;
via B164 forecasts] have motivated IDE fits that improve χ² marginally but
require fine-tuned couplings [Level B; src: B183–B185]. Stage-IV surveys
(Euclid RSD+lensing tomography, B164; Rubin, B29) are forecast to reach
ξ ~ 0.01 — either detecting a coupling or relegating IDE to a subdominant
correction [Level B].

## 10.8 Neutrino connections — masses, N_eff, and anomalies

*(Expands Inst-10 §10.8, lines 892–931.)*

The cosmological neutrino sector connects to dark matter at three levels
[Inst-10 §10.8; developed here].

**Masses.** Planck+BAO+LSS give Σm_ν < 0.12 eV (95% CL) [Level A; src: B21],
which — combined with oscillation data requiring Σm_ν ≥ 0.06 eV (normal
ordering) — leaves a narrow allowed band that will be decisively tested by
CMB-S4+Euclid forecasts reaching σ(Σm_ν) ~ 0.02–0.03 eV [Level B; src: B161,
B164]. Laboratory complementarity: KATRIN's endpoint sensitivity (~0.2–0.45 eV
effective mass reach) and Project-8-style CRES techniques are the direct-detection
counterparts [Level B; pending key: KATRIN first-result paper — tritium
endpoint analyses]. The hierarchy (NO vs IO) shifts the minimum Σm_ν between
~0.06 and ~0.10 eV — a target within next-generation cosmological sensitivity
[Level B].

**N_eff as a dark-sector portal.** Any light relic (sterile neutrino, dark
radiation, ALP) contributes ΔN_eff = (8/7)(11/4)^{4/3} ρ_rel/ρ_γ per species.
Planck constrains ΔN_eff ≲ 0.2–0.3 (95% CL) [Level A; src: B21, B226], which
translates into upper bounds on hidden-sector temperatures
(T_dark/T_SM ≲ 0.5–0.7) or forbids thermalized dark radiation entirely —
the same constraint that disciplines §10.2 model building [Level B; src:
B210]. An anomalous N_eff > 3.04 would be indirect evidence for new light
degrees of freedom; current data are consistent with the SM value
N_eff = 2.99–3.04 within ~0.1–0.2 [Level B; src: B21, B226].

**The eV anomaly.** LSND [B250, B251] and MiniBooNE [B252, B253] excesses at
Δm² ~ 1 eV² persist as Level C–D anomalies; the combined 3+1 fit [B253] is
the most stringent test and remains in mild tension with MicroBooNE's null
channels. The cosmological obstruction is severe: fully thermalized eV-scale
sterile neutrinos contribute ΔN_eff ≈ 1, excluded at many σ unless produced
with a large lepton asymmetry (Shi–Fuller resonant production [B48] remains
the escape route) or diluted by late entropy injection [Level C–D; src:
B47, B48, B250–B253]. The reactor (Daya Bay, NEOS) and Gallium (BEST)
anomalies [pending key: BEST/SAGE/GALLEX primaries] point the same direction
at lower significance. Resolution path: combined short-baseline program
(SBN at Fermilab, JSNS², PROSPECT) plus cosmological ΔN_eff precision from
CMB-S4 [Level B for the program].

## 10.9 Fundamental-theory connections

*(Expands Inst-10 §10.9, lines 933–977.)*

### 10.9.1 Axion quality problem — sharpened

The strong-CP solution requires the PQ symmetry to be broken at f_a ~
10⁹–10¹² GeV with no Planck-suppressed symmetry-breaking operators of
dimension ≲ 10. Quantitatively, an operator (φ/M_pl)ⁿ shifts the axion
potential minimum by δθ ~ (f_a/M_pl)^{n−4}; protecting θ̄ ≲ 10⁻¹⁰ requires
n ≳ 9–12 depending on f_a — i.e., the PQ symmetry must be accidental to very
high order or gauge-protected [Level B; src: B43–B46, B226]. Proposed
resolutions — clockwork/axion-quality mechanisms, composite PQ sectors,
extra-dimensional locality — are themselves constrained by the axiverse
prediction that string compactifications generically produce O(10–10³) ALPs
with a roughly log-uniform mass spectrum [Level B for the axiverse; Level
C–D for specific quality mechanisms; pending key: Kachru, McAllister &
Torres review on axiverse/swampland].

### 10.9.2 Swampland conjectures — status as of 2026

The refined de Sitter conjecture, |∇V|/V ≳ c ~ O(0.1–1) in Planck units,
would exclude stable de Sitter vacua and hence ΛCDM as a fundamental
solution — Level D–E as a theoretical claim, Level B as a statement of what
the conjecture *says* [pending key: Kachru et al. 2019 "Swampland" review;
cited via B57–B59 reviews]. The distance conjecture (field ranges Δφ ≲
M_pl log(1/Λ)) constrains quintessence field excursions. Status: the
conjectures are unproven, contested within the string community, and their
tension with observed acceleration is unresolved — viable responses include
metastable dS, quintom scenarios, or rapid-roll DE — none yet favored
observationally [Level D–E; src: B57–B59].

### 10.9.3 Emergent gravity — Verlinde and backreaction

Verlinde's 2016 proposal [pending key: Verlinde 2016 SciPost Phys. 8, 025 /
2017 follow-up] derives both cosmic acceleration and galaxy-scale MOND-like
phenomenology from entropic/holographic arguments with the critical
acceleration a₀ = cH₀/2π emerging naturally. Status: it reproduces the RAR at
galaxy scales at the same level as MOND, but (i) cluster-scale residuals
(the same bullet-cluster problem as MOND) remain, (ii) the framework's
relation to a fundamental theory is unclear, and (iii) it makes few unique
falsifiable predictions beyond MOND's [Level D–E; src: via B136, B215–B216
adjacent reviews]. The Buchert/Rasanen backreaction program [B215, B216]
quantifies the averaging ambiguity: robust analyses find the effect too small
by ~1–2 orders of magnitude to explain acceleration [Level C–D]. Neither
proposal currently competes with particle DM on evidence, but both define
the "emergent dark sector" research frontier [Level D–E; src: B215, B216].

## 10.10 Multimessenger & frontier methods

*(Expands Inst-10 §10.10, lines 979–1021.)*

### 10.10.1 Multimessenger dark-sector programs

The frontier is the joint analysis of γ-rays (Fermi-LAT dSph combined limits
now probing ⟨σv⟩ ~ thermal for several channels [Level B; src: B127-class,
via B120–B127]), neutrinos (IceCube-Gen2, KM3NeT, P-ONE, TTT; B124–B126, B243),
cosmic rays (AMS-02 antiprotons B122; DAMPE break B123), GWs (LVK B154; LISA
B155; PTAs B156–B159), and CMB spectral distortions (PIXIE, B163). Each
messenger probes a different sector of dark-sector parameter space; the
disciplinary challenge is joint likelihoods across heterogeneous systematics
— a problem being addressed by simulation-based inference (§10.10.2)
[Level B; src: B210, B243].

### 10.10.2 ML and simulation-based inference — methodology status

Three ML layers are now standard: event reconstruction/discrimination in
detectors (Inst-09 §9.5.3), emulation of expensive predictions — BACCO and
EuclidEmulator2-class tools achieve ~1% accuracy on matter power spectra
**[pending key: emulator primary references]** — and simulation-based
inference (SBI): neural posterior estimation and neural likelihood-ratio
estimation learn p(θ|x) or p(x|θ) directly from forward simulations,
bypassing analytic likelihoods [pending key: Cranmer, Brehmer & Louppe
2020 PNAS and follow-ups; review-level via B92 flagged per audit E-02 — B92
is a WIMP-rate reference, not an SBI source]. SBI is essential where the
forward model is a hydrodynamic simulation with feedback (§10.4.3): it makes
the simulation itself the likelihood, at the cost of needing ~10³–10⁵
training simulations per model [Level B for the method]. Blind-analysis
protocols and look-elsewhere corrections remain methodologically
under-formalized in this literature — flagged for the E-02 key additions
[pending key: Cowan et al. 2011 asymptotic formulae; LHC-style blind
protocol descriptions].

### 10.10.3 The frontier as of 2026 — synthesis

The converging programs: (i) Stage-IV cosmology (Euclid B164, Rubin B29,
Roman B30, CMB-S4 B161, SO B162) will compress IDE/EDE/Σm_ν parameter space
by ~an order of magnitude; (ii) next-generation DD (DARWIN/XLZD-class,
~40–70 t LXe) reaches the neutrino floor σ_SI ~ 10⁻⁴⁸ cm² for m_χ ≳ 10 GeV
[Level B; src: B108, B243]; (iii) intensity-frontier facilities (SHiP, FASER,
Belle II, LHCb upgrades; B130) and axion facilities (ADMX-Gen2, IAXO; B43–B46)
cover the sub-GeV dark sector; (iv) GW facilities (LISA B155, ET/CE-class)
extend PBH/superradiance/EMRI probes. The realistic expectation at the cutoff
is *constraints*, not discovery — but the parameter space now covered leaves
few hiding places for a weakly-coupled thermal relic [Level B; src: B210,
B243].

---

# FIGURE D48-11.1 — Part-10 expansion coverage map (described)

*A two-panel schematic. Panel A (left): a horizontal "reach map" with mass
scale (10⁻²² eV to 10¹² GeV) on a log axis and interaction strength on the
vertical axis, showing which Part-10 mechanism covers which region: NREFT
operators tile the DD-accessible band; portals (vector/Higgs/axion/neutrino)
occupy the intensity-frontier region; SIMPs/ELDER fill the strongly-coupled
MeV–GeV band; ADM covers the asymmetric-density contour Ω_DM/Ω_b ≈ 5.4;
threshold models (iDM/exothermic) overlay velocity-selective regions;
FDM/superradiance occupy the ultralight band 10⁻²²–10⁻¹⁶ eV. Panel B (right):
a "tension ledger" bar chart — H₀ (EDE/IDE targets), S₈ (feedback/MG), small-
scale structure (SIMS/UDGs/streams), sterile-neutrino anomaly — each annotated
with the expansion-installment section that develops the discriminating
observable. Purpose: to visualize that Part-10's compressed prose spans ~12
distinct mechanism families, justifying the ~4,000-word expansion depth.*

---

# SESSION CONTINUITY RECORD — PHYS-D48-Inst-11-EXPANSION

**Date:** 2026-11-24 · **Author:** expansion-errata pass · **Trigger:**
`audit/PHYS-D48_AUDIT.md` ERRATA E-01 (MAJOR) and §G path to
`complete_audited`.

1. **Disposition of E-01.** This installment supplies the sanctioned remedy:
a dated expansion installment covering Part 10 Ch. 10.1–10.10 to proper
research depth (~4,000–5,000 words; true count recorded in metadata via
`wc -w`). The Inst-10 compressed prose is NOT rewritten — it remains the
audited historical record; where the two differ, this installment is
authoritative per standards S4. E-01's Part-10 component is thereby
addressed; its Parts 11–14 component (~2,500-word cumulative deficit at
32–57% under budget) is NOT covered here — flagged for an optional follow-on
expansion errata (Inst-12-EXPANSION) or formal ratification at re-audit.
2. **Bibliography.** All citations resolve to `plan/BIBLIOGRAPHY.md` keys
1–273 or are flagged **[pending key]** by topic name (NREFT operator-basis
primaries; ADM reviews; ELDER primary; stream-gap primaries; UDG contested-
claim primaries; BACCO/EuclidEmulator2; SBI/emulator keys; Cowan-style
statistics keys per E-02; swampland/axiverse primary; Verlinde; MACS/J0025
primaries per E-03; KATRIN/BEST primaries). These coincide with the
B274+ gap-fill round being added in parallel — no keys fabricated.
3. **Word count.** `wc -w` result recorded in `00_metadata.json`
(actual_words updated cumulatively). Inst-10 header and audited installments
are unchanged.
4. **Status.** `00_metadata.json` retains `status: audited_with_flags`
pending independent re-audit; this installment moves the document toward
`complete_audited` per audit §G but does not self-promote.
5. **Next.** Independent re-audit per `standards/AUDIT_PROMPT.md` (audit
file `audit/PHYS-D48_AUDIT.md`, Section G path) after the parallel B274+
bibliography round and any Part 11–14 errata decision.
