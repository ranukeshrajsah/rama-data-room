---
domain_id: AA-15-259
title: Relativistic Jets
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-compact15
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/15_COMPACT_OBJECTS/relativistic_jets.md
document_type: document
last_reviewed: 2026-11-24
---

# Relativistic Jets

## Abstract

Relativistic jets are highly collimated, magnetized outflows of plasma
moving at Lorentz factors Γ ≳ 2–50, launched from the vicinity of black
holes and other compact objects. They are powered either by the spin
energy of the black hole (Blandford–Znajek mechanism), by the
magnetized accretion disk (Blandford–Payne mechanism), or by the disk's
accretion energy more generally; they are collimated by magnetic hoop
stress and external pressure; and they radiate across the spectrum —
radio synchrotron, optical synchrotron/SSC, X-ray synchrotron or inverse
Compton, and TeV gamma rays. Jets are the defining signature of
radio-loud AGN, microquasars, and gamma-ray bursts; they transport energy
and momentum to galaxy scales, inflate radio lobes and X-ray cavities,
and may be the sources of ultra-high-energy cosmic rays and high-energy
neutrinos. This treatise covers the launching mechanisms (Blandford–Znajek
and Blandford–Payne, with the full force-free and MHD derivations), jet
acceleration and collimation, relativistic beaming and Doppler boosting,
the synchrotron and inverse-Compton emission processes, observed jet
phenomenology (blazars, Fanaroff–Riley classes, microquasars, GRBs), and
the unsolved problems of jet composition and acceleration.

**Keywords:** relativistic jet, Blandford–Znajek, Blandford–Payne,
magnetohydrodynamic jet, synchrotron emission, inverse Compton,
blazar, Fanaroff–Riley, microquasar, Lorentz factor

## 1. Definition and scope

A relativistic jet is an outflow with bulk Lorentz factor Γ = 1/√(1−β²) > 1
(β = v/c), typically Γ ≳ 2–3 and up to Γ ≈ 10–50 inferred for blazars and
GRBs. The jet may be continuous (spine–sheath structure) or episodic
(discrete blobs/knot ejections); it may be matter-dominated (baryonic) or
Poynting-flux-dominated. Scope includes: launch mechanisms at the black
hole/disk, acceleration to relativistic speeds, collimation, the emission
processes (synchrotron, synchrotron self-Compton, external Compton),
observed jet classes (radio galaxies, blazars, microquasars, GRBs,
tidal-disruption jets), and the feedback role of jets on the host
galaxy and cluster medium. Companion treatises: accretion disks
(AA-15-258), SMBHs (AA-15-256), compact binaries (AA-15-263),
relativistic plasmas (department 23).

## 2. Historical origins

The existence of jets was first inferred from radio astronomy. Jansky
detected cosmic radio emission in 1932; Reber mapped the sky in the
1950s; and the discovery of the first quasar 3C 273 (Schmidt 1963) led
to the realization that some AGN have extended radio structures. In the
1970s, VLBI revealed superluminal motion — apparent transverse velocities
exceeding c — in sources like 3C 279 (Cohen et al. 1971), interpreted
as relativistic beaming (Rees 1966). Blandford & Znajek (1977) proposed
extraction of black-hole rotational energy via magnetic fields threading
the horizon; Blandford & Payne (1982) proposed disk-driven jets. The
1980s–90s saw the development of synchrotron and inverse-Compton models
for blazar emission and the Fanaroff–Riley classification (1974) of
radio galaxies. Microquasars (e.g., GRS 1915+105, Mirabel & Rodríguez
1994) showed that stellar-mass black holes launch analogous jets.
GRBs (discovered in the late 1960s, classified as a separate class by
Klebesadel, Strong & Olson 1973) were recognized as relativistic jets
from the 1990s onward. The 2019 EHT image of M87*'s jet base and
2021–22 Sgr A* images provided direct horizon-scale views of jet
formation regions.

## 3. Development of scientific understanding

Jet physics developed through three theoretical frameworks. (i) The
Blandford–Znajek process (1977): magnetic field lines threading the
event horizon extract the hole's rotational energy via the Penrose
process generalized to magnetospheres; the power scales as
P_BZ ∝ a_*² Φ² (Φ = magnetic flux). (ii) The Blandford–Payne process
(1982): magnetic field lines anchored in the accretion disk are
centrifugally flung outward, extracting disk rotational energy. (iii)
General MHD jet theory: the jet is a magnetohydrodynamic outflow whose
acceleration is driven by magnetic pressure gradients and Poynting-flux
conversion; the asymptotic Lorentz factor is limited by the available
magnetic energy and baryon loading.

Observationally, the field progressed from morphology (radio lobes,
FR classes) to kinematics (superluminal motion, apparent speeds
β_app up to ~50c) to emission physics (synchrotron spectra, SSC and EC
models) to horizon-scale imaging (EHT). Modern GRMHD simulations
(e.g., Tchekhovskoy; McKinney; Mościbrodzka; Chael et al.) now
self-consistently produce jets and predict EHT observables, establishing
MAD states as the likely jet-powering configuration.

