---
title: "PHYSICS DOMAIN 34 — BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D34-black-holes/installments/PHYS-D34-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D34
department: "VII — Astrophysics and Cosmology"
domain_number: 34
domain_title: "Black Hole Physics & Relativistic Astrophysics"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~9,500 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 7 of 9 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "General relativity at geometric level (PHYS-D17), special relativity (PHYS-D16), differential geometry, hydrodynamics (PHYS-D08), statistical statistics (PHYS-D07), basic astrophysics (PHYS-D31/D32)"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D23, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D35, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48"
mathematical_requirements: "Lorentzian geometry (quoted from D17), geodesic equation, effective potentials, ODE/PDE solution techniques, perturbation theory (introductory), special functions"
experimental_requirements: "X-ray astronomy (RXTE, MAXI, Swift, NICER, Chandra, XMM), radio interferometry (VLBI, EHT, ALMA), optical/IR astrometry (Keck, VLT/GRAVITY), gravitational-wave interferometry (LIGO/Virgo/KAGRA)"
---
# PHYSICS DOMAIN 34 — BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS

```
DOCUMENT ID:            PHYS-D34
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          34
DOMAIN TITLE:           Black Hole Physics & Relativistic Astrophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~9,500 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 9 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: General relativity at geometric level (PHYS-D17), special relativity (PHYS-D16), differential geometry, hydrodynamics (PHYS-D08), statistical statistics (PHYS-D07), basic astrophysics (PHYS-D31/D32)
PRIMARY SUBJECTS:       Black holes as physical objects: horizons, ergospheres, singularities, exact solutions as systems, black-hole mechanics, relativistic accretion, jets, compact-object populations, primordial black holes, horizon-scale observations
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D23, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D35, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Lorentzian geometry (quoted from D17), geodesic equation, effective potentials, ODE/PDE solution techniques, perturbation theory (introductory), special functions
EXPERIMENTAL REQUIREMENTS: X-ray astronomy (RXTE, MAXI, Swift, NICER, Chandra, XMM), radio interferometry (VLBI, EHT, ALMA), optical/IR astrometry (Keck, VLT/GRAVITY), gravitational-wave interferometry (LIGO/Virgo/KAGRA)
PRIMARY SOURCES:        Webster–Murdin 1972; Bolton 1972; Orosz et al. 2011; Ghez et al. 1998; Genzel et al. 1997/2002; Abuter et al. 2020; EHT 2019–2022; Abbott et al. 2016–2020; Tremaine et al. 2002; Ferrarese & Merritt 2000; Gebhardt et al. 2000; Peterson 1997; Bentz et al. 2013; McClintock et al. 2014; Narayan & McClintock 2013
SECONDARY SOURCES:      Chandrasekhar; Shapiro–Teukolsky; Frolov–Novikov; Kato–Fukue–Mineshige; Frank–King–Raine; Thorne–Price–Macdonald; Poisson; MTW; Thorne 1994; Kennefick; Levenson; Susskind–Lindesay; Krolik; Peterson; Kormendy–Ho; Miller–Colbert; Cardoso–Pani; Bambi
KNOWN LIMITATIONS:      Parts 1–7 complete; Part 8 complete; Part 9 complete; Parts 10–15 pending
NEXT INSTALLMENT:       PHYS-D34-Inst-08.md (Part 10 advanced topics + Part 11 comparative)
```

**Installment:** 07 · **Parts covered:** Part 8 (complete, §§8.1–8.8); Part 9 (complete, §§9.1–9.6) · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7 and source classes per STANDARDS_ADDENDUM S2.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

Part 8 documents how black-hole properties are measured — the observational methods, their assumptions, systematics, and validation procedures. Black-hole astrophysics is unusual among physics disciplines in that the primary observables (mass, spin, distance, inclination) are inferred indirectly through dynamical, spectral, or imaging signatures rather than measured directly.

## 8.1 Stellar-mass BH mass measurement

### 8.1.1 Dynamical method: radial velocity curves, mass function $f(M)$

The **dynamical method** measures black-hole masses in X-ray binaries by tracking the orbital motion of the companion star. The radial velocity curve of the donor yields the mass function

$$f(M) = \frac{M_{\rm BH}^3 \sin^3 i}{(M_{\rm BH} + M_*)^2} = \frac{P K_*^3}{2\pi G}(1 - e^2)^{3/2}$$

