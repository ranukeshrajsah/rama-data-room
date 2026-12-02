---
title: "PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/installments/PHYS-D10-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D10
department: "I — Foundations of Physics"
domain_number: 10
domain_title: Acoustics and Wave Mechanics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); 4,500–6,000 (this installment)"
actual_word_count: "4212 (this installment, wc -w; cumulative 52596 incl. Inst-01..09)"
completion_status: "IN PROGRESS — Installment 9 (Parts 8–9 complete; Parts 10–15 remain)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, elementary calculus, basic vectors,"
---
# PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS

```
DOCUMENT ID:            PHYS-D10
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          10
DOMAIN TITLE:           Acoustics and Wave Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); 4,500–6,000 (this installment)
ACTUAL WORD COUNT:      4212 (this installment, wc -w; cumulative 52596 incl. Inst-01..09)
COMPLETION STATUS:      IN PROGRESS — Installment 9 (Parts 8–9 complete; Parts 10–15 remain)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors,
                        elementary differential equations (D01); Fourier methods and
                        distribution theory are applied, not re-derived (D03);
                        Parts 4–7 assumed (mathematical foundations through phenomena)
PRIMARY SUBJECTS:       Mechanical waves, sound propagation, elastic waves,
                        room acoustics, nonlinear acoustics, musical acoustics,
                        underwater acoustics, noise control, psychoacoustics (introductory)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D08, PHYS-D09,
                        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D15, PHYS-D16,
                        PHYS-D20, PHYS-D27, PHYS-D36, PHYS-D37, PHYS-D38,
                        PHYS-D40, PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, Fourier analysis, signal
                        processing (FFT, windowing), statistical inference for
                        measurement uncertainty, beamforming array theory
EXPERIMENTAL REQUIREMENTS: None assumed; this installment documents the
                        experimental methods themselves
PRIMARY SOURCES:        Mersenne (1636); Kundt (1866); Sabine (1922/1930);
                        Blackstock (1960s–70s); Westervelt (1963); Thorp (1967)
SECONDARY SOURCES:      Kinsler et al. [D10-B23]; Beranek [D10-B24];
                        Kuttruff [D10-B26]; Medwin & Clay [D10-B27];
                        Hamilton & Blackstock [D10-B28]; Crocker [D10-B39];
                        Bies & Hansen [D10-B38]; IEC/ISO/ANSI [D10-B47];
                        NIST/ANSI [D10-B49]; CTBTO [D10-B50]; CODATA [D10-B51]
KNOWN LIMITATIONS:      Parts 10–15 incomplete; application descriptions are
                        survey-level — detailed engineering design belongs to
                        the engineering domains
NEXT INSTALLMENT:       PHYS-D10-Inst-10.md (Part 10 Advanced & Specialized Topics)
```

**Installment:** 09 · **Parts covered:** Part 8 (Experimental Foundations & Measurement, §8.1–8.8) and Part 9 (Applications & Technology, §9.1–9.9) · **Evidence classification:** Levels A–E marked per the Master Directive.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

Part 7 described what wave mechanics predicts; Part 8 describes how those predictions are tested and how acoustic quantities are actually measured. The through-line is traceability: every acoustic measurement ultimately anchors to mechanical (length, mass, time) or electrical standards, and the quality of an acoustic measurement is determined by its calibration chain, its stated uncertainty, and the degree to which the measurement perturbs the field it measures (Level A for the metrological framework; [D10-B49]).

## 8.1 Historical experiments

