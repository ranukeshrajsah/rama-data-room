---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D41
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 41
domain_title: Experimental Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "8,678 (this installment; cumulative 23,557 in continuity record)"
completion_status: "IN PROGRESS — Installment 3 (of 11 planned; see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, calculus, elementary probability;"
---
# PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D41
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          41
DOMAIN TITLE:           Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      8,678 (this installment; cumulative 23,557 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (of 11 planned; see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, calculus, elementary probability;
                        metrology fundamentals (D04); statistics literacy (developed in Part 4)
PRIMARY SUBJECTS:       Measurement theory, detectors, sources and beams, cryogenics,
                        vacuum, signal processing, statistics of experiments, metrology
RELATED DOMAINS:        PHYS-D04, PHYS-D05, PHYS-D06, PHYS-D07, PHYS-D09, PHYS-D11,
                        PHYS-D12, PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20,
                        PHYS-D21, PHYS-D22, PHYS-D23, PHYS-D24, PHYS-D25, PHYS-D26,
                        PHYS-D27, PHYS-D29, PHYS-D31, PHYS-D36, PHYS-D40, PHYS-D42,
                        PHYS-D43, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Probability theory, Fourier analysis, linear algebra,
                        error propagation (all developed in Part 4)
EXPERIMENTAL REQUIREMENTS: This is the experimental-methods treatise; domain
                        experiments are cited, not re-performed
PRIMARY SOURCES:        Bacon Novum Organum (1620); Boyle Sceptical Chymist (1661/1666);
                        Hooke Micrographia (1665); Galileo Discorsi (1638);
                        Newton Opticks (1704); Cavendish Phil. Trans. 88 (1798);
                        Joule Phil. Trans. 140 (1850); Michelson (1881);
                        Michelson & Morley Am. J. Sci. 34 (1887);
                        Becquerel CR 122 (1896); Rutherford Phil. Mag. 21 (1911);
                        Wilson Phil. Mag. 22 (1911); Geiger & Marsden Proc. Roy.
                        Soc. A 82 (1909); Geiger Ann. Phys. 24 (1908);
                        Millikan Phys. Rev. 2 (1913); Compton Phys. Rev. 21 (1923);
                        Cockcroft & Walton Proc. Roy. Soc. A 136 (1932);
                        Van de Graaff Phys. Rev. 38 (1931);
                        Lawrence & Livingston Phys. Rev. 40 (1932);
                        Frisch & Petry Nature 133 (1934);
                        Glaser Phys. Rev. 87/91 (1952/53);
                        Conversi et al. Phys. Rev. 95 (1954); Nygren LBL-11369 (1974);
                        Boyle & Smith BSTJ 49 (1970); Irwin Appl. Phys. Lett. 66 (1995);
                        Gol'tsman et al. Appl. Phys. Lett. 79 (2001);
                        Natarajan et al. Supercond. Sci. Technol. 25 (2012)
SECONDARY SOURCES:      Knoll Radiation Detection; Leo Techniques for Nuclear and
                        Particle Physics; Grupen & Shwartz Particle Detectors;
                        Taylor Error Analysis; Bevington & Robinson; JCGM GUM 100:2008;
                        JCGM VIM 200:2012; BIPM SI Brochure; NIST TN 1297;
                        Daston & Galison Objectivity; Galison Image and Logic;
                        Gooding/Pinch/Schaffer The Uses of Experiment
KNOWN LIMITATIONS:      Installments 4–11 pending; Part 4 §§4.9–4.14 incomplete
                        (noise theory, linear algebra, Poisson counting,
                        stochastic DAQ, rare-event statistics, Monte Carlo);
                        Parts 5–15 incomplete; silicon-microstrip primary source
                        pagination unverified (B24 flagged — not cited)
NEXT INSTALLMENT:       PHYS-D41-Inst-04.md (Part 4 §§4.9–4.14 remainder +
                        Part 5 §5.1 onward)
```

**Installment:** 03 · **Parts covered:** Part 3 §§3.7–3.11 (Concepts Part B: detector physics, beam, cryogenic/vacuum, terminology tables, misconceptions); Part 4 §§4.1–4.8 (Mathematical Foundations Part A: probability, estimation, error propagation, least squares, maximum likelihood, Bayesian inference, Fourier analysis, DSP) · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. Mathematical statements are derivations from the cited frameworks (Level A where standard; the Cramér–Rao bound, Wilks' theorem, and Nyquist criterion are Level A results); numerical examples are worked with stated assumptions and flagged where parameters are typical rather than single-source measured values. The silicon-microstrip primary source [D41-B24] remains deliberately uncited — pagination unverified.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (continued, Part B)

## 3.7 Detector physics concepts: charge collection, depletion, gain, multiplication, quenching, afterpulsing, crosstalk

Part 3 Part A established the *performance* vocabulary (efficiency, resolution, deadtime). Part B supplies the *internal* vocabulary — the physics mechanisms inside the detector that produce those performance figures. These concepts are the interface between detector phenomenology (§7) and detector equations (§5).

**Charge collection.** When a particle deposits energy in a detector medium, the primary interaction creates ionization — electron–ion pairs in gases, electron–hole pairs in semiconductors, or excited states in scintillators. The *collected charge* Q_col is the fraction of the created charge that reaches the readout electrode:

Q_col = η_coll · Q_created,

where η_coll is the *collection efficiency*, set by the electric field strength, the drift length, carrier mobility, and *trapping* (capture of carriers at defects or impurities before they reach the electrode). Incomplete charge collection is a leading systematic in semiconductor detectors — trapped charge produces *ballistic deficit* (a pulse-height dependence on shaping time) and degraded energy resolution (Level B; see Spieler [D41-B34] and Green [D41-B36]). The operational definition matters: collection efficiency is defined *relative to a reference field or shaping condition*, so two measurements of "charge" at different shaping times can disagree at the percent level without either being wrong.

**Depletion region.** In a reverse-biased p–n junction (the basis of every silicon detector), the applied voltage sweeps mobile carriers out of a region around the junction, leaving fixed space charge and a high-field zone called the *depletion region*. Only charge created inside the depletion region is efficiently collected — charge created in the undepleted bulk diffuses slowly and is mostly lost. The depletion width grows as W ∝ √(V_bias + V_bi)/√(N_dopant): doubling the bias does not double the thickness. Operating a silicon detector *above* full depletion — where the depletion region spans the entire bulk — is the standard recipe; below full depletion, the undetected fraction of events becomes a dominant efficiency loss. The full quantitative treatment (depletion-width equation, leakage current, trapping) is deferred to Part 5 §5.4.

**Gain and multiplication.** *Gain* G is the ratio of output charge (or signal) to the charge created by the primary interaction: G = Q_out/Q_in. Gain arises by distinct mechanisms in each detector class:

- *Gas multiplication* (Townsend avalanche): a primary electron accelerates in the field, gaining enough energy between collisions to create secondary electron–ion pairs; the chain produces M electrons per primary. M = exp(αd) in the simple uniform-field approximation (Level A as a model; α is the first Townsend coefficient). Geiger counters operate at M ~ 10⁸–10¹⁰ per event, proportional counters at M ~ 10²–10⁴.
- *Photomultiplier dynode chain*: each photoelectron liberates several secondary electrons per dynode; with n dynodes of gain g each, G ≈ gⁿ (~10⁶–10⁸ typical).
- *SiPM Geiger-mode avalanche*: each pixel is a reverse-biased micro-junction operated above breakdown; a single photon triggers a self-sustaining avalanche quenched by a series resistor, producing a fixed charge per fired pixel. Array output is therefore *digital* — the signal is the *number of fired pixels*, not a proportional amplitude.
- *Semiconductor internal gain* (APDs, LGADs): moderate avalanche multiplication M ~ 10–10³ with an *excess noise factor* F that degrades resolution relative to the √G statistical limit.

**Excess noise and multiplication statistics.** Avalanche multiplication is intrinsically noisy: the number of secondaries per primary is a random variable, so the gain itself fluctuates. The *excess noise factor* F ≥ 1 multiplies the shot-noise variance: σ²_Q = F·G·Q_in·e (in appropriate units). PMTs achieve F ≈ 1.1–1.4 at the first dynode (small); APDs achieve F ≈ 2–10 (Level B; Knoll [D41-B29]). This is why single-photon counting with linear-mode APDs is hard while Geiger-mode SiPMs sidestep the problem by making the output discrete.

**Quenching.** Two distinct mechanisms share the name. (a) *Scintillator quenching*: densely ionizing particles (protons, α) produce less light per unit energy than electrons or gammas, because quenching centers deactivate excited states along dense tracks — described phenomenologically by Birks' law (Part 5 §5.6). Quenching means scintillator response is *species-dependent*: a proton depositing 1 MeV produces fewer photons than an electron depositing 1 MeV, so the "energy scale" must be defined per particle type. (b) *Discharge quenching* in gas counters: after an avalanche, positive ions drift slowly toward the cathode; in Geiger mode they liberate electrons at the cathode that would retrigger the discharge continuously. Organic quench gases (e.g., alcohols, halogens) absorb the energy and terminate the discharge within ~μs–ms, at the cost of gradual chemical decomposition and finite tube lifetime.

**Afterpulsing.** A delayed secondary pulse appearing after the main signal. Mechanisms: in PMTs, ions (mostly residual gas) drift back to the photocathode and liberate delayed photoelectrons, producing pulses ~100 ns–10 μs after the main pulse; in SiPMs, trapped charge or afterpulsing avalanches produce correlated pulses within ~ns–μs. Afterpulsing inflates apparent counting rates and can mimic a second event — it is a *correlated noise* source that violates the Poisson assumption of independent arrivals (§4.11, §4.12) and must be characterized in precision photon-counting experiments (Level B; Knoll [D41-B29], Natarajan et al. [D41-B28]).

**Crosstalk.** Unintended signal transfer between channels. In detector arrays it has three forms: *electrical* (shared ground impedance, capacitive coupling on readout lines), *optical* (scintillation photons or avalanche light propagating to neighboring SiPM pixels or channels), and *physical* (a single particle depositing energy in two adjacent strips/pixels — a true geometric overlap, not an electronic fault). Crosstalk couples the noise and the signal of neighboring channels, complicating the assumption that channels are independent — a prerequisite for the covariance treatment of §4.3 and §4.10. SiPM optical crosstalk is a known limitation (~1–10% per neighbor, Level B) and is actively engineered down by trench isolation and wavelength-shifting coatings.

The design trade-off these concepts encode: *gain buys signal size but costs noise and correlations*; *depletion buys charge collection but costs capacitance and leakage current*; *quenching buys stability but costs light yield and lifetime*. Detector engineering is largely the art of navigating these coupled trade-offs.

## 3.8 Beam concepts: phase space, emittance, acceptance, brightness, dispersion, chromaticity

Beams — of charged particles, photons, or neutral atoms — are described not by a single trajectory but by a *distribution* of trajectories, and the natural language is phase space.

**Phase space.** For motion in one transverse plane, the state of a particle is a point (x, p_x) in the two-dimensional phase plane; for a full beam it is a six-dimensional point (x, p_x, y, p_y, z, p_z − p_z0). A beam is an ensemble occupying a region of this space. *Liouville's theorem* (Level A; Hamiltonian mechanics, D02) states that Hamiltonian transport preserves phase-space density — beams can be squeezed in x only at the expense of spreading in p_x. This conservation law is the deep reason emittance, once created, cannot be reduced by ideal focusing: it can only be *exchanged* between planes and between position and angle.

**Emittance.** The *geometric emittance* ε is the area (or rms-equivalent) of the beam's occupied region in phase space, conventionally quoted as an rms value ε_rms = √(⟨x²⟩⟨p_x²⟩ − ⟨x p_x⟩²)/p_z in units of length·angle (mm·mrad) or normalized by the beam momentum. The *normalized emittance* ε_n = βγ·ε (β = v/c, γ = Lorentz factor) is invariant under acceleration — it is the quantity conserved through linacs and RF bunching, and the standard figure of merit for beam quality. Emittance has a *rms* convention and a *95%/99% containment* convention; the two differ by a factor that depends on the distribution shape (for a Gaussian, ~2 for 95% — Level B), which is why emittance values must always state their convention. A smaller emittance means a brighter, more focusable beam — the difference between a beam that can be squeezed to micrometers and one that cannot.

**Twiss parameters and beam size.** The beam envelope in a focusing lattice is described by the Twiss functions β(s), α(s), γ(s) (with α² + βγ = 1). The transverse beam size at position s is σ_x(s) = √(ε_x β_x(s)): the *same* emittance produces different spot sizes depending on the lattice optics. This is why "beam size" is a property of beam *and* lattice, not beam alone — a fact that generates the first misconception in §3.11.

**Acceptance** (beam sense). The *acceptance* of a beamline is the region of phase space that can be transported from entrance to exit without striking apertures — the analogue of detector acceptance (§3.3) but for the transport system. An ion source's acceptance, a beamline's momentum acceptance Δp/p, and a storage ring's dynamic aperture are all acceptance concepts. The term is a homonym: *detector acceptance* (§3.3) is a solid-angle fraction for event selection; *beam acceptance* is a phase-space region for transport. They are routinely confused in conversation.

**Dispersion and chromaticity.** Particles in a beam have a momentum spread Δp/p; off-momentum particles follow different trajectories. *Dispersion* D(s) = dx/d(δ) (x = position, δ = Δp/p) quantifies the position shift per unit momentum error — it is what limits momentum bite in a transport line and what must be corrected at interaction points (final-focus sextupoles correct chromatic aberration). *Chromaticity* ξ is the equivalent for focusing strength: the shift in betatron tune per unit momentum error. Both are first-order beam-optics quantities; the second-order and higher terms (geometric aberrations, synchro-betatron coupling) dominate at the intensity frontier — the domain of D45.

**Brightness.** Beam brightness B = I/(ε_x ε_y) (current divided by the product of normalized emittances, with units A/(mm·mrad)²) measures how much current is packed into how small a phase-space volume — the figure of merit for colliders, light sources, and any application needing high flux in a small spot. Photons are described by *étendue* G = A·Ω (geometric extent × solid angle), the optical analogue of emittance; Liouville's theorem applies equally, which is why you cannot focus sunlight below its étendue-limited brightness.

**Figure 3.1 — The beam phase-space ellipse.** A schematic of the (x, p_x) plane for a Gaussian beam. The beam distribution is an ellipse centered at the origin, with semi-axes determined by the rms emittance ε_rms and the Twiss β-function at the observation point: σ_x = √(εβ_x) horizontally, σ_p = √(ε/β_x) vertically (since βγα = α²+βγ=1 gives the conjugate relation). The ellipse *area* is π·ε (up to convention factors) — invariant under ideal transport; the ellipse *shape* rotates and breathes as the beam propagates through the lattice (α(s), β(s) vary with position). Off-momentum particles (Δp/p ≠ 0) ride parallel ellipses displaced horizontally by D(s)·δ — the dispersion offset. The figure encodes the three core ideas: emittance = area (invariant), β-function = shape/orientation (position-dependent), dispersion = momentum-dependent offset (lattice-dependent). Cross-references: beam equations catalogued in Part 5 §5.10; accelerator practice in Part 8 §8.12 and D45.

## 3.9 Cryogenic and vacuum concepts: mK, superfluid transition, outgassing, mean free path, molecular flow

Experimental physics operates at two environmental extremes: cryogenic temperatures (millikelvin to liquid-helium range) and ultra-high vacuum (UHV). Each has its own concept vocabulary.

**Cryogenic temperature scales.** The relevant regimes: 300 K (room temperature), 77 K (liquid nitrogen, cheap cryogen for pre-cooling and radiation shields), 4.2 K (liquid helium-4 boiling point at 1 atm; the workhorse of low-temperature physics), ~2.17 K (the *lambda point* — helium-4's superfluid transition), ~1 K and below (helium-3, dilution refrigerators), and ~10–100 mK (dilution-fridge base temperature, required for bolometers, TESs, and quantum devices where k_B T must be below the energy quantum being measured). The design rule of thumb: a detector's thermal noise energy ~k_B T must be compared to the signal quantum; for a 1 eV X-ray photon, T must be below ~10 K for the phonon background not to swamp the signal (Level C, order-of-magnitude).

**Superfluid transition.** Below 2.17 K, liquid helium-4 becomes a *superfluid*: a macroscopic quantum state with zero viscosity for the superfluid component, infinite thermal conductivity (heat transport by counterflow), and a quantized vortex lattice under rotation. For detectors, superfluid helium is valuable because it provides enormous cooling power with no moving parts — but it must be contained against the *fountain effect* (the superfluid creeps up walls and over barriers, a manifestation of zero viscosity). Helium-3 becomes superfluid only below ~2.5 mK (Level A; the two isotopes' transition temperatures differ by three orders of magnitude). *Superconductivity* — the analogous electronic transition — underlies TESs, SNSPDs, SQUIDs, and superconducting magnets; the *critical current* and *critical field* bound the usable operating region, and exceeding them triggers a *quench*: a rapid, violent transition back to the normal state that dumps stored magnetic energy as heat (Part 7 §7.9).

**Outgassing.** The slow release of gas from surfaces and bulk material into the vacuum — the dominant limitation on achievable pressure after pump-down. Sources: *desorption* of adsorbed monolayers (water, hydrocarbons) from surfaces, *diffusion* of dissolved gas (H₂, CO) from the bulk to the surface followed by desorption, and *permeation* (gas diffusing through the wall material itself, e.g., helium through glass or elastomers). The standard remedy is *bake-out*: heating the vessel to 100–450 °C for hours–days accelerates desorption and diffusion so the pumps can remove the gas; after cool-down, outgassing rates drop orders of magnitude but never reach zero — a well-baked stainless-steel UHV system still outgasses at ~10⁻¹²–10⁻¹³ Pa·m³·s⁻¹·cm⁻² (Level C; values depend strongly on material, bake history, and surface treatment). The *virtual leak* — a trapped gas pocket connected to the vacuum by a narrow capillary — is the classic troubleshooting problem: pressure drops normally but a species-specific partial pressure stays high, diagnosed with a residual gas analyzer (RGA).

**Mean free path.** The average distance a molecule travels between collisions, λ = 1/(nσ), where n is the gas number density and σ the collision cross-section (~10⁻¹⁹ m² for air at room temperature — Level C, order-of-magnitude). At atmospheric pressure λ ~ 68 nm; at 10⁻⁶ Pa (high vacuum) λ ~ 60 m; at 10⁻⁹ Pa (UHV) λ exceeds any laboratory apparatus. The ratio of λ to the apparatus size — the *Knudsen number* Kn = λ/L — defines three regimes: *viscous/continuum* (Kn ≪ 1, fluid mechanics applies), *transition* (Kn ~ 1), and *molecular flow* (Kn ≫ 1, molecules fly wall-to-wall without inter-molecular collisions). Most of experimental physics operates in molecular flow, where gas behavior is ballistic rather than hydrodynamic.

**Molecular flow and vacuum conductance.** In molecular flow, the *throughput* Q (gas quantity per unit time, Pa·m³/s) through a vacuum component of conductance C is Q = C·P_upstream, and the steady-state pressure is set by the balance Q = S·P, where S is the pumping speed. For an orifice of area A, the molecular-flow conductance is C = (1/4)⟨v⟩A, where ⟨v⟩ = √(8k_BT/πm) is the mean molecular speed — so lighter gases (H₂, He) have *higher* conductance and are harder to pump out than heavy gases (N₂, Ar). This species-dependent pumping is why UHV systems take days: the last water vapor and hydrogen take longest. The practical consequences: vacuum gauges must be *placed correctly* (a gauge far from the chamber reads a different pressure than the chamber), and conductance limits — not pump speed — often set the ultimate pressure at the experiment. Full vacuum practice (pumps, gauges, RGA, materials) is Part 8 §8.14.

## 3.10 Terminology distinction tables

The vocabulary of experimental physics has accumulated homonyms, near-synonyms, and technical distinctions that are routinely conflated in the literature and in conversation. The following tables fix the distinctions.

**Table 3.1 — Measurement-performance vocabulary.**

| Pair | Term A | Term B | Distinction |
|------|--------|--------|-------------|
| 1 | Accuracy | Precision | Closeness of mean result to truth (bias) vs. closeness of repeats to each other (variance). An instrument can be precise-but-inaccurate or accurate-but-imprecise. |
| 2 | Resolution | Sensitivity | Minimum distinguishable difference vs. minimum detectable change / slope of response. A detector can have fine resolution but poor sensitivity if noise is large, or vice versa. |
| 3 | Statistical uncertainty | Systematic uncertainty | Evaluated from repeated data (Type A, averages down with N) vs. evaluated from models/specifications/judgment (Type B, does not average down). The budget separates them because they propagate differently. |
| 4 | Deadtime | Throughput | Deadtime τ is the per-event insensitivity interval; throughput is the maximum sustainable event rate ~1/τ (non-paralyzable) or the peak of the paralyzable rate curve. Deadtime is the mechanism; throughput is the consequence. |
| 5 | Efficiency | Acceptance | Efficiency = fraction of occurring events detected (per-event probability); acceptance = fraction of phase space/solid angle observable (geometric coverage). Efficiency is conditional on being in acceptance. |
| 6 | Calibration | Standardization | Calibration = establishing the transfer function for *this* instrument against *a* standard; standardization = the broader process of ensuring comparability across instruments/laboratories/time via traceability chains and key comparisons. Calibration is an operation; standardization is a system. |
| 7 | Uncertainty | Error | Uncertainty = quantified lack of knowledge about the measurand (knowable bound); error = actual deviation from truth (unknowable). The GUM formalizes the former; the latter is a metaphysical construct. |
| 8 | Confidence interval | Credible interval | Frequentist coverage (long-run procedure property) vs. Bayesian posterior probability (degree-of-belief property). Same numerical endpoints can have different meanings. |

**Table 3.2 — Detector-internal vocabulary.**

| Pair | Term A | Term B | Distinction |
|------|--------|--------|-------------|
| 9 | Gain | Amplification | Gain = internal multiplication of the *signal charge* inside the detector (avalanche, dynode chain); amplification = external electronic gain applied *after* the detector. Gain is physics; amplification is electronics. |
| 10 | Charge collection | Charge creation | Creation = production of electron–hole pairs by the incident particle; collection = transport of those charges to the electrode. Collection efficiency < 1 due to trapping/recombination. |
| 11 | Depletion | Active volume | Depletion = the field region swept of mobile carriers; active volume = the geometrical region in which signals are efficiently collected (≈ depletion region ∩ fiducial cut). They coincide only approximately. |
| 12 | Quenching (scintillator) | Quenching (gas) | Scintillator quenching = light-yield suppression for dense ionization (Birks); gas quenching = discharge termination by organic/halogens. Same word, unrelated mechanisms. |
| 13 | Afterpulsing | Crosstalk | Afterpulsing = delayed secondary pulse in the *same* channel from a known mechanism (ion feedback, trapped charge); crosstalk = signal appearing in a *different* channel. |
| 14 | Resolution (energy) | Resolution (timing/position) | Each observable has its own resolution definition and units (keV FWHM vs. ps σ vs. μm σ); quoting "the resolution" without specifying the observable is meaningless. |

**Table 3.3 — Beam vocabulary.**

| Pair | Term A | Term B | Distinction |
|------|--------|--------|-------------|
| 15 | Emittance | Beam size | Emittance = invariant phase-space area (property of the beam); beam size = σ_x = √(εβ) at a point (property of beam × lattice). Same emittance, different sizes at different β. |
| 16 | Normalized emittance | Geometric emittance | ε_n = βγ ε is invariant under acceleration; geometric ε changes as the beam is accelerated/decelerated. Quote the convention. |
| 17 | Acceptance (beam) | Acceptance (detector) | Phase-space region transported without loss vs. solid-angle/kinematic fraction of events observed. Homonyms — context must disambiguate. |
| 18 | Dispersion | Chromaticity | Dispersion = position offset per unit momentum error D(s) = dx/dδ; chromaticity = tune shift per unit momentum error. Both first-order; different observables. |
| 19 | Brightness | Emittance | Brightness B = I/(ε_x ε_y) combines current and emittance; emittance is the denominator's ingredient. Two beams can have equal emittance but different brightness if currents differ. |
| 20 | Étendue | Emittance | Étendue G = A·Ω is the optical (photon) analogue of emittance; conserved under lossless optical transport by the same Liouville argument. |

## 3.11 Common misconceptions catalog

The following are errors that appear repeatedly in the experimental-physics literature, in talks, and in the training of students. Each is stated as the misconception, followed by the correction.

1. **"A more sensitive instrument is always better."** Sensitivity (§3.2) is the slope of response; a detector can be exquisitely sensitive yet useless if its noise floor is high or its linear range is narrow. The figure of merit is signal-to-noise ratio at the decision point, not raw sensitivity.

2. **"Precision implies accuracy."** The target diagram (§3.2): a precise instrument can be biased. Reporting many decimal places of a biased result produces *precisely wrong* numbers. The uncertainty budget exists precisely to expose bias.

3. **"Systematic uncertainties average down with more data."** They do not. Taking N → ∞ reduces statistical uncertainty as 1/√N but leaves systematic uncertainty unchanged. This is why systematic-limited experiments need *different* runs, *different* apparatus, or *independent* methods — not more statistics.

4. **"The measured value is the true value plus noise."** The measured value is the measurand convolved with the instrument response *and* shifted by bias *and* possibly defined by the procedure itself (the measurand is procedure-dependent). "True value" is a useful fiction; the GUM replaces it with a probability distribution for the measurand.

5. **"A 5σ result means there's a 5σ chance it's real" (or "p < 10⁻⁶ means 99.9999% confident").** The p-value is the probability of data *at least as extreme* under the null, not the probability the null is false. The posterior probability depends on the prior and the alternative model. The 5σ convention is a community threshold, not a probability statement about the hypothesis.

6. **"Efficiency is a property of the detector."** Efficiency depends on energy, angle, species, operating conditions, and analysis cuts. A quoted "90% efficient" detector is 90% under *stated conditions*; quoting efficiency without conditions is meaningless.

7. **"Emittance is conserved, so beam size is conserved."** Emittance (normalized) is conserved under ideal transport; beam size σ = √(εβ) changes with the lattice. A beam can be focused to a tiny spot (small β) without changing its emittance — the phase-space *area* is fixed, only its shape changes.

8. **"Deadtime just means the detector is slow."** Deadtime is a *nonlinear* distortion: it makes the observed rate a nonlinear function of the true rate, so the correction is model-dependent (paralyzable vs. non-paralyzable give different answers at high rates — Worked Example 3.1). It is not merely a throughput limit; it is a systematic that must be modeled.

9. **"Calibration is a one-time act."** Detector response drifts with temperature, radiation damage, aging, and high voltage. Calibration is a *continuous* process — periodic recalibration with sources of known properties is part of the measurement, not a preliminary step.

10. **"A confidence interval means there's a 95% chance the true value is in this interval."** For a *frequentist* 95% CI, the correct statement is: 95% of intervals constructed by this procedure would contain the true value. The Bayesian credible interval makes the degree-of-belief statement. Conflating them is the most common statistical error in physics.

11. **"More digits mean more accuracy."** Significant figures should reflect the uncertainty, not the instrument's display. Reporting 1.23456789 m when the uncertainty is ±0.001 m is false precision; the GUM convention is to report the uncertainty and round the value consistently.

12. **"The detector measures the particle."** The detector measures a *signal* (charge, light, temperature) that is *correlated* with the particle's properties through a model. The inference from signal to particle property is where systematic error lives — the instrument is a transducer, not an oracle.

13. **"Vacuum is empty."** Even at UHV (10⁻⁹ Pa), there are ~10⁷ molecules/cm³ — enough to matter for surface science, mean-free-path-limited transport, and contamination. "High vacuum" is a regime, not an absence.

14. **"Background can be subtracted exactly."** Background subtraction assumes the background is *measured independently* and is *stable*. In practice, background has statistical fluctuations (√N), possible time-dependence, and possible correlation with the signal region. The subtraction carries its own uncertainty that must enter the budget.

---

*Installment 3 continues: Part 4 Mathematical Foundations §§4.1–4.8 below; §§4.9–4.14 roll to Installment 4.*

# PART 4 — MATHEMATICAL FOUNDATIONS

The mathematics of experimental physics is the mathematics of *inference under uncertainty*: probability theory supplies the language, estimation theory the methods, and signal analysis the tools for extracting signal from noise. This part develops each tool at the level needed for the rest of the treatise; specialized depth is deferred to the cited texts (Taylor [D41-B42], Bevington & Robinson [D41-B43], Cowan [D41-B52]) and to D03 (mathematical physics) where the formalism is shared.

## 4.1 Probability theory for experiments

**Random variables and distributions.** A *random variable* X is a quantity whose value is determined by chance; its *probability density function* (pdf) f(x) gives the probability density at x, normalized so ∫f(x)dx = 1. The *cumulative distribution function* F(x) = P(X ≤ x) = ∫₋∞ˣ f(x')dx'. The *expectation* E[X] = ∫x f(x)dx is the mean; the *variance* Var(X) = E[(X − E[X])²] measures spread; the *standard deviation* σ = √Var is the rms width.

The distributions that recur throughout experimental physics:

- **Gaussian (normal) distribution.** f(x) = (1/(σ√(2π))) exp(−(x−μ)²/(2σ²)). The universal attractor: sums of many independent contributions converge to Gaussian by the central limit theorem (Level A). Measurement errors, electronic noise, and fitted residuals are approximately Gaussian. The 68-27-95 rule: ±1σ contains 68.3%, ±2σ 95.4%, ±3σ 99.73%.
- **Poisson distribution.** For counting experiments where events arrive independently at average rate μ: P(n) = μⁿe⁻μ/n!. Mean = variance = μ. The *rare-event* limit of the binomial; the basis of all counting statistics (§4.11). For large μ it approaches Gaussian with σ = √μ — the origin of the √N rule.
- **Exponential distribution.** f(t) = λe⁻λt for waiting times between Poisson events, or decay times of radioactive nuclei (with λ = ln2/t½). Memoryless: P(T > t+s | T > t) = P(T > t).
- **Chi-square (χ²) distribution.** The distribution of Σ Zᵢ² for Zᵢ ~ N(0,1) independent, with k degrees of freedom. Arises as the goodness-of-fit statistic in least-squares fitting (§4.4) and as the likelihood-ratio statistic in hypothesis testing (§4.5, Wilks' theorem).
- **Landau distribution.** The energy-loss distribution for a charged particle traversing a thin absorber is highly skewed with a long tail toward high energy loss — the Landau distribution, not a Gaussian, describes the straggling. This is why silicon detectors show asymmetric low-energy tails and why dE/dx measurements must use the *most probable* energy loss, not the mean (Level B; Knoll [D41-B29], Spieler [D41-B34]).

**Expectation, variance, and moments.** Higher moments characterize shape: skewness (asymmetry) and kurtosis (tail weight). The Gaussian has skewness 0 and kurtosis 3 (excess kurtosis 0); the Poisson has skewness 1/√μ (→0 for large μ); the Landau has large positive skewness — its tail carries most of the variance. When a measurement's response is non-Gaussian (Landau tails, exponential backgrounds), Gaussian approximations fail and the full distribution must be used — a recurring theme in Parts 5–8.

## 4.2 Estimation theory

**Estimators.** An *estimator* θ̂ = f(data) maps data to a parameter estimate. Its quality is judged by:

- *Unbiasedness*: E[θ̂] = θ (the estimator's average equals the truth).
- *Consistency*: θ̂ → θ as N → ∞ (more data → better estimate).
- *Efficiency*: minimum variance among unbiased estimators.
- *Sufficiency*: uses all information in the data (no data discarded that could improve the estimate).

The *sample mean* x̄ = (1/N)Σxᵢ is unbiased and consistent for the population mean μ; its variance is σ²/N — the 1/N law. The *sample variance* s² = (1/(N−1))Σ(xᵢ − x̄)² is unbiased for σ² (the N−1 denominator, not N, corrects for using the estimated mean — a subtle but important point).

**Fisher information and the Cramér–Rao bound.** The *score* is the derivative of the log-likelihood: U(θ) = ∂lnL/∂θ. Its variance is the *Fisher information* I(θ) = E[U²] = −E[∂²lnL/∂θ²] (the two forms are equal under regularity conditions). The *Cramér–Rao bound* (Level A) states that any unbiased estimator satisfies Var(θ̂) ≥ 1/I(θ): no estimator can beat the Fisher information. An estimator achieving the bound is *efficient*. For a Gaussian measurement of a mean with known σ, I(μ) = N/σ² and the bound gives Var ≥ σ²/N — exactly the sample mean's variance, confirming its efficiency. The bound is the deep justification for "the best possible precision is set by the information content of the data" — it is why more data, better resolution, or more events are the only ways to improve precision; no clever algorithm beats the information limit.

**Worked Example 4.1 — Fisher information for a Poisson rate (with unit checks).** *Purpose:* compute the best achievable precision on a rate measurement and compare to the naive √N estimate.

*Given:* N events observed in time T, modeled as Poisson with mean μ = rT, where r is the rate. Estimate r.

*Derivation:* The likelihood is L(r) = e^(−rT)(rT)ᴺ/N!. Log-likelihood: lnL = −rT + N ln(rT) + const. Score: ∂lnL/∂r = −T + N/r. Fisher information: I(r) = −E[∂²lnL/∂r²] = −E[−N/r²] = N/r². At the estimate r̂ = N/T, I(r̂) = N/(N/T)² = NT²/N = T²/N... more precisely I(r) = T²/μ = T²/(rT) = T/r. Cramér–Rao: Var(r̂) ≥ 1/I = r/T. So σ(r̂) = √(r/T) = √(r·T)/T = √N/T.

*Calculation:* For T = 3600 s and r = 1000 s⁻¹, N = 3.6×10⁶. σ(r̂) = √(1000/3600) = √0.278 = 0.527 s⁻¹. Relative precision: 0.527/1000 = 5.3×10⁻⁴ = 0.053%.

*Unit check:* I(r) has units of 1/rate² = s²; Var(r̂) = s²; σ(r̂) = s⁻¹. ✓

*Interpretation:* The Poisson rate measurement achieves the Cramér–Rao bound — the MLE r̂ = N/T is efficient. The √N relative uncertainty (1/√N = 1/√3.6×10⁶ = 5.3×10⁻⁴) matches, confirming the √N rule is the Cramér–Rao bound for Poisson statistics. This is why rare-event experiments need *enormous* exposure: to measure r to 1% needs N = 10⁴ events; to 0.1% needs 10⁶; to 0.01% needs 10⁸ — the quadratic cost of precision.

## 4.3 Error propagation

When a result y = f(x₁, x₂, ..., xₙ) depends on measured inputs xᵢ with uncertainties u(xᵢ), the uncertainty in y is propagated by the *law of propagation of uncertainty* (GUM [D41-B45]):

u²(y) = Σᵢ (∂f/∂xᵢ)² u²(xᵢ) + 2 Σᵢ<ⱼ (∂f/∂xᵢ)(∂f/∂xⱼ) cov(xᵢ, xⱼ).

The first term assumes independent inputs; the second accounts for correlations. For a function of two variables, this reduces to the familiar quadrature sum; for a product f = x₁x₂, u²(f)/f² = u²(x₁)/x₁² + u²(x₂)/x₂² (relative errors add in quadrature); for a power f = xⁿ, u(f)/f = n·u(x)/x (relative error scales by the exponent). These rules are derived by Taylor-expanding f to first order — valid when uncertainties are small compared to the scale over which f curves (Level A as a first-order approximation; higher-order terms matter for nonlinear f with large uncertainties, handled by Monte Carlo propagation in §4.14).

**Covariance and correlations.** When inputs are correlated — e.g., two measurements sharing a calibration standard, or x and y measured by the same instrument — the covariance term does not vanish. The *correlation coefficient* ρ = cov(xᵢ,xⱼ)/(u(xᵢ)u(xⱼ)) ranges from −1 to +1; ρ = 0 means independent. Ignoring correlations is the most common error-propagation mistake: two measurements of the same quantity by the same method are highly correlated (ρ → 1), and averaging them does *not* reduce the uncertainty as 1/√2 — it barely reduces it at all if the systematic dominates.

**Worked Example 4.2 — Pendulum measurement of g (with unit checks and covariance).** *Purpose:* propagate uncertainties through a nonlinear formula and check dimensional consistency.

*Given:* A simple pendulum of length L = 1.0000 m ± 0.0001 m (u_L = 1.0×10⁻⁴ m, Type B) has period T = 2.0064 s ± 0.0001 s (u_T = 1.0×10⁻⁴ s, Type A from 100 oscillations). Measure g = 4π²L/T².

*Calculation:* g = 4π²(1.0000)/(2.0064)² = 39.478/4.0256 = 9.806 m/s². (Expected ~9.81; the 0.04% difference is the point — real measurements have real deviations.)

*Uncertainty:* ∂g/∂L = 4π²/T² = g/L = 9.806/1.0000 = 9.806 s⁻². ∂g/∂T = −8π²L/T³ = −2g/T = −2(9.806)/2.0064 = −9.776 m·s⁻³.

u²(g) = (9.806)²(1.0×10⁻⁴)² + (9.776)²(1.0×10⁻⁴)² = (9.617×10⁻⁵)² + (9.557×10⁻⁵)² [units: (s⁻²·m)² + (m·s⁻³·s)² = m²s⁻⁴]

u(g) = √[(9.25×10⁻⁹) + (9.13×10⁻⁹)] = √(1.838×10⁻⁸) = 1.356×10⁻⁴ m/s².

*Unit check:* ∂g/∂L has units (m/s²)/m = s⁻²; times u_L (m) gives m/s². ∂g/∂T has units (m/s²)/s = m/s³; times u_T (s) gives m/s². Sum in quadrature: m/s². ✓

*Relative uncertainty:* u(g)/g = 1.356×10⁻⁴/9.806 = 1.38×10⁻⁵ = 0.0014%. The length and period contribute almost equally (the factor of 2 in ∂g/∂T = −2g/T means period errors are *doubled* in relative terms — the exponent-n rule in action).

*Covariance check:* L and T are measured independently (different instruments), so cov = 0 — the independence assumption holds. If T were measured *with* L (e.g., same ruler), a nonzero covariance would enter.

*Interpretation:* This is the standard "measure g with a pendulum" undergraduate lab elevated to research practice: the result is g = 9.8060 ± 0.0001 m/s² (the last digit is the uncertainty, not false precision). The exercise demonstrates that even a simple formula requires care — the factor-of-2 amplification of period error is invisible until you propagate.

## 4.4 Least squares and χ² fitting

**The χ² statistic.** When fitting a model f(x; θ) to data points (xᵢ, yᵢ) with uncertainties σᵢ, the goodness-of-fit is measured by the chi-square:

χ²(θ) = Σᵢ [(yᵢ − f(xᵢ; θ))/σᵢ]².

The best-fit parameters minimize χ². For a linear model f = a + bx, the minimization yields closed-form normal equations; for nonlinear f, iterative methods (Gauss–Newton, Levenberg–Marquardt) are required. The *weights* wᵢ = 1/σᵢ² ensure that more precise points pull the fit more strongly — the statistically correct way to combine heterogeneous data.

**Goodness of fit.** The minimum χ², χ²_min, should be consistent with the number of degrees of freedom ν = N − p (N data points, p fitted parameters). If χ²_min/ν ≈ 1, the model describes the data within the stated uncertainties; if χ²_min/ν ≫ 1, either the uncertainties are underestimated or the model is wrong; if ≪ 1, the uncertainties are overestimated or the data are correlated. The *p-value* of χ²_min (the probability of obtaining χ² ≥ χ²_min by chance if the model is correct) quantifies this; conventionally p > 0.05 is "acceptable," though the threshold is a convention, not a law.

**Parameter uncertainties from χ².** The covariance matrix of the fitted parameters is the inverse of the *Hessian* (second-derivative matrix) of χ²/2 at the minimum: cov(θ) = 2·[∂²χ²/∂θᵢ∂θⱼ]⁻¹. For linear least squares with known σᵢ, this reduces to the standard result; the diagonal elements give the parameter variances, the off-diagonal the correlations. The *Δχ² = 1* criterion: the parameter region where χ² ≤ χ²_min + 1 is the 1σ (68%) confidence region for one parameter (asymptotically exact for linear models, approximate for nonlinear).

**Linear vs. nonlinear.** Linear least squares has a unique global minimum and closed-form solution; nonlinear least squares can have multiple local minima, parameter degeneracies (flat χ² valleys), and non-Gaussian parameter distributions. The practical checks: scan χ² over parameter space to verify the minimum is global, examine the correlation matrix for degeneracies, and use profile likelihood (§4.5) rather than Δχ² when the likelihood is non-parabolic.

## 4.5 Maximum likelihood

**The likelihood function.** For data x = {x₁, ..., x_N} modeled by pdf f(x|θ), the *likelihood* is L(θ) = Πᵢ f(xᵢ|θ) — the probability of the observed data as a function of the parameter. The *maximum likelihood estimator* (MLE) θ̂_ML maximizes L (equivalently, maximizes lnL for numerical stability). The MLE is consistent, asymptotically unbiased, and asymptotically efficient (achieves Cramér–Rao) under regularity conditions — the three desirable properties in one estimator (Level A).

**Log-likelihood and score.** Working with lnL = Σᵢ ln f(xᵢ|θ) avoids underflow for large N. The MLE solves ∂lnL/∂θ = 0 (the score equation). For a Poisson rate, lnL = −rT + N ln(rT) + const gives ∂lnL/∂r = −T + N/r = 0 → r̂ = N/T (Worked Example 4.1). For a Gaussian with unknown mean and variance, the MLEs are x̄ and (1/N)Σ(xᵢ−x̄)² — note the variance MLE uses N, not N−1, making it *biased* (the unbiased sample variance uses N−1; the MLE trades unbiasedness for efficiency — a subtlety worth remembering).

**Wilks' theorem.** For a parameter θ with true value θ₀, the likelihood-ratio statistic λ = 2[lnL(θ̂) − lnL(θ₀)] is asymptotically distributed as χ² with degrees of freedom equal to the number of parameters of interest (Level A under regularity conditions). This is the foundation of likelihood-ratio tests and confidence intervals: Δ(−2lnL) = 1 gives the 1σ interval, = 3.84 gives 95%, = 5.99 gives 99% for two parameters (the Δχ² contours). For the Higgs discovery, the local significance was quoted as √(−2ΔlnL) converted to σ-equivalent via the χ²₁ tail — the "5σ" criterion.

**Profile likelihood.** When nuisance parameters ν are present, the *profile likelihood* L_p(θ) = max_ν L(θ, ν) maximizes over nuisances for each θ. The interval where −2ΔlnL_p ≤ 1 (or the appropriate χ² quantile) is the profile-likelihood confidence interval. This is the standard HEP method for setting limits with systematic uncertainties treated as nuisance parameters — the machinery behind CLs (§4.13).

## 4.6 Bayesian inference

**Bayes' theorem.** The posterior distribution of θ given data x is:

p(θ|x) = p(x|θ)·p(θ) / p(x),

where p(θ) is the *prior* (degree of belief before data), p(x|θ) is the likelihood, and p(x) = ∫p(x|θ)p(θ)dθ is the *evidence* (normalization). The posterior combines prior and data; as N → ∞ the likelihood dominates and the posterior becomes prior-independent (the *Bernstein–von Mises* theorem, Level A under regularity). For finite data, the prior matters — this is not a flaw but a feature: the prior encodes legitimate prior knowledge (e.g., "the mass is positive," "the cross-section is small").

**Priors.** Common choices: *uniform* (flat in θ — uninformative for a bounded parameter but improper for unbounded); *Jeffreys prior* p(θ) ∝ 1/√I(θ) (invariant under reparameterization, the standard "objective" prior); *conjugate priors* (prior and posterior in the same family — Beta for binomial, Gamma for Poisson, Normal for Normal mean); *reference priors* (maximize information gain). The choice of prior is the Bayesian's analogue of the frequentist's choice of test statistic — it must be stated and justified.

**Posterior summaries.** The posterior mean E[θ|x] = ∫θp(θ|x)dθ is the Bayes estimator under squared-error loss; the posterior median minimizes absolute-error loss; the *credible interval* [θ_L, θ_U] contains θ with posterior probability (1−α) — the degree-of-belief statement that the frequentist CI does not make. For a Gaussian likelihood with flat prior, the posterior is Gaussian and the credible interval coincides numerically with the frequentist CI — the two frameworks agree when the data dominate.

**Marginalization and hierarchical models.** Nuisance parameters are handled by *marginalization*: p(θ|x) = ∫p(θ,ν|x)dν — integrating over the nuisance rather than maximizing (profile likelihood). This is the Bayesian alternative to profiling; it propagates nuisance uncertainty into the posterior for θ correctly when the likelihood is non-Gaussian. *Hierarchical models* extend this: parameters that vary between groups (e.g., per-detector calibration constants) are given their own priors, and the data inform both levels simultaneously — the standard tool for combining many measurements with shared systematic structure.

**Frequentist-Bayesian practice in HEP.** The HEP community uses both: profile-likelihood CLs for limit-setting (frequentist coverage guaranteed), Bayesian posteriors for parameter estimation with priors stated explicitly (Level B; Cowan [D41-B52], Feldman & Cousins [D41-B53], PDG Statistics review [D41-B54]). The choice is pragmatic, not ideological — coverage is guaranteed by construction in the frequentist approach; physical priors are incorporated naturally in the Bayesian.

## 4.7 Fourier analysis for signals

**The DFT and FFT.** The *discrete Fourier transform* of a sampled signal x[n], n = 0,...,N−1, is X[k] = Σₙ x[n]e^(−2πikn/N), k = 0,...,N−1 — a decomposition into N complex exponentials. The *fast Fourier transform* (FFT) computes the same transform in O(N log N) instead of O(N²) — the algorithmic breakthrough (Cooley–Tukey, 1965) that made digital signal processing practical. The inverse DFT reconstructs the signal; the *power spectrum* |X[k]|² shows the power at each frequency.

**Sampling theorem and aliasing.** A band-limited signal sampled at rate f_s can be perfectly reconstructed if f_s > 2f_max (Nyquist criterion, Level A). If f_s < 2f_max, frequencies above f_s/2 *alias* — fold back into the measured band as spurious low-frequency components. Aliasing is insidious: it produces a clean-looking spectrum that is wrong. The defense is an *anti-aliasing filter* before the ADC that removes content above f_s/2. In detector readout, the sampling rate must exceed twice the signal bandwidth *and* the anti-alias filter must have sufficient roll-off — a common source of subtle systematic error.

**Windowing and spectral leakage.** The DFT assumes the signal is periodic over the N samples; a non-integer number of signal periods in the window causes *leakage* — spectral power spread into adjacent frequency bins. The *rectangular window* (no window) has the worst leakage (sinc sidelobes); windows (Hann, Hamming, Blackman, Kaiser) trade main-lobe width for sidelobe suppression. The *window function* W(f) convolves with the true spectrum: measured spectrum = true spectrum ⊗ W. Choosing a window is a bias-variance trade-off: narrow main lobe (good frequency resolution) vs. low sidelobes (good dynamic range). For a signal of amplitude A at frequency f₀ in noise, the *matched filter* (§4.8) is the optimal window — it maximizes SNR rather than frequency resolution.

**Parseval's theorem and spectral density.** The total power in time equals the total power in frequency: Σ|x[n]|² = (1/N)Σ|X[k]|². The *power spectral density* (PSD) S(f) describes power per unit frequency; for white noise it is flat (S = σ²/f_s), for 1/f noise it rises at low frequency. The PSD is the Fourier-domain characterization of noise — the input to every noise calculation in §4.9.

**Oversampling.** Sampling at f_s ≫ 2f_max (oversampling) spreads quantization noise over a wider bandwidth; subsequent digital filtering removes out-of-band noise, improving effective resolution — the basis of ΔΣ ADCs and of "trading bandwidth for resolution." Each factor of 4 oversampling improves SNR by ~6 dB (3 dB per octave, Level A as a design rule).

## 4.8 Digital signal processing mathematics

**Convolution.** The output of a linear time-invariant (LTI) system is the convolution of the input with the impulse response: y(t) = (h*x)(t) = ∫h(τ)x(t−τ)dτ. In discrete time, y[n] = Σₖ h[k]x[n−k]. Convolution is the mathematical operation underlying every filter, amplifier, and detector pulse-shaping circuit. The *transfer function* H(f) = F{h(t)} is the Fourier transform of the impulse response — multiplication in frequency domain corresponds to convolution in time domain, which is why filtering is often done in the frequency domain (FFT → multiply by H → inverse FFT).

**Matched filtering.** For a known signal s(t) in white Gaussian noise, the filter that maximizes output SNR is the *matched filter* h(t) = s*(−t) (the time-reversed conjugate of the signal). The matched filter's output SNR is √(2E/N₀) where E is the signal energy and N₀ the noise spectral density — the *optimal* SNR for that signal in that noise, independent of the filter shape. This is the theoretical basis of all pulse detection: the optimal discriminator is the correlation of the data with the expected pulse template. In practice, the template is measured from calibration data and the "matched filter" becomes a *template fit* — the foundation of every energy/timing reconstruction in Parts 5–8.

**Kalman filtering.** For a *dynamical* system with state x_t evolving as x_t = F_t x_{t−1} + w_t (process noise w) and measurements z_t = H_t x_t + v_t (measurement noise v), the *Kalman filter* recursively computes the optimal (minimum-variance, linear) estimate of the state: predict (propagate state and covariance through F) → update (incorporate measurement via the Kalman gain K = P Hᵀ(HPHᵀ + R)⁻¹). The Kalman filter is the optimal linear estimator for Gaussian noise and linear dynamics; its extensions (extended Kalman, unscented, particle filters) handle nonlinearity. In physics, Kalman filtering underlies track fitting in drift chambers (the "Kalman filter track fit" is standard at LHC experiments — Level B), GPS navigation, and any real-time state estimation where measurements arrive sequentially.

**Wavelets (introductory).** Fourier analysis assumes stationarity — the same frequencies throughout the signal. *Wavelets* provide time-frequency localization: a wavelet ψ(t) is a localized oscillatory function dilated and translated to probe different times and scales. The wavelet transform decomposes a signal into coefficients at multiple resolutions, revealing transient features (a particle pulse, a glitch) that Fourier analysis smears. Wavelets are used in trigger algorithms, denoising, and the analysis of non-stationary detector noise (microphonics, beam-induced backgrounds). Full treatment → D42 (computational methods) and D49 (nonlinear dynamics).

**The DSP–physics interface.** Every modern detector produces a sampled, digitized signal; the DSP mathematics of this section is the language of that interface. The pipeline — anti-alias filter → ADC → FFT/windowing for spectral analysis or matched filter/template fit for pulse extraction → statistical inference on the extracted parameters — is the measurement chain of §1.3 rendered in mathematical form. The connection to Part 5's equations (Nyquist, quantization, Friis noise figure) and Part 8's practice (filter design, ADC selection, lock-in techniques) is direct.

---

*Installment 3 ends at §4.8. Installment 4 continues Part 4 §§4.9–4.14 (noise theory, linear algebra, Poisson counting statistics, stochastic DAQ processes, rare-event statistics, Monte Carlo/bootstrap) and begins Part 5 Fundamental Laws, Principles & Equations.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        41 — Experimental Physics
CURRENT DOCUMENT ID:   PHYS-D41
CURRENT PART:          3 (fundamental concepts and terminology, COMPLETE through
                       §3.11); Part 4 (mathematical foundations, §§4.1–4.8 done;
                       §§4.9–4.14 pending)
CURRENT CHAPTER:       Ch. 3–4 (Parts 3 and 4 in progress)
COMPLETED SECTIONS:    Blueprint; D41 reconnaissance; TOC/allocation; bibliography
                       (70 entries); Part 1 complete (§§1.1–1.8); Part 2 complete
                       (§§2.1–2.12); Part 3 complete (§§3.1–3.11 — Concepts
                       Parts A and B); Part 4 §§4.1–4.8 (probability, estimation,
                       error propagation, least squares, MLE, Bayesian, Fourier,
                       DSP)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.9–4.14 (noise theory, matrix/linear algebra,
                       Poisson counting, stochastic DAQ, rare-event stats,
                       Monte Carlo/bootstrap); Parts 5–15 (see
                       TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~23,557 cumulative of 75,000 target (~31.4%);
                       this installment 8,678 words
SOURCES CONSULTED:     Knoll; Leo; Grupen & Shwartz; Bock; Kolanoski & Wermes;
                       Spieler (semiconductor + HEP detectors); Green; Blum &
                       Riegler; Tavernier; Fernow; Ferbel; Squires; Taylor;
                       Bevington & Robinson; Perkins; JCGM GUM/VIM; BIPM SI;
                       CODATA 2018/2022; NIST TN 1297; Eurachem; Cowan;
                       Feldman & Cousins; PDG Statistics; ROOT documentation;
                       DPHEP; INSPIREHEP; HEPData; CERN Open Data; BIPM KCDB;
                       NIST PML; IAEA TRS-398; Daston & Galison; Galison;
                       Franklin; Holton; Kuhn; Gooding et al.; Hacking;
                       Baird
EQUATIONS DOCUMENTED:  Q_col = η_coll·Q_created (collection efficiency);
                       depletion width scaling W ∝ √(V)/√(N) (narrative, full
                       eq → Part 5 §5.4); M = exp(αd) gas gain (narrative);
                       PMT gain G ≈ gⁿ; SiPM Geiger-mode pixel counting;
                       excess noise F·G·Q_in·e; σ_x = √(εβ_x) beam size;
                       ε_n = βγ ε normalized emittance; B = I/(ε_x ε_y)
                       brightness; étendue G = A·Ω; λ = 1/(nσ) mean free
                       path; Kn = λ/L Knudsen number; C = (1/4)⟨v⟩A
                       molecular conductance; Q = C·P = S·P vacuum balance;
                       Poisson/Gaussian/exponential/Landau/χ² pdfs;
                       Cramér–Rao Var(θ̂) ≥ 1/I(θ); Fisher information
                       I(θ) = −E[∂²lnL/∂θ²]; χ² = Σ((yᵢ−f(xᵢ))/σᵢ)²;
                       GUM u²(y) = Σ(∂f/∂xᵢ)²u²(xᵢ) + 2Σcov terms;
                       likelihood L(θ) = Πf(xᵢ|θ); Wilks' theorem
                       λ = 2ΔlnL ~ χ²; Bayes p(θ|x) ∝ p(x|θ)p(θ);
                       DFT X[k] = Σx[n]e^(−2πikn/N); Nyquist f_s > 2f_max;
                       convolution y = h*x; matched filter h = s*(−t);
                       Kalman gain K = PHᵀ(HPHᵀ + R)⁻¹ (narrative);
                       oversampling SNR rule (narrative). Part-5 catalog
                       still pending.
IMPORTANT CONCEPTS ESTABLISHED: charge collection/collection efficiency;
                       depletion region/full depletion; gain/multiplication
                       (gas/PMT/SiPM/APD); excess noise factor F;
                       quenching (scintillator Birks + gas discharge);
                       afterpulsing; crosstalk (electrical/optical/geometric);
                       phase space/Liouville; emittance (geometric vs
                       normalized; rms vs containment conventions);
                       Twiss β/α/γ; beam acceptance (vs detector acceptance);
                       dispersion/chromaticity; brightness/étendue;
                       cryogenic regimes (77K/4K/λ-point/mK); superfluid
                       He-4/He-3; superconducting transition/quench;
                       outgassing/desorption/permeation/virtual leak;
                       mean free path/Knudsen regimes; molecular flow/
                       conductance/pumping balance; terminology tables
                       (accuracy-precision, resolution-sensitivity,
                       statistical-systematic, deadtime-throughput,
                       efficiency-acceptance, calibration-standardization,
                       uncertainty-error, confidence-credible, gain-
                       amplification, collection-creation, depletion-active
                       volume, quenching types, afterpulsing-crosstalk,
                       resolution types, emittance-beam size, normalized-
                       geometric emittance, acceptance types, dispersion-
                       chromaticity, brightness-emittance, étendue-emittance);
                       14-item misconceptions catalog; probability
                       distributions (Gaussian/Poisson/exponential/Landau/
                       χ²); estimators (unbiased/consistent/efficient/
                       sufficient); Fisher information/Cramér–Rao;
                       error propagation + covariance/correlation;
                       least squares/χ²/weights/goodness-of-fit/Δχ²;
                       MLE/log-likelihood/Wilks/profile likelihood;
                       Bayesian inference/priors/posterior/credible/
                       marginalization/hierarchical; DFT/FFT/windowing/
                       leakage/aliasing/Nyquist/oversampling/PSD;
                       convolution/matched filter/Kalman filter/wavelets
CROSS-REFERENCES CREATED: D02 (Liouville/Hamiltonian mechanics); D03
                       (mathematical physics formalism); D04 (GUM/VIM
                       metrology); D15/D25 (quantum measurement boundary);
                       D42 (computational methods, Kalman/wavelet/MC depth);
                       D45 (accelerator beam dynamics); D49 (nonlinear
                       dynamics/wavelets)
UNRESOLVED RESEARCH QUESTIONS: Lutz et al. 1988 pagination unverified
                       (B24 — still not cited); exact Geiger counter role in
                       Geiger–Marsden apparatus (Level C); Millikan bias
                       magnitude (Level C — ~1–2%); specific detector
                       performance figures are typical-class values
                       (Level B), not single-source citations; cryogenic
                       outgassing rates and vacuum conductance values are
                       order-of-magnitude (Level C); Landau-distribution
                       details for thin silicon deferred to Part 5 §5.3–5.4
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D41-Inst-04.md covering:
                       (a) Part 4 remainder §§4.9–4.14: noise theory
                       (Johnson–Nyquist, shot, 1/f, noise temperature,
                       noise figure/Friis, equivalent noise charge);
                       matrix/linear algebra for detectors (covariance,
                       eigendecomposition, PCA/ICA); Poisson statistics
                       for counting (binomial, Poisson limits, deadtime
                       corrections); stochastic processes for DAQ
                       (arrival processes, queueing, pileup statistics);
                       rare-event statistics (CLs, trials factor/look-
                       elsewhere, Feldman–Cousins); Monte Carlo error
                       propagation and bootstrap (methods intro → D42);
                       (b) Part 5 §5.1–5.3 if length permits: signal-chain
                       equations (gain, Friis, SNR budgets, dynamic
                       range/ENOB), sampling/quantization (Nyquist,
                       quantization noise, aliasing, oversampling,
                       dithering), interaction equations (Bethe–Bloch,
                       photoelectric/Compton/pair-production, Bragg curve).
                       Target ~7,500–8,000 words; if Part 4 remainder alone
                       exceeds ~5,000 words, Part 5 begins in Inst-05.
                       Update TOC_AND_ALLOCATION.md installment table if
                       the split shifts.
```
