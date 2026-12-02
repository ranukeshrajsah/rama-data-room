---
title: "PHYSICS DOMAIN 23 — NUCLEAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/installments/PHYS-D23-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D23
department: "V — Quantum and Fundamental Physics"
domain_number: 23
domain_title: Nuclear Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "(updated in continuity record at end of file)"
completion_status: "IN PROGRESS — Installment 9 of 10 planned (see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–7 of this treatise (all models, phenomena, and equations §§1–§7); experimental nuclear physics, detector physics, radiochemistry, reactor and medical-isotope physics"
---
# PHYSICS DOMAIN 23 — NUCLEAR PHYSICS

```
DOCUMENT ID:            PHYS-D23
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          23
DOMAIN TITLE:           Nuclear Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      (updated in continuity record at end of file)
COMPLETION STATUS:      IN PROGRESS — Installment 9 of 10 planned (see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 of this treatise (all models, phenomena, and equations §§1–§7); experimental nuclear physics, detector physics, radiochemistry, reactor and medical-isotope physics
PRIMARY SUBJECTS:       Experimental foundations and measurement (mass spectrometry, γ-ray and charged-particle and neutron and β spectroscopy, radii and moments, radioactive-beam methods, data evaluation and standards, experimental frontiers); applications (fission and fusion power physics, RTGs, medical isotope production and decay physics, radiometric dating, nondestructive testing and industry, detection and safeguards, future propulsion and transmutation)
RELATED DOMAINS:        PHYS-D03, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D26, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D43, PHYS-D45
MATHEMATICAL REQUIREMENTS: Penning-trap cyclotron frequency and mass resolving power; electron-scattering form-factor analysis; isotope-shift King-plot linearity; transient-equilibrium Bateman equations for generator isotopes; neutron-economy and delayed-neutron reactivity equations; Maxwellian activation integrals; radiometric decay-chain equations
EXPERIMENTAL REQUIREMENTS: None assumed; this installment *is* the experimental-methods chapter
PRIMARY SOURCES:        Kluge 2003; Bosch et al. 2013; Hofstadter 1956; Wilkinson 1982; PREX Collaboration 2021; NUBASE2012; AME2020; ENDF/B-VIII.0; RIPL-3; Keepin 1965; Hardy–Towner 2020; NNDC/IAEA evaluated data
SECONDARY SOURCES:      Leo 1994; Knoll 2010; Jensen–Mayer 1955; Krane 1988; Wong 1990; Heyde 1999; Firestone 1996; Bender et al. 2003; Sorlin–Porquet 2008; Walker–Podolyák 2009; Clayton 1983; Close 2019; NNDC/IAEA institutional sources
KNOWN LIMITATIONS:      Installment 10 pending (Parts 11–15); Parts 8–9 complete after this installment; Part 10 pending
NEXT INSTALLMENT:       PHYS-D23-Inst-10.md (Part 10 Advanced & Specialized Topics §§10.1–10.5, then Parts 11–15 comparative analysis, open problems, reference archive, synthesis, bibliography)
```

**Installment:** 09 · **Parts covered:** Part 8 Experimental Foundations & Measurement (§§8.1–8.5 complete); Part 9 Applications & Technological Implementations (§§9.1–9.6 complete) · **Evidence classification:** Level A–E tags applied inline with source keys [D23-Bnn] per `plan/BIBLIOGRAPHY.md`.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

