---
domain_id: AA-12-195
title: Exoplanet Atmospheric Spectroscopy — Characterizing Planetary Atmospheres Through Transit and Emission Spectra
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-exoplanets
keywords: [exoplanet atmosphere, transmission spectroscopy, emission spectroscopy, JWST, atmospheric retrieval, spectral features, biosignatures]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/12_EXOPLANETS/exoplanet_atmospheric_spectroscopy.md
document_type: document
last_reviewed: 2026-11-24
---

# Exoplanet Atmospheric Spectroscopy — Characterizing Planetary Atmospheres Through Transit and Emission Spectra

## Abstract

Atmospheric spectroscopy is the primary tool for determining exoplanet compositions, temperatures, and potential habitability. Transmission spectroscopy measures the wavelength-dependent transit depth as starlight filters through the planet's atmosphere at the limb; emission spectroscopy measures the planet's thermal emission during secondary eclipse or phase variations. This treatise covers the physics of radiative transfer in planetary atmospheres, the four main spectroscopic techniques (transmission, emission, phase-curve, and high-resolution cross-correlation), the major molecular absorbers and spectral features (H₂O, CO₂, CO, CH₄, Na, K, TiO, SO₂), the landmark detections (HD 209458 b Na, HD 189733 b, WASP-39 b CO₂/SO₂, TRAPPIST-1 constraints), the JWST era and its transformative results, atmospheric retrieval methodology, the search for biosignatures, and the challenges of degeneracies between clouds, metallicity, and temperature.

## 1. Definition and Scope

Exoplanet atmospheric spectroscopy measures the spectrum of a planet's atmosphere — either in transmission (starlight passing through the limb during transit) or emission (the planet's own thermal radiation during eclipse or phase variations). The goal is to determine atmospheric composition (molecular abundances), thermal structure (temperature–pressure profile), cloud/haze properties, and — for habitable-zone planets — potential biosignatures.

This treatise covers the physics of radiative transfer, the four main techniques, the major molecular features, landmark detections, JWST results, retrieval methodology, and the search for biosignatures. It complements the transit photometry treatise (AA-12-190) and the interiors treatise (AA-12-196).

## 2. Historical Origins

- **First atmosphere detection:** Charbonneau et al. (2002, ApJ 568, 377) detected sodium (Na I) absorption in HD 209458 b's atmosphere via transmission spectroscopy — the first exoplanet atmosphere ever detected. The signal was ~0.02% of the stellar flux.
- **Early detections:** Subsequent observations detected Na in HD 189733 b (Redfield et al. 2008), water vapor in several hot Jupiters (e.g., HD 209458 b, HD 189733 b; Tinetti et al. 2007; Swain et al. 2008), and thermal emission from hot Jupiters via Spitzer (e.g., HD 209458 b, Deming et al. 2005).
- **HST era:** Hubble Space Telescope WFC3 enabled the first robust water-vapor detections (e.g., Wakeford et al. 2013; Deming et al. 2013) and the first phase-curve measurements (e.g., HD 189733 b, Knutson et al. 2012).
- **Spitzer era:** Spitzer IRAC provided broadband thermal emission and phase curves for dozens of hot Jupiters, constraining temperature structures and heat redistribution (e.g., Knutson et al. 2007, 2009).
- **JWST era (2022–):** JWST's NIRSpec, NIRISS, and MIRI instruments have transformed the field with high-resolution, high-SNR spectra revealing CO₂, SO₂, CH₄, H₂O, and potentially DMS in specific systems (e.g., WASP-39 b, K2-18 b, TRAPPIST-1).

## 3. Fundamental Physical Principles

### 3.1 Transmission spectroscopy

During transit, starlight passes through the planet's atmosphere at the terminator (day–night boundary). Molecules absorb at specific wavelengths, making the effective planetary radius larger at those wavelengths. The observed transit depth at wavelength λ:

δ(λ) = (R_p(λ)/R_*)²

where R_p(λ) = R_p,0 + H·ln(τ_λ) is the wavelength-dependent effective radius, H = kT/μg is the atmospheric scale height, and τ_λ is the optical depth at the limb.

The scale height H sets the amplitude of spectral features:

H = k_B T / (μ m_H g)

where k_B is Boltzmann's constant, T is temperature, μ is mean molecular weight, m_H is hydrogen mass, and g is surface gravity. For a hot Jupiter (T ≈ 1500 K, μ ≈ 2, g ≈ 10 m/s²): H ≈ 500 km — spectral features are ~H/R_p ≈ 500/70,000 ≈ 0.7% of the transit depth. For an Earth-like planet (T ≈ 300 K, μ ≈ 29, g ≈ 10 m/s²): H ≈ 8 km — features are ~8/6,371 ≈ 0.1% of transit depth, requiring ~10 ppm precision.

The transmission spectrum is a measure of the atmospheric opacity vs. wavelength; strong absorbers (H₂O, CO, CO₂, CH₄, Na, K) create absorption features whose depth and shape constrain abundances and temperature.