Acoustics is unusually rich in founding experiments because the phenomena are directly audible. **Mersenne's timing experiments** (1636) measured the speed of sound by timing echoes over measured distances — effectively the pulse-echo method of §7.10 two centuries early (primary #1). **Biot's measurements** (1809) refined the value to ~331 m/s at 0 °C and established the temperature dependence that Laplace's adiabatic theory then explained (primary #5; §2.5). **Kundt's tube** (1866) made sound visible: powder grains collect at pressure nodes of a standing wave in a tube, directly imaging the spatial structure of resonance (primary #9). **Rayleigh's reverberation measurements** and **Sabine's lecture-hall decay curves** (1900s–1920s) established the empirical basis of room acoustics — Sabine measured decay times in Harvard's Fogg Museum lecture hall to derive T₆₀ = 0.161V/ΣαS (primaries #11, #12). **Blackstock's shock-tube experiments** (1960s–70s) produced the definitive waveform-steepening and N-wave data that anchor nonlinear acoustics theory ([#18]; §7.7). These experiments share a methodological feature still central today: they measure a *derived* quantity (decay time, node positions, waveform shape) rather than the field directly, and the theory connects measurement to prediction.

## 8.2 Sound measurement: microphones and sound level meters

The microphone is the acoustic measurement's transducer: it converts pressure fluctuations to voltage. Three dominant types organize the field. **Condenser (capacitor) microphones** — a stretched diaphragm forms one plate of a capacitor whose charge varies with pressure — offer the best linearity, frequency response (flat to ~20 Hz–20 kHz for precision types, extended to MHz for ultrasonic), and low noise; they require polarization voltage (typically 200 V) and are the laboratory standard (Level A; [D10-B23, B24]). **Dynamic (moving-coil) microphones** — a diaphragm drives a coil in a magnetic field — are robust and self-generating but less linear at high SPL and heavier at high frequency; they dominate live sound (Level B). **MEMS microphones** — microelectromechanical capacitive or piezoresistive sensors — enable arrays of hundreds of elements for beamforming and consumer devices at lower cost and sensitivity (Level B; [D10-B39]).

The **sound level meter** integrates microphone + frequency weighting + time weighting + detector into a standardized instrument governed by **IEC 61672** (successor to IEC 60651/ANSI S1.4): Class 1 instruments (±0.7 dB tolerance) for precision and legal metrology, Class 2 (±1.0 dB) for general use (Level A; [D10-B47]). Frequency weightings A, C, Z implement the equal-loudness contours of §7.12 — A approximates 40-phon human sensitivity for environmental noise, C is flat-ish for peak measurements, Z is unweighted (Level A; [D10-B23, B47]). **Acoustic calibrators** — pistonphones and reciprocity calibrators — establish traceability by producing a known SPL (typically 94 dB or 114 dB at 1 kHz for pistonphones) against which the meter is adjusted; the calibration chain runs microphone → SLM → calibrator → national metrology institute → SI (Level A; [D10-B49]).

### 8.2.1 Worked example — microphone sensitivity and SPL conversion

A condenser microphone has sensitivity M = 12.5 mV/Pa (−38 dBV/Pa re 1 V/Pa... converting: 20log(0.0125/1) = −38.0 dB). An acoustic pressure of p_rms = 0.2 Pa (SPL = 20log(0.2/2×10⁻⁵) = 20log(10⁴) = 80 dB) produces output V_rms = M·p = 0.0125×0.2 = 2.5 mV. (Unit check: mV/Pa × Pa = mV ✓.) If the microphone's self-noise is 14 dBA-equivalent and the preamplifier adds 3 dB, the system noise floor is ~17 dBA — adequate for concert-hall measurement (signal ~80 dB) but inadequate for hearing-threshold work, which requires specialty low-noise microphones (~5 dBA) (Level B; [D10-B23, B24]).

## 8.3 Acoustic field measurement

Measuring the *field* rather than just the pressure at a point requires specialized probes. **Intensity probes** — two closely spaced microphones measuring the pressure gradient — estimate the acoustic intensity vector **I** = ⟨p′**v**⟩ directly, enabling sound-power determination by surface integration per ISO 9614 (Level A; [D10-B47]). **p-u probes** — a microphone paired with a ultrasonic particle-velocity sensor (a membrane whose deflection is measured by ultrasound transit time) — measure pressure and velocity at essentially the same point, giving instantaneous intensity and enabling near-field intensity mapping (Level B; [D10-B39]). **Beamforming arrays** — phased microphone arrays that sum signals with geometric delays to steer sensitivity — localize sources and map sound fields; the array gain scales with element count and aperture, and spatial resolution is diffraction-limited by λ/D just as in optics (Level B; [D10-B39]). **Laser Doppler vibrometry** — measuring surface velocity via the Doppler shift of reflected laser light — extends acoustic measurement to structures without contact, essential for modal analysis of plates and shells (Level B; [D10-B39, B44-class vibroacoustics]).

## 8.4 Ultrasonic transducers

Ultrasound measurement uses the piezoelectric transducers of §7.10 as both source and receiver. **Pulse-echo** methods (§7.10.2) dominate flaw detection and thickness gauging; **hydrophones** — calibrated underwater pressure sensors, often piezoelectric or fiber-optic — measure acoustic pressure in water with known receiving sensitivity in V/Pa or V/μPa (Level A; [D10-B27]). **CMUTs** (capacitive micromachined ultrasonic transducers) — MEMS devices where a biased membrane's capacitance varies with pressure — offer advantages in bandwidth, array integration, and fabrication compatibility over piezoelectrics, at the cost of higher drive voltages (Level B; [D10-B39]).

## 8.5 Room-acoustics measurement

Room acoustics is measured by the **impulse-response method**: an impulsive or swept-sine excitation (maximum-length sequence, exponential sine sweep, or balloon pop) produces the room's impulse response h(t); the energy decay, early reflections, and late reverberation are extracted from it (Level A; [D10-B26, B47]; ISO 3382 governs procedure). Key metrics: **RT60** or **T20/T30** (decay times extrapolated from −5 to −35 dB segments), **C50** or **D50** (early-to-late energy ratio — speech clarity), **STI** (speech transmission index — a composite intelligibility metric), **LF/LFavg** (lateral energy fraction — envelopment), and **C80/C50** (clarity for music vs speech) (Level A; [D10-B47]; definitions via IEC 60268-16 for STI). The measurement is standardized by **ISO 3382** parts 1–2 (auditorium and room acoustics) and **IEC 60268-16** (STI) (Level A; [D10-B47]).

## 8.6 Underwater measurement

Underwater acoustic measurement combines hydrophone arrays with oceanographic profiling. **Hydrophone arrays** — multiple hydrophones in known geometry — enable beamforming source localization and ambient-noise characterization (Level B; [D10-B27]). **CTD casts** — conductivity-temperature-depth profilers — measure the water properties that determine the sound-speed profile c(z) of §7.5; the SSP is essential for predicting propagation and interpreting measurements (Level A; [D10-B27, B34]). **Sonar calibration** uses reference transducers and standardized targets (spheres of known target strength) to establish the system's source level, receive sensitivity, and detection threshold against which the sonar equation (§5.12) operates (Level A; [D10-B33, B47-class ANSI/ASA standards]).

## 8.7 Nonlinear acoustics experiments

Nonlinear acoustics requires high-amplitude sources and waveform-resolving receivers. **Shock tubes** — diaphragm rupture producing a controlled shock wave — remain the standard for waveform-steepening and N-wave studies ([#18]; §7.7). **Parametric arrays** — exploiting the Westervelt difference-frequency mechanism of §6.8 — generate narrow, directed audio beams from ultrasonic carriers, studied since Westervelt's 1963 paper ([#15]) and now used in directional audio and ultrasound-enhanced drug delivery (Level B; [D10-B28]). **Waveform measurement** at high SPL uses specialized microphones (pressure-field and free-field types per IEC 61094) and — increasingly — fiber-optic or laser-based sensors that avoid the microphone's own nonlinear distortion (Level B; [D10-B39, B47]).

## 8.8 Uncertainty and calibration chains

Every acoustic measurement carries an uncertainty budget combining instrument tolerance (IEC 61672 class), calibration drift, environmental corrections (temperature, humidity, pressure for air; temperature/salinity/depth for water), positioning uncertainty, and — for field measurements — the degree to which the sensor perturbs the field (Level A; [D10-B49]; metrological framework cross-ref D04). The SI traceability chain for acoustics runs through the pascal (derived from kg·m⁻¹·s⁻²), the volt, and the mechanical realizations of length and time; national metrology institutes (NIST, PTB, NPL) maintain primary standards for microphones, hydrophones, and sound calibrators (Level A; [D10-B49]). This traceability is what distinguishes a *measurement* from an *estimate* — and why standards bodies (ISO, IEC, ANSI, ASA) play a central role in applied acoustics (Level A; [D10-B47]).

**Figure 8.1 (description).** Measurement-chain diagram. Top row: physical quantity (pressure p′) → transducer (condenser microphone, sensitivity mV/Pa) → signal chain (preamp, weighting filter A/C/Z, detector, ADC) → display/calibration (dB SPL re 20 μPa). Side panel: calibration hierarchy — field calibrator (94 dB pistonphone) → laboratory standard microphone → national metrology institute primary → SI definition (pascal). Bottom panel: uncertainty budget bar chart showing contributions: instrument tolerance, calibration drift, environmental correction, positioning, field perturbation. Inset: IEC 61672 class boundaries on a frequency-response plot. Caption: schematic; quantitative anchors in text.

## Summary of Part 8

Part 8 has traced acoustic measurement from its historical roots — Mersenne's timing, Kundt's visualization, Sabine's decay curves, Blackstock's shock tubes — to the modern metrological infrastructure of microphones, sound level meters, field probes, ultrasonic transducers, room and underwater measurement standards, and the calibration chains that anchor all of it to the SI. The recurring theme is that acoustic measurement is *indirect*: every sensor transduces pressure to another quantity (voltage, light, motion), every standard defines a procedure rather than a direct observable, and every result carries an uncertainty budget whose size depends as much on field perturbation and positioning as on instrument tolerance.

---

# PART 9 — APPLICATIONS & TECHNOLOGY

Part 9 surveys where acoustics is *used* — the applications that motivate the physics of Parts 1–8. Each application is described at the level of the physical mechanism and the engineering constraint; detailed design belongs to the engineering domains (cross-referenced where relevant).

## 9.1 Architectural acoustics

Architectural acoustics applies room-acoustics theory (§7.4) to the design of spaces for listening: concert halls, recording studios, auditoria, offices, churches, and transportation interiors. The design targets are the measurable parameters of §8.5 — reverberation time T₆₀ matched to program (≈1.6–2.0 s for symphonic music, ≈0.8–1.2 s for speech), early energy C50/C80 for clarity, lateral fraction LF for envelopment, and freedom from echoes and flutter (Level A/B; [D10-B24, B26]; Kuttruff's room-acoustics tradition). The design tools are geometric (ray tracing, image-source), wave (modal analysis at low frequency), and statistical (Sabine/Eyring for mid/high frequency), supplemented by auralization — convolving a measured or simulated impulse response with anechoic program material to "hear" the space before it is built (Level B; [D10-B26]; auralization methods Part 10 §10.10). The canonical success story is the modern concert hall — from Sabine's Fogg Museum measurements through Beranek's work on halls like Boston Symphony and Vienna Musikverein — where controlled reverberation and diffusion produce the subjective experience of "warmth" and "intimacy" that the metrics attempt to quantify (Level B; [D10-B24, B26]).

## 9.2 Noise control engineering

Noise control applies the boundary physics of §7.2 and the propagation physics of §7.1 to reduce unwanted sound. The hierarchy of controls is standard: **source control** (quieter machines, quieter processes), **path control** (barriers, enclosures, silencers, duct attenuation), and **receiver control** (hearing protection, active noise control) — in decreasing order of effectiveness because path and receiver controls treat symptoms rather than causes (Level A for the hierarchy; [D10-B38]). Specific mechanisms: **sound insulation** of partitions via mass law + damping + decoupling (§7.2.2); **active noise control** — destructive interference via secondary sources, effective only at low frequency where wavelengths exceed sensor spacing (Part 10 §10.6); **vibration isolation** — preventing structure-borne sound by decoupling machines from buildings (Level B; [D10-B38, B44]). The engineering standard is Bies & Hansen's *Engineering Noise Control* ([D10-B38]); outdoor propagation follows ISO 9613 (atmospheric absorption, ground effect, diffraction, meteorological effects) (Level A; [D10-B47]).

## 9.3 Underwater acoustics applications

Underwater acoustics applies §7.5's propagation physics to sonar and ocean monitoring. **Active sonar** — transmit a pulse, receive echoes — detects objects by their target strength TS; the sonar equation SL − 2TL + TS ≥ DT governs detection (§5.12). Naval sonar (hull-mounted, towed-array, dipping) and civilian applications (fish-finding, sub-bottom profiling, harbor surveillance) share the same physics with different source/receiver geometries (Level A; [D10-B27, B33]). **Ocean monitoring** uses hydrophone networks to detect earthquakes (T-phase arrivals), icequakes, and marine mammals; **fisheries acoustics** uses echo-sounder returns calibrated against swim-bladder scattering (§7.5.3) to estimate fish biomass (Level B; [D10-B27]). **Seismic exploration** — the petroleum industry's use of controlled sources and streamer hydrophones — is acoustics at its most industrialized, producing the subsurface images that guide drilling (Level B; cross-ref D37 for geophysics). The applications are unified by the ocean's acoustic transparency: sound travels farther and faster in water than air, but the propagation is complicated by the sound-speed profile, boundaries, and scattering that Parts 6–7 described.

## 9.4 Medical ultrasound

Medical ultrasound (§7.10) is acoustics' most successful clinical application: real-time imaging of soft tissue at diagnostic intensities (mechanical index MI < 1.9 per FDA/IEC guidelines), blood-flow measurement by Doppler (§7.10.3), and therapeutic applications — lithotripsy (shock-wave kidney-stone fragmentation), HIFU (high-intensity focused ultrasound for tumor ablation and essential-tremor treatment), and drug delivery aided by cavitation (Level A for diagnostic imaging; Level B for therapy; [D10-B28]; medical-physics cross-ref D40). The engineering constraints are the diffraction limit (axial resolution ~mm at diagnostic frequencies), attenuation in tissue (~0.5 dB/cm/MHz — the reason diagnostic frequencies are 2–15 MHz, not higher), and the safety limits on mechanical and thermal indices (Level B; [D10-B28]). The physics is the same pulse-echo and Doppler of §7.10 — the clinical success is a triumph of transducer engineering, beamforming, and image reconstruction as much as of acoustics (Level B).

## 9.5 Industrial ultrasound

Industrial ultrasound exploits the same physics for non-destructive testing (NDT), cleaning, welding, and flow measurement. **NDT** uses pulse-echo and guided-wave methods (§7.6.3) to detect flaws in metals, composites, and concrete — the basis of aircraft, pipeline, and infrastructure inspection (Level A; [D10-B41, B42]). **Ultrasonic cleaning** uses cavitation (§7.10.4) to remove contaminants from intricate parts — the mechanical scrubbing action of collapsing bubbles reaches geometries brushes cannot (Level B; [D10-B28]). **Ultrasonic welding** uses high-frequency vibration to join plastics and metals without bulk heating — the interfacial friction melts the joint locally (Level B). **Flow metering** uses transit-time or Doppler ultrasound to measure fluid velocity in pipes non-invasively (Level B). The applications share the requirement for robust transducers, calibrated sensitivity, and — for NDT — the guided-wave dispersion analysis of §7.3.3/§7.6.3.

## 9.6 Musical instruments and audio engineering

Musical acoustics (§7.9) underlies instrument design and audio engineering. **Instruments** — strings, winds, percussion — are designed around their modal spectra: the violin's f-holes and air cavity are Helmholtz-plus-plate resonators that filter the string's spectrum; the piano's soundboard radiates the string's energy efficiently; the brass instrument's bore profile controls which harmonics are supported (Level B; [D10-B36, B37]; Wood's classic [#54] and Olson [#20]). **Audio engineering** applies the room and perception physics to reproduce sound: loudspeakers are designed for flat response and controlled directivity; room-correction systems apply inverse filtering to compensate for room modes (§7.4.3); psychoacoustic codecs (MP3, AAC) exploit masking (§7.12) to discard inaudible information at perceptually transparent bitrates (Level A for the principles; [D10-B20, B47-class ITU standards]). The field sits at the intersection of acoustics, psychoacoustics, and signal processing — the perception layer of §7.12 is not a luxury here but the design criterion (Level B).

## 9.7 Aeroacoustics applications

Aeroacoustic applications target the noise sources of §7.8: aircraft noise certification (ICAO Annex 16 limits cumulative noise exposure at monitoring points), wind-turbine noise (tip-speed and serration treatments to reduce leading-edge noise), quiet HVAC and automotive design, and — prospectively — urban air mobility noise (Level A for certification framework; Level B for technology; [D10-B38, B47-class ICAO/FAA]). The physics is §7.8's source taxonomy — jet quadrupoles, airframe dipoles, vortex tones — applied to the constraint of meeting certification limits at acceptable cost; the design tools are computational (CAA — computational aeroacoustics solving the FW–H equation numerically [D10-B31]) and experimental (beamforming source localization [D10-B39]). The field is driven by regulation as much as by physics — noise limits are political-economic constraints that the physics must satisfy (Level B).

## 9.8 Environmental acoustics

Environmental acoustics addresses noise pollution — community noise from transportation, industry, and recreation — and its health and ecological effects. **Noise pollution** is regulated by A-weighted level limits (the perceptual weighting of §7.12), with propagation predicted by ISO 9613 (Level A; [D10-B47]). **Infrasound monitoring** — the CTBTO network of §7.11 — serves both nuclear-test detection and natural-hazard early warning (Level A; [D10-B50]). **Bioacoustics** — the study of animal sound production and hearing — uses the same physics (cross-ref D38 for the biological domain): cetacean echolocation is active sonar evolved independently; anuran (frog) calls use Helmholtz-resonator-like vocal sacs; birdsong exploits the syringeal source-filter architecture analogous to the human vocal tract (Level B; [D10-B20, B36-class bioacoustic literature]). The environmental applications close the loop from the physics of Parts 1–7 to the societal and ecological stakes that motivate much of acoustics research.

## 9.9 Future technologies

The frontier of acoustics applications includes several emerging directions. **Acoustic metamaterials** — structured media with subwavelength resonators that produce effective negative density or modulus — enable subwavelength sound insulation, acoustic cloaking (in principle), and superlenses that beat the diffraction limit for near-field imaging (Level C/D; [D10-B46-class metamaterials literature]; fundamental limits Part 12). **Acoustic tweezers and levitation** — using radiation pressure (§7.7.3) and standing-wave nodes to trap and manipulate particles, cells, and droplets without contact — are established tools in microfluidics and are extending to in-vivo manipulation (Level B; [D10-B28]). **Quantum-limited acoustic sensing** — approaching the standard quantum limit for displacement or force measurement using squeezed light or quantum-enhanced transducers — is an active research frontier (Level D; Part 12). **Auralization and virtual acoustics** — real-time convolution of audio with measured room responses — are commercial products approaching the fidelity needed for architectural design and entertainment (Level B; Part 10 §10.10). These technologies share a common trajectory: from the classical physics of Parts 1–7 toward regimes where quantum mechanics, metamaterials, and computation extend what sound can do.

**Figure 9.1 (description).** Application-domain map. Central node "acoustic physics (Parts 1–8)" with nine spokes to application domains: architectural (room modes, RT60), noise control (barriers, ANC, isolation), underwater (sonar equation, SOFAR), medical (pulse-echo, Doppler, HIFU), industrial (NDT guided waves, cavitation cleaning), musical/audio (modal spectra, codecs), aeroacoustic (U⁸ jet, certification), environmental (A-weighting, CTBTO, bioacoustics), future (metamaterials, tweezers, quantum sensing). Each spoke annotated with the key physics (§ reference) and one quantitative anchor (e.g., sonar SL−2TL+TS≥DT; MI<1.9; U⁸ scaling; ISO 9613). Caption: schematic taxonomy; quantitative anchors in text.

## Summary of Parts 8–9

Part 8 established the experimental and metrological foundations: historical experiments, transducers and standards, field probes, room and underwater measurement, nonlinear acoustics experiments, and the calibration chains anchoring everything to the SI. Part 9 surveyed the applications: architectural acoustics, noise control, sonar and ocean monitoring, medical and industrial ultrasound, musical instruments and audio, aeroacoustics, environmental acoustics, and emerging technologies — each grounded in the physics of the preceding parts and each pointing toward the advanced topics of Part 10 where the simple models reach their limits.

*Part 10 next: advanced and specialized topics — waveguides, elastic waveguides, scattering, viscothermal losses, porous media, active noise control, KZK equation, aeroacoustic advanced methods, underwater propagation methods, room time-domain acoustics, and statistical wave theory.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        10 — Acoustics and Wave Mechanics
CURRENT DOCUMENT ID:   PHYS-D10
CURRENT PART:          8 COMPLETE + 9 COMPLETE (§8.1–8.8, §9.1–9.9)
CURRENT CHAPTER:       Ch. 8–9 closed; Part 10 opens next
COMPLETED SECTIONS:    Part 8 §8.1 historical experiments (Mersenne
                       timing, Biot, Kundt's tube, Rayleigh
                       reverberation, Sabine lecture-hall,
                       Blackstock shock tubes); §8.2 microphones
                       (condenser/dynamic/MEMS), SLM + IEC 61672
                       classes, A/C/Z weighting, calibrators,
                       calibration chain → NMI → SI; worked
                       example sensitivity 12.5 mV/Pa → 80 dB
                       SPL → 2.5 mV; §8.3 field measurement:
                       intensity probes ISO 9614, p-u probes,
                       beamforming arrays, LDV; §8.4 ultrasonic
                       transducers piezo/CMUT/hydrophones; §8.5
                       room measurement ISO 3382 (RT60/T20/T30,
                       C50/D50, STI IEC 60268-16, LF, C80),
                       impulse-response methods; §8.6 underwater
                       hydrophone arrays, CTD+SSP, sonar
                       calibration; §8.7 nonlinear experiments
                       shock tubes, parametric arrays, waveform
                       sensors; §8.8 uncertainty budgets,
                       SI traceability → D04, ISO/IEC/ANSI/ASA
                       standards; Part 9 §9.1 architectural
                       acoustics (concert halls, T₆₀ targets,
                       auralization); §9.2 noise control hierarchy
                       source/path/receiver, Bies & Hansen,
                       ISO 9613; §9.3 underwater applications
                       sonar/fisheries/seismic → D37; §9.4 medical
                       ultrasound diagnostic MI<1.9, HIFU,
                       lithotripsy → D40; §9.5 industrial NDT/
                       cleaning/welding/flow; §9.6 musical/
                       audio engineering codecs psychoacoustic;
                       §9.7 aeroacoustic certification ICAO/FAA,
                       CAA/FW–H; §9.8 environmental noise/
                       infrasound/bioacoustics → D38; §9.9 future
                       metamaterials/tweezers/quantum sensing
SECTIONS IN PROGRESS:  none — Parts 8–9 closed
REMAINING SECTIONS:    Part 10 §10.1–10.11 (advanced: waveguides/
                       normal modes, elastic waveguides Lamb,
                       scattering, viscothermal Kirchhoff/
                       boundary layers/relaxation, porous Biot/
                       metamaterials, active noise control,
                       KZK/shock/solitons, aeroacoustic advanced
                       Lighthill/FW–H/jet scaling, underwater PE/
                       normal modes/time reversal/tomography,
                       room time-domain image-source/ray tracing/
                       auralization, statistical wave theory/
                       diffusion); Parts 11–15 (comparative vs
                       D08/D09/D11/D12/D14/D15/D37/D49/D36,
                       open problems, reference archive glossary/
                       equations/symbols/constants/timeline/
                       scientists/data/standards, critical
                       synthesis, bibliography)
APPROXIMATE WORD COUNT: 4212 this installment (wc -w);
                       cumulative 52596 of 75,000 target
SOURCES CONSULTED:     Kinsler et al. [D10-B23]; Beranek [D10-B24];
                       Kuttruff [D10-B26]; Medwin & Clay [D10-B27];
                       Hamilton & Blackstock [D10-B28]; Crocker
                       [D10-B39]; Bies & Hansen [D10-B38];
                       Dowling & Ffowcs Williams [D10-B31];
                       Howe [D10-B32]; Jensen et al. [D10-B34];
                       Irvine [D10-B40]; Graff [D10-B41];
                       Miklowitz [D10-B42]; Achenbach [D10-B43];
                       Junger & Feit [D10-B44]; ISO/IEC/ANSI
                       [D10-B47]; NIST/ANSI [D10-B49]; CTBTO
                       [D10-B50]; CODATA [D10-B51]; Mersenne
                       [#1]; Kundt [#9]; Sabine [#11,#12];
                       Blackstock [#18]; Thorp [#19]; Olson
                       [#20]; Lighthill [#13,#14]; Westervelt
                       [#15]; Wood [#54]; no unlisted citations
EQUATIONS DOCUMENTED:  V_rms=M·p microphone sensitivity;
                       d=c₀τ/2 ranging; sonar SL−2TL+TS≥DT;
                       MI<1.9 diagnostic limit; A-weighting/
                       IEC 61672 class tolerances; ISO 3382
                       metrics RT60/C50/STI/LF; ISO 9613
                       propagation; ISO 9614 intensity
                       measurement; IEC 60268-16 STI
IMPORTANT CONCEPTS ESTABLISHED: measurement as indirect
                       transduction; calibration chain → SI;
                       IEC 61672 class system; A/C/Z weighting
                       = equal-loudness contours; intensity/
                       p-u probes; beamforming diffraction
                       limit; ISO 3382 metric suite; CTD→SSP→
                       propagation prediction chain; noise-
                       control hierarchy source/path/receiver;
                       sonar equation operational form; medical
                       MI safety framework; guided-wave NDT;
                       psychoacoustic codec principle;
                       aeroacoustic certification framework;
                       metamaterial/tweezer/quantum-sensing
                       frontier
KNOWN ERRORS REQUIRING REVIEW: none new this installment;
                       Inst-04/05 c₀ self-correction stands;
                       carried flags: (i) c₀ residual → Part 13;
                       (ii) Eyring offset → Part 10 §10.11 +
                       Part 12; (iii) sonar TL caveat → §10.9;
                       (iv) D_E order-of-magnitude → §10.11;
                       (v) Lighthill U⁸ prefactor → §10.8;
                       (vi) plate kh~1 Mindlin → §10.2;
                       (vii) critical-distance coefficient →
                       Part 13; (viii) seawater c(z) coeffs →
                       Part 13; (ix) shock-distance formula
                       resolved to x̄=1/(βkM_a) — Part 5
                       equation catalog audit needed;
                       (x) Doppler factor-2 round-trip —
                       Part 13 symbol index
EXACT NEXT GENERATION TASK: Write PHYS-D10-Inst-10.md
                       (~5,000–5,500 words): Part 10
                       §10.1–10.11 Advanced & Specialized
                       Topics — §10.1 waveguides/normal modes
                       (ducts, plates, layered media, mode
                       orthogonality, cutoff); §10.2 elastic
                       waveguides (rods/plates/shells, Lamb
                       waves, dispersion curves, Mindlin
                       correction flag vi); §10.3 scattering
                       (Rayleigh/Mie sound scattering, target
                       strength, reverberation); §10.4
                       viscothermal losses (Kirchhoff
                       attenuation, boundary layers, Debye
                       relaxation — build on §6.2); §10.5
                       porous materials (Biot theory, absorbers,
                       metamaterials); §10.6 active noise
                       control (feedforward/feedback, spatial
                       sampling, limitations); §10.7 nonlinear
                       advanced (KZK equation, shock dynamics,
                       solitons — flag iv D_E → §10.11);
                       §10.8 aeroacoustic advanced (Lighthill
                       stress tensor detail, FW–H equation,
                       jet noise scaling — flag v prefactor);
                       §10.9 underwater advanced (parabolic
                       equation, normal modes, time reversal,
                       ocean tomography — flag iii TL caveat);
                       §10.10 room time-domain (image-source,
                       ray tracing, auralization); §10.11
                       statistical wave theory (random fields,
                       reverberation statistics, energy
                       diffusion — flags ii+iv). Include ≥1
                       worked example (e.g., Lamb wave
                       dispersion estimate, porous-absorber
                       impedance, or PE step) + ≥1 figure.
                       Then Parts 11–15 close the treatise in
                       Inst-11 (~7,000–8,000 words: comparative
                       table, open problems, glossary/equation/
                       symbol/constants/timeline/scientists/
                       data/standards archive, critical
                       synthesis, annotated bibliography).
                       Carry forward all flags (i)–(x).
```
