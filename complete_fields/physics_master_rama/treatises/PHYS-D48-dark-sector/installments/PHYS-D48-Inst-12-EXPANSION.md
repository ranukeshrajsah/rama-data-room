---
title: "PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D48-dark-sector/installments/PHYS-D48-Inst-12-EXPANSION.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D48
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 48
domain_title: Dark Matter and Dark Energy Physics
version: "1.2 (series revision; audited prose at VERSION 1.0"
---
# PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS

```
DOCUMENT ID:            PHYS-D48
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          48
DOMAIN TITLE:           Dark Matter and Dark Energy Physics
DOCUMENT TYPE:          Errata expansion installment
VERSION:                1.2 (series revision; audited prose at VERSION 1.0
                        preserved; Inst-11-EXPANSION was 1.1)
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000 (treatise); ~2,500–3,500 (this installment)
ACTUAL WORD COUNT:      see SESSION CONTINUITY RECORD (wc -w)
COMPLETION STATUS:      AUDIT REMEDIATION IN PROGRESS — expansion errata
                        completing audit finding E-01 (Parts 11–14
                        component); re-audit pending
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Inst-10 Parts 11–14 compressed prose; Inst-11-EXPANSION
                        Part 10; Parts 5–9 frameworks; audit/PHYS-D48_AUDIT.md
PRIMARY SUBJECTS:       Part 11 comparative analysis (vs D17/D21/D22/D26/D27/
                        D31/D33/D34/D35/D42/D44/D46/D47); Part 12 open problems
                        (12 items); Part 13 reference & technical archive;
                        Part 14 critical scientific synthesis
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md [D48-B1–B26, B28–B52, B57–B63,
                        B74, B84, B91–B99, B108–B127, B130–B145, B153–B164,
                        B169–B176, B183–B186, B196–B216, B226–B244, B248–B265]
                        plus gap-fill round-3 keys B274–B304
KNOWN LIMITATIONS:      Supplements — does NOT replace — Inst-10 Parts 11–14
                        prose; where this installment and Inst-10 conflict, the
                        later dated errata is authoritative per standards S4.
                        Part 15 not expanded (compressed form acceptable; canonical
                        bibliography lives in plan/BIBLIOGRAPHY.md, 304 entries).
NEXT INSTALLMENT:       Independent re-audit per standards/AUDIT_PROMPT.md
```

**Installment:** PHYS-D48-Inst-12-EXPANSION · **Audit driver:** ERRATA E-01
residual component — Parts 11–14 ran at 32–57% of their combined ~8,000-word
TOC budget (audit §C; Inst-11 SESSION CONTINUITY RECORD item 1 flagged this
installment as the follow-on remedy) · **Evidence classification:** Level A–E
tags inline per S2; `[Bnn]` keys resolve to `plan/BIBLIOGRAPHY.md` (304
entries — the B274+ gap-fill round has landed, so Inst-11 **[pending key]**
topics now resolve to dedicated keys). This installment also serves as the
dated errata note for B274+ key resolution (audit E-02/E-03/E-04 citation
hygiene). **Conventions:** "Inst-10 §x" = `installments/PHYS-D48-Inst-10.md`
(Parts 11–14 at lines 1025–1584); "Inst-11 §10.x" =
`installments/PHYS-D48-Inst-11-EXPANSION.md`.

---

# PART 11 — COMPARATIVE ANALYSIS (EXPANDED)

*(Expands Inst-10 Part 11, lines 1025–1133. The compressed version established
the boundary table; this expansion develops the *methodological* comparison —
how each neighbor's evidence standards and formal tools differ from D48's.)*

## 11.1 vs D17 — General Relativity: theory tests vs matter-content inference

D17 owns the field equations and classical tests of GR; D48 owns the
*inference* that the universe contains components GR cannot explain with
known matter. The contrast is visible in light bending: D17 asks whether the
deflection matches the GR prediction (geometry); D48 asks what mass
distribution produces it (matter content). The inferences are logically
independent — GR can be exactly right while the "dark matter" reading of
cluster lensing is wrong, and vice versa [Level B; boundary per
00_metadata.json]. **(i) Parameterization:** D17 works in PPN parameters
(γ, β); D48 in matter-sector parameters (Ω_m, σ/m, ⟨σv⟩, w(z)) and MG
parametrizations (μ, Σ, c_T) — overlapping but non-co-owned: D48 states the
μ–Σ framework (§5.1.6) and screening conditions, D17 owns the metric theory
[Level B; src: B74, B84]. **(ii) GW propagation:** the GW170817 bound
|c_T − 1| ≲ 10⁻¹⁵ [B153] is a D17-style measurement with a D48 consequence
(kills most Horndeski DE models, §7.13) — D35 owns the measurement, D17 the
theory, D48 the dark-sector implication [Level B]. **(iii) Epistemic
asymmetry:** D17's tests are Level A almost by definition; D48's inference
chain — observation → gravitational effect → missing mass → particle
interpretation — is longer, so even its Level A claims are one step more
inferential [Level B; src: B61, B136].

## 11.2 vs D21/D22 — QFT and Particle Physics: consumption vs ownership