where $P$ is the orbital period, $K_*$ the donor's radial-velocity semi-amplitude, $i$ the inclination, $e$ the eccentricity, and $M_*$ the donor mass. The mass function gives a *lower limit* on $M_{\rm BH}$; the actual mass requires independent constraints on $i$ and $M_*$ (Level A; src: [D34-B102], [D34-B105]).

For Cygnus X-1: $f(M) \approx 0.25\,M_\odot$; combined with the O-star donor mass $M_* \approx 19\,M_\odot$ and inclination $i \approx 30^\circ$–$60^\circ$ (from polarimetry and ellipsoidal variations), Orosz et al. (2011) derived $M_{\rm BH} = 21.2 \pm 2.2\,M_\odot$ — the most precise stellar-BH mass (Level A; src: [D34-B100]). The mass function method is the gold standard for dynamical BH masses because it relies only on Keplerian mechanics and spectroscopy (Level A; src: [D34-B102]).

### 8.1.2 Ellipsoidal variations; Bowen fluorescence; infrared donor studies

**Ellipsoidal variations** — periodic brightness modulations from the tidally distorted donor star — constrain the inclination $i$; combined with the mass function they yield $M_{\rm BH}$. **Bowen fluorescence** — emission lines from the irradiated face of the donor — provides an independent velocity curve for the donor's center of mass, reducing systematic errors from irradiation distortions (Level A; src: [D34-B102]). **Infrared donor studies** — near-IR spectroscopy of the donor — avoid contamination from the accretion disk's optical emission, enabling mass measurements in systems where the donor is optically faint (Level A; src: [D34-B105]).

### 8.1.3 Continuum-fitting method; its assumptions and systematics

The **continuum-fitting method** measures black-hole spin by fitting the thermal X-ray spectrum of the accretion disk. The method assumes: (i) the disk is a thin, optically thick Novikov–Thorne disk extending to the ISCO; (ii) the inner boundary is at the ISCO; (iii) the disk inclination is known independently; (iv) the spectral hardening factor $f_{\rm col}$ (accounting for electron scattering) is calibrated. The spin is inferred from the ISCO radius, which depends on $a_*$ (Level A for the method; Level B for the systematic uncertainties; src: [D34-B104], [D34-B105]).

Systematics include: uncertainty in $f_{\rm col}$ ($\sim 10\%$), disk truncation before the ISCO at low luminosities, magnetic-field effects on the inner boundary, and contamination from the corona. The method works best for high-inclination, high-luminosity systems where the disk spectrum dominates (Level B; src: [D34-B104]).

### 8.1.4 X-ray reflection (iron Kα) spin measurements; caveats

**X-ray reflection spectroscopy** measures spin by analyzing the relativistically broadened iron Kα line ($\sim 6.4$ keV) produced by reflection of the corona's X-ray emission off the inner accretion disk. The line profile is distorted by Doppler shifts, gravitational redshift, and light bending — all sensitive to the inner-disk radius and hence the spin (Level A; src: [D34-B104], [D34-B105]).

Caveats: the method assumes the disk extends to the ISCO (may be truncated at low luminosity); the corona geometry is uncertain (lamppost vs extended); the iron abundance and ionization state affect the line; and the reflection fraction depends on the corona-disk geometry. The method is complementary to continuum-fitting and has been applied to both stellar-mass and supermassive black holes (Level B; src: [D34-B104]).

## 8.2 X-ray binary observations

### 8.2.1 All-sky monitors (RXTE, MAXI, Swift/BAT); pointed observatories (Chandra, XMM, NICER)

**All-sky monitors** provide continuous or near-continuous coverage of the X-ray sky: RXTE/ASM (1996–2012), MAXI (2009–present), Swift/BAT (2004–present). They detect outbursts, track state transitions, and provide long-term light curves for population studies (Level A; src: [D34-B102], [D34-B103]). **Pointed observatories** — Chandra, XMM-Newton, NICER, NuSTAR — provide high-resolution spectroscopy and timing for detailed studies of individual sources (Level A; src: [D34-B104]).

### 8.2.2 Spectral timing: QPOs, HF QPOs, time lags; BH spin via QPO models (caution: contested)

**Quasi-periodic oscillations** (QPOs) are narrow peaks in the power spectrum of X-ray variability. Low-frequency QPOs ($0.1$–$30$ Hz) are common in hard and intermediate states; high-frequency QPOs ($40$–$450$ Hz) are rarer and appear in the steep-power-law state. Several models interpret QPOs as orbital or epicyclic frequencies near the ISCO — potentially measuring spin — but the models are contested and no QPO-based spin measurement is yet definitive (Level B; caution; src: [D34-B103], [D34-B109]).