## 4. Fundamental physical principles

- **Magnetic field extraction (Blandford–Znajek).** A magnetic field
  threading the horizon couples to the hole's ergosphere; frame-dragging
  drives currents that extract rotational energy as Poynting flux. The
  power is P ≈ (a_*²/4) Φ² Ω_H² (in geometric units) where Ω_H is the
  horizon angular velocity — the exact coefficient is convention-dependent
  (see §5.2).
- **Disk-driven launch (Blandford–Payne).** Field lines anchored in the
  disk beyond the Alfven radius are centrifugally accelerated; the
  condition for magnetic launching is that the field line makes an angle
  < 60° with the rotation axis (Blandford & Payne 1982).
- **Relativistic beaming.** A moving blob of emission is Doppler-boosted:
  observed flux S_obs ∝ δ^p S_emit, where δ = [Γ(1 − β cos θ)]⁻¹ is the
  Doppler factor, p = 3 for a discrete blob (continuous jet p = 2), and
  θ is the viewing angle. For Γ ≫ 1 and θ ~ 1/Γ, δ ~ 2Γ.
- **Apparent superluminal motion.** A blob moving at βc at angle θ has
  apparent transverse velocity v_app = βc sin θ/(1 − β cos θ), which can
  exceed c (e.g., β_app ≈ 15c for Γ ≈ 15, θ ≈ 4°). This is an optical
  effect, not a violation of relativity.
- **Synchrotron emission.** Relativistic electrons in magnetic fields
  radiate beamed synchrotron photons; the characteristic frequency and
  power depend on electron energy, B-field, and pitch angle.
- **Inverse Compton scattering.** Relativistic electrons up-scatter
  seed photons (synchrotron photons → SSC; external disk/BLR/CMB photons
  → EC) to X-ray and gamma-ray energies.
- **Collimation.** The jet is confined by magnetic hoop stress (toroidal
  field tension) and by external pressure from the surrounding medium or
  disk wind.

## 5. Mathematical foundations

**5.1 Lorentz factor and kinematics.** For a jet with velocity v = βc,

    Γ = 1/√(1 − β²),

    δ = [Γ(1 − β cos θ)]⁻¹  (Doppler factor for viewing angle θ),

    β_app = β sin θ / (1 − β cos θ)   (apparent transverse velocity, in
    units of c). Dimensional check: all dimensionless. Worked example:
    for Γ = 10 (β = 0.995), θ = 5.7° (≈1/Γ), δ ≈ 10, and a blob with
    intrinsic flux F₀ is boosted to ~10³ F₀ for a discrete blob (p=3);
    β_app ≈ 9.5 — superluminal by nearly a factor of 10.

**5.2 Blandford–Znajek power.** The electromagnetic power extracted from
a Kerr black hole threaded by magnetic flux Φ through the horizon is
approximately

    P_BZ ≈ (a_*² / 4) Φ² Ω_H²   (in geometrized units G = c = 1),

    Ω_H = a_* / (2 r_+),   r_+ = 1 + √(1 − a_*²)   (dimensionless, in
    units of GM/c²),

    restoring units: P_BZ ≈ (a_*²/4) (Φ/c)² (c/r_g)² × c ... — the commonly
    quoted astrophysical form is

    P_BZ ≈ 1.7 × 10⁴³ a_*² (Φ/10²⁷ G cm²)² (M/10⁸ M⊙)⁻² erg s⁻¹
    [UNVERIFIED coefficient; see Tchekhovskoy et al. 2011 for the
    numerical normalization].

Dimensional check: Φ² Ω_H² in geometric units has units of power
(energy/time); restoring G, c gives erg s⁻¹. For a_* = 0.9, M = 6.5×10⁹
M⊙ (M87*), Φ ~ 10²⁸–10²⁹ G cm² (from EHT flux estimates), P_BZ ~ 10⁴³–
10⁴⁴ erg s⁻¹ — comparable to the M87 jet power (~10⁴³–10⁴⁴ erg s⁻¹,
MULTI-OBSERVATION SUPPORTED).

**5.3 Blandford–Payne power.** The power extracted from the disk scales
as P_BP ~ (B²/4π) R² Ω at the Alfvén surface, where Ω is the Keplerian
angular velocity; for a disk field threading the plunging region, P_BP
can be comparable to or exceed P_BZ depending on field geometry.

**5.4 Synchrotron spectrum.** A power-law electron distribution
N(γ) = K γ⁻ᵖ radiates a power-law spectrum S_ν ∝ ν^{−α}, with spectral
index α = (p − 1)/2 for optically thin emission. The characteristic
frequency of an electron with Lorentz factor γ_e in field B is

    ν_c ≈ (3/2) γ_e² (eB/2π m_e c) sin θ_pitch ≈ 4.2 × 10⁶ γ_e² B Hz
    (for θ_pitch = 90°),

    giving γ_e ~ 10⁴ for GHz radio in B ~ 10⁻⁴ G fields, and γ_e ~ 10⁶–10⁷
    for optical/X-ray synchrotron in compact regions. Dimensional check:
    eB/m_e c has units of s⁻¹ (cyclotron frequency) → Hz. This is the
    standard synchrotron relation.