### 3.2 Emission spectroscopy

During secondary eclipse, the planet passes behind the star and its thermal emission is blocked. The eclipse depth at wavelength λ:

δ_ecl(λ) = (F_p(λ)/F_*) · (R_p/R_*)²

where F_p(λ) is the planet's specific intensity and F_* is the stellar intensity. Emission spectroscopy probes the planet's dayside temperature structure and composition. For hot Jupiters (T_day ≈ 1500–3000 K), thermal emission peaks in the near-IR and is detectable with Spitzer/JWST.

### 3.3 Phase-curve spectroscopy

As the planet orbits, its visible hemisphere changes from dayside to nightside, producing a phase curve of flux vs. orbital phase. Phase-curve spectroscopy (e.g., JWST NIRSpec) measures the spectrum as a function of phase, constraining longitudinal temperature gradients, heat redistribution, and atmospheric dynamics (e.g., equatorial jets, day–night temperature contrasts).

### 3.4 High-resolution spectroscopy (HRS)

Ground-based high-resolution spectrographs (e.g., CRIRES+ on VLT, IGRINS on Gemini, Keck/NIRSPEC) achieve R ~ 25,000–100,000, resolving individual molecular lines. The technique uses cross-correlation with template spectra to detect molecular signatures at high spectral resolution, enabling detection of specific molecules (CO, H₂O, CH₄) and even wind measurements via Doppler-shifted line positions. HRS is complementary to low-resolution spectroscopy: it provides precise abundances but limited wavelength coverage.

### 3.5 Atmospheric retrieval

Atmospheric retrieval inverts the observed spectrum to infer atmospheric parameters. The forward model computes the spectrum from an assumed temperature–pressure profile, chemical abundances, and cloud/haze properties. Bayesian retrieval (e.g., NEMESIS, TauREx, CHIMERA, petitRADTRANS) samples the parameter space to derive posterior distributions for molecular abundances, temperature, and cloud properties. The retrieval is degenerate: different combinations of temperature, metallicity, and clouds can produce similar spectra — a key challenge.

## 4. Major Molecular Absorbers and Spectral Features

| Molecule | Wavelength | Feature type | Detectability | Key targets |
|---|---|---|---|---|
| H₂O | 1.1–1.7 μm, 2.7 μm | vibration-rotation bands | high | hot Jupiters, sub-Neptunes |
| CO₂ | 4.3 μm, 15 μm | asymmetric stretch, bend | high | WASP-39 b (JWST) |
| CO | 2.3 μm, 4.6 μm | ro-vibrational | high | hot Jupiters |
| CH₄ | 3.3 μm, 7.7 μm | C–H stretch, bend | medium | cool planets, K2-18 b |
| NH₃ | 10.5 μm, 1.5 μm | umbrella mode | low | cold planets |
| Na I | 589 nm | resonance lines | medium | hot Jupiters |
| K I | 766 nm | resonance line | medium | hot Jupiters |
| TiO/VO | optical | electronic transitions | low | hot Jupiters |
| SO₂ | 7.7 μm, 8.7 μm | S=O stretch | high | WASP-39 b (JWST) |
| H₂ | Rayleigh scattering | λ⁻⁴ | continuum | hot Jupiters |
| He | 10.8 μm, 1083 nm | metastable lines | medium | evaporating planets |
| CH₄ (biosignature) | 1.6–1.7 μm, 2.3 μm, 7.7 μm | C–H bands | low | HZ planets |
| O₂ | 0.69–0.76 μm | A-band | very low | HZ planets |
| O₃ | 9.6 μm | O=O stretch | medium | HZ planets |
| N₂O | 4.5 μm, 7.8 μm | N=O stretch | low | HZ planets |
| DMS | ~3.3 μm, ~10 μm | S–C stretch | very low | HZ planets (K2-18 b claim — CONTESTED) |

## 5. Major Detections and Systems

### 5.1 Hot Jupiters

- **HD 209458 b (Osiris):** first atmosphere (Na I, Charbonneau et al. 2002); water vapor (Tinetti et al. 2007; Beaulieu et al. 2008); CO (Snellen et al. 2010); temperature structure (Knutson et al. 2008).
- **HD 189733 b:** Na I (Redfield et al. 2008); H₂O (Grillmair et al. 2008; Swain et al. 2008); phase curves showing equatorial jet (Knutson et al. 2012); high metallicity (Madhusudhan & Seager 2009).
- **WASP-39 b:** JWST NIRSpec revealed clear CO₂ (4.3 μm), SO₂ (7.7 μm), H₂O, and evidence for photochemistry (Ahrer et al. 2023; Rustamkulov et al. 2023). SO₂ is produced by photolysis of H₂S/HS — the first detection of photochemistry in an exoplanet atmosphere.
- **WASP-121 b:** thermal emission spectrum showing H₂O, CO, and evidence for TiO/VO (Evans et al. 2017; Mikal-Evans et al. 2023).
- **KELT-9 b:** ultra-hot Jupiter (T_day ≈ 4000 K) with atomic metals (Fe, Ti, Mg) detected in emission (Hoeijmakers et al. 2018; Pino et al. 2020).