D21 owns QFT formalism; D22 owns the Standard Model, beyond-SM candidates,
and neutrino physics. D48 consumes their outputs at the level of *calculated
quantities*: thermal averages ⟨σv⟩ [B92's legitimate use], decay widths,
cross sections, and EFT matching. The unique D48 layer is the cosmological
mapping — how a Lagrangian becomes a relic abundance (§5.1.2), a detection
rate (§4.3), or an astrophysical constraint (§7.8). The Part-10 EFT program
(Inst-11 §10.1) is the formal interface: NREFT operators translate UV models
into DD observables without committing to a completion, so the same
Wilson-coefficient limits apply to SUSY, extra-dimension, and dark-photon
completions alike [Level B; src: B91–B93, B110]. The boundary sharpens on
neutrinos: D22 owns oscillation phenomenology; D48 owns the cosmological
consequences — Σm_ν bounds from CMB+LSS (§10.8), N_eff as a portal, and
sterile-neutrino DM candidates [B47, B48, B250–B253]. LSND/MiniBooNE is the
canonical boundary case: the oscillation claim is D22 evidence; its
cosmological viability (ΔN_eff ≈ 1 exclusion unless non-thermal) is a D48
constraint [Level B/C–D; src: B250–B253, B21, B226].

## 11.3 vs D33 — Cosmology: shared machinery, different questions

D33 owns FLRW cosmology, inflation, CMB anisotropy formation, and BBN; D48
owns the *interpretation layer*: what the measured expansion and growth
histories imply about the dark sector. The shared machinery is exact — both
use the same r_s, D_A, P(k), and BAO formalism. The division is visible in
the Hubble tension: D33 owns the sound-horizon physics and recombination
calculation; D48 owns the model space that could shift r_s (EDE, Inst-11
§10.6) or D_A (IDE, §10.7) or both [Level B; src: B21, B35, B36, B183–B185].
A rule of thumb: if a paper computes parameters *within* ΛCDM or its linear
extensions it is D33; if it asks what the parameters imply about DM identity
or DE dynamics it is D48 [Level B; boundary per metadata].

## 11.4 vs D35 — Gravitational Waves: standard sirens and propagation tests

D35 owns GW detection science, post-Newtonian theory, and waveform modeling;
D48 owns dark-sector *applications*. Three channels are uniquely
D48-flavored: **(i) propagation tests** — GW dispersion and the c_T bound
constrain MG parameter space (§7.13, Inst-11 §10.9) [B153, B74, B84];
**(ii) PBH mergers** — the LIGO/Virgo mass spectrum constrains primordial
black-hole abundance [B204, B205], a DM question built on a D35 measurement;
**(iii) standard sirens as DE probes** — next-generation sirens (LISA MBHBs,
B155; third-generation ground detectors) will compete with the distance
ladder directly on H₀ [Level B; src: B155, B160]. The complementarity is
methodological: Cepheid/SN Ia chains accumulate calibration systematics;
sirens measure absolute luminosity distance directly — different budgets,
mutually informative [Level B; src: B31–B35].

## 11.5 vs D34 — Black Holes: the PBH and superradiance boundary

D34 owns BH formation, evaporation, thermodynamics, and information. The
overlap with D48 is narrow but deep: **PBHs** — D34 asks whether a black
hole of mass M can form and evaporate; D48 asks whether a population of
them *is* the dark matter (formation windows, microlensing, CMB accretion,
merger rates; §6.5, §12.8). The dividing line is the question asked, not the
object: Hawking evaporation is D34; the Ω_PBH(M) constraint map is D48
[Level B; src: B51, B52, B201–B205]. **Superradiance** is the second
overlap: the boson-cloud instability (Inst-11 §10.5.2) is BH physics (D34)
whose *observational signature* — continuous GW emission and spin-down gaps
— is a dark-sector probe (D48) [B154, B155].

## 11.6 vs D46/D47 — Quantum Gravity and String Theory: the dark sector as testing ground

D46 owns quantum-gravity programs; D47 owns string theory and extra
dimensions. D48's relationship is *phenomenological consumption*: D47's
string-axiverse prediction [B302] generates the ALP population D48 hunts
with haloscopes [B284–B289]; swampland conjectures [B300, B301] constrain
quintessence and EDE model-building (Inst-11 §10.9.2); emergent-gravity
proposals [B303, B304 — Verlinde 2011 JHEP; Verlinde 2017 SciPost, both now
dedicated keys] are assessed as alternative dark-sector paradigms at Level
D–E (§12.12, §14.8). The epistemic posture is asymmetric: string theory is
not yet established, so every swampland-motivated dark-sector model
inherits the conjectures' Level D–E status — D48 is a *testing ground* that
can elevate or kill such ideas but cannot make them Level A alone [Level
D–E for the theory layer; Level B for the assessment].

## 11.7 vs D26/D27/D44 — Condensed Matter and AMO: the technology customer

D26/D27 own condensed-matter physics and detector materials; D44 owns AMO
experimental technique. D48 is a *customer* of both: cryogenic sensors
(TES, MKID), SiPMs, dilution refrigerators, and atom interferometers are
built by D26/D27/D44 technology and *deployed* by D48 rare-event searches
(§7.7). The reverse flow is requirements-driven: the neutrino floor (§5.1.7)
and sub-GeV thresholds forced R&D feeding back into rare-event physics
generally (0νββ, CEvNS — §9.2) [Level B; src: B108, B110, B226]. Screening-
mechanism laboratory tests sit on the boundary: the apparatus is AMO/
condensed-matter (D44/D26), the parameter tested is dark-energy model space
(D48) — ownership assigned to the measurement [Level B].

## 11.8 vs D42 — Computational Science: methodology vs interpretation

D42 owns simulation methodology (N-body algorithms, hydrodynamics, code
verification); D48 owns the *interpretation* of outputs for dark-sector
questions — halo mass functions (Inst-11 §10.4.1), SIDM core formation
(§10.4.2), and the feedback-degeneracy program (§10.4.3). The boundary is
sharp: if a paper is about whether GADGET-4's hydro solver conserves
entropy it is D42; if it is about whether FIRE-2's dwarf-galaxy cores can
mimic SIDM cores it is D48 [Level B; src: B141–B144, B297–B299]. Emulator
methodology (BACCO, Mira-Titan, EuclidEmulator2 — B279, B280) sits on the
boundary: the statistics are computational, the application to dark-sector
inference is D48 [Level B].

## 11.9 vs D31 — Astrophysics: baryonic physics vs dark inference

D31 owns stellar, galactic, and gas physics; D48 owns the inference that
remains after baryonic physics is modeled: rotation-curve mass budgets,
lensing mass maps, cluster mass functions. The small-scale program is
where the boundary is most contested: core–cusp, too-big-to-fail, and
feedback degeneracies (Inst-11 §10.4.3–10.4.4) are joint D31/D48 problems —
the baryonic mechanism (feedback) is D31, the gravitational inference (DM
vs SIDM vs modified dynamics) is D48 [Level B; src: B137, B138, B141–B144].
The radial acceleration relation [B15] is the canonical boundary case: an
empirical galaxy-scaling relation (D31) whose interpretation — feedback,
SIDM, or modified dynamics — is the dark-sector question (D48) [Level B].

## 11.10 Synthesis — the triangulation epistemology

The dark sector is the only topic in the corpus that simultaneously consumes
outputs from *all nine* neighbor domains: GR geometry (D17), particle cross
sections (D21/D22), cosmological parameters (D33), GW propagation (D35), BH
physics (D34), quantum-gravity conjectures (D46/D47), detector materials
(D26/D27/D44), simulation methodology (D42), and baryonic astrophysics (D31).
This is the domain's defining feature and its methodological burden: no
single-domain expert can adjudicate a dark-sector claim, which is why the
field's evidence standard is *convergent* — a claim is strong only when
independent probes from different domains agree (§14.7). The boundary
rulings in 00_metadata.json encode this: D48 owns the synthesis and the
dark-sector-specific questions, deferring every foundational question to
the domain that owns the underlying physics — derivative at its foundations,
original at its synthesis layer [Level B; src: B210, metadata].

---

# PART 12 — OPEN PROBLEMS & RESEARCH FRONTIERS (EXPANDED)

*(Expands Inst-10 Part 12, lines 1137–1288. Each item carries an evidence
ledger, the sharpest current constraint, and a named resolution path.)*

## 12.1 The dark-matter identity problem

The central question remains unanswered at the microscopic level: **what is
the dark matter made of?** The ledger is one-sided — Level A gravitational
evidence for non-baryonic matter (B1–B5, B61, B136) against zero confirmed
non-gravitational detections as of the cutoff. The parameter-space squeeze
is the field's biggest methodological achievement: the canonical thermal
WIMP window (σ_SI ~ 10⁻⁴⁵–10⁻⁴⁶ cm², m ~ 10 GeV–TeV) is excluded at >95%
confidence by LZ/XENONnT/PandaX (B98–B115); the QCD axion band is being
actively scanned (ADMX exclusion at 3.3–4.2 μeV now a dedicated key [B284]);
every "natural" WIMP miracle point is compressed ~10–100× below the thermal
relic cross section [Level B; src: B92, B110, B136]. **Sharpest
constraint:** the neutrino floor — coherent neutrino scattering becomes an
irreducible background at σ_SI ~ 10⁻⁴⁸ cm² for m_χ ≳ 10 GeV (B108–B110),
meaning even a perfect detector cannot probe below it without directional or
timing discrimination. **Resolution path:** next-generation facilities cover
disjoint mass decades — DARWIN/XLZD-class LXe (~40–70 t) reaches the floor
at 10 GeV–TeV; skipper-CCD and Migdal channels cover sub-GeV;
ADMX-Gen2/IAXO/MADMAX cover the axion band (B284–B289); SBND/ICARUS cover
eV sterile neutrinos (B253). The "nightmare scenario" of an undetectable
dark sector is being engineered away [Level B; src: B210, B243].

## 12.2 The DAMA/LIBRA modulation controversy

DAMA/LIBRA's ~9σ annual modulation [B94, B95] is the field's most persistent
anomaly — a sinusoidal event-rate modulation with the correct phase (~June
2) and period (1 yr) in NaI data over ~20 years. The nulls: COSINE-100
(same NaI target) [B96], ANAIS-232, and every noble-liquid/germanium
experiment see no compatible signal at the claimed amplitude (Sm ~ 0.01
cpd/kg/keV). The dispute is genuinely unresolved — whether NaI has an
unmodeled annual systematic (surface events, radon, PMT gain drift) or the
modulation is real and other experiments' backgrounds hide it [Level B for
the anomaly; Level A for the cross-experiment nulls; Level C–D for the
interpretation; src: B94–B96]. **Sharpest constraint:** the modulation
amplitude is incompatible with standard SI scattering under any halo model
consistent with LZ/XENONnT limits — the only escapes are exotic channels
(NaI channeling, an annual modulation of a sub-dominant background, or a
non-standard halo) [Level B; src: B96, B110]. **Resolution path:** SABRE
(dual-site NaI at LNGS and SUPL, different cosmogenic histories) and
COSINE-100's continued exposure will test the modulation with different
systematics; a confirmed SABRE modulation at DAMA-consistent amplitude would
force re-examination of the noble-liquid nulls, while a SABRE null at DAMA
sensitivity effectively closes the controversy [Level B; src: B96, B244].