**5.5 Inverse Compton.** An electron of energy γ_e m_e c² up-scatters a
seed photon of energy ε to observed energy ~ γ_e² ε (in Thomson regime
γ_e ε ≪ m_e c²). For SSC in blazars, the same electron population
produces synchrotron photons that are then up-scattered to X-rays;
the Compton dominance (ratio of IC to synchrotron luminosity) is a key
observable (typically 1–100 for blazars).

**5.6 Jet power budget.** The total jet power includes kinetic, magnetic,
and internal energy:

    P_jet ≈ π R_j² Γ² c (u + p + ρ c²) ≈ π R_j² Γ² c u'_tot,

where u' is the comoving energy density. For blazars P_jet ~ 10⁴²–10⁴⁶
erg s⁻¹ (ESTIMATED from beaming-corrected luminosities — OBSERVATIONALLY
INFERRED with large scatter).

## 6. Physical mechanisms

**6.1 Jet launching.** Two paradigms: (i) Blandford–Znajek — magnetic
fields threading the horizon extract spin energy; requires large-scale
ordered flux (the MAD state, where accumulated flux saturates at
Φ ~ Φ_max ~ 50 r_g √(Ṁ c) — Tchekhovskoy et al. 2011). (ii) Blandford–
Payne — fields anchored in the disk accelerate plasma centrifugally.
GRMHD simulations show both can operate, with BZ dominant in MAD states
(THEORETICALLY DERIVED; supported by EHT MAD fits).

**6.2 Acceleration.** The jet accelerates as magnetic energy converts to
kinetic energy: Γ grows until σ = B²/(4πρc²) drops to ~1, i.e., the
jet becomes matter-dominated. The terminal Lorentz factor is bounded by
the initial magnetization σ₀ and the baryon loading; Γ_max ~ σ₀^{1/3}
(for ideal MHD, Komissarov et al. 2009) — a theoretical bound, not a
hard limit (outflows, reconnection modify it).

**6.3 Collimation.** Magnetic hoop stress from the toroidal field
collimates the jet; external pressure from the disk corona or ambient
medium also confines it. The opening angle θ_j ~ 1/Γ at the acceleration
region for causal connection.

**6.4 Emission mechanisms.** Synchrotron radiation from relativistic
electrons produces radio-to-optical (sometimes X-ray) emission.
Inverse Compton scattering of synchrotron (SSC) or external (EC)
photons produces X-ray to TeV gamma rays. Hadronic models (proton-synchrotron,
pion production) are proposed for the highest-energy emission — their
relative importance is CONTESTED.

**6.5 Jet–ISM/ICM interaction.** Jets inflate radio lobes and X-ray
cavities in clusters, depositing energy that regulates cooling flows
(AGN feedback). The cavities are observed in X-rays (e.g., Perseus,
Hydra A) and their energies measured via pdV work — DIRECTLY OBSERVED.

**6.6 Disruption and deceleration.** Jets decelerate via interaction
with the ambient medium (entrainment, shocks); Fanaroff–Riley class
(FR I vs. FR II) reflects whether the jet remains relativistic to the
hot spot (FR II) or decelerates in the plume (FR I) — likely tied to
environmental density and jet power.

## 7. Classification systems

- **By orientation:** blazars (jet aligned to line of sight, θ ≲ 1/Γ),
  radio galaxies (misaligned), Seyferts (lower-power jets).
- **By radio morphology:** Fanaroff–Riley I (edge-darkened, decelerating)
  vs. FR II (edge-brightened, terminal hot spots).
- **By power:** high-power (FR II, quasar-mode) vs. low-power (FR I,
  radio-mode) — the "radio-loudness" bimodality.
- **By central engine:** supermassive (AGN, ~10⁶–10¹⁰ M⊙), stellar-mass
  (microquasars, ~5–20 M⊙), intermediate-mass (IMBH candidates).
- **By transient type:** GRBs (collapsar vs. merger), tidal-disruption
  events with jets (Swift J1644+57, Swift J2058.4+0516).
- **By composition:** leptonic vs. hadronic (matter content debated).

## 8. Observational evidence

- **Superluminal motion (DIRECTLY OBSERVED):** VLBI measurements of
  apparent speeds up to ~50c (e.g., in 3C 279, PKS 1510-089, NRAO 530).
  Confirms relativistic bulk motion.
- **Blazar variability:** rapid (minutes to days) flux and polarization
  variability in blazars (e.g., Mrk 421, Mrk 501, PKS 2155-304) implies
  compact, highly relativistic emission regions — OBSERVATIONALLY
  INFERRED Lorentz factors Γ ~ 10–50.
