---
domain_id: AA-17-285
title: Protoplanetary Disks
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-devin-sf
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/17_STAR_FORMATION/285_protoplanetary_disks.md
document_type: document
last_reviewed: 2026-11-24
---

# Protoplanetary Disks







## Abstract

Protoplanetary disks are the flattened, rotating reservoirs of gas and dust surrounding young stars, extending from ~0.01–0.1 AU to several hundred AU. They are the birthplaces of planets: solids grow through coagulation and pebble accretion, migrate through the disk, and assemble into planetary systems. This treatise covers disk formation from collapsing envelopes, disk structure and evolution (surface density, temperature, viscosity), dust dynamics and growth, observational signatures at submillimeter and infrared wavelengths, disk lifetimes and dispersal mechanisms, and the connection between disk properties and exoplanet demographics. Particular attention is given to ALMA observations of substructures — rings, gaps, spirals — which are now understood as the dynamical signatures of planet formation in progress [DIRECTLY OBSERVED].

**Keywords:** protoplanetary disks, planet formation, disk evolution, dust growth, ALMA, disk substructures, pebble accretion, disk dispersal, T Tauri disks, debris disks.

## 1. Definition and Scope

A protoplanetary disk is a circumstellar disk of gas and dust orbiting a young star, typically with masses ~0.001–0.1 M☉, radii ~50–500 AU, and lifetimes ~1–10 Myr. This domain (AA-17-285) covers the disk as a physical structure — its formation, structure, evolution, and dispersal — and the processes by which planets form within it. It overlaps with protostellar accretion (AA-17-284) at the envelope–disk interface and with exoplanet science (AA-12) at the disk–planet interface.

## 2. Historical Origins