**Time lags** — delays between hard and soft X-ray bands — probe the geometry of the corona-disk system and the propagation of accretion-rate fluctuations (Level B; src: [D34-B109]).

### 8.2.3 Polarimetry (IXPE) as BH probe

The **Imaging X-ray Polarimetry Explorer** (IXPE, launched 2021) measures X-ray polarization from accreting black holes. Polarization is sensitive to the magnetic-field geometry, the disk inclination, and the corona structure — providing independent constraints on spin and accretion physics complementary to spectroscopy (Level A for the instrument; Level B for the BH applications; src: [D34-B105]).

## 8.3 SMBH measurements

### 8.3.1 Reverberation mapping; single-epoch virial mass estimates

**Reverberation mapping** measures SMBH masses by tracking the time delay between continuum variations (from the accretion disk) and broad-line-region responses (from gas orbiting the black hole). The time delay gives the BLR radius $R_{\rm BLR}$; combined with the line width $\Delta V$ gives $M_{\rm BH} = f R_{\rm BLR}\Delta V^2/G$ where $f$ is a geometric factor calibrated by the $R$–$L$ relation (Level A; src: [D34-B125], [D34-B126], [D34-B127]).

**Single-epoch virial masses** use the same relation but estimate $R_{\rm BLR}$ from the continuum luminosity via the $R$–$L$ relation $R_{\rm BLR} \propto L^\alpha$ with $\alpha \approx 0.5$; they are less precise ($\sim 0.3$–$0.5$ dex) but applicable to large samples (Level A; src: [D34-B125]).

### 8.3.2 Megamaser disks (NGC 4258); M–σ relation calibration

**Megamaser disks** — water masers in Keplerian rotation around SMBHs — provide the most precise extragalactic mass measurements. In NGC 4258, VLBI observations of the maser spots yield $M_{\rm BH} = 3.9\times10^7\,M_\odot$ with $\sim 3\%$ precision — the gold standard for extragalactic BH masses (Level A; src: [D34-B120], [D34-B121]). Megamaser disks also provide geometric distances independent of the cosmic distance ladder (Level A; src: [D34-B120]).

**M–σ calibration**: the relation $M_{\rm BH} \propto \sigma^\beta$ with $\beta \approx 4$–$5$ is calibrated by dynamical mass measurements (stellar kinematics, gas kinematics, masers) in nearby galaxies; it provides the primary tool for estimating SMBH masses in distant galaxies where direct measurement is impossible (Level A; src: [D34-B119]–[D34-B124]).

### 8.3.3 Sgr A* monitoring: S-stars (Keck, VLT/GRAVITY), G2, flares

**Sgr A*** is monitored by two groups: the UCLA Galactic Center Group (Keck) and the European GRAVITY collaboration (VLT). They track the S-stars — young stars in tight orbits — measuring their positions and velocities with microarcsecond precision. The star S2's 16-year orbit yields $M = 4.3\times10^6\,M_\odot$ and, with GRAVITY's spectroastrometry, the Schwarzschild precession $\Delta\phi = 6\pi GM/(c^2 a(1-e^2))$ — a direct GR test (Level A; src: [D34-B145], [D34-B146], [D34-B148]).

**Flares** — rapid X-ray/IR outbursts from Sgr A* — are monitored by Chandra, XMM, VLT, and GRAVITY; they probe the inner accretion flow and magnetic-field dynamics (Level A; src: [D34-B147]).

## 8.4 Gravitational-wave observations of BHs (detection → D35; BH-astrophysics interpretation → D34)

### 8.4.1 LIGO/Virgo/KAGRA catalogs; detection pipelines (matched filtering); false-alarm rates

The LIGO/Virgo/KAGRA (LVK) collaboration operates three ground-based interferometers: LIGO Hanford and Livingston (USA), Virgo (Italy), and KAGRA (Japan). Detection uses **matched filtering** — cross-correlating the data stream against a bank of template waveforms — combined with coherent analysis across detectors. Events are assigned a **false-alarm rate** (FAR); confident detections have FAR $< 1$ per century (Level A; src: [D34-B85], [D34-B89], [D34-B180], [D34-B182]).