## 12.3 The Hubble tension

The H₀ tension — SH0ES H₀ = 73.04 ± 1.04 km/s/Mpc [B31–B33] vs Planck
H₀ = 67.4 ± 0.5 [B21] — is ~5σ by simple Gaussian combination (~4.9σ;
worked example Inst-10 §7.14.2, audit-verified PASS) [Level A for the
discrepancy; Level B for the significance]. It has survived every
systematic attack: Cepheid metallicity, TRGB/JAGB cross-checks, Pantheon+
reanalysis, and recombination modeling have all been probed, and the gap
persists at ~5–6 km/s/Mpc [Level B; src: B31–B35, B211–B214]. **Sharpest
constraint:** no single mechanism resolves it without breaking something
else — EDE that raises H₀ tends to raise σ₈ (worsening S₈); IDE that shifts
distances affects growth; MG that modifies late-time expansion hits GW/BAO
consistency checks [Level B; src: B35, B36, B183–B185, B213]. **Resolution
path:** three routes converge within the decade: Stage-IV surveys (Euclid
B164, Rubin B29) anchor the inverse distance ladder independently of both
SH0ES and Planck; LISA standard sirens (B155) give an absolute distance
immune to the Cepheid chain; CMB-S4 (B161) precision on the damping tail
and N_eff reveals pre-recombination new physics or confirms ΛCDM's early
universe — forcing the tension to be late-time or systematic [Level B; src:
B28–B30, B161, B164].

## 12.4 The S₈ tension