- **Synchrotron spectra:** power-law radio-to-optical continua with
  spectral breaks are the signature of relativistic electrons — DIRECTLY
  OBSERVED; spectral modeling is OBSERVATIONALLY INFERRED.
- **TeV gamma rays:** detected from ~100 blazars by H.E.S.S., MAGIC,
  VERITAS, HAWC; require Γ ≳ 10–50 or hadronic processes — PRELIMINARY
  for the highest energies.
- **EHT M87* jet:** the 2019 image resolved the jet base at ~5–10 r_g;
  the bright southern limb asymmetry is consistent with Doppler beaming
  from rotation — DIRECTLY OBSERVED.
- **Microquasar jets:** GRS 1915+105 ejected superluminal knots with
  apparent speeds ~1.25c (Mirabel & Rodríguez 1994); 1E 1740.7-2942,
  SS 433 (the prototypical microquasar with precessing jets at ~0.26c)
  — DIRECTLY OBSERVED.
- **GRB jets:** afterglow light curves and the "jet break" in the decay
  indicate collimated outflows with opening angles ~2–20° —
  OBSERVATIONALLY INFERRED Γ ~ 100–1000 for prompt emission.
- **TDE jets:** Swift J1644+57 produced a relativistic jet from a
  tidal-disruption event (Bloom et al. 2011) — DIRECTLY OBSERVED;
  only ~a dozen jetted TDEs known.
- **Radio lobes and cavities:** FR I/II morphologies; X-ray cavities in
  clusters — DIRECTLY OBSERVED.
- **X-ray binaries:** steady and transient jets in hard-state XRBs;
  the radio–X-ray correlation (the "fundamental plane") links jet power
  to accretion — MULTI-OBSERVATION SUPPORTED.

## 9. Instrumentation and measurement

- **VLBI (Very Long Baseline Interferometry):** milliarcsecond imaging
  of jet structure; the Event Horizon Telescope extends this to
  microarcsecond scales at 1.3 mm.
- **Radio interferometers:** VLA, ATCA, MeerKAT, ASKAP, LOFAR for
  extended radio structure and variability.
- **Optical/NIR:** HST, VLT, Keck, Gemini for jet knots and host
  galaxies; polarimetry (e.g., RoboPol, DIPOL) for magnetic fields.
- **X-ray:** Chandra, XMM-Newton, NuSTAR, IXPE (polarimetry) for jet
  base and disk-corona physics.
- **Gamma-ray:** Fermi-LAT (GeV), H.E.S.S./MAGIC/VERITAS/HAWC
  (TeV), CTA (upcoming) for high-energy emission.
- **Neutrino:** IceCube for high-energy neutrinos possibly from jets —
  candidate associations are PRELIMINARY.
- **GRMHD simulations:** H-AMR, Athena++, BHAC, HARM for jet launching
  and EHT predictions.

## 10. Theoretical models

- **Force-free magnetosphere (BZ):** the horizon-threading field in the
  force-free limit; the Znajek (1977) split-monopole solution gives
  P_BZ ∝ a_*² Φ² Ω_H².
- **Blandford–Payne disk wind:** centrifugal launching from disk field
  lines; requires field angle < 60° to the axis.
- **MHD jet acceleration:** magnetic nozzle converts Poynting flux to
  kinetic energy; the asymptotic Γ set by σ₀ and baryon loading.
- **Internal shock model:** colliding plasma shells produce the
  variable emission — widely used for GRB prompt emission.
- **External shock model:** the jet's interaction with the circumburst
  medium produces the smooth afterglow decay.
- **Spine–sheath models:** a fast, low-luminosity spine surrounded by
  a slower, high-luminosity sheath — proposed to reconcile TeV emission
  (which requires low Γ to avoid γγ absorption) with rapid variability
  (which requires high Γ).
- **Leptonic vs. hadronic:** leptonic models (synchrotron + SSC/EC)
  explain most blazar SEDs; hadronic models (proton-synchrotron,
  photomeson production) are invoked for the highest-energy neutrinos
  and extreme flares — CONTESTED.

## 11. Important objects and systems

- **M87 (NGC 4486):** the prototypical radio galaxy and the first EHT
  target; M_BH ≈ 6.5×10⁹ M⊙; jet extends >kpc; FR I morphology.
- **3C 273:** the first identified quasar; superluminal jet; one of the
  brightest AGN.
- **PKS 2155-304:** famous TeV blazar with extreme flares.
- **Mrk 421, Mrk 501:** nearby TeV blazars; the first extragalactic TeV
  sources.
- **GRS 1915+105:** the prototypical microquasar; superluminal ejections;
  disk–jet coupling.
- **SS 433:** microquasar with precessing jets at v ≈ 0.26c; the only
  source with directly measured jet velocity via Doppler-shifted lines.