### 5.2 Warm and temperate planets

- **GJ 1214 b:** featureless transmission spectrum suggesting a high-metallicity atmosphere or thick clouds/haze (Kreidberg et al. 2014; Kreidberg et al. 2020).
- **GJ 3470 b:** water vapor and Rayleigh scattering detected; escaping atmosphere (Benneke et al. 2019; Palle et al. 2020).
- **K2-18 b:** JWST NIRISS/SO detected CH₄ and CO₂; a 2023 claim of DMS (dimethyl sulfide, a potential biosignature) was CONTESTED and later weakened (Madhusudhan et al. 2023; Madhusudhan et al. 2025 — PRELIMINARY/CONTESTED).
- **TOI-270 d:** sub-Neptune with possible H₂O detection (Benneke et al. 2024).
- **TRAPPIST-1 b,c,d,e,f,g,h:** JWST transmission spectra constrain atmospheres; TRAPPIST-1 b shows no thick atmosphere (Greene et al. 2023; Ducrot et al. 2024); TRAPPIST-1 c/d show tentative features (Zieba et al. 2023; Lincowski et al. 2023 — PRELIMINARY).

### 5.3 Directly imaged planets

- **HIP 65426 b:** JWST NIRCam/MIRI spectrum shows CH₄, H₂O, and CO features; cloudy atmosphere (Carter et al. 2023).
- **TYC 8998-760-1 b:** JWST spectrum shows CO, H₂O, and possibly CH₄ (Matthews et al. 2024).

## 6. JWST Era: Transformative Results

JWST's combination of wavelength coverage (0.6–28 μm), sensitivity, and spectral resolution has transformed exoplanet atmospheric science:

- **WASP-39 b (ERS program):** the first JWST transmission spectrum revealed CO₂ at 4.3 μm, SO₂ at 7.7 μm, H₂O at multiple wavelengths, and Na/K — a comprehensive chemical inventory (Ahrer et al. 2023; Rustamkulov et al. 2023). The SO₂ detection confirmed photochemical models predicting sulfur photochemistry.
- **K2-18 b:** NIRISS/SO detected CH₄ and CO₂; the claimed DMS detection (Madhusudhan et al. 2023) generated enormous interest but subsequent analysis weakened the claim (CONTESTED). JWST NIRSpec follow-up is ongoing.
- **TRAPPIST-1 b:** emission spectroscopy shows a hot dayside (T ≈ 400 K) and no thick atmosphere — ruling out a Venus-like greenhouse (Greene et al. 2023). TRAPPIST-1 c shows a cooler dayside, possibly with CO₂ (Zieba et al. 2023).
- **WASP-121 b:** phase-curve spectroscopy reveals longitudinal temperature gradients and atmospheric dynamics (Mikal-Evans et al. 2023; May et al. 2023).
- **GJ 1214 b:** JWST NIRSpec spectrum shows a featureless or low-amplitude spectrum, suggesting high metallicity or clouds (Kempton et al. 2023).
- **LHS 1140 b:** tentative detection of N₂-dominated atmosphere or high-altitude clouds (Damiano et al. 2024 — PRELIMINARY).

## 7. Major Challenges

1. **Clouds and hazes:** clouds obscure molecular features and create degeneracies with composition; many hot Jupiters show featureless spectra in the optical.
2. **Temperature–composition degeneracy:** the same spectrum can be fit by different temperature–pressure profiles and abundances.
3. **Stellar contamination:** starspots and faculae can mimic or mask planetary features, especially for M dwarfs.
4. **Systematics:** instrumental systematics (e.g., JWST detector effects, HST breathing) can mimic spectral features.
5. **Low SNR for small planets:** Earth-size planets produce signals of ~10–100 ppm, requiring many transits and the most sensitive instruments.
6. **3D effects:** transmission spectroscopy probes the terminator; atmospheric dynamics (day–night gradients, winds) complicate interpretation.

## 8. Biosignatures and Habitability

The search for biosignatures — spectral features indicative of life — is the ultimate goal of atmospheric spectroscopy. Candidate biosignatures include O₂ + CH₄ (thermodynamic disequilibrium), O₃, N₂O, and potentially DMS. However:

- **No confirmed biosignature has been detected** on any exoplanet (UNKNOWN — none confirmed).
- **False positives:** abiotic processes (photochemistry, volcanic outgassing, impacts) can produce O₂, CH₄, and other candidate biosignatures.
- **Context matters:** a biosignature must be interpreted in the context of the planet's environment (stellar type, irradiation, atmosphere composition).
- **Current targets:** TRAPPIST-1 e/f/g, LHS 1140 b, K2-18 b, TOI-700 d, and future TESS/PLATO discoveries.

## 9. Current Research and Future Missions