The S₈ tension — weak-lensing S₈ ≈ 0.76–0.80 (KiDS B37, HSC B39–B41, DES
B40) vs CMB S₈ ≈ 0.83 (Planck B21) — is theoretically cleaner than H₀ but
less severe (~2–3σ) [Level B; src: B21, B37–B41, B213]. Where H₀ pits two
distance measurements, S₈ pits the *growth* of structure against the CMB's
prediction of it — the discrepancy is in clustering amplitude at z ≲ 1,
where feedback, massive neutrinos, and modified growth all operate [Level
B; src: B137, B141–B144, B213]. **Sharpest constraint:** baryonic feedback
can plausibly suppress P(k) at the relevant scales by the required ~5–10% —
FIRE-2 (B144), EAGLE (B142), SIMBA (B143) all produce this — but the
feedback amplitude is uncertain at the factor-of-two level, so the tension
cannot yet be cleanly attributed [Level B; src: B141–B144]. **Resolution
path:** Stage-IV surveys will measure S₈ to ~1% with multiple probes (cosmic
shear, GGL, RSD, cluster counts) sharing fewer systematics; if the tension
persists at >3σ it is evidence for new growth-sector physics (MG, IDE,
Σm_ν); if it is probe-dependent it is systematic or feedback [Level B; src:
B164, B280].

## 12.5 The nature of dark energy

Is dark energy a cosmological constant (w = −1) or a dynamical field?
Current constraints: w = −1.03 ± 0.03 (Planck+BAO+SNe, CPL) — consistent
with Λ but leaving room for w₀ ≠ −1 [Level B; src: B26, B57–B60,
B171–B176]. The DESI 2024 BAO results [B26] showed mild hints of evolving
w — a ~2–3σ preference for w_a ≠ 0 in some combinations — the first
serious observational motivation for dynamics beyond Λ [Level C–D for the
hint; src: B26]. **Sharpest constraint:** w(z) reconstruction is still
consistent with a constant within ~2σ in most analyses; the DESI hint is
not yet decisive and may reflect BAO systematics or dataset combination
[Level B; src: B26, B164]. **Resolution path:** Stage-IV surveys will
measure w(z) in redshift bins to ~1–2%; Euclid's spec-z + WL + clustering
and Rubin's SNe + WL will either confirm w = −1 to percent level (killing
most quintessence) or detect evolution at high significance (killing Λ)
[B28, B29, B164].

## 12.6 Early dark energy viability

The EDE window for H₀ is narrow and shrinking: canonical axion-like EDE
requires f_EDE ~ 0.1–0.15 peaked at z_c ~ 3000–4000, but Planck+ACT/SPT
small-scale CMB data constrain f_EDE ≲ 0.1 at 95% CL and CMB lensing pushes
lower [Level B; src: B35, B36]. The "why now" problem — EDE onset
coinciding with recombination — is the model's deepest theoretical
liability, a fine-tuning problem transplanted from late-time to early-time
DE [Level B; src: B36]. **Sharpest constraint:** EDE that solves H₀ tends
to worsen S₈ — the same new physics that raises inferred H₀ also enhances
early clustering, moving S₈ in the wrong direction [Level B; src: B35,
B213]. **Resolution path:** CMB-S4 (B161) will measure the damping tail and
lensing-potential spectra to percent level — decisive EDE detection or
exclusion; triggered/NEED variants are less constrained but less motivated
[Level C–D; NEED primaries pending; src: B35, B36].

## 12.7 Sterile neutrinos and the eV anomaly

The short-baseline anomalies (LSND B250–B251, MiniBooNE B252–B253) persist
as Level C–D anomalies at Δm² ~ 1 eV²; the combined 3+1 fit [B253] remains
in mild tension with MicroBooNE's null channels. The cosmological
obstruction is severe: a fully thermalized eV sterile neutrino contributes
ΔN_eff ≈ 1, excluded at many σ by Planck+BAO [Level B; src: B21, B226,
B253]; escape routes are Shi–Fuller resonant production with large lepton
asymmetry [B48] or late entropy dilution [Level C–D; src: B47, B48].
**Sharpest constraint:** MicroBooNE's multi-channel nulls have already
excluded large regions of the 3+1 parameter space LSND/MiniBooNE preferred
— the anomaly is narrowing but not dead [Level B; src: B253]. **Resolution
path:** the Short-Baseline Neutrino program (SBND, ICARUS, MicroBooNE) plus
JSNS² and PROSPECT gives a decisive appearance/disappearance test within
~5 years; CMB-S4 ΔN_eff precision (B161) is an independent check [Level B;
src: B253].

## 12.8 PBH allowed windows

After all constraints, PBH DM windows are narrow and contested:
~10⁻¹⁶–10⁻¹⁴ M_⊙ (asteroid-mass — survives microlensing/dynamics but needs
fine-tuned formation); ~1–100 M_⊙ (contested — LIGO/Virgo merger rates
[B204, B205] could be primordial or astrophysical); ~10³–10⁵ M_⊙
(early-universe formation); intermediate windows excluded by microlensing
(MACHO B254, EROS B255–B256, OGLE B257), CMB accretion, and Lyman-α [Level
B; src: B51, B52, B201–B205, B254–B257]. **Sharpest constraint:** the
~30 M_⊙ window — the LIGO/Virgo heavy-merger range — is the most contested:
if even a fraction are primordial, PBHs could be a significant DM fraction;
if all are astrophysical, the window closes [Level C–D; src: B204, B205].
**Resolution path:** Rubin microlensing (B29) probes the sub-solar window to
unprecedented depth; LISA (B155) detects intermediate-mass PBH mergers;
CMB-S4/PIXIE-class spectral distortions (B163) constrain accreting PBHs
[Level B; src: B29, B155, B163].

## 12.9 Axion quality problem and ALP parameter space

The axion quality problem — protecting the PQ symmetry from Planck-scale
breaking operators to dimension ≳ 10 — remains unsolved [Level B; src:
B43–B46, B226]. The ALP parameter space (m_a, g_{aγγ}) spans ~20 decades
in mass and ~10 in coupling; the "axion desert" between the QCD axion
(m_a ~ 10⁻⁶–10⁻³ eV) and ultralight scalars (m_a ~ 10⁻²² eV) is largely
unexplored [Level B; src: B43–B46, B226]. **Sharpest constraint:** stellar
cooling (RGB stars, white dwarfs, SN 1987A) excludes g_ae and g_aγγ above
~10⁻¹⁰–10⁻¹³ across much of the ALP mass range — astrophysical limits often
exceed laboratory ones [Level B; src: B43–B46, B226]. **Resolution path:**
the haloscope portfolio now spans the classic band (ADMX B284;
ABRACADABRA B285–B286 sub-μeV; ORGAN B287 >15 GHz; MADMAX B288 dielectric)
plus IAXO helioscope (B289) probing g_aγγ an order of magnitude below
current limits — covering the QCD axion band and a significant ALP fraction
within ~10 years [Level B; src: B284–B289].