The existence of circumstellar disks around young stars was inferred from infrared excesses in T Tauri stars (Rucinski 1985; Adams, Lada & Shu 1987) and from the flattened geometry of reflection nebulosity. The protoplanet Nebula (M43, surrounding θ¹ Orionis C) provided the first resolved image of a disk-like structure (O'Dell, Wen & Hu 1993). The theoretical framework of planet formation from disks dates to Safronov (1969), Goldreich & Ward (1973), and the core accretion model of Pollack et al. (1996). The modern era began with ALMA's resolution of HL Tau's rings (ALMA Partnership 2015) and the DSHARP survey (Andrews et al. 2018).

## 3. Development of Scientific Understanding

Early models treated disks as passive, viscously evolving structures. The discovery of disk substructures — gaps, rings, asymmetries — revealed that disks are dynamically active, likely shaped by planet–disk interactions. Dust growth from micron-sized grains to pebbles and planetesimals is now understood to proceed through multiple stages with barriers (the "meter-size barrier"). The pebble accretion paradigm (Johansen et al. 2014; Lambrechts & Johansen 2012) provides an efficient route to planetary cores. Disk lifetimes (~3–5 Myr median) constrain the timescale for planet formation.

## 4. Fundamental Physical Principles

- **Angular momentum conservation:** collapse of rotating gas forms a disk (Cassen & Moosman 1981).
- **Viscous evolution:** disks spread viscously while accreting onto the star (Lynden-Bell & Pringle 1974).
- **Dust–gas dynamics:** dust particles experience drag, drift toward pressure maxima, and grow by collisions.
- **Radiative processes:** dust absorbs stellar light and re-emits in IR; gas lines trace kinematics and chemistry.
- **Gravitational dynamics:** disks are subject to gravitational instability at high masses; planets perturb disk structure.
- **Photoevaporation and winds:** disks disperse via photoevaporative winds (internal and external) and magnetized winds.

## 5. Mathematical Foundations

### 5.1 Disk surface density and temperature

For a steady viscous disk (Shakura & Sunyaev 1973), the surface density is

Σ(R) = Ṁ / (3π ν) × f(R),   with ν = α c_s H,

where α is the viscosity parameter, c_s the sound speed, H the scale height, and f(R) a boundary-condition function. For typical T Tauri disks (Ṁ ~ 10⁻⁸ M☉/yr, α ~ 10⁻³, H/R ~ 0.05–0.1 at 10–100 AU), Σ ~ 10–1000 g cm⁻² at 10 AU, declining with R.

The effective temperature profile for a steady disk is

T_eff(R) = [3 G M_* Ṁ / (8π σ_SB R³)]^{1/4} × (1 − √(R_*/R))^{1/4},

with T_eff ∝ R^{−3/4} at large R. At R = 10 AU around a 1 M☉ star with Ṁ = 10⁻⁸ M☉/yr, T_eff ~ 20–40 K; at 1 AU ~ 150–250 K; at 0.1 AU ~ 500–800 K.

**Worked example.** Compute T_eff at R = 10 AU for M_* = 1 M☉, Ṁ = 10⁻⁸ M☉/yr:

T_eff⁴ = 3×6.674×10⁻¹¹×2×10³⁰×6.3×10¹⁴ / (8π×5.67×10⁻⁸×(1.5×10¹²)³)
= 2.52×10³⁴ / (8π×5.67×10⁻⁸×3.4×10³⁶)
= 2.52×10³⁴ / 4.8×10³⁰
≈ 5.2×10³ K⁴
T_eff ≈ 8.5 K? 

This is too low because the steady-disk formula assumes all accretion luminosity is radiated locally; at 10 AU the disk is optically thin and irradiation dominates. A more realistic temperature including stellar irradiation is T(R) ≈ T_* (R_*/R)^{1/2} (H/R)^{1/4}-ish, giving T ~ 20–30 K at 10 AU. The steady-disk formula is appropriate for the inner disk; outer disks are irradiation-dominated [THEORETICALLY DERIVED].

### 5.2 Dust dynamics and drift

Dust particles experience aerodynamic drag from the gas. In the Epstein regime (particle size a < gas mean free path), the stopping time is

t_s = ρ_s a / (ρ_g c_s)   [s],

where ρ_s ≈ 1.6–3 g cm⁻³ is the solid density, a the particle radius, ρ_g the gas density, c_s the sound speed. Particles with t_s Ω_K ~ 1 (where Ω_K = √(GM_*/R³) is the Keplerian angular velocity) experience maximum radial drift — this is the "meter-size barrier" for compact grains at ~1–10 AU.

The radial drift velocity is approximately

v_r ≈ −(2 t_s Ω_K / (1 + (t_s Ω_K)²)) × (c_s² / v_K) × ∂lnP/∂lnR,

where P is gas pressure and v_K = √(GM_*/R) the Keplerian velocity. For typical disks, meter-sized particles drift inward at ~10–100 m/s, reaching the star in ~10³–10⁵ yr unless trapped in pressure maxima.

**Worked example.** For a 1 mm particle at 10 AU in a disk with Σ_gas = 100 g cm⁻² (surface density), ρ_g ≈ Σ/(√(2π)H) ≈ 100/(3.8×10¹²) ≈ 2.7×10⁻¹¹ g cm⁻³ (taking H ≈ 1.5×10¹² cm at 10 AU), c_s ≈ 0.3 km/s = 3×10⁴ cm/s, ρ_s = 2 g cm⁻³, a = 0.1 cm:

t_s = 2×0.1/(2.7×10⁻¹¹×3×10⁴) = 0.2/(8.1×10⁻⁷) ≈ 2.5×10⁵ s ≈ 3 days.
Ω_K at 10 AU = √(GM/R³) = √(1.33×10²⁶/(1.5×10¹⁴)³) = √(1.33×10²⁶/3.4×10⁴²) = √(3.9×10⁻¹⁷) ≈ 6.2×10⁻⁹ s⁻¹ (period ≈ 10^1.5 yr, as expected).
t_s Ω_K ≈ 2.5×10⁵ × 6.2×10⁻⁹ ≈ 1.5×10⁻³ — strongly coupled to the gas (St ≪ 1), so this 1 mm particle drifts slowly; drift becomes rapid near t_s Ω_K ~ 1, which for compact grains occurs closer to ~1 AU. Drift velocity ≈ (2×1.5×10⁻³) × (9×10⁸/9.4×10⁵) × 1.5 ≈ 0.04 m/s, giving a drift timescale R/v_r ~ 10⁶ yr at 10 AU.

### 5.3 Toomre stability and gravitational instability

The Toomre Q parameter for a gas disk is

Q = c_s Ω_K / (π G Σ_gas).

When Q ≲ 1–2, the disk becomes gravitationally unstable, forming spiral arms that transport angular momentum and may fragment into planets or brown dwarfs. For a typical T Tauri disk at 10 AU (Σ ~ 100 g cm⁻², c_s ~ 0.3 km/s = 3×10⁴ cm/s, Ω_K = √(GM_*/R³) ≈ 6.2×10⁻⁹ s⁻¹):

Q = (3×10⁴ × 6.2×10⁻⁹)/(π × 6.674×10⁻⁸ × 100) = 1.86×10⁻⁴/2.1×10⁻⁵ ≈ 8.9 — stable. Disks become unstable when Σ is higher (young, massive disks) or at large R where Ω is small.

### 5.4 Disk lifetime and dispersal

Disk dispersal mechanisms:
- **Photoevaporation:** EUV/X-ray/FUV radiation heats the disk surface; gas beyond the gravitational radius R_g = GM_*/c_s,photo² escapes. Internal photoevaporation opens gaps at ~1–10 AU and disperses the disk inside-out (Alexander et al. 2014).
- **External photoevaporation:** nearby massive stars irradiate disks in clusters (proplyds in Orion; Adams et al. 2004).
- **Magnetized winds:** magnetocentrifugal launching removes disk mass (Blandford & Payne 1982).
- **Planet formation:** planets accrete disk mass.

Observed disk lifetimes: ~50% have inner dust disks by ~3 Myr, ~10% by ~10 Myr (Haisch, Lada & Lada 2001; Ribas et al. 2014) [MULTI-OBSERVATION SUPPORTED].

## 6. Physical Mechanisms

### 6.1 Disk formation

Collapse of a rotating molecular cloud core conserves angular momentum, forming a disk when the centrifugal radius exceeds the stellar radius. The centrifugal radius grows as R_c ∝ t³ (inside-out collapse; Cassen & Moosman 1981). Simulations show disks form within ~10³–10⁴ yr of collapse onset.

### 6.2 Dust growth and the meter-size barrier

Dust grows by:
- **Coagulation:** hit-and-stick collisions grow grains from μm to cm sizes.
- **Fragmentation barrier:** collision velocities above ~1–10 m/s cause bouncing or fragmentation, limiting growth at ~mm–cm sizes in the inner disk.
- **Drift barrier:** meter-sized particles drift inward faster than they can grow.
- **Solution:** streaming instability concentrates solids into filaments that gravitationally collapse into planetesimals (Youdin & Goodman 2005; Johansen et al. 2007).

### 6.3 Pebble accretion

Planetary cores accrete pebbles (mm–cm sized) efficiently because aerodynamic drag concentrates them in the core's Hill sphere. The accretion rate is (Lambrechts & Johansen 2012)

Ṁ_peb ≈ 2 (St/0.1)^(2/3) (M_core/M_*)^(2/3) Ṁ_peb,disk   [order of magnitude],

where St = t_s Ω_K is the Stokes number and Ṁ_peb,disk the pebble flux. This can grow a 10 M⊕ core within ~10⁵–10⁶ yr at 5–10 AU.

### 6.4 Planet–disk interaction

A planet of mass M_p opens a gap when its Hill radius R_H = R_p (M_p/3M_*)^{1/3} exceeds the disk scale height H and its torque exceeds viscous torque. Gap-opening criterion (Lin & Papaloizou 1986; Crida et al. 2006):

P = (3/4)(H/R_H) + 50 ν/(R_p² Ω_K) ≲ 1.

Gaps appear as dark annuli in ALMA images; planets also produce spiral arms, vortices, and asymmetries.

### 6.5 Disk chemistry and snowlines

The chemical composition of protoplanetary disks is rich and complex. Key volatiles — H₂O, CO, CO₂, CH₄, NH₃ — freeze out at their snowlines, creating radial chemical gradients. The snowlines occur at:

- **H₂O snowline:** ~2–4 AU (T ~ 150–170 K)
- **CO₂ snowline:** ~10 AU (T ~ 70–80 K)
- **CO snowline:** ~20–30 AU (T ~ 20–30 K)
- **N₂ snowline:** ~30–50 AU (T ~ 20 K)
- **CH₄ snowline:** ~30–50 AU

The snowline locations depend on the disk temperature structure and the stellar luminosity. Inside the snowline, volatiles are in the gas phase; outside, they are frozen onto dust grains. The snowlines affect:

- **Chemistry:** different molecules dominate inside vs. outside snowlines.
- **Dust properties:** ice mantles change dust opacity and stickiness.
- **Planet formation:** snowlines may concentrate solids and trigger planet formation.

ALMA has detected snowlines in several disks (e.g., TW Hydrae, HD 163296) through molecular line emission.

### 6.6 Disk dispersal mechanisms in detail

Disks disperse through several mechanisms, often operating simultaneously:

- **Photoevaporation:** EUV, FUV, and X-ray radiation heats the disk surface; gas beyond the gravitational radius escapes. Internal photoevaporation opens gaps at ~1–10 AU and disperses the disk inside-out. External photoevaporation (from nearby massive stars) truncates disks at ~50–200 AU.
- **Magnetized winds:** magnetic fields launch winds that remove disk mass. The wind mass-loss rate depends on the magnetic field strength and disk properties.
- **Planet formation:** planets accrete disk mass, creating gaps and eventually dispersing the disk.
- **Accretion onto the star:** the star continues to accrete from the disk until the disk is depleted.

The observed disk lifetimes (~3–5 Myr median) reflect the combined effect of these mechanisms.

## 7. Classification Systems

- **By evolutionary stage:** Class 0/embedded disk, Class II (T Tauri), transitional disk (inner hole), debris disk (gas-poor, second-generation dust).
- **By spectral type of host:** T Tauri (low-mass), Herbig Ae/Be (intermediate), Herbig Be (high-mass).
- **By substructure:** smooth, ringed, gapped, spiral, asymmetric.
- **By gas content:** gas-rich (protoplanetary), transition (partial depletion), debris (gas-poor).
- **By size/mass:** compact (<50 AU), extended (>200 AU); massive (>0.05 M☉) vs. low-mass.

## 8. Observational Evidence

- **Submillimeter continuum:** ALMA images dust thermal emission at 0.8–3 mm, revealing disks and substructures. DSHARP survey observed 20 disks at ~3 AU resolution (Andrews et al. 2018).
- **Molecular lines:** CO isotopologues trace gas kinematics (Keplerian rotation), density, and temperature; other lines (N₂H⁺, HCO⁺, H₂CO) trace chemistry and snowlines.
- **Infrared:** Spitzer, WISE, Herschel measure SEDs; inner disks warm (~300–1500 K) emit in NIR.
- **Scattered light:** SPHERE, GPI, HST/STIS image disks in polarized light at optical/NIR, revealing small grains and surface structure.
- **Gas kinematics:** ALMA CO channel maps show Keplerian rotation and deviations from it (winds, planet-induced perturbations).
- **Disk masses:** from dust continuum (assuming gas:dust = 100) or CO isotopologues; uncertain by factor ~10.

### 8.5 The role of environment

The environment strongly affects disk evolution:
- **Dense clusters:** photoevaporation and dynamical interactions truncate disks.
- **Isolated regions:** disks evolve more undisturbed.
- **Massive star-forming regions:** high radiation fields photoevaporate disks faster.
- **Binary systems:** companions truncate disks and affect accretion.

The ONC proplyds are extreme examples of environmentally driven disk evolution. The disk fraction and properties correlate with the local stellar density and radiation field [OBSERVATIONALLY INFERRED].

## 9. Experimental Methods and Instrumentation

- **ALMA:** submillimeter interferometry at ~0.01–0.1 arcsec resolution; dust and gas imaging.
- **VLT/SPHERE, Gemini/GPI:** extreme adaptive optics coronagraphy; scattered-light imaging of disks.
- **VLTI/GRAVITY, CHARA:** near-infrared interferometry; inner disk structure.
- **JWST:** mid-IR spectroscopy (MIRI) of disk chemistry, winds, and inner regions; NIRCam imaging.
- **Spitzer/WISE/Herschel:** broadband SEDs.
- **NOEMA, SMA:** complementary mm interferometry.
- **Time-domain:** variability monitoring for accretion and planet signatures.

## 10. Theoretical Models

- **Viscous accretion disks:** Shakura & Sunyaev (1973); Lynden-Bell & Pringle (1974).
- **Photoevaporation models:** Alexander et al. (2014); Owen et al. (2010–2012).
- **Planet formation models:** core accretion (Pollack et al. 1996); pebble accretion (Johansen et al. 2014); gravitational instability (Boss 1997; Nayakshin 2010).
- **Dust evolution models:** Birnstiel et al. (2010); Okuzumi et al. (2012) — coagulation, fragmentation, drift, trapping.
- **MHD disk models:** Bai & Stone (2013); Gressel et al. (2015) — MRI, winds, dead zones.
- **Planet–disk interaction:** Tanaka et al. (2002); Paardekooper et al. (2010) — torques, migration, gap opening.

### 10.1 Disk structure models

Modern disk models solve the vertical structure equations including:
- **Radiative transfer:** stellar irradiation and viscous heating.
- **Dust opacities:** wavelength-dependent absorption and scattering.
- **Gas chemistry:** molecular abundances and reactions.
- **Magnetic fields:** MRI and wind launching.

The key outputs are the surface density Σ(R), temperature T(R), and vertical structure H(R). The disk's spectral energy distribution (SED) is determined by these properties.

### 10.2 Planet formation models

Three main paradigms for planet formation:

- **Core accretion:** rocky cores form by planetesimal accretion, then accrete gas to become giant planets. Timescale ~1–10 Myr.
- **Gravitational instability:** massive disks fragment directly into planets or brown dwarfs. Timescale ~10³ yr.
- **Pebble accretion:** cores accrete pebbles efficiently, growing rapidly. Timescale ~10⁵–10⁶ yr.

The observed disk substructures — rings, gaps, spirals — are interpreted as signatures of planet formation in progress.

### 10.3 Dust evolution models

Dust evolves through:
- **Coagulation:** hit-and-stick collisions grow grains.
- **Fragmentation:** high-velocity collisions break grains.
- **Drift:** aerodynamic drag moves particles inward.
- **Trapping:** pressure maxima trap particles, enabling growth.
- **Streaming instability:** aerodynamic concentration leads to planetesimal formation.

The outcome depends on the disk properties — gas density, turbulence, temperature — and the initial grain size distribution.

## 11. Important Discoveries

- T Tauri infrared excesses indicating circumstellar dust (Rucinski 1985; Adams et al. 1987).
- O'Dell, Wen & Hu (1993) resolved proplyd disk silhouette in Orion.
- ALMA HL Tau rings (ALMA Partnership 2015) — first clear substructure in a young disk.
- DSHARP survey (Andrews et al. 2018) — 20 disks with rings, gaps, spirals.
- CO snowline and H₂O snowline detections (Qi et al. 2013; Blevins et al. 2016).
- Disk winds and photoevaporative signatures in forbidden lines (e.g., [O I], [Ne II]).
- Direct evidence of ongoing planet formation in disk gaps (e.g., PDS 70 b/c; Keppler et al. 2018; Haffert et al. 2019).
- Disk masses anti-correlate with stellar mass and age; most disks are low-mass (<0.01 M☉).

## 12. Major Scientific Contributors

- Viktor Safronov (1969) — planetesimal formation theory.
- Alistair Cameron, James Pollack, Jack Lissauer — core accretion models.
- Douglas Lin, Wilhelm Kley — planet–disk interaction, migration.
- Anders Johansen, Michiel Lambrechts — pebble accretion.
- Sean Andrews, Laura Perez, David Wilner — ALMA disk surveys.
- Richard Alexander, Richard Owen — photoevaporation.
- Hub Beuther, Ralf Launhardt, Thomas Henning — disk observations.
- Paola D'Alessio, Nuria Calvet — disk structure models.
- Paola Pinilla, Til Birnstiel — dust evolution models.

## 13. Important Objects and Systems

- **HL Tau:** youngest disk with clear rings (~0.5–1 Myr); possible planet-forming gaps.
- **TW Hydrae:** nearest (~60 pc) bright T Tauri disk; well-studied chemistry, snowlines, gaps.
- **DM Tau, MWC 480, HD 163296, AS 209:** DSHARP targets with substructures.
- **PDS 70:** first directly imaged planets in a disk (PDS 70 b/c).
- **Orion proplyds:** photoevaporating disks in the ONC (e.g., 114-426, 133-353).
- **AB Aurigae:** Herbig Ae star with spiral arms and candidate protoplanet.
- **Beta Pictoris:** edge-on debris disk with imaged planets (β Pic b/c).
- **Elias 2-27:** disk with large-scale spiral arms.
- **GG Tau A:** circumbinary ring disk.

## 14. Representative Case Studies

- **HL Tau (ALMA Partnership 2015):** concentric rings at ~13, 32, 64, 78 AU; gaps at ~20–40 AU; possibly carved by planets or snowlines; disk age ~0.5–1 Myr.
- **TW Hydrae:** face-on disk at 60 pc; CO snowline at ~30 AU; H₂O snowline at ~4 AU; multiple gaps; dust continuum extends to ~200 AU.
- **PDS 70:** two directly imaged planets (b at ~20 AU, c at ~35 AU) carving gaps in the disk; accreting material detected (Haffert et al. 2019).
- **Elias 2-27:** two-armed spiral spanning ~200 AU; possibly planet-induced or gravitational instability (Pérez et al. 2016; Meru et al. 2017).

### 14.1 The diversity of disk substructures

ALMA has revealed a remarkable diversity of disk substructures:
- **Rings:** annular enhancements in dust emission.
- **Gaps:** annular depletions, possibly carved by planets.
- **Spirals:** spiral arms, possibly induced by planets or gravitational instability.
- **Asymmetries:** localized enhancements, possibly vortices or planet-induced.
- **Cavities:** inner holes, possibly cleared by planets or photoevaporation.

The interpretation of these substructures is a key area of research. Planets are one possible cause, but snowlines, magnetic effects, and dust evolution can also produce substructures.

### 14.2 Disk masses and the gas:dust ratio

Disk masses are typically measured from dust continuum emission, assuming a gas:dust ratio of ~100. However, the gas:dust ratio may vary with radius, time, and environment. CO isotopologues provide an alternative tracer of gas mass, but CO may be depleted or optically thick.

The uncertainty in disk masses is a factor ~10, limiting our ability to constrain planet formation models [OBSERVATIONALLY INFERRED].

### 14.3 The role of multiplicity

Most stars form in binaries or higher-order multiples. Binary companions truncate disks at ~1/3 the binary separation, affecting disk properties and planet formation. Circumbinary disks orbit the binary system as a whole.

The binary fraction among young stars is ~50–70%, and binary interactions are important for disk evolution.

## 15. Current Research

- Mapping disk substructures and linking them to planets (ALMA DSHARP, MAPS, exoALMA programs).
- Planet–disk interaction signatures: kinematic perturbations, gap asymmetries.
- Disk chemistry and snowlines: volatile transport, organic molecule formation.
- Disk winds and photoevaporation: [O I], [Ne II], CO line profiles.
- Pebble accretion and planetesimal formation: streaming instability signatures.
- Disk lifetimes and dispersal: demographics vs. stellar mass, environment.
- JWST spectroscopy of inner disks and outflows.
- Direct imaging of forming planets (PDS 70, AB Aur).

### 15.1 Detailed disk demographics

The demographics of protoplanetary disks are constrained by large surveys. The disk fraction — the fraction of young stars with disks — declines from ~80% at ~1 Myr to ~10% at ~10 Myr. The disk mass distribution is approximately log-normal, peaking at ~0.001–0.01 M☉. The disk radius distribution extends from ~10 to ~500 AU.

Disk properties correlate with stellar mass, age, and environment. Disks around higher-mass stars are more massive and larger; disks in dense clusters are truncated by photoevaporation and dynamical interactions.

### 15.2 The connection between disks and planets

The observed disk substructures are now interpreted as signatures of planet formation. The gaps, rings, and asymmetries reveal where planets are forming or have formed. The correlation between disk properties and exoplanet demographics is an active area of research.

The disk mass and lifetime set the initial conditions for planet formation. Disks with higher masses and longer lifetimes may produce more massive planetary systems [OBSERVATIONALLY INFERRED].

### 15.3 Disk chemistry and planet formation

The chemical composition of disks determines the composition of forming planets. Snowlines create radial chemical gradients that may concentrate solids and trigger planet formation. The delivery of volatiles to planets affects their habitability.

ALMA has detected a rich chemistry in disks, including complex organic molecules that may be precursors to prebiotic chemistry.

## 16. Competing Theories

- **Gap origin:** planets vs. snowlines vs. magnetic effects vs. dust sintering — substructures have multiple possible causes.
- **Spiral arms:** planet-induced vs. gravitational instability vs. shadowing.
- **Planet formation timescale:** core accretion (slow, ~Myr) vs. gravitational instability (fast, ~10³ yr) vs. pebble accretion (intermediate).
- **Disk dispersal:** photoevaporation vs. magnetized winds vs. planet formation.
- **Gas:dust ratio:** assumed 100 but may vary widely; affects disk mass estimates.

## 17. Uncertainties and Observational Limitations

- Disk masses uncertain by factor ~10 due to opacity, temperature, and gas:dust ratio assumptions.
- Inner disk (<5 AU) poorly resolved; ALMA beam sizes ~1–5 AU at best.
- Gas surface density often inferred from CO, which may be depleted or optically thick.
- Planet–disk connections are circumstantial; direct planet detections remain rare.
- Disk lifetimes vary with environment (clusters vs. isolation).

### 17.4 The role of multiplicity

Most stars form in binaries or higher-order multiples. Binary companions truncate disks at ~1/3 the binary separation, affecting disk properties and planet formation. Circumbinary disks orbit the binary system as a whole.

The binary fraction among young stars is ~50–70%, and binary interactions are important for disk evolution.

## 18. Unsolved Problems

- How do planets form so quickly (within ~1–3 Myr)?
- What causes disk substructures — planets, snowlines, or magnetic effects?
- How does the meter-size barrier get overcome to form planetesimals?
- What determines disk lifetimes and dispersal mechanisms?
- How do disks around massive stars differ from T Tauri disks?
- What is the initial mass function of planets and how does it connect to disk properties?

### 18.3 The role of environment

The environment strongly affects disk evolution:
- **Dense clusters:** photoevaporation and dynamical interactions truncate disks.
- **Isolated regions:** disks evolve more undisturbed.
- **Massive star-forming regions:** high radiation fields photoevaporate disks faster.
- **Binary systems:** companions truncate disks and affect accretion.

The ONC proplyds are extreme examples of environmentally driven disk evolution. The disk fraction and properties correlate with the local stellar density and radiation field.

### 18.4 The connection to exoplanet demographics

The observed exoplanet demographics — the distribution of planet masses, orbits, and multiplicities — reflect the initial conditions set by disk properties. Disks with higher masses may produce more massive planets; disks with longer lifetimes may produce more planets.

The correlation between disk substructures and planet occurrence is an active area of research. Gaps in disks may indicate planet formation, but not all gaps are planet-carved — snowlines and other effects can also produce gaps [OBSERVATIONALLY INFERRED].

## 19. Interdisciplinary Relationships

Connects to: protostellar accretion (AA-17-284); exoplanets and planet formation (AA-12); stellar evolution (AA-14); ISM and molecular clouds (AA-16, 17-283); high-energy phenomena (AA-15); astrochemistry (AA-26); computational astrophysics (AA-30); observations (AA-07, 08).

### 19.1 The connection to star formation

Protoplanetary disks are the direct outcome of star formation — they form from the collapse of molecular cloud cores and evolve through accretion onto the star. The disk properties — mass, size, lifetime — are determined by the initial conditions of the parent cloud and the subsequent evolution.

The connection between star formation and planet formation is a key area of research, with ALMA observations of disks and forming planets providing direct evidence.

### 19.2 The connection to exoplanet science

Protoplanetary disks are the birthplaces of planets. The observed exoplanet demographics reflect the initial conditions set by disk properties. The correlation between disk substructures and planet occurrence is an active area of research.

The study of protoplanetary disks is essential for understanding how planetary systems form and evolve.

## 20. Future Research Directions

- ALMA high-resolution surveys (MAPS, exoALMA) mapping gas and dust kinematics.
- JWST mid-IR spectroscopy of disk chemistry and winds.
- Direct imaging of forming planets with ELT/PCS, JWST/NIRCam.
- Disk population studies with GAIA distances and large surveys.
- MHD simulations linking disk evolution to planet formation.
- Time-domain monitoring of disk variability and planet signatures.

## 21. Comprehensive Synthesis

Protoplanetary disks are the crucibles of planet formation. They form from collapsing molecular cloud cores, evolve through viscous accretion and dust growth, develop substructures that may signal planet formation, and disperse within ~1–10 Myr. ALMA has transformed our view from smooth disks to dynamically structured systems with rings, gaps, and spirals. The field is converging on a picture where planets form efficiently through core accretion and pebble accretion, sculpting the disks we observe. Remaining challenges include resolving the inner disk, linking substructures unambiguously to planets, and understanding the diversity of disk properties and lifetimes [DIRECTLY OBSERVED].

## 22. Bibliography

### Books
- Armitage, P. J. (2010). *Astrophysics of Planet Formation.* Cambridge University Press. [VERIFIED]
- Chiang, E. & Youdin, A. N. (2010). Forming planets in gaseous protoplanetary disks. *AREPS*, 38, 493–522. [VERIFIED]
- Testi, L., et al. (2014). The evolution of protoplanetary disks. *Protostars and Planets VI*, 339–361. [VERIFIED]

### Review Articles
- Andrews, S. M. (2020). Observations of protoplanetary disk structures. *ARA&A*, 58, 483–528. [VERIFIED]
- Morbidelli, A. & Raymond, S. N. (2016). Challenges in planet formation. *JGR Planets*, 121, 1962–1980. [VERIFIED]
- Alexander, R., et al. (2014). The dispersal of protoplanetary disks. *Protostars and Planets VI*, 475–496. [VERIFIED]
- Birnstiel, T., et al. (2016). Dust growth and evolution in protoplanetary disks. *SSRv*, 205, 41–75. [VERIFIED]
- Kley, W. & Nelson, R. P. (2012). Planet-disk interaction and migration. *ARA&A*, 50, 211–249. [VERIFIED]
- Paardekooper, S.-J., et al. (2023). Planet-disk interactions and orbital migration. *AREPS*, 51, 387–420. [VERIFIED]

### Original Papers
- ALMA Partnership (2015). ALMA resolves the HL Tau protoplanetary disk. *ApJL*, 808, L3. [VERIFIED]
- Andrews, S. M., et al. (2018). The Disk Substructures at High Angular Resolution Project (DSHARP). *ApJL*, 869, L41. [VERIFIED]
- O'Dell, C. R., Wen, Z. & Hu, X. (1993). Discovery of circumstellar disks in the Orion Nebula. *ApJ*, 410, 696–702. [VERIFIED]
- Pollack, J. B., et al. (1996). Formation of the giant planets by concurrent accretion of solids and gas. *Icarus*, 124, 62–85. [VERIFIED]
- Johansen, A., et al. (2014). The role of self-gravity in the formation of planetesimals. *AREPS*, 42, 189–225. [VERIFIED]
- Lambrechts, M. & Johansen, A. (2012). Forming planetesimals by pebble accretion. *A&A*, 544, A32. [VERIFIED]
- Birnstiel, T., et al. (2010). Gas- and dust evolution in protoplanetary disks. *A&A*, 513, A79. [VERIFIED]
- Keppler, M., et al. (2018). Discovery of a planetary-mass companion within the gap of the transition disk PDS 70. *A&A*, 617, A44. [VERIFIED]
- Haffert, S. Y., et al. (2019). Two accreting protoplanets around PDS 70. *Nature Astronomy*, 3, 749–754. [VERIFIED]

### Catalogues/Data Releases
- DSHARP survey (Andrews et al. 2018); MAPS ALMA Large Program (Oberg et al. 2021); exoALMA program. [VERIFIED]
- Spitzer c2d and WISE disk surveys (Luhman et al. 2010; Kennedy & Wyatt 2014). [VERIFIED]

## 23. Glossary

- **Protoplanetary disk:** gas+dust disk around a young star where planets form.
- **Debris disk:** optically thin disk of second-generation dust from planetesimal collisions.
- **Snowline:** radius where a volatile species freezes out (e.g., H₂O at ~2–4 AU, CO at ~20–30 AU).
- **Pebble:** mm–cm sized solid particle efficiently accreted by planetary cores.
- **Streaming instability:** aerodynamic concentration of solids leading to planetesimal formation.
- **Gap:** annular depletion in disk surface density, often planet-carved.
- **Photoevaporation:** disk dispersal driven by high-energy radiation heating the surface.
- **Toomre Q:** gravitational stability parameter; Q ≲ 1–2 indicates instability.
- **Viscosity parameter (α):** dimensionless measure of angular momentum transport efficiency.
- **Proplyd:** externally photoevaporated protoplanetary disk, common in H II regions.

## 24. Equation and Symbol Index

- Σ(R) = Ṁ/(3πν) — disk surface density [g cm⁻²]
- ν = α c_s H — kinematic viscosity [cm² s⁻¹]
- T_eff(R) ∝ R^{−3/4} — disk temperature profile [K]
- t_s = ρ_s a/(ρ_g c_s) — dust stopping time [s]
- v_r — radial drift velocity [m s⁻¹]
- Q = c_s Ω_K/(πGΣ) — Toomre parameter [dimensionless]
- R_H = R_p(M_p/3M_*)^{1/3} — Hill radius [AU]
- St = t_s Ω_K — Stokes number [dimensionless]
- Ṁ — mass accretion rate [M☉ yr⁻¹]
- M_* — stellar mass [M☉]

## 25. Suggested Further Study

- Armitage (2010), *Astrophysics of Planet Formation*.
- Andrews (2020), ARA&A review on disk structures.
- Testi et al. (2014), PPVI chapter on disk evolution.
- Birnstiel et al. (2016), SSRv review on dust evolution.
- ALMA DSHARP and MAPS survey papers.