- **JWST:** ongoing programs characterize dozens of transiting planets; the TRAPPIST-1 system is a priority target.
- **ARIEL (ESA, launch ~2029):** will survey ~1000 exoplanet atmospheres in the optical–NIR, focusing on composition and formation.
- **ELT/ANDES:** high-resolution spectroscopy of nearby planets.
- **Habitable Worlds Observatory:** will directly image ~25 HZ Earths and search for biosignatures.
- **Ground-based HRS:** CRIRES+, IGRINS, and Keck/NIRSPEC continue to detect molecules in hot Jupiters.

## 10. Unsolved Problems

- The atmospheric composition of temperate, Earth-size planets — UNKNOWN; JWST is just beginning to probe them.
- The prevalence of clouds/hazes across planet types — STRONGLY SUPPORTED INCOMPLETE.
- The existence of any biosignature — UNKNOWN; none confirmed.
- The 3D structure of exoplanet atmospheres — STRONGLY SUPPORTED INCOMPLETE.

## 11. Interdisciplinary Relationships

Atmospheric spectroscopy connects to radiative transfer theory, molecular spectroscopy (line lists, partition functions), planetary interiors (atmospheric escape, outgassing), astrobiology (biosignatures, habitability), and instrumentation (spectrographs, detectors, systematics). It is the primary tool for assessing exoplanet habitability and searching for life.

## 12. Radiative Transfer and Atmospheric Physics in Detail

### 12.1 Radiative transfer equation

The transfer of radiation through a planetary atmosphere is described by the radiative transfer equation:

dI_ν/dτ_ν = S_ν − I_ν

where I_ν is specific intensity, τ_ν is optical depth, and S_ν is source function. For a plane-parallel atmosphere in local thermodynamic equilibrium (LTE):

S_ν = B_ν(T) = (2hν³/c²) / (exp(hν/kT) − 1)

where B_ν is Planck function, T is temperature, h is Planck constant, ν is frequency, c is speed of light, k is Boltzmann constant.

### 12.2 Optical depth and opacity

The optical depth at wavelength λ:

τ_λ = ∫ κ_λ ρ dz

where κ_λ is opacity (cm²/g), ρ is density, and z is altitude. Opacity sources:
- **Molecular absorption:** H₂O, CO₂, CO, CH₄, NH₃, etc.
- **Atomic absorption:** Na, K, Fe, Mg, etc.
- **Rayleigh scattering:** λ⁻⁴ dependence; important for H₂-dominated atmospheres.
- **Collision-induced absorption:** H₂–H₂, H₂–He; important for cool planets.
- **Cloud/haze scattering:** Mie scattering from particles.

### 12.3 Temperature–pressure profile

The temperature–pressure (T–P) profile describes how temperature varies with altitude. For hot Jupiters:
- **Dayside:** T ~ 1500–4000 K at photosphere; decreases with altitude.
- **Nightside:** T ~ 500–1500 K; cooler due to poor heat redistribution.
- **Thermal inversion:** temperature increases with altitude in the stratosphere; caused by TiO/VO or other absorbers.

### 12.4 Atmospheric dynamics

Atmospheric dynamics affect spectra:
- **Day–night temperature gradients:** cause longitudinal temperature variations.
- **Equatorial jets:** transport heat from day to night; affect phase curves.
- **Winds:** Doppler-shift molecular lines; measurable with high-resolution spectroscopy.
- **Clouds:** form and dissipate dynamically; affect spectra.

## 13. Molecular Spectroscopy in Detail

### 13.1 Major absorbers

| Molecule | Wavelength | Feature type | Detectability |
|---|---|---|---|
| H₂O | 1.1–1.7 μm, 2.7 μm | vibration-rotation bands | high |
| CO₂ | 4.3 μm, 15 μm | asymmetric stretch, bend | high |
| CO | 2.3 μm, 4.6 μm | ro-vibrational | high |
| CH₄ | 3.3 μm, 7.7 μm | C–H stretch, bend | medium |
| NH₃ | 10.5 μm, 1.5 μm | umbrella mode | low |
| Na I | 589 nm | resonance lines | medium |
| K I | 766 nm | resonance line | medium |
| TiO/VO | optical | electronic transitions | low |
| SO₂ | 7.7 μm, 8.7 μm | S=O stretch | high |
| H₂ | Rayleigh scattering | λ⁻⁴ | continuum |
| He | 10.8 μm, 1083 nm | metastable lines | medium |

### 13.2 Biosignature molecules

- **O₂:** 0.69–0.76 μm A-band; produced by photosynthesis; also abiotic.
- **O₃:** 9.6 μm; produced by O₂ photolysis; indicates oxygen atmosphere.
- **CH₄:** 1.6–1.7 μm, 2.3 μm, 7.7 μm; produced by biology and abiotic processes.
- **N₂O:** 4.5 μm, 7.8 μm; produced by biology and abiotic processes.
- **DMS:** ~3.3 μm, ~10 μm; potential biosignature on ocean worlds (K2-18 b claim — CONTESTED).

### 13.3 Line lists and spectroscopy