## 12.10 Quantum aspects of DM

The quantum nature of DM — particle vs wave vs condensate — is untested.
FDM/ULA models predict wave-like behavior: solitons, granulation, and
interference on the de Broglie scale (Inst-11 §10.5.1) [Level B; src:
B50, B226]. BH superradiance (Inst-11 §10.5.2) offers a complementary probe:
rotating BHs are unstable to ultralight bosons, producing GW signatures and
spin-down gaps [B154, B155]. **Sharpest constraint:** Lyman-α constrains
m_a ≳ 2–3×10⁻²¹ eV (95% CL), squeezing FDM into m_a ~ 2–20×10⁻²¹ eV [Level
B; src: B50, B226]; LVK spin-distribution analyses bound boson masses
~10⁻¹³–10⁻¹² eV but are not decisive [Level B; src: B154, B155].
**Resolution path:** LISA (B155) detects or excludes superradiant clouds
around MBHBs across m_b ~ 10⁻¹⁹–10⁻¹⁷ eV; Stage-IV surveys test FDM's
suppressed small-scale power; SKA 21-cm intensity mapping (B290–B291)
probes high-z P(k) where FDM effects are largest [Level B; src: B50, B155,
B290–B291].

## 12.11 What would constitute a decisive discovery?

The field has converged on pre-registered discovery criteria: (i) ≥5σ
significance *after* look-elsewhere correction; (ii) stability across
independent experiments or target materials; (iii) consistency with a
specific particle-physics model; (iv) incompatibility with known
backgrounds/systematics [Level B; src: B274–B276 — Cowan asymptotic
formulae, Klein–Roodman blind analysis, Gross–Vitells trial factors]. DAMA
fails (ii); the GC excess fails (iii) (pulsar vs DM ambiguity);
LSND/MiniBooNE fails (i) after MicroBooNE [Level C–D; src: B94–B96, B117,
B118, B253].

**Worked example 12.1 (look-elsewhere correction — unit check).** A search
scans N = 10⁴ independent frequency bins (e.g., an axion-haloscope sweep)
and finds a local excess at p_local = 2.87×10⁻⁷ (Z_local = 5σ). The global
p-value under the null, assuming independent trials, is approximately

  p_global ≈ 1 − (1 − p_local)^N ≈ N·p_local = 10⁴ × 2.87×10⁻⁷ = 2.87×10⁻³,

corresponding to Z_global ≈ 2.77σ — *below* discovery threshold. This is
the Gross–Vitells trial-factor result [B276]: a 5σ local excess is not a
discovery when the search space is large. Blind analysis [B275] and
profile-likelihood asymptotics [B274] exist precisely to make this
accounting mandatory; the field's pre-registration culture (Part 8.7,
Inst-09) is the methodological response [Level B; src: B274–B276].

## 12.12 The meta-question: is the dark sector a single problem?

Are dark matter and dark energy related? The energy densities are
comparable today (Ω_DM ~ 0.27, Ω_DE ~ 0.68) — the "cosmic coincidence"
problem — and unified dark-sector models have been proposed [Level C–D;
src: B133, B183–B185]. No compelling unified model exists; the leading
candidates (Chaplygin gas, coupled DE, emergent gravity) are either ruled
out or contrived [Level C–D; src: B57–B60, B184, B185]. The deeper question
— whether "dark sector" is a *sector* with internal structure (dark
photons, dark Higgs, self-interactions) or merely a label for two
unrelated puzzles — is unresolved. Discovery of a dark photon or ALP would
elevate "sector" to a physical claim; continued nulls would favor treating
DM and DE as separate problems that happen to dominate the energy budget
[Level C–D; src: B133, B210].

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE (EXPANDED)

*(Expands Inst-10 Part 13, lines 1292–1475. The compressed version was a
pointers file; this expansion adds the symbol-indexed equation table, unit
conversions, and updated key resolutions now that B274–B304 exist.)*

## 13.1 Glossary — organized index

The ~250-term glossary is distributed across Parts 3, 5–7; it is organized
here by domain for lookup: **core cosmology** (DM, DE, Λ, w/w₀w_a/CPL,
quintessence, phantom, k-essence, Chaplygin, H₀/S₈/growth tensions, BAO,
r_s, P(k), σ₈, fσ₈, N_eff); **DM candidates** (WIMP, axion, ALP, sterile ν,
PBH, SIDM, WDM, FDM, ULA, SIMP, ELDER, asymmetric, milli-charged, decaying,
Q-ball, dark photon, dark Higgs, hidden sector, freeze-in/out, misalignment,
thermal relic); **detection** (DD, ID, modulation, Migdal, directional,
electron scattering, neutrino floor, J/D-factors, mono-X, beam dump, LSW,
helioscope, haloscope, sirens); **detectors** (noble-liquid TPC, S1/S2,
phonon, TES, MKID, bubble chamber, superheated, NaI, skipper CCD, neg-ion
TPC, emulsion, quantum sensor, SiPM); **astrophysics** (rotation curve,
Tully–Fisher, RAR, core–cusp, TBTF, satellites, planes, UDG, lensing,
shear, flux-ratio, streams, PTA); **MG** (MOND, TeVeS, f(R), DGP,
Horndeski, massive/bigravity, nonlocal, screening, μ–Σ, c_T, PPN);
**statistics** (profile likelihood, CLs, blind analysis, LEE, nested
sampling, MCMC, Fisher, emulator, SBI, ABCD).