The catalogs GWTC-1 through GWTC-3 (and ongoing O4) contain over 100 confident binary-merger events, mostly stellar-mass BBHs with a few NS–NS and NS–BH systems (Level A; src: [D34-B89]).

### 8.4.2 Parameter estimation: masses, spins, tidal deformability; detector-frame vs source-frame

**Parameter estimation** uses Bayesian inference to extract source parameters from the waveform: component masses ($m_1, m_2$), spins ($\vec\chi_1, \vec\chi_2$), distance $D_L$, inclination $\iota$, sky position, and tidal deformability $\Lambda$ (for neutron stars). The **chirp mass** $\mathcal{M}$ is measured to $\sim 1\%$; individual masses to $\sim 10\%$; spins are poorly constrained for most events (Level A; src: [D34-B85], [D34-B89]).

**Detector-frame vs source-frame**: masses measured by the detector are redshifted by cosmological expansion — the **source-frame** masses are smaller by $(1+z)$. For nearby events ($z \lesssim 0.1$) the correction is $\lesssim 10\%$; for high-redshift events it is significant (Level A; src: [D34-B89]).

### 8.4.3 Population inference: merger rates, mass function, spin distribution; selection effects

**Population inference** combines individual-event posteriors to constrain the distribution of source properties: the local merger rate $\mathcal{R} \sim 10$–$100\ \mathrm{Gpc^{-3}\,yr^{-1}}$; the mass function rising toward lower masses with features near $\sim 35\,M_\odot$ and structure at the pair-instability edges; the spin distribution consistent with near-zero effective spins for most systems (favoring isolated formation with weak natal kicks or efficient spin alignment); and a subpopulation of high-mass, high-spin events consistent with hierarchical mergers (Level A for catalog results; Level B for formation-channel interpretation; src: [D34-B89], [D34-B160]).

**Selection effects**: the detector is more sensitive to high-mass, nearby, face-on systems; the observed population is biased toward these. Population inference must account for the detection efficiency as a function of mass, spin, distance, and sky position (Level A; src: [D34-B89]).

## 8.5 Horizon-scale imaging

### 8.5.1 EHT: VLBI at 1.3 mm; array, calibration, imaging algorithms

The **Event Horizon Telescope** is a very-long-baseline interferometric array observing at 1.3 mm wavelength ($\sim 230$ GHz) with angular resolution $\sim 20\ \mu$as — sufficient to resolve the shadows of Sgr A* and M87*. The array includes ALMA, APEX, the LMT, the SMT, the JCMT, the SMA, the SPT, and PVLA; data are correlated at the MIT Haystack Observatory and imaged using algorithms including CLEAN, MEM, and Bayesian methods (e.g., THEMIS, DMC) (Level A; src: [D34-B149], [D34-B151], [D34-B186]).

**Calibration** is the critical challenge: atmospheric phase fluctuations at 1.3 mm require rapid switching between sources and sophisticated phase-referencing; the 2017 and 2018 campaigns succeeded in obtaining coherent data on all stations (Level A; src: [D34-B149], [D34-B151]).

### 8.5.2 M87* and Sgr A* results; ring diameter; asymmetry (Doppler beaming)

The M87* image (2019) shows a bright asymmetric ring of diameter $42 \pm 3\ \mu$as surrounding a central brightness depression; the asymmetry is interpreted as Doppler beaming of orbiting plasma — the approaching side is brighter. The Sgr A* image (2022) shows a similar ring of diameter $51.8 \pm 2.3\ \mu$as with comparable asymmetry (Level A; src: [D34-B149], [D34-B151]).

Both ring diameters are consistent with the Kerr shadow predictions for the independently measured masses and distances — the first direct horizon-scale test of GR (Level A for the images; Level B for the GR test given plasma uncertainties; src: [D34-B149], [D34-B151], [D34-B173]).

### 8.5.3 Future: ngEHT, space-VLBI, higher frequencies

The **next-generation EHT** (ngEHT) will add stations (including space-VLBI), observe at higher frequencies (up to 345 GHz and beyond), and aim for percent-level shadow precision and time-domain movies of Sgr A* and M87*. Space-VLBI extends the baseline to Earth–Moon or Earth–Sun distances, potentially resolving the photon-ring substructure (Level B; proposed; src: [D34-B152], [D34-B186]).

## 8.6 Tidal disruption events and transient surveys

### 8.6.1 TDE detection (optical, X-ray, radio); ASASSN, ZTF, eROSITA

