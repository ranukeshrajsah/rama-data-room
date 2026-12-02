---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D41
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 41
domain_title: Experimental Physics
version: 1.8
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,739 (this installment; cumulative 57,955 in continuity record)"
completion_status: "IN PROGRESS — Installment 8 (Part 7 COMPLETE; Parts 8–15 pending)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Part 5 equation catalog (Table 5.1, entries 1–25);"
---
# PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D41
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          41
DOMAIN TITLE:           Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.8
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,739 (this installment; cumulative 57,955 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 8 (Part 7 COMPLETE; Parts 8–15 pending)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Part 5 equation catalog (Table 5.1, entries 1–25);
                        Part 6 frameworks §§6.1–6.10 complete; detector response
                        concepts (§3.7, §6.4); noise taxonomy (§4.9, §6.5)
PRIMARY SUBJECTS:       Interaction mechanisms (photoelectric/Compton/pair/
                        ionization/scintillation/Cherenkov/transition radiation);
                        charge transport (drift/diffusion/trapping/recombination/
                        multiplication); signal formation (Shockley–Ramo, shaping,
                        ballistic deficit); photon detection chain; detector noise
                        mechanisms; timing phenomena; pileup; beam–matter
                        interactions (activation, displacement damage, NIEL,
                        annealing); cryogenic phenomena (superconductivity, quench,
                        He-II); vacuum phenomena (outgassing, permeation, virtual
                        leaks, bake-out)
RELATED DOMAINS:        PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D13, PHYS-D15, PHYS-D20,
                        PHYS-D22, PHYS-D23, PHYS-D26, PHYS-D40, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Mechanism-level use of Part-5 equations; energy-loss
                        regimes, transport coefficients, and radiation-damage
                        scaling stated qualitatively — full cross-section theory
                        → D22/D23; cryogenic condensed-matter detail → D44
EXPERIMENTAL REQUIREMENTS: Part 8 practice (biasing, calibration, DAQ wiring)
                        deferred — this part supplies the *phenomena* the
                        practice manipulates
PRIMARY SOURCES:        Knoll; Grupen & Shwartz; Kolanoski & Wermes; Green;
                        Spieler (semiconductor); Blum & Riegler; Tavernier;
                        Fernow; Ferbel; SRIM (Ziegler–Ziegler–Biersack);
                        Highland; Hecht; Shockley; Ramo; Birks; Irwin; Gol'tsman;
                        Natarajan; PDG
SECONDARY SOURCES:      Leo; Bock; Squires; Bevington & Robinson; Perkins;
                        BIPM SI brochure; CODATA 2018
KNOWN LIMITATIONS:      Interaction cross-section physics summarized at
                        regime level — Bethe–Bloch derivation → D22/D23;
                        Cherenkov/transition-radiation spectral details → D26;
                        radiation-damage defect physics → D44; superconducting
                        microscopic theory (BCS) → D44; vacuum-surface science
                        detailed kinetics → Part-8 practice §8.14; NIEL damage
                        curves quoted as class-level values (Level B/C) pending
                        NIST/ASTM displacement-damage databases at Part-15
NEXT INSTALLMENT:       PHYS-D41-Inst-09.md (Part 8 Experimental Foundations &
                        Measurement, Part A §§8.1–8.9: experiment lifecycle,
                        design principles, uncertainty practice, calibration
                        chains/NMI, reference materials, radioactive sources,
                        charged-particle detector practice, photon detector
                        practice)
```

**Installment:** 08 · **Parts covered:** Part 7 §§7.1–7.10 (interaction mechanisms, charge transport, signal formation, photon detection chain, detector noise mechanisms, timing phenomena, pileup/event overlap, beam–matter interactions, cryogenic phenomena, vacuum phenomena) — Part 7 **COMPLETE** · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. Cross-section theory, condensed-matter mechanisms, and device-physics derivations are cited at the level of *established textbook results* (Level A) or *typical-class engineering values* (Level B); damage-curve parameters and annealing kinetics are Level B/C typical-class and flagged where instrument-specific measurements are required. [D41-B24] (Lutz et al. 1988) remains deliberately uncited — pagination unverified. GEANT4-class Monte Carlo frameworks, FAIR data principles, CIPM-K comparison papers, and LHCb/Belle internal documents remain named-but-uncited and carry forward to the Part-15 citation-gap list.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

Parts 4–6 supplied the machinery: statistics, equations, and frameworks. Part 7 asks the question those frameworks presuppose — *what is physically happening inside the detector?* Every equation of Part 5 was derived from a mechanism, and every mechanism in this part is the answer to "why does the signal look like that?" The ten sections follow the signal's causal chain: energy deposition via interaction mechanisms (§7.1), transport of the deposited charge (§7.2), formation of the electrical signal (§7.3), conversion to photons and back (§7.4), the noise processes competing with that signal (§7.5), the timing information in the pulse edges (§7.6), the failures of event separation under load (§7.7), the slow destruction of the detector by the beam itself (§7.8), the cryogenic regime that modern precision detectors require (§7.9), and the vacuum boundary conditions that make or break the chain (§7.10). The organizing discipline is Part 6's: every phenomenon is stated as a *mechanism with parameters* — the parameters are what get calibrated in Part 8 and budgeted as systematics in §8.3.

Before the sections, a mechanism-to-detector-class map fixes the scope. Semiconductor trackers and spectrometers (§8.8) live on §7.1(ii) ionization, §7.2 drift/diffusion/trapping, §7.3 induction, §7.5(i) leakage noise, and §7.8 NIEL damage. Gas detectors (§8.8, §8.10) substitute §7.1(ii) gas ionization, §7.2 gas drift and Townsend multiplication (§7.2(v)), and §7.7 occupancy in drift volume. Scintillation systems (§8.9) insert the whole §7.4 optical chain between deposition and readout and inherit §7.5(v) photodetector noise. Calorimeters (§8.8) are dominated by §7.1(vi) shower development and §7.7 pileup of overlapping showers. Timing systems (§8.16, §10.8) are governed by §7.6. Cryogenic precision detectors (§8.13, §10.3) sit inside §7.9. Every collider detector additionally lives under §7.7 (event pileup) and §7.8 (integrated-dose damage). Vacuum (§7.10) and the beam environment are the shared substrate beneath all classes — the phenomena are universal; the detector class determines which dominate.

## 7.1 Interaction mechanisms: how energy reaches the detector

The first stage of any measurement is the transfer of energy from the measurand to the detector medium. The mechanism depends on the probe and the material; the catalog below is the regime-level map — the cross-section mathematics and full theory belong to D22 (particle physics) and D23 (nuclear/atomic physics), and only the engineering consequences are developed here (Level A for the regime structure; Level B for typical thresholds; cross-section formulas → D22/D23).

**(i) The photon interaction triad.** A photon (X-ray, γ-ray, optical) interacts with matter through three competing channels whose relative weight is set by photon energy E_γ and atomic number Z (Part 5 §5.3 cataloged the regimes and the Klein–Nishina and photoelectric scaling laws):

- **Photoelectric absorption** dominates at low E_γ (roughly E_γ ≲ 100 keV in high-Z materials, lower thresholds in low-Z): the photon is absorbed whole, ejecting a photoelectron with E_e ≈ E_γ − B_e (binding energy), which then ionizes along its track. The cross section falls steeply (~Z⁴–⁵/E_γ^(7/2) non-relativistic) and carries the atomic-shell structure that makes X-ray spectra line-rich — the basis of XRF and HPGe spectroscopy.
- **Compton scattering** dominates in the mid-range (≈100 keV–10 MeV): the photon scatters off an effectively free electron, E' = E_γ/[1 + (E_γ/m_ec²)(1−cosθ)]. The two-body kinematics produce the **Compton edge** at E_C = 2E_γ²/(m_ec² + 2E_γ) — the upper limit of the electron recoil spectrum, used as a calibration feature in scintillator spectroscopy (§8.9).
- **Pair production** dominates above 1.022 MeV (threshold = 2m_ec²): the photon converts to e⁺e⁻, each ionizing and eventually annihilating — the 511 keV annihilation photons are themselves detectable, producing the double-escape and full-energy peaks of γ-ray spectroscopy.

The practical consequence: the *same* incident photon produces three different detector signatures depending on regime — photopeak (full absorption), Compton continuum (partial deposition), or pair-production structure (escape peaks). Energy calibration and spectrum interpretation live on this regime map (Level A; Knoll [D41-B29], Grupen & Shwartz [D41-B31]).

**(ii) Ionization and excitation.** Charged particles lose energy primarily by Coulomb interaction — the Bethe–Bloch regime of Part 5 §5.3 — creating electron–hole pairs (semiconductors, W ≈ 3.6 eV in Si), electron–ion pairs (gases, W ≈ 30 eV), or excited molecular states (scintillators). Two mechanism-level facts matter: (a) the **W-value** — energy per ion pair — is approximately constant above a few tens of eV, so ionization yield is proportional to deposited energy (the basis of proportional counters and semiconductor spectroscopy); (b) the **Fano factor** — pair-count variance is F·N̄ rather than N̄ — reflects that pair creation is anti-correlated by energy conservation; the Fano-limited resolution σ_E/E ≈ √(F·W/E_dep) is the floor beneath all semiconductor and gas detectors (Level A; Knoll [D41-B29], Grupen & Shwartz [D41-B31]).

**(iii) Scintillation.** In organic and inorganic scintillators the deposited energy converts to *light* rather than (primarily) charge: excited states decay radiatively on ns–μs timescales. Two mechanism-level facts: the light yield is proportional to dE/dx at low ionization density but **quenched** at high dE/dx — Birks' law dL/dx = S·(dE/dx)/(1 + k_B·dE/dx) [D41-B79] — so heavy particles produce less light per unit energy than electrons of the same energy (the basis of pulse-shape discrimination, §7.4); and the decay is multi-exponential, giving each scintillator a timing signature used for timing and particle ID (Level A theory; Level B typical parameters; Knoll [D41-B29], Birks [D41-B79]).

**(iv) Cherenkov radiation.** A charged particle moving faster than light in the medium (β > 1/n) emits a coherent shockwave of light at angle θ_c = arccos(1/nβ) — the optical analogue of a sonic boom, arising because the medium's dipoles radiate in phase only above threshold. The yield per unit length per unit wavelength is the Frank–Tamm formula d²N/dx dλ = 2πα sin²θ_c/λ² — integrated over 400–700 nm, roughly 490 sin²θ_c photons per cm (order-of-magnitude, Level B typical; formula Level A). Cherenkov light is *prompt*, *directional* (angle encodes velocity), and *threshold-gated* — which is why it anchors ring-imaging detectors (RICH, §8.10) and neutrino water-Cherenkov experiments.

**Worked Example 8.1 — Cherenkov threshold and angle in water.** *Given:* a water detector with refractive index n = 1.33 at λ ≈ 400 nm (Level B typical; n varies with wavelength — a real detector specifies its band). *(a) Threshold.* The condition β > 1/n gives γ_thresh = 1/√(1 − 1/n²) = 1/√(1 − 1/1.7689) = 1/√(0.4347) ≈ 1.517. For an electron (m_ec² = 0.511 MeV, Level A constant): T_thresh = (γ − 1)m_ec² = 0.517 × 0.511 MeV ≈ 0.264 MeV. Unit check: γ dimensionless, m_ec² in MeV → T in MeV. *(b) Angular range.* At threshold θ_c = 0; at ultrarelativistic limit cosθ_max = 1/n = 0.752 → θ_max = arccos(0.752) ≈ 41.2°. So all electrons above ~0.26 MeV kinetic emit Cherenkov light in a cone between 0° and 41°, with the angle encoding β — the basis of threshold Cherenkov counters and RICH velocity measurement. *(c) Yield.* At θ_c ≈ 41° (sin²θ ≈ 0.434), the band-integrated yield is ≈ 490 × 0.434 ≈ 210 photons/cm — before any light-collection efficiency, which typically reduces the detected count by one to two orders of magnitude (Level B typical; §7.4). This is why water-Cherenkov detectors need large photocathode coverage and why single-ring resolution is photon-statistics-limited.

**(v) Transition radiation.** A relativistic particle crossing a boundary between media of different dielectric constant emits transition radiation — the X-ray analogue of Cherenkov, arising because the particle's electromagnetic field must reorganize at the interface. The yield scales with the Lorentz factor γ (roughly ∝ γ for γ ≳ 1000, saturating) rather than with β alone — making it a *γ-meter* at multi-GeV energies, used in transition-radiation detectors for electron/pion separation where dE/dx and Cherenkov lose discrimination (Level B; Grupen & Shwartz [D41-B31], Kolanoski & Wermes [D41-B33]).

**(vi) Bremsstrahlung and delta rays.** Two secondary mechanisms complete the catalog: bremsstrahlung (radiative loss, dominant above the critical energy — §5.3 — and the origin of electromagnetic showers) and knock-on (δ-ray) production, where a primary transfers large energy to a secondary electron that becomes a sub-track. Both *spread* deposited energy away from the primary track — the origin of shower development, range straggling (Landau tails), and non-Gaussian resolution tails (§6.4).

**Boundary statement.** The interaction mechanisms determine *how much* energy is deposited, *where* (track length, Bragg-curve peak near end-of-range), and *as what* (charge, light, both) — not how the detector responds. That is transport (§7.2) and signal formation (§7.3). Cross-section-level detail is deferred to D22/D23; D41 owns the regime map and its engineering consequences.

## 7.2 Charge transport: drift, diffusion, trapping, recombination, multiplication

Once ionization has created electron–hole (or electron–ion) pairs, the pairs must reach the electrodes as separated charge. Transport is governed by the field configuration and the material's transport coefficients — all cataloged in Part 5 (§5.4 semiconductors, §5.5 gases); this section states the *phenomena* and their detector consequences.

**(i) Drift.** In an applied field E, carriers move with drift velocity v_d = μE. The drift time t_d = d/(μE) sets the detector's intrinsic speed: silicon at E ~ 10⁴ V/cm gives v_d ~ 1.4×10⁶ cm/s, crossing 300 μm in ~20 ns — the reason silicon microstrip timing is ns-class. At high fields velocity saturates (v_sat ~ 10⁷ cm/s in Si) because optical-phonon emission caps acceleration (Level B typical; Spieler [D41-B34], Kolanoski & Wermes [D41-B33]).

**(ii) Diffusion.** Carriers also spread by thermal motion: σ_x = √(2Dt) with D = μk_BT/q (Einstein relation). Diffusion is the *irreducible* transport blur — it sets position resolution in tracking detectors (σ_x ~ tens of μm over mm-scale drift) and contributes to timing jitter through arrival-time spread (Level A; [D41-B33], [D41-B34]).

**(iii) Trapping and detrapping.** Crystal defects, impurities, and interfaces capture carriers for characteristic times τ_t; a carrier has probability exp(−t_drift/τ_t) of reaching the electrode. Trapping produces *incomplete charge collection* that depends on drift distance, field, and irradiation history (trapping centers are *created* by radiation damage, §7.8 — a key coupling). The Hecht equation Q(d)/Q₀ = (μτE/d)[1 − exp(−d/(μτE))] of §5.4 quantifies this for uniform-field planar detectors; μτ is the material quality parameter, degraded by defects (Level A equation; Level B typical values; Hecht [D41-B77], Spieler [D41-B34]).

**(iv) Recombination.** In semiconductors and gases, electrons and holes can recombine before collection — the opposite of trapping (which separates the pair). Recombination matters most at *low* fields, in high-purity materials with long lifetimes, and in gases where electronegative impurities (O₂, H₂O at parts-per-million levels measurably degrade gain) matter. The engineering signature is identical — charge loss — but the physics differs: recombination is a *bulk* two-body process, trapping a *defect-mediated* capture; discrimination matters for mitigation (Level B; Grupen & Shwartz [D41-B31], Blum & Riegler [D41-B37]).

**(v) Multiplication.** At sufficiently high field, carriers gain enough energy between collisions to create *additional* pairs — impact ionization in semiconductors, avalanche in gases. Multiplication grows exponentially with field and distance (M = e^{αd} in the simplest gas model; the full Townsend form of §5.5 includes feedback). It is *statistical* — each carrier has a probability of triggering an avalanche, so gain fluctuates (excess noise factor F(M) of McIntyre [D41-B71], §6.5) — and *threshold-like* — below breakdown gain is unity, above it runaway (Level A theory; Level B typical thresholds; [D41-B31], [D41-B33]).

**(vi) Space-charge effects.** At high ionization density or rate, drifting charge modifies the field itself — the classic problem in ionization chambers and TPCs where a dense track or high occupancy distorts subsequent drift trajectories. Space charge is *collective*: it couples events to each other, producing rate-dependent calibration shifts among the hardest systematics to model (Level B; Blum & Riegler [D41-B37]).

The transport lesson: the detector's *raw* signal is the convolution of the deposition pattern (§7.1) with the transport Green's function (drift + diffusion + trapping survival). Every imperfection — trapping, recombination, space charge, field non-uniformity — enters through this convolution, which is why calibration (§8.4) and response modeling (§6.4) are inseparable from transport physics.

## 7.3 Signal formation: induction, weighting fields, and pulse shape

The separated charge does not need to *reach* the electrode to be measured — a moving charge induces a current on the electrodes *while it moves*. This is the Shockley–Ramo theorem [D41-B78]: the instantaneous induced current on electrode i is i_i = q·v·E_w,i, where E_w,i is the *weighting field* — the field that would exist at the charge's position if electrode i were held at unit potential with all others grounded. The theorem decouples signal formation from electrostatics of the actual bias: the signal depends on the *trajectory* through the weighting field, not on the collection field directly.

Three engineering consequences organize signal formation:

**(i) The weighting potential as design object.** For a parallel-plate detector the weighting field is uniform → constant induced current during drift → a rectangular current pulse of duration t_drift integrating to the collected charge. For segmented electrodes (strips, pixels, pads) the weighting field is localized — a charge induces signal primarily on the nearest electrode, *which is why* segmented detectors achieve position resolution (charge-sharing/center-of-gravity readout). The corollary: electrode geometry sets both position resolution and signal amplitude — small pixels give precision but smaller signals; large pads give signal but ambiguous position (Level A; [D41-B78], [D41-B34], [D41-B37]).

**(ii) Current pulse vs charge pulse.** The Ramo current flows only while carriers move; the *integrated* charge is what matters for energy measurement. Front-end electronics must choose: integrate the current pulse (charge-sensitive amplifier → total collected charge, the standard for spectroscopy) or differentiate it (voltage-sensitive → preserves timing, loses charge information). This is the first fork in every detector's signal chain and propagates into noise performance (ENC depends on pulse shape, §4.9) (Level A; [D41-B34], [D41-B37]).

**(iii) Pulse-shape imperfections.** Real pulses deviate from the ideal rectangle: (a) **ballistic deficit** — where the weighting field varies along the drift path, the induced charge depends on *where* charge stops, so the integrated signal depends on interaction position — a position-dependent energy response corrected or designed out (grid electrodes, weighting-field shaping); (b) **rise-time variations** — drift-time spread and diffusion broadening the leading edge, limiting timing resolution (§7.6); (c) **trapping tails** — detrapping on μs–ms timescales distorts the baseline and creates afterglow/afterpulsing-like effects (Level B; [D41-B34], [D41-B37], [D41-B31]).

**(iv) Signal formation in non-semiconductor detectors.** The Ramo framework generalizes: in gas detectors drifting electrons induce current on anode wires (the basis of drift-chamber and TPC readout — the TPC pad grid samples induced current at many positions for 3D reconstruction); in scintillator+photodetector chains the primary pulse is *optical* and the current-induction physics operates at the anode (§7.4); in bolometers the signal is a *temperature* pulse (energy → heat → resistance change) on ms–s timescales — a different mechanism where thermal time constant, not carrier drift, sets the speed (Level A concept; Level B per-class; [D41-B26], [D41-B31], [D41-B37]).

Signal formation is where the detector's *electrical personality* is determined: pulse amplitude (energy), pulse shape (position/timing/particle-ID), and noise susceptibility (front-end matching). Part 6's response models (§6.4) are parameterized descriptions of this stage's output distribution.

## 7.4 The photon detection chain: light production to electrical pulse

Scintillation-based detection inserts an optical stage between energy deposition and electrical readout. The chain has four links, each with its own efficiency and its own failure modes:

**(i) Light production and transport.** The scintillator converts deposited energy to optical photons with light yield L (photons/MeV, Level B typical-class: ~10⁴ for good organics, ~4×10⁴ for NaI(Tl), ~2×10⁴ for LYSO). Photons must escape the bulk: self-absorption, bulk attenuation, and surface treatment (reflectors, light guides, optical coupling) set the **light collection efficiency** — typically 20–50% in well-designed assemblies (Level B typical; [D41-B29], [D41-B31]). **Wavelength shifting** — a fluor that absorbs at the emission wavelength and re-emits where the photodetector is sensitive — is the standard fix for spectral mismatch (e.g., UV-emitting scintillators to bialkali photocathodes) (Level B).

**(ii) The photocathode.** Photons eject photoelectrons via the photoelectric effect (§7.1(i)) — the *same* mechanism as X-ray absorption at optical energies. The **quantum efficiency** QE(λ) is the photon→photoelectron probability; bialkali photocathodes peak ~20–25% near 400 nm — which is why scintillator emission spectra are engineered into the bialkali band (Level B typical; [D41-B29], [D41-B31]). A single photoelectron is the elementary signal; everything downstream multiplies or counts it.

**(iii) Electron multiplication: dynodes vs Geiger cells.** Two architectures dominate:

- **PMT dynode chain:** each dynode emits δ ≈ 3–5 secondaries per incident electron (Level B); n ≈ 8–14 dynodes give G = δⁿ ~ 10⁶–10⁸. Gain noise is modest (large δ keeps the excess noise factor small), but the chain is fragile (high voltage, magnetic-field sensitive, large) with ns-scale transit-time spread (Level A concept; Level B parameters; [D41-B29], [D41-B31]).
- **SiPM Geiger-mode cells:** an array of ~10³–10⁴ p–n junctions, each biased above breakdown so one photoelectron triggers an avalanche of ~10⁵–10⁶ carriers, quenched by a series resistor. Output is quantized in single-avalanche units — photoelectron peaks are *visible* in the charge spectrum, a feature PMTs lack. Dark counts, optical crosstalk, and afterpulsing are the SiPM-specific noise mechanisms (§7.5); APDs sit between — moderate gain (M ~ 10–10³), analog output, higher excess noise (McIntyre [D41-B71]) (Level A theory; Level B parameters; Gol'tsman [D41-B27], Natarajan [D41-B28]).

**Inline worked check — single-photoelectron charge in a PMT.** A PMT with QE = 0.20, n = 10 dynodes at δ = 4 gives G = 4¹⁰ ≈ 1.05×10⁶. One photoelectron → anode charge Q = e·G = 1.602×10⁻¹⁹ C × 1.05×10⁶ ≈ 1.68×10⁻¹³ C = 0.168 pC. Through a 50 Ω termination this is a ~3.4 mV·μs-scale pulse — measurable but small; real PMTs use charge-sensitive preamplifiers precisely because the single-photoelectron signal sits near the noise floor. Poisson statistics then dominate: N_pe = E_dep·L·ε_coll·QE has variance N_pe, giving the photoelectron-statistics resolution floor σ_E/E ≈ 1/√N_pe discussed in §6.5(iii) — for a 1 MeV γ in NaI(Tl) (L ≈ 4×10⁴ ph/MeV, ε_coll·QE ≈ 0.1) N_pe ≈ 4×10³ → floor ≈ 1.6% FWHM-scale, while real NaI achieves ~6% — the gap is nonproportionality and incomplete collection, not photon statistics (Level B typical; Inst-05 inline check [D41-B29]).

**(iv) The chain's cumulative efficiency.** The detected signal is the product N_det = E_dep × (light yield) × (collection efficiency) × (QE) × (multiplication survival). Each factor is a calibration target (§8.9) with a distinct systematic: light yield drifts with temperature and dose, QE with photocathode degradation (ion feedback in PMTs), multiplication with high-voltage stability. More links means more drift mechanisms — why scintillation detectors are less stable than direct-charge detectors (Level B; [D41-B29], [D41-B31]).

**Figure 8.1** (described): the photon detection chain as a cascade diagram — energy deposition in the scintillator bulk → isotropic photon emission → light-guide/reflector transport with geometric efficiency → wavelength-shifting stage (optional) → photocathode QE → electron multiplication (dynode ladder or SiPM Geiger-cell array) → charge-sensitive preamplifier. Each stage annotated with its efficiency factor (ε_coll, QE, G) and its dominant degradation mechanism (self-absorption, photocathode aging, optical crosstalk, dark counts). See §7.4.

## 7.5 Noise mechanisms in detectors

Part 4 §4.9 derived the noise *spectra* (Johnson, shot, 1/f, noise temperature); Part 6 §6.5 organized them into frameworks. This section catalogues the *physical noise mechanisms specific to detectors* — the processes that generate the noise the frameworks organize.

**(i) Leakage-current shot noise.** The dominant noise in room-temperature semiconductor detectors: thermally generated leakage current I_leak produces Schottky noise S_i = 2qI_leak (with 1/f enhancement at low frequency). I_leak roughly doubles every ~7–10 K (generation–recombination in the depletion region) — *the* reason HPGe and Si detectors are cooled: not for charge collection (which works warm) but for noise. The chain: temperature → generation rate → leakage → shot noise → ENC → resolution floor (Level A physics; Level B typical values; [D41-B34], [D41-B29]).

**(ii) Microphonic noise.** Mechanical vibration modulates detector capacitance — a microphone effect in the electrical domain: C(t) varies with strain → Q = C·V fluctuates → apparent signal. Microphonics dominate in cryogenic systems (pulse-tube coolers, turbo pumps, building vibration) and large-area detectors; mitigations are mechanical (isolation, stiff mounting) and electrical (differential readout, guarding). Signature: noise lines at the vibration frequency and harmonics (Level B; [D41-B34], [D41-B41]).

**(iii) 1/f noise in detector materials and electronics.** Flicker noise appears in semiconductors (surface states, interface traps), resistors (carbon composition especially), dielectrics, and electrometer-grade front ends — from surface leakage paths, contact quality, dielectric absorption, and temperature-dependent resistance fluctuations. Unlike Johnson noise it does not average down with bandwidth — it sets the low-frequency floor limiting long-integration measurements (bolometers, precision electrometers) (Level A mechanism; Level B source assignment; [D41-B34], [D41-B41]).

**(iv) Pickup and EMI.** Electromagnetic interference couples into high-impedance nodes: mains and harmonics, switching supplies, digital clock feedthrough, RF. Coupling is capacitive or inductive; mitigation is shielding, guarding, twisted-pair/differential routing, filtering, physical separation. Pickup is the most *anthropogenic* noise source — environmental, not intrinsic, and its discrete spectral lines make it identifiable and often eliminable (Level B; [D41-B41], [D41-B34]).

**(v) Photodetector-specific noise.** PMTs: thermionic emission from photocathode and dynodes (dark counts, reduced by cooling), ion feedback (residual gas ions bombarding the photocathode — why PMTs need good vacuum), and afterpulsing (ions or metastable states releasing delayed electrons — correlated noise distorting pulse shapes and creating false coincidences). SiPMs: dark counts (thermally generated carriers triggering Geiger avalanches, exponentially T-dependent), optical crosstalk (avalanche photons triggering neighbors — inflates apparent photoelectron count), and afterpulsing from trapped carriers. APDs add bulk generation current and higher excess noise (Level B; Natarajan [D41-B28], Gol'tsman [D41-B27], [D41-B29]).

**(vi) Radiation backgrounds as noise.** For rare-event and low-background experiments, the "noise" is physical radiation: cosmic-ray muons, environmental γ-rays, radon daughters, and self-inflicted activation products (§7.8). These produce real signals indistinguishable from the signal of interest — which is why low-background techniques (§10.12) combine shielding, depth, material screening, and pulse-shape discrimination rather than electronic noise reduction (Level B; [D41-B29], [D41-B31]).

**(vii) Quantum noise.** At the fundamental limit, discreteness itself produces noise: photon shot noise (√N_pe), electron shot noise, and — for quantum-limited measurements — zero-point/SQL noise (§6.5(iii), §10.1). These are *irreducible* — worked around by more signal or quantum techniques (squeezing, §10.1) (Level A; [D41-B26], [D41-B28]).

The noise catalog's lesson: detector noise is *multiphysics* — electrical, mechanical, quantum, radiological — and the dominant source depends on operating conditions (temperature, rate, environment, material history). Noise *measurement* (spectra, ENC, dark-count curves) is therefore a required commissioning step (§8.2) and noise *budgeting* (§8.3) an uncertainty discipline, not just engineering.

## 7.6 Timing phenomena: time walk, jitter, and coincidence resolution

Timing is not just "the pulse arrives at time t" — it is a measurement with its own systematic and statistical errors, and several distinct phenomena degrade it:

**(i) Time walk.** Measured arrival time depends on pulse *amplitude*: a larger pulse crosses a fixed threshold earlier because the leading edge has finite slope. With fixed-threshold leading-edge discrimination, timing has an amplitude-dependent bias — time walk — of order (rise time)·(amplitude variation)/(threshold-to-baseline ratio). For signals spanning a large dynamic range this reaches ns-scale — significant when the goal is sub-ns (Level A mechanism; Level B magnitude; [D41-B34], [D41-B37]).

**(ii) Jitter.** The statistical timing error has two components: (a) **electronic jitter** — noise on the baseline and leading edge makes the threshold-crossing time fluctuate, σ_t ≈ σ_noise/(dV/dt)|_threshold — worse with more noise or slower rise; (b) **intrinsic jitter** — the signal-creation process's own time spread: photoelectron emission statistics in PMTs (transit-time spread ~0.5–2 ns), carrier drift-time spread in semiconductors, scintillator decay-time spread, diffusion broadening. They add in quadrature; the dominant term is detector-class-specific — PMTs transit-time-limited, silicon drift-time-limited, fast scintillators photon-statistics-limited (Level A; Level B per-class; [D41-B34], [D41-B31], [D41-B37]).

**(iii) Mitigation: constant-fraction discrimination and time-over-threshold.** **Constant-fraction discrimination (CFD)** triggers at a fixed fraction of pulse height rather than fixed threshold — cancelling first-order time walk at the cost of needing the pulse peak (added delay). **Time-over-threshold (ToT)** measures pulse width above threshold instead of peak time — amplitude encoded in the time domain, used in pixel detectors (Timepix-class) where per-pixel TDC resources are limited; monotonic but nonlinear, requiring calibration (Level B practice; [D41-B34], [D41-B37]).

**(iv) Coincidence resolution.** When two detectors must fire within Δt, accidentals run at R_acc = R₁R₂·2Δt (§4.12); the coincidence timing resolution is the convolution of the two jitter distributions — σ_coinc ≈ √(σ₁² + σ₂²) for independent Gaussians. Tightening Δt cuts accidentals but loses true coincidences if the window is narrower than the timing spread — a trade between background rejection and signal acceptance set by calibration (§8.9) (Level A; [D41-B31], [D41-B37]).

**(v) Detector-specific timing mechanisms.** Each class has a characteristic limit: PMTs — transit-time spread and photoelectron statistics; SiPMs — single-photon jitter (~50–100 ps achievable, [D41-B28]) plus afterpulse tails; silicon — drift-time spread plus front-end bandwidth; gas detectors — drift-velocity variations and diffusion; scintillators — decay constants and photon statistics; bolometers — thermal time constants (ms–s, slowest class). Timing resolution is a *convolution of transport, statistics, and electronics* — which is why timing calibration (§8.16) uses dedicated references (pulsers, laser injection, known-physics coincidences) rather than datasheet values (Level B; [D41-B26], [D41-B29], [D41-B34]).

## 7.7 Pileup and event overlap: when events are not separate

At high rate or high occupancy, the assumption that each recorded pulse corresponds to one physical event fails. Pileup is the umbrella for all overlap phenomena:

**(i) Temporal pileup (deadtime and coincidence overlap).** Two events arrive within the detector's resolving time — the second is lost (deadtime, §3.3) or merged into a distorted single pulse. The paralyzable/non-paralyzable models of §4.11 quantify rate loss; the mechanism-level addition is that *merged* pulses are worse than lost ones — wrong amplitudes and wrong times, corrupting not just the count but the *spectrum* (pileup and sum peaks in γ spectroscopy are the classic signature). Mitigation hierarchy: faster shaping (shorter pulses, worse noise), higher bandwidth, and trigger/DAQ rejection or flagging of overlaps (Level A statistics; Level B practice; [D41-B34], [D41-B37]).

**(ii) Spatial pileup (occupancy).** In tracking detectors and imaging, multiple particles traverse the same or adjacent channels within one readout frame — hits cannot be unambiguously assigned to tracks ("ghost" tracks, vertex ambiguity). Occupancy = channel granularity × flux × integration time; mitigation is finer segmentation, faster readout (shorter integration), and timing information (4D tracking — adding the time coordinate to separate simultaneous hits) (Level B; [D41-B33], [D41-B34], [D41-B37]).

**(iii) Event pileup in collider physics.** At hadron colliders the relevant pileup is *per bunch crossing*: the number of simultaneous interactions (⟨μ⟩ ~ 2–6 at LHC Run 2, higher at HL-LHC) superimposes tracks and deposits in one readout — μ interactions produce μ× the hits, and reconstruction must assign each to the correct vertex, a combinatorial problem scaling steeply with μ. Mitigations: finer granularity, timing detectors (4D tracking), pileup subtraction, and detector design itself (higher granularity innermost) (Level B; [D41-B33], [D41-B37]).

**(iv) The statistical framework connection.** Pileup is where Part 4's stochastic machinery (§4.11–4.12) meets detector physics: the arrival process (Poisson for uncorrelated beams) sets the pileup distribution; the resolving time sets which overlaps merge; reconstruction sets which merged events are recoverable. The honest treatment is probabilistic — pileup is not a binary failure but a *degradation of the response function* (§6.4), an occupancy-dependent smearing included in the detector model and validated against data (Level B; [D41-B52], [D41-B54]).

## 7.8 Beam–matter interactions: activation, radiation damage, and annealing

The detector is not a passive observer — it is itself a material subject to the beam and environment it measures. The cumulative damage mechanisms:

**(i) Ionization damage (TID).** Total ionizing dose — energy deposited by ionizing radiation — creates charge trapping in oxides and interface states in semiconductors, shifting thresholds, raising leakage current, and degrading gain. The metric is dose in Gy(Si); damage is cumulative and largely irreversible at room temperature. TID dominates electronics in space, medical, and collider environments (Level A mechanism; Level B dose-response; [D41-B34]).

**(ii) Displacement damage (NIEL).** Non-ionizing energy loss — energy transferred to lattice atoms creating displacements (Frenkel pairs, defect clusters) — is the dominant damage mechanism for *tracking* detectors. The metric is **NIEL** (MeV·cm²/g class), dominated by hadrons at collider energies. The chain — beam hadron → lattice defect → trapping center (§7.2(iii)) → reduced charge collection → worse resolution — is the central damage story of silicon tracking. Damage curves are material- and particle-dependent; SRIM [D41-B75] covers the stopping-power/range side, and dedicated NIEL compilations (NIST/ASTM-class) are flagged for the Part-15 bibliography (Level B mechanism; Level B/C values) (Level B/C for specific values).

**(iii) Activation.** Materials become radioactive when beam particles induce nuclear reactions — (n,γ), (p,n), spallation — creating long-lived isotopes in the detector and surroundings. Activation is both a *damage* mechanism (activated material becomes a self-background, §7.5(vi)) and a *safety* concern (§8.18, D40 boundary): beam exposure → transmutation → radioactive decay → background counts persisting after beam-off, decaying with isotope half-lives. This is why collider detectors require cool-down periods and low-activation materials (Level B; [D41-B29], [D41-B31]).

**(iv) Annealing.** Some damage is reversible: heating (or room-temperature storage) lets defects migrate and annihilate — beneficial annealing restores performance, while isothermal annealing can *worsen* it (defect complexes electrically worse than the original damage). Kinetics are material-specific — silicon shows documented *reverse annealing* (initial degradation, then recovery) — so lifetime management includes *scheduled annealing* as maintenance, an empirical calibration problem (§8.4), not a theoretical one (Level B/C; [D41-B34], [D41-B33]).

**(v) The damage–performance coupling.** Radiation damage does not just degrade — it *changes the response function* (§6.4): more leakage → more noise; more trapping → lower collection → worse resolution; more defects → longer shaping needed → more pileup (§7.7). Calibration constants (gain, resolution, efficiency) drift with integrated dose — which is why collider experiments track *integrated luminosity* as the damage proxy and why calibration (§8.4) runs continuously through the run, not once at commissioning (Level B; [D41-B52], [D41-B54]).

## 7.9 Cryogenic phenomena: superconductivity, quench, and He-II

Modern precision detectors — HPGe, bolometers, TES, SNSPD, SQUIDs — operate at cryogenic temperatures where the physics itself changes:

**(i) The superconducting transition.** Below T_c a material enters the superconducting state: zero DC resistance, Meissner flux expulsion, and an excitation gap. Detector-relevant consequences: (a) **TES** — a superconducting film biased in the transition acts as an ultra-sensitive thermometer, a tiny energy deposition sharply changing its resistance (eV-scale resolution, Irwin [D41-B26]); (b) **SNSPD** — a nanowire biased near critical current is switched normal by one absorbed photon, giving a voltage pulse with ~ps timing (Gol'tsman [D41-B27], Natarajan [D41-B28]); (c) **SQUID readout** — the lowest-noise magnetic flux sensor available, used to read out TES and other cryogenic sensors (Level A physics; Level B parameters; [D41-B26–B28]).

**(ii) Critical current and quench dynamics.** Superconductors carry lossless current only below a critical I_c(T, B, geometry); exceeding it drives the material normal — a **quench**. In magnets this is catastrophic: stored energy ½LI² dissipates suddenly as heat, potentially destroying the magnet unless protected. Quench dynamics — normal-zone propagation, hot-spot temperature, detection time — are the subject of magnet protection (§8.13); the operating point must keep margin below I_c, T_c, and critical field (Level A mechanism; Level B engineering; [D41-B26]).

**(iii) Superfluid helium properties.** He-4 below 2.17 K (λ-point) becomes superfluid — a two-fluid mixture of viscous normal and inviscid superfluid components. Detector-relevant consequences: (a) **ultra-high thermal conductivity** — orders of magnitude better than copper, enabling dilution-refrigerator millikelvin stages (§5.12) and cooling large detector volumes; (b) **zero viscosity** — the superfluid film creeps over every surface, useful for filling cryostats but able to short thermal gradients; (c) **Kapitza resistance** — the solid–liquid boundary resistance that often *limits* heat flow (§5.12, §8.13); (d) the **λ-transition**'s sharp specific-heat anomaly serves as a thermometric fixed point for cryogenic calibration (Level A; Level B parameters; [D41-B41]).

**(iv) The cryogenic detector paradigm.** At cryogenic temperatures the *signal itself* changes character — charge pulses (semiconductors) → temperature pulses (bolometers, TES) → resistance switches (SNSPD) → flux changes (SQUID). Each mechanism trades speed for sensitivity: bolometers slow (ms–s) but ultra-sensitive; SNSPDs fast (ps) but need ~1–4 K; TESs intermediate. The cryogenic detector is a different *kind* of measurement — calorimetric rather than electronic — with its own noise mechanisms (phonon noise, thermal fluctuation noise) and calibration challenges (§8.13, §10.3) (Level B; [D41-B26], [D41-B27], [D41-B28]).

## 7.10 Vacuum phenomena: outgassing, permeation, virtual leaks, and bake-out

The detector's environment is itself a physical system — the vacuum — whose quality determines whether the detector can operate at all. Part 5 §5.11 cataloged the equations (mean free path, conductance, pumping balance); this section states the *phenomena* that determine vacuum quality:

**(i) Outgassing.** All materials release adsorbed and absorbed gas under vacuum and heat — the dominant gas load in any vacuum system. Physisorbed molecules (weakly bound) desorb at moderate T; chemisorbed ones need higher T or are effectively permanent. Outgassing rates are approximately Arrhenius in 1/T — *why bake-out works*: heating to ~150–400 °C for hours accelerates desorption by orders of magnitude, then the rate drops as the near-surface reservoir depletes. Gas composition matters: H₂ (metals), H₂O (polymers/ceramics), CO/CO₂ (organics), hydrocarbons — each with different pumping characteristics and damage mechanisms (hydrocarbons crack on hot filaments; water poisons photocathodes) (Level A mechanism; Level B rates — material-specific, must be measured per component; [D41-B29], [D41-B31]).

**(ii) Permeation.** Gas diffuses *through* bulk material — not through leaks but through the material itself: molecular diffusion through polymers (O₂, H₂O through elastomers), through metals at elevated T (hydrogen through iron/steel — a classic vacuum problem), through ceramic/metal seals. Permeation is insidious — no leak to find, just a steady gas load scaling with area and temperature. Mitigation: barrier materials (metal seals), reduced area, lower T, getter materials (Level B; [D41-B29], [D41-B31]).

**(iii) Virtual leaks.** A trapped gas volume inside the system — a blind hole, unvented weld pocket, void in a screw — releases gas slowly through a restricted path, mimicking a leak but with characteristic temperature dependence (release increases when the trapped volume is heated). Found by *temperature-cycled* leak detection: heat the suspect region and watch pressure rise. They pass standard leak checks at room temperature — among the most frustrating vacuum faults (Level B; [D41-B29], [D41-B31]).

**(iv) Bake-out physics.** The standard cure is controlled heating: desorption rate ∝ exp(−E_des/k_BT) with E_des ~ 0.5–2 eV → each ~50 °C increase roughly doubles-to-quadruples the rate; the bake must deplete the near-surface reservoir (hours typical) without exceeding component limits (O-rings, cables, electronics). Post-bake the system must stay clean — warm-up re-exposes surfaces to residual gas. Bake-out is a coupled thermal-vacuum process, not "turn on the heater" (Level A mechanism; Level B practice; [D41-B41], [D41-B29]).

**(v) The vacuum–detector coupling.** Vacuum quality directly affects performance: (a) **gas multiplication** needs a controlled fill (proportional counters, drift chambers at specific pressures — too high → discharges, too low → no multiplication); (b) **PMTs and electron sources** need hard vacuum (<10⁻⁶ torr class) against ion feedback and filament poisoning; (c) **cryogenic detectors** need vacuum for thermal insulation and to prevent gas conduction/condensation; (d) **surface physics** — adsorbed layers change work functions, QE, and contact resistance — means even "clean" vacuum has surface chemistry affecting the detector. The vacuum system is part of the detector's active environment; its parameters (pressure, composition, temperature) are calibration-relevant (Level B; [D41-B29], [D41-B31], [D41-B41]).

**Figure 8.2** (described): vacuum pressure regimes and their detector consequences — a logarithmic pressure axis from atmosphere (10⁵ Pa) to extreme UHV (10⁻¹⁰ Pa), annotated with the dominant phenomena in each decade: viscous flow and convection at high pressure; transitional flow; molecular flow below ~10⁻¹ Pa where mean free path exceeds chamber dimensions; the outgassing-dominated regime where pressure is set by desorption rate ÷ pumping speed (§5.11); and the surface-science regime below 10⁻⁷ Pa where monolayer formation times become relevant. Overlaid: detector classes and their vacuum requirements (gas detectors at ~10²–10⁵ Pa controlled fill; PMTs <10⁻⁴ Pa; HPGe and colliders <10⁻⁷–10⁻¹⁰ Pa; SNSPD/TES cryostats <10⁻⁵ Pa to prevent condensation). See §7.10.

**Part-7 closing statement.** With §7.10, Part 7 is complete: the detector has been treated as a physical system from interaction to readout — energy deposition via the interaction triad and its alternatives (§7.1), charge transport through drift/diffusion/trapping/multiplication (§7.2), signal formation via induction and pulse shaping (§7.3), the optical detection chain (§7.4), the noise mechanisms competing with the signal (§7.5), the timing information in the pulse edges (§7.6), the overlap failures under load (§7.7), the beam-induced damage and its annealing (§7.8), the cryogenic operating regime (§7.9), and the vacuum boundary conditions (§7.10). These are the *phenomena*; Part 8 now turns to the *practice* — how these phenomena are harnessed, calibrated, and maintained in real experiments.

---

# SESSION CONTINUITY RECORD — Installment 08

```
DOCUMENT:    PHYS-D41 Experimental Physics — Installment 08
STATUS:      COMPLETE (this file)
CUMULATIVE PROSE WORDS: 57,955 (50,216 through Inst-07 + this
                installment; wc -w count recorded in
                00_metadata.json)

SECTIONS COVERED THIS INSTALLMENT:
  Part 7 §7.1  Interaction mechanisms (photon triad: photoelectric/
              Compton/pair production with regime boundaries and
              Compton-edge calibration feature; ionization/W-value/
              Fano factor; scintillation with Birks quenching [D41-B79];
              Cherenkov radiation with Frank–Tamm yield ~490 sin²θ
              photons/cm in 400–700 nm; transition radiation γ-scaling;
              bremsstrahlung/δ-rays; Worked Example 8.1 Cherenkov
              threshold/angle/yield in water n=1.33 → T_thresh≈0.264 MeV,
              θ_max≈41.2°, yield≈210 ph/cm; cross-section theory → D22/D23)
  Part 7 §7.2  Charge transport (drift v_d=μE with velocity saturation;
              diffusion σ_x=√(2Dt) and Einstein relation; trapping with
              μτ/Hecht equation [D41-B77]; recombination vs trapping
              distinction; multiplication M=e^{αd}/Townsend with
              excess noise [D41-B71]; space-charge collective effects;
              transport as convolution of deposition with Green's function)
  Part 7 §7.3  Signal formation (Shockley–Ramo theorem [D41-B78];
              weighting potential as design object for segmented
              detectors; current vs charge pulse and front-end fork;
              ballistic deficit, rise-time spread, trapping tails;
              generalization to gas/scintillator/bolometer classes)
  Part 7 §7.4  Photon detection chain (light production/transport with
              collection efficiency ~20–50%; wavelength shifting;
              photocathode QE ~20–25% bialkali; PMT dynode gain δⁿ
              ~10⁶–10⁸ vs SiPM Geiger cells with dark counts/crosstalk/
              afterpulsing [D41-B27, B28]; APD intermediate [D41-B71];
              inline worked check single-photoelectron PMT charge
              0.168 pC on 50 Ω; cumulative efficiency chain; Figure 8.1
              described)
  Part 7 §7.5  Noise mechanisms (leakage shot noise 2qI_leak with
              ~7–10 K doubling temperature; microphonics; 1/f in
              materials/electronics; pickup/EMI; photodetector-specific
              noise — PMT thermionic/ion feedback/afterpulsing, SiPM
              dark counts/crosstalk/afterpulsing; radiation backgrounds
              as physical noise; quantum noise floor → §10.1)
  Part 7 §7.6  Timing phenomena (time walk from fixed-threshold
              leading-edge discrimination; jitter = electronic +
              intrinsic components; CFD and ToT mitigation; coincidence
              resolution σ_coinc=√(σ₁²+σ₂²); detector-class timing
              limits — PMT TTS, SiPM ~50–100 ps, Si drift spread,
              bolometer ms–s)
  Part 7 §7.7  Pileup/event overlap (temporal pileup with merged-pulse
              corruption beyond deadtime; spatial pileup/occupancy;
              collider event pileup ⟨μ⟩~2–6 LHC Run 2; statistical
              framework connection to §4.11–4.12; pileup as response-
              function degradation)
  Part 7 §7.8  Beam–matter interactions (TID ionization damage;
              displacement damage/NIEL as dominant tracking-detector
              mechanism; activation as self-background + safety;
              annealing kinetics including reverse-annealing in Si;
              damage–performance coupling → ongoing calibration;
              NIEL values flagged Level B/C pending Part-15 databases)
  Part 7 §7.9  Cryogenic phenomena (superconducting transition/TES/
              SNSPD/SQUID readout [D41-B26, B27, B28]; critical current
              and quench dynamics → §8.13 protection; He-II two-fluid
              properties, Kapitza resistance, λ-point thermometry;
              cryogenic detector paradigm — calorimetric vs electronic)
  Part 7 §7.10 Vacuum phenomena (outgassing with Arrhenius T-dependence
              and bake-out rationale; permeation through bulk materials;
              virtual leaks with temperature-cycled detection;
              bake-out physics E_des~0.5–2 eV; vacuum–detector coupling —
              gas fill requirements, PMT vacuum, cryostat vacuum,
              surface chemistry; Figure 8.2 described — pressure
              regimes vs detector classes)

PART 7 STATUS: COMPLETE (§§7.1–7.10 all treated).

WORKED EXAMPLES ADDED: 8.1 Cherenkov threshold and angle in water
  (n=1.33 → γ_thresh≈1.517, T_thresh≈0.264 MeV electron, θ_max≈41.2°,
  yield≈210 photons/cm at θ≈41° before collection efficiency).
  Inline: §7.4 single-photoelectron PMT charge check (QE=0.20, δ=4,
  n=10 → G≈1.05e6, Q≈0.168 pC, ~3.4 mV·μs on 50 Ω; NaI 1 MeV
  N_pe≈4e3 → σ_stat≈1.6% floor vs real ~6%).

FIGURES: Figure 8.1 described — photon detection chain cascade with
  per-stage efficiency factors and degradation mechanisms (§7.4).
  Figure 8.2 described — vacuum pressure regimes vs detector classes
  on logarithmic pressure axis (§7.10).

IMPORTANT EQUATIONS/FRAMEWORKS ADDED (mechanism-level, no new Part-5
  catalog entries — equations referenced to existing catalog):
  Frank–Tamm d²N/dx dλ = 2πα sin²θ_c/λ² (~490 sin²θ ph/cm in
  400–700 nm); Cherenkov threshold γ = 1/√(1−1/n²); Shockley–Ramo
  i_i = q·v·E_w,i; drift v_d=μE, diffusion σ_x=√(2Dt), Einstein
  D=μk_BT/q; Hecht Q(d)/Q₀ (ref §5.4); M=e^{αd} (ref §5.5); PMT
  G=δⁿ; SiPM single-avalanche quantization; coincidence
  σ=√(σ₁²+σ₂²) (ref §4.12); NIEL as damage metric; Arrhenius
  desorption for outgassing.

IMPORTANT CONCEPTS ESTABLISHED: interaction triad regime map as
  detector-signature determinant; W-value/Fano factor as
  proportionality and resolution floor; Birks quenching as PSD
  basis; Cherenkov as threshold-gated prompt directional light;
  transport as deposition×Green's-function convolution; weighting
  potential/ballistic deficit as position-dependent response;
  photocathode QE/dynode gain/SiPM Geiger quantization as chain
  links; leakage/microphonic/1/f/pickup/photodetector/radiation/
  quantum noise taxonomy; time walk vs jitter decomposition and
  CFD/ToT mitigation; pileup as occupancy-dependent response
  degradation; TID vs NIEL vs activation damage taxonomy;
  annealing as scheduled maintenance; superconducting transition/
  quench/He-II as cryogenic operating regime; outgassing/
  permeation/virtual-leak/bake-out as vacuum-quality determinants.

CROSS-REFERENCES CREATED: D04 (metrology of radiation sources);
  D11 (electromagnetism — Cherenkov/transition radiation formalism);
  D13 (electronics — front-end, microphonics, EMI); D15 (quantum-
  limited noise, SQL, squeezing — §10.1); D20/D25 (quantum
  measurement foundations); D22/D23 (cross-section theory, QED,
  nuclear physics — §7.1 boundary); D26 (optics/photonics —
  Cherenkov/transition-radiation spectral detail, wavelength
  shifting); D40 (radiation safety — activation §8.18 boundary);
  D42 (simulation — damage modeling, response functions);
  D44 (cryogenic detector practice — TES/SQUID/SNSPD detail,
  superconducting materials); D45 (accelerator instrumentation —
  beam monitors, activation in accelerator components); Part 8
  (§8.2 commissioning, §8.3 uncertainty, §8.4 calibration chains,
  §8.9 photon detector practice, §8.13 cryogenics practice,
  §8.14 vacuum practice, §8.16 statistical practice, §8.18
  radioactive materials); Part 10 (§10.1 quantum-limited, §10.3
  SNSPD/TES physics, §10.7 radiation damage engineering, §10.8
  precision timing, §10.12 low-background techniques).

UNRESOLVED RESEARCH QUESTIONS / CITATION GAPS (carried forward +
  new): B24 (Lutz 1988) still flagged-not-cited — do not cite;
  NIEL damage-curve values quoted as Level B/C class-level —
  specific NIST/ASTM displacement-damage compilations and per-
  material damage parameters need bibliography keys at Part-15
  stage; SRIM [D41-B75] cited for stopping-power/range side only
  — its damage-energy partition is approximate for NIEL; outgassing
  rates and permeation coefficients are material-specific and
  quoted as Level B typical-class — per-material ASTM E595-class
  measurements not yet in bibliography; annealing kinetics
  (reverse-annealing in Si) described at Level B/C — specific
  papers (e.g., RD50 collaboration results) not cited; superfluid
  helium properties summarized from general knowledge +
  [D41-B41] — dedicated cryogenics texts (e.g., Lounasmaa) not
  in bibliography; SNSPD/TES device parameters (efficiency,
  jitter, T_c values) quoted as Level B typical-class from reviews
  [D41-B26–B28] — verify against latest device literature at
  Part-15; Cherenkov yield ~490 sin²θ ph/cm is an order-of-
  magnitude band-integrated estimate (Level B) — verify
  Frank–Tamm normalization at Part-15; all Part-7 phenomenon
  descriptions are mechanism-level — detector-specific practice
  deferred to Part 8 as planned.

KNOWN ERRORS REQUIRING REVIEW: none flagged; arithmetic double-
  checked (Cherenkov: n=1.33, n²=1.7689, 1−1/n²=0.4347, √=0.6593,
  γ=1/0.6593≈1.517, T=(0.517)(0.511)=0.264 MeV; cosθ_max=1/1.33
  =0.752, θ=41.2°; sin²41.2°≈0.434, yield 490×0.434≈213 ph/cm
  quoted as ≈210; PMT: 4¹⁰=1,048,576≈1.05e6, Q=1.602e-19×1.05e6
  =1.68e-13 C=0.168 pC; NaI N_pe=1e6 eV×4e4 ph/MeV×0.1=4e3,
  1/√4000≈1.58%≈1.6%).

EXACT NEXT GENERATION TASK: Write PHYS-D41-Inst-09.md covering
  Part 8 Experimental Foundations & Measurement, Part A §§8.1–8.9
  per TOC §Part 8 (8.1 experiment lifecycle; 8.2 design principles
  — controls/randomization/blinding/preregistration/power;
  8.3 uncertainty evaluation in practice — GUM budget, MC
  propagation, correlations, coverage; 8.4 calibration chains and
  traceability — SI realization → D04, primary vs secondary
  standards, round-robins, CIPM MRA key comparisons; 8.5
  NIST/PTB/BIPM roles, NMIs, calibration certificates,
  proficiency testing; 8.6 reference materials and sources —
  NIST SRMs, radioactive calibration sources, γ-ray standards;
  8.7 radioactive source physics — activity, half-life,
  branching ratios, encapsulation, source strength metrology;
  8.8 charged-particle detector practice — Si detectors, HPGe,
  gas detectors, calorimeters construction/biasing/readout;
  8.9 photon detector practice — scintillator assemblies,
  PMT/SiPM biasing, light collection, energy calibration
  photopeaks/Compton edge). Estimated ~4,500 words per original
  allocation (Part 8 spans two installments — Inst-10 will cover
  §§8.10–8.18). Keep cross-references tight to Part 7 phenomena
  just completed; Part 8 is where the phenomena become practice.
  Include ≥1 worked example with real numbers/unit checks and
  ≥1 figure description per series convention. Keep B24
  uncited; keep named-but-uncited list current (GEANT4-class,
  FAIR, CIPM-K papers, LHCb/Belle docs + new Part-7 additions:
  NIST/ASTM NIEL databases, per-material outgassing/permeation
  standards, RD50 annealing papers, Lounasmaa cryogenics text);
  update TOC_AND_ALLOCATION.md ACTUAL MAPPING note (Inst-08 =
  Part 7 COMPLETE).
```

---

*End of Installment 08. Part 7 COMPLETE. Cumulative treatise prose recorded in 00_metadata.json.*