[Level B for the glossary structure; terms defined inline at first use
throughout Parts 3–10; full ~250-term list in the treatise's concept index.]

## 13.2 Equation index — symbol-indexed table

| Symbol(s) | Expression | Where defined |
|---|---|---|
| H(z), Ω_m, Ω_Λ | Friedmann equations | §5.1.1 |
| w, w(a) | w = p/ρ; CPL w(a) = w₀ + w_a(1−a) | §5.1.1, §4.4 |
| ⟨σv⟩, Ωh² | Lee–Weinberg: Ωh² ≈ 3×10⁻²⁷/⟨σv⟩ cm³ s⁻¹ | §5.1.2 |
| f_a, m_a | Axion misalignment Ω_a h² ∝ f_a^{7/6} m_a^{−1/2} | §5.1.3 |
| J, D | J = ∫ρ²dV, D = ∫ρdV | §5.1.4 |
| dR/dE_R | DD rate: (ρ/m)(σ_A/2m_r)∫f(v)/v d³v | §4.3, §5.1.5 |
| σ_SI, σ_SD | Spin-independent/spin-dependent cross sections | §3.3 |
| μ, Σ | MG lensing/kinetic potentials | §5.1.6 |
| c_T | GW propagation speed | §5.1.7 |
| P(k), r_d | Matter power spectrum; BAO scale | §4.5 |
| F_ij | Fisher forecasting matrix | §4.5, §8.x |
| L(θ), p(θ\|x) | Likelihood; posterior | §4.6 |
| a₀ | MOND acceleration scale 1.2×10⁻¹⁰ m/s² | §6.9 |
| Σm_ν | Sum of neutrino masses | §10.8 |
| N_eff | Effective relativistic species | §10.8 |
| f_EDE | EDE energy fraction | §10.6 |
| ξ | IDE coupling constant | §10.7 |
| Mμ | BH–boson superradiance coupling | Inst-11 §10.5.2 |
| λ_dB | de Broglie wavelength of ULDM | Inst-10 §10.5.2, Inst-11 §10.5 |
| p_global | Look-elsewhere-corrected p-value | §12.11 worked example |

[Level B for the index; all equations derived inline in cited sections.]

## 13.3 Constants and conventions — updated table

| Quantity | Value | Source |
|---|---|---|
| ρ_⊙ (local DM density) | 0.2–0.6 GeV/cm³; ≈0.4 preferred | B196–B199 |
| v₀ (local circular speed) | ~220 km/s | B94–B96, B108 |
| v_esc (local escape) | ~500–600 km/s | B196–B199 |
| r_s (sound horizon) | ~147 Mpc | B21, B248 |
| σ₈ (Planck) | 0.811 ± 0.006 | B21 |
| σ₈ (weak lensing) | ~0.76–0.80 | B37–B41 |
| H₀ (Planck) | 67.4 ± 0.5 km/s/Mpc | B21 |
| H₀ (SH0ES) | 73.04 ± 1.04 km/s/Mpc | B31–B33 |
| a₀ (MOND) | 1.2×10⁻¹⁰ m/s² | B14, B72 |
| G_F | 1.166×10⁻⁵ GeV⁻² | B248 |
| hc | 1.973×10⁻⁷ eV·m | B248 |
| 1 GeV⁻² | 3.894×10⁻²⁷ cm² | B92 |
| Ω_DM h² | ~0.12 | B21 |
| Ω_Λ | ~0.69 | B21 |
| Ω_m | ~0.315 | B21 |
| Σm_ν (95% CL) | < 0.12 eV | B21 |
| N_eff | 2.99 ± 0.17 | B21 |
| r_d (BAO) | ~147 Mpc | B26, B21 |

**Unit conventions:** cross sections in cm² or pb (1 pb = 10⁻³⁶ cm²);
fluxes in cm⁻² s⁻¹; masses in GeV/c² or M_⊙; distances in Mpc or pc; rates
in cpd/kg/keV or events/t/yr; angles in degrees or arcseconds; logarithms
base-10 unless noted. [Level A for the constants; src: B21, B248, B249.]

## 13.4 Detector and survey tables — delta vs Inst-10

Inst-10 §13.4–13.5 carries the full detector and survey tables; they remain
authoritative and are not duplicated here. Deltas as of 2026-11: axion
search rows now resolve to dedicated keys — ADMX 2021 exclusion (B284,
g_{aγγ} ≲ 10⁻¹⁵ GeV⁻¹ in the 3.3–4.2 μeV band), ABRACADABRA toroidal
haloscope (B285–B286, sub-μeV), ORGAN pathfinder >15 GHz (B287), MADMAX
dielectric haloscope in R&D (B288), IAXO helioscope proposed (B289,
g_{aγγ} ~10⁻¹¹ reach). Survey table gains SKA (B290–B291, construction),
IceCube-Gen2 (B292–B293, construction), P-ONE (B294–B295, proposed),
CRTNT (B296, proposed), with IllustrisTNG/MillenniumTNG (B297–B299) cited
in the simulation row. All other rows unchanged.

## 13.6 Constraint-map tables (updated with B274–B304 keys)

**MACS J0025.4−1222** — now resolved: Bradač et al. 2008 [B281] gives the
primary DM–gas separation (σ/m < 4 cm²/g); Zitrin et al. 2011 [B282] and
Cibirka et al. 2018 (RELICS) [B283] provide updated mass models. The audit
E-03 flag is hereby closed by citation.

**Axion haloscopes** — ADMX 2021 exclusion [B284]; ABRACADABRA
concept+first results [B285–B286]; ORGAN pathfinder [B287]; MADMAX proposal
[B288]; IAXO physics case [B289].

**SKA cosmology** — science-case volume [B290]; HI intensity-mapping
program [B291].

**Neutrino observatories** — IceCube-Gen2 science case [B292] and TDR
[B293]; P-ONE [B294–B295]; CRTNT ("TTT" interpretation — Taiwan tau-
neutrino telescope, per BIBLIOGRAPHY_GAPS_RESOLVED_2.md note) [B296].

**Simulations** — IllustrisTNG flagship [B297] and data release [B298];
MillenniumTNG [B299].

**Swampland/axiverse/Verlinde** — dS conjecture [B300]; sharpened weak-
gravity conjecture [B301]; string axiverse [B302]; Verlinde emergent
gravity foundation [B303] and dark-universe interpretation [B304]. All
audit E-04 flagged topics now have dedicated keys.

## 13.7 Data-source pointers

Unchanged from Inst-10 §13.7 (arXiv, INSPIRE, NASA ADS, CDS/SIMBAD, NED,
LIGO/Virgo/KAGRA Open Data, Planck Legacy Archive, Fermi-LAT, DESI, DES,
Euclid, LSST/DESC, Roman, CMB-S4/SO, NANOGrav/IPTA/EPTA/PPTA, LISA,
IceCube, PDG, CODATA, IAU 2015 Resolution B3). New institutional sources:
ADMX (admx.org), IAXO (iaxo.org), SKA (skao.int), IceCube-Gen2
(icecube-gen2.wisc.edu), P-ONE (p-one.org), CTA (cta-observatory.org)
[B284–B296].

## 13.8 Timeline of landmark events (expanded)

Unchanged through 2025 Euclid first cosmology [B28]; add 2021 ADMX
exclusion [B284], 2023 LZ first science run, 2024 DESI BAO [B26], 2024
Euclid early science, 2025 Rubin first light (commissioning).

## 13.9–13.10 Scientist and collaboration tables

Unchanged from Inst-10 §13.9–13.10; the collaboration list now resolves
the previously review-level entries to dedicated keys (ADMX B284,
ABRACADABRA B285–B286, ORGAN B287, MADMAX B288, IAXO B289, IceCube-Gen2
B292–B293, P-ONE B294–B295, CRTNT B296, IllustrisTNG B297–B298,
MillenniumTNG B299).

---

# PART 14 — CRITICAL SCIENTIFIC SYNTHESIS (EXPANDED)

*(Expands Inst-10 Part 14, lines 1479–1584.)*

## 14.1 Convergent evidence without a microscopic realization

The dark sector is the paradigmatic case of convergent evidence: rotation
curves, lensing, CMB, LSS, cluster dynamics, and BBN all point to the same
conclusion — non-baryonic, gravitationally interacting, non-relativistic
matter plus a negative-pressure component — without any single probe
identifying the microscopic constituents [Level A; src: B1–B5, B61, B136].
The epistemic situation is distinct from the Higgs boson or gravitational
waves (single decisive observations): it is closer to continental drift
before plate tectonics — evidence overwhelming, mechanism inferred [Level B
for the analogy]. The inference chain — observation → gravitational effect
→ missing mass → particle interpretation → candidate → detection signature
— is longer than any previous convergent-evidence case, and each link is
independently testable, which is why the field's methodology (blind
analysis, simplified models, cross-collaboration reanalysis) has become a
template for precision science [Level B; src: B92, B267, B273, B274–B276].

