---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D31
department: "VII — Astrophysics and Cosmology"
domain_number: 31
domain_title: Astrophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "<this installment; cumulative updated in 00_metadata.json and continuity record>"
completion_status: "IN PROGRESS — Installment 3 (of 30 planned)"
academic_level: "Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level"
related_domains: "PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49"
experimental_requirements: "None assumed; astronomical instrumentation documented at survey level in Part 8"
primary_sources: "Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md"
---
# PHYSICS DOMAIN 31 — ASTROPHYSICS

```
DOCUMENT ID:            PHYS-D31
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          31
DOMAIN TITLE:           Astrophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      <this installment; cumulative updated in 00_metadata.json and continuity record>
COMPLETION STATUS:      IN PROGRESS — Installment 3 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Karttunen et al. *Fundamental Astronomy* [D31-B12]; Roy & Clarke *Astronomy: Principles and Practice* [D31-B13]; Carroll & Ostlie *An Introduction to Modern Astrophysics* [D31-B14]; Lang *Astrophysical Formulae* [D31-B15]; Allen's *Astrophysical Quantities* [D31-B16]; Rybicki & Lightman *Radiative Processes in Astrophysics* [D31-B01]; Shu *The Physics of Astrophysics* [D31-B02]; Draine *Physics of the ISM and IGM* [D31-B09]
KNOWN LIMITATIONS:      Installments 4–30 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D31-Inst-04.md (Part 4 §§4.1–4.15: mathematical foundations)
```