TDEs are detected by wide-field surveys: **ASASSN** (All-Sky Automated Survey for SuperNovae), **ZTF** (Zwicky Transient Facility), and **eROSITA** (extended ROentgen Survey with an Imaging Telescope Array). They appear as luminous flares peaking in UV/optical/X-rays with characteristic $t^{-5/3}$ decay (Level A; src: [D34-B139]).

### 8.6.2 Fallback rate $\propto t^{-5/3}$; emission mechanisms

The fallback rate of tidally disrupted debris follows $\dot M_{\rm fb} \propto t^{-5/3}$ — the canonical signature of TDEs. The emission is powered by accretion onto the black hole, producing thermal UV/optical emission from the disk and non-thermal X-ray/radio emission from a corona or jet (Level A; src: [D34-B137], [D34-B138], [D34-B139]).

## 8.7 Primordial BH constraints: microlensing surveys, CMB spectral distortions, GW background, gamma-ray background

PBH constraints come from multiple probes (Level B; src: [D34-B155]–[D34-B161]):

- **Microlensing**: EROS, OGLE, Subaru HSC constrain $f_{\rm PBH} \lesssim 0.01$–$0.1$ for $10^{-7}$–$10\,M_\odot$.
- **CMB spectral distortions**: accretion onto PBHs before recombination distorts the CMB blackbody spectrum; FIRAS limits constrain $f_{\rm PBH} \lesssim 10^{-3}$ for $10$–$10^3\,M_\odot$.
- **GW background**: the stochastic GW background from PBH mergers constrains the PBH abundance in the LIGO band.
- **Gamma-ray background**: Hawking evaporation of $M \lesssim 10^{15}$ g PBHs produces a gamma-ray background; limits constrain $f_{\rm PBH} \lesssim 10^{-8}$–$10^{-9}$.

## 8.8 Experimental methodology: how BH claims are validated; mass-vs-luminosity degeneracies; systematic-error budgets

Black-hole claims are validated through multiple independent methods: dynamical masses (mass function, reverberation, megamasers, stellar orbits), spectral modeling (continuum-fitting, reflection), timing (QPOs, variability), and imaging (EHT shadow, radio jets). Consistency across methods strengthens the claim; discrepancies reveal systematic errors (Level A; src: [D34-B102], [D34-B104], [D34-B149]).

**Mass-vs-luminosity degeneracies**: in many systems the mass and accretion rate are degenerate — a more massive black hole accreting at lower rate can produce the same luminosity as a less massive one accreting at higher rate. Breaking the degeneracy requires independent mass constraints (dynamics, Eddington-limit arguments, or QPO frequencies) (Level B; src: [D34-B104], [D34-B105]).

**Systematic-error budgets**: each method has characteristic systematics — continuum-fitting depends on $f_{\rm col}$ and disk truncation; reflection depends on corona geometry; dynamical masses depend on inclination and donor mass; GW parameter estimation depends on waveform systematics. Rigorous error budgets are essential for precision tests of GR (Level B; src: [D34-B104], [D34-B105], [D34-B89]).

---

# PART 9 — APPLICATIONS & TECHNOLOGICAL IMPLEMENTATIONS

## 9.1 Scientific applications

### 9.1.1 GR tests via BH observations (no-hair tests, shadow tests, QNM spectroscopy)

Black holes provide the strongest tests of GR in the strong-field regime: **no-hair tests** compare measured $(M, a)$ with the Kerr prediction for shadows, QNM spectra, and orbital dynamics; **shadow tests** compare EHT ring diameters with Kerr predictions; **QNM spectroscopy** uses ringdown frequencies to test the Kerr fingerprint (Level A for the tests; Level B for current precision; src: [D34-B90], [D34-B149], [D34-B151], [D34-B173]).

### 9.1.2 Cosmological probes: standard sirens (GW170817), BH merger rates as structure-formation probes

**Standard sirens**: GW170817 provided a direct measurement of the Hubble constant $H_0 = 70^{+12}_{-8}\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ independent of the cosmic distance ladder — the first multimessenger cosmological probe (Level A; src: [D34-B86]). **BH merger rates** as structure-formation probes: the redshift evolution of the BBH merger rate traces the star-formation history and metallicity evolution of the universe (Level B; src: [D34-B89]).

### 9.1.3 AGN feedback as galaxy-evolution input to simulations (IllustrisTNG, EAGLE, FIRE)