## 14.2 The evidence hierarchy

Level A (gravitational evidence for DM, accelerating expansion, CMB/LSS
consistency) is solid; Level B (candidate models, survey results, tension
discrepancies) is robust but model-dependent; Level C–D (specific
candidates, tension resolutions, exotic mechanisms) is speculative but
testable; Level E (emergent gravity, swampland-motivated DE) is frontier
speculation [Level B; src: B57–B60, B61, B210]. The 2020s have pushed
extraordinary parameter space from Level C to Level A: the WIMP window is
largely excluded, the axion band is being actively scanned, and small-scale
anomalies have shifted from "crisis" to "precision test" status (Level B;
Inst-11 §10.4.4). The remaining Level C–D territory — sterile neutrinos,
PBHs, EDE, IDE, FDM — is where the next decade's discoveries will come from
or be excluded [Level B; src: B136, B210].

## 14.3 The degeneracy problem

The central methodological challenge is degeneracy: multiple models fit the
same data. S₈ can be feedback, MG, or DE; H₀ can be EDE, IDE, MG, or
systematics; small-scale anomalies can be SIDM, feedback, or
incompleteness; the eV sterile-neutrino anomaly can be new physics or
systematics [Level B; src: B137, B141–B144, B213–B214, B253]. This is the
expected consequence of a problem spanning many orders of magnitude, not a
failure of method. Resolution requires either new data that breaks the
degeneracy (Stage-IV surveys, next-gen detectors, multimessenger) or
theoretical priors — but priors are dangerous in a field where the
"natural" candidates have been systematically excluded [Level B; src:
B210]. The emulator/SBI methodology (Inst-11 §10.10.2, B279–B280) is the
field's response: making the forward model itself the likelihood avoids
the analytic-likelihood approximations that can hide degeneracies [Level B;
src: B278–B280].

## 14.4 The fine-tuning problem

The cosmological constant problem — why is Λ ~ 10⁻¹²³ in Planck units,
not ~1? — is the deepest unresolved issue in physics, and it is a
*dark-energy* problem [B60]. The "coincidence problem" — why are Ω_DM and
Ω_DE comparable today? — is its dark-matter analogue [Level B; src:
B57–B60, B175]. Neither has a compelling solution; the leading candidates
(anthropic principle, dynamical DE, modified gravity) are either untestable
or in tension with data [Level B; src: B57–B60, B184, B185]. The axion
quality problem (Inst-11 §10.9.1) is the particle-physics analogue: the PQ
symmetry must be protected to dimension ≳ 10 [B43–B46, B226]. Fine-tuning
is the strongest argument that the dark sector may require a conceptual
revolution beyond the current framework [Level B; src: B60].

## 14.5 The historical lesson

From Zwicky's 1933 "dunkle Materie" [B1] through Rubin's rotation curves
[B2] to the modern multi-probe program, the transition from "missing mass"
to "particle physics of the dark sector" took ~70 years and required
convergence of multiple independent lines of evidence [Level A; src:
B1–B14, B61]. The lesson is twofold: gravitational evidence alone is
*sufficient* to establish a new component of the universe — we do not need
to identify the particle to know it is there — but it is *not* sufficient
to identify the particle, because gravity is universal and cannot
distinguish candidates with the same mass and abundance [Level B; src:
B61, B136, B210].

## 14.6 Assessment of discovery prospects

For the 2030s, three plausible discovery scenarios exist: (i) a DD
detection at the neutrino floor (DARWIN/XLZD) revealing a WIMP or sub-GeV
candidate; (ii) an axion detection (ADMX-Gen2, IAXO, MADMAX) revealing the
QCD axion or an ALP; (iii) a cosmological detection (Stage-IV surveys
resolving the tensions) revealing new dark-sector physics (EDE, IDE, MG)
[Level B; src: B210, B243, B284–B289]. The combined probability of at least
one discovery is high — the search strategy is comprehensive enough that a
signal in any program would be unambiguous — but the realistic expectation
at the cutoff is *constraints*, not discovery; the parameter space now
covered leaves few hiding places for a weakly-coupled thermal relic [Level
B; src: B210, B243].