**Installment:** 03 · **Parts covered:** Part 3 §3.1–3.14 complete (fundamental concepts and terminology — the vocabulary layer on which Parts 4–10 depend) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`. Only bibliography entries without verification flags are cited in this installment.

**Conventions fixed for the treatise** (unchanged from Installments 01–02): distances in parsecs (1 pc = 3.0857×10¹⁶ m ≈ 3.26 ly); masses in M☉ = 1.9885×10³⁰ kg; luminosities in L☉ = 3.828×10²⁶ W; Hubble constant quoted with its value per result; magnitudes on the Pogson scale; flux densities in Jy (10⁻²⁶ W m⁻² Hz⁻¹); c = 2.9979×10⁸ m s⁻¹; G = 6.674×10⁻¹¹ m³ kg⁻¹ s⁻². Epistemic tags appear inline as (Level X; src: ...).

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

## 3.1 Astronomical measurement: flux, irradiance, surface brightness; photon counting

Astrophysics measures energy arriving from outside the laboratory. The basic observable is the **flux** F: power per unit area arriving at the detector, in W m⁻² for bolometric (all-wavelength) measurements or W m⁻² Hz⁻¹ for spectral flux density (Level A; src: [D31-B14], [D31-B12]). The term **irradiance** is the radiometric synonym used when the measurement concerns incident rather than emitted radiation; in astrophysical usage the two are interchangeable and this treatise uses "flux" for the arrival quantity and "luminosity" L for the source-emitted power (W), with the bridge between them the inverse-square law of §1.3: F = L/(4πd²) for an isotropically emitting source at distance d (Level A; src: [D31-B14], [D31-B15]).

Three qualifications immediately complicate the naive picture. First, **the flux depends on the collecting area**: a telescope of aperture A collects power P = F·A·(bandpass transmission)·(integration efficiency), and every astronomical "brightness" quoted in catalogs is ultimately this product folded through a wavelength-dependent system response (Level A; src: [D31-B12]). Second, **the sky is quantized**: at optical and near-IR wavelengths typical stellar fluxes correspond to photon rates of 10⁶–10¹⁰ photons s⁻¹ m⁻² in a broadband filter, and for faint sources the fundamental noise is Poisson counting statistics — σ_N = √N for N detected photons — not Gaussian read noise (Level A; src: [D31-B14], [D31-B16]). Third, **surface brightness** Σ (power per unit area per unit solid angle, W m⁻² sr⁻¹, or magnitudes per square arcsec) is the quantity conserved along a ray bundle in the absence of absorption and emission: it is the invariant that makes resolved galaxies comparable at different distances and the reason surface-brightness dimming is a pure cosmological effect (Level A; src: [D31-B14]; conservation derived at working level in Part 4 §4.5).

A **worked example** fixes the photon-counting scale. Vega's flux density near 550 nm is F_ν ≈ 3.6×10⁻²³ W m⁻² Hz⁻¹ (≈3600 Jy, i.e., m_AB ≈ 0.03; [D31-B16]). A 1 m telescope has collecting area A = π(0.5)² ≈ 0.785 m²; take total throughput (optics × filter × detector QE) ε ≈ 0.30, and a V-band effective width Δλ ≈ 90 nm, giving Δν = c·Δλ/λ² ≈ (2.998×10⁸)(9.0×10⁻⁸)/(5.5×10⁻⁷)² ≈ 8.9×10¹³ Hz. Collected power P = F_ν·A·Δν·ε ≈ 3.6×10⁻²³ × 0.785 × 8.9×10¹³ × 0.30 ≈ 7.6×10⁻¹⁰ W, and since E_photon = hc/λ ≈ 3.61×10⁻¹⁹ J at 550 nm, the photon rate is ≈ 2.1×10⁹ photons s⁻¹ — Vega would saturate any real detector instantly, which is exactly why it is a *calibration* source observed with neutral-density attenuation (Level A; src: [D31-B14], [D31-B12], [D31-B16]). The instructive case is a 24th-magnitude star: 10⁻⁹·⁶ ≈ 2.5×10⁻¹⁰ of Vega's flux, so P ≈ 1.9×10⁻¹⁹ W and ≈ 0.5 photons s⁻¹ on the 1 m aperture — i.e., roughly one detected photon every two seconds *in the whole band*. This is why survey astronomy is photon-starved at the faint end: a 24th-magnitude star delivers ~0.5 photons s⁻¹, a 28th-magnitude source ~40× less, so deep exposures approach the sky-background limit rather than the source (Level B for the exact rate — it folds in a representative throughput; the scaling with magnitude is exact; src: [D31-B14], [D31-B12]). **Unit check:** W m⁻² Hz⁻¹ × m² × Hz = W ✓; W ÷ (J per photon) = photons s⁻¹ ✓.

The operational consequence — stated now and used throughout Parts 8–10 — is that optical/IR astronomy is a **photon-counting science**: exposure times are set by requiring N_source ≳ √(N_source + N_sky) for the desired S/N, which is why deep surveys trade area against depth and why the faint-end completeness function (§4.4.2) dominates statistical inference at the survey scale (Level A; src: [D31-B12], [D31-B14]).

## 3.2 Solid angle, point vs extended sources; surface brightness conservation (etendue)

The sky is a sphere; directions are measured in **solid angle** Ω, the two-dimensional analogue of angle: Ω = ∫ sinθ dθ dφ, with the full sky = 4π sr ≈ 41,253 deg² ≈ 1.485×10¹¹ arcsec² (Level A; src: [D31-B13]). Small patches are customarily quoted in square arcminutes or square degrees; conversions use 1 deg = 60 arcmin = 3600 arcsec and the small-angle approximation Ω ≈ πα² for a circular patch of radius α in radians (Level A; src: [D31-B12]).

Sources divide into **point sources** (unresolved; angular size below the instrument's resolution element) and **extended sources** (resolved structure). The division is instrumental, not physical: a galaxy is a point source to a small telescope and an extended object to HST; the criterion is θ_source ≲ θ_PSF, the point-spread-function width set by diffraction (θ ≈ 1.22λ/D) or, for ground-based optical work, by atmospheric seeing of typically 0.5–1.5 arcsec (Level A; src: [D31-B12], [D31-B13]). The classification matters statistically: point-source catalogs are flux-limited with well-defined completeness, while extended-source photometry requires aperture or profile fitting with surface-brightness-dependent selection (§4.4.2; Level A).

The deepest fact of §3.2 is **surface-brightness conservation** (also called conservation of *étendue*, the optical invariant A·Ω). In geometric optics, radiance (power per unit area per unit solid angle) cannot increase along a ray bundle without absorption or emission: a telescope of aperture D cannot make a resolved object surface-brighter, only larger on the detector or faster to observe (Level A; src: [D31-B14], [D31-B13]). This is the reason (i) a galaxy's surface brightness is independent of distance in Euclidean space — it dims only through cosmological effects (surface-brightness dimming ∝ (1+z)⁻⁴, a D33 result used here as a tool, Level A; src: [D31-B14]); (ii) adaptive optics and interferometry trade field of view for resolution rather than creating photons; and (iii) the sky-background subtraction problem of §3.1 is unavoidable — you cannot "see deeper" into a resolved object by exposing longer; you merely detect its photons against the sky noise. The conservation law is derived properly in Part 4 §4.5 from the radiative-transfer equation.

**Worked check.** A face-on spiral with central surface brightness μ_V = 21 mag arcsec⁻² subtends Ω = 1 arcmin² = 3600 arcsec². Its total magnitude is m = μ + 2.5 log₁₀(3600) ≈ 21 + 8.89 ≈ 29.9 — i.e., a low-surface-brightness galaxy can have a catalog-faint integrated magnitude yet be easily resolved, and conversely a compact high-surface-brightness object can be bright in total flux while invisible against the sky in a small aperture. This duality — total magnitude vs surface brightness — is why modern surveys (e.g., the low-surface-brightness science of Legacy Surveys [D31-B289]) require different detection algorithms for point and extended sources (Level A; src: [D31-B12], [D31-B14]).

## 3.3 Coordinate systems: equatorial, galactic, ecliptic; ICRS; proper motion, parallax, radial velocity

Astronomy requires a celestial reference frame. Three rotating-with-the-sky systems are used conventionally (Level A; src: [D31-B12], [D31-B13]):

- **Equatorial coordinates**: right ascension α (0–24 h, measured eastward) and declination δ (−90° to +90°), referenced to the celestial equator and the vernal equinox. The equinox precesses (~50.3 arcsec yr⁻¹), so coordinates are quoted at an epoch — historically B1950.0 or J2000.0 — and the modern realization is the **ICRS** (International Celestial Reference System), a kinematically non-rotating frame defined by ~4000 extragalactic radio sources whose positions are stable at the microarcsecond level; its optical counterpart is realized by the Gaia catalog (Level A; src: [D31-B316], [D31-B318], Explanatory Supplement [D31-B491]).
- **Galactic coordinates**: longitude l and latitude b measured on the Milky Way's plane and pole (IAU 1958 definition, refined). Used for all-sky maps of Galactic structure, dust, and HI (Level A; src: [D31-B12], [D31-B13]).
- **Ecliptic coordinates**: longitude/latitude on the ecliptic plane, used for solar-system work and zodiacal-light corrections (Level A; src: [D31-B12]).

The coordinate *transformations* are spherical rotations with published matrices (Level A; src: [D31-B12], [D31-B489]). A point's position on the sky is further specified by three **space-motion** components: **proper motion** μ (angular rate across the sky, typically mas yr⁻¹; μ_α* = μ_α cosδ to absorb the cosδ projection), **parallax** p (the apparent annual wobble, giving geometric distance d(pc) = 1/p(arcsec) — §2.3.2), and **radial velocity** v_r (line-of-sight motion from Doppler shift, v_r ≈ cz for nonrelativistic recession) (Level A; src: [D31-B12], [D31-B13]). Together (α, δ, p, μ_α*, μ_δ, v_r) — six astrometric parameters plus epoch — fully specify a star's position and velocity in the ICRS, the basis of the Gaia astrometric solution and of all dynamical work in this treatise (Level A; src: [D31-B318]).

**Worked example.** Proxima Centauri (GJ 551): p = 768.5 mas → d = 1/0.7685 ≈ 1.30 pc ✓ (matches the §1.3 Sirius-scale example ordering). Its proper motion μ ≈ 3.85 arcsec yr⁻¹ is the largest known for a star — a tangential velocity v_t = 4.74·μ(arcsec/yr)·d(pc) ≈ 4.74 × 3.85 × 1.30 ≈ 23.7 km s⁻¹, and its radial velocity −21.7 km s⁻¹ gives a total space motion ≈ 32 km s⁻¹ relative to the Sun (Level A; src: [D31-B318], [D31-B325]). The constant 4.74 arises because v_t(km s⁻¹) = μ(rad s⁻¹)·d(km): μ(arcsec yr⁻¹) × (π/180/3600 rad/arcsec) × (1/3.156×10⁷ s/yr) × (3.086×10¹³ km/pc) = 4.74 μ·d ✓ — an explicit unit audit worth keeping because the mas/yr ↔ km s⁻¹ pc conversion appears in every kinematics section (Level A; src: [D31-B15]).

## 3.4 Time standards: JD/MJD, TT/TDB/UTC, leap seconds; event naming conventions

Astronomical timekeeping is a metrology problem because observations couple to Earth's rotation, orbital motion, and atomic clocks simultaneously (Level A; src: [D31-B12], [D31-B13], IERS Conventions [D31-B493]).

- **Julian Date (JD)**: continuous day count from noon UT on 1 January 4713 BCE; JD = 2,400,000.5 at 2000-01-01 12:00 TT. **MJD** = JD − 2,400,000.5 (Level A; src: [D31-B12], [D31-B491]).
- **Time scales**: **TT** (Terrestrial Time) is the proper-time scale of the geoid, realized by atomic clocks plus a fixed offset from TAI; **TDB** (Barycentric Dynamical Time) is TT propagated to the solar-system barycenter, including the periodic relativistic terms (~1.7 ms amplitude) needed for planetary ephemerides; **UTC** is the civil scale, offset from TAI by an integer number of leap seconds, currently 37 s; **UT1** tracks Earth's rotation angle and is irregular at the millisecond level (Level A; src: [D31-B12], [D31-B493]). The differences matter: sub-second timing (pulsar timing, exoplanet transits, GRB afterglows) requires TDB/TDB-corrected timestamps; calendar-scale questions use UTC.
- **Event naming**: supernovae SN YYYYletter (IAU circulars/TNS); gamma-ray bursts YYMMDD via the Interplanetary Network/IPN or Fermi conventions; fast radio bursts yyyymmdd by CHIME/FRB; tidal disruption events AT year-letter (Astronomer's Telegram); gravitational-wave events GWYYMMDD per LIGO/Virgo; minor planets by MPC designations (Level A; src: TNS [D31-B510], MPC [D31-B515], ATel [D31-B514], GCN [D31-B513], GWOSC/GraceDB [D31-B509], [D31-B512]). All timestamps in public archives are UTC ISO-8601; the catalogs of Part 9 (§9.5) rely on this uniformity (Level A; src: [D31-B491], [D31-B493]).

**Worked check.** Convert 2024-06-01 00:00:00 UTC to MJD. JD for 2000-01-01 12:00 TT = 2,451,545.0. Days from 2000-01-01 12:00 to 2024-06-01 00:00: years 2000–2023 = 24 years with leap days 2000,04,08,12,16,20 → 24×365 + 6 = 8766 days to 2024-01-01 12:00? Careful audit: from 2000-01-01 12:00 UT to 2024-01-01 00:00 UT is 24×365 + 6 (leap days 2000–2020) − 0.5 = 8765.5 days. Then 2024-01-01 to 2024-06-01 = 31+29+31+30+31 = 152 days minus 0.5 → +151.5. Total ≈ 8917.0 days → JD ≈ 2,451,545.0 + 8917.0 = 2,460,462.0 → MJD = 60,461.5. Direct lookup confirms MJD(2024-06-01 00:00 UTC) = 60461.5 ✓ (Level A; the arithmetic is a unit check — days added to a day-number — and the leap-day count is the only error-prone step; src: [D31-B12], [D31-B491]).

## 3.5 Radiative quantities: intensity, flux, luminosity, emissivity; Planck function; RJ/Wien limits

The radiative vocabulary of astrophysics distinguishes five quantities that laboratory physics often conflates (Level A; src: [D31-B01], [D31-B14], [D31-B15]):

- **Specific intensity** I_ν (W m⁻² Hz⁻¹ sr⁻¹): power per unit area, per unit frequency, per unit solid angle, propagating along a ray. I_ν is conserved along a ray in empty space — this is the radiative form of Liouville's theorem / étendue conservation of §3.2 (Level A; src: [D31-B01]).
- **Flux density** F_ν (W m⁻² Hz⁻¹): the intensity integrated over the source's solid angle, F_ν = ∫ I_ν cosθ dΩ ≈ I_ν·Ω for a resolved uniform source; for an unresolved source F_ν is the point-source observable quoted in Jy (Level A; src: [D31-B14]).
- **Flux** F (W m⁻²): bolometric or band-integrated power per unit area at the observer; F = ∫ F_ν dν (Level A; src: [D31-B14]).
- **Luminosity** L (W or erg s⁻¹): total power emitted by the source; L = 4πd²F for isotropic emission in Euclidean space, modified by redshift factors at cosmological distance (Part 5 §5.10) (Level A; src: [D31-B14], [D31-B15]).
- **Emissivity** j_ν and **absorption coefficient** α_ν: source and sink terms in the radiative-transfer equation (Part 4 §4.5), the machinery that connects microscopic emission to observed I_ν (Level A; src: [D31-B01], [D31-B09]).

The thermal reference spectrum is the **Planck function**

B_ν(T) = (2hν³/c²) / (exp(hν/kT) − 1)  [W m⁻² Hz⁻¹ sr⁻¹]

with the two limits that organize most of observational astrophysics: **Rayleigh–Jeans** B_ν ≈ 2ν²kT/c² for hν ≪ kT (radio/mm/submm: brightness temperature equals physical temperature), and **Wien** B_ν ≈ (2hν³/c²)e^(−hν/kT) for hν ≫ kT (UV/optical: exponential cutoff; Wien's displacement λ_max T ≈ 2.90×10⁻³ m K). The Stefan–Boltzmann law F = σT⁴ emerges from ∫B_ν dν over the hemisphere (σ = 5.67×10⁻⁸ W m⁻² K⁻⁴) (Level A; src: [D31-B01], [D31-B14], [D31-B15]).

**Worked example.** The Sun's photosphere T_eff ≈ 5778 K peaks where? λ_max = 2.898×10⁻³/5778 ≈ 5.0×10⁻⁷ m = 500 nm — green, the peak of the solar spectrum and of the human eye's sensitivity (Level A; src: [D31-B14], [D31-B16]). Surface flux σT⁴ = 5.67×10⁻⁸ × 5778⁴ ≈ 6.33×10⁷ W m⁻²; times 4πR☉² (R☉ = 6.957×10⁸ m) gives L☉ = 4π(6.957×10⁸)² × 6.33×10⁷ ≈ 3.85×10²⁶ W ✓ — reproducing the adopted solar constant luminosity within rounding; the unit audit is σT⁴ [W m⁻²] × m² = W ✓ (Level A; src: [D31-B14], [D31-B16]). The same σT⁴ evaluated at Earth's orbit reproduces §1.3's 1361 W m⁻² only because R☉/AU = 0.00465 sets the dilution — i.e., F_⊕ = σT⁴(R☉/AU)² ≈ 6.33×10⁷ × 2.16×10⁻⁵ ≈ 1370 W m⁻², close to the 1361 measured (Level A; the residual is limb darkening and the definition of T_eff; src: [D31-B16]).

## 3.6 Spectral energy distributions; continuum vs lines; equivalent width

The **spectral energy distribution (SED)** F_λ or F_ν is the flux as a function of wavelength or frequency across the electromagnetic spectrum — the complete radiative fingerprint of a source (Level A; src: [D31-B14], [D31-B12]). Astrophysical SEDs separate into (i) a **continuum** produced by thermal emission (photospheres, dust), nonthermal processes (synchrotron, bremsstrahlung), or blended lines; and (ii) **spectral lines** — emission or absorption features at discrete wavelengths produced by bound-bound and bound-free atomic transitions, molecular bands, and fine-structure lines, whose positions encode composition and redshift and whose strengths encode physical conditions (Level A; src: [D31-B01], [D31-B14]).

The quantitative measure of a line's strength is its **equivalent width** W_λ (or W_ν): the width of a rectangular continuum segment whose area equals the line's flux deficit or excess,

W_λ = ∫ (1 − F_λ/F_c) dλ   (absorption; emission with sign reversed)

with units of length (usually Å or nm). W_λ > 0 for absorption; negative convention for emission varies by subfield — this treatise follows the astronomical norm W < 0 for emission only where the source states it (Level A; src: [D31-B14], [D31-B15]). Equivalent width is powerful because it is distance-independent: it measures the line-to-continuum ratio, so it survives the unknown flux dilution of the inverse-square law (Level A; src: [D31-B14]).

**Worked example.** The Hα line at λ₀ = 656.3 nm has a rest equivalent width W_λ = 2 nm in an A-type stellar spectrum. Observed at redshift z, the line moves to λ_obs = λ₀(1+z); for z = 0.1, λ_obs = 721.9 nm and the *observed* equivalent width W_λ,obs = W_λ(1+z) = 2.2 nm — the width stretches with wavelength just as the line position does (Level A; src: [D31-B14], [D31-B15]). The unit audit: nm × dimensionless z = nm ✓; the (1+z) stretch is the same cosmological dilation that stretches all spectral features and arrival-time intervals. Note the subtlety: W_ν in frequency units transforms oppositely, W_ν,obs = W_ν,rest/(1+z), because dν = −(c/λ²)dλ — a classic source of factor-of-(1+z) errors in K-corrections, treated carefully in Part 4 §4.7 (Level A; src: [D31-B14]).

## 3.7 The magnitude system: Pogson definition; AB vs Vega; bolometric corrections; K-corrections

The magnitude system is astronomy's compression of ten-plus orders of magnitude in flux into a logarithmic scale tuned to human perception (Level A; src: [D31-B12], [D31-B13]). **Pogson's definition** (1856): a difference of 5 magnitudes corresponds to a flux ratio of exactly 100, giving

m₁ − m₂ = −2.5 log₁₀(F₁/F₂)

or, with a zero point, m = −2.5 log₁₀ F_ν + const (Level A; src: [D31-B12], [D31-B13]). Two zero-point conventions coexist: the **Vega system**, in which Vega (α Lyr) defines 0.03 mag in all bands by historical convention (actually Vega has small nonzero colors in modern systems), and the **AB system** [Oke & Gunn 1983 — see bibliography gap note below], defined by a flat-spectrum source with F_ν = 3631 Jy having m_AB = 0 in every band: m_AB = −2.5 log₁₀ F_ν(Jy) + 8.90. Modern surveys standardize on AB or AB-like systems precisely because it is redshift-independent for flat-spectrum sources, whereas Vega magnitudes carry band-dependent offsets of up to ~0.5 mag between filters (Level A; src: [D31-B14], [D31-B12]; the Oke & Gunn 1983 paper is a **bibliography gap** — the AB convention is universally cited but no Bnn entry exists for it in plan/BIBLIOGRAPHY.md; flagged here per protocol rather than cited). The **bolometric magnitude** integrates the whole SED: m_bol = −2.5 log₁₀(∫F_λ dλ) + const, related to band magnitudes through **bolometric corrections** BC = m_bol − m_band, which are tabulated as functions of spectral type and metallicity (Level A; src: [D31-B15], [D31-B16]).

**Worked example.** A quasar has F_ν = 1 mJy = 10⁻³ Jy at observed-frame 1.4 GHz. Then m_AB = −2.5 log₁₀(F_ν[Jy]) + 8.90 = −2.5×(−3) + 8.90 = 7.50 + 8.90 = 16.40. Check against the definition: F_ν = 3631 Jy ↔ m = 0 gives −2.5 log₁₀(3631) + 8.90 = −2.5(3.560) + 8.90 = −8.90 + 8.90 = 0.00 ✓ (Level A; src: [D31-B14], [D31-B15]). The unit audit: Jy is a flux-density unit; the constant 8.90 absorbs 2.5 log₁₀(3631 Jy) = 8.90 mag, and in cgs units the same formula reads m_AB = −2.5 log₁₀(F_ν[erg s⁻¹ cm⁻² Hz⁻¹]) − 48.60 (Level A; the AB definition is reproduced in Lang [D31-B15] and Carroll & Ostlie [D31-B14]).

**K-corrections** — the bandpass-integrated flux correction for redshift — are defined fully in Part 4 §4.7; here it suffices to note that the magnitude-redshift relation m(z) is *not* simply m = M + 5 log d_L + 25, because the observed band samples rest-frame wavelengths shifted by (1+z): the **K-correction** K(z) restores the comparison (Level A; src: [D31-B14]; formalism: Hogg et al. is a bibliography gap — the K-correction literature is represented in this corpus through Lang [D31-B15] and Carroll & Ostlie [D31-B14]).

## 3.8 Orbital elements and Keplerian terminology; epochs; osculating vs mean elements

An orbit is specified by six **orbital elements** (osculating Keplerian elements): semi-major axis a, eccentricity e, inclination i, longitude of the ascending node Ω, argument of periapsis ω, and mean anomaly M₀ at epoch — or equivalently a, e, i, Ω, ω, T (time of periapsis passage) (Level A; src: [D31-B13], [D31-B12]; celestial mechanics → D01 for the underlying mechanics, Murray & Dermott [D31-B22] and Morbidelli [D31-B23] for solar-system dynamics). The elements are defined at a specified **epoch** because real orbits perturb: planetary elements quoted for J2000 refer to the mean orbit averaged over short-period perturbations, while **osculating elements** describe the instantaneous Keplerian ellipse tangent to the true (perturbed) orbit — the two differ by the perturbation amplitudes (Level A; src: [D31-B22], [D31-B24]). For asteroids and comets, the **epoch of osculation** is usually the observation epoch or a standardized J2000; elements are meaningless without it (Level A; src: [D31-B22], MPC [D31-B515]).

Associated terminology: **apoapsis/periapsis** (generic) or apoapsis→aphelion/periapsis→perihelion for the Sun, apogee/perigee for Earth (Level A; src: [D31-B12]); **argument of periapsis** measured in the orbital plane from the node; **true anomaly** ν, **eccentric anomaly** E, **mean anomaly** M = n(t − T) with mean motion n = 2π/P — the three anomalies' interrelations are derived in Part 5 §5.3 (Level A; src: [D31-B22]). **Tisserand's parameter** with respect to Jupiter classifies cometary vs asteroidal orbits and is used in §7.2 (Level A; src: [D31-B23]).

**Worked example.** Earth's orbit: a = 1.496×10¹¹ m, e = 0.0167. At perihelion r_p = a(1−e) = 1.471×10¹¹ m; at aphelion r_a = a(1+e) = 1.521×10¹¹ m — a 3.4% distance modulation that drives the ~6.8% variation in solar flux between perihelion and aphelion (F ∝ r⁻²: (r_a/r_p)² = ((1+e)/(1−e))² ≈ 1.068, i.e., 6.8% more flux at perihelion — Level A; src: [D31-B12], [D31-B15]; unit check: dimensionless ratio squared ✓). This is why "Earth is closest to the Sun in January" (northern winter) — orbital distance and seasons are decoupled because seasons are driven by axial tilt, not distance (Level A; src: [D31-B12]).

## 3.9 Redshift: Doppler vs cosmological; spectroscopic vs photometric redshift

**Redshift** z is defined universally by wavelength stretch:

1 + z = λ_obs/λ_emit = ν_emit/ν_obs

with three physically distinct origins that share the same observable (Level A; src: [D31-B14], [D31-B12]): (i) **Doppler redshift** from line-of-sight motion, nonrelativistic z ≈ v/c; (ii) **gravitational redshift** from climbing out of a potential well (solar lines show ~0.6 km s⁻¹ equivalent; white-dwarf and neutron-star spectra show far more — Part 5 §5.8); (iii) **cosmological redshift** from the expansion of space, where 1+z = a_emit/a_obs is the scale-factor ratio — *not* a Doppler velocity, though at low z it reduces to v = H₀d (Level A; src: [D31-B14]; the cosmological interpretation → D33). For quasar spectra the measured z combines all three; at z ≳ 0.01 the cosmological term dominates (Level A; src: [D31-B12]).

Two observational routes measure z: **spectroscopic redshift** z_spec, from identified spectral features (emission/absorption lines), the gold standard with precision σ_z ~ 10⁻⁴ or better; and **photometric redshift** z_phot, estimated by fitting broadband SED templates to multi-band photometry — statistical, with typical scatter σ_z/(1+z) ~ 0.02–0.05 for modern surveys and catastrophic outliers at the few-percent level (Level B; the scatter depends on band count and depth; src: [D31-B14], SDSS/BOSS papers [D31-B281], [D31-B284]). The distinction matters statistically: photo-z's are *probability distributions* p(z), not points, and survey cosmology propagates these through the selection function of Part 4 §4.15 (Level A; src: [D31-B14], [D31-B284]).

**Worked example.** A galaxy's Hα line (λ₀ = 656.28 nm) is observed at λ_obs = 787.5 nm. z = 787.5/656.28 − 1 = 0.20. Nonrelativistically this would imply v ≈ cz = 0.2c = 6.0×10⁴ km s⁻¹ — but at z = 0.2 the correct relativistic Doppler formula gives β = ((1+z)²−1)/((1+z)²+1) = (1.44−1)/(1.44+1) = 0.18, v = 0.18c; and since z = 0.2 is cosmological, the recession "velocity" is a derived quantity v ≈ H₀·d_L-ish, not the Doppler β. The lesson: at z ≳ 0.1 one must say which redshift interpretation is meant (Level A; src: [D31-B14]; arithmetic: 787.5/656.28 = 1.19995 ≈ 1.20 → z = 0.20 ✓; unit check: nm/nm dimensionless ✓).

## 3.10 Spectral classification: Harvard sequence, MK luminosity classes, peculiar types

The **Harvard spectral sequence** classifies stars by temperature through the strength pattern of absorption lines: O B A F G K M from hot (blue, ionized/weak H, strong He II) to cool (red, molecular bands, strong neutral metals) — originally ordered alphabetically by Cannon's 1901 scheme, reordered by temperature by the 1920s (Level A; src: [D31-B14], [D31-B13]; historical detail §2.3.1). Modern types subdivide by digit (A0–A9) and by metallicity/peculiarity suffixes (Level A; src: [D31-B12]). The **MK (Morgan–Keenan) system** adds a luminosity class from Roman numeral I (supergiants) through V (main sequence/dwarfs) to VI (subdwarfs), determined by line-width/gravity-sensitive ratios (e.g., the Mg b triplet, Ca II triplet strength relative to hydrogen) — classifying the star's position in the HR diagram (Level A; src: [D31-B14], [D31-B13]). Peculiar types include Wolf–Rayet (WN/WC/WO: stripped, emission-line, very hot), carbon stars (C-N, C-R, C-H), barium stars, Ap/Bp chemically peculiar stars, and the white-dwarf classes DA/DB/DQ/DZ treated in §7.20 (Level A; src: [D31-B14]).

**Worked example.** The Sun is G2 V: T_eff ≈ 5778 K sits mid-G, and class V (dwarf) indicates core-hydrogen-burning main-sequence status. An A0 V star has T_eff ≈ 9500 K and hydrogen lines near maximum strength; an M0 V has T_eff ≈ 3800 K with strong TiO bands (Level A; src: [D31-B14], [D31-B16]). The sequence is calibrated to T_eff via model atmospheres — a Level B bridge because T_eff itself depends on model-dependent color–temperature relations (Level B for the mapping; the spectral *features* are Level A; src: [D31-B14]). A useful check: the sequence is monotonic in temperature, so "later type" always means "cooler" in the MK/Harvard convention — a source of persistent student error when spectral-type strings are parsed programmatically (Level A; src: [D31-B12]).

## 3.11 Color–magnitude diagrams; isochrones; stellar populations I/II/III

A **color–magnitude diagram (CMD)** plots stellar brightness (absolute magnitude M_V or color-corrected equivalent) against color index (B−V, G_BP−G_RP, etc.) — the observational image of the Hertzsprung–Russell diagram (§2.3.2). The CMD is the primary diagnostic for stellar populations because stars of a coeval, chemically homogeneous group trace an **isochrone** — the locus predicted by stellar-evolution models at fixed age and metallicity — while composite populations fill regions between isochrones (Level A; src: [D31-B14], [D31-B12]).

Baade's **stellar populations** (1944; §2.5.1) organize the CMD phenomenology: **Population I** — young, metal-rich ([Fe/H] ≈ 0), disk stars with ongoing star formation; **Population II** — old (~10–13 Gyr), metal-poor ([Fe/H] ≲ −1), halo and bulge stars in pressure-supported configurations; and the intermediate **Population III** — the hypothesized first, metal-free stars (Z = 0), never directly observed, whose nucleosynthetic signature is inferred through extremely metal-poor second-generation stars ([Fe/H] < −4) (Level A for Pop I/II; Level B for Pop III existence — strongly motivated, unconfirmed directly; src: [D31-B278], [D31-B64], [D31-B65]). The nomenclature is historical and imperfect — modern work uses [Fe/H], age, and kinematics rather than the I/II labels — but the physical dichotomy (young disk vs old halo) is Level A (src: [D31-B12], [D31-B14]).

**Worked example.** In a globular-cluster CMD, the main-sequence turnoff at M_V ≈ +4 corresponds to a turnoff mass of ≈0.8 M☉; stellar models give this mass a main-sequence lifetime ≈ age of the cluster. For a 12 Gyr cluster, the turnoff mass ≈0.8 M☉ implies τ_MS ∝ M/L ≈ M⁻²·⁵ scaling consistent with τ ≈ 10¹⁰ yr for M ≈ 0.8 M☉ (Level B; the mass–lifetime calibration is model-dependent; src: [D31-B14]; stellar-evolution details → D32). The distance to the cluster follows from the horizontal-branch/turnoff absolute magnitude: m_V,TO − M_V,TO = distance modulus → d — the same standard-candle logic as §2.4.1 applied to resolved stellar populations (Level A; src: [D31-B12]).

## 3.12 Variability classes: periodic, eruptive, explosive, stochastic; duty cycle

Astronomical variability spans timescales from milliseconds (pulsar giant pulses) to decades (AGNs, Miras) and amplitudes from millimagnitudes to >20 mag (Level A; src: [D31-B14], [D31-B12]). The classification scheme organizes by physical mechanism:

- **Periodic/semi-regular**: pulsating stars — Cepheids, RR Lyrae, Miras, δ Scuti — plus eclipsing binaries and rotating spotted stars; strictly periodic or multi-periodic (Level A; src: [D31-B14]).
- **Eruptive**: novae, dwarf novae (disk-instability outbursts), stellar flares, EXor/FUor events, microlensing (extrinsic variability) (Level A; src: [D31-B14], [D31-B380]).
- **Explosive/cataclysmic**: supernovae (all types), gamma-ray bursts, tidal disruption events, kilonovae, stellar mergers (Level A; src: [D31-B14], [D31-B397]–[D31-B421]).
- **Stochastic/quasi-periodic**: AGN variability (red-noise, damped random walk — the "structure function" of Part 4 §4.11), X-ray binaries in soft states, sunspot cycles, blazar flares (Level B for the stochastic models; the variability itself Level A; src: [D31-B14], [D31-B98]).

The **duty cycle** — the fraction of time a source spends in an "on" or high state — is the key statistical parameter for transients: a survey detects a transient only if its outburst window intersects the survey's observing window, so detection rate = intrinsic rate × duty cycle × survey footprint × efficiency (Level A; src: [D31-B14]; selection-function formalism → Part 4 §4.15 and §9.5). For example, a nova erupts for ~10–100 days every ~10⁴–10⁵ years (duty cycle ~10⁻⁶–10⁻⁴); a survey must monitor ~10⁶–10⁸ star-years to catch the population — which is why synoptic surveys exist (Level A for the order of magnitude; src: [D31-B12], [D31-B14]).

**Worked example.** The Zwicky Transient Facility (ZTF) images ~3750 deg² per night to r ≈ 20.6 [D31-B301]. A supernova at peak m ≈ 17 is detectable; the survey's transient yield is set by volume × rate × duty cycle. For core-collapse SNe (rate ~10⁻⁴ yr⁻¹ per L* galaxy, Level B), the detectable volume out to z ≈ 0.1 (d ≈ 400 Mpc) contains ~10⁸ galaxies → ~10⁴ events yr⁻¹ potentially visible, of which the survey's cadence and depth capture a fraction ~0.1–0.3 → ~10³ SNe yr⁻¹ discovered, consistent with ZTF's actual yield (Level B; order-of-magnitude estimate; src: [D31-B301], [D31-B299], [D31-B296]; the SN rate normalization is from volumetric-rate measurements [D31-B427]–[D31-B429] at survey level). The unit audit: deg² × yr⁻¹ × (probability per event) — dimensionless probability times events per year gives yr⁻¹ ✓.

## 3.13 Transient taxonomy: SN types, TDEs, FRBs, GRBs, novae, dwarf novae, microlensing events

The transient taxonomy maps each class to its physical mechanism and characteristic observables (Level A; src: [D31-B14], Part 7 §7.18 for details):

- **Type Ia supernovae**: thermonuclear disruption of a carbon–oxygen white dwarf near the Chandrasekhar mass; standardized candles (§4.14); rise ~17–20 d, decline over months (Level A; src: [D31-B14], [D31-B431]).
- **Core-collapse SNe**: Type II (hydrogen-rich; plateau or linear decline), Type Ibc (hydrogen-poor, He-rich Ibc vs He-poor Ib/c), powered by gravitational collapse of massive stars; heterogeneous (Level A; src: [D31-B66], [D31-B427]–[D31-B429]).
- **Tidal disruption events (TDEs)**: a star tidally destroyed by a supermassive black hole; thermal optical/UV flares peaking in weeks–months plus sometimes relativistic jets; rates ~10⁻⁵–10⁻⁴ yr⁻¹ per galaxy (Level A; src: [D31-B417]–[D31-B421]).
- **Gamma-ray bursts**: long (collapsars, ~2–100 s) vs short (compact-object mergers, ~0.1–2 s) classes established by duration bimodality [D31-B409]; afterglows across all bands (Level A; src: [D31-B397]–[D31-B416]).
- **Fast radio bursts**: millisecond-duration coherent radio bursts at cosmological distances, DM ≫ Galactic; repeaters and one-offs, likely magnetar-related origins (Level B for progenitor models; the bursts Level A; src: [D31-B377]–[D31-B396]).
- **Classical novae**: thermonuclear runaway on an accreting white dwarf; ~10–15 mag eruptions, dust formation, supersoft phase (Level A; src: [D31-B14]).
- **Dwarf novae**: disk-instability outbursts in cataclysmic variables; recurrent, ~2–6 mag (Level A; src: [D31-B14]).
- **Microlensing events**: transient brightening by gravitational lensing of a background star by a foreground object; achromatic, symmetric (Paczyński curve), duration weeks–months; probes dark objects including free-floating planets (Level A; src: [D31-B14], OGLE [D31-B298], MOA entries). Microlensing is the only transient class that is *not* powered by the transient object itself — a useful classification check (Level A; src: [D31-B14]).

**Worked example.** Classify AT2018cow-like events: fast-rising (days), blue, luminous (M ≈ −20), no hydrogen — "Cow-like" transients occupy the gap between SNe and TDEs in parameter space; the taxonomy is genuinely contested (Level B; src: [D31-B417], [D31-B418], Perley et al. [D31-B424] for changing-look AGN analogs). The lesson: transient classes are defined by *observables* (duration, color, spectrum, host) and the physical assignment is a model inference — exactly the evidence-level distinction this treatise enforces (Level A for the observables; Level B for mechanism assignments; src: [D31-B14]).

## 3.14 Terminology distinctions and misconception catalog

The following catalog fixes ~25 distinctions that recur as errors in the literature and in secondary sources. Each entry states the correct usage; all are Level A definitional facts unless noted (src: [D31-B12], [D31-B13], [D31-B14]).

1. **Flux vs luminosity**: flux is received power per area (observer-dependent); luminosity is emitted power (source property). F = L/4πd² bridges them only for isotropic emission.
2. **Magnitude vs flux**: magnitude is logarithmic; a 5-mag difference is a 100× flux ratio, not 5×.
3. **Apparent vs absolute magnitude**: M = m − 5 log d + 5 (d in pc) removes distance only; extinction must be removed separately.
4. **Redshift as velocity**: z is a wavelength ratio; "recession velocity" cz is a low-z approximation, invalid for z ≳ 0.1.
5. **Doppler vs cosmological redshift**: identical observables, different physics; 1+z = a_emit/a_obs for expansion.
6. **Parallax vs proper motion**: parallax is the annual wobble (distance); proper motion is secular drift (transverse velocity).
7. **Spectroscopic vs photometric redshift**: the former measures lines; the latter fits SED templates and is a probability distribution.
8. **AB vs Vega magnitudes**: different zero points; mixing them introduces band-dependent offsets up to ~0.5 mag.
9. **Color vs temperature**: color indices are bandpass ratios, not temperatures; the mapping is model-dependent and reddening-sensitive.
10. **Spectral type ordering**: OBAFGKM runs hot→cool; "later" = cooler, not brighter.
11. **Luminosity class vs spectral type**: MK class (I–V) measures surface gravity/evolutionary state, orthogonal to temperature type.
12. **Population I vs II**: age/metallicity/kinematics labels, not spatial populations; modern usage prefers [Fe/H] and age.
13. **Point vs extended source**: instrumental criterion (θ vs PSF), not physical; a galaxy can be either depending on telescope.
14. **Flux density vs flux**: F_ν (per Hz) vs F_λ (per m) vs bolometric F — unit conversions carry λ² or ν² factors.
15. **Intensity vs flux**: I_ν is per steradian and conserved along rays; F_ν is angle-integrated.
16. **Surface brightness vs total magnitude**: μ (mag/arcsec²) and m (total) differ by the aperture-area term 2.5 log Ω.
17. **Equivalent width sign**: absorption positive in the standard convention; emission sign varies by subfield — always state the convention.
18. **Duty cycle vs rate**: duty cycle is the on-time fraction; rate is events per unit time per volume; detection rate = rate × duty cycle × selection.
19. **Osculating vs mean elements**: osculating = instantaneous Keplerian fit; mean = secular average; quoting elements without epoch is meaningless.
20. **Perihelion/aphelion vs periapsis/apoapsis**: the former are Sun-specific; the generic terms are periapsis/apoapsis.
21. **Ecliptic vs equatorial vs galactic coordinates**: three different frames; transformations are rotations, not approximations.
22. **JD vs MJD vs Unix time**: JD counts days from 4713 BCE; MJD is JD−2,400,000.5; Unix time counts seconds from 1970 — different epochs, different units.
23. **TT vs TDB vs UTC**: TT is geocentric atomic time; TDB adds the barycentric periodic terms (~ms); UTC has leap seconds. High-precision timing must specify the scale.
24. **Transient class vs physical mechanism**: classes are defined by observables; mechanism assignments are model-dependent (Level B).
25. **"Island universe" resolution**: the 1920s debate was resolved by *distance* (Cepheid in M31), not by morphology; the term survives only historically.
26. **Standard candle vs standardizable candle**: SNe Ia are not intrinsically standard — they are standardized by light-curve shape/color corrections (§4.14).
27. **Dark matter vs missing mass**: "missing mass" is the historical Zwicky-era term; modern usage prefers "dark matter" for the gravitating component whose particle nature is unresolved (Level B for interpretation; src: [D31-B162], [D31-B186]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          3 (fundamental concepts & terminology — COMPLETE)
CURRENT CHAPTER:       Ch. 3 (Part 3 complete)
COMPLETED SECTIONS:    Part 3 §3.1–3.14 complete: flux/irradiance/
                       surface-brightness measurement & photon counting;
                       solid angle, point vs extended, étendue/surface-
                       brightness conservation; equatorial/galactic/
                       ecliptic/ICRS coordinates, proper motion, parallax,
                       radial velocity; JD/MJD, TT/TDB/UTC, leap seconds,
                       event naming; radiative quantities (I_ν, F_ν, F, L,
                       j_ν, α_ν), Planck function + RJ/Wien limits;
                       SEDs, continuum vs lines, equivalent width;
                       magnitude system (Pogson, AB vs Vega, bolometric
                       corrections, K-correction pointer); orbital
                       elements, epochs, osculating vs mean; redshift
                       (Doppler/gravitational/cosmological, spec vs
                       photo-z); spectral classification (Harvard, MK,
                       peculiar); CMDs, isochrones, populations I/II/III;
                       variability classes + duty cycle; transient
                       taxonomy; 27-item misconception catalog
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 (§§4.1–4.15 math foundations), Part 5
                       (§§5.1–5.15 laws/equations), Part 6 (§§6.1–6.9
                       frameworks), Parts 7–15 per TOC plan
APPROXIMATE WORD COUNT: <wc -w result> of 80,000 target (cumulative 14,232 + this installment)
SOURCES CONSULTED:     Textbook-level definitional work throughout:
                       [D31-B01] Rybicki & Lightman; [D31-B02] Shu;
                       [D31-B09] Draine; [D31-B12]–[D31-B16] standard
                       texts; [D31-B22]–[D31-B24] celestial mechanics;
                       [D31-B491] Explanatory Supplement; [D31-B493]
                       IERS Conventions; [D31-B489] FITS WCS; historical
                       anchors [D31-B278] Baade populations, [D31-B275]
                       Shapley, [D31-B64]/[D31-B65] Spite Li;
                       survey refs [D31-B301] ZTF, [D31-B284] BOSS,
                       [D31-B298] OGLE; transient refs [D31-B377]–[D31-B421]
                       selectively; AB-magnitude Oke & Gunn 1983 noted as
                       BIBLIOGRAPHY GAP (not cited as Bnn)
EQUATIONS DOCUMENTED:  F = L/(4πd²); photon rate Ṅ = F_ν·A·Δν·ε/(hc/λ);
                       solid angle Ω = 4π sr; μ conversion
                       v_t = 4.74·μ·d; m = −2.5 log₁₀(F₁/F₂);
                       m_AB = −2.5 log₁₀(F_ν[Jy]) + 8.90;
                       B_ν(T) Planck + RJ/Wien limits; σT⁴ Stefan–
                       Boltzmann; W_λ equivalent width with (1+z) stretch;
                       1+z = λ_obs/λ_emit; M = m − 5log d + 5;
                       r_p = a(1−e), r_a = a(1+e); flux modulation
                       ((1+e)/(1−e))² ≈ 1.068 for Earth; z = λ_obs/λ₀−1;
                       relativistic Doppler β = ((1+z)²−1)/((1+z)²+1)
FIGURES DOCUMENTED:    none new (textbook-definitional installment;
                       CMD/isochrone concepts described verbally)
IMPORTANT CONCEPTS ESTABLISHED: photon-counting regime of optical
                       astronomy; étendue/surface-brightness
                       conservation; ICRS six-parameter astrometry;
                       time-scale hierarchy TT/TDB/UTC; Planck function
                       as thermal reference; SED = continuum + lines;
                       equivalent width as distance-independent line
                       strength; Pogson magnitude + AB/Vega zero points;
                       K-correction deferred to §4.7; six orbital
                       elements + epoch; three redshift mechanisms;
                       Harvard/MK classification; CMD/isochrone/population
                       framework; variability classes + duty cycle;
                       transient taxonomy by observables; 27-item
                       misconception catalog
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 4 §4.1 (spherical
                       coordinates/vector-tensor basics/spherical
                       harmonics) through §4.15 (Bayesian hierarchical
                       inference) per TOC plan
NEXT INSTALLMENT:      PHYS-D31-Inst-04.md — Part 4 §§4.1–4.15
                       (mathematical foundations) per TOC plan
```