Molecular spectroscopy requires accurate line lists:
- **HITRAN/HITEMP:** databases of molecular line parameters.
- **ExoMol:** database for exoplanet atmospheres.
- **Partition functions:** describe population of energy levels.
- **Line broadening:** pressure and Doppler broadening affect line shapes.

## 14. Spectroscopic Techniques in Detail

### 14.1 Transmission spectroscopy

During transit, starlight passes through the planet's atmosphere at the terminator. Molecules absorb at specific wavelengths, making the effective planetary radius larger at those wavelengths. The observed transit depth at wavelength λ:

δ(λ) = (R_p(λ)/R_*)²

where R_p(λ) = R_p,0 + H·ln(τ_λ) is the wavelength-dependent effective radius.

### 14.2 Emission spectroscopy

During secondary eclipse, the planet passes behind the star and its thermal emission is blocked. The eclipse depth at wavelength λ:

δ_ecl(λ) = (F_p(λ)/F_*) · (R_p/R_*)²

where F_p(λ) is the planet's specific intensity.

### 14.3 Phase-curve spectroscopy

As the planet orbits, its visible hemisphere changes from dayside to nightside, producing a phase curve of flux vs. orbital phase. Phase-curve spectroscopy measures the spectrum as a function of phase, constraining longitudinal temperature gradients and atmospheric dynamics.

### 14.4 High-resolution spectroscopy (HRS)

Ground-based HRS achieves R ~ 25,000–100,000, resolving individual molecular lines. The technique uses cross-correlation with template spectra to detect molecular signatures at high spectral resolution, enabling detection of specific molecules and wind measurements.

## 15. JWST Exoplanet Programs in Detail

### 15.1 Early Release Science (ERS)

- **WASP-39 b:** NIRSpec transmission spectrum revealed CO₂, SO₂, H₂O, and Na/K — the first comprehensive chemical inventory of an exoplanet atmosphere.
- **TRAPPIST-1 b:** emission spectrum showed a hot dayside and no thick atmosphere.

### 15.2 Guaranteed Time Observations (GTO)

- **K2-18 b:** NIRISS/SO detected CH₄ and CO₂; claimed DMS (CONTESTED).
- **LHS 1140 b:** tentative N₂-dominated atmosphere or high-altitude clouds.

### 15.3 General Observer (GO) programs

- **TRAPPIST-1 c,d,e,f,g,h:** transmission and emission spectroscopy.
- **GJ 1214 b:** featureless spectrum → high metallicity or clouds.
- **WASP-121 b:** phase-curve spectroscopy.
- **HIP 65426 b:** direct imaging spectrum.

### 15.4 Key JWST instruments

- **NIRSpec:** 0.6–5.3 μm; R ~ 100–2700; transmission and emission spectroscopy.
- **NIRISS:** 0.8–2.8 μm; R ~ 700–2700; single-object slitless spectroscopy.
- **MIRI:** 5–28 μm; R ~ 100–3000; thermal emission and phase curves.
- **NIRCam:** 0.6–5.0 μm; coronagraphic imaging and spectroscopy.

## 16. Atmospheric Retrieval in Detail

### 16.1 Forward models

Atmospheric retrieval inverts the observed spectrum to infer atmospheric parameters. The forward model computes the spectrum from:

- **Temperature–pressure profile:** T(P) parameterized by T_0, α (lapse rate), and P_ref.
- **Chemical abundances:** volume mixing ratios of molecules (H₂O, CO₂, CO, CH₄, etc.).
- **Cloud/haze properties:** cloud top pressure, particle size, optical depth.
- **Mean molecular weight:** μ affects scale height and spectral features.

### 16.2 Retrieval codes

- **NEMESIS:** Nested sampling retrieval; used for hot Jupiters and brown dwarfs.
- **TauREx:** open-source retrieval; used for JWST data.
- **CHIMERA:** retrieval with flexible T–P profiles.
- **petitRADTRANS:** retrieval with correlated-k opacities.
- **POSEIDON:** retrieval with multiple scattering.

### 16.3 Degeneracies

The retrieval is degenerate:
- **Temperature–composition:** same spectrum can be fit by different T–P profiles and abundances.
- **Clouds–composition:** clouds can mute molecular features, mimicking low abundances.
- **Metallicity–C/O ratio:** different C/O ratios produce different CO/CH₄ ratios.

### 16.4 JWST retrieval results

- **WASP-39 b:** solar-metallicity H/He atmosphere with CO₂, SO₂, H₂O; evidence for photochemistry.
- **K2-18 b:** high-metallicity atmosphere with CH₄ and CO₂; possible water ocean.
- **TRAPPIST-1 b:** no thick atmosphere; hot dayside.
- **GJ 1214 b:** featureless spectrum → high metallicity or thick clouds.

## 21. Transmission Spectroscopy in Detail

### 21.1 The transmission spectrum formalism

During transit, starlight filters through the planet's terminator atmosphere. The effective planet radius at wavelength lambda is:

R_p(lambda) = R_p0 + H * ln(P_ref/P_0) + contributions from molecular absorption