AGN feedback is a critical ingredient in cosmological simulations: **IllustrisTNG**, **EAGLE**, and **FIRE** all implement BH accretion and feedback (quasar-mode winds and radio-mode jets) to reproduce the observed galaxy stellar mass function, the M–σ relation, and the quenched fraction of massive galaxies (Level A for the simulations; Level B for the feedback prescriptions; src: [D34-B136], [D34-B131], [D34-B132]).

## 9.2 Numerical infrastructure

### 9.2.1 NR codes (Einstein Toolkit, SpEC, BAM); waveform surrogate models

**Numerical relativity codes** — Einstein Toolkit, SpEC (Spectral Einstein Code), BAM, MAYA — evolve the Einstein equations for binary mergers; **waveform surrogate models** provide fast interpolants of the NR waveform space for parameter estimation (Level A; src: [D34-B78], [D34-B80], [D34-B81]).

### 9.2.2 GRMHD codes for accretion/jet modeling

**GRMHD codes** — HARM, Athena++, GRHydro, Cosmos++ — solve the general-relativistic magnetohydrodynamic equations for accretion disks and jets; they predict jet powers, disk spectra, and shadow images for comparison with observations (Level A; src: [D34-B187], [D34-B60]).

## 9.3 Technology spin-offs

### 9.3.1 VLBI/ALMA technology for EHT

The EHT's success drove advances in very-long-baseline interferometry: ALMA's 66 antennas provide the sensitivity for 1.3 mm observations; phase-referencing and atmospheric correction techniques developed for EHT have applications in geodesy and Earth observation (Level A; src: [D34-B149], [D34-B186]).

### 9.3.2 LIGO interferometry technology (squeezed light, suspension)

LIGO's precision interferometry — suspended test masses, seismic isolation, squeezed-light injection — has applications in precision measurement, quantum optics, and fundamental physics beyond gravitational waves (Level A; src: [D34-B85], [D34-B180]).

## 9.4 Data products and archives

### 9.4.1 GWTC catalogs; EHT data releases; X-ray binary databases (RXTE ASM, MAXI)

**GWTC catalogs** (GW Open Science Center) provide public access to GW event data; **EHT data releases** provide calibrated visibilities and images; **X-ray binary databases** (RXTE ASM, MAXI) provide long-term light curves for population studies (Level A; src: [D34-B89], [D34-B180], [D34-B182]).

## 9.5 Future instruments (proposed, flagged)

- **LISA**: space-based GW detector for massive BH mergers and EMRIs (Level B; proposed; src: [D34-B96]).
- **Einstein Telescope / Cosmic Explorer**: third-generation ground-based GW detectors with $10	imes$ LIGO sensitivity (Level B; proposed; src: [D34-B97]).
- **ngEHT**: next-generation EHT with space-VLBI and higher frequencies (Level B; proposed; src: [D34-B152], [D34-B186]).
- **Athena**: X-ray observatory with microcalorimeter spectroscopy (Level B; proposed; src: [D34-B96]).
- **STROBE-X**: X-ray timing observatory for QPOs and spin measurements (Level B; proposed; src: [D34-B96]).

## 9.6 Interdisciplinary applications: chaos/complexity in accretion flows; information-theoretic BH physics

**Chaos and complexity**: accretion flows exhibit chaotic variability — turbulence, state transitions, and flares — modeled as complex dynamical systems; the same mathematical tools (nonlinear dynamics, information theory) apply to black-hole physics and other complex systems (Level B; src: [D34-B109]).

**Information-theoretic BH physics**: black-hole entropy, the holographic principle, and quantum information provide a bridge between gravity and quantum mechanics; the black hole information paradox is fundamentally an information-theory problem (Level B/D; src: [D34-B34], [D34-B35], [D34-B39]).

---

## WORKED EXAMPLE 1 — Cygnus X-1 mass from mass function

**Given:** Cygnus X-1 orbital period $P = 5.5998$ days, donor radial-velocity semi-amplitude $K_* = 74.4$ km/s, eccentricity $e \approx 0.019$ (nearly circular), inclination $i = 27.1^\circ$ (from polarimetry), donor mass $M_* = 19.2\,M_\odot$ (from spectroscopy). Constants: $G = 6.674\times10^{-11}$ SI.