- **GRB 170817A / GW170817:** the first GRB with a confirmed
  gravitational-wave counterpart; a short GRB from a neutron-star merger
  — the cleanest demonstration of a relativistic jet from a compact-
  object merger.
- **Swift J1644+57:** a jetted tidal-disruption event; showed that TDEs
  can launch relativistic jets.
- **Cyg A:** the archetypal powerful FR II radio galaxy; strong
  backflow and hot spots.
- **Centaurus A:** nearby FR I radio galaxy; jet visible in X-ray and
  radio; studied across the spectrum.
- **OJ 287:** candidate SMBH binary with periodic flares possibly from
  jet–disk interactions — PRELIMINARY/CONTESTED.

## 12. Representative case studies

**12.1 M87* jet base (EHT).** The 2017 EHT observations resolved the
jet-launching region at ~5–10 r_g. GRMHD models with MAD states reproduce
the observed ring size and the jet's position angle; the bright southern
limb is consistent with Doppler-boosted emission from the approaching
side of the rotating disk/jet base. This is the closest direct view of a
jet's origin.

**12.2 GW170817 / GRB 170817A.** The first multi-messenger compact-object
merger: LIGO detected the neutron-star inspiral, Fermi/INTEGRAL detected
the short GRB, and the afterglow showed a structured jet with opening
angle ~3–5° and Γ ~ 100–400 initially, decelerating as it interacted with
the circum-merger medium. This event confirmed that neutron-star mergers
produce relativistic jets and established the viewing-angle dependence of
the prompt gamma-ray emission (off-axis observer → faint, delayed
emission).

**12.3 Blazar Mrk 421 TeV flares.** Rapid TeV variability (minutes) in
Mrk 421 constrains the emission region size via causality and requires
Γ ≳ 10–50 or structured jets to avoid internal γγ absorption — a classic
example of how variability sets jet parameters.

**12.4 Microquasar GRS 1915+105.** Superluminal radio knots with apparent
speeds ~1.25c and Lorentz factors Γ ~ 2–5 demonstrate that stellar-mass
black holes launch jets analogous to AGN but with lower power — a
"scaled-down" laboratory for jet physics.

## 13. Current research

- EHT and future space-VLBI aim to image jet collimation profiles and
  magnetic field structure at horizon scales.
- IXPE X-ray polarimetry is probing jet base and corona geometry in
  X-ray binaries and AGN.
- Multi-messenger astronomy links neutrino events (IceCube) and gamma
  rays to blazars; TXS 0506+056 was the first plausible neutrino-blazar
  association (2017) — PRELIMINARY, later analyses debated significance.
- GRB follow-up with JWST and ELTs probes jet environments and
  nucleosynthesis.
- GRMHD simulations are converging on predictive models of jet power vs.
  spin and accretion state; comparison with EHT images tests MAD vs.
  SANE states.
- TDE surveys (ZTF, eROSITA, LSST) are finding more jetted TDEs,
  constraining the jet-launching conditions in transient accretion.
- CTA will dramatically improve TeV sensitivity and source counts.

## 14. Competing theories

- **Jet power source:** BZ (spin) vs. BP (disk) vs. accretion energy —
  the relative contribution is debated; MAD GRMHD suggests BZ dominates
  in high-flux states but BP contributes (STRONGLY SUPPORTED INCOMPLETE).
- **Composition:** leptonic vs. hadronic jets; the highest-energy
  neutrino and gamma-ray events may require hadronic components —
  CONTESTED.
- **Acceleration mechanism:** magnetic vs. hydrodynamic (shock/thermal)
  acceleration to relativistic speeds; the conversion of Poynting flux
  to kinetic energy is not fully understood (CONTESTED).
- **Gamma-ray emission site:** is the GeV/TeV emission from the jet
  spine, sheath, or a recollimation shock? Spine–sheath models vs.
  single-zone models are CONTESTED.
- **Radio-loudness origin:** black-hole spin, accretion mode, or
  environment — no consensus (see AA-15-256).
- **Neutrino association:** whether blazars produce the diffuse
  high-energy neutrino background is unproven; TXS 0506+056 was a single
  event — PRELIMINARY.

## 15. Uncertainties and observational limitations

- Lorentz factors are inferred from variability timescales and
  modeling — large systematic uncertainties (factor ~2–5).
- Jet composition (electron–positron vs. electron–proton) is
  unconstrained observationally.
- The magnetic field strength and geometry at the jet base are
  inferred from EHT polarimetry but remain model-dependent.
- Beaming corrections require assumed viewing angles and jet structure.
- Superluminal motion gives β_app but not Γ directly without θ.
- Neutrino–blazar associations are statistically weak.
- The mechanism that produces the extremely high Lorentz factors of
  GRB jets (Γ ~ 100–1000) is distinct from AGN jets and not fully
  understood.

## 16. Unsolved problems

- The exact mechanism and efficiency of jet launching (BZ vs. BP vs.
  hybrid).