where R_p0 is the radius at a reference pressure, H = kT/(mu*g) is the scale height, and the molecular term depends on the absorption cross-section sigma(lambda) and the column density. [THEORETICALLY DERIVED] The transit depth variation is:

delta(lambda) = (R_p(lambda)/R_star)^2 ≈ delta_0 * [1 + (2H/R_p) * tau(lambda)]

tau(lambda) = sigma(lambda) * N_col / H is the optical depth at the limb. [THEORETICALLY DERIVED] For an H2-dominated atmosphere at T = 1000 K, H ~ 500 km for a Jupiter-mass planet; for a super-Earth with H2O-dominated atmosphere, H ~ 50-100 km; for a high-mu atmosphere (CO2, N2), H ~ 10-20 km. The signal amplitude scales as H/R_p, making hot Jupiters the easiest targets. [MULTI-OBSERVATION SUPPORTED]

### 21.2 Molecular features in transmission

Key molecular absorbers and their wavelengths:
- **H2O**: 1.4 um (HST WFC3), 0.94/1.1/1.9/2.7 um (JWST NIRISS/NIRSpec/MIRI)
- **CH4**: 1.6/2.3/3.3 um (JWST)
- **CO2**: 2.7/4.3 um (JWST NIRSpec/MIRI)
- **CO**: 2.3/4.6 um (JWST)
- **Na I**: 0.589 um doublet (optical)
- **K I**: 0.77 um (optical)
- **TiO/VO**: optical/near-IR bands (hot Jupiters)
- **SO2**: 4.0/7.3/8.7 um (JWST, photochemical product)
- **H-**: 0.8-1.5 um (hot atmospheres, WASP-121 b)
- **He I**: 1.083 um metastable (escape diagnostic, not bulk atmosphere)

[DIRECTLY OBSERVED] Each molecule has characteristic band shapes that depend on temperature, pressure, and abundance; the degeneracy between abundance and cloud/haze opacity is a major challenge. [MULTI-OBSERVATION SUPPORTED]

### 21.3 Clouds and hazes

Clouds and hazes mute spectral features by raising the effective photosphere to lower pressures where features are weaker. [MULTI-OBSERVATION SUPPORTED] Cloud species depend on temperature: silicates (MgSiO3, SiO2) condense at T ~ 1500-2000 K; iron and corundum at higher T; water ice at T < 300 K; sulfides (ZnS, MnS) at T ~ 500-700 K. Hazes (photochemical smog) form when UV photolysis drives hydrocarbon chemistry, producing tholins or soot-like particles - observed on Titan and possibly on hot Jupiters and sub-Neptunes. [MULTI-OBSERVATION SUPPORTED] The degeneracy between "high metallicity" and "cloudy" interpretations is a persistent problem; JWST's broader wavelength coverage helps break it because clouds have wavelength-dependent opacity. [STRONGLY SUPPORTED INCOMPLETE]

## 22. Emission Spectroscopy and Phase Curves

### 22.1 Secondary eclipse spectroscopy

During secondary eclipse, the planet's dayside emission is measured as a function of wavelength. The eclipse depth is:

epsilon(lambda) = (F_p(lambda)/F_star(lambda)) * (R_p/R_star)^2

where F_p/F_star is the planet-to-star flux ratio at the substellar point. [THEORETICALLY DERIVED] The dayside brightness temperature T_B(lambda) is derived by inverting the Planck function. Emission spectroscopy probes the dayside photosphere at pressures ~0.1-1 bar, deeper than transmission spectroscopy (~1 mbar to 1 bar depending on wavelength). [MULTI-OBSERVATION SUPPORTED]

### 22.2 Phase curves

Phase curves measure the planet's brightness as a function of orbital phase, revealing longitudinal temperature maps and heat redistribution efficiency. [DIRECTLY OBSERVED] For tidally locked hot Jupiters, the phase curve shows a hotspot offset east of the substellar point (advection) and a dayside-nightside contrast that constrains radiative timescale and atmospheric thickness. Spitzer measured phase curves for HD 189733 b, HD 209458 b, WASP-43 b, WASP-18 b, and others; JWST has extended this to higher spectral resolution and more planets. [MULTI-OBSERVATION SUPPORTED]

### 22.3 Thermal emission spectra

Dayside emission spectra reveal the thermal structure and chemistry of the dayside atmosphere. [DIRECTLY OBSERVED] For hot Jupiters, the spectrum shows molecular features (H2O, CO, CH4) superimposed on a thermal continuum; the continuum slope constrains the temperature-pressure profile and albedo. For cooler planets (T < 500 K), emission spectroscopy is extremely challenging because the planet/star flux ratio is ~10^-5 to 10^-6; direct imaging or extremely precise photometry is required. [MULTI-OBSERVATION SUPPORTED]

## 23. High-Resolution Spectroscopy and Cross-Correlation

### 23.1 The cross-correlation technique