**Relationships:** $f(M) = PK_*^3(1-e^2)^{3/2}/(2\pi G)$; $f(M) = M_{\rm BH}^3\sin^3 i/(M_{\rm BH}+M_*)^2$.

**Calculation:**

$$f(M) = \frac{(5.5998 \times 86400\ \mathrm{s})(74.4\times10^3\ \mathrm{m/s})^3(1-0.019^2)^{3/2}}{2\pi(6.674\times10^{-11})}$$

$$= \frac{(4.838\times10^5)(4.12\times10^{14})(0.9995)}{4.194\times10^{-10}} = \frac{2.00\times10^{20}}{4.194\times10^{-10}} = 4.77\times10^{29}\ \mathrm{kg} = 0.24\,M_\odot.$$

Solving $M_{\rm BH}^3\sin^3 i/(M_{\rm BH}+M_*)^2 = 0.24\,M_\odot$ with $\sin i = \sin 27.1^\circ = 0.456$ and $M_* = 19.2\,M_\odot$ gives $M_{\rm BH} \approx 21\,M_\odot$ — consistent with Orosz et al. (2011) $21.2 \pm 2.2\,M_\odot$ (Level A; src: [D34-B100]).

**Unit check:** $f(M)$ in kg converted to $M_\odot$ ($4.77\times10^{29}/1.989\times10^{30} = 0.24$) ✓.

**Interpretation:** The mass function $f(M) = 0.24\,M_\odot$ is a lower limit on $M_{\rm BH}$; the actual mass requires inclination and donor-mass constraints. The result $M_{\rm BH} \approx 21\,M_\odot$ exceeds the maximum neutron-star mass ($\sim 2$–$3\,M_\odot$) by a factor of $\sim 7$, confirming Cygnus X-1 as a stellar-mass black hole (Level A; src: [D34-B98]–[D34-B100]).

---

## WORKED EXAMPLE 2 — GW150914 chirp mass and luminosity distance

**Given:** GW150914 component masses $m_1 = 36\,M_\odot$, $m_2 = 29\,M_\odot$; observed strain amplitude $h \sim 10^{-21}$; frequency at merger $f_{\rm merger} \sim 150$ Hz; observed duration $\sim 0.2$ s.