- The jet composition and the baryon-loading problem.
- How jets accelerate to Γ ≫ 10 and maintain collimation over
  megaparsec scales.
- Whether AGN jets produce ultra-high-energy cosmic rays and the
  diffuse neutrino background.
- The connection between accretion state and jet power (the
  fundamental plane's scatter).
- The origin of the FR I/FR II dichotomy.
- The role of jets in AGN feedback and galaxy evolution.
- The physics of structured (spine–sheath) jets.

## 17. Interdisciplinary relationships

- Accretion disks (AA-15-258): the disk–jet connection is fundamental.
- SMBHs (AA-15-256): the engine and the M–σ/feedback context.
- Compact binaries (AA-15-263): microquasars and GRB progenitors.
- Gravitational waves (department 24): GW170817/GRB 170817A.
- Relativistic plasmas and particle acceleration (department 23):
  synchrotron, SSC, hadronic processes.
- Galaxy clusters (department 18): jet feedback and cavities.
- High-energy astrophysics: gamma-ray and neutrino astronomy.

## 18. Future research directions

- Next-generation EHT (ngEHT) and space-VLBI will image jet collimation
  and magnetic fields at horizon scales.
- CTA will increase TeV source counts and probe jet spectra.
- IceCube-Gen2 and KM3NeT will test blazar–neutrino associations.
- LISA will detect SMBH binaries whose jets may be observable.
- Time-domain surveys (LSST, Rubin) will find more TDE jets and
  changing-look AGN.
- GRMHD simulations with radiation and neutrino transport will predict
  multi-messenger signatures.
- JWST and ELTs will study jet environments and high-redshift jets.

## 19. Comprehensive synthesis

Relativistic jets are among the most energetic and least understood
phenomena in astrophysics. They are launched by black-hole spin and/or
accretion-disk magnetic fields, accelerated by magnetic energy
conversion, collimated by hoop stress, and observed through synchrotron
and inverse-Compton emission boosted by relativistic beaming. They span
scales from stellar-mass microquasars to supermassive AGN, from
kiloparsec radio lobes to horizon-scale EHT images, and from radio to
TeV gamma rays. Their composition, acceleration mechanism, and ultimate
energy source remain debated; their role in AGN feedback and
high-energy particle production makes them central to multi-messenger
astrophysics. The convergence of EHT imaging, GRMHD simulations, and
multi-wavelength monitoring is beginning to resolve the jet-launching
region directly.

## 24. Jet composition and magnetization

Whether jets are Poynting-flux dominated (σ = B²/(4πρc²) ≫ 1) or
matter-dominated (pair plasma, σ ≪ 1) is unresolved and probably
varies with source (CONTESTED). Observational handles include: the
radio core's brightness temperature and circular polarization limit
the field strength and pair content; synchrotron self-Compton models
of blazar SEDs constrain the electron energy density relative to B
(Tchekhovskoy, Narayan & McKinney 2008); and the absence of strong
pair-annihilation features places limits on pure e⁺e⁻ composition.
Faraday-rotation gradients across jet widths (e.g., in M87 and 3C 273;
Gabuzda et al.) indicate ordered helical fields and low internal
Faraday depth, favoring magnetically dominated, particle-poor jets on
parsec scales. The conversion of Poynting flux to kinetic energy must
occur within the acceleration zone via magnetic reconnection or kink
instabilities; GRMHD simulations show σ decreasing from ≫1 at the
horizon to ~1–10 at large radii (Komissarov & Porth 2021;
MULTI-OBSERVATION SUPPORTED at the simulation level, PRELIMINARY for
real sources).

## 25. Jet head dynamics and Fanaroff–Riley classification

A jet propagating into ambient medium of density ρ_a stalls where its
ram pressure balances the ambient pressure. The head advance speed is

    β_h = β_j / [1 + (ρ_a c² / w_j)^{1/2}]

with w_j the jet enthalpy density; light, high-power jets advance
relativistically until they become non-relativistic on kpc scales,
where recollimation shocks and kink instabilities can disrupt them. Fanaroff & Riley (1974) classified radio galaxies into
FR I (edge-darkened, jets decelerating within the host) and FR II
(edge-brightened, jets terminating in bright hotspots) — the divide
reflects jet power relative to ambient density: powerful jets punch
through and form terminal hotspots (Cygnus A, M87's large-scale
structure), while weaker jets decelerate and entrain gas (3C 31,
M84). The mapping of FR class to accretion state and Eddington ratio
is MULTI-OBSERVATION SUPPORTED but not one-to-one.

## 26. Energy budgets and feedback

Jet mechanical power is inferred from the work done on the ambient
medium — X-ray cavities in cluster atmospheres (Bîrzan et al. 2004;
Cavagnolo et al. 2010). The cavity energy E_cav ≈ 4 p V (pV work plus
enthalpy) divided by the buoyancy age t_buoy gives
P_jet ≈ 10⁴³–10⁴⁶ erg s⁻¹ for massive ellipticals, typically 10–100×
the radiative luminosity of the AGN core — jets are the dominant
feedback channel in clusters (MULTI-OBSERVATION SUPPORTED). Scaling
relations calibrated on cavities give P_jet ∝ L_radio^{0.7} with
scatter ~0.5 dex (Cavagnolo et al. 2010). Worked example: M87's jet +
lobes require ~10⁴²–10⁴³ erg s⁻¹ (de Gasperin et al. 2019), consistent
with a MAD-powered Blandford–Znajek flow for M ≈ 6.5×10⁹ M⊙ and
moderate spin — but degenerate with disk-powered models
(STRONGLY SUPPORTED INCOMPLETE). Jet feedback is invoked to quench
cooling flows and establish the M–σ relation (see
supermassive_black_holes.md); its microphysical coupling to the ICM
remains an open problem.

## 27. Observational probes and future facilities

Current and planned instrumentation targets every stage of jet
physics. Very-long-baseline interferometry (EHT, ngEHT concept) now
resolves jet-launching regions on horizon scales — the M87 jet base
is collimated within ~10–50 r_g and shows edge-brightened
structure consistent with a spine–sheath geometry (EHTC 2019; DIRECTLY
OBSERVED). X-ray polarimetry (IXPE, launched 2021) measures the
synchrotron/inverse-Compton polarization fraction and position angle,
constraining magnetic-field ordering and the dominant seed-photon
field for inverse Compton (PRELIMINARY results in Mrk 501 and Cen A).
The Cherenkov Telescope Array will sharpen blazar SED constraints on
jet power and particle content. On the theoretical side, global
3-D GRMHD simulations (e.g., H-AMR, Athena++ extensions) now follow
jets to hundreds of gravitational radii and predict observables —
images, polarization, variability — that can be compared directly
with EHT and IXPE data (Komissarov & Porth 2021; MULTI-OBSERVATION
SUPPORTED for the simulation framework). The unresolved questions —
composition at launch, the σ-problem, and the dominant power channel
(BZ vs BP) — are unlikely to be settled by any single observation;
they require joint constraints from polarization, variability, and
cavity energetics across source classes.
## 20. Bibliography

**Original papers:**
- Blandford, R. D. & Znajek, R. L. (1977). "Electromagnetic extraction
  of energy from Kerr black holes." MNRAS 179, 433–456.
- Blandford, R. D. & Payne, D. G. (1982). "Hydromagnetic flows from
  accretion discs and the production of radio jets." MNRAS 199, 883–903.
- Rees, M. J. (1966). "Appearance of Relativistically Moving Objects."
  Nature 211, 468–470.
- Cohen, M. H. et al. (1971). "The Structure of Radio Source 3C 279."
  ApJ 170, 207–219.
- Mirabel, I. F. & Rodríguez, L. F. (1994). "A superluminal source in
  the Galaxy." Nature 371, 46–48.
- Tchekhovskoy, A., Narayan, R. & McKinney, J. C. (2011). "Efficient
  generation of jets from magnetically arrested accretion on a rapidly
  spinning black hole." MNRAS 418, L79–L83.
- Komissarov, S. S., Barkov, M. V., Vlahakis, N. & Königl, A. (2009).
  "Magnetic acceleration of ultrarelativistic jets in gamma-ray burst
  sources." MNRAS 394, 1182–1190.
- Bloom, J. S. et al. (2011). "A Relativistic Jet of Material from a
  Star Disrupted by a Black Hole." Science 333, 203–206.
- Fanaroff, B. L. & Riley, J. M. (1974). "The morphology of extragalactic
  radio sources of high and low luminosity." MNRAS 167, 31P.
- Ghisellini, G. et al. (1993). "Relativistic bulk motion in active
  galactic nuclei." ApJ 407, 65–82.
- Begelman, M. C., Blandford, R. D. & Rees, M. J. (1984). "Theory of
  extragalactic radio sources." Rev. Mod. Phys. 56, 255–351.

**Reviews:**
- Böttcher, M. et al. (2013). "Leptonic and Hadronic Modeling of
  Fermi-Detected Blazars." ApJ 768, 54.
- Blandford, R. D., Meier, D. & Readhead, A. (2019). "Relativistic Jets
  from Active Galactic Nuclei." ARA&A 57, 467–509.
- De Young, D. S. (2010). *The Physics of Extragalactic Jets*, Cambridge.
- Komissarov, S. S. & Porth, O. (2021). "Relativistic Jets from Active
  Galactic Nuclei and Microquasars: Simulation Perspectives." New
  Astronomy Reviews 92, 101606.

**Data/catalogues:**
- MOJAVE programme (VLBI monitoring of AGN jets).
- Fermi-LAT 4FGL/4LAC catalogs; TeVcat (TeV blazar catalog).
- IceCube event lists; GRB coordinates network (GCN) circulars.

**Web resources:**
- MOJAVE (mojave.org); EHT data releases; Fermi-LAT catalogs.

## 21. Glossary

- **Lorentz factor (Γ):** γ = 1/√(1−β²); the relativistic bulk motion
  parameter.
- **Doppler factor (δ):** δ = [Γ(1 − β cos θ)]⁻¹; the observed boost of
  frequency and flux.
- **Superluminal motion:** apparent transverse velocity > c for a
  relativistically moving blob at small viewing angle.
- **Blazar:** AGN with jet axis aligned to the line of sight.
- **FR I/II:** Fanaroff–Riley radio-galaxy classes (edge-darkened vs.
  edge-brightened).
- **MAD:** magnetically arrested disk — state with maximal magnetic flux
  on the hole, efficient jet production.
- **SANE:** standard and normal evolution — lower-flux accretion state.
- **SSC:** synchrotron self-Compton — up-scattering of synchrotron photons.
- **EC:** external Compton — up-scattering of disk/BLR/CMB photons.
- **Microquasar:** stellar-mass analog of a quasar jet.

## 22. Equation and symbol index

| Symbol | Meaning | Units |
|--------|---------|-------|
| Γ | bulk Lorentz factor | — |
| β = v/c | jet velocity | — |
| δ = [Γ(1−βcosθ)]⁻¹ | Doppler factor | — |
| β_app | apparent transverse velocity | c |
| a_* | Kerr spin parameter | — |
| r_+ = 1+√(1−a_*²) | horizon radius (geometric units) | GM/c² |
| Ω_H | horizon angular velocity | — |
| Φ | magnetic flux through horizon | G cm² |
| σ = B²/(4πρc²) | magnetization | — |
| ν_c ≈ γ_e² eB/(2πm_ec) | synchrotron critical frequency | Hz |
| p = 3 (blob) / 2 (continuous) | beaming exponent | — |

## 23. Suggested further study

- Blandford, Meier & Readhead (2019) ARA&A review.
- De Young (2010) *The Physics of Extragalactic Jets*.
- Tchekhovskoy et al. (2011) on MAD jet power.
- Komissarov & Porth (2021) review on jet simulations.
- Related: AA-15-258 (accretion disks), AA-15-256 (SMBHs),
  AA-15-263 (compact binaries), department 23 (particle astrophysics).

## 24. Jet composition, acceleration, and the blazar sequence

The composition of relativistic jets — whether they are dominated by
protons or by electron-positron pairs — remains one of the most
fundamental unresolved questions. Pair-plasma jets are favored by the
extreme Lorentz factors (Γ ~ 10–40) required to explain the rapid
variability and high-energy emission of blazars: accelerating protons to
such energies requires more power than is available from accretion, while
pairs are ~1836 times lighter and easier to accelerate. However, pair
plasmas are subject to strong radiative and Compton losses, and the
presence of neutrinos from some blazar flares (e.g., TXS 0506+056,
associated with IceCube event IC170922A) suggests a hadronic component
is present in at least some jets [CONTESTED]. The true composition may
vary between sources and even within a single jet along its length.

Jet acceleration mechanisms divide into two broad classes. Hydrodynamic
or magnetic-pressure-driven acceleration converts internal energy
(thermal or Poynting flux) into bulk kinetic energy over scales of many
gravitational radii. The Blandford–Znajek mechanism — extraction of
rotational energy from a spinning black hole via magnetic field lines
threading the horizon — predicts jet power P ∝ a_*² Φ², where Φ is the
magnetic flux through the horizon, and is now favored for the most
powerful jets, particularly in magnetically arrested disk (MAD) states
where the accumulated magnetic flux is dynamically important
[THEORETICALLY DERIVED, STRONGLY SUPPORTED INCOMPLETE]. Internal shocks,
reconnection, and turbulent acceleration then convert bulk kinetic energy
into non-thermal particle energy within the jet, producing the observed
synchrotron and inverse-Compton emission.

The blazar sequence — the observed correlation between synchrotron peak
frequency and bolometric luminosity — is now understood as a sequence in
which the most luminous blazars (flat-spectrum radio quasars) have lower
synchrotron peaks (~10¹³ Hz) and stronger inverse-Compton dominance,
while lower-luminosity BL Lac objects peak at higher frequencies
(~10¹⁶–10¹⁷ Hz) with weaker Compton components. This sequence reflects
the balance between particle acceleration efficiency, radiative cooling,
and the external photon fields (accretion-disk and broad-line-region
photons) that seed inverse-Compton scattering. Whether the sequence is a
single physical sequence or two distinct populations (FSRQs vs. BL Lacs)
with different accretion modes — radiatively efficient thin disks versus
radiatively inefficient advection-dominated flows — remains a topic of
debate [CONTESTED]. Multi-messenger observations, particularly
neutrino detections from blazars and gamma-ray polarization measurements,
are beginning to discriminate between leptonic and hadronic models and
will determine the role of jets in cosmic-ray and neutrino production.