High-resolution spectrographs (R ~ 25,000-100,000) resolve individual molecular lines. [THEORETICALLY DERIVED] The planet's spectrum is extracted by cross-correlating the observed spectrum with a template spectrum for each molecule, producing a cross-correlation function (CCF) that peaks at the planet's radial velocity. This technique detects molecules at much lower signal-to-noise than low-resolution spectroscopy because it uses thousands of lines simultaneously. [DIRECTLY OBSERVED]

### 23.2 Molecules detected via cross-correlation

- **H2O**: detected in HD 209458 b, HD 189733 b, tau Boo b, and several others
- **CO**: detected in several hot Jupiters; strong in dayside emission
- **CH4**: detected in some cooler planets; contested in others
- **TiO/VO**: claimed in some hot Jupiters; contested
- **Na I, K I**: detected in transmission for several hot Jupiters
- **H2O in M dwarfs' planets**: detected in GJ 3470 b, GJ 1214 b (muted)
- **Atomic species**: Na, K, Ca, Fe, Mg detected in the hottest planets

[DIRECTLY OBSERVED] Cross-correlation requires accurate stellar models to remove telluric and stellar lines; residual systematics can produce false positives. [MULTI-OBSERVATION SUPPORTED]

### 23.3 Doppler imaging and atmospheric dynamics

High-resolution spectroscopy can measure the planet's rotational broadening and wind speeds via Doppler shifts of molecular lines. [PRELIMINARY] For tidally locked planets, the dayside-nightside temperature contrast and equatorial jet produce asymmetric line profiles that encode atmospheric circulation. The first such measurement was for tau Boo b (Snellen et al. 2010); subsequent measurements for HD 209458 b, HD 189733 b, and others constrain wind speeds of ~1-5 km/s. [STRONGLY SUPPORTED INCOMPLETE]

## 24. JWST Exoplanet Atmospheric Results

### 24.1 WASP-39 b - the benchmark JWST spectrum

WASP-39 b (P = 4.06 d, R_p = 1.27 R_J, T_eq ~ 1100 K) was the first exoplanet observed by JWST (NIRSpec PRISM, July 2022). [DIRECTLY OBSERVED] The transmission spectrum revealed: (i) strong H2O feature at ~1.4 um; (ii) CO2 at ~4.3 um; (iii) SO2 at ~4.0/7.3/8.7 um - the first detection of photochemically produced SO2 on an exoplanet; (iv) Na I and K I in the optical. The SO2 detection confirmed that photochemistry operates in exoplanet atmospheres and produces detectable species. [DIRECTLY OBSERVED]

### 24.2 WASP-121 b - dayside emission

JWST NIRSpec G395H eclipse spectroscopy of WASP-121 b revealed dayside emission features from H2O, CO, SiO, and possibly TiO/VO. [DIRECTLY OBSERVED] The dayside brightness temperature exceeded 3000 K, making it one of the hottest planets with atmospheric spectroscopy. The spectrum also showed evidence for H- opacity and a possible magnetic field signature (contested). [DIRECTLY OBSERVED]

### 24.3 K2-18 b - habitable-zone sub-Neptune

JWST NIRISS and NIRSpec transmission spectra of K2-18 b detected CH4 and CO2 (Madhusudhan et al. 2023) and a contested DMS claim (2025). [CONTESTED] The DMS detection remains controversial due to potential stellar contamination and instrumental systematics; the CH4/CO2 detections are more robust. The planet's spectrum is consistent with a H2-rich atmosphere with possible ocean surface below. [CONTESTED]

### 24.4 Other JWST targets

- **GJ 1214 b**: NIRISS spectrum showed muted water feature, consistent with clouds/hazes [DIRECTLY OBSERVED]
- **TOI-270 d**: transmission spectrum consistent with H2O or CO2 [PRELIMINARY]
- **WASP-107 b**: NIRSpec spectrum showed SO2 and He I escape [DIRECTLY OBSERVED]
- **TRAPPIST-1 b/c**: JWST spectra showed featureless or muted spectra, suggesting either no atmosphere or high-altitude clouds/hazes [PRELIMINARY]

## 25. Retrieval Methods and Atmospheric Modeling

### 25.1 Atmospheric retrieval

Atmospheric retrieval inverts the observed spectrum to constrain temperature-pressure profile, molecular abundances, and cloud properties. [THEORETICALLY DERIVED] Common codes include TauREx, NEMESIS, ARCiS, petitRADTRANS, and PLATON. The retrieval typically assumes: (i) hydrostatic equilibrium; (ii) isothermal or parametric temperature profile; (iii) equilibrium or disequilibrium chemistry; (iv) parameterized clouds/hazes. The number of free parameters (typically 5-15) is limited by the data quality; Bayesian inference (nested sampling or MCMC) provides posterior distributions. [MULTI-OBSERVATION SUPPORTED]

### 25.2 Equilibrium vs. disequilibrium chemistry

Equilibrium chemistry assumes all reactions are fast compared to transport timescales; disequilibrium chemistry accounts for transport and photochemistry. [THEORETICALLY DERIVED] For hot Jupiters, equilibrium is often a good approximation for major species (H2O, CO, CH4) but fails for minor species and at low pressures where photochemistry dominates. For cooler planets, disequilibrium is important: CO persists where CH4 is thermodynamically favored, and photochemical products (SO2, hazes) appear. [MULTI-OBSERVATION SUPPORTED]