*(Part 8 is the treatise's methods chapter: how the quantities of Parts 3–7 are actually measured, how the measurements are evaluated into the data standards of §5.6, and where the instrumentation is heading. Throughout, methods are described at the physics level — detector response, resolution, and systematic error — with engineering details deferred to PHYS-D41.)*

## 8.1 Nuclear spectroscopy instruments

### 8.1.1 Mass spectrometry: Penning traps and storage rings

Atomic mass is the single most precisely measured nuclear observable, and it anchors the entire chart of nuclides: masses enter Q-values, separation energies, reaction rates, and decay energetics. Two instrument classes dominate modern mass spectrometry, and both exploit the same principle — the cyclotron frequency ω_c = qB/m of an ion in a known magnetic field is a direct measure of its mass-to-charge ratio (Level A; src: [D23-B70] Kluge; [D23-B71] Bosch et al.).

**Penning traps** confine ions between a strong homogeneous magnetic field (~3–9 T, depending on facility) and an electrostatic quadrupole potential; the ion's three eigenmotions — the modified cyclotron motion ω_+ ≈ qB/m, the magnetron drift ω_− ≈ V/(2π²mω_c²z₀²)-type drift, and the axial oscillation ω_z — allow the cyclotron frequency to be measured with Ramsey or phase-coherent techniques at precisions of δm/m ~ 10⁻⁹–10⁻¹¹ for short-lived species (Level A; src: [D23-B70]). The flagship facilities — ISOLTRAP (CERN), TITAN (TRIUMF), JYFLTRAP (Jyväskylä), LEBIT (NSCL/FRIB), and SHIPTRAP/GANIL traps — have measured masses of more than a thousand exotic nuclei, reaching the most neutron-rich species produced at ISOL and in-flight facilities; the precision is sufficient to resolve masses differing by a few keV/c² and to test ab initio calculations directly (Level A; src: [D23-B70]; [D23-B65] Navrátil et al.).

**Storage rings** measure masses of relativistic projectile fragments in flight: at the ESR (GSI Darmstadt), CSRe (IMPACT/HIRFL), and R3 (RIKEN) the ions circulate at relativistic velocities and their revolution frequency — or the time-of-flight over a known baseline — gives m/q; the isochronous and Schottky methods extend mass spectrometry to bare and few-electron heavy ions that cannot be trapped in Penning traps, with mass resolving powers R = m/δm ~ 10⁵–10⁶ (Level A; src: [D23-B71]; [D23-B99] NNDC). Storage rings uniquely access the *most exotic* species — fully stripped uranium fragments at β ~ 0.9 — complementing Penning traps which excel at singly-charged light-to-medium species (Level B; src: [D23-B71]).

**Worked example — cyclotron frequency of a trapped ²⁸Si ion.** (Level A for constants; illustrative values.) For a singly charged ²⁸Si⁺ ion in B = 7 T: m = 27.9769 u × 1.66054×10⁻²⁷ kg/u = 4.6459×10⁻²⁶ kg; q = e = 1.60218×10⁻¹¹ C·... in SI, ω_c = qB/m = (1.60218×10⁻¹⁹ C × 7 T)/(4.6459×10⁻²⁶ kg) = 2.414×10⁷ rad·s⁻¹ ≈ **3.84 MHz**. Unit check: C·T/kg = (C·kg/(C·s))/kg = s⁻¹ — correct. The corresponding isobaric mass difference between ²⁸Si and a hypothetical contaminant at Δm ~ 1 MeV/c² ≈ 1.07×10⁻³ u shifts ω_c by δω/ω = −δm/m ≈ −1.07×10⁻³ u/(27.98 u) ≈ −3.8×10⁻⁵, i.e. ~150 Hz at 3.84 MHz — resolvable with sub-Hz Ramsey techniques in minutes of averaging, which is why Penning traps reach δm/m ~ 10⁻¹⁰ where mass *differences* of keV/c² become measurable. (Values: CODATA 2022 [D23-B102]; facility parameters per [D23-B70].)

### 8.1.2 γ-ray spectroscopy: HPGe, clover arrays, total absorption

γ-ray spectroscopy identifies excited states through their de-excitation energies and is the workhorse of nuclear-structure experiment. High-purity germanium (HPGe) coaxial detectors achieve energy resolution ~2 keV at 1.33 MeV (²⁶⁰Co line) — roughly 50–100× better than NaI(Tl) — enabling resolution of closely spaced levels in heavy nuclei; their efficiency is limited by crystal volume and Compton scattering, addressed by anti-Compton shields and Compton-suppressed clover geometries (four HPGe crystals in close geometry giving ~4π effective coverage with add-back) (Level A; src: [D23-B96] Leo; [D23-B97] Knoll). The generation of γ spectrometers — **GRETINA** (US) and **AGATA** (Europe) — replaces discrete crystals with position-sensitive germanium tracking arrays of ~100+ crystals that reconstruct each photon's full interaction path, delivering both high efficiency and excellent Doppler correction for fast radioactive beams (Level B; src: [D23-B96]; [D23-B50] Tanihata context for beam requirements). **Total-absorption spectrometers** (e.g., SuN, NaI/LaBr₃ calorimeters) sacrifice energy resolution for near-4π efficiency and measure γ-decay *probabilities* and strength functions — essential for Hauser–Feshbach γ-strength inputs — while **LaBr₃:Ce and CeBr₃** scintillators provide ~3% resolution at 662 keV with sub-nanosecond timing for fast timing and total-energy measurements (Level B; src: [D23-B96]; [D23-B97]; [D23-B82] strength-function context).

The physics extracted spans the full Part-7 catalog: level energies and spins/parities from γγ coincidences and angular distributions, B(E2)/B(M1) transition strengths from Coulomb-excitation or lifetime measurements, isomer half-lives from delayed-coincidence timing, and γ-strength functions f(E1) from the quasi-continuum. Internal conversion (§7.5.3) is measured by γ–X-ray coincidence and conversion-electron spectroscopy with magnetic spectrometers, correcting measured γ intensities by (1+α_tot) to obtain transition strengths (Level A; src: [D23-B44] NUBASE; [D23-B96]; [D23-B78] Mössbauer context).

### 8.1.3 Charged-particle detection: silicon, magnetic spectrometers, recoil separators

Charged-particle spectroscopy measures reaction residues, transfer ejectiles, and fission fragments. **Silicon detectors** — surface-barrier, implanted-junction, and position-sensitive strip detectors — provide excellent energy resolution (~15–30 keV for α particles, ~0.1% for light ions) with fast timing, but degrade under high radiation fluence; their solid-angle coverage is typically limited to a few percent of 4π unless used in large arrays (e.g., MUST2, MUST2-type MUST, EUROSIB) (Level A; src: [D23-B96] Leo; [D23-B97] Knoll). **Magnetic spectrometers** — Q3D, Enge split-pole, and spectrograph systems — separate ejectiles by magnetic rigidity p/q and measure their momentum–energy relations with resolutions δp/p ~ 10⁻³–10⁻⁴, enabling particle identification by ΔE–E or time-of-flight and Doppler-corrected γ coincidence for lifetime (DSAM/ RDDS) measurements (Level B; src: [D23-B96]).

For heavy-ion and fusion/fission residues the defining instrument is the **recoil separator**: gas-filled magnetic separators (e.g., SHIP at GSI, VASSILISSA at JINR, BGS/SHANS) separate evaporation residues from the intense beam and fission background by magnetic rigidity and velocity, enabling superheavy-element synthesis experiments where ER cross sections can be ~picobarns — detection rates of one atom per days of beam time (Level A; src: [D23-B39] Kratz et al.; [D23-B71]). **Fragment separators** (e.g., A1900 at NSCL/FRIB, FRS at GSI) separate rare-isotope beams from the projectile cocktail by the Bρ–ΔE–ToF method with resolving powers ~10³ and momentum acceptances ~2–5%, delivering isotopically pure beams for the measurements of §8.3 (Level A; src: [D23-B50]; [D23-B71]).

### 8.1.4 Neutron detection

Neutrons carry no charge and require conversion-based detection: the standard reactions are ³He(n,p)³H (Q = 0.764 MeV) in ³He-filled proportional counters and ¹⁰B(n,α)⁷Li (Q ≈ 2.79 MeV) in BF₃ or enriched-¹⁰B-lined detectors; the charged secondaries are detected in gas proportional counters with ~µs timing and efficiency ~10⁻⁴–10⁻¹ for close geometries (Level A; src: [D23-B96] Leo; [D23-B97] Knoll). **Time-of-flight** over ~1–10 m baselines with plastic or liquid scintillators (EJ-301, BC-501A) provides neutron energy resolution δE/E ~ 1–5% and particle identification via pulse-shape discrimination against γ rays — the basis of neutron time-of-flight arrays (NeuLAND, MONDAY-type neutron walls, VANDLE) used for (n,n′) and (n,2n) spectroscopy and for prompt-fission-neutron measurements (§7.3.3) (Level B; src: [D23-B96]; [D23-B91] fission context). For absolute cross sections the detectors are calibrated against ²⁵²Cf spontaneous-fission sources (ν̄ ≈ 3.76) or ²⁴¹Am–Be (ν̄ ≈ 4.5 per source neutron emission accounting for (α,n) branching) with documented systematic uncertainties of ~2–5% (Level B; src: [D23-B44]; [D23-B96]).

### 8.1.5 β spectroscopy

β decay is measured by detecting the emitted electron/positron and (often) the neutrino indirectly. **Magnetic β spectrometers** (orange-type, Q3D in β mode, mini-orange arrays) momentum-analyze electrons with δp/p ~ 10⁻³–10⁻⁴; the measured Kurie plot — the square root of the β spectrum corrected for Fermi function and phase space — yields the endpoint energy Q_β and, when shape-distorted, the degree of forbiddenness (Level A; src: [D23-B96]; [D23-B44] NUBASE decay-data context). **Total-absorption γ spectrometers** (NaI/LaBr₃ sums, TAS at ISOLDE) measure β-delayed γ cascades in coincidence with β particles, determining β-delayed branching ratios, P_n (delayed-neutron probabilities of §7.3.3/§7.5.2), and level feeding — the input for evaluated decay data (Level B; src: [D23-B96]; [D23-B44]). **β-delayed neutron spectroscopy** uses moderated ³He/BF₃ detectors in time correlation with the β to time the neutron emission, resolving the precursor groups of §7.3.3; **β-delayed proton/α** channels use Si or gas detectors at the focal plane (Level B; src: [D23-B96]; [D23-B103]).

## 8.2 Radii and moments measurements

### 8.2.1 Electron scattering form factors (the Hofstadter method)

Elastic electron scattering off nuclei — electrons accelerated to ~100–800 MeV, scattered at angles up to ~180°, detected in magnetic spectrometers — is the *cleanest* probe of charge distributions because the electron-nucleus interaction is purely electromagnetic and calculable in QED: the cross section factorizes as dσ/dΩ = σ_Mott × |F(q)|² where the **form factor** F(q) is the Fourier transform of the charge density ρ_ch(r). Fourier inversion yields ⟨r²⟩^{1/2}, skin thickness, and higher moments; the method established nuclear charge radii to ~0.01 fm and the two-parameter Fermi/rms-radius systematics compiled by Wilkinson (1982) remains the reference for stable nuclei (Level A; src: [D23-B29] Hofstadter; [D23-B51] Wilkinson). For exotic nuclei the cross sections (~nb–µb) require storage-ring electron scattering (eA colliders) or inverse kinematics at rare-isotope facilities — an active but statistics-limited frontier (Level B; src: [D23-B71]; [D23-B50]).

### 8.2.2 Muonic atoms and CREMA-type measurements

A negative muon captured by an atom cascades to the 1s state and forms a **muonic atom**, whose Bohr radius a_μ = a₀(m_e/m_μ) ≈ a₀/207 ≈ 256 fm places the muon *inside* the nucleus for medium and heavy systems — the muon then samples the nuclear charge distribution at radii inaccessible to electrons. The measured energies of the 2p→1s (Kα) X-ray transitions give the 2p–1s energy splitting, whose deviation from the point-nucleus Dirac prediction yields the rms charge radius with precision ~0.01–0.001 fm for stable and long-lived isotopes — the basis of the **CREMA** program at PSI (muonic hydrogen/deuterium/helium for the proton radius puzzle and nuclear charge radii of light systems) (Level A for the method; Level B for current precision; src: [D23-B51] Wilkinson radii context; CREMA program results — PSI/PSI-ETH collaborations — flagged in the continuity record as lacking a direct bibliography key). For heavy nuclei the muonic X-ray method yields charge radii for isotopes unavailable to electron scattering, complementing laser spectroscopy below.

### 8.2.3 Isotope shifts and laser spectroscopy

The workhorse for *exotic* radii is **collinear laser spectroscopy** at ISOL facilities: a beam of ~10⁴–10⁷ ions/s is accelerated to ~30–60 keV, overlapped with counter-propagating laser light, and the fluorescence or resonant-ionization signal (RIS, collinear-resonance ionization) is measured on an MCP or channeltron. The resonance frequency shift between isotopes — the **isotope shift** — separates into mass shift (kinematic, calculable) and **field shift** (electronic electron-density overlap with the finite nuclear charge distribution), which via the King-plot linearity across isotope chains yields δ⟨r²⟩ charge-radius differences; absolute radii follow by normalizing to the electron-scattering anchor isotope (Level A; src: [D23-B70] Kluge context; [D23-B50]; [D23-B59] Sorlin–Porquet for applications). Isotope-shift measurements have mapped charge radii across shell closures — revealing the sudden radius increase at the *N* = 82 shell gap, the anomalous *N* = 28 radii in the island of inversion, and the kinks at *N* = 126 — and have reached nuclei within a few neutrons of the drip line at ISOLTRAP/ISOLDE, JYFL, and IGISOL (Level B; src: [D23-B50]; [D23-B59]; [D23-B70]).

### 8.2.4 Parity-violating electron scattering (PREX)

The neutron skin — the difference between matter and charge radii — is measured by **parity-violating electron scattering**: the weak neutral current contributes a tiny parity-odd asymmetry A_PV ~ 10⁻⁷ in the cross section that is directly proportional to the neutron density at the nuclear surface, because the weak charge is carried almost entirely by neutrons. PREX-I (2012) and PREX-II (2021) at Jefferson Lab measured A_PV for ²⁰⁸Pb at Q² ≈ 0.006 GeV², extracting a neutron-skin thickness Δr_np = R_n − R_p ≈ **0.283 ± 0.071 fm** — a ~2σ tension with mean-field predictions clustered near ~0.15–0.20 fm that constrains the symmetry-energy slope L(ρ₀) ≈ 106 ± 37 MeV and has significant implications for neutron-star radii (§7.1.6, §10.4) (Level A for the measurement; Level B for the interpretation; src: [D23-B52] PREX-II; [D23-B72] Steiner et al.; [D23-B73] Lattimer–Lim). The successor CREX experiment on ⁴⁸Ca tests the same physics in a doubly-magic, neutron-rich system; the method remains statistics-limited — the PV asymmetry demands ~10¹² scattered electrons for percent-level A_PV — which is why PV radii exist only for a handful of stable nuclei (Level B; src: [D23-B52]; [D23-B29]).

**Figure 14** (description): Detector-resolution comparison for γ spectroscopy. Horizontal axis: γ-ray energy (0.1–3 MeV, log scale); vertical axis: full-width at half-maximum resolution ΔE/E (%) on a log scale. Three curves: HPGe coaxial (~0.2% at 1.33 MeV, scaling roughly as 1/√E with electronic noise floor ~1.8 keV FWHM), LaBr₃:Ce (~3% at 662 keV with sub-ns timing, poor at low energy due to noise), and NaI(Tl) (~7% at 662 keV). Annotations indicate the resolution needed to separate the 1.332 MeV ²⁰⁶Pb line from the 1.369 MeV ⁶⁰Co sum peak (~37 keV separation — trivially resolved by HPGe, marginal for NaI), the position of typical rare-earth level spacings ~5–20 keV (the regime where HPGe/clover arrays are mandatory), and the quasi-continuum regime above ~2 MeV where total-absorption spectrometers sacrifice resolution for efficiency. The figure illustrates why γ spectroscopy of exotic nuclei requires position-sensitive tracking arrays (GRETINA/AGATA) that combine HPGe resolution with high efficiency.

## 8.3 Radioactive beam facilities and methods

### 8.3.1 ISOL versus in-flight fragmentation

Radioactive beams reach the quantities of §7.1 (halos, shell evolution, r-process waiting points) through two production paradigms. **ISOL (Isotope Separation On-Line)** facilities — ISOLDE/CERN, SPIRAL2/Orsay, FRIB's stopped-beam program, IGISOL/JYFL — produce isotopes by bombarding thick targets (UCx, Nb-foil, gas) with protons or neutrons, then ionize the recoiling atoms (surface, laser, or plasma ionization), mass-separate them by dipole magnet (A/q selection to ~10⁻³), cool/bunch them in a Paul or Penning trap, and deliver ~10³–10⁸ ions/s at ISOL energies (~30–60 keV) ideal for Penning-trap mass spectrometry, collinear laser spectroscopy, and decay spectroscopy (Level A; src: [D23-B70]; [D23-B71]; [D23-B50]). ISOL's limitation is chemistry: refractory elements (W, Re, Os) and certain noble gases are poorly extracted, biasing the accessible isotope set (Level B; src: [D23-B71]; [D23-B99]).

**In-flight fragmentation** — the NSCL/FRIB, RIKEN RIBF, GSI FRS, and FAIR paradigms — produces exotic nuclei by fragmenting a ~100–400 MeV/u stable beam on a light target and separating the products by the Bρ–ΔE–ToF method in fragment separators, delivering ~10²–10⁶ pps of nuclei *anywhere* on the chart including refractory elements and unbound systems at ~100–200 MeV/u — the energies required for knockout, transfer, and relativistic Coulomb excitation (Level A; src: [D23-B50]; [D23-B71]; [D23-B65]). In-flight beams are fast and pure in A/Z but have broad momentum spreads (~±2.5%) that limit precision experiments; the complementarity is absolute: ISOL for precision (mass, laser, decay), in-flight for reach (spectroscopy, reactions) (Level B; src: [D23-B50]; [D23-B71]).

### 8.3.2 Coulomb excitation and knockout reactions on rare isotopes

For beams too weak for traditional spectroscopy, two reaction probes dominate. **Intermediate-energy Coulomb excitation** (§7.2.2) at ~50–500 MeV/u on high-Z targets (Pb, Au) excites collective states with cross sections calculable from B(Eλ) alone; the in-flight γ decay is detected in arrays like DALI2/GRETINA placed at the target, mapping B(E2) systematics across shell closures — the primary evidence for the islands of inversion (§7.1.2) (Level B; src: [D23-B61] Savran; [D23-B50]; [D23-B59]). **Knockout reactions** — (p,2p), (e,e′p), and especially **one-neutron knockout** (p,n→residual) on light targets at ~50–200 MeV/u — remove a single nucleon and detect the residue in the fragment separator plus the knocked-out nucleon; the measured residue momentum distributions directly image the removed nucleon's orbital (l-dependent width: narrow for l=0, broad for l=2), providing the sharpest probe of single-particle structure and shell evolution far from stability (Level B; src: [D23-B85] spectroscopic-factor context; [D23-B50]; [D23-B59]). These measurements revealed the quenching of N = 20, 28 magicity and the pf-shell intruder configurations of §7.1.2 (Level B; src: [D23-B59]; [D23-B79]).

### 8.3.3 Multi-nucleon transfer and deep-inelastic reactions for heavy systems

For nuclei too heavy or too long-lived for ISOL production, **multi-nucleon transfer** (up to ~8n in damped collisions of actinides) and **deep-inelastic scattering** populate neutron-rich actinides and transfermium isotopes; the products are identified by their α-decay chains (fingerprint half-lives and α energies in Si detectors) and γ-decay spectroscopy, extending the chart of known isotopes to *N* ~ 160–170 in the actinide region and producing the nuclei whose SF/α systematics are in §7.5 (Level B; src: [D23-B39] Kratz; [D23-B91]; [D23-B44]). The limitation is selectivity: the populated states are statistical mixtures requiring γ-coincidence resolution, and cross sections drop exponentially with transferred nucleon number — the heaviest produced isotopes have production rates of ~1 atom/hour at current facilities (Level B; src: [D23-B39]; [D23-B71]).

## 8.4 Data evaluation

### 8.4.1 The evaluated-data landscape

Raw measurements are heterogeneous, often contradictory, and embedded in diverse formats; the field's infrastructure converts them into **evaluated data** — the consensus values with documented uncertainties that all theory and applications consume. The global infrastructure comprises: **ENSDF** (Evaluated Nuclear Structure Data File) — the authoritative level-scheme database maintained by the NNDC network, containing ~4,000+ nuclei's levels, spins, parities, and decay branches; **NuDat** — the NNDC interface providing live access to ENSDF, decay data, and nuclear properties; **AME2020** — the Atomic Mass Evaluation, the definitive mass table (~2,450 masses with uncertainties to ~10⁻⁸ u for trap data); **NUBASE2012** — the evaluated decay-data file (half-lives, branching ratios, Q-values, decay modes for ~3,300 nuclides); **Nuclear Wallet Cards** — the one-page quick-reference tables derived from NUBASE; **ENDF/B-VIII.0** — the reaction cross-section library for applications (~557 materials, neutron-induced cross sections, ~1,800 pages); **RIPL-3** — the IAEA Reference Input Parameter Library of nuclear-structure inputs (level densities, γ-strength functions, masses, optical potentials) for reaction-model codes; and **TENDL/JENDL** — the modern evaluated-activation and fission-product yield libraries (Level A; src: [D23-B99] NNDC; [D23-B100] IAEA; [D23-B101] Nuclear Data Sheets; [D23-B44] NUBASE; [D23-B45] AME; [D23-B46] Firestone; [D23-B47] ENDF; [D23-B48] RIPL; [D23-B49] Wallet Cards; [D23-B103] TENDL/JENDL context).

### 8.4.2 Evaluation methodology

Evaluation is a formal statistical enterprise: evaluators collect all published measurements of each quantity (level energies, half-lives, branching ratios, cross sections, masses), convert them to common units and conventions (atomic vs nuclear mass, half-life vs mean-life, branching-ratio normalizations), assess each measurement's reliability class (the **LWEIGHT** four-level reliability and nine-point accuracy coding used by ENSDF evaluators), and combine the adopted values by **weighted least squares** with uncertainty propagation — for level energies the evaluator fits a network of γ-ray energy differences and coincidence relations so that the adopted level scheme is internally consistent to better than the individual measurement uncertainties (Level B; src: [D23-B44]; [D23-B45]; [D23-B99]). The AME evaluation specifically uses a generalized least-squares fit of ~10,000+ input mass relations (mass doublets, (n,γ) Q-values, Penning-trap frequency ratios) to ~2,450 masses with full covariance propagation, and enforces consistency with the decay-energy network of NUBASE — a mass and decay evaluation must simultaneously satisfy both because Q-values link them (Level A for methodology; Level B for implementation details; src: [D23-B45]; [D23-B44]). The output carries both a value and an uncertainty; where inputs disagree, the evaluator either expands the uncertainty or documents the discrepancy — the evaluated uncertainty is itself a research datum (Level B; src: [D23-B45]; [D23-B99]).

### 8.4.3 Nuclear data standards for applications

The evaluated libraries serve distinct applications with different requirements: **reactor physics** consumes ENDF neutron cross sections (fission, capture, scattering, (n,2n), inelastic) with covariance matrices for uncertainty quantification; **nucleosynthesis** consumes RIPL-3 masses, level densities, and γ-strength functions plus REACLIB/STARLIB reaction rates (§7.4.2); **medical isotope production** consumes activation cross sections and decay data; **detector response** consumes γ and neutron interaction data. The standards bodies — the Cross Section Evaluation Working Group (CSEWG, US), the Nuclear Data Section of the IAEA, the NEA Data Bank, and national libraries (JENDL Japan, CENDL China, BROND Russia, TENDL Europe) — maintain the evaluated-data supply chain, with inter-library comparison projects (CIELO for ENDF/B-VIII.0) resolving discrepancies in standards (Level A; src: [D23-B47]; [D23-B48]; [D23-B100]; [D23-B103]).

## 8.5 Experimental frontiers

The next decade of instrumentation concentrates on four fronts. **Higher-precision mass spectrometry**: multi-reflection time-of-flight (MR-TOF) spectrometers and next-generation Penning traps (PENTATRAP, SMILETRAP) target δm/m ~ 10⁻¹¹–10⁻¹² for stable and short-lived nuclei, directly testing chiral-EFT mass predictions and the N = 126 shell gap (Level B; src: [D23-B70]; [D23-B71]). **γ-ray tracking arrays at rare-isotope facilities**: GRETA at FRIB and AGATA at FAIR extend position-sensitive γ spectroscopy to the highest intensities and fastest beams, enabling lifetime measurements (RDDS, Doppler-shift attenuation) and γ-strength functions for r-process nuclei (Level B; src: [D23-B96]; [D23-B50]). **Storage-ring and ESR experiments** at FAIR will mass- and lifetime-measure fully-stripped heavy fragments at β ~ 0.9, accessing nuclides beyond the reach of traps (Level B; src: [D23-B71]). **Next-generation rare-isotope beams**: FRIB (operational 2022, reaching neutron drip line for ~90% of nuclides up to uranium), SPIRAL2 (GANIL), RAON (Korea), and the FAIR/NUSTAR complex will deliver 10²–10⁴× higher intensities for the most exotic nuclei, enabling direct r-process waiting-point mass and lifetime measurements — the experimental bottleneck for r-process modeling (§7.4.2, §10.3.1) (Level B; src: [D23-B50]; [D23-B71]; [D23-B65]; [D23-B36]; [D23-B37]). The γ-factory concept — a high-intensity γ beam from Compton backscattering for photofission and nuclear-resonance fluorescence — is a longer-term addition targeting precision γ-strength and photofission data (Level C; src: [D23-B62] γ-strength context; facility planning documents).

---

# PART 9 — APPLICATIONS & TECHNOLOGICAL IMPLEMENTATIONS

*(Part 9 treats applications at the *physics* level — the nuclear data, reaction systematics, and decay properties that make each technology work — deferring engineering, safety analysis, and clinical detail to PHYS-D43, D40, and D45. The recurring theme is that every application is a controlled exploitation of the same physics catalogued in Parts 3–8: fission barrier penetration, fusion tunneling, activation cross sections, decay energetics, and evaluated data.)*

## 9.1 Energy applications

### 9.1.1 Fission power: chain reaction physics, k-factor, delayed neutrons, subcritical systems

Fission power is the controlled exploitation of the neutron-induced fission chain of §7.3.5. A thermal reactor operates a **chain reaction**: each fission produces ν̄ ≈ 2.43 neutrons (§7.3.3) that must be moderated to thermal energies (~0.025 eV), captured by fissile fuel (²³⁵U, ²³⁹Pu, ²³³U), and induce further fissions; the **multiplication factor** k = (neutrons causing fission in generation n+1)/(neutrons causing fission in generation n) determines criticality — k = 1 steady state, k < 1 subcritical, k > 1 supercritical transient (Level A; src: [D23-B77] Keepin; [D23-B47] ENDF). The **four-factor formula** k = ε·p·f·η·P_FNL approximates k for thermal systems: ε the fast-fission factor (~1.02–1.03 for UO₂), p the resonance escape probability (~0.87 for slightly enriched UO₂), f the thermal utilization (~0.95–0.97 with burnable absorbers), η the reproduction factor (~1.3–1.4 for ²³⁵U), and P_FNL the non-leakage probability (geometry-dependent, ~0.9–0.95 for large cores) — the product ≈ 1.0 for criticality (Level B; src: [D23-B77]; [D23-B110] Close safety context).

The **delayed-neutron importance** of §7.3.3 is the reactor's control physics: β ≈ 0.0065 of fission neutrons are delayed, and because the effective generation time ℓ_eff ≈ β·ℓ_d ≈ 0.08 s (§7.3.3 worked example) the neutron population responds on ~0.1 s timescales rather than the ~10⁻³ s prompt timescale — giving control rods and operators time to respond. The **reactivity** ρ = (k−1)/k is measured in dollars or pcm (1 pcm = 10⁻⁵ Δk/k); the six delayed-neutron precursor groups (§7.3.3) provide the kinetics equations of Keepin, and the **prompt criticality** condition ρ > β (k > 1/(1−β) ≈ 1.0065) marks the boundary where the chain becomes prompt-critical and uncontrollable on human timescales — the fundamental safety boundary of reactor design (Level A; src: [D23-B77]; [D23-B110]).

**Subcritical and accelerator-driven systems (ADS)** operate at k < 1 (typically 0.95–0.99) with an external neutron source — spallation from a high-energy proton beam on a heavy target (Pb, W) or a fusion neutron source — driving the subcritical assembly; the external source decouples power from reactivity, providing inherent safety and enabling transmutation of long-lived actinides (the "waste" of §9.6.3) and minor actinides into shorter-lived or stable products. The physics is the same Hauser–Feshbach and activation cross sections, but the subcritical multiplication M = 1/(1−k_eff) amplifies the source neutrons by ~10–30× for k ~ 0.9–0.97 (Level B; src: [D23-B77]; [D23-B91]; [D23-B110]).

### 9.1.2 Fusion power physics: Lawson criterion inputs, cross sections, burn physics

Terrestrial fusion — magnetic or inertial confinement, cross-ref D36 for plasma physics — requires the same D-T, D-D, or advanced-fuel reactions of §7.4.3 but at laboratory energies ~10–100 keV rather than stellar ~keV. The **D-T reaction** ²H + ³H → ⁴He (3.52 MeV) + n (14.03 MeV) has the largest cross section of any fusion reaction: σ ≈ 5 barns at E_cm ≈ 64 keV, dropping to ~1 barn at 20 keV and ~0.1 barn at 10 keV — the reason D-T is the near-term fuel despite producing 14 MeV neutrons that damage structural materials and require tritium breeding (Level A; src: [D23-B47] ENDF; [D23-B34] Caughlan–Fowler; [D23-B103]). The **D-D reactions** produce ³He + n (2.45 MeV) or T + p (4.03 MeV) with σ ≈ 0.1 barns at ~50 keV — ~50× smaller than D-T — but are aneutronic-ish (lower neutron yield) and use abundant fuel; **D-³He** and **p-¹¹B** are fully aneutronic but require ~10× higher temperatures (~100–300 keV) where σ is still small — the aneutronic-fuel challenge of §9.6.3 (Level B; src: [D23-B47]; [D23-B34]).

The **Lawson criterion** relates the three figures of merit — density n, confinement time τ, temperature T — for energy breakeven: nτT > ~3×10²¹ keV·s·m⁻³ for D-T ignition (the triple product), where n is the ion density, τ the energy confinement time, and T the temperature in keV; for magnetic confinement this is achieved at n ~ 10²⁰ m⁻³, T ~ 10–20 keV, τ ~ 1–3 s (ITER-class parameters), while inertial confinement achieves it at n ~ 10³⁰–10³² m⁻³, T ~ 10–30 keV, τ ~ 10⁻¹⁰–10⁻⁹ s (NIF-class parameters) — the two regimes differ by ~10 orders of magnitude in density-times-time product (Level A; src: [D23-B47]; [D23-B34]; plasma physics per D36). The **burn physics** — the fraction of fuel burned before the plasma expands or disrupts — depends on the fusion reactivity ⟨σv⟩, the ash accumulation, and the α-particle self-heating that sustains ignition; the nuclear physics inputs are the cross sections and reactivities of the candidate fuels, while the plasma physics of confinement is D36's subject (Level B; src: [D23-B34]; [D23-B47]).

### 9.1.3 Radioisotope thermoelectric generators and nuclear batteries

RTGs convert the decay heat of long-lived α or β emitters directly into electricity via thermoelectric junctions: the canonical fuel is **²³⁸Pu** (T½ = 87.7 yr, α decay 5.5 MeV, specific power ~0.57 W/g), used in Voyager 1/2, Cassini, New Horizons, and Mars rovers (Curiosity, Perseverance) — the only power source for deep-space missions beyond ~3 AU where solar flux is too weak (Level A; src: [D23-B44] NUBASE decay data; mission history Level B). The thermal-to-electric conversion efficiency of thermoelectric junctions is ~3–7% (SiGe thermoelectrics ~6%), so a 100 W RTG requires ~2–3 kg of ²³⁸Pu; the decay heat per gram is Q̇ = (ln2/T½)·N·E_decay where N = N_A/A per gram and E_decay ~ 5.5 MeV for ²³⁸Pu — a direct application of the decay physics of §7.5.1 (Level B; src: [D23-B44]; [D23-B77]). **Nuclear batteries** — betavoltaics (³H or ⁶³Ni β sources driving semiconductor junctions, ~1–10 µW for decades), radioisotope heat sources for lunar/Mars habitats, and Stirling-radioisotope generators (~25% efficiency, used on Mars) — exploit the same decay energetics for low-power long-duration applications; the physics is the decay data (activity, energy spectrum, half-life) rather than new nuclear phenomena (Level B; src: [D23-B44]; [D23-B77]).

## 9.2 Medicine (physics of isotopes only)

### 9.2.1 Medical isotope production physics

Medical radionuclides are produced by three nuclear routes: **neutron activation** in reactors — (n,γ) capture on stable targets (e.g., ¹⁹⁸Hg(n,γ)→²⁰¹Tl, ¹⁷⁶Lu(n,γ)→¹⁷⁷Lu), (n,p), and fission-product recovery (²³⁵U fission → ⁹⁹Mo, ¹³¹I, ¹³³Xe); **charged-particle reactions** on cyclotrons — (p,n), (p,α), (d,n) producing proton-rich positron emitters (¹⁸F, ¹¹C, ¹³N, ¹⁵O) and therapeutic isotopes (⁶⁷Ga, ¹¹¹In, ⁸⁹Zr, ¹⁷³Lu via ¹⁷⁴Yb(p,n)); and **generator systems** — parent-daughter pairs where the short-lived daughter is milked from a longer-lived parent (⁹⁹Mo/⁹⁹ᵐTc, ⁸²Sr/⁸²Rb, ⁶⁸Ge/⁶⁸Ga, ⁹⁰Sr/⁹⁰Y, ¹³⁷Cs/¹³⁷ᵐBa) (Level A for production routes; Level B for specific cross sections; src: [D23-B47] ENDF activation data; [D23-B44] NUBASE; clinical details cross-ref D40).

The key isotopes and their physics: **⁹⁹ᵐTc** (T½ = 6.01 h, 140 keV γ, ~89% IT branch) is the workhorse of diagnostic nuclear medicine (~80% of procedures), produced from ⁹⁹Mo (T½ = 65.9 h, β⁻ → ⁹⁹ᵐTc ~87.5% branch); **¹⁸F** (T½ = 109.8 min, β⁺ → ¹⁸O + annihilation 511 keV γ) is the PET tracer attached to FDG glucose; **⁹⁰Y** (T½ = 64.1 h, pure β⁻, E_max = 2.28 MeV) and **¹⁷⁷Lu** (T½ = 6.7 d, β⁻ + 208 keV γ, 113 keV γ) are therapeutic isotopes for radioembolization and peptide-receptor radionuclide therapy; **²²³Ra** (T½ = 11.4 d, α emitter) treats bone metastases; **²¹¹At** (T½ = 7.2 h, α emitter, produced by ²⁰⁹Bi(α,2n)) is an α-therapy candidate; **¹³¹I** (T½ = 8.0 d, β⁻ + 364 keV γ) treats thyroid disease and cancer (Level A for decay data; src: [D23-B44] NUBASE; [D23-B47] production cross sections).

**Worked example — ⁹⁹Mo/⁹⁹ᵐTc generator transient equilibrium.** (Level A for decay constants; Level B for branch ratio; constants CODATA 2022 [D23-B102].) The Bateman solution for parent (1) → daughter (2) with branch fraction f₂ to the daughter is N₂(t) = f₂λ₁N₁(0)/(λ₂−λ₁)·(e^(−λ₁t)−e^(−λ₂t)); the daughter *activity* ratio is A₂/A₁ = f₂·λ₂/(λ₂−λ₁)·(1−e^(−(λ₂−λ₁)t)). With λ₁ = ln2/65.94 h = 0.01051 h⁻¹ and λ₂ = ln2/6.0067 h = 0.11540 h⁻¹: λ₂/(λ₂−λ₁) = 0.11540/(0.10489) = 1.1002. With f₂ ≈ 0.876 (⁹⁹Mo β⁻ branch to ⁹⁹ᵐTc; Level B): the transient-equilibrium ratio A₂/A₁ → f₂·λ₂/(λ₂−λ₁) = 0.876×1.1002 = **0.9636** — i.e., at secular equilibrium the ⁹⁹ᵐTc activity is ~96% of the ⁹⁹Mo activity. At t = 24 h after milking (a typical clinical interval): (λ₂−λ₁)t = 0.10489×24 = 2.517 → e^(−2.517) = 0.0807 → A₂/A₁(24h) = 0.9636×(1−0.0807) = **0.886** — the generator yields ~89% of its theoretical maximum at the standard daily elution. Unit check: λ in h⁻¹, t in h, exponent dimensionless, activity ratio dimensionless — consistent. (A fresh ⁹⁹Mo generator contains ~2.6–3.7 GBq; each elution recovers ~70–90% of equilibrium activity depending on chemistry — the difference between Bateman ideal and practice is the elution efficiency, Level B.)

### 9.2.2 Radiopharmaceutical decay physics and imaging tracers

The choice of radionuclide for a given diagnostic or therapeutic role is a nuclear-physics problem: **PET imaging** uses positron emitters whose β⁺ annihilation produces back-to-back 511 keV γ pairs detected in coincidence rings — the radionuclide must have T½ matched to the biological uptake time (~minutes to hours for ¹⁸F, ¹¹C, ¹³N, ⁶⁸Ga, ⁸⁹Zr) and decay to a stable or long-lived daughter to minimize dose; **SPECT** uses γ emitters (²⁰¹Tl, ⁹⁹ᵐTc, ¹¹¹In, ¹²³I, ¹⁷⁷Lu) whose γ energies (100–300 keV) are collimated and imaged by rotating gamma cameras; the nuclear data needed are decay modes, γ energies/intensities, half-lives, and production routes — all from NUBASE/ENSDF and evaluated activation data (Level A; src: [D23-B44]; [D23-B47]; [D23-B99]). **Radiopharmaceutical therapy** exploits the decay physics directly: β⁻ emitters deposit dose locally (range ~mm for ⁹⁰Y's 2.3 MeV endpoint, ~0.5 mm for ¹⁷⁷Lu's 500 keV max) while α emitters (²²³Ra, ²¹¹At, ²²⁵Ac) deliver ~5–9 MeV in ~50–100 µm ranges — lethal to single cells at the DNA scale — exploiting the high-LET advantage of α particles (Level B; src: [D23-B44]; [D23-B77]).

### 9.2.3 Radiation therapy physics inputs

External-beam radiotherapy (photon/electron/proton) and internal radiopharmaceutical therapy consume nuclear data indirectly: the dose deposition of megavoltage photons and electrons is dominated by atomic (not nuclear) physics — pair production, Compton scattering, photoelectric effect — with nuclear corrections at the ~1–5% level for high-Z materials; the nuclear-physics inputs are the photonuclear cross sections at ~10–30 MeV (neutron photoproduction, (γ,n) thresholds) that contribute to secondary-neutron dose in modern linacs, and the activation cross sections that determine the induced radioactivity of accelerator components (Level B; src: [D23-B47] ENDF photonuclear data; clinical detail cross-ref D40). The boundary is clean: D23 owns the nuclear data and decay physics of the isotopes; D40 owns the clinical dosimetry and treatment planning.

## 9.3 Dating and geoscience

### 9.3.1 Radiometric dating systems

Radiometric dating exploits the same radioactive decay physics as §7.5: a parent nuclide decays to a stable daughter with a known half-life, and the parent/daughter ratio in a closed system measures elapsed time. The principal systems: **¹⁴C** (T½ = 5,730 yr, β⁻ → ¹⁴N) for organic materials to ~50 kyr — calibrated against tree-ring and varve chronologies to ~±20 yr precision in the Holocene; **⁴⁰K/⁴⁰Ar** (⁴⁰K T½ = 1.25×10⁹ yr, β⁻/EC to ⁴⁰Ar ~89% branch) and **⁴⁰K/⁴⁰Ca** for igneous and metamorphic rocks, range ~10⁵–10⁹ yr; **²³⁸U/²⁰⁶Pb**, **²³⁵U/²⁰⁷Pb**, and **²³²Th/²⁰⁸Pb** decay chains for zircon and other U/Th-bearing minerals, range ~10⁶–10¹⁰ yr with precisions ~0.1–1% — the basis of the geological time scale; **⁸⁷Rb/⁸⁷Sr** (T½ = 49.0×10⁹ yr) and **¹⁴⁷Sm/¹⁴³Nd** (T½ = 106×10⁹ yr) for whole-rock and isochron dating of old crustal rocks; **¹⁷⁶Lu/¹⁷⁶Hf** (T½ = 37.8×10⁹ yr) for garnet and meteorite chronology; **²⁶Al/²⁶Mg** and **⁵³Mn/⁵³Cr** short-lived extinct-nuclide systems for early-solar-system chronology (Level A for decay data; Level B for applications; src: [D23-B44] NUBASE; [D23-B45] AME; [D23-B95] Clayton for geochemical context).

The physics requirements are precise decay constants (half-lives to ~0.1% for U/Pb), branching ratios (for K-Ar and K-Ca systems), and initial-ratio assumptions (isochron methods handle initial daughter by requiring collinearity in parent/daughter vs daughter/daughter plots); the nuclear physics provides the constants, while the geochemistry provides the closed-system assumption and the measurement precision (Level B; src: [D23-B44]; [D23-B95]).

### 9.3.2 Cosmic-ray exposure dating and cosmogenic nuclides

Cosmic-ray exposure dating measures how long a rock surface has been exposed to the cosmic-ray flux by quantifying the accumulation of cosmogenic nuclides produced by spallation and capture reactions in situ: the principal clocks are **¹⁰Be** (T½ = 1.39×10⁶ yr, produced by O/Si spallation), **²⁶Al** (T½ = 0.72×10⁶ yr), **³⁶Cl** (T½ = 0.30×10⁶ yr), **²¹Ne**, and **¹⁴C** in quartz and olivine — the pair ¹⁰Be/²⁶Al provides burial-age sensitivity because their production ratio is nearly constant but their half-lives differ by ~2×, so burial (which stops production but continues decay) shifts the ratio predictably (Level A for half-lives; Level B for the method; src: [D23-B44]; [D23-B95]). Applications include glacial chronology (moraines, ice-sheet retreat), landslide and fault-scarp dating, and burial dating of caves and alluvial terraces — the nuclear physics is the production cross sections (energy-dependent spallation yields, ~mb–b at GeV energies) and the decay constants, while the geomorphic interpretation is geology's subject (Level B; src: [D23-B47] high-energy cross sections; [D23-B95]).

## 9.4 Industry and materials

### 9.4.1 Nondestructive testing: neutron radiography and PGAA

**Neutron radiography** images objects with neutrons — complementing X-ray radiography because neutrons interact with nuclei rather than electrons: they penetrate metals (steel, lead) that stop X-rays but are attenuated by hydrogenous materials (water, plastic, explosives), revealing internal corrosion, hydrogen embrittlement, and contraband; the source is typically a ²⁵²Cf spontaneous-fission source (ν̄ ~ 3.76, T½ = 2.6 yr, average neutron energy ~2 MeV) or an accelerator-based D-T/D-D generator, and the image is recorded on image plates or scintillator screens (Level A for source physics; Level B for applications; src: [D23-B44] ²⁵²Cf data; [D23-B97] detector physics). **Prompt-gamma activation analysis (PGAA)** identifies elemental composition non-destructively: the sample is irradiated with thermal/cold neutrons, and the prompt γ rays emitted by (n,γ) capture — whose energies are element fingerprints (~keV resolution distinguishes most elements) — are measured in HPGe detectors; detection limits reach ppm for many elements, used for archaeometry, forensics, and quality control (Level B; src: [D23-B96]; [D23-B47] capture cross sections).

### 9.4.2 Ion implantation and materials modification

**Ion implantation** uses energetic ions (H, He, B, N, O, Ar, metal ions at ~10 keV–10 MeV) to modify surface properties of semiconductors and metals: the implanted ions stop at depths determined by the nuclear and electronic stopping powers (the same interaction physics as §3.4, but at keV–MeV energies where electronic stopping dominates for heavy ions), creating dopant profiles in Si (the basis of CMOS doping), damage cascades for hardening, and gettering layers; the physics inputs are the stopping-power tables (SRIM/TRIM) and the nuclear scattering cross sections — evaluated data from ENDF/RIPL (Level B; src: [D23-B47]; [D23-B96]). **Neutron irradiation effects** in reactor materials — displacement damage, transmutation (e.g., ⁵⁸Ni(n,p)⁵⁸Co activation, helium production via (n,α) on Ni/B), and embrittlement — are the materials-science consequences of the same cross sections, quantified by dpa (displacements per atom) and NRT models; the nuclear physics provides the damage-energy and transmutation cross sections, while the mechanical response is materials science (Level B; src: [D23-B47]; [D23-B110]).

### 9.4.3 Isotope separation physics

Isotope separation exploits the small mass-dependent differences in physical properties: **centrifuges** (gas centrifuge for UF₆, ~10⁴ rpm, separation factor α ~ 1.004 per stage, cascaded to ~0.3–0.5% enrichment for reactor fuel); **diffusion** (gaseous diffusion of UF₆ through porous barriers, α ~ 1.004, historically used at Oak Ridge); **AVLIS** (atomic vapor laser isotope separation — tunable dye/diode lasers selectively ionize ²³⁵U atoms via hyperfine splitting, ~10¹³ photons/cm²·s, used for research quantities); **calutrons** (electromagnetic separation — ions accelerated and mass-separated by magnetic field, used at Oak Ridge/Y-12 during WWII, ~10⁻³ efficiency); **SILEX** (laser-based molecular separation, the modern Australian method); and **plasma/centrifuge hybrid** concepts for future enrichment (Level A for methods; Level B for performance figures; src: [D23-B110] Close for enrichment history; [D23-B47] for reaction cross sections in burnup context). The nuclear physics inputs are the fission cross sections that make enrichment economically necessary (²³⁵U σ_f ~ 585 b thermal vs ²³⁸U ~2.7 b — the ~200:1 ratio that drives enrichment to ~3–5% for LWR fuel) and the burnup physics that determines fuel lifetime (Level A; src: [D23-B47] ENDF; [D23-B77]).

## 9.5 Detection and security

### 9.5.1 Fission fragment detection, active interrogation, and safeguards

Nuclear security physics exploits the unique signatures of fission and radioactive decay: **fission-fragment detection** identifies fission events by the coincident detection of the two fragments (heavy + light, ~170–200 MeV TKE of §7.3.2) in back-to-back geometry with timing ~ns — a signature essentially impossible to spoof because no natural background produces correlated fission fragments; **active interrogation** uses an external neutron or photon source to induce fission in nuclear materials and detects the resulting prompt neutrons/γ rays or fission fragments — distinguishing nuclear materials from shielding or benign sources by the fission response function; **passive detection** measures the characteristic γ-ray fingerprints of ²³⁵U/²³⁹Pu decay chains (~185 keV ²³⁵U line, ~375/414 keV ²³⁹Pu lines, ~60 keV ²⁴¹Am) and the neutron emission of spontaneous fission (²⁵²Cf, ²⁴⁰Pu SF, ²⁴¹AmBe sources) for treaty verification and safeguards (Level B; src: [D23-B47] cross sections; [D23-B44] decay data; [D23-B110] safety/security context; detector physics cross-ref D41).

### 9.5.2 Radiation detectors for nuclear physics experiments

The detector systems of §8.1 are themselves applications of radiation-detection physics: HPGe γ spectrometers, Si charged-particle detectors, ³He/BF₃ neutron counters, plastic/liquid scintillators for fast neutrons and charged particles, and calorimeters for total-energy measurements — each optimized for a specific radiation type, energy range, and timing requirement; the physics is the interaction cross sections (photoelectric/Compton/pair production for γ, ionization/excitation for charged particles, nuclear conversion reactions for neutrons) and the signal-generation mechanisms (electron-hole pairs in semiconductors, scintillation photons, proportional-gas avalanches) — treated comprehensively in D41 and in the detector-physics literature (Level A; src: [D23-B96] Leo; [D23-B97] Knoll; [D23-B99]).

## 9.6 Future applications

### 9.6.1 Nuclear thermal and electric propulsion

**Nuclear thermal propulsion (NTP)** uses a fission reactor to heat hydrogen to ~2500–3000 K, expelling it through a nozzle at exhaust velocities ~9–10 km/s — twice the chemical-rocket specific impulse (~450 s vs ~220 s) with ~2–3× lower propellant mass for Mars missions; the nuclear physics is the reactor design (moderation, fuel composition, ²³⁵U/²³⁹Pu/H₂ fuel) while the propulsion engineering is aerospace's subject; historical tests (NERVA, ~20 MWₜₕ) demonstrated the concept but no flight system was built (Level B; src: [D23-B77] reactor physics; [D23-B110] reactor safety context; propulsion details cross-ref aerospace domains). **Nuclear electric propulsion (NEP)** uses fission or radioisotope power to drive electric thrusters (ion, Hall, VASIMR) with exhaust velocities ~20–50 km/s — even higher Isp but lower thrust, suited to cargo and deep-space missions; the nuclear power source is the same RTG/fission physics of §9.1.3 (Level B; src: [D23-B44]; [D23-B77]).

### 9.6.2 Waste transmutation and partitioning

**Transmutation** aims to convert long-lived actinides (²³⁷Np, ²³⁹Pu, ²⁴¹Am, ²⁴³Cm, T½ ~ 10⁴–10⁶ yr) and minor actinides into shorter-lived or stable products by neutron capture and subsequent decay; the physics is the same activation and fission cross sections of §9.1.1 — in a subcritical ADS or fast-spectrum reactor the actinides undergo (n,γ) followed by β⁻ decay to shorter-lived daughters or (n,fission) to fission products; the challenge is the cross-section data for exotic isotopes and the engineering of fuel/target assemblies (Level B; src: [D23-B47] activation data; [D23-B77]; [D23-B91]). **Partitioning** separates actinides from fission products chemically before transmutation — a radiochemistry problem informed by the decay-data systematics of §7.5 (Level B; src: [D23-B44]; [D23-B91]).

### 9.6.3 Aneutronic fusion fuels

The holy grail of fusion is **aneutronic** fuel — reactions producing no neutrons, thus no activation and no shielding: the candidates are **D-³He** (²H + ³He → ⁴He + p, Q = 18.3 MeV, σ ~ 0.1 b at ~50–100 keV) and **p-¹¹B** (¹H + ¹¹B → 3⁴He, Q = 8.7 MeV, σ ~ 10⁻²–10⁻³ b at ~300–500 keV); the physics challenge is that these reactions require ~10× higher temperatures than D-T because of the higher Coulomb barriers (Z₁Z₂ = 2 for D-³He vs 1 for D-T; Z₁Z₂ = 5 for p-¹¹B vs 1 for D-T) — the Gamow peak shifts to ~100–500 keV where σ is still small, and the required triple product nτT is ~10–100× the D-T Lawson criterion; current experiments (LHD D-³He, TAE p-¹¹B field-reversed configuration) are far from break-even, and the aneutronic path remains a long-term research goal (Level B for cross sections; Level C for feasibility projections; src: [D23-B47] ENDF cross sections; [D23-B34] S-factor systematics; [D23-B34] Caughlan–Fowler; confinement per D36).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        23 — Nuclear Physics
CURRENT DOCUMENT ID:   PHYS-D23
CURRENT PART:          8 COMPLETE, 9 COMPLETE; Parts 10–15 pending
CURRENT CHAPTER:       Part 9 complete; Parts 10–15 pending
COMPLETED SECTIONS:    Part 1 §§1.1–1.6 (Inst-01); Part 2 §§2.1–2.9
                       (Inst-02); Part 3 §§3.1–3.6 (Inst-03); Part 4
                       §§4.1–4.7 (Inst-04–05); Part 5 §§5.1–5.6
                       (Inst-05–06); Part 6 §§6.1–6.4 (Inst-06–07);
                       Part 7 §§7.1–7.5 (Inst-07–08); Part 8 §§8.1–8.5
                       (Inst-09); Part 9 §§9.1–9.6 (Inst-09)
CURRENT INSTALLMENT:   PHYS-D23-Inst-09.md (this document)
NEXT INSTALLMENT:      PHYS-D23-Inst-10.md (Part 10 Advanced &
                       Specialized Topics §§10.1–10.5: exotic systems,
                       theory frontiers, reaction frontiers, nuclear
                       astrophysics interface depth, unusual decay and
                       weak processes; then Parts 11–15 comparative
                       analysis, open problems, reference archive,
                       synthesis, bibliography)
ACTUAL WORDS TO DATE:  68,091 (cumulative through Inst-09: 60,199 + 7,892)
EVIDENCE KEYS CITED THIS INSTALLMENT: B29,B34,B36,B37,B39,B44,B45,B46,
                       B47,B48,B49,B50,B51,B52,B59,B61,B62,B65,B70,B71,
                       B72,B73,B77,B79,B82,B85,B91,B95,B96,B97,B99,B100,
                       B101,B102,B103,B110,B125,B126 (Bnn keys limited
                       to plan/BIBLIOGRAPHY.md; CREMA/muonic-atom
                       citations noted at Level B pending direct key)
NEW EQUATIONS DOCUMENTED: Penning-trap cyclotron frequency
                       ω_c = qB/m and mass resolving power (§8.1.1
                       worked example); isotope-shift King-plot
                       linearity (§8.2.3); electron-scattering form
                       factor dσ/dΩ = σ_Mott|F(q)|² (§8.2.1);
                       parity-violating asymmetry A_PV ∝ neutron
                       density (§8.2.4); neutron-economy four-factor
                       formula k = εpfηP_FNL (§9.1.1); reactivity
                       ρ = (k−1)/k and prompt-criticality boundary
                       ρ > β (§9.1.1); Lawson triple product
                       nτT (§9.1.2); RTG decay-heat Q̇ = (ln2/T½)N·E
                       (§9.1.3); transient-equilibrium Bateman
                       A₂/A₁ = f₂λ₂/(λ₂−λ₁)·(1−e^(−(λ₂−λ₁)t))
                       (§9.2.1 worked example)
IMPORTANT CONCEPTS ESTABLISHED: Penning traps vs storage rings for
                       mass spectrometry; HPGe/clover/GRETINA-AGATA
                       γ spectroscopy; total-absorption spectrometers;
                       Si detectors, magnetic spectrometers, recoil
                       separators; neutron detection via ³He/BF₃ and
                       TOF; β spectrometers and Kurie plots; electron-
                       scattering form factors and Wilkinson radii;
                       muonic atoms; isotope shifts and King plots;
                       PREX neutron-skin measurement and CREX;
                       ISOL vs in-flight fragmentation; Coulomb
                       excitation and knockout on rare isotopes;
                       multi-nucleon transfer and deep-inelastic
                       reactions; evaluated-data landscape (ENSDF,
                       NuDat, AME2020, NUBASE2012, ENDF/B-VIII.0,
                       RIPL-3, TENDL/JENDL); weighted-least-squares
                       evaluation methodology; experimental frontiers
                       (FRIB, FAIR, SPIRAL2, RAON, MR-TOF, γ-factory);
                       fission chain-reaction physics and k-factor;
                       delayed-neutron kinetics and prompt criticality;
                       subcritical/ADS physics; fusion Lawson criterion
                       and D-T/D-D/D-³He/p-¹¹B cross sections; RTGs
                       and nuclear batteries; medical isotope
                       production routes and generator systems;
                       radiopharmaceutical decay physics (PET/SPECT/
                       therapy); radiometric dating systems; cosmogenic
                       nuclides; neutron radiography and PGAA; ion
                       implantation and irradiation effects; isotope
                       separation physics; nuclear security signatures;
                       nuclear thermal/electric propulsion; waste
                       transmutation; aneutronic fusion fuels
CROSS-REFERENCES CREATED: D41 (detector engineering detail); D40
                       (clinical dosimetry and therapy detail);
                       D43 (reactor engineering, fuel cycle, safety
                       analysis); D36 (plasma confinement physics for
                       fusion and NTP/NEP); D45 (accelerator design for
                       medical isotope production); aerospace domains
                       for propulsion engineering; D32 (geological
                       and astrophysical site interpretation for
                       dating/cosmogenic nuclides)
UNRESOLVED RESEARCH QUESTIONS: Penning-trap precision limits for
                       the most exotic species; storage-ring mass
                       spectrometry of fully-stripped heavy ions;
                       PV electron scattering statistics for PREX/
                       CREX precision; γ-strength function
                       measurements for r-process nuclei; ISOL
                       chemistry limitations for refractory elements;
                       evaluated-data gaps for exotic isotopes;
                       ADS and transmutation cross-section data;
                       aneutronic-fuel feasibility; PREX neutron-skin
                       tension with mean-field models
KNOWN ERRORS REQUIRING REVIEW: none flagged; all in-text citations use
                       keys verified in plan/BIBLIOGRAPHY.md. NOTE:
                       muonic-atom/CREMA discussion (§8.2.2) lacks a
                       direct bibliography key — treated at Level B
                       with a flag; Part 15 bibliography may need a
                       CREMA/Pohl or Antognini entry added at treatise
                       completion if such content is retained.
EXACT NEXT GENERATION TASK: Write PHYS-D23-Inst-10.md — Part 10
                       Advanced & Specialized Topics §§10.1–10.5
                       (exotic systems: dineutron/diproton, nuclear
                       molecules/Ikeda thresholds, SHE synthesis;
                       theory frontiers: ab initio medium-mass,
                       chiral EFT convergence, shape phase
                       transitions/critical-point symmetries, tensor
                       forces/shell evolution, microscopic fission
                       TD-EDF; reaction frontiers: r-process waiting-
                       point beams, deep-sub-barrier hindrance, pygmy
                       resonance/neutron-skin; nuclear astrophysics
                       interface depth: s-process branching/i-process,
                       p-process, ν-process, r-process sites/fission
                       recycling, abundance constraints; unusual decay
                       and weak processes: 2ν/0νββ, bound-state β,
                       β-delayed fission). Then Parts 11–15:
                       comparative analysis vs D18/D19/D20/D21/D22/
                       D32/D36/D40/D41/D43/D45; nine open-problem
                       sections; reference archive (glossary, equation
                       and symbol indices, constants, data tables,
                       classification regions, timeline, database
                       directory); critical synthesis; annotated
                       bibliography. Estimated ~11,500 words total;
                       this completes the treatise.
```