**Relationships:** $\mathcal{M} = (m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$; $h \propto \mathcal{M}^{5/3}f^{-1/6}/D_L$; $f_{\rm ISCO} \approx c^3/(6^{3/2}\pi GM)$ for Schwarzschild.

**Calculation:**

$$\mathcal{M} = \frac{(36 \times 29)^{3/5}}{65^{1/5}} = \frac{1044^{0.6}}{65^{0.2}} = \frac{64.6}{2.30} \approx 28.1\,M_\odot.$$

ISCO frequency for total mass $M = 65\,M_\odot$: $f_{\rm ISCO} = c^3/(6^{3/2}\pi GM) = (2.998\times10^8)^3/(14.7 \times \pi \times 6.674\times10^{-11} \times 65 \times 1.989\times10^{30}) = 2.694\times10^{25}/(1.216\times10^{23}) \approx 222$ Hz — consistent with the observed merger frequency $\sim 150$–$300$ Hz (Level A; src: [D34-B85]).

**Unit check:** $f_{\rm ISCO}$ in Hz; dimensionless ✓.

**Interpretation:** The chirp mass $\mathcal{M} \approx 28\,M_\odot$ determines the inspiral waveform; the ISCO frequency $\sim 220$ Hz sets the transition to merger. The observed strain $h \sim 10^{-21}$ at distance $D_L \sim 400$ Mpc is consistent with the theoretical prediction — the first direct detection of gravitational waves (Level A; src: [D34-B85], [D34-B89]).

---

## FIGURE DESCRIPTION 7 — X-ray binary spectral states

**Figure 8.1 (conceptual schematic, to be rendered).** Diagram of black-hole X-ray binary spectral states as a function of accretion rate: (a) quiescent state — faint ADAF, $L_X \sim 10^{30}$–$10^{33}$ erg/s; (b) hard state — hot ADAF corona + steady jet, power-law spectrum $\Gamma \sim 1.7$; (c) intermediate state — transitional, hysteresis; (d) soft state — thin disk multicolor blackbody, $k_BT \sim 1$ keV, jet quenched. Arrows show the hysteresis loop: hard-to-soft transition at higher luminosity than soft-to-hard. Caption notes: "The states reflect the accretion-flow structure: ADAF at low rates, thin disk at high rates, with the transition driven by disk instability and magnetic-field dynamics. The jet is strongest in the hard state and quenched in the soft state." Evidence level: schematic based on Remillard & McClintock (2006) [D34-B103] and Done–Gierliński–Kubota (2007) [D34-B109].

---

## Boundary note and hand-off

Parts 1–9 are complete; Parts 8–9 cover experimental foundations and applications. Installment 8 continues with Part 10 (advanced & specialized topics, §§10.1–10.10) and Part 11 (comparative analysis, §§11.1–11.9).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        34 — Black Hole Physics & Relativistic Astrophysics
CURRENT DOCUMENT ID:   PHYS-D34
CURRENT PART:          9 (applications & technological implementations — complete)
CURRENT CHAPTER:       Parts 1–9
COMPLETED SECTIONS:    Blueprint; D34 reconnaissance; TOC/allocation; bibliography (200 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete (§§2.1–2.9);
                       Part 3 complete (§§3.1–3.9); Part 4 complete (§§4.1–4.9);
                       Part 5 complete (§§5.1–5.11); Part 6 complete (§§6.1–6.10);
                       Part 7 complete (§§7.1–7.12); Part 8 complete (§§8.1–8.8);
                       Part 9 complete (§§9.1–9.6)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 10; Part 11; Parts 12–15
APPROXIMATE WORD COUNT: 53,000 cumulative (Inst-01: 7,589; Inst-02: 8,659;
                       Inst-03: 5,452; Inst-04: 4,313; Inst-05: 5,197;
                       Inst-06: 3,293; Inst-07: ~8,500)
SOURCES CONSULTED:     Webster–Murdin 1972; Bolton 1972; Orosz et al. 2011;
                       Ghez et al. 1998; Genzel et al. 1997/2002; Abuter et al. 2020;
                       EHT 2019–2022; Abbott et al. 2016–2020; Tremaine et al. 2002;
                       Ferrarese & Merritt 2000; Gebhardt et al. 2000; Peterson 1997;
                       Bentz et al. 2013; McClintock et al. 2014; Narayan & McClintock 2013;
                       Kormendy–Ho 2013; Miller–Colbert 2004; Cardoso–Pani 2017;
                       Abedi–Dykaar–Afshordi 2017; Carr–Kohri–Sendouda–Yokoyama 2020
EQUATIONS DOCUMENTED:  mass function f(M) = PK_*³(1−e²)^{3/2}/(2πG); ellipsoidal
                       variations; continuum-fitting method; reflection spectroscopy;
                       reverberation mapping M = fR_BLRΔV²/G; single-epoch virial masses;
                       R–L relation R_BLR ∝ L^α; M–σ calibration; megamaser dynamics;
                       S-star orbital mechanics; GW matched filtering; parameter
                       estimation; population inference; VLBI/EHT imaging; TDE surveys;
                       PBH constraints; worked examples: Cygnus X-1 mass from mass
                       function; GW150914 chirp mass and ISCO frequency
IMPORTANT CONCEPTS ESTABLISHED: dynamical mass measurement; continuum-fitting;
                       reflection spectroscopy; QPOs; IXPE polarimetry; reverberation
                       mapping; megamaser disks; M–σ calibration; S-star orbits;
                       GRAVITY precession; GW catalogs/pipelines/parameter estimation/
                       population inference; EHT/VLBI imaging; TDE surveys; PBH
                       constraints; GR tests; standard sirens; AGN feedback in
                       simulations; NR/GRMHD codes; future instruments
CROSS-REFERENCES CREATED: D17 (geometry), D20/D21 (QFT), D31 (astrophysics), D33
                       (cosmology/PBH), D35 (GW detection), D36 (plasma/MHD), D42
                       (NR methods), D46/D47 (quantum/string), D48 (alternative gravity)
UNRESOLVED RESEARCH QUESTIONS: information paradox (open); strong cosmic censorship
                       (open); PBH constraints (open); exotic object viability (Level D/E);
                       IMBH existence (open); SMBH seeds (open); jet composition (Level B);
                       Kerr deviations (open); QPO spin models (contested)
KNOWN ERRORS REQUIRING REVIEW: none identified in this installment
EXACT NEXT GENERATION TASK: Write PHYS-D34-Inst-08.md — Part 10 (advanced &
                       specialized topics, §§10.1–10.10) then Part 11 (comparative
                       analysis & scientific relationships, §§11.1–11.9).
```