### 25.3 Forward models and GCMs

Forward models compute synthetic spectra from assumed atmospheric properties; GCMs simulate atmospheric circulation and chemistry self-consistently. [THEORETICALLY DERIVED] GCMs are computationally expensive but necessary for interpreting phase curves and spatially resolved spectra. The comparison between retrieval-inferred properties and GCM predictions is a key test of atmospheric theory. [MULTI-OBSERVATION SUPPORTED]

## 26. Summary of Expansion Additions (2026-11-24 depth-expansion pass)

This expansion added: (i) transmission spectroscopy formalism with scale-height equations and molecular feature wavelengths; (ii) emission spectroscopy and phase-curve methods; (iii) high-resolution cross-correlation technique and detected molecules; (iv) JWST results for WASP-39 b, WASP-121 b, K2-18 b, GJ 1214 b, TOI-270 d, WASP-107 b, and TRAPPIST-1; (v) atmospheric retrieval methods and chemistry regimes. No existing content was rewritten.

## 17. Bibliography

### Reviews
- Seager, S., & Deming, D. 2010, ARA&A, 48, 631 — "Exoplanet Atmospheres"
- Madhusudhan, N. 2018, ARA&A, 56, 21 — "Exoplanetary Atmospheres"
- Barman, T. S. 2019, "Exoplanet Atmospheres," in Handbook of Exoplanets
- Fortney, J. J., et al. 2020, "Exoplanet Atmospheres," in Exoplanets (2nd ed.)
- MacDonald, R. J. 2023, "Atmospheric Retrieval," in Exoplanet Atmospheres

### Original papers
- Charbonneau, D., et al. 2002, ApJ, 568, 377 — first Na detection
- Tinetti, G., et al. 2007, Nature, 448, 169 — HD 209458 b water
- Knutson, H. A., et al. 2007, Nature, 447, 183 — HD 189733 b phase curve
- Redfield, S., et al. 2008, ApJ, 673, L87 — HD 189733 b Na
- Grillmair, C. J., et al. 2008, Nature, 456, 767 — HD 189733 b emission
- Deming, D., et al. 2005, Nature, 434, 740 — HD 209458 b thermal emission
- Snellen, I. A. G., et al. 2010, Nature, 465, 1049 — HD 209458 b CO
- Kreidberg, L., et al. 2014, Nature, 505, 69 — GJ 1214 b
- Ahrer, E.-M., et al. 2023, Nature, 614, 649 — WASP-39 b JWST
- Rustamkulov, Z., et al. 2023, Nature, 614, 659 — WASP-39 b CO₂/SO₂
- Greene, T. P., et al. 2023, Nature, 618, 39 — TRAPPIST-1 b
- Madhusudhan, N., et al. 2023, ApJ, 956, L13 — K2-18 b CH₄/CO₂/DMS
- Carter, A. L., et al. 2023, ApJ, 951, L20 — HIP 65426 b JWST
- Hoeijmakers, H. J., et al. 2018, Nature, 560, 453 — KELT-9 b metals
- Mikal-Evans, T., et al. 2023, Nature, 614, 663 — WASP-121 b phase curve

### Instruments/missions
- JWST (NIRSpec, NIRISS, MIRI); HST (WFC3, STIS); Spitzer (IRAC, IRS); VLT/CRIRES+; Gemini/IGRINS; Keck/NIRSPEC; ARIEL (planned)

## 18. Glossary

- **Transmission spectroscopy:** measuring atmospheric absorption during transit.
- **Emission spectroscopy:** measuring planetary thermal emission during eclipse.
- **Phase curve:** flux vs. orbital phase, probing 3D atmospheric structure.
- **Scale height H:** vertical extent of atmosphere, H = kT/μg.
- **Limb:** the terminator region probed by transmission spectroscopy.
- **Retrieval:** Bayesian inversion of spectrum to atmospheric parameters.
- **Biosignature:** spectral feature indicative of biological processes.
- **High-resolution spectroscopy (HRS):** R ~ 25,000–100,000, resolving individual lines.

## 19. Equation and Symbol Index

- δ(λ) = (R_p(λ)/R_*)² — transmission depth
- R_p(λ) = R_p,0 + H·ln(τ_λ) — wavelength-dependent radius
- H = k_B T/(μ m_H g) — scale height
- δ_ecl(λ) = (F_p/F_*)(R_p/R_*)² — emission depth
- F_p/F_* — planet/star flux ratio
- τ_λ — optical depth
- μ — mean molecular weight

## 20. Suggested Further Study

- Seager & Deming (2010) for comprehensive review; Madhusudhan (2018) for atmospheric theory.
- Companion treatises: AA-12-190 (Transits), AA-12-196 (Interiors), AA-12-200 (Ocean Worlds), AA-27-* (Astrobiology).