## 14.7 The dark sector as a case study in convergent inference

The dark sector is the best contemporary example of convergent inference —
independent, partially degenerate lines of evidence converging on a
conclusion no single line could establish alone [Level B; src: B210]. This
is the same epistemic structure as continental drift, evolution, and the
germ theory, but operating at the *fundamental* level — the "particles" may
be new physics beyond the Standard Model [B133, B210]. The methodological
response — blind analysis [B275], look-elsewhere correction [B276],
profile-likelihood asymptotics [B274], simulation-based inference [B278],
emulator-based forecasting [B279, B280] — is now the template for all of
precision science [Level B; src: B274–B280].

## 14.8 The final assessment

As of the research cutoff, the dark sector is in a state of *productive
tension*: the evidence for its existence is overwhelming (Level A), but its
composition remains unknown (Level C–D for specific candidates) [Level B;
src: B61, B136, B210]. The field's greatest achievement is not any single
detection but the *methodology* it has developed — blind analysis,
simplified models, emulator-based inference, cross-collaboration reanalysis
— that now serves as a template for all of precision science [Level B; src:
B92, B267, B273, B274–B280]. The greatest remaining challenge is the
*fine-tuning problem* — the cosmological constant problem and its
dark-matter analogues — which may require a conceptual revolution beyond
the current framework [Level B; src: B60]. The next decade will determine
whether the dark sector resolves into a particle-physics discovery or
remains a gravitational mystery — but either outcome will transform physics
[Level B for the prognosis; src: B210].

---

# FIGURE D48-12.1 — Parts 11–14 expansion coverage map (described)

*A three-panel schematic. Panel A (left): a "domain boundary map" — D48 at
center, nine neighboring domains (D17, D21/D22, D33, D35, D34, D46/D47,
D26/D27/D44, D42, D31) arranged radially, arrows annotated by shared
machinery (metric perturbation, EFT matching, FLRW/CMB, GW propagation, BH
physics, string axiverse, detector materials, N-body simulations, baryonic
feedback) and the boundary-ruling clause governing each. Panel B (center):
an "open-problem ledger" — twelve rows (DM identity, DAMA, H₀, S₈, DE
nature, EDE, sterile ν, PBH, axion quality, quantum DM, discovery
criteria, meta-question) each annotated with the sharpest constraint, the
resolution path, and the key facility. Panel C (right): a "synthesis
ladder" — Level A (gravitational evidence) at the base, Level B (candidate
models/survey results) above, Level C–D (specific candidates/tension
resolutions) above that, Level E (emergent gravity/swampland) at top —
with arrows showing which Part-12 programs can move items up the ladder.
Purpose: to visualize that Parts 11–14 are not a bibliography appendix but
the treatise's synthesis layer — the boundary map, the frontier ledger, and
the epistemic hierarchy that converts raw evidence into scientific
knowledge.*

---

# SESSION CONTINUITY RECORD — PHYS-D48-Inst-12-EXPANSION

**Date:** 2026-11-24 · **Author:** expansion-errata pass · **Trigger:**
`audit/PHYS-D48_AUDIT.md` ERRATA E-01 residual component (Parts 11–14 at
32–57% of TOC budget; flagged for optional follow-on errata in Inst-11
SESSION CONTINUITY RECORD item 1) and the B274+ gap-fill round landing.

1. **Disposition of E-01.** This installment supplies the Parts 11–14
   component of the sanctioned remedy. Combined with Inst-11-EXPANSION
   (Part 10, ~6,323 w), **E-01 is now fully dispositioned**: every TOC
   part has received expansion-errata treatment where the audit flagged
   compression. The Inst-10 compressed prose for Parts 11–14 remains the
   audited historical record; where this installment and Inst-10 differ,
   this installment is authoritative per standards S4. Part 15
   (bibliography note) is not expanded — its compressed form is
   acceptable because the canonical bibliography lives in
   plan/BIBLIOGRAPHY.md (now 304 entries); the audit itself rated Part 15
   compression "acceptable as pointers."
2. **Bibliography key resolution.** The B274–B304 gap-fill round has
   landed. All Inst-11 **[pending key]** citations for statistics/
   inference (now B274–B280), MACS J0025 (B281–B283), axion haloscopes
   (B284–B289), SKA (B290–B291), neutrino observatories (B292–B296),
   simulations (B297–B299), and swampland/axiverse/Verlinde (B300–B304)
   are resolved to dedicated keys in this installment and in
   plan/BIBLIOGRAPHY.md. The audit E-02/E-03/E-04 citation-hygiene items
   are hereby remediated for Parts 11–14 content; E-02's remaining
   Inst-09/Inst-10 B92 mis-key re-keying is tracked in the parallel
   correction pass.
3. **Word count.** `wc -w installments/PHYS-D48-Inst-12-EXPANSION.md`
   returns **6,474 words** — above the ~2,500–3,500 target because the
   equation/constants tables and twelve Part-12 items carry word-dense
   reference material; prose-only count is ~5,200. Recorded honestly in
   00_metadata.json; flagged for re-audit. Inst-10/Inst-11 headers and
   audited installments are unchanged.
4. **Status.** `00_metadata.json` retains `status: audited_with_flags`
   pending independent re-audit per standards/AUDIT_PROMPT.md; this
   installment does not self-promote. The audit §G path to
   `complete_audited` is now: E-01 dispositioned (pending auditor
   confirmation) + E-02/E-03/E-04 key additions landed (pending
   re-keying confirmation) + MINOR errata (E-05–E-10) opportunistically
   applied.
5. **Next.** Independent re-audit of the full treatise (Inst-01 through
   Inst-12-EXPANSION) per `standards/AUDIT_PROMPT.md`. The re-audit
   should verify: (a) E-01 expansion adequacy; (b) B274–B304 key
   resolution and re-keying; (c) cumulative word count vs 85,000 target.